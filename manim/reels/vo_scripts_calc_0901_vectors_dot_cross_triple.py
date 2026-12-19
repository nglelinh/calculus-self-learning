"""Vietnamese voiceover script for calc-0901-vectors-dot-cross-triple.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao trên cùng hai vectơ u và v trong không gian, có lúc ta nhân ra một con số vô hướng, có lúc lại ra hẳn một vectơ mới vuông góc với cả hai? Ba phép tích của vectơ chính là hộp dụng cụ hình học vạn năng của giải tích ba chiều!",
        "Tích vô hướng, tích có hướng & tích hỗn tạp — bộ ba hình học 3D vạn năng!",
    ),
    (
        "s02_dot_product",
        "Tích vô hướng u chấm v bằng độ dài u nhân độ dài v nhân cos góc xen giữa. Kết quả là một số thực đo mức độ cùng hướng: dương khi góc nhọn, bằng không khi vuông góc, và âm khi hai vectơ quay ngược chiều nhau!",
        "Tích vô hướng: u · v = |u||v| cos θ — bằng 0 khi hai vectơ vuông góc!",
    ),
    (
        "s03_projection",
        "Ứng dụng thực tế nhất của tích vô hướng là tìm hình chiếu của vectơ v lên phương u. Độ dài bóng chiếu có dấu là u chấm v chia độ dài u; còn công cơ học lực F thực hiện dọc quãng đường d chính là tích vô hướng F chấm d!",
        "Hình chiếu: proj_u(v) = [(u·v)/|u|²] u • Công cơ học: W = F · d.",
    ),
    (
        "s04_cross_product",
        "Tích có hướng u nhân v chỉ sống trong không gian ba chiều và trả về một vectơ mới vuông góc với cả u lẫn v. Chiều của nó tuân theo quy tắc bàn tay phải: khép ngón tay từ u sang v, ngón cái chỉ chiều của tích có hướng!",
        "Tích có hướng u × v: vuông góc cả u, v theo quy tắc bàn tay phải!",
    ),
    (
        "s05_anticommute",
        "Cẩn thận thứ tự! Tích có hướng không giao hoán mà phản giao hoán: v nhân u bằng trừ của u nhân v. Còn độ dài của u nhân v bằng đúng diện tích hình bình hành dựng trên u và v — chia đôi sẽ ra diện tích tam giác!",
        "Phản giao hoán: v × u = −(u × v) • |u × v| = diện tích hình bình hành!",
    ),
    (
        "s06_torque",
        "Trong cơ học, khi bạn dùng cờ lê siết bu lông, mômen lực tau bằng vectơ cánh tay đòn r nhân có hướng với lực F. Kéo vuông góc với cờ lê cho sin chín mươi độ bằng một nên đạt mômen xoắn cực đại!",
        "Mômen lực: τ = r × F — kéo vuông góc (θ = 90°) đạt lực vặn cực đại!",
    ),
    (
        "s07_triple_product",
        "Phối hợp cả hai phép toán ta có tích hỗn tạp: u nhân có hướng v rồi chấm với w. Theo hình học, trị tuyệt đối của con số này chính là thể tích khối hộp nghiêng dựng bởi ba cạnh u, v, w — và bằng đúng trị tuyệt đối định thức ba nhân ba!",
        "Tích hỗn tạp: |(u × v) · w| = |det([u, v, w])| = thể tích hình hộp!",
    ),
    (
        "s08_coplanarity",
        "Hệ quả cực nhanh: nếu ba vectơ u, v, w cùng nằm trên một mặt phẳng thì khối hộp bị ép dẹt thành thể tích bằng không. Vì vậy, kiểm tra tích hỗn tạp bằng không là cách gọn nhất để chứng minh bốn điểm đồng phẳng!",
        "Đồng phẳng ⇔ (u × v) · w = 0 (khối hộp bị ép dẹt, thể tích = 0!).",
    ),
    (
        "s09_choose_tool",
        "Mẹo chọn nhanh phép toán: cần tìm góc, kiểm tra vuông góc hay chiếu bóng thì dùng tích vô hướng. Cần dựng vectơ pháp tuyến, tính diện tích hay mômen lực thì dùng tích có hướng. Cần thể tích khối hộp hay đồng phẳng thì dùng tích hỗn tạp!",
        "Góc/vuông góc → u·v • Pháp tuyến/diện tích → u×v • Thể tích → (u×v)·w.",
    ),
    (
        "s10_summary",
        "Một hệ thống ký hiệu cực kỳ chặt chẽ: tích vô hướng đo góc, tích có hướng đo diện tích có hướng, và tích hỗn tạp đo thể tích có hướng. Đó chính là nền móng để viết phương trình đường thẳng và mặt phẳng trong không gian!",
        "u·v (số, góc) • u×v (vectơ, diện tích) • (u×v)·w (số, thể tích).",
    ),
]
