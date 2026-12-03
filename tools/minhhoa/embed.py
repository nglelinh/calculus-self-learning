#!/usr/bin/env python3
"""Replace "TODO Minh hoạ" comments in lessons (vi + en) with {% include interactive-frame.html %}.
Each SPEC entry: (lesson 'CC_LL', regex matching the TODO line(s), page path, vi title, en title, vi desc, en desc, height).
All TODO lines matching the regex are removed; the first becomes the include. A following placeholder sentence
("đang được xây", "sẽ được nhúng", "being built", "will be embedded") is removed too. Idempotent."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parents[2]
TODO = re.compile(r'<!-- TODO (Minh|Illustration|New illustration)')
PLACEHOLDER = re.compile(r'(đang được xây|sẽ được nhúng|being built|will be embedded)')
SPEC = [
 ('00_02', r'graph-transform', 'interactives/chapter00/graph-transform.html', 'Biến đổi đồ thị', 'Graph transformations',
  'Kéo a, b, c, d trong y = a·f(bx + c) + d và so với đồ thị gốc.', 'Drag a, b, c, d in y = a·f(bx + c) + d and compare with the original graph (UI in Vietnamese).', '700px'),
 ('01_01', r'limit-table', 'interactives/chapter01/limit-table.html', 'Bảng giá trị tiến tới a', 'A table of values approaching a',
  'Chọn hàm, xem giá trị f(x) khi x tiến tới a từ hai phía.', 'Pick a function and watch f(x) as x approaches a from both sides (UI in Vietnamese).', '640px'),
 ('01_02', r'continuity_uniform_continuity_demo|continuity_differentiability', 'interactives/chapter01/epsilon-delta.html', 'Tìm δ cho một ε', 'Finding δ for a given ε',
  'Thu nhỏ ε và xem δ lớn nhất có thể chọn.', 'Shrink ε and watch the largest admissible δ (UI in Vietnamese).', '760px'),
 ('01_05', r'continuity_differentiability', 'interactives/chapter01/epsilon-delta.html', 'Liên tục theo ε–δ', 'Continuity via ε–δ',
  'Chọn hàm bậc thang để thấy tại điểm gián đoạn không có δ nào.', 'Pick the step function to see that no δ works at a jump (UI in Vietnamese).', '760px'),
 ('01_06', r'continuity_uniform_continuity_demo', 'interactives/chapter01/epsilon-delta.html', 'Liên tục và liên tục đều', 'Continuity and uniform continuity',
  'Chọn 1/x và xem δ lớn nhất sụt về 0 khi a tiến về 0 (đồ thị bên phải).', 'Pick 1/x and watch the largest δ drop to 0 as a → 0 (right panel; UI in Vietnamese).', '760px'),
 ('02_01', r'differentiation\.html|continuity_differentiability', 'interactives/chapter02/derivative-tangent.html', 'Cát tuyến, tiếp tuyến và đồ thị f′', "Secant, tangent and the graph of f′",
  'Kéo h về 0 để cát tuyến thành tiếp tuyến; đồ thị dưới là f′.', "Drag h to 0 to turn the secant into the tangent; the lower graph is f′ (UI in Vietnamese).", '800px'),
 ('02_06', r'lhopital-limit', 'interactives/chapter02/lhopital-limit.html', "f/g và f′/g′ gần a", "f/g and f′/g′ near a",
  'Phóng to quanh a: f và g gần như hai đường thẳng.', 'Zoom in at a: f and g look like two lines (UI in Vietnamese).', '700px'),
 ('03_03', r'curve-sketch', 'interactives/chapter03/curve-sketch.html', 'Bảng biến thiên và đồ thị', 'Variation table and graph',
  'Kéo k để cực trị xuất hiện hay biến mất; bảng biến thiên cập nhật theo.', 'Drag k to create or remove extrema; the variation table follows (UI in Vietnamese).', '760px'),
 ('03_05', r'newtons_method_demo', 'interactives/chapter03/newton-method.html', 'Phương pháp Newton', "Newton's method",
  'Kéo x₀, tăng số bước và xem sai số giảm.', 'Drag x₀, add steps and watch the error shrink (UI in Vietnamese).', '700px'),
 ('03_05', r'ladder-related-rates', 'interactives/chapter03/ladder-related-rates.html', 'Cái thang trượt', 'The sliding ladder',
  'Bấm Chạy hoặc kéo chân thang; so dx/dt với dy/dt.', 'Press Run or drag the foot of the ladder; compare dx/dt with dy/dt (UI in Vietnamese).', '700px'),
]
EXTRA = root / 'tools/minhhoa/embeds_more.py'
if EXTRA.exists(): exec(EXTRA.read_text())
only = set(sys.argv[1:])
for les, rx, path, tvi, ten, dvi, den, h in SPEC:
    if only and les[:2] not in only: continue
    assert (root / path).exists(), path
    cc = les[:2]
    for lang, t, d in (('vi', tvi, dvi), ('en', ten, den)):
        files = sorted((root / f'contents/{lang}/chapter{cc}/_posts').glob(f'*-{les}_*.md'))
        if len(files) != 1: print('!! lesson not found', lang, les); continue
        f = files[0]; lines = f.read_text().split('\n')
        inc = f'{{% include interactive-frame.html path="{path}" title="{t}" description="{d}" height="{h}" %}}'
        idx = [i for i, l in enumerate(lines) if TODO.search(l) and re.search(rx, l)]
        if not idx:
            print('-- done/none', lang, les, rx) if inc not in lines else None; continue
        out, skip_ph = [], False
        for i, l in enumerate(lines):
            if i in idx:
                if i == idx[0]: out.append(inc)
                skip_ph = True; continue
            if skip_ph:
                if l.strip() == '' : out.append(l); continue
                skip_ph = False
                if PLACEHOLDER.search(l) and not l.startswith('#') and not l.startswith('<'): continue
            out.append(l)
        txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(out))
        f.write_text(txt); print('ok', lang, f.name, path)
