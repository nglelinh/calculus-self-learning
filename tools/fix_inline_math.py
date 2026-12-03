#!/usr/bin/env python3
"""Protect single-dollar inline math from kramdown.

kramdown only treats $$...$$ as math. Text between single dollars is ordinary
markdown, so kramdown eats backslash escapes and turns ' into a curly quote.
Inside each $...$ segment (outside $$ blocks and front matter) this script:
  \\{ \\}  -> \\lbrace \\rbrace
  \\|      -> \\Vert
  \\#      -> \\\\#      (kramdown outputs \\#)
  \\\\     -> \\\\\\\\   (kramdown outputs \\\\, a MathJax line break)
  '        -> \\'        (kramdown outputs a straight ', a prime in MathJax)
  |        -> \\vert     (a bare | turns the paragraph into a table)
Every rewrite is idempotent, so the script can be run on a file many times.
Since _plugins/inline_math_escape.rb protects $...$ at build time (and undoes these escapes first),
this script is no longer required, but running it is harmless.
Usage: python3 tools/fix_inline_math.py FILE.md...
"""
import re
import sys

PAT = re.compile(r'(?<![\\$])\$(?!\$)(?:[^$\\]|\\.)+?\$(?!\$)')
SINGLE = {'{': '\\lbrace ', '}': '\\rbrace ', '|': '\\Vert ', '#': '\\\\#', "'": "\\'"}


def fix_seg(m):
    s = m.group(0)
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == '\\':
            j = i
            while j < len(s) and s[j] == '\\':
                j += 1
            run, nxt = j - i, (s[j] if j < len(s) else '')
            if run == 1 and nxt in SINGLE:
                out.append(SINGLE[nxt])
                i = j + 1
            elif run == 2 and nxt == '#':      # already fixed \#
                out.append(s[i:j + 1])
                i = j + 1
            elif run == 2:                      # \\ line break -> \\\\
                out.append('\\' * 4)
                i = j
            else:                               # a command such as \frac, or already fixed
                out.append(s[i:j])
                i = j
        elif c == "'":
            out.append("\\'")
            i += 1
        elif c == '|':                          # a bare | makes kramdown start a table
            out.append('\\vert ')
            i += 1
        else:
            out.append(c)
            i += 1
    return ''.join(out)


def fix_text(txt):
    out, inblock, front = [], False, 0
    for line in txt.split('\n'):
        s = line.strip()
        if front < 2:
            if s == '---':
                front += 1
            out.append(line)
            continue
        if inblock:
            out.append(line)
            if s.endswith('$$'):
                inblock = False
            continue
        if s.startswith('$$'):
            out.append(line)
            if not (s.endswith('$$') and len(s) > 4):
                inblock = True
            continue
        out.append(PAT.sub(fix_seg, line))
    return '\n'.join(out)


for p in sys.argv[1:]:
    with open(p) as f:
        txt = f.read()
    new = fix_text(txt)
    if new != txt:
        with open(p, 'w') as f:
            f.write(new)
        print('fixed', p)
