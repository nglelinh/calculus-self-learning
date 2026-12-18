"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0204_leibniz_linear_approx.py:
Đạo hàm cấp cao, quy tắc Leibniz cho tích (u·v)^(n) và xấp xỉ tuyến tính tính nhẩm căn bậc hai.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Không có máy tính trong tay, bạn nhẩm căn bậc hai của bốn phẩy không bốn trong đúng ba giây bằng cách nào? Chỉ cần một dòng xấp xỉ tuyến tính — và cùng lúc ta nắm luôn công thức đạo hàm cấp n siêu gọn của Leibniz!",
        "Nhẩm √4.04 trong 3 giây + Công thức Leibniz tính (u·v)^(n)!",
    ),
    (
        "s02_linear_formula",
        "Ý tưởng xấp xỉ tuyến tính cực kỳ mộc mạc: phóng to đồ thị quanh điểm ích không, đường cong duỗi thẳng thành đúng tiếp tuyến! Nên ép tại ích không cộng đenta ích xấp xỉ bằng ép ích không cộng ép phẩy ích không nhân đenta ích.",
        "f(x₀ + Δx) ≈ f(x₀) + f′(x₀)·Δx   (thay đường cong bằng tiếp tuyến!)",
    ),
    (
        "s03_sqrt_example",
        "Thử ngay với căn bậc hai của bốn phẩy không bốn! Chọn gốc đẹp ích không bằng bốn, bước nhảy đenta ích bằng không phẩy không bốn. Đạo hàm căn ích là một chia hai căn ích, tại bốn bằng một phần tư.",
        "f(x) = √x,  x₀ = 4,  Δx = 0.04  ⇒  f′(4) = 1 / (2√4) = 0.25.",
    ),
    (
        "s04_sqrt_result",
        "Nhân lại cực nhàn: hai cộng không phẩy hai lăm nhân không phẩy không bốn ra đúng hai phẩy không một! Giá trị thật của căn bốn phẩy không bốn là hai phẩy không không chín chín bảy lăm — lệch chỉ hai phần triệu!",
        "√4.04 ≈ 2 + 0.25 × 0.04 = 2.01  (giá trị thật: 2.009975 — sai 0.001%!)",
    ),
    (
        "s05_higher_deriv",
        "Giờ sang đạo hàm cấp cao: đạo hàm cấp hai đo độ cong, còn trong vật lý là gia tốc! Với những hàm tuần hoàn như sin ích hay e mũ a ích, đạo hàm cấp n lặp theo chu kỳ cực đẹp không cần tính từng bậc.",
        "Đạo hàm cấp n: (e^(ax))^(n) = aⁿ e^(ax)  •  (sin x)^(n) = sin(x + nπ/2).",
    ),
    (
        "s06_leibniz_rule",
        "Nhưng nếu gặp tích hai hàm như ích bình nhân e mũ ích và đề bắt tính đạo hàm cấp một trăm thì sao? Dùng ngay quy tắc Leibniz: giống hệt khai triển nhị thức Niu-tơn, chỉ thay số mũ bằng bậc đạo hàm!",
        "Quy tắc Leibniz:  (u·v)^(n) = Σ C(n, k) · u^(k) · v^(n−k)   (k = 0..n).",
    ),
    (
        "s07_leibniz_trick",
        "Bí kíp ăn điểm tuyệt đối khi dùng Leibniz: luôn chọn u là đa thức bậc thấp! Vì đạo hàm của ích bình chỉ sống được đến bậc hai, từ bậc ba trở đi bằng không sạch, nên tổng một trăm số hạng lập tức rút gọn còn đúng ba số hạng!",
        "Chọn u = x² (đa thức):  u′ = 2x,  u″ = 2,  u^(k) = 0 với mọi k ≥ 3!",
    ),
    (
        "s08_leibniz_calc",
        "Áp vào tính đạo hàm cấp một trăm của ích bình e mũ ích: chỉ lấy ca bằng không, một, hai! Ta được ích bình cộng hai trăm ích cộng chín nghìn chín trăm, tất cả nhân e mũ ích — xong trong ba mươi giây!",
        "(x² e^x)^(100) = [x² + 100·2x + C(100,2)·2] e^x = (x² + 200x + 9900) e^x ✓",
    ),
    (
        "s09_error_bound",
        "Lưu ý quan trọng cho xấp xỉ tuyến tính: sai số tỷ lệ với bình phương đenta ích và tỷ lệ với trị tuyệt đối đạo hàm cấp hai! Nên bước nhảy càng nhỏ hoặc đồ thị càng ít cong thì tiếp tuyến càng ôm sát.",
        "Sai số tuyến tính:  |E| ≈ ½ |f″(c)| · (Δx)²   (nhỏ đi rất nhanh khi Δx nhỏ!).",
    ),
    (
        "s10_summary",
        "Tóm lại: thuộc một dòng xấp xỉ tuyến tính để nhẩm nhanh căn và góc nhỏ, chọn đa thức làm u khi áp quy tắc Leibniz, và nhớ rằng đạo hàm cấp hai quyết định độ chính xác của phép tuyến tính hóa!",
        "Ghi nhớ: f(x₀+Δx) ≈ f(x₀)+f′(x₀)Δx • Leibniz chọn u = đa thức bậc thấp!",
    ),
]
