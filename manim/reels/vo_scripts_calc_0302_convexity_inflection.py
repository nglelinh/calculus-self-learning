"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0302_convexity_inflection.py:
Hàm lồi, lõm và điểm uốn — trực giác dây cung, đạo hàm cấp 2 và bẫy f″(x₀) = 0.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đạo hàm cấp hai bằng không chưa chắc là điểm uốn! Với ích mũ bốn, đạo hàm cấp hai tại không bằng không nhưng đồ thị chỉ lõm xuống thành đáy bát thôi — muốn chốt điểm uốn, độ cong bắt buộc phải đổi dấu!",
        "f″(0) = 0 chưa chắc là điểm uốn (x⁴)! Độ cong phải ĐỔI DẤU qua x₀!",
    ),
    (
        "s02_bowl_intuition",
        "Cách nhớ siêu dễ không bao giờ nhầm dấu: ép hai phẩy dương giống cái bát ngửa lên đựng được nước — hàm lồi; còn ép hai phẩy âm giống cái vòm úp xuống không đựng được nước — hàm lõm!",
        "f″ > 0: bát ngửa (lồi / lõm lên)  •  f″ < 0: vòm úp (lõm / lõm xuống).",
    ),
    (
        "s03_slope_meaning",
        "Về bản chất, ép hai phẩy chính là tốc độ thay đổi của độ dốc ép phẩy. Khi ép hai phẩy dương, tiếp tuyến xoay ngược chiều kim đồng hồ và dốc tăng dần; khi âm, độ dốc giảm dần.",
        "f″ > 0 ⇔ f′ tăng (tiếp tuyến nằm dưới đồ thị) • f″ < 0 ⇔ f′ giảm!",
    ),
    (
        "s04_chord_jensen",
        "Còn về mặt hình học dây cung: hàm lồi thì mọi dây cung nối hai điểm bất kỳ đều nằm phía trên đồ thị — đó chính là cội nguồn của bất đẳng thức Jensen cực mạnh trong giải tích!",
        "Định nghĩa dây cung (lồi): f(tx₁ + (1−t)x₂) ≤ t·f(x₁) + (1−t)·f(x₂).",
    ),
    (
        "s05_inflection_def",
        "Điểm uốn là điểm ranh giới nơi đồ thị đổi từ bát ngửa sang vòm úp, hoặc ngược lại. Tại đó, đường tiếp tuyến thực sự xuyên ngang qua đồ thị thay vì nằm hẳn một phía!",
        "Điểm uốn: nơi f″ đổi dấu (+ ↔ −) — tiếp tuyến XUYÊN QUA đồ thị!",
    ),
    (
        "s06_x3_ex",
        "Ví dụ mẫu với ép ích bằng ích mũ ba: ép phẩy bằng ba ích bình, ép hai phẩy bằng sáu ích. Bên trái không ép hai phẩy âm, bên phải dương — đổi dấu rõ ràng nên điểm không không là điểm uốn thật sự!",
        "f(x) = x³: f″(x) = 6x đổi dấu − → + qua x = 0 ⇒ (0, 0) là điểm uốn ✓",
    ),
    (
        "s07_x4_trap",
        "So sánh ngay với ích mũ bốn: ép hai phẩy bằng mười hai ích bình luôn không âm ở cả hai bên điểm không! Đồ thị vẫn là cái bát ngửa liên tục — hoàn toàn KHÔNG có điểm uốn!",
        "BẪY: f(x) = x⁴ có f″(x) = 12x² ≥ 0 (không đổi dấu) ⇒ KHÔNG là điểm uốn!",
    ),
    (
        "s08_cusp_inflection",
        "Đừng quên nhóm ứng viên thứ hai: điểm uốn cũng có thể xảy ra tại nơi ép hai phẩy không tồn tại, như căn bậc ba của ích tại không — tiếp tuyến thẳng đứng nhưng độ cong vẫn đổi dấu từ dương sang âm!",
        "Mở rộng: x^(1/3) tại x = 0 không có f″(0) nhưng vẫn đổi độ cong ⇒ CÓ điểm uốn!",
    ),
    (
        "s09_checklist",
        "Quy trình chuẩn ba bước xét lồi lõm và điểm uốn: tìm đủ nơi ép hai phẩy bằng không hoặc không tồn tại, lập bảng xét dấu ép hai phẩy, và chỉ chốt điểm uốn khi thấy dấu thực sự đổi!",
        "3 bước: (1) Tìm f″ = 0 & không tồn tại → (2) Bảng dấu f″ → (3) Chốt nơi đổi dấu.",
    ),
    (
        "s10_summary",
        "Tóm lại: ép hai phẩy dương là bát ngửa, âm là vòm úp, và điểm uốn đòi hỏi độ cong phải đổi dấu — tuyệt đối không chốt chỉ vì thấy ép hai phẩy bằng không!",
        "Ghi nhớ: f″ > 0 (bát ngửa) • f″ < 0 (vòm úp) • Điểm uốn ⇔ f″ ĐỔI DẤU!",
    ),
]
