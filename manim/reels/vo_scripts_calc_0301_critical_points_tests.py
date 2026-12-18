"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0301_critical_points_tests.py:
Tính đơn điệu và cực trị — điểm tới hạn, đạo hàm cấp 1 và đạo hàm cấp 2.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đạo hàm tại không bằng không, nhưng không phải cực trị! Tại điểm nhọn của trị tuyệt đối ích, đạo hàm không tồn tại, nhưng lại là cực tiểu! Đây là lý do bạn bắt buộc phải phân biệt rạch ròi giữa điểm tới hạn và cực trị thật sự.",
        "f′(0) = 0 chưa chắc là cực trị (x³)! f′(0) không tồn tại vẫn có thể là cực tiểu (|x|)!",
    ),
    (
        "s02_critical_def",
        "Điểm tới hạn của hàm ép gồm hai nhóm: nhóm một là nơi đạo hàm ép phẩy bằng không — tiếp tuyến nằm ngang; nhóm hai là nơi đạo hàm ép phẩy không tồn tại — điểm nhọn, điểm gãy hoặc tiếp tuyến thẳng đứng.",
        "Điểm tới hạn: (1) f′(x₀) = 0 (tiếp tuyến ngang)  HOẶC  (2) f′(x₀) không tồn tại!",
    ),
    (
        "s03_not_extrema",
        "Nhớ kỹ: điểm tới hạn chỉ là danh sách ứng viên, chưa phải đáp số cuối cùng! Ví dụ với hàm ép bằng ích mũ ba, đạo hàm tại không bằng không nhưng đồ thị vẫn tăng đều từ âm sang dương — không hề có đỉnh hay đáy nào cả.",
        "Phản ví dụ kinh điển: f(x) = x³ có f′(0) = 0 nhưng f′(x) = 3x² ≥ 0 ⇒ KHÔNG có cực trị!",
    ),
    (
        "s04_first_deriv",
        "Để chốt hạ cực trị chắc chắn một trăm phần trăm, hãy dùng tiêu chuẩn đạo hàm cấp một — tức xét dấu ép phẩy hai bên điểm tới hạn. Từ dương sang âm là cực đại; từ âm sang dương là cực tiểu; không đổi dấu thì không phải cực trị.",
        "Tiêu chuẩn cấp 1 (luôn dùng được):  + → − : CỰC ĐẠI  •  − → + : CỰC TIỂU  •  không đổi : loại!",
    ),
    (
        "s05_cusp_ex",
        "Thử với hàm trị tuyệt đối ích tại không: bên trái độ dốc bằng âm một, bên phải độ dốc nhảy sang dương một. Dù đạo hàm tại không không tồn tại, dấu vẫn đổi từ âm sang dương — kết luận ngay cực tiểu!",
        "Ví dụ |x| tại x = 0: bên trái f′ = −1, bên phải f′ = +1  ⇒  đổi − → +  ⇒  CỰC TIỂU ✓",
    ),
    (
        "s06_second_deriv",
        "Khi đạo hàm tại điểm dừng bằng không và bạn tính được đạo hàm cấp hai dễ dàng, hãy dùng mẹo nhanh cấp hai: ép hai phẩy dương là đáy bát cực tiểu; ép hai phẩy âm là đỉnh vòm cực đại.",
        "Tiêu chuẩn cấp 2 (nhanh): tại f′(x₀) = 0,  f″ > 0 ⇒ CỰC TIỂU  •  f″ < 0 ⇒ CỰC ĐẠI.",
    ),
    (
        "s07_d2_zero",
        "Cẩn thận bẫy lớn nhất của tiêu chuẩn cấp hai: khi ép hai phẩy bằng không, nó hoàn toàn bất lực! Hàm ích mũ bốn cho cực tiểu, hàm trừ ích mũ bốn cho cực đại, còn ích mũ ba lại không có cực trị — cả ba đều có ép hai phẩy tại không bằng không.",
        "BẪY f″(x₀) = 0: x⁴ (min), −x⁴ (max), x³ (không có) đều có f″(0) = 0! Quay về xét dấu f′.",
    ),
    (
        "s08_monotone_gap",
        "Còn một bẫy nữa về tính đơn điệu: nếu hàm chỉ bị ngắt bởi tiệm cận đứng như một phần ích, tuyệt đối không viết hàm giảm trên hợp hai khoảng âm vô cùng đến không và không đến dương vô cùng! Hãy ghi giảm trên từng khoảng riêng biệt.",
        "BẪY khoảng đơn điệu: f(x) = 1/x giảm trên (−∞, 0) VÀ (0, +∞) — KHÔNG viết (−∞, 0) ∪ (0, +∞)!",
    ),
    (
        "s09_checklist",
        "Quy trình chuẩn ba bước không bao giờ mất điểm: tìm đủ cả hai loại điểm tới hạn, lập bảng xét dấu ép phẩy hai bên, và luôn kết luận đơn điệu trên từng khoảng rời nhau.",
        "3 bước chuẩn: (1) Đủ f′ = 0 & không tồn tại → (2) Bảng xét dấu f′ → (3) Từng khoảng rời!",
    ),
    (
        "s10_summary",
        "Tóm lại: xét dấu đạo hàm cấp một là vũ khí an toàn tuyệt đối cho mọi bài toán cực trị. Đạo hàm cấp hai rất nhanh, nhưng hễ bằng không thì quay về xét dấu ngay!",
        "Ghi nhớ: xét dấu f′ luôn đúng; f″ nhanh nhưng f″ = 0 thì phải quay lại xét dấu f′!",
    ),
]
