"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0801_taylor_remainder.py:
Phần dư Lagrange của công thức Taylor và cách chặn sai số thực tế.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Máy tính cầm tay của bạn tính sin không phẩy một hay e mũ một bằng cách nào? Không hề có bảng tra vô hạn! Nó chỉ dùng đa thức Taylor kèm một tờ giấy bảo hiểm mang tên phần dư Lagrange để biết chắc sai số nhỏ hơn bao nhiêu.",
        "Máy tính tính sin(0.1), e¹ bằng đa thức Taylor + bảo hiểm sai số Lagrange!",
    ),
    (
        "s02_taylor_def",
        "Công thức Taylor bậc en nờ quanh tâm không tách hàm ép ích thành hai phần: đa thức pi en nờ ích dễ tính, cộng với phần dư e rờ en nờ ích chứa toàn bộ sai số ta vừa bỏ quên.",
        "f(x) = Pₙ(x) + Rₙ(x)   (xấp xỉ đa thức  +  sai số còn lại).",
    ),
    (
        "s03_lagrange_form",
        "Phần dư Lagrange viết gọn đẹp như một số hạng tiếp theo của chuỗi, chỉ khác một chỗ: đạo hàm cấp en nờ cộng một không tính tại không, mà tính tại một điểm trung gian xi nằm giữa không và ích.",
        "Rₙ(x) = f⁽ⁿ⁺¹⁾(ξ) · xⁿ⁺¹ / (n + 1)!    với ξ nằm giữa 0 và x.",
    ),
    (
        "s04_bound_trick",
        "Ta không cần biết chính xác xi bằng mấy! Chỉ cần chặn trên trị tuyệt đối đạo hàm cấp en nờ cộng một bằng hằng số em mờ trên cả đoạn, là có ngay biên sai số chắc chắn.",
        "Nếu |f⁽ⁿ⁺¹⁾(ξ)| ≤ M  ⇒  |Rₙ(x)| ≤ M · |x|ⁿ⁺¹ / (n + 1)!.",
    ),
    (
        "s05_ex_sin",
        "Thử xấp xỉ sin không phẩy một bằng không phẩy một — tức đa thức bậc một. Đạo hàm mọi cấp của sin hay cos đều có trị tuyệt đối không vượt quá một, nên lấy em mờ bằng một là xong!",
        "sin(0.1) ≈ 0.1  (bậc 1): mọi đạo hàm |f⁽ᵏ⁾| ≤ 1 ⇒ lấy M = 1!",
    ),
    (
        "s06_ex_sin_err",
        "Áp dụng công thức bậc hai trở đi cho hàm sin vì số hạng bậc hai bằng không: sai số nhỏ hơn không phẩy một mũ ba chia ba giai thừa, tức khoảng một phẩy bảy nhân mười mũ trừ bốn!",
        "|sin(0.1) − 0.1| ≤ 0.1³ / 3! = 0.001 / 6 ≈ 1.67 × 10⁻⁴ ✓",
    ),
    (
        "s07_ex_e",
        "Còn với e mũ ích trên đoạn không đến một, ta biết đạo hàm mọi cấp đều là e mũ xi và nhỏ hơn ba. Chỉ cần thay ích bằng một vào biên sai số: ba chia en nờ cộng một giai thừa!",
        "Tính e ≈ Pₙ(1): vì e^ξ < 3 nên |Rₙ(1)| < 3 / (n + 1)!.",
    ),
    (
        "s08_e_precision",
        "Xem tốc độ khống chế của giai thừa: với en nờ bằng sáu, bảy giai thừa là năm nghìn không trăm bốn mươi, nên sai số đã bé hơn sáu phần mười nghìn — chỉ cần cộng bảy phân số thôi!",
        "n = 6: |R₆(1)| < 3 / 5040 ≈ 0.000595  (đúng 3 chữ số thập phân!).",
    ),
    (
        "s09_warning",
        "Lưu ý sống còn: gần tâm xấp xỉ thì sai số rớt cực nhanh nhờ lũy thừa ích nhỏ; nhưng đi càng xa tâm, ích mũ en nờ cộng một tăng vọt khiến đa thức bậc thấp bị lệch hẳn khỏi đồ thị thật!",
        "Cảnh báo: gần tâm xấp xỉ rất sát; xa tâm có thể lệch mạnh nếu bậc n thấp!",
    ),
    (
        "s10_summary",
        "Tóm lại: Taylor cho bạn công thức tính tay siêu gọn, còn phần dư Lagrange là cam kết toán học giúp bạn biết chắc mình cần lấy đến bậc mấy để đạt đúng độ chính xác mong muốn!",
        "Ghi nhớ: Pₙ(x) để tính  •  Rₙ(x) để chặn sai số & chọn đúng bậc n!",
    ),
]
