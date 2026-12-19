"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0804_termwise_power_series.py:
Đạo hàm và tích phân từng số hạng chuỗi lũy thừa — bán kính R giữ nguyên nhưng biên có thể đổi!

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao tìm chuỗi lũy thừa của lốc một cộng ích hay ác-tan ích mà không cần tính hàng chục đạo hàm cấp cao? Chỉ cần lấy tích phân từng số hạng chuỗi hình học một phần một trừ ích — xong trong đúng hai dòng!",
        "Tích phân từng số hạng chuỗi hình học → sinh ngay chuỗi ln(1 + x) và arctan(x)!",
    ),
    (
        "s02_core_theorem",
        "Định lý vàng của chuỗi lũy thừa: bên trong khoảng hội tụ mở từ trừ e rờ đến e rờ, bạn được phép đạo hàm và lấy tích phân từng số hạng hệt như một đa thức hữu hạn bình thường!",
        "Trong (−R, R): đạo hàm & tích phân từng số hạng như đa thức bình thường!",
    ),
    (
        "s03_radius_same",
        "Tin cực vui: bán kính hội tụ e rờ HOÀN TOÀN KHÔNG ĐỔI sau khi đạo hàm hoặc tích phân! Nhưng chú ý thật kỹ: hai đầu mút trừ e rờ và cộng e rờ thì CÓ THỂ THAY ĐỔI!",
        "Bán kính R GIỮ NGUYÊN  —  NHƯNG 2 đầu mút ±R phải kiểm tra lại!",
    ),
    (
        "s04_endpoint_rule",
        "Quy luật rất dễ nhớ: lấy tích phân thêm mẫu en nờ cộng một nên chuỗi mượt hơn, có thể THÊM hội tụ ở đầu mút; ngược lại đạo hàm nhân thêm en nờ nên có thể LÀM MẤT hội tụ ở đầu mút!",
        "Tích phân → có thể THÊM biên hội tụ • Đạo hàm → có thể MẤT biên hội tụ!",
    ),
    (
        "s05_geom_seed",
        "Bắt đầu từ hạt giống vạn năng: một chia một trừ u bằng tổng u mũ en nờ với trị tuyệt đối u nhỏ hơn một. Thay u bằng trừ ích, ta có ngay chuỗi cho một chia một cộng ích!",
        "Hạt giống: 1/(1 − u) = Σ uⁿ (|u| < 1)  ⇒  1/(1 + x) = 1 − x + x² − x³ + ...",
    ),
    (
        "s06_derive_ln",
        "Lấy tích phân hai vế từ không đến ích: vế trái là lốc một cộng ích, vế phải ra ích trừ ích bình chia hai cộng ích mũ ba chia ba trừ ích mũ bốn chia bốn — không cần tính một đạo hàm nào!",
        "∫ 1/(1+t) dt  ⇒  ln(1 + x) = x − x²/2 + x³/3 − x⁴/4 + ...   (R = 1).",
    ),
    (
        "s07_ln_endpoints",
        "Nhìn hai đầu mút của lốc một cộng ích: chuỗi gốc một chia một cộng ích phân kỳ ở cả trừ một lẫn một, nhưng sau khi tích phân, tại ích bằng một nó thành chuỗi điều hòa đan dấu và HỘI TỤ về lốc hai!",
        "Biên đổi! 1/(1+x): (−1, 1)  →  tích phân →  ln(1+x): (−1, 1]  (tại x = 1: ln 2 ✓).",
    ),
    (
        "s08_derive_arctan",
        "Tương tự, thay u bằng trừ ích bình vào chuỗi hình học rồi tích phân từng số hạng, ta sinh ngay chuỗi Gregory-Leibniz huyền thoại cho ác-tan ích: ích trừ ích mũ ba chia ba cộng ích mũ năm chia năm!",
        "1/(1+x²) = Σ (−1)ⁿ x²ⁿ  ⇒  arctan(x) = x − x³/3 + x⁵/5 − x⁷/7 + ...  ([−1, 1]).",
    ),
    (
        "s09_diff_example",
        "Còn nếu muốn tìm chuỗi của một chia một trừ ích tất cả bình phương? Đạo hàm thẳng chuỗi hình học một chia một trừ ích: ra tổng en nờ nhân ích mũ en nờ trừ một trong một nốt nhạc!",
        "Đạo hàm 1/(1−x) = Σ xⁿ  ⇒  1/(1−x)² = Σ n·xⁿ⁻¹ = 1 + 2x + 3x² + ... (|x| < 1).",
    ),
    (
        "s10_summary",
        "Tóm lại: biến hàm khó thành đạo hàm hoặc tích phân của chuỗi hình học, giữ nguyên bán kính e rờ và luôn kiểm tra lại hai đầu mút — bạn sẽ làm chủ gần như mọi bài chuỗi lũy thừa!",
        "Ghi nhớ: 1/(1−u) + Đạo hàm/Tích phân từng số hạng • R giữ nguyên • Soi lại ±R!",
    ),
]
