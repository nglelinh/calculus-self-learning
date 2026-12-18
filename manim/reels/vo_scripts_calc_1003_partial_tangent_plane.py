"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1003_partial_tangent_plane.py:
Đạo hàm riêng và Mặt phẳng tiếp xúc: Nhìn độ dốc trên sườn núi theo từng hướng.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Với hàm một biến trên mặt phẳng, đi qua một điểm chỉ có duy nhất một đường tiếp tuyến. Nhưng khi đứng giữa một sườn núi ba chiều, bạn có thể bước đi theo vô số hướng khác nhau, mỗi hướng một độ dốc! Đạo hàm riêng giúp ta làm chủ bề mặt cong ấy chỉ từ hai lát cắt.",
        "Đứng trên sườn núi 3D, mỗi hướng bước có một độ dốc khác nhau! Hai lát cắt vuông góc sẽ dựng nên toàn bộ mặt phẳng tiếp xúc.",
    ),
    (
        "s02_slice_x",
        "Đầu tiên, ta khóa chặt tọa độ y không đổi, tưởng tượng một con dao phẳng thẳng đứng song song trục ích cắt xuyên qua ngọn núi. Giao tuyến thu được chỉ là một đường cong phẳng bình thường — độ dốc của nó chính là đạo hàm riêng ép theo ích!",
        "Khóa chặt y = y₀ (lát cắt song song trục x): độ dốc đường cong giao tuyến chính là đạo hàm riêng ∂f/∂x (hay fₓ).",
    ),
    (
        "s03_slice_y",
        "Tương tự, bây giờ khóa chặt tọa độ ích không đổi và cắt một lát phẳng thứ hai song song trục y. Giao tuyến lần này cho ta độ dốc theo hướng bắc nam — chính là đạo hàm riêng ép theo y!",
        "Khóa chặt x = x₀ (lát cắt song song trục y): độ dốc đường cong giao tuyến chính là đạo hàm riêng ∂f/∂y (hay fᵧ).",
    ),
    (
        "s04_compute_rule",
        "Về mặt tính toán, quy tắc rất dễ nhớ: khi lấy đạo hàm riêng theo ích thì coi y như một hằng số bình thường; còn khi lấy đạo hàm riêng theo y thì coi ích là hằng số!",
        "Quy tắc tính: tính fₓ thì giữ y như hằng số; tính fᵧ thì giữ x như hằng số.",
    ),
    (
        "s05_paraboloid_ex",
        "Áp dụng ngay cho mặt paraboloid z bằng ích bình cộng y bình tại điểm một hai. Ta tính nhanh ép ích bằng hai ích, tại điểm một hai ra hai; ép y bằng hai y, tại điểm một hai ra bốn. Độ cao tại điểm đó là một cộng bốn bằng năm.",
        "Ví dụ z = x² + y² tại (1, 2): z = 5, fₓ = 2x = 2, fᵧ = 2y = 4.",
    ),
    (
        "s06_two_tangents",
        "Từ hai lát cắt tại điểm một hai năm, ta thu được đúng hai đường tiếp tuyến: một đường chạy theo trục ích có độ dốc hai, và một đường chạy theo trục y có độ dốc bốn. Hai đường thẳng cắt nhau này lập tức xác định duy nhất một mặt phẳng!",
        "Tại (1, 2, 5): hai tiếp tuyến theo hướng x (dốc 2) và hướng y (dốc 4) xác định duy nhất một mặt phẳng tiếp xúc!",
    ),
    (
        "s07_tangent_plane",
        "Đó chính là mặt phẳng tiếp xúc với mặt cong tại điểm đang xét. Phương trình của nó gọn đẹp như một phép cộng trực tiếp: z bằng z không, cộng ép ích nhân ích trừ ích không, cộng ép y nhân y trừ y không.",
        "Mặt phẳng tiếp xúc: z = z₀ + fₓ(x₀, y₀)·(x − x₀) + fᵧ(x₀, y₀)·(y − y₀).",
    ),
    (
        "s08_plug_example",
        "Thay số cho ví dụ của chúng ta: z bằng năm cộng hai nhân ích trừ một, cộng bốn nhân y trừ hai. Khi ta đứng rất gần điểm một hai, mặt phẳng đơn giản này ôm sát mặt cong paraboloid gần như không tách rời!",
        "Thay số: z = 5 + 2(x − 1) + 4(y − 2). Gần điểm (1, 2), mặt phẳng này xấp xỉ cực sát mặt cong!",
    ),
    (
        "s09_linear_approx",
        "Thử xấp xỉ giá trị tại điểm lân cận một phẩy một, một phẩy chín: z xấp xỉ năm cộng hai nhân không phẩy một cộng bốn nhân âm không phẩy một, ra bốn phẩy tám. Giá trị thật là một phẩy một bình cộng một phẩy chín bình bằng bốn phẩy tám hai — sai số chỉ không phẩy không hai!",
        "Xấp xỉ tại (1,1; 1,9): z ≈ 5 + 2(0,1) + 4(−0,1) = 4,80 (thật: 4,82 — sai số chỉ 0,02!).",
    ),
    (
        "s10_diff_warning",
        "Một lưu ý tinh tế: chỉ tồn tại hai đạo hàm riêng thôi chưa đủ đảm bảo mặt phẳng tiếp xúc luôn tồn tại đẹp đẽ. Để mặt cong thực sự duỗi phẳng như tờ giấy khi phóng to, hàm số cần có tính khả vi tại điểm đó — chẳng hạn hai đạo hàm riêng liên tục.",
        "Cảnh báo: chỉ có fₓ, fᵧ chưa chắc hàm khả vi! Nếu fₓ và fᵧ liên tục quanh (x₀, y₀), mặt phẳng tiếp xúc chắc chắn khớp mượt.",
    ),
    (
        "s11_summary",
        "Tóm lại: hai đạo hàm riêng đo độ dốc của hai lát cắt vuông góc, và ghép lại chúng dựng nên mặt phẳng tiếp xúc xấp xỉ mặt cong gần điểm đang đứng. Mọi công cụ giải tích nhiều biến đều bắt đầu từ trực giác đơn giản này.",
        "Đạo hàm riêng = độ dốc hai lát cắt vuông góc ⇒ ghép lại dựng nên mặt phẳng tiếp xúc & xấp xỉ tuyến tính!",
    ),
]
