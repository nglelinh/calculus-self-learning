"""Vietnamese voiceover script for calc-0003-elementary-hyperbolic.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đa thức, mũ, logarit, lượng giác và hyperbolic — tưởng là năm thế giới hoàn toàn xa lạ, nhưng hóa ra tất cả đều chỉ là họ hàng gần xoay quanh một hàm duy nhất: e mũ x!",
        "5 họ hàm sơ cấp đều kết nối sâu sắc quanh hàm mũ eˣ!",
    ),
    (
        "s02_poly_rational",
        "Đa thức mượt mà trên toàn bộ trục số thực và dễ tính đạo hàm nhất, nhưng lại tăng vọt rất nhanh ở vô cực. Hàm phân thức thêm vào khả năng có tiệm cận đứng tại nghiệm mẫu và tiệm cận ngang khi so sánh bậc tử với bậc mẫu.",
        "Đa thức (mượt mọi nơi) • Phân thức (tiệm cận đứng & ngang).",
    ),
    (
        "s03_exp_log",
        "Cặp hàm ngược kinh điển nhất là hàm mũ e mũ x và logarit tự nhiên ln x. Mọi tốc độ tăng trưởng kép đều mang dáng dấp e mũ x, còn ln x nén những con số khổng lồ hàng tỷ tỷ xuống một thang đo nhỏ xinh dễ nhìn!",
        "eˣ và ln x là hàm ngược nhau: ln(eˣ) = x, e^(ln x) = x (x > 0).",
    ),
    (
        "s04_growth_hierarchy",
        "Cuộc đua tốc độ tiến ra vô cực khi x thật lớn luôn tuân theo một thứ bậc bất biến: logarit chậm nhất, rồi đến đa thức lũy thừa, hàm mũ vượt xa mọi đa thức, và giai thừa còn thắng cả hàm mũ!",
        "Thứ bậc tăng trưởng (x → ∞): ln x ≪ xᵏ ≪ aˣ (a > 1) ≪ n! ≪ nⁿ.",
    ),
    (
        "s05_trig_circle",
        "Hàm lượng giác sin và cos sống trên đường tròn đơn vị x bình cộng y bình bằng một. Nhờ radian thay vì độ, các công thức giới hạn và đạo hàm của sin, cos mới gọn gàng tuyệt đối không dính hệ số pi chia một trăm tám mươi!",
        "Lượng giác: cos²θ + sin²θ = 1 • Radian giúp d/dx(sin x) = cos x!",
    ),
    (
        "s06_inverse_trig",
        "Vì sin, cos, tan đều tuần hoàn nên để định nghĩa hàm ngược ta phải cắt ngắn miền xác định cho chúng đơn ánh: arcsin nhận đoạn trừ một đến một và trả góc trừ pi trên hai đến pi trên hai; còn arctan nhận cả trục số thực!",
        "Hàm ngược: arcsin ∈ [−π/2, π/2] • arccos ∈ [0, π] • arctan ∈ (−π/2, π/2).",
    ),
    (
        "s07_hyperbolic_def",
        "Hàm hyperbolic cosh và sinh trông giống lượng giác nhưng thực ra chỉ là trung bình của e mũ x và e mũ trừ x! Đường cong của một sợi dây cáp treo tự nhiên giữa hai cột điện không phải parabol — mà chính là đồ thị của hàm cosh!",
        "sinh x = (eˣ − e⁻ˣ)/2 • cosh x = (eˣ + e⁻ˣ)/2 (hình dáng dây cáp treo!).",
    ),
    (
        "s08_hyperbolic_id",
        "Nếu cos và sin thỏa mãn cos bình cộng sin bình bằng một nằm trên đường tròn, thì cosh và sinh thỏa mãn cosh bình TRỪ sinh bình bằng một — nằm gọn trên nhánh phải của đường hypebol!",
        "cosh²x − sinh²x = 1 (đường hypebol) • Đạo hàm: (sinh x)' = cosh x, (cosh x)' = sinh x!",
    ),
    (
        "s09_euler_bridge",
        "Cầu nối thần kỳ nhất toán học là công thức Euler: e mũ i x bằng cos x cộng i sin x! Chỉ cần cắm thêm số ảo i vào ruột hàm mũ, lượng giác và hyperbolic lập tức biến thành hai góc nhìn của cùng một hàm!",
        "Công thức Euler: e^(ix) = cos x + i sin x ⇒ cos x = cosh(ix)!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: nhớ thứ bậc tăng trưởng logarit nhỏ hơn đa thức nhỏ hơn hàm mũ; luôn dùng radian cho lượng giác; kiểm soát miền giá trị hàm ngược arcsin, arccos, arctan; và nhớ cosh bình trừ sinh bình bằng một!",
        "ln x ≪ xᵏ ≪ eˣ • Radian • arcsin/arctan • cosh² − sinh² = 1.",
    ),
]
