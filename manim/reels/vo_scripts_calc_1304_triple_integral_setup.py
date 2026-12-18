"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1304_triple_integral_setup.py:
Lập cận tích phân ba — quy trình 2 bước (bắn tia tìm sàn/trần + chiếu xuống mặt phẳng) với tứ diện.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Ba dấu tích phân lồng nhau nhìn có vẻ đáng sợ, nhưng thật ra bạn chỉ cần đúng hai bước: bắn một tia xuyên từ sàn lên trần khối để chốt cận trong cùng, rồi chiếu bóng khối xuống mặt phẳng để đưa về tích phân kép!",
        "Tích phân ba = (1) Bắn tia tìm sàn → trần  +  (2) Chiếu bóng thành tích phân kép!",
    ),
    (
        "s02_two_steps",
        "Hãy luôn tách tích phân ba theo thứ tự đê zét trước thành hai tầng riêng biệt: tầng trong là tích phân theo zét từ mặt sàn u một đến mặt trần u hai; tầng ngoài là tích phân kép trên hình chiếu đê dưới mặt phẳng ô ích y!",
        "∭_E f dV = ∬_D [ ∫_{u₁(x,y)}^{u₂(x,y)} f(x, y, z) dz ] dA.",
    ),
    (
        "s03_tetrahedron_setup",
        "Thực chiến ngay với khối tứ diện E giới hạn bởi ba mặt phẳng tọa độ ích bằng không, y bằng không, zét bằng không và mặt phẳng nghiêng ích cộng y cộng zét bằng một!",
        "Khối tứ diện E: x ≥ 0, y ≥ 0, z ≥ 0  và  x + y + z ≤ 1.",
    ),
    (
        "s04_step1_ray",
        "Bước một, đứng ở điểm ích y bất kỳ và bắn tia thẳng đứng song song trục zét: tia đi vào khối qua mặt sàn zét bằng không, và chui ra khỏi khối qua mặt trần zét bằng một trừ ích trừ y!",
        "Bước 1 (bắn tia theo z): sàn z = 0  →  trần z = 1 − x − y!",
    ),
    (
        "s05_step2_shadow",
        "Bước hai, chiếu toàn bộ tứ diện xuống mặt phẳng ô ích y bằng cách cho zét bằng không vào mặt nghiêng: bóng đổ ra là tam giác phẳng giới hạn bởi ích bằng không, y bằng không và đường thẳng ích cộng y bằng một!",
        "Bước 2 (chiếu bóng z = 0): tam giác D với x ≥ 0, y ≥ 0, x + y ≤ 1!",
    ),
    (
        "s06_write_limits",
        "Viết đủ sáu cận từ ngoài vào trong: ích chạy từ không đến một; với mỗi ích, y chạy từ không đến một trừ ích; và với mỗi ích y, zét chạy từ không đến một trừ ích trừ y — cực kỳ logic!",
        "∫₀¹ ∫₀^{1−x} ∫₀^{1−x−y} f(x, y, z) dz dy dx   (từ ngoài vào trong!).",
    ),
    (
        "s07_volume_check",
        "Thử thay hàm ép bằng một để tính thể tích tứ diện: tích phân trong ra một trừ ích trừ y; lấy tiếp theo y rồi theo ích ra đúng một phần sáu — khớp hoàn toàn với một phần ba đáy nhân cao!",
        "Thể tích tứ diện: ∫₀¹ ∫₀^{1−x} (1 − x − y) dy dx = 1/6  ✓",
    ),
    (
        "s08_golden_rule",
        "Quy tắc vàng chống sai biến khi lập cận: cận ngoài cùng PHẢI là hai hằng số; cận ở giữa chỉ được chứa biến ngoài cùng; cận trong cùng mới được chứa cả hai biến còn lại!",
        "Kiểm tra nhanh cận: Ngoài (hằng số) → Giữa (1 biến) → Trong (2 biến)!",
    ),
    (
        "s09_choose_axis",
        "Mẹo nâng cao: không bắt buộc lúc nào cũng tích phân theo zét trước! Nếu khối bị kẹp giữa hai mặt dạng y bằng hát ích zét, hãy bắn tia theo trục y trước rồi chiếu xuống mặt phẳng ô ích zét!",
        "Mẹo: nếu khối gọn theo x hoặc y (ví dụ y = x² + z²) → bắn tia theo trục đó trước!",
    ),
    (
        "s10_summary",
        "Tóm lại: gặp tích phân ba đừng vẽ hình ba chiều quá cầu kỳ — chỉ cần bắn tia tìm sàn trần, chiếu bóng về tích phân kép và kiểm tra luật cận hằng số ở ngoài cùng!",
        "Ghi nhớ: Bắn tia (sàn → trần) → Chiếu bóng (2D) → Cận ngoài cùng là hằng số!",
    ),
]
