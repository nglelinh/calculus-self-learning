"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0602_arclength_surface_area.py:
Độ dài cung ds = √(1 + y′²) dx và diện tích mặt tròn xoay S = ∫ 2πr ds — tránh bẫy dùng nhầm dx.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao tính diện tích mặt tròn xoay lại KHÔNG được dùng công thức hai pi y nhân đê ích? Nếu bạn bỏ quên độ nghiêng của đường cong mà thay đê ét bằng đê ích, diện tích mặt nón sẽ bị tính hụt nặng nề!",
        "Diện tích mặt tròn xoay: PHẢI dùng 2πr · ds — KHÔNG dùng 2πr · dx!",
    ),
    (
        "s02_pythagoras_ds",
        "Bí mật nằm ở mảnh cung siêu nhỏ đê ét: phóng to một đoạn cong tí hon lên, nó thẳng như cạnh huyền của tam giác vuông có cạnh ngang đê ích và cạnh đứng đê y!",
        "Định lý Pythagoras vi phân:  ds = √(dx² + dy²).",
    ),
    (
        "s03_ds_forms",
        "Rút đê ích ra ngoài dấu căn, ta có ngay công thức kinh điển: đê ét bằng căn của một cộng y phẩy bình phương nhân đê ích! Hoặc nếu đường cong cho theo tham số tê, đê ét là căn của ích phẩy bình cộng y phẩy bình nhân đê tê.",
        "ds = √(1 + (y′)²) dx    •    Tham số: ds = √(x′(t)² + y′(t)²) dt.",
    ),
    (
        "s04_arclength_formula",
        "Cộng dồn vô hạn các mảnh đê ét dọc từ a đến b là có ngay độ dài cung e lờ bằng tích phân từ a đến b của căn một cộng y phẩy bình phương đê ích!",
        "Độ dài cung:  L = ∫_a^b √(1 + [f′(x)]²) dx.",
    ),
    (
        "s05_cone_surface_idea",
        "Giờ xoay mảnh cung nghiêng đê ét quanh trục hoành: nó không tạo ra một vòng trụ thẳng đứng, mà tạo ra một dải băng nón cụt có chu vi hai pi y và bề rộng nghiêng đúng bằng đê ét!",
        "Xoay quanh Ox: mỗi dải băng nón cụt có diện tích  dS = 2π · y · ds!",
    ),
    (
        "s06_wrong_dx_trap",
        "Kiểm chứng ngay cái bẫy dùng nhầm đê ích trên hình nón bán kính e rờ, đường sinh e lờ và chiều cao hát: diện tích xung quanh đúng là pi e rờ e lờ; nếu dùng nhầm đê ích sẽ ra pi e rờ hát — thiếu hẳn yếu tố đường nghiêng!",
        "BẪY hình nón: ĐÚNG = π r l (dùng ds)  •  SAI = π r h (dùng nhầm dx)!",
    ),
    (
        "s07_radius_rule",
        "Mẹo siêu gọn để không bao giờ viết nhầm bán kính quay e rờ: luôn viết diện tích mặt tròn xoay là tích phân hai pi e rờ đê ét! Quay quanh trục ích thì e rờ bằng y; quay quanh trục y thì e rờ bằng ích!",
        "Công thức thống nhất: S = ∫ 2π r ds  (quanh Ox: r = y • quanh Oy: r = x).",
    ),
    (
        "s08_example_parabola",
        "Thử với đường cong y bằng căn ích trên đoạn từ không đến hai xoay quanh trục hoành: y phẩy là một phần hai căn ích, nên y nhân căn một cộng y phẩy bình rút gọn sạch sẽ thành căn của ích cộng một phần tư!",
        "y = √x quay quanh Ox: y·√(1 + 1/(4x)) = √(x + 1/4)  (triệt tiêu sạch √x!).",
    ),
    (
        "s09_algebra_tip",
        "Mẹo tính tích phân độ dài cung và mặt tròn xoay: hãy nhân e rờ vào trong dấu căn hoặc biến biểu thức dưới căn thành bình phương đúng — đề thi gần như luôn thiết kế để căn rút gọn đẹp!",
        "Mẹo giải: đưa r vào trong căn hoặc gom 1 + (y′)² thành hằng đẳng thức bình phương!",
    ),
    (
        "s10_summary",
        "Tóm lại: nhớ một chữ đê ét là làm chủ cả hai bài toán! Độ dài cung là tích phân đê ét, còn diện tích mặt tròn xoay là tích phân hai pi e rờ đê ét — tuyệt đối không thay đê ét bằng đê ích!",
        "Ghi nhớ: L = ∫ ds  •  S = ∫ 2π r ds  •  ds = √(1 + y′²) dx!",
    ),
]
