#!/usr/bin/env python3
"""Copy a page from ~/teaching/interactive_math (read only) into interactives/ and strip the parts that only work
inside that site: site-nav and kit scripts, WiredKit auto-lab block, relative ../ scripts, links back to that site.
Usage: adapt_reused.py <source relative to interactive_math> <dest relative to repo root>"""
import pathlib, re, sys
src = pathlib.Path.home() / 'teaching/interactive_math' / sys.argv[1]
dst = pathlib.Path(__file__).resolve().parents[2] / sys.argv[2]
s = src.read_text()
s = re.sub(r'<script[^>]*data-wk-upgrade[^>]*>.*?</script>\s*', '', s, flags=re.S)
s = re.sub(r'<script[^>]*src="\.\./[^"]*"[^>]*></script>\s*', '', s)
s = re.sub(r'<script[^>]*polyfill\.io[^>]*></script>\s*', '', s)
s = re.sub(r'<p[^>]*>\s*<strong>🗺️ Bản đồ kiến thức:.*?</p>\s*', '', s, flags=re.S)
s = re.sub(r'.*🗺️ Bản đồ kiến thức:.*\n', '', s)
s = re.sub(r'.*href="\.\./index\.html".*\n', '', s)
s = s.replace('if (window.MathJax) {\n                MathJax.startup.promise', 'if (window.MathJax && MathJax.startup) {\n                MathJax.startup.promise')
assert 'polyfill' not in s and 'site-nav' not in s
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_text(f'<!-- Adapted from interactive_math/{sys.argv[1]} by tools/minhhoa/adapt_reused.py -->\n' + s)
print('adapted', dst)
