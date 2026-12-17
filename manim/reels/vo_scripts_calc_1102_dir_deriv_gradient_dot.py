"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1102_dir_deriv_gradient_dot.py:
Đạo hàm theo hướng và Gradient: Tích vô hướng quyết định tốc độ tăng.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Khi đứng trên một mặt cong hai biến, bạn có thể bước đi theo vô số hướng khác nhau. Nhưng làm sao tính nhanh tốc độ tăng theo bất kỳ hướng nào mà không cần tính lại từ đầu? Câu trả lời gói gọn trong một tích vô hướng với gradient!",
        "Có vô số hướng đi trên mặt cong: làm sao tính nhanh độ dốc theo mọi hướng? Chỉ cần một tích vô hướng với gradient!",
    ),
    (
        "s02_unit_vec",
        "Để công bằng khi so sánh các hướng, hướng đi phải được biểu diễn bằng một vector đơn vị u có độ dài đúng bằng một. Nếu đề bài cho một vector v bất kỳ dài hơn hoặc ngắn hơn, bước đầu tiên luôn là chuẩn hóa nó bằng cách chia cho độ dài của v.",
        "Luôn dùng vector đơn vị u (‖u‖ = 1). Nếu có vector hướng v bất kỳ: chuẩn hóa u = v / ‖v‖.",
    ),
    (
        "s03_dot_formula",
        "Khi hàm khả vi, đạo hàm theo hướng u đơn giản là tích vô hướng của gradient ép với vector u. Viết theo góc tê-ta giữa hai vector, công thức trở thành độ dài của gradient nhân cô-sin tê-ta!",
        "D_u f = ∇f · u = ‖∇f‖ · cos θ   (với θ là góc giữa ∇f và hướng đi u).",
    ),
    (
        "s04_example_grad",
        "Xét ví dụ cụ thể: ép của ích y bằng ích bình cộng hai y bình tại điểm P một một. Đạo hàm riêng theo ích là hai ích, theo y là bốn y. Thay tọa độ một một vào, ta được vector gradient bằng hai bốn, độ dài căn hai mươi xấp xỉ bốn phẩy bốn bảy.",
        "Ví dụ: f(x, y) = x² + 2y² tại P(1, 1): ∇f = (2x, 4y) = (2, 4), độ dài ‖∇f‖ = √20 ≈ 4,47.",
    ),
    (
        "s05_rotate_sweep",
        "Bây giờ hãy xoay vector đơn vị u đủ một vòng tròn quanh điểm P và theo dõi đồ thị sóng cô-sin bên dưới! Mọi giá trị độ dốc theo hướng chẳng qua chỉ là hình chiếu của gradient lên tia hướng đi u.",
        "Xoay u một vòng tròn quanh P(1, 1): độ dốc D_u f chạy đúng theo sóng hình cô-sin từ −4,47 đến +4,47!",
    ),
    (
        "s06_max_ascent",
        "Khi tê-ta bằng không độ, nghĩa là bạn bước đi cùng chiều với gradient, cô-sin bằng một và độ dốc đạt cực đại bằng căn hai mươi. Không có hướng nào khác giúp bạn leo dốc nhanh hơn!",
        "θ = 0° (cùng chiều ∇f): cos θ = 1 ⇒ tăng nhanh nhất, D_u f = +√20 ≈ +4,47.",
    ),
    (
        "s07_zero_level",
        "Khi tê-ta bằng chín mươi độ, vector u vuông góc với gradient. Cô-sin bằng không nên đạo hàm theo hướng bằng không — tức là bạn đang đi dọc theo đường mức, độ cao hoàn toàn không đổi!",
        "θ = 90° (vuông góc ∇f): cos θ = 0 ⇒ D_u f = 0 (đi dọc đường mức, không đổi độ cao).",
    ),
    (
        "s08_min_descent",
        "Khi tê-ta bằng một trăm tám mươi độ, u ngược chiều gradient. Cô-sin bằng âm một, nên độ dốc chạm mức âm nhất là âm căn hai mươi. Đây chính là hướng lao dốc nhanh nhất — nền tảng của thuật toán hạ gradient!",
        "θ = 180° (ngược chiều ∇f): cos θ = −1 ⇒ giảm nhanh nhất, D_u f = −√20 ≈ −4,47 (hướng Gradient Descent).",
    ),
    (
        "s09_check_vec",
        "Thử một hướng bất kỳ không vuông góc: lấy v bằng ba bốn, có độ dài đúng bằng năm. Chuẩn hóa thành u bằng không phẩy sáu và không phẩy tám. Nhân vô hướng với gradient hai bốn, ta nhận ngay bốn phẩy bốn — rất sát mức cực đại!",
        "Ví dụ hướng v = (3, 4), ‖v‖ = 5 ⇒ u = (0,6; 0,8) ⇒ D_u f = 2(0,6) + 4(0,8) = 4,40 (rất gần 4,47!).",
    ),
    (
        "s10_summary",
        "Tóm lại: luôn chuẩn hóa vector hướng thành độ dài một, tính gradient tại điểm xét, rồi lấy tích vô hướng. Một phép nhân nhỏ cho bạn trọn vẹn bức tranh tốc độ tăng giảm theo mọi hướng quanh điểm đó!",
        "Ghi nhớ: u = v/‖v‖ → D_u f = ∇f · u = ‖∇f‖ cos θ. Ba mốc vàng: 0° (cực đại), 90° (đường mức), 180° (cực tiểu).",
    ),
]
