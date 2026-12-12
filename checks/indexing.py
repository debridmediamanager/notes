"""Check the published Pages rules, canonicals and language links after the build."""
from html.parser import HTMLParser
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

BASE = 'https://notes.debridmediamanager.com'
SITEMAP = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
XHTML = '{http://www.w3.org/1999/xhtml}'
FIXTURE = Path(__file__).parent / 'fixtures' / 'legacy-markdown.txt'


class Head(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.canonicals = []
        self.languages = {}
        self.markdown = []
        self.feed(path.read_text().split('</head>', 1)[0])

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'meta' and d.get('name') == 'robots':
            assert 'noindex' not in d['content'].lower(), d
        if tag != 'link':
            return
        if d.get('rel') == 'canonical':
            self.canonicals.append(d['href'])
        if d.get('rel') == 'alternate' and 'hreflang' in d:
            assert d['hreflang'] not in self.languages, d
            self.languages[d['hreflang']] = d['href']
        if d.get('rel') == 'alternate' and d.get('type') == 'text/markdown':
            self.markdown.append(d['href'])


def rules(site):
    redirects = {}
    for line in (site / '_redirects').read_text().splitlines():
        if line.strip() and not line.startswith('#'):
            old, new, code = line.split()
            assert old not in redirects, old
            redirects[old] = (new, code)
    assert len(redirects) <= 2000, 'Cloudflare Pages static redirect limit'
    return redirects


def html_path(path):
    if path.endswith('/index.md'):
        return path[:-len('index.md')]
    return path.removesuffix('.md') + '/'


def check(site):
    redirects = rules(site)
    languages = set()
    pages = {}
    for name in ('sitemap.xml', 'video-sitemap.xml'):
        for node in ET.parse(site / name).findall(SITEMAP + 'url'):
            url = node.findtext(SITEMAP + 'loc')
            assert url.startswith(BASE + '/') and url.endswith('/') and url not in pages, url
            path = url[len(BASE):]
            assert path not in redirects, path
            head = Head(site / path.lstrip('/') / 'index.html')
            assert head.canonicals == [url], (url, head.canonicals)
            pages[url] = head
            if name == 'sitemap.xml':
                alternates = {a.get('hreflang'): a.get('href') for a in node.findall(XHTML + 'link')}
                assert head.languages.get('x-default') == alternates['en'], url
                assert {**alternates, 'x-default': alternates['en']} == head.languages, url
                assert url in alternates.values(), url
                if url == BASE + '/':
                    languages = {v[len(BASE):].rstrip('/') for v in alternates.values()}
    assert languages and '' in languages
    for url, head in pages.items():
        for other in head.languages.values():
            assert other in pages and url in pages[other].languages.values(), (url, other)

    # Real public paths that returned 404 on December 12. Compare with the
    # established HTML moves and the Markdown URLs advertised by Retype.
    legacy = FIXTURE.read_text().splitlines()
    missing = [old for old in legacy if old not in redirects]
    assert not missing, f'{len(missing)} missing Markdown redirects, including {missing[:3]}'
    for lang in languages:
        for old in legacy:
            source = lang + old
            new, code = redirects[source]
            assert code == '301' and new not in redirects, source
            assert not (site / source.lstrip('/')).exists(), source
            assert (site / new.lstrip('/')).is_file(), new
            target, status = redirects[html_path(source)]
            assert status == '301' and target == html_path(new), source
            assert pages[BASE + target].markdown == [BASE + new], new
    print(f'{len(pages)} canonicals, {len(legacy)*len(languages)} Markdown moves, '
          f'{len(redirects)} total rules checked')


if __name__ == '__main__':
    check(Path(sys.argv[1]))
