#!/usr/bin/env python3
"""Idempotent fixer for answer blocks and numbered lists in lesson markdown.

1. `<details>` -> `<details markdown="1">` so kramdown renders the lists and
   paragraphs inside answer blocks.
2. kramdown ignores the first number of an ordered list, so a list typed as
   "3. ... 4. ..." renders as 1, 2. Add `{: start="3"}` right after such a list.
"""
import re
import sys

ITEM = re.compile(r'^(\d+)\.\s')


def fix(text):
    text = re.sub(r'<details>', '<details markdown="1">', text)
    lines = text.split('\n')
    out = []
    i = 0
    in_fence = False
    while i < len(lines):
        line = lines[i]
        if line.startswith('```'):
            in_fence = not in_fence
        m = None if in_fence else ITEM.match(line)
        prev_is_item = bool(out) and (ITEM.match(out[-1]) or out[-1].startswith((' ', '\t')))
        if m and not prev_is_item:
            start = int(m.group(1))
            j = i
            block = []
            while j < len(lines) and (ITEM.match(lines[j]) or (block and lines[j].startswith(('   ', '\t')) and lines[j].strip())):
                block.append(lines[j])
                j += 1
            out.extend(block)
            nxt = lines[j] if j < len(lines) else ''
            if start != 1 and not nxt.startswith('{: start='):
                out.append('{: start="%d"}' % start)
            i = j
            continue
        out.append(line)
        i += 1
    return '\n'.join(out)


for path in sys.argv[1:]:
    with open(path, encoding='utf-8') as f:
        old = f.read()
    new = fix(old)
    if new != old:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new)
        print('fixed', path)
