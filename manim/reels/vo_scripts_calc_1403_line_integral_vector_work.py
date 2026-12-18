"""Vietnamese voiceover script for calc-1403-line-integral-vector-work.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đẩy một kiện hàng đi qua một cơn gió xoáy dọc theo đường cong C: gió lúc thổi cùng chiều giúp bạn, lúc thổi ngược chiều cản bạn! Tổng công mà trường lực thực hiện chính là tích phân đường loại hai!",
        "Tổng công của trường lực F dọc theo đường cong có hướng C là tích phân đường loại hai.",
    ),
    (
        "s02_two_forms",
        "Có hai cách viết tương đương của tích phân đường loại hai. Dạng vectơ là tích phân F chấm d r. Khi khai triển F bằng P, Q và d r bằng d x, d y, ta được dạng tọa độ cực quen thuộc: tích phân P d x cộng Q d y!",
        "Hai dạng tương đương: ∫_C F·dr  =  ∫_C (P dx + Q dy).",
    ),
    (
        "s03_vs_type1",
        "So sánh ngay với tích phân đường loại một để không bao giờ nhầm. Loại một theo vi phân cung d s không đổi dấu khi đi ngược. Còn loại hai là công cơ học nên đảo ngược chiều đường cong sẽ đổi dấu ngay lập tức!",
        "Loại 1 (ds): ∫_{−C} = +∫_C  •  Loại 2 (dr): ∫_{−C} = −∫_C (đổi dấu!).",
    ),
    (
        "s04_three_steps",
        "Quy trình tính trực tiếp gồm ba bước cực kỳ sạch sẽ. Bước một: tham số hóa r t với t đi đúng chiều từ điểm đầu đến điểm cuối. Bước hai: tính đạo hàm r phẩy t. Bước ba: lấy tích vô hướng F r t chấm r phẩy t rồi tích phân theo t!",
        "3 bước chuẩn: r(t) đúng chiều → tính r'(t) → ∫ₐᵇ F(r(t)) · r'(t) dt.",
    ),
    (
        "s05_notice_cancel",
        "Để ý điều cực đẹp: trong công thức F chấm r phẩy d t, bạn không hề phải tính căn bậc hai độ dài r phẩy t như loại một! Nhân tử tốc độ đã tự triệt tiêu khi ghép vectơ tiếp tuyến đơn vị T với d s!",
        "T·ds = (r'/‖r'‖)·(‖r'‖ dt) = r'(t) dt — không còn căn bậc hai!",
    ),
    (
        "s06_example_setup",
        "Thử ngay trường lực xoáy F bằng trừ y, x dọc theo đường tròn đơn vị ngược chiều kim đồng hồ. Chọn x bằng cos t, y bằng sin t với t từ không đến hai pi. Ta có F theo t bằng trừ sin t, cos t và r phẩy t cũng đúng bằng trừ sin t, cos t!",
        "Ví dụ: F = (−y, x) trên đường tròn đơn vị → r(t) = (cos t, sin t), r'(t) = (−sin t, cos t).",
    ),
    (
        "s07_example_calc",
        "Lấy tích vô hướng: trừ sin nhân trừ sin cộng cos nhân cos bằng sin bình cộng cos bình, gọn đẹp đúng bằng một! Tích phân từ không đến hai pi của một cho công bằng đúng hai pi. Trường xoáy luôn đẩy cùng chiều đi!",
        "F(r(t))·r'(t) = sin²t + cos²t = 1 ⇒ W = ∫₀^{2π} 1 dt = 2π > 0!",
    ),
    (
        "s08_shortcut_conservative",
        "Mẹo kiểm tra thần tốc trước khi tham số hóa: xem đạo hàm riêng P theo y có bằng Q theo x không! Nếu có trên miền đơn liên, trường lực bảo toàn có hàm thế f, và công chỉ phụ thuộc hai đầu mút: f điểm cuối trừ f điểm đầu!",
        "Nếu ∂P/∂y = ∂Q/∂x (miền đơn liên): ∫_C F·dr = f(B) − f(A) (và bằng 0 trên vòng kín!).",
    ),
    (
        "s09_traps",
        "Coi chừng hai cái bẫy hay gặp nhất. Thứ nhất, viết cận t sai chiều từ lớn đến nhỏ mà không kiểm tra điểm đầu và điểm cuối của mũi tên C. Thứ hai, quên dấu trừ trong biểu thức P d x cộng Q d y khi tách riêng từng đoạn cong!",
        "2 bẫy lớn: tham số hóa ngược chiều mũi tên C • sai dấu khi tách P dx + Q dy.",
    ),
    (
        "s10_summary",
        "Tóm lại: luôn kiểm tra trường bảo toàn trước tiên; nếu không, tham số hóa đúng chiều đi, lấy tích vô hướng F chấm r phẩy rồi tích phân theo t. Nhớ rằng đổi chiều đường cong luôn làm đổi dấu tích phân đường loại hai!",
        "Tóm tắt: kiểm tra bảo toàn → r(t) đúng chiều → ∫ F(r(t))·r'(t) dt (đổi chiều đổi dấu).",
    ),
]
