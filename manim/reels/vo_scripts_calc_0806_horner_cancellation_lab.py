"""Vietnamese voiceover script for calc-0806-horner-cancellation-lab.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao trên máy tính chuẩn sáu mươi tư bit, phép tính một trừ cos của mười mũ trừ tám lại trả về đúng số không tròn trĩnh? Đằng sau lỗi nhỏ đó là bí mật về sai số dấu phẩy động, sơ đồ Horner và cách máy tính thực sự tính sin và exp!",
        "1 − cos(10⁻⁸) trên máy tính = 0.0! Bí mật của sai số IEEE 754 & sơ đồ Horner.",
    ),
    (
        "s02_machine_epsilon",
        "Số thực trên máy tính chỉ lưu được khoảng mười sáu chữ số thập phân có nghĩa trong chuẩn IEEE bảy năm tư. Số dương nhỏ nhất epsilon sao cho một cộng epsilon vẫn khác một gọi là epsilon máy, xấp xỉ hai phẩy hai nhân mười mũ trừ mười sáu!",
        "IEEE 754 FP64: ε_máy ≈ 2.22 × 10⁻¹⁶ (~15–17 chữ số có nghĩa).",
    ),
    (
        "s03_cancellation",
        "Khi ta lấy hai số rất gần nhau trừ đi nhau, các chữ số đầu giống nhau bị triệt tiêu sạch sẽ, chỉ còn lại phần nhiễu làm tròn ở đuôi. Đó là triệt tiêu thảm họa! Với x bằng mười mũ trừ tám, cos x bị làm tròn đúng bằng một nên kết quả sai một trăm phần trăm!",
        "Triệt tiêu thảm họa: trừ hai số gần bằng nhau làm mất sạch chữ số có nghĩa!",
    ),
    (
        "s04_trig_fix",
        "Cách sửa vô cùng thanh lịch bằng lượng giác sơ cấp: thay vì tính một trừ cos x, hãy viết lại thành hai lần sin bình của x chia hai. Không còn phép trừ hai số gần nhau, máy tính giữ trọn đủ mười sáu chữ số chính xác!",
        "Sửa lỗi: 1 − cos x = 2 sin²(x/2) — loại bỏ hoàn toàn phép trừ nguy hiểm!",
    ),
    (
        "s05_u_curve",
        "Khi tính đạo hàm bằng sai phân hữu hạn với bước h, ta gặp hai kẻ thù đối nghịch. Nếu h quá lớn thì sai số chặt cụt tỷ lệ thuận với h. Nếu h quá nhỏ thì sai số làm tròn chia h bùng nổ theo epsilon chia h!",
        "Hai nguồn sai số: chặt cụt O(h) vs làm tròn O(ε/h) — tạo đường cong chữ U!",
    ),
    (
        "s06_optimal_h",
        "Cân bằng hai số hạng h và epsilon chia h bằng bất đẳng thức Cauchy, ta tìm được bước h tối ưu bằng căn bậc hai của epsilon máy, khoảng mười lăm triệu phần tỷ! Sai phân trung tâm tốt hơn nữa, cho bước tối ưu cỡ căn bậc ba của epsilon!",
        "Bước tối ưu: sai phân tiến h* ≈ √ε ≈ 1.5×10⁻⁸ • trung tâm h* ≈ ∛ε ≈ 6×10⁻⁶!",
    ),
    (
        "s07_horner_scheme",
        "Để tính một đa thức Taylor bậc n mà không tốn công nâng lũy thừa x mũ k, máy tính dùng sơ đồ Horner: nhóm lồng nhau như củ hành từ trong ra ngoài. Số phép nhân giảm mạnh từ n bình xuống đúng n phép nhân và n phép cộng!",
        "Sơ đồ Horner: p(x) = a₀ + x(a₁ + x(a₂ + …)) — chỉ n phép nhân, nhanh & ổn định!",
    ),
    (
        "s08_range_reduction",
        "Một mẹo nữa là đa thức Taylor chỉ hội tụ nhanh khi x nằm sát số không. Để tính e mũ x với x lớn, ta tách x thành k lần log tự nhiên của hai cộng r nhỏ. Tính e mũ r bằng đa thức ngắn, rồi dịch bit để nhân hai mũ k siêu tốc!",
        "Thu gọn miền: eˣ = 2ᵏ · eʳ với |r| ≤ ln(2)/2 — đa thức bậc thấp vẫn siêu chính xác!",
    ),
    (
        "s09_ai_fp16",
        "Trong học sâu hiện đại, thẻ đồ họa thường tính bằng số mười sáu bit để tăng tốc gấp nhiều lần. Vì epsilon máy lúc này rất lớn, việc áp dụng ổn định số học như trừ max trước khi tính softmax là điều bắt buộc để mô hình không bị NaN!",
        "Trong AI (FP16/BF16), ε lớn hơn FP64 rất nhiều ⇒ bắt buộc ổn định số học!",
    ),
    (
        "s10_summary",
        "Bốn thói quen tính toán an toàn: tránh trừ hai số gần nhau, chọn bước h cân bằng theo căn bậc hai hoặc căn bậc ba của epsilon, luôn tính đa thức bằng sơ đồ Horner, và thu gọn miền trước khi gọi khai triển Taylor!",
        "4 quy tắc vàng: khử triệt tiêu • h tối ưu • Horner O(n) • thu gọn miền!",
    ),
]
