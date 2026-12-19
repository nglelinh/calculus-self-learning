"""Vietnamese voiceover script for calc-0102-eps-delta-uniqueness.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm thế nào biến câu nói mơ hồ 'x càng gần a thì f x càng gần L' thành một định nghĩa toán học cứng như thép không có kẽ hở? Hãy chơi trò chơi thách thức epsilon delta — vũ khí biến trực giác thành chứng minh tuyệt đối!",
        "Trò chơi thách thức ε–δ: biến trực giác giới hạn thành chứng minh chặt chẽ!",
    ),
    (
        "s02_game_rules",
        "Hãy tưởng tượng một trò chơi hai người: đối thủ tung ra bất kỳ sai số dọc epsilon dương nhỏ bao nhiêu tùy ý. Bạn phải tìm ra một khoảng an toàn ngang delta dương sao cho mọi x cách a nhỏ hơn delta đều cho f x nằm gọn trong dải epsilon!",
        "Định nghĩa: ∀ε > 0, ∃δ > 0 : 0 < |x − a| < δ ⇒ |f(x) − L| < ε.",
    ),
    (
        "s03_punctured",
        "Để ý điều kiện không nhỏ hơn trị tuyệt đối x trừ a! Ta chủ động khoét bỏ đúng điểm x bằng a ra khỏi miền thử — nhắc lại lần nữa rằng giá trị f tại a hoàn toàn không liên quan tới giới hạn!",
        "0 < |x − a| < δ: lân cận thủng (bỏ đúng tâm x = a!).",
    ),
    (
        "s04_linear_case",
        "Với hàm bậc nhất f x bằng m x cộng b, sai số đầu ra đúng bằng trị tuyệt đối m nhân với sai số đầu vào. Nên bạn chỉ cần chọn delta bằng epsilon chia cho trị tuyệt đối m là thắng chắc đối thủ mọi lúc!",
        "Hàm bậc nhất y = mx + b: chọn δ = ε / |m|  (m ≠ 0)!",
    ),
    (
        "s05_quadratic_cap",
        "Lên hàm bậc hai x bình khi x tiến về hai, ta phân tích thành x cộng hai nhân x trừ hai. Vấn đề là hệ số x cộng hai vẫn đổi theo x! Mẹo kinh điển là khống chế trước delta không vượt quá một để x cộng hai nhỏ hơn năm!",
        "Hàm bậc hai: khống chế δ ≤ 1 để chặn hệ số phụ |x + 2| < 5!",
    ),
    (
        "s06_min_formula",
        "Sau khi đã chặn được hệ số phụ bởi năm, ta cần năm nhân trị tuyệt đối x trừ hai nhỏ hơn epsilon, tức là delta nhỏ hơn epsilon chia năm. Kết hợp cả hai điều kiện, ta chốt delta bằng giá trị nhỏ nhất min của một và epsilon chia năm!",
        "Kết luận hàm bậc hai: chọn δ = min(1, ε/5) ⇒ |x² − 4| < ε ✓",
    ),
    (
        "s07_draft_vs_proof",
        "Mẹo viết chứng minh không bao giờ sai: luôn chia hai phần riêng biệt! Phần nháp đi ngược từ f x trừ L nhỏ hơn epsilon để săn ra công thức delta. Phần chứng minh chính thức bắt đầu bằng 'Với mọi epsilon dương, chọn delta bằng...' rồi đi xuôi!",
        "Nháp ngược tìm δ • Viết xuôi từ '∀ε > 0, chọn δ = …'!",
    ),
    (
        "s08_uniqueness",
        "Nhờ định nghĩa epsilon delta, ta chứng minh gọn nhẹ rằng một hàm số không thể có hai giới hạn khác nhau L một và L hai! Chỉ cần chọn epsilon bằng nửa khoảng cách giữa L một và L hai rồi dùng bất đẳng thức tam giác để ra mâu thuẫn!",
        "Tính duy nhất: giả sử L₁ ≠ L₂, chọn ε = |L₁ − L₂|/2 ⇒ mâu thuẫn!",
    ),
    (
        "s09_disprove",
        "Còn muốn chứng minh giới hạn không bằng L, ta chỉ cần tìm đúng một epsilon cố định sao cho dù đối thủ thu hẹp delta nhỏ tới đâu, vẫn luôn chui ra một điểm x khiến f x trượt khỏi dải epsilon!",
        "Bác bỏ giới hạn: chỉ cần 1 giá trị ε₀ phá vỡ mọi δ > 0!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: đối thủ đưa epsilon trước, bạn chọn delta phụ thuộc epsilon; nhớ điều kiện lân cận thủng không nhỏ hơn trị tuyệt đối; dùng chặn delta nhỏ hơn một rồi lấy min cho hàm phi tuyến; và định nghĩa này đảm bảo giới hạn luôn duy nhất!",
        "∀ε ∃δ (lân cận thủng) • Bậc nhất ε/|m| • Phi tuyến min(1, ε/M) • Duy nhất.",
    ),
]
