"""Verify the deployed video pages, or pass the local build directory."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://notes.debridmediamanager.com'
CATALOG = json.loads((ROOT / 'i18n/videos.json').read_text())
NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9',
      'v': 'http://www.google.com/schemas/sitemap-video/1.1'}


def get(path):
    if sys.argv[1] == '--live':
        # The edge returns HTTP 403 for Python's generic urllib user agent.
        request = Request(BASE + path, headers={'User-Agent': f'DMM Notes site verification/1.0 (+{BASE}/)'})
        with urlopen(request, timeout=30) as r:
            assert r.status == 200 and r.url == BASE + path, path
            return r.read().decode()
    return (Path(sys.argv[1]) / (path.lstrip('/') + ('index.html' if path.endswith('/') else ''))).read_text()


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.frames, self.links, self.canonical, self.data = [], [], [], []
        self.schema = False
        self.feed(get(path))
        assert self.canonical == [BASE + path], path

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'script' and d.get('id') == 'dmm-video':
            self.schema = True
        if tag == 'link' and d.get('rel') == 'canonical':
            self.canonical.append(d['href'])
        if tag == 'iframe' and 'youtube' in d.get('src', ''):
            self.frames.append(d['src'])
        if tag == 'a':
            self.links.append(d.get('href'))

    def handle_endtag(self, tag):
        if tag == 'script':
            self.schema = False

    def handle_data(self, text):
        if self.schema:
            self.data.append(json.loads(text))


def check(pair):
    (guide, topic), locale = pair
    base = f'/{locale}/' if locale else '/'
    lang = 'pt-BR' if locale == 'pt' else 'en'
    v = topic[lang]
    path = base + guide + '/'
    guide_page = Page(path)
    data, = guide_page.data
    player = 'https://www.youtube-nocookie.com/embed/' + v['id']
    assert data['@type'] == 'VideoObject' and data['inLanguage'] == lang, path
    assert guide_page.frames == [player] and data['embedUrl'] == player, path
    assert data['duration'] == f"PT{v['duration']}S" and data['uploadDate'] == v['uploadDate']
    if locale not in ('', 'pt'):
        return
    watch_path = base + 'videos/' + topic['slug'] + '/'
    watch = Page(watch_path)
    assert watch_path in guide_page.links and path in watch.links, path
    assert CATALOG['playlists'][lang] in watch.links
    assert watch.frames == [player] and watch.data == [data] and data['url'] == BASE + watch_path
    video = urls[data['url']]
    for key, prop in [('title','name'), ('description','description'), ('player_loc','embedUrl'),
                      ('thumbnail_loc','thumbnailUrl'), ('publication_date','uploadDate')]:
        assert video.findtext('v:' + key, namespaces=NS) == data[prop], path
    assert int(video.findtext('v:duration', namespaces=NS)) == v['duration']


if __name__ == '__main__':
    assert f'Sitemap: {BASE}/video-sitemap.xml' in get('/robots.txt').splitlines()
    nodes = ET.fromstring(get('/video-sitemap.xml')).findall('s:url', NS)
    urls = {node.findtext('s:loc', namespaces=NS): node.find('v:video', NS) for node in nodes}
    guides = CATALOG['guides']
    assert len(urls) == len(nodes) == 2 * len(guides)
    locales = ('', 'pt', 'ar', 'de', 'es', 'fr', 'id', 'ja', 'ru', 'zh')
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(check, [(item, loc) for item in guides.items() for loc in locales]))
    print(len(guides) * len(locales), 'guide embeds and', len(urls), 'watch pages verified')
