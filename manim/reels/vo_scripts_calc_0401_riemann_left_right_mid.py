"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0401_riemann_left_right_mid.py:
Tổng Riemann: Vì sao chia càng mịn thì diện tích càng hội tụ chính xác?

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Với hình chữ nhật hay tam giác, ta có sẵn công thức tính diện tích. Nhưng làm sao đo chính xác diện tích nằm bên dưới một đường cong uốn lượn như parabol y bằng ích bình? Ý tưởng thiên tài của Riemann là: xấp xỉ nó bằng thật nhiều cột hình chữ nhật hẹp!",
        "Làm sao đo chính xác diện tích dưới đường cong uốn lượn y = x²? Ý tưởng của Riemann: cắt nhỏ thành thật nhiều hình chữ nhật hẹp!",
    ),
    (
        "s02_partition",
        "Hãy xét hàm ép của ích bằng ích bình trên đoạn từ không đến hai. Ta chia đoạn này thành en-nờ khoảng con bằng nhau, mỗi khoảng rộng đen-ta ích bằng hai chia en-nờ. Trên từng khoảng con, ta dựng một cột chữ nhật chạm vào đường cong.",
        "Xét f(x) = x² trên [0, 2]: chia thành n đoạn con đều nhau, mỗi đoạn rộng Δx = 2/n.",
    ),
    (
        "s03_left_vs_right",
        "Vì đồ thị ích bình luôn đi lên, nếu lấy chiều cao ở mép trái thì mọi cột đều nằm thụt bên dưới đường cong — cho tổng trái Lờ en-nờ nhỏ hơn diện tích thật. Ngược lại, lấy mép phải thì mọi cột nhô lên trên — cho tổng phải Rờ en-nờ lớn hơn diện tích thật.",
        "Với hàm tăng y = x²: tổng trái Lₙ nằm dưới đường cong (ước lượng thiếu), còn tổng phải Rₙ nhô lên trên (ước lượng thừa).",
    ),
    (
        "s04_n4_numbers",
        "Thử với en-nờ bằng bốn: mỗi cột rộng không phẩy năm. Tổng trái cho một phẩy bảy lăm, còn tổng phải cho ba phẩy bảy lăm. Khoảng chênh lệch giữa hai tổng lên tới đúng hai đơn vị — vẫn còn khá thô!",
        "Với n = 4 (Δx = 0,5): L₄ = 1,75  |  R₄ = 3,75. Chênh lệch R₄ − L₄ = 2,00 (vẫn còn khá thô).",
    ),
    (
        "s05_telescoping_gap",
        "Thế nhưng hãy nhìn mẹo xếp gạch tuyệt đẹp cho hiệu Rờ en-nờ trừ Lờ en-nờ! Nếu trượt ngang toàn bộ các ô sai số nhỏ sang dồn thành một cột duy nhất ở mép phải, chúng xếp chồng vừa khít thành một hình chữ nhật rộng đen-ta ích và cao ép b trừ ép a!",
        "Mẹo xếp gạch: dồn mọi ô sai số sang cột phải ⇒ Rₙ − Lₙ = [f(b) − f(a)] · Δx = 4 · (2/n) = 8/n!",
    ),
    (
        "s06_refine_n",
        "Chính vì độ lệch bằng tám chia en-nờ, cứ tăng gấp đôi số cột là sai số giảm đi đúng một nửa! Với en-nờ bằng tám, độ lệch còn một; en-nờ bằng mười sáu còn không phẩy năm; và lên đến một trăm cột, hai tổng trái phải kẹp chặt diện tích thật trong khe rộng chỉ không phẩy không tám.",
        "Tăng dần n: n = 8 ⇒ lệch 1,00  •  n = 16 ⇒ lệch 0,50  •  n = 100 ⇒ lệch 0,08! Hai tổng kẹp chặt diện tích thật.",
    ),
    (
        "s07_midpoint",
        "Còn nếu ta lấy chiều cao ở chính giữa mỗi khoảng con — gọi là tổng điểm giữa — phần nhô lên và phần hụt đi ở hai nửa tự bù trừ gần hết cho nhau! Nhờ vậy ngay cả với en-nờ bằng bốn, tổng điểm giữa đã cho hai phẩy sáu hai lăm, cực kỳ gần đáp số thật!",
        "Tổng điểm giữa M₄ = 2,625: phần thừa và phần thiếu ở hai nửa tự bù trừ nhau nên sát đáp số thật 2,667 ngay từ n = 4!",
    ),
    (
        "s08_exact_limit",
        "Khi cho en-nờ tiến ra vô cực, độ rộng đen-ta ích co dần về không, và mọi tổng Riemann — trái, phải hay điểm giữa — đều hội tụ về cùng một con số duy nhất: tích phân xác định của ích bình từ không đến hai bằng tám phần ba!",
        "Khi n → ∞ (Δx → 0): Lₙ, Mₙ và Rₙ đều hội tụ về cùng một giới hạn: ∫₀² x² dx = 8/3 ≈ 2,667!",
    ),
    (
        "s09_signed_area",
        "Đừng quên một quy ước rất quan trọng: khi đồ thị tụt xuống bên dưới trục hoành, ép của ích mang dấu âm, nên cột chữ nhật tương ứng đóng góp phần diện tích có dấu âm vào tổng Riemann.",
        "Lưu ý: khi f(x) < 0 (dưới trục hoành), tích phân tính diện tích có dấu — cộng phần dương và trừ phần âm.",
    ),
    (
        "s10_def_integral",
        "Ta ghi nhận định nghĩa chuẩn xác: tích phân xác định từ a đến b của hàm ép bằng giới hạn khi en-nờ ra vô cực của tổng ép tại ích ca sao nhân đen-ta ích. Ký hiệu chữ S kéo dài chính là nhắc ta nhớ về phép cộng vô hạn những dải cực hẹp.",
        "Định nghĩa: ∫ₐᵇ f(x) dx = lim_{n→∞} ∑ f(xₖ*) · Δx. Ký hiệu ∫ (chữ S kéo dài) mang nghĩa “tổng” (Sum).",
    ),
    (
        "s11_summary",
        "Tóm lại: chia nhỏ đoạn thành en-nờ phần, tính tổng các cột hình chữ nhật, rồi đẩy en-nờ ra vô cực để sai số biến mất về không. Hiểu rõ tổng Riemann, bạn đã nắm đúng bản chất gốc rễ của tích phân.",
        "Tổng Riemann: chia nhỏ → cộng cột → cho n → ∞. Bản chất gốc rễ của mọi tích phân xác định!",
    ),
]
