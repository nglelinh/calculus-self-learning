"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0305_newton_convergence.py:
Phương pháp Newton-Raphson — công thức tiếp tuyến, tốc độ hội tụ bậc 2 và 3 bẫy thất bại.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao tìm căn bậc hai của hai chính xác đến tám chữ số thập phân chỉ sau đúng ba phép tính? Phương pháp Newton dùng đường tiếp tuyến thay cho đường cong, nhân đôi số chữ số đúng sau mỗi bước lặp!",
        "Phương pháp Newton: nhân đôi số chữ số đúng mỗi bước — 3 bước ra √2 cực sát!",
    ),
    (
        "s02_tangent_idea",
        "Ý tưởng hình học cực kỳ thanh thoát: từ điểm đoán ích en nờ, ta vẽ tiếp tuyến của đồ thị tại đó rồi trượt thẳng xuống chỗ tiếp tuyến cắt trục hoành — điểm cắt mới chính là ích en nờ cộng một!",
        "Ý tưởng: vẽ tiếp tuyến tại (xₙ, f(xₙ)) → lấy giao điểm trục hoành làm xₙ₊₁!",
    ),
    (
        "s03_formula",
        "Từ phương trình đường tiếp tuyến, ta rút ra ngay công thức huyền thoại: ích en nờ cộng một bằng ích en nờ trừ đi ép của ích en nờ chia cho ép phẩy của ích en nờ!",
        "Công thức Newton:  xₙ₊₁ = xₙ − f(xₙ) / f′(xₙ)   (điều kiện f′(xₙ) ≠ 0).",
    ),
    (
        "s04_sqrt2_setup",
        "Thử tìm căn hai bằng cách giải phương trình ép ích bằng ích bình trừ hai bằng không: đạo hàm là hai ích, rút gọn công thức lặp thành trung bình cộng của ích en nờ và hai chia ích en nờ!",
        "Giải x² − 2 = 0:  xₙ₊₁ = xₙ − (xₙ² − 2)/(2xₙ) = ½ (xₙ + 2/xₙ)!",
    ),
    (
        "s05_sqrt2_steps",
        "Bắt đầu từ ích không bằng một: bước một ra một phẩy năm; bước hai ra một phẩy bốn một sáu bảy; bước ba ra một phẩy bốn một bốn hai một năm — đã trúng năm chữ số thập phân ngay lập tức!",
        "x₀ = 1 → x₁ = 1.5 → x₂ = 1.4167 → x₃ = 1.414215  (√2 ≈ 1.41421356)!",
    ),
    (
        "s06_quadratic_speed",
        "Tại sao Newton nhanh khủng khiếp so với chia đôi? Vì sai số bước sau tỉ lệ với bình phương sai số bước trước! Sai số một phần trăm sau một bước rơi thẳng xuống một phần vạn!",
        "Hội tụ bậc 2: |eₙ₊₁| ≈ C · |eₙ|²  (10⁻² → 10⁻⁴ → 10⁻⁸ chỉ trong 2 bước!).",
    ),
    (
        "s07_fail_zero_deriv",
        "Nhưng sức mạnh đi kèm rủi ro: thất bại thứ nhất là rơi trúng điểm cực trị có ép phẩy bằng không — tiếp tuyến nằm ngang song song trục hoành nên phép chia cho không làm thuật toán nổ tung!",
        "BẪY 1: f′(xₙ) = 0 ⇒ tiếp tuyến nằm ngang, KHÔNG cắt trục hoành (chia cho 0!).",
    ),
    (
        "s08_fail_cycle_far",
        "Thất bại thứ hai là chọn điểm đầu ích không quá xa nghiệm: dãy lặp có thể nhảy qua lại vô tận giữa hai giá trị như con lắc, hoặc phóng thẳng ra vô cực không bao giờ quay lại!",
        "BẪY 2 & 3: chọn x₀ xa nghiệm ⇒ dao động vòng lặp (cycle) hoặc phân kỳ ra ∞!",
    ),
    (
        "s09_practical_combo",
        "Bí quyết thực chiến của các phần mềm tính toán: chạy vài bước chia đôi để nhốt nghiệm an toàn vào một khoảng hẹp trước, rồi mới bật Newton tăng tốc về đích với độ chính xác cực cao!",
        "Mẹo thực chiến: Chia đôi trước (an toàn) → Newton sau (tăng tốc bậc 2)!",
    ),
    (
        "s10_summary",
        "Tóm lại: công thức ích en nờ trừ ép chia ép phẩy hội tụ bậc hai siêu nhanh, nhưng luôn nhớ chọn ích không đủ gần nghiệm và tránh xa các điểm có đạo hàm bằng không!",
        "Ghi nhớ: xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ) • Hội tụ bậc 2 • Tránh f′ = 0 & x₀ quá xa!",
    ),
]
