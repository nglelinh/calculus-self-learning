#!/usr/bin/env python3
"""Combine screenshots into one contact sheet: grid.py out.png a.png b.png ..."""
import sys
from PIL import Image
ims = [Image.open(p).convert('RGB') for p in sys.argv[2:]]
w, h = 900, 760; cols = 2; rows = (len(ims) + 1) // 2
sheet = Image.new('RGB', (w * cols, h * rows), 'white')
for i, im in enumerate(ims):
    sheet.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
sheet.save(sys.argv[1])
