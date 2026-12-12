"""Add static video metadata after Retype and the site's hreflang pass."""
import datetime
import json
import re
import sys
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path
from string import Template

from translate import LANGS

HOST = 'https://notes.debridmediamanager.com'
SITEMAP = 'http://www.sitemaps.org/schemas/sitemap/0.9'
VIDEO = 'http://www.google.com/schemas/sitemap-video/1.1'
HERE = Path(__file__).parent
CATALOG = json.loads((HERE / 'videos.json').read_text())
TEMPLATE = Template((HERE / 'watch.html').read_text())
PREFIX = {'en': '/', 'pt-BR': '/pt/'}
PLAYER = 'https://www.youtube-nocookie.com/embed/'


def watch_path(topic, lang):
    return PREFIX[lang] + 'videos/' + topic['slug'] + '/'


def schema(topic, lang):
    v = topic[lang]
    data = {
        '@context': 'https://schema.org', '@type': 'VideoObject',
        '@id': HOST + watch_path(topic, lang) + '#video',
        'url': HOST + watch_path(topic, lang),
        'name': v['name'], 'description': v['description'],
        'inLanguage': lang, 'duration': f"PT{v['duration']}S",
        'thumbnailUrl': f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg",
        'uploadDate': v['uploadDate'], 'embedUrl': PLAYER + v['id'],
    }
    encoded = json.dumps(data, ensure_ascii=False).replace('<', r'\u003c')
    return '<script type="application/ld+json" id="dmm-video">' + encoded + '</script>'


def add_guide(site, guide, topic, locale):
    lang = 'pt-BR' if locale == 'pt' else 'en'
    path = site / locale / guide / 'index.html'
    text = path.read_text()
    expected = PLAYER + topic[lang]['id']
    frames = re.findall(r'<iframe\b[^>]*\bsrc="(https://www.youtube-nocookie.com/embed/[^"]+)"[^>]*></iframe>', text)
    if frames != [expected] or any('https://youtu.be/' + topic[l]['id'] not in text for l in PREFIX):
        raise ValueError(f'Check the player and both direct links in {path}')
    if 'id="dmm-video"' in text:
        raise ValueError(f'Generate from a fresh build of {path}')
    text = text.replace('</head>', schema(topic, lang) + '\n</head>', 1)
    if locale in ('', 'pt'):
        label = 'Vídeo e transcrição' if locale else 'Video and transcript'
        link = f'<p><a data-turbo="false" href="{watch_path(topic, lang)}">{label}</a></p>'
        start = text.index('</iframe>', text.index('src="' + expected)) + len('</iframe>')
        text = text[:start] + link + text[start:]
    path.write_text(text)


def add_watch(site, guide, topic, lang, urlset):
    v = topic[lang]
    pt = lang == 'pt-BR'
    other = 'en' if pt else 'pt-BR'
    path = watch_path(topic, lang)
    thumb = f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg"
    html = TEMPLATE.substitute(
        lang=lang, canonical=HOST + path, home=PREFIX[lang], other=other,
        english=HOST + watch_path(topic, 'en'), portuguese=HOST + watch_path(topic, 'pt-BR'),
        alternate=watch_path(topic, other), switch='English' if pt else 'Português do Brasil',
        read='Guia completo' if pt else 'Full guide',
        more='Todos os vídeos' if pt else 'All tutorials',
        label='Transcrição' if pt else 'Transcript',
        video=v['id'], title=escape(v['name']), description=escape(v['description']),
        transcript=escape(v['transcript']), schema=schema(topic, lang), cover=thumb,
        embed=PLAYER + v['id'], guide=PREFIX[lang] + guide + '/',
        playlist=escape(CATALOG['playlists'][lang]))
    target = site / path.strip('/')
    target.mkdir(parents=True, exist_ok=True)
    (target / 'index.html').write_text(html)

    url = ET.SubElement(urlset, 'url')
    ET.SubElement(url, 'loc').text = HOST + path
    video = ET.SubElement(url, 'video:video')
    for key, value in [('thumbnail_loc', thumb), ('title', v['name']),
                       ('description', v['description']), ('player_loc', PLAYER + v['id']),
                       ('duration', v['duration']), ('publication_date', v['uploadDate'])]:
        ET.SubElement(video, 'video:' + key).text = str(value)


def build(site):
    urlset = ET.Element('urlset', {'xmlns': SITEMAP, 'xmlns:video': VIDEO})
    seen = set()
    for guide, topic in CATALOG['guides'].items():
        for lang in PREFIX:
            v = topic[lang]
            if (not re.fullmatch(r'[\w-]{11}', v['id']) or v['id'] in seen
                    or not 1 <= v['duration'] <= 28800
                    or datetime.datetime.fromisoformat(v['uploadDate']).tzinfo is None
                    or not 0 < len(v['description']) <= 2048):
                raise ValueError(f'Invalid metadata for {guide}, {lang}')
            seen.add(v['id'])
            add_watch(site, guide, topic, lang, urlset)
        for locale in ['', *LANGS]:
            add_guide(site, guide, topic, locale)
    ET.indent(urlset)
    ET.ElementTree(urlset).write(site / 'video-sitemap.xml', encoding='utf-8', xml_declaration=True)
    with (site / 'robots.txt').open('a') as f:
        f.write(f'Sitemap: {HOST}/video-sitemap.xml\n')
    print(f'Generated {len(seen)} video pages and video-sitemap.xml')


if __name__ == '__main__':
    build(Path(sys.argv[1]))
