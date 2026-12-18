"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0703_positive_series_strategy.py:
Chiến lược chọn tiêu chuẩn hội tụ chuỗi số dương trong 5 giây.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đứng trước một chuỗi số dương lạ hoắc, bạn có từng lúng túng không biết dùng tiêu chuẩn nào? Thật ra có một bản đồ quyết định cực gọn giúp bạn chọn đúng vũ khí chỉ trong năm giây — từ điều kiện phân kỳ, tỉ số, căn, đến giới hạn so sánh!",
        "Gặp chuỗi số dương lạ — chọn tiêu chuẩn nào? Bản đồ 5 giây chọn đúng vũ khí ngay!",
    ),
    (
        "s02_step0",
        "Bước không, luôn kiểm tra trước tiên: số hạng tổng quát a en có tiến về không không? Nếu lim a en khác không, kết luận ngay chuỗi phân kỳ — dừng lại, khỏi tốn thêm một giây nào!",
        "Bước 0 (bắt buộc): lim aₙ ≠ 0  ⇒  PHÂN KỲ ngay lập tức! (Lưu ý: lim aₙ = 0 chưa chắc hội tụ.)",
    ),
    (
        "s03_ratio_clue",
        "Dấu hiệu thứ nhất: thấy giai thừa hoặc tích các số tăng dần thì gọi ngay tiêu chuẩn Tỉ số D'Alembert! Giai thừa rút gọn với giai thừa sạch sẽ đến kỳ diệu.",
        "Thấy n! hoặc aⁿ  ⇒  Tiêu chuẩn TỈ SỐ: L = lim |aₙ₊₁ / aₙ|. L < 1 hội tụ • L > 1 phân kỳ!",
    ),
    (
        "s04_ratio_ex",
        "Ví dụ chuỗi ba mũ en chia en giai thừa. Lấy tỉ số hai số hạng liên tiếp còn đúng ba chia en cộng một, tiến về không — nhỏ hơn một nên chuỗi hội tụ cực nhanh!",
        "Ví dụ: Σ 3ⁿ / n!  ⇒  aₙ₊₁/aₙ = 3/(n+1) → 0 < 1  ⇒  HỘI TỤ cực nhanh!",
    ),
    (
        "s05_root_clue",
        "Dấu hiệu thứ hai: nếu toàn bộ số hạng đều đội mũ en, tiêu chuẩn Căn Cauchy sẽ bóc sạch lũy thừa chỉ bằng một nhát! Tính căn bậc en của a en: nhỏ hơn một hội tụ, lớn hơn một phân kỳ.",
        "Toàn bộ đội mũ n  ⇒  Tiêu chuẩn CĂN: L = lim ⁿ√aₙ. L < 1 hội tụ • L > 1 phân kỳ!",
    ),
    (
        "s06_compare_clue",
        "Dấu hiệu thứ ba: gặp phân thức đa thức hoặc căn thức — nơi Tỉ số và Căn đều ra một và bó tay! Lúc này hãy giữ lại duy nhất số hạng mạnh nhất ở tử và mẫu, rồi so sánh với chuỗi p.",
        "Phân thức đa thức / căn thức (L = 1)  ⇒  GIỚI HẠN SO SÁNH với chuỗi p: Σ 1/nᵖ!",
    ),
    (
        "s07_compare_ex",
        "Ví dụ chuỗi căn en cộng một chia en bình cộng năm. Khi en lớn, tử giống căn en tức en mũ một phần hai, mẫu giống en bình — tỉ số thu gọn thành một chia en mũ ba phần hai. Vì p bằng một phẩy năm lớn hơn một, chuỗi hội tụ!",
        "Σ (√n + 1)/(n² + 5)  ~  n^(1/2) / n² = 1/n^(3/2). Vì p = 3/2 > 1  ⇒  HỘI TỤ ✓",
    ),
    (
        "s08_integral_clue",
        "Dấu hiệu thứ tư: gặp hàm một chia en nhân lô-ga-rít tự nhiên của en — thứ không giống đa thức — hãy dùng tiêu chuẩn Tích phân! Nguyên hàm của nó là lô-ga-rít của lô-ga-rít en, tiến ra vô cùng nên chuỗi phân kỳ.",
        "Gặp ln n đặc biệt  ⇒  Tiêu chuẩn TÍCH PHÂN: ∫₂^∞ dx/(x ln x) = [ln(ln x)] → ∞ (PHÂN KỲ).",
    ),
    (
        "s09_danger_l1",
        "Cảnh báo vàng: hễ tiêu chuẩn Tỉ số hoặc Căn cho kết quả đúng bằng một, tuyệt đối đừng đoán mò! Đổi ngay sang so sánh hoặc tích phân — vì cả chuỗi một phần en phân kỳ lẫn một phần en bình hội tụ đều cho tỉ số bằng một.",
        "BẪY L = 1: Cả Σ 1/n (phân kỳ) và Σ 1/n² (hội tụ) đều cho L = 1! Phải đổi tiêu chuẩn.",
    ),
    (
        "s10_summary",
        "Bốn bước bỏ túi: kiểm tra lim khác không; thấy giai thừa dùng Tỉ số; thấy mũ en dùng Căn; thấy phân thức so sánh chuỗi p. Lưu lại bản đồ này, bài chuỗi số dương nào cũng giải gọn trong một phút!",
        "Bản đồ 5 giây: lim≠0 → PK • n! → Tỉ số • (…)ⁿ → Căn • phân thức → so sánh 1/nᵖ!",
    ),
]
