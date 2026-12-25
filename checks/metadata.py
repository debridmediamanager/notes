"""Check what each built page tells search engines, AI crawlers and link previews about itself."""
from collections import defaultdict
from datetime import date, datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
import json
import struct
import subprocess
import sys
import xml.etree.ElementTree as ET

BASE = 'https://notes.debridmediamanager.com'
SITEMAP = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
LOCALES = {'zh': 'zh_CN', 'es': 'es_ES', 'ar': 'ar_AR', 'id': 'id_ID', 'pt': 'pt_BR', 'fr': 'fr_FR',
           'ja': 'ja_JP', 'ru': 'ru_RU', 'de': 'de_DE'}
ONCE = ('description', 'og:title', 'og:description', 'og:url', 'og:type', 'og:site_name', 'og:locale', 'og:image',
        'og:image:width', 'og:image:height', 'og:image:alt', 'twitter:card', 'twitter:title', 'twitter:description',
        'twitter:image', 'twitter:image:alt')


class Head(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.meta, self.ld, self.inside = defaultdict(list), [], False
        self.feed(text.split('</head>', 1)[0])

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'meta' and (d.get('name') or d.get('property')):
            self.meta[d.get('name') or d['property']].append(d.get('content'))
        self.inside = tag == 'script' and d.get('type') == 'application/ld+json'

    def handle_endtag(self, tag):
        self.inside = False

    def handle_data(self, data):
        if self.inside:
            self.ld.append(json.loads(data))


def check(site):
    shallow = subprocess.run(['git', 'rev-parse', '--is-shallow-repository'], capture_output=True, text=True).stdout.strip() != 'false'
    seen, dated, errors = {}, 0, []
    nodes = ET.parse(site / 'sitemap.xml').findall(SITEMAP + 'url')
    for node in nodes:
        url = node.findtext(SITEMAP + 'loc')
        path = url[len(BASE):]
        first = path.split('/')[1]
        lang = first if first in LOCALES else 'en'
        head = Head((site / path.lstrip('/') / 'index.html').read_text())
        m = head.meta
        bad = [f'{key} x{len(m[key])}' for key in ONCE if len(m[key]) != 1 or not m[key][0]]
        if bad:
            errors.append(f'{path}: {", ".join(bad)}')
            continue
        image = m['og:image'][0]
        size = struct.unpack('>II', (site / image[len(BASE) + 1:]).read_bytes()[16:24]) if image.endswith('.png') else None
        if size != (1200, 630) or m['twitter:image'] != [image]:
            errors.append(f'{path}: share image {image} is {size}')
        if m['og:locale'][0] != LOCALES.get(lang, 'en_US'):
            errors.append(f'{path}: og:locale {m["og:locale"][0]}')
        # Two pages with one title or description compete for the same search. (An untranslated one is English.)
        for key in ('og:title', 'description'):
            other = seen.setdefault((lang, key, m[key][0]), path)
            if other != path and lang == 'en':
                errors.append(f'{path}: same {key} as {other}')
        if lang == 'en' and not 50 <= len(m['description'][0]) <= 300:
            errors.append(f'{path}: description of {len(m["description"][0])} characters')
        graph = {n['@type']: n for d in head.ld for n in d.get('@graph', [])}
        if path in ('/', f'/{lang}/'):
            if 'WebSite' not in graph:
                errors.append(f'{path}: no WebSite')
            continue
        article, crumbs = graph.get('TechArticle'), graph.get('BreadcrumbList')
        if not article or article['url'] != url or article['inLanguage'] != lang or article['headline'] != m['og:title'][0]:
            errors.append(f'{path}: TechArticle does not describe the page')
            continue
        trail = [c['item'] for c in crumbs['itemListElement']]
        if trail[-1] != url or len(trail) < 2 or any(not (site / t[len(BASE) + 1:] / 'index.html').is_file() for t in trail):
            errors.append(f'{path}: breadcrumbs {trail}')
        last = node.findtext(SITEMAP + 'lastmod')
        if last:
            dated += 1
            if article['dateModified'] != last or date.fromisoformat(article['datePublished']) > date.fromisoformat(last) or date.fromisoformat(last) > datetime.now(timezone.utc).date():
                errors.append(f'{path}: dates disagree')
    if not shallow and dated < len(nodes) - len(LOCALES) - 1:
        errors.append(f'only {dated} of {len(nodes)} pages are dated')
    listing = (site / 'llms.txt').read_text(encoding='utf-8')
    if listing.startswith('\ufeff') or ': Notes\n' in listing or 'https://rex.debridmediamanager.com/' not in listing:
        errors.append('llms.txt: byte order mark, empty home description or missing sites')
    if errors:
        sys.exit('\n'.join(errors[:40]) + f'\n{len(errors)} problems')
    print(f'{len(nodes)} pages: one share card, structured data and {dated} dates checked')


if __name__ == '__main__':
    check(Path(sys.argv[1]))
