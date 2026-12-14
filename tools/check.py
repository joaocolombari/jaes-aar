"""Check the static build, demo dependencies and download links."""
import os
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

os.chdir(Path(__file__).resolve().parent.parent)


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.urls = []
        self.stack = []
        self.feed(path.read_text())
        assert not self.stack, self.stack

    def handle_starttag(self, tag, attrs):
        if tag not in 'meta link br input img hr source col'.split():
            self.stack.append(tag)
        for key, value in attrs:
            if key == 'id':
                assert value not in self.ids, value
                self.ids.add(value)
            if key in ('src', 'href'):
                self.urls.append(urlsplit(value))

    def handle_endtag(self, tag):
        assert self.stack.pop() == tag, tag


docs = {f.name: Document(f) for f in Path('.').glob('*.html')}
for name, doc in docs.items():
    for u in doc.urls:
        assert not u.netloc and not u.scheme, u
        dest = 'index.html' if u.path == './' else u.path or name
        assert Path(dest).is_file(), dest
        if u.fragment:
            assert u.fragment in docs[dest].ids, u

assert all('s'+str(i) in docs['index.html'].ids for i in range(1, 12))
assert Path('index.html').read_text().count('<math ') == Path('SUPPLEMENT.md').read_text().splitlines().count('$$') // 2
for key in re.findall(r"\$\('([^']+)'\)", Path('app.js').read_text()):
    assert key in docs['demo.html'].ids, key
assets = Path('assets')
assert (assets/'horizontal.f32').stat().st_size == 72*2*512*4
models = re.findall(r'<option>([A-Z0-9-]+)</option>', Path('demo.html').read_text())
assert len(models) == 9
expected = ['target','interferer'] + [s+'-'+m for s in ['front','offset','left'] for m in models]
lengths = set()
for name in expected:
    with (assets/(name+'.flac')).open('rb') as f:
        header = f.read(26)
    assert header[:4] == b'fLaC', name
    info = int.from_bytes(header[18:26], 'big')
    assert info >> 44 == 44100, name
    assert (info >> 41 & 7) + 1 == (2 if '-' in name else 1), name
    lengths.add(info & (2**36-1))
assert len(lengths) == 1 and min(lengths) > 0, lengths
print(len(docs), 'pages,', sum(len(d.urls) for d in docs.values()), 'local references,', len(expected), 'FLAC files and HRIR dimensions verified.')
