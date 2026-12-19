"""Vietnamese voiceover script for calc-0103-limit-laws-squeeze-asymptotes.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Hàm x bình nhân sin của một chia x dao động điên cuồng gần gốc tọa độ khiến mọi quy tắc tách tích đều bó tay — vậy làm sao tính gọn giới hạn của nó đúng bằng không chỉ trong hai dòng?",
        "Quy tắc giới hạn, nguyên lý kẹp & tiệm cận — bộ công cụ thực chiến!",
    ),
    (
        "s02_basic_laws",
        "Nếu hai hàm f và g đều có giới hạn hữu hạn tại a, bạn được phép tách tự do tổng, hiệu, tích và thương — miễn là giới hạn của mẫu số khác không! Đây là điều kiện cực kỳ hay bị quên trong bài thi!",
        "Tách tổng/hiệu/tích/thương khi CẢ HAI giới hạn hữu hạn (mẫu ≠ 0!).",
    ),
    (
        "s03_indeterminate",
        "Cảnh giác bảy dạng vô định kinh điển: không chia không, vô cực chia vô cực, không nhân vô cực, vô cực trừ vô cực, một mũ vô cực, không mũ không và vô cực mũ không! Tuyệt đối không được đoán ngay kết quả!",
        "7 dạng vô định: 0/0 • ∞/∞ • 0·∞ • ∞−∞ • 1^∞ • 0⁰ • ∞⁰.",
    ),
    (
        "s04_factor_rationalize",
        "Với dạng không chia không của đa thức hay căn thức, hai chiêu giải nhanh nhất là: phân tích nhân tử để khử nghiệm chung, hoặc nhân liên hợp để xóa dấu căn bậc hai trước khi thay số!",
        "Khử 0/0: phân tích nhân tử hoặc nhân lượng liên hợp!",
    ),
    (
        "s05_squeeze_thm",
        "Khi hàm bị dao động mạnh khiến quy tắc tách tích vô hiệu, hãy gọi ngay nguyên lý kẹp! Nếu hàm f luôn bị kẹp giữa hai hàm g và h, và cả hai hàm biên cùng tiến về L tại a, thì hàm f ở giữa bắt buộc tiến về L!",
        "Nguyên lý kẹp: g(x) ≤ f(x) ≤ h(x) và lim g = lim h = L ⇒ lim f = L!",
    ),
    (
        "s06_squeeze_example",
        "Áp dụng ngay cho x bình nhân sin một chia x: vì sin luôn nằm giữa trừ một và một, nên hàm bị kẹp chặt giữa trừ x bình và cộng x bình. Khi x về không, cả hai biên cùng về không nên giới hạn ở giữa bằng không tròn trĩnh!",
        "−x² ≤ x² sin(1/x) ≤ x² ⇒ lim_{x→0} x² sin(1/x) = 0!",
    ),
    (
        "s07_classic_sinc",
        "Nhờ nguyên lý kẹp trên đường tròn đơn vị, ta chứng minh được giới hạn vàng lượng giác: sin x chia x tiến về đúng một khi x tiến về không! Giới hạn này là nền móng trực tiếp để tính đạo hàm của sin x!",
        "Giới hạn vàng: lim_{x→0} (sin x) / x = 1  (khi x tính bằng radian!).",
    ),
    (
        "s08_limits_inf",
        "Khi x tiến ra cộng hoặc trừ vô cực, hãy chia cả tử lẫn mẫu cho lũy thừa cao nhất của x. Nếu bậc tử nhỏ hơn mẫu thì giới hạn bằng không; bằng nhau thì ra tỷ số hai hệ số đầu; lớn hơn thì vọt ra vô cực!",
        "Giới hạn tại ∞: so sánh bậc tử và bậc mẫu (nhỏ→0, bằng→hệ số đầu).",
    ),
    (
        "s09_asymptotes",
        "Từ giới hạn đọc thẳng ba loại tiệm cận của đồ thị: tiệm cận đứng tại nơi hàm vọt ra vô cực; tiệm cận ngang khi x ra vô cực mà y dừng ở số hữu hạn; và tiệm cận xiên khi bậc tử lớn hơn bậc mẫu đúng một bậc!",
        "3 loại tiệm cận: Đứng (x = a) • Ngang (y = L) • Xiên (y = mx + b).",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: chỉ tách giới hạn khi cả hai hữu hạn và mẫu khác không; nhận diện bảy dạng vô định; dùng nguyên lý kẹp trị hàm dao động như sin một chia x; và so sánh bậc khi x ra vô cực để tìm nhanh tiệm cận!",
        "Quy tắc (mẫu ≠ 0) • 7 vô định • Nguyên lý kẹp • Tiệm cận đứng/ngang/xiên.",
    ),
]
