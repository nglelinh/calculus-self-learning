"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0504_trig_sub_strategy.py:
Đổi biến lượng giác cho tích phân chứa căn √(a² − x²), √(a² + x²), √(x² − a²).

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Gặp căn bậc hai của a bình trừ ích bình hay ích bình cộng a bình trong tích phân là nhiều bạn rối ngay! Thực ra chỉ cần nhớ đúng ba phép đổi biến lượng giác và một tam giác vuông — mọi dấu căn tự động biến mất!",
        "Gặp √(a² − x²), √(a² + x²), √(x² − a²)? 3 phép thế phá sạch dấu căn!",
    ),
    (
        "s02_three_forms",
        "Ba dạng căn gắn liền với ba hằng đẳng thức lượng giác cơ bản nhất: một trừ sin bình bằng cos bình; một cộng tan bình bằng một phần cos bình; và sec bình trừ một bằng tan bình.",
        "1 − sin²θ = cos²θ   •   1 + tan²θ = sec²θ   •   sec²θ − 1 = tan²θ.",
    ),
    (
        "s03_map_table",
        "Ghép cặp ngay để thuộc lòng trong năm giây: thấy a bình trừ ích bình đặt ích bằng a sin tê-ta; thấy a bình cộng ích bình đặt a tan tê-ta; thấy ích bình trừ a bình đặt a sec tê-ta!",
        "√(a²−x²) → x = a sin θ  •  √(a²+x²) → x = a tan θ  •  √(x²−a²) → x = a sec θ.",
    ),
    (
        "s04_dont_forget_dx",
        "Đừng bao giờ quên đổi luôn đê ích! Đặt ích bằng a sin tê-ta thì đê ích bằng a cos tê-ta đê tê-ta; rất nhiều bạn rút gọn căn cực đẹp nhưng quên nhân đê ích nên sai ngay kết quả.",
        "BẪY kinh điển: đừng quên đổi dx! (x = a sin θ ⇒ dx = a cos θ dθ).",
    ),
    (
        "s05_example_setup",
        "Thử giải tích phân căn của bốn trừ ích bình: ở đây a bằng hai, nên ta đặt ích bằng hai sin tê-ta, với tê-ta nằm từ trừ pi trên hai đến pi trên hai để cos tê-ta không âm.",
        "∫ √(4 − x²) dx: đặt x = 2 sin θ, θ ∈ [−π/2, π/2] ⇒ cos θ ≥ 0!",
    ),
    (
        "s06_example_simplify",
        "Khi thay vào, căn của bốn trừ bốn sin bình biến thành hai cos tê-ta; nhân thêm đê ích bằng hai cos tê-ta đê tê-ta, cả tích phân gọn lỏn thành bốn lần tích phân cos bình tê-ta!",
        "√(4 − 4sin²θ) · 2cos θ dθ  =  4 ∫ cos²θ dθ  =  2 ∫ (1 + cos 2θ) dθ.",
    ),
    (
        "s07_example_integrate",
        "Hạ bậc xong lấy nguyên hàm cực dễ: được hai tê-ta cộng sin hai tê-ta cộng xê, tức hai tê-ta cộng hai sin tê-ta nhân cos tê-ta cộng xê.",
        "= 2θ + sin 2θ + C  =  2θ + 2 sin θ cos θ + C.",
    ),
    (
        "s08_triangle_back",
        "Bí quyết trả về biến ích không bao giờ sai: vẽ ngay tam giác vuông có sin tê-ta bằng ích chia hai! Cạnh đối là ích, cạnh huyền là hai, suy ra cạnh kề là căn bốn trừ ích bình — đọc thẳng cos tê-ta!",
        "Tam giác vuông: sin θ = x/2 ⇒ cos θ = √(4 − x²)/2 ⇒ đọc thẳng về x!",
    ),
    (
        "s09_trig_power_tip",
        "Mẹo phụ cực nhanh khi gặp tích phân sin mũ mờ nhân cos mũ en nờ: nếu một mũ lẻ, tách đúng một thừa số ra làm đê u; nếu cả hai đều chẵn, dùng công thức hạ bậc!",
        "sinᵐ·cosⁿ: có mũ LẺ → tách ra du • cả hai CHẴN → hạ bậc!",
    ),
    (
        "s10_summary",
        "Tóm lại: thuộc đúng bảng ba phép thế, đừng quên nhân đê ích, và vẽ tam giác vuông để trả biến ích sạch sẽ không cần nhớ công thức ngược phức tạp!",
        "Ghi nhớ: 3 phép thế căn → nhớ dx → tam giác vuông trả về biến x!",
    ),
]
