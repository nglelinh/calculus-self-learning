#!/usr/bin/env python3
"""English versions of the Minh hoạ pages.
Vietnamese text in a page source is found automatically: whole <p>…</p> paragraphs inside the .note box, the title,
and every other run of text (between tags, quotes, backticks, ${…}) that contains a Vietnamese letter.
Translations live in i18n/common.py (shared short strings) and i18n/chapterCC/<name>.py (dict EN = {vi: en}).
  python3 i18n.py missing [files]   # print the strings that still need a translation, as Python dict lines
  translate(src_text, name)          # used by build.py; raises if a string has no translation"""
import pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
VI = re.compile(r'[\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u024f\u0300-\u036f\u1e00-\u1eff]')
NODIA = re.compile(r'\b(Khi|khi|theo|Theo|cho|Cho|hai|Hai|sai|thi|ra|ba|con|giao|tam|Tam|nhanh|Nhanh|tung|Tung|chia|Chia|trong|Trong)\b')
ALLOW = re.compile(r"Hôpital|limaçon")  # names with accents that are not Vietnamese
def isvi(s): return VI.search(s) or NODIA.search(s)
def segments(src):
    segs = []
    note = re.search(r'<div class="note">(.*?)</div>', src, re.S)
    rest = src
    if note:
        for p in re.findall(r'<p>(.*?)</p>', note.group(1), re.S):
            if isvi(p): segs.append(p)
        rest = src.replace(note.group(0), '')
    t = re.search(r'<!--title:(.*?)-->', rest)
    if t: segs.append(t.group(1).strip()); rest = rest.replace(t.group(0), '')
    rest = rest.replace('${', '\x00').replace('}', '\x00')
    for run in re.split(r'[<>\'"`\n\x00]', rest):
        s = run.strip()
        if s and isvi(s): segs.append(s)
    out = []
    for s in segs:
        if s not in out: out.append(s)
    return out
def load(name, chapter):
    d = {}
    for f in (here / 'i18n/common.py', here / f'i18n/{chapter}/{name}.py'):
        if f.exists():
            ns = {}; exec(f.read_text(), ns); d.update(ns['EN'])
    return d
def translate(src, name, chapter):
    d = load(name, chapter); miss = [s for s in segments(src) if s not in d]
    if miss: raise SystemExit(f'{chapter}/{name}: {len(miss)} untranslated, e.g. {miss[:3]}')
    for k in sorted(d, key=len, reverse=True):
        if k in src: src = src.replace(k, d[k])
    left = [m for m in re.findall(r'[^\s<>]*' + VI.pattern + r'[^\s<>]*', re.sub(r'<!--.*?-->', '', src, flags=re.S))]
    left = [w for w in left if not ALLOW.search(w)]
    if left: raise SystemExit(f'{chapter}/{name}: Vietnamese left after translation: {left[:5]}')
    return src
if __name__ == '__main__' and sys.argv[1:2] == ['missing']:
    files = [pathlib.Path(a) for a in sys.argv[2:]] or sorted((here / 'pages').glob('chapter*/*.html'))
    for f in files:
        d = load(f.stem, f.parent.name); miss = [s for s in segments(f.read_text()) if s not in d]
        if miss:
            print(f'### {f.parent.name}/{f.stem}')
            for s in miss: print(repr(s) + ': "",')
