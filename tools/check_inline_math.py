#!/usr/bin/env python3
"""Check that math in the lessons reaches MathJax unchanged after the Jekyll build.
For every $...$ (and $$...$$) in contents/{vi,en}/chapter*/_posts/*.md, look for the intended TeX in the built page.
The intended TeX undoes the old tools/fix_inline_math.py escapes: \\\\\\\\ -> \\\\, \\' -> ', \\\\# -> \\#.
Usage: python3 tools/check_inline_math.py SITE_DIR [-v]   (SITE_DIR from `jekyll build -d SITE_DIR`)"""
import glob, html, re, sys, pathlib
site = pathlib.Path(sys.argv[1]); verbose = '-v' in sys.argv
INLINE = re.compile(r'(?<![\\$])\$(?!\$)((?:[^$\\\n]|\\.)+?)\$(?!\$)')
DISPLAY = re.compile(r'\$\$(.+?)\$\$', re.S)
def norm(s): return re.sub(r'\s+', '', s)
def intended(s):
    return s.replace('\\\\\\\\', '\\\\').replace("\\'", "'").replace('\\\\#', '\\#')
tot = {'inline': [0, 0], 'display': [0, 0]}; bad = {}
for f in sorted(glob.glob('contents/*/chapter*/_posts/*.md')):
    lang = f.split('/')[1]; code = re.search(r'-(\d\d_\d\d)_', f).group(1)
    pages = glob.glob(str(site / f'contents/{lang}/chapter{code[:2]}/{code}_*/index.html'))
    if len(pages) != 1: print('?? no page', f); continue
    page = html.unescape(open(pages[0]).read())
    npage = norm(page)
    src = open(f).read().split('---', 2)[2]
    src = re.sub(r'```.*?```', '', src, flags=re.S)
    disp = DISPLAY.findall(src); rest = DISPLAY.sub(' ', src)
    for kind, items, wrap in (('display', disp, '$$%s$$'), ('inline', INLINE.findall(rest), '$%s$')):
        for s in items:
            t = wrap % intended(s.strip() if kind == 'display' else s)
            tot[kind][0] += 1
            if kind == 'inline':
                ok = t in page
            else:  # kramdown writes $$..$$ as \[..\] (block) or \(..\) (inside a paragraph)
                body = norm(intended(s.strip()))
                ok = any(w % body in npage for w in ('\\[%s\\]', '\\(%s\\)', '$$%s$$'))
            if not ok:
                tot[kind][1] += 1; bad.setdefault(f, []).append(t)
for k, (n, b) in tot.items(): print(f'{k}: {n} formulas, {b} differ')
print('lessons with differences:', len(bad))
if verbose:
    for f, l in bad.items():
        print('##', f, len(l))
        for t in l[:4]: print('   ', t[:140])
