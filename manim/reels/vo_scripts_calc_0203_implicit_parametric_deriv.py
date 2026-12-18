"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0203_implicit_parametric_deriv.py:
Đạo hàm hàm ẩn, hàm tham số và bẫy đạo hàm cấp 2 d²y/dx² quên chia dx/dt.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đừng cố rút y theo ích khi gặp phương trình vòng tròn hay đường cong xoắn! Chỉ cần đạo hàm trực tiếp hai vế cho hàm ẩn, hoặc chia hai vận tốc cho hàm tham số — vừa gọn gấp ba lần, vừa tránh sai dấu.",
        "Hàm ẩn & tham số: đừng rút y(x) — đạo hàm trực tiếp gọn gấp 3 lần!",
    ),
    (
        "s02_implicit_rule",
        "Với hàm ẩn, bí quyết duy nhất cần khắc cốt ghi tâm là: mỗi khi đạo hàm một biểu thức chứa y theo biến ích, phải nhân thêm y phẩy ở đuôi theo quy tắc dây chuyền!",
        "Quy tắc vàng hàm ẩn: d/dx [g(y)] = g′(y) · y′   (luôn nhân thêm y′!).",
    ),
    (
        "s03_circle_ex",
        "Thử với đường tròn ích bình cộng y bình bằng hai mươi lăm: đạo hàm hai vế theo ích ra hai ích cộng hai y nhân y phẩy bằng không. Rút gọn ngay được y phẩy bằng trừ ích chia y!",
        "x² + y² = 25  ⇒  2x + 2y·y′ = 0  ⇒  y′ = −x / y  ✓",
    ),
    (
        "s04_product_trap",
        "Chỗ sinh viên hay vấp nhất là số hạng tích như ích nhân y: phải dùng quy tắc tích ra một nhân y cộng ích nhân y phẩy, tuyệt đối không viết là y không thôi!",
        "BẪY số hạng tích: d/dx (x·y) = y + x·y′  (đừng quên quy tắc tích!).",
    ),
    (
        "s05_param_first",
        "Sang hàm cho bởi tham số ích tê và y tê: độ dốc đường cong chính là tỉ số giữa vận tốc đứng và vận tốc ngang — tức đê y chia đê ích bằng y phẩy tê chia ích phẩy tê, với điều kiện ích phẩy tê khác không.",
        "Hàm tham số: dy/dx = (dy/dt) / (dx/dt) = y′(t) / x′(t)   (x′(t) ≠ 0).",
    ),
    (
        "s06_param_ex",
        "Ví dụ với ích bằng tê bình và y bằng tê mũ ba trừ ba tê: ích phẩy bằng hai tê, y phẩy bằng ba tê bình trừ ba. Tại tê bằng hai, độ dốc là chín chia bốn bằng hai phẩy hai lăm!",
        "x = t², y = t³ − 3t  ⇒  dy/dx = (3t² − 3) / (2t)  ⇒  t = 2: 9/4!",
    ),
    (
        "s07_second_deriv_trap",
        "Cẩn thận cái bẫy kinh điển nhất đề thi: đạo hàm cấp hai đê bình y chia đê ích bình KHÔNG bằng y hai phẩy tê chia ích hai phẩy tê! Viết như vậy là sai hoàn toàn về bản chất.",
        "BẪY CHẾT NGƯỜI:  d²y/dx²  ≠  y″(t) / x″(t) !!",
    ),
    (
        "s08_second_deriv_fix",
        "Cách đúng: lấy đạo hàm của y phẩy theo tê, rồi nhớ chia thêm một lần nữa cho ích phẩy tê! Chính mẫu số ích phẩy tê ở cuối là thứ biến đạo hàm theo tê thành đạo hàm theo ích.",
        "Công thức ĐÚNG: d²y/dx² = [ d/dt (dy/dx) ] / (dx/dt) !",
    ),
    (
        "s09_log_deriv",
        "Còn một tuyệt chiêu nữa cho biểu thức mũ biến như ích mũ ích: lấy lô-ga-rít tự nhiên hai vế trước để hạ mũ xuống thành ích nhân lốc ích, rồi đạo hàm hàm ẩn y phẩy chia y là ra ngay!",
        "Mẹo mũ biến y = xˣ: ln y = x·ln x  ⇒  y′/y = ln x + 1  ⇒  y′ = xˣ(ln x + 1)!",
    ),
    (
        "s10_summary",
        "Tóm lại: hàm ẩn thì nhớ nhân y phẩy, hàm tham số thì cấp một chia ích phẩy một lần, cấp hai chia ích phẩy thêm lần nữa, còn mũ biến thì lấy lốc hai vế!",
        "Ghi nhớ: Ẩn → nhân y′ • Tham số cấp 2 → chia thêm dx/dt • Mũ biến → lấy ln!",
    ),
]
