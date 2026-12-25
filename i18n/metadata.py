"""Finish each page's link preview and structured data after Retype and the hreflang pass.

Retype names the first screenshot of a page as its share image, calls it 1200x630 whatever its size, and serves it
as WebP. head.html used to add the site card beside it, so 240 pages named two images. Every page now names one: the
PNG card of its section. The page also says what it is (TechArticle), where it sits (BreadcrumbList) and when it was
published and last edited.
"""
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from translate import LANGS, OG_LOCALE, git_dates, page_dates

HOST = 'https://notes.debridmediamanager.com'
SITE = 'DMM + zurg + rex'
SUFFIX = ' | ' + SITE
SITEMAP = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
# The text on each card, for readers who cannot see it.
CARDS = {
    '': ('social-card', 'Set up DMM, zurg and rex. Step by step.'),
    'dmm': ('social-card-dmm', 'DMM docs. Find it. Add it. Watch it anywhere.'),
    'zurg': ('social-card-zurg', 'zurg docs. Every debrid account and Usenet. In one folder.'),
    'rex': ('social-card-rex', 'rex docs. Any source. Every Plex app.'),
    'guides': ('social-card-guides', 'Guides by task. Pick a task. Follow the steps.'),
}
IMAGE = re.compile(r'[ \t]*<meta (?:property|name)="(?:og:image|twitter:image)(?::[a-z_]+)?"[^>]*>\n?')
WEBSITE = {'@type': 'WebSite', '@id': HOST + '/#website', 'name': SITE, 'url': HOST + '/',
           'alternateName': ['Debrid Media Manager docs', 'zurg docs', 'rex docs']}
PUBLISHER = {'@type': 'Organization', 'name': 'Debrid Media Manager', 'url': 'https://debridmediamanager.com/',
             'logo': 'https://debridmediamanager.com/android-chrome-512x512.png'}
AUTHOR = {'@type': 'Person', 'name': 'yowmamasita', 'url': 'https://github.com/yowmamasita'}


def content(text, key):
    return html.unescape(re.search(rf'<meta (?:property|name)="{key}" content="([^"]*)"', text).group(1))


def split(path):
    """(language, path in English) of a URL path."""
    first, _, rest = path.strip('/').partition('/')
    return (first, rest) if first in LANGS else ('en', path.strip('/'))


def ld(data):
    encoded = json.dumps(data, ensure_ascii=False).replace('<', r'\u003c')
    return f'<script type="application/ld+json" id="dmm-page">{encoded}</script>\n'


def rewrite(text, path, names, dates):
    lang, rel = split(path)
    url = HOST + path
    title, description = names[path], content(text, 'description')
    card, alt = CARDS[rel.split('/')[0]]
    image = f'{HOST}/assets/{card}.png'
    text = IMAGE.sub('', text)
    # The site's name has its own tag; previews show it above the title.
    for key in ('property="og:title"', 'name="twitter:title"'):
        text = re.sub(rf'<meta {key} content="[^"]*">', lambda _: f'<meta {key} content="{html.escape(title)}">', text)
    if lang != 'en':
        text = re.sub(r'(<meta property="og:locale" content=")[^"]*', rf'\g<1>{OG_LOCALE[lang]}', text)
    tags = [('property', 'og:image', image), ('property', 'og:image:type', 'image/png'),
            ('property', 'og:image:width', '1200'), ('property', 'og:image:height', '630'),
            ('property', 'og:image:alt', alt), ('name', 'twitter:image', image), ('name', 'twitter:image:alt', alt)]
    graph = [WEBSITE]
    if rel:
        day = page_dates(dates, rel + '/index.html')
        article = {'@type': 'TechArticle', '@id': url + '#article', 'headline': title, 'description': description,
                   'url': url, 'mainEntityOfPage': url, 'inLanguage': lang, 'image': image, 'author': AUTHOR,
                   'publisher': PUBLISHER, 'isPartOf': {'@id': WEBSITE['@id']}}
        text = text.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
        if day:
            article.update(datePublished=day[0], dateModified=day[1])
            tags += [('property', 'article:published_time', day[0]), ('property', 'article:modified_time', day[1])]
        home = '/' if lang == 'en' else f'/{lang}/'
        trail, parts = [home], rel.split('/')
        for n in range(1, len(parts) + 1):
            step = home + '/'.join(parts[:n]) + '/'
            if step in names:
                trail.append(step)
        graph += [article, {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': names[p], 'item': HOST + p} for i, p in enumerate(trail, 1)]}]
    head = ''.join(f'<meta {kind}="{key}" content="{html.escape(value)}">\n' for kind, key, value in tags)
    return text.replace('</head>', head + ld({'@context': 'https://schema.org', '@graph': graph}) + '</head>', 1)


def llms(site):
    """Retype's list starts with a byte order mark and describes the home page as "Notes: Notes"."""
    path = site / 'llms.txt'
    text = path.read_text(encoding='utf-8-sig')
    home = content((site / 'index.html').read_text(), 'description')
    text = re.sub(r'^(- \[[^\]]+\]\(' + re.escape(HOST) + r'/index\.md\)): .*$', lambda m: f'{m[1]}: {home}', text, flags=re.M)
    path.write_text(text.rstrip('\n') + '''

## Sites

- [Debrid Media Manager](https://debridmediamanager.com/): The web app. Search, add and manage releases on your debrid accounts. Free and open source.
- [zurg](https://zurg.debridmediamanager.com/): Every debrid account and Usenet in one folder that Plex, Jellyfin, Emby and Infuse read.
- [rex](https://rex.debridmediamanager.com/): A media server for every Plex app that owns no files.
''')


def build(site, src):
    dates = git_dates(src)
    paths = [n.text[len(HOST):] for n in ET.parse(site / 'sitemap.xml').iter(SITEMAP + 'loc')]
    pages = {p: (site / p.lstrip('/') / 'index.html').read_text() for p in paths}
    names = {p: content(t, 'og:title').removesuffix(SUFFIX) for p, t in pages.items()}
    for path, text in pages.items():
        if 'id="dmm-page"' in text:
            raise ValueError(f'Generate from a fresh build of {path}')
        (site / path.lstrip('/') / 'index.html').write_text(rewrite(text, path, names, dates))
    llms(site)
    print(f'Link previews and structured data on {len(pages)} pages, {len(dates)} dated sources')


if __name__ == '__main__':
    build(Path(sys.argv[1]), sys.argv[2])
