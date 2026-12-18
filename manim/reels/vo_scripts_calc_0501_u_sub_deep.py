"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0501_u_sub_deep.py:
Phép đổi biến tích phân — đổi cận an toàn và bẫy thường gặp.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tính tích phân từ không đến một của hai ích nhân e mũ ích bình đê ích. Nếu đặt u bằng ích bình rồi quên đổi cận, bạn sẽ mất điểm oan ngay lập tức! Đổi biến là quy tắc dây chuyền đi ngược, và chỉ cần nắm đúng ba mảnh ghép là không bao giờ sai.",
        "∫₀¹ 2x · e^(x²) dx: đặt u = x² mà quên đổi cận là sai ngay! Chỉ cần nắm đúng 3 mảnh ghép.",
    ),
    (
        "s02_three_pieces",
        "Khi đặt u bằng gờ ích, bạn phải đồng thời thay đủ cả ba thứ: biểu thức theo ích đổi sang u, vi phân đê ích đổi qua đê u bằng gờ phẩy ích đê ích, và hai cận a, b đổi thành gờ a và gờ b.",
        "Đủ 3 mảnh khi đặt u = g(x):  (1) hàm → f(u)  •  (2) g′(x)dx → du  •  (3) cận [a, b] → [g(a), g(b)].",
    ),
    (
        "s03_ex_setup",
        "Thử áp dụng ngay cho tích phân từ không đến một của hai ích nhân e mũ ích bình đê ích. Chọn u bằng ích bình — phần lõi nằm sâu bên trong hàm mũ.",
        "Ví dụ 1: I = ∫₀¹ 2x · e^(x²) dx. Chọn phần lõi u = x² ⇒ du = 2x dx!",
    ),
    (
        "s04_ex_bounds",
        "Đạo hàm cho đê u bằng hai ích đê ích, khớp hoàn hảo với phần còn lại! Bây giờ đổi cận: ích bằng không thì u bằng không; ích bằng một thì u bằng một. Tích phân mới gọn đến bất ngờ: từ không đến một của e mũ u đê u, bằng e trừ một!",
        "Đổi cận: x = 0 → u = 0; x = 1 → u = 1 ⇒ I = ∫₀¹ eᵘ du = e¹ − e⁰ = e − 1 ✓",
    ),
    (
        "s05_trap_bounds",
        "Cái bẫy số một là giữ nguyên cận cũ khi biểu thức đã đổi sang u! Ví dụ tích phân từ một đến hai của hai ích chia ích bình cộng một: cận đúng theo u phải là từ hai đến năm, chứ tuyệt đối không phải từ một đến hai.",
        "BẪY 1: Giữ cận cũ! Với u = x² + 1: x ∈ [1, 2] PHẢI đổi thành u ∈ [2, 5]!",
    ),
    (
        "s06_trap_order",
        "Cái bẫy số hai là tự ý sắp xếp lại cận từ bé đến lớn! Nếu đặt u bằng một trừ ích trên đoạn không đến hai, cận dưới biến thành một, cận trên biến thành âm một — phải giữ nguyên thứ tự đó, hoặc đảo cận kèm thêm dấu trừ.",
        "BẪY 2: Đổi thứ tự cận! u = 1 − x: ∫₀² thành ∫₁⁻¹ (không phải ∫⁻¹₁, trừ khi thêm dấu −).",
    ),
    (
        "s07_odd_magic",
        "Phép đổi biến còn mang lại siêu năng lực với đoạn đối xứng từ trừ a đến a! Nếu hàm ép là hàm lẻ, đặt u bằng trừ ích chứng minh ngay tích phân bằng không mà không cần tìm nguyên hàm!",
        "Đoạn đối xứng [−a, a]: nếu f(−x) = −f(x) (hàm lẻ) ⇒ ∫₋ₐᵃ f(x) dx = 0 ngay lập tức!",
    ),
    (
        "s08_odd_ex",
        "Ví dụ tích phân từ trừ pi đến pi của ích mũ ba nhân cô-sin ích đê ích. Vì ích mũ ba lẻ còn cô-sin ích chẵn, tích là hàm lẻ — đáp số đúng bằng không trong đúng một giây!",
        "Ví dụ 2: ∫₋π^π x³ cos x dx = 0 (lẻ × chẵn = hàm lẻ trên đoạn đối xứng [−π, π])!",
    ),
    (
        "s09_even_ex",
        "Còn nếu ép là hàm chẵn, hai nửa trái phải bằng hệt nhau nên tích phân từ trừ a đến a gấp đôi tích phân từ không đến a — tiết kiệm một nửa công tính toán!",
        "Nếu f(−x) = f(x) (hàm chẵn) ⇒ ∫₋ₐᵃ f(x) dx = 2 ∫₀ᵃ f(x) dx (gọn hơn một nửa!).",
    ),
    (
        "s10_summary",
        "Tóm lại: đặt u là phải đổi đủ cả ba — hàm, vi phân và hai cận đúng thứ tự. Gặp đoạn đối xứng, hãy kiểm tra chẵn lẻ trước tiên để có cơ hội chốt đáp số trong một nốt nhạc!",
        "Ghi nhớ: đổi đủ (hàm, du, cận đúng thứ tự) và luôn kiểm tra chẵn/lẻ trên [−a, a]!",
    ),
]
