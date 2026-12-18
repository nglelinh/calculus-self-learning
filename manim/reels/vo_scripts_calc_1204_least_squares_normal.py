"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1204_least_squares_normal.py:
Bình phương tối thiểu & hồi quy tuyến tính — đạo hàm riêng ∇L = 0, tâm khối (x̄, ȳ) và phương trình chuẩn AᵀAx = Aᵀb.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao vẽ một đường thẳng khớp nhất đi qua cả trăm điểm dữ liệu thực tế? Bí mật đằng sau hồi quy tuyến tính và học máy chỉ là một bài toán tìm cực tiểu hàm hai biến bằng đạo hàm riêng!",
        "Hồi quy tuyến tính = tối thiểu hóa hàm 2 biến L(a, b) bằng ∇L = 0!",
    ),
    (
        "s02_residual_loss",
        "Với mỗi điểm dữ liệu ích i y i, sai số dọc giữa điểm thật và đường thẳng y bằng a ích cộng bê là rờ i bằng y i trừ a ích i trừ bê. Ta bình phương các sai số đó rồi cộng lại thành hàm mất mát e lờ a bê!",
        "Hàm mất mát:  L(a, b) = Σ ( yᵢ − (a xᵢ + b) )²   (tổng bình phương phần dư).",
    ),
    (
        "s03_why_square",
        "Tại sao dùng bình phương thay vì trị tuyệt đối? Vì hai lý do vàng: thứ nhất, bình phương trơn mượt khả vi khắp nơi để lấy đạo hàm bằng không; thứ hai, nó phạt nặng các sai số lớn!",
        "Tại sao bình phương? (1) Trơn, khả vi dễ giải ∇L = 0 • (2) Phạt mạnh sai số lớn!",
    ),
    (
        "s04_grad_zero",
        "Muốn tìm a và bê tối ưu, ta chỉ cần đặt hai đạo hàm riêng của e lờ theo a và theo bê bằng không! Đây chính là hệ phương trình tuyến tính hai ẩn cực kỳ gọn gàng.",
        "Điều kiện cực tiểu:  ∂L/∂b = 0   và   ∂L/∂a = 0  (hệ tuyến tính 2 ẩn!).",
    ),
    (
        "s05_centroid_pass",
        "Điều kỳ diệu ngay ở phương trình đầu tiên đê e lờ theo đê bê bằng không: rút gọn xong ta thấy đường thẳng hồi quy tốt nhất LUÔN đi qua đúng tâm khối ích ngang y ngang của đám mây dữ liệu!",
        "Từ ∂L/∂b = 0  ⇒  ȳ = a·x̄ + b  (đường hồi quy LUÔN đi qua tâm khối (x̄, ȳ)!).",
    ),
    (
        "s06_slope_formula",
        "Thay bê bằng y ngang trừ a ích ngang vào phương trình thứ hai, ta chốt được công thức độ dốc kinh điển: a bằng tổng tích độ lệch chia tổng bình phương độ lệch của ích — tức hiệp phương sai chia phương sai!",
        "a = Σ (xᵢ − x̄)(yᵢ − ȳ) / Σ (xᵢ − x̄)²   =   Cov(x, y) / Var(x)!",
    ),
    (
        "s07_example_3pts",
        "Thử nhanh với ba điểm: một hai, hai ba và ba năm. Tâm khối là hai và mười phần ba. Tính độ lệch ích trừ hai là âm một, không, một — ra ngay độ dốc a bằng một phẩy năm và hệ số chặn bê bằng một phần ba!",
        "3 điểm (1,2), (2,3), (3,5): x̄ = 2, ȳ = 10/3  ⇒  a = 3/2,  b = 1/3!",
    ),
    (
        "s08_normal_eq",
        "Khi có nhiều biến đầu vào hơn, toàn bộ bài toán bình phương tối thiểu thu gọn thành đúng một phương trình ma trận huyền thoại: a chuyển vị nhân a nhân ích bằng a chuyển vị nhân bê — gọi là phương trình chuẩn!",
        "Tổng quát nhiều biến (Normal Equation):  Aᵀ A · θ  =  Aᵀ y!",
    ),
    (
        "s09_convex_guarantee",
        "Điểm yên tâm tuyệt đối: hàm mất mát bình phương tối thiểu là một mặt bát lồi hoàn hảo! Vì vậy điểm dừng tìm được từ gradient bằng không chắc chắn là cực tiểu toàn cục duy nhất!",
        "L(a, b) là hàm LỒI ⇒ nghiệm ∇L = 0 chắc chắn là CỰC TIỂU TOÀN CỤC!",
    ),
    (
        "s10_summary",
        "Tóm lại: bình phương tối thiểu là cầu nối tuyệt đẹp giữa giải tích nhiều biến và khoa học dữ liệu — nhớ tổng bình phương phần dư, đi qua tâm khối và phương trình chuẩn a chuyển vị a!",
        "Ghi nhớ: min Σ(yᵢ−ŷᵢ)² → đi qua (x̄, ȳ) • a = Cov/Var • AᵀAθ = Aᵀy!",
    ),
]
