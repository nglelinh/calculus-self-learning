"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1404_potential_function.py:
Trường bảo toàn — phép thử ∂Q/∂x = ∂P/∂y, dựng hàm thế φ(x, y) và bẫy lỗ hổng gốc tọa độ.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tính tích phân đường dọc theo một đường cong ngoằn ngoèo dài cả trang giấy? Khoan đã! Nếu trường ép là trường bảo toàn, toàn bộ công sức tích phân biến thành đúng một phép trừ hai đầu mút!",
        "Trường bảo toàn: tích phân đường ngoằn ngoèo = φ(B) − φ(A)!",
    ),
    (
        "s02_def_cons",
        "Một trường véc-tơ ép bằng pi và quy được gọi là bảo toàn nếu tồn tại hàm thế vô hướng phi sao cho ép bằng gradient của phi — nghĩa là pi bằng phi ích và quy bằng phi y.",
        "Bảo toàn ⇔ ∃ φ(x, y):  F = ∇φ  (P = ∂φ/∂x,  Q = ∂φ/∂y).",
    ),
    (
        "s03_curl_test",
        "Trên mặt phẳng không có lỗ thủng, cách kiểm tra nhanh nhất là đạo hàm chéo: xem đạo hàm quy theo ích có bằng đạo hàm pi theo y hay không. Bằng nhau thì đi tiếp, khác nhau thì dừng ngay!",
        "Phép thử nhanh (2D): ∂Q/∂x = ∂P/∂y  (trên miền đơn liên!).",
    ),
    (
        "s04_example_setup",
        "Thử ngay với trường ép có pi bằng hai ích y cộng một, và quy bằng ích bình cộng ba y bình. Đạo hàm quy theo ích bằng hai ích; đạo hàm pi theo y cũng bằng hai ích — khớp hoàn toàn!",
        "P = 2xy + 1,  Q = x² + 3y²  ⇒  ∂Q/∂x = 2x = ∂P/∂y  ✓",
    ),
    (
        "s05_build_step1",
        "Cách dựng hàm thế rất gọn: bước một, lấy tích phân pi theo ích nhưng nhớ cộng hằng số phụ thuộc y là hát y, chứ không phải hằng số xê thông thường!",
        "Bước 1: φ(x, y) = ∫(2xy + 1) dx = x²y + x + h(y)  (NHỚ h(y)!).",
    ),
    (
        "s06_build_step2",
        "Bước hai, lấy đạo hàm kết quả vừa có theo y rồi ép bằng quy. Ta được ích bình cộng hát phẩy y bằng ích bình cộng ba y bình — rút gọn ngay ra hát phẩy y bằng ba y bình!",
        "Bước 2: ∂φ/∂y = x² + h′(y) = x² + 3y²  ⇒  h′(y) = 3y²!",
    ),
    (
        "s07_build_step3",
        "Bước ba, lấy nguyên hàm hát phẩy y để được hát y bằng y mũ ba cộng xê. Ráp lại ta có hàm thế hoàn chỉnh: phi ích y bằng ích bình y cộng ích cộng y mũ ba cộng xê!",
        "Bước 3: h(y) = y³ + C  ⇒  φ(x, y) = x²y + x + y³ + C ✓",
    ),
    (
        "s08_ftc_line",
        "Giờ thì tích phân đường từ điểm không không đến điểm một hai dọc bất kỳ đường cong nào cũng chỉ là lấy phi một hai trừ phi không không — ra đúng mười một trong đúng ba giây!",
        "∫_C F·dr = φ(1, 2) − φ(0, 0) = (2 + 1 + 8) − 0 = 11!",
    ),
    (
        "s09_hole_trap",
        "Nhưng đừng quên cái bẫy tôpô nổi tiếng: trường xoáy trừ y chia rờ bình, ích chia rờ bình thỏa mãn đạo hàm chéo bằng nhau khắp nơi trừ gốc tọa độ — nhưng tích phân vòng quanh gốc lại bằng hai pi khác không!",
        "BẪY lỗ hổng: (−y/r², x/r²) có ∂Q/∂x = ∂P/∂y nhưng ∮ = 2π ≠ 0!",
    ),
    (
        "s10_summary",
        "Tóm lại: kiểm tra đạo hàm chéo trên miền đơn liên, dựng hàm thế bằng tích phân rồi nhớ hát y, và chốt tích phân đường chỉ bằng đúng hiệu phi điểm cuối trừ phi điểm đầu!",
        "Ghi nhớ: Kiểm tra chéo (miền đơn liên) → Dựng φ (nhớ h(y)) → φ(B) − φ(A)!",
    ),
]
