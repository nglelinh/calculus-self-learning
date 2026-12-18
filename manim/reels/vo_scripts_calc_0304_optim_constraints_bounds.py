"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0304_optim_constraints_bounds.py:
Bài toán tối ưu một biến: Quy trình bốn bước và cái bẫy điểm biên.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao dùng đúng một trăm hai mươi mét dây lưới để rào một khu vườn chữ nhật sát bờ tường sao cho diện tích lớn nhất? Bài toán tối ưu một biến luôn có một quy trình bốn bước cực kỳ gọn gàng — và một cái bẫy điểm biên rất nhiều người quên kiểm tra!",
        "120 m dây lưới rào khu vườn chữ nhật sát tường: chọn chiều nào để diện tích lớn nhất? Quy trình 4 bước và cái bẫy điểm biên!",
    ),
    (
        "s02_model",
        "Bước một: mô hình hóa. Gọi chiều rộng vuông góc với tường là ích, thì chiều dài song song với tường là y bằng một trăm hai mươi trừ hai ích. Khi đó diện tích cần tối đa hóa là A của ích bằng ích nhân một trăm hai mươi trừ hai ích.",
        "Bước 1 — Mô hình hóa: rộng x, dài y = 120 − 2x ⇒ A(x) = x(120 − 2x) = 120x − 2x².",
    ),
    (
        "s03_domain",
        "Bước hai: xác định miền khả thi! Chiều rộng ích không thể âm, và chiều dài cũng không âm, nên ích phải nằm trong đoạn đóng từ không đến sáu mươi. Đừng bao giờ bỏ qua miền xác định — vì nó quyết định giới hạn tìm kiếm.",
        "Bước 2 — Miền khả thi: x ≥ 0 và 120 − 2x ≥ 0 ⇒ x ∈ [0, 60].",
    ),
    (
        "s04_critical",
        "Bước ba: lấy đạo hàm và tìm điểm tới hạn. A phẩy của ích bằng một trăm hai mươi trừ bốn ích. Cho A phẩy bằng không, ta thu được đúng một điểm dừng bên trong miền: ích bằng ba mươi mét, tương ứng chiều dài y bằng sáu mươi mét.",
        "Bước 3 — Điểm tới hạn: A′(x) = 120 − 4x = 0 ⇒ x = 30 m (y = 60 m).",
    ),
    (
        "s05_curve_peak",
        "Nhìn trên đồ thị parabol úp ngược A của ích: khi ích nhỏ hơn ba mươi, đạo hàm dương nên diện tích tăng dần; vượt qua ba mươi, đạo hàm âm nên diện tích tụt xuống. Đỉnh duy nhất nằm ngay tại ích bằng ba mươi với diện tích một nghìn tám trăm mét vuông.",
        "A′(x) > 0 khi x < 30, A′(x) < 0 khi x > 30 ⇒ cực đại tại x = 30 m với A(30) = 1 800 m².",
    ),
    (
        "s06_second_deriv",
        "Ta cũng kiểm tra nhanh bằng đạo hàm cấp hai: A hai phẩy luôn bằng âm bốn, nhỏ hơn không trên toàn miền. Vì đồ thị lõm xuống ở mọi nơi, điểm dừng ích bằng ba mươi chắc chắn là cực đại toàn cục.",
        "Kiểm tra nhanh: A″(x) = −4 < 0 ⇒ đồ thị lõm xuống toàn miền, x = 30 là cực đại duy nhất.",
    ),
    (
        "s07_boundary_check",
        "Bước bốn: luôn so sánh với hai đầu mút của đoạn đóng! Ở bài này, tại ích bằng không và ích bằng sáu mươi, mảnh vườn bị ép bẹt nên diện tích đều bằng không. Vậy một nghìn tám trăm mét vuông thực sự là giá trị lớn nhất.",
        "Bước 4 — So sánh biên: A(0) = 0  |  A(30) = 1 800  |  A(60) = 0 ⇒ max = 1 800 m².",
    ),
    (
        "s08_trap_intro",
        "Thế nhưng đừng chủ quan! Với nhiều hàm khác trên đoạn đóng, chỗ có đạo hàm bằng không chưa chắc đã là người chiến thắng. Giá trị lớn nhất hoặc nhỏ nhất rất hay ẩn nấp ngay tại một trong hai đầu mút!",
        "Cái bẫy thường gặp: điểm dừng f′(x) = 0 chưa chắc là cực trị toàn cục trên đoạn đóng [a, b]!",
    ),
    (
        "s09_trap_example",
        "Xét hàm bậc ba g của ích bằng ích mũ ba trừ ba ích bình cộng hai trên đoạn từ không đến bốn. Tại ích bằng hai, g phẩy bằng không nhưng chỉ là đáy cục bộ bằng âm hai. Khi đi tiếp tới biên phải ích bằng bốn, đồ thị vọt lên tận mười tám!",
        "Ví dụ: g(x) = x³ − 3x² + 2 trên [0, 4]: g(0) = 2, g(2) = −2 (cực tiểu), nhưng max tại biên g(4) = 18!",
    ),
    (
        "s10_summary",
        "Tóm lại quy trình bốn bước bất biến cho tối ưu một biến: mô hình hóa hàm mục tiêu, khóa chặt miền khả thi, giải đạo hàm bằng không tìm điểm tới hạn, rồi lập bảng so sánh cả điểm tới hạn lẫn hai biên.",
        "4 bước tối ưu: (1) Lập hàm → (2) Khóa miền → (3) Giải f′ = 0 → (4) So sánh điểm dừng & biên!",
    ),
]
