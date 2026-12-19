"""Vietnamese voiceover script for calc-0805-gibbs-weierstrass-audit.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao cộng thêm hàng nghìn sóng sin trơn tru lại vẫn để lại một cái gai nhọn gần chín phần trăm ở góc sóng vuông? Và tại sao giới hạn của các hàm liên tục đôi khi lại bị đứt gãy? Hôm nay ta giải mã hội tụ đều và hiện tượng Gibbs!",
        "Cộng hàng nghìn sóng sin vẫn còn gai nhọn ~9% ở góc sóng vuông — bí mật của Gibbs!",
    ),
    (
        "s02_pointwise_trap",
        "Xét dãy hàm f n x bằng x mũ n trên đoạn không đến một. Với mọi x nhỏ hơn một, x mũ n tiến về không; nhưng ngay tại x bằng một, nó luôn bằng một. Mọi hàm f n đều liên tục, thế mà giới hạn từng điểm lại bị nhảy bậc!",
        "f_n(x) = xⁿ trên [0,1]: từng hàm liên tục nhưng giới hạn bị đứt gãy tại x = 1!",
    ),
    (
        "s03_uniform_tube",
        "Hội tụ đều khắc phục điều đó bằng một cái ống hình chữ nhật bề rộng hai epsilon bao quanh hàm giới hạn f x. Ta đòi hỏi với mọi x trên toàn miền cùng lúc, đồ thị f n x phải nằm gọn trong ống kể từ một chỉ số N duy nhất!",
        "Hội tụ đều: sup_x |f_n(x) − f(x)| → 0 — một chỉ số N dùng chung cho mọi x!",
    ),
    (
        "s04_m_test",
        "Để chứng minh một chuỗi hàm hội tụ đều mà không phải đoán giới hạn trước, ta dùng tiêu chuẩn Weierstrass M test. Nếu trị tuyệt đối của u n x bị chặn trên bởi hằng số M n, và chuỗi số M n hội tụ, thì chuỗi hàm hội tụ đều và tuyệt đối!",
        "Weierstrass M-test: |u_n(x)| ≤ M_n và ∑ M_n < ∞ ⇒ ∑ u_n(x) hội tụ đều!",
    ),
    (
        "s05_swap_limits",
        "Điều tuyệt vời nhất của hội tụ đều là nó cho phép ta đổi thứ tự các phép toán giải tích. Giới hạn đều của dãy hàm liên tục chắc chắn liên tục, và ta được quyền đẩy dấu giới hạn vào bên trong dấu tích phân trên đoạn hữu hạn!",
        "Hội tụ đều cho phép: giữ tính liên tục và ∫ lim f_n = lim ∫ f_n trên [a,b]!",
    ),
    (
        "s06_derivative_caution",
        "Nhưng đừng vội mừng với phép lấy đạo hàm! Ngay cả khi f n hội tụ đều về f, đạo hàm f n phẩy vẫn có thể không tiến về f phẩy. Muốn đổi giới hạn với đạo hàm, chính dãy đạo hàm f n phẩy phải là dãy hội tụ đều!",
        "Cẩn thận đạo hàm: cần f_n' hội tụ đều thì mới có (lim f_n)' = lim f_n'!",
    ),
    (
        "s07_square_wave",
        "Giờ áp dụng vào chuỗi Fourier của sóng vuông lẻ có biên độ một. Vì hàm lẻ, mọi hệ số cos đều bằng không; chỉ còn các sóng sin tần số lẻ: sin x cộng một phần ba sin ba x cộng một phần năm sin năm x, nhân bốn chia pi!",
        "Sóng vuông: f(x) = (4/π) [ sin x + (1/3) sin 3x + (1/5) sin 5x + … ].",
    ),
    (
        "s08_gibbs_phenomenon",
        "Quan sát gần điểm nhảy bậc x bằng không: khi ta tăng số hạng N lên rất lớn, đỉnh vọt lố tiến sát lại biên không, nhưng độ cao của nó không hề biến mất! Nó luôn bằng khoảng không phẩy không chín lần bước nhảy, tức gần chín phần trăm!",
        "Hiện tượng Gibbs: đỉnh vọt lố ≈ 8.95% độ cao bước nhảy, không biến mất khi N → ∞!",
    ),
    (
        "s09_why_gibbs",
        "Vì sao lại như vậy? Vì hàm sóng vuông bị gián đoạn, nên theo định lý hội tụ đều, các tổng riêng Fourier liên tục không thể hội tụ đều quanh điểm nhảy bậc. Càng nhiều sóng sin, cái gai càng hẹp lại nhưng biên độ vẫn giữ nguyên!",
        "Hàm liên tục không thể hội tụ đều về hàm gián đoạn quanh điểm nhảy bậc!",
    ),
    (
        "s10_summary",
        "Ghi nhớ ba quy tắc vàng: hội tụ từng điểm có thể làm mất tính liên tục; kiểm tra nhanh hội tụ đều bằng M test; và hiện tượng Gibbs trong chuỗi Fourier là hệ quả tất yếu khi xấp xỉ bước nhảy bằng sóng trơn!",
        "M-test chứng minh hội tụ đều • Gibbs (~9%) là dấu hiệu của bước nhảy gián đoạn!",
    ),
]
