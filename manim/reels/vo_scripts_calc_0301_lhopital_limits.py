"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0301_lhopital_limits.py:
Quy tắc L'Hôpital: Cuộc đua tốc độ và những cái bẫy cần tránh.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Khi tử số và mẫu số cùng tiến về không, tỉ số ép chia gờ giống như một cuộc đua về đích: ai giảm nhanh hơn sẽ thắng! Quy tắc Lô-pi-tan cho phép ta so sánh vận tốc ép phẩy chia gờ phẩy ngay tại điểm xét — nhưng nếu áp dụng mù quáng, nó sẽ cho ngay đáp số sai!",
        "Dạng vô định 0/0 là cuộc đua tốc độ về 0: L'Hôpital so sánh f′/g′ — nhưng dùng mù quáng sẽ sai!",
    ),
    (
        "s02_intuition",
        "Giả sử cả ép và gờ đều bằng không tại điểm a. Phóng to cực đại quanh a, hai đường cong hóa thành hai tiếp tuyến với hệ số góc ép phẩy a và gờ phẩy a. Khoảng cách ích trừ a lập tức triệt tiêu, chỉ còn lại tỉ số hai độ dốc!",
        "Sát x = a (khi f(a) = g(a) = 0):  f(x)/g(x) ≈ [f′(a)(x−a)] / [g′(a)(x−a)] = f′(a) / g′(a)!",
    ),
    (
        "s03_statement",
        "Quy tắc chuẩn xác: chỉ khi giới hạn có dạng không chia không hoặc vô cực chia vô cực, ta mới được thay ép chia gờ bằng đạo hàm tử ép phẩy chia đạo hàm mẫu gờ phẩy — nhớ là đạo hàm riêng từng phần, tuyệt đối không dùng quy tắc thương!",
        "Điều kiện: chỉ dùng khi dạng 0/0 hoặc ∞/∞. Đạo hàm RIÊNG tử và mẫu:  lim f/g = lim f′/g′ (KHÔNG dùng quy tắc thương!).",
    ),
    (
        "s04_ex_0_0",
        "Thử ví dụ không chia không: lim của e mũ hai ích trừ một chia ích khi ích về không. Thay không vào được không chia không — hợp lệ! Đạo hàm tử cho hai e mũ hai ích, mẫu cho một. Thay không vào lại thu ngay đáp số hai.",
        "Ví dụ 0/0: lim_{x→0} (e²ˣ − 1)/x  =  lim_{x→0} (2e²ˣ)/1  =  2!",
    ),
    (
        "s05_ex_inf",
        "Thử tiếp dạng vô cực chia vô cực: lim của lô-ga-rít ích chia ích khi ích ra vô cực. Đạo hàm tử là một chia ích, mẫu là một. Khi ích ra vô cực, tỉ số về không — chứng tỏ đường thẳng ích thắng tuyệt đối tốc độ tăng của lô-ga-rít!",
        "Ví dụ ∞/∞: lim_{x→∞} ln(x)/x  =  lim_{x→∞} (1/x)/1  =  0  (x tăng nhanh hơn ln x rất nhiều!).",
    ),
    (
        "s06_repeat",
        "Nếu đạo hàm một lần mà vẫn gặp không chia không, bạn có thể áp dụng thêm lần nữa! Ví dụ một trừ cô-sin ích chia ích bình: lần một ra sin ích chia hai ích vẫn là không chia không; lần hai ra cô-sin ích chia hai, cho ngay một phần hai.",
        "Áp dụng liên tiếp: (1 − cos x)/x² → sin x/(2x) → cos x/2 → 1/2!",
    ),
    (
        "s07_other_forms",
        "Còn các dạng vô định khác như không nhân vô cực, vô cực trừ vô cực, hay một mũ vô cực? Luôn biến đổi về phân số không chia không hoặc vô cực chia vô cực trước — riêng dạng lũy thừa thì lấy lô-ga-rít tự nhiên để hạ số mũ xuống!",
        "Biến đổi về 0/0 hoặc ∞/∞ trước:  0·∞ (đẩy xuống mẫu)  •  ∞−∞ (quy đồng)  •  1^∞ (lấy ln).",
    ),
    (
        "s08_trap_nonind",
        "Đây là cái bẫy nguy hiểm nhất! Xét lim của ích cộng hai chia ích cộng một khi ích về không. Đáp số rõ ràng là hai chia một bằng hai! Nhưng nếu quên kiểm tra dạng vô định mà vội đạo hàm tử mẫu, bạn sẽ ra một chia một bằng một — sai hoàn toàn!",
        "BẪY SAI: lim_{x→0} (x+2)/(x+1) = 2/1 = 2 (KHÔNG phải 0/0!). Đạo hàm bừa sẽ ra 1/1 = 1 — SAI!",
    ),
    (
        "s09_trap_loop",
        "Ngoài ra còn bẫy vòng lặp: với căn của ích bình cộng một chia ích khi ích ra vô cực, đạo hàm hai lần lại quay về đúng biểu thức ban đầu! Lúc đó hãy chia cả tử và mẫu cho ích là xong ngay trong một dòng.",
        "Bẫy vòng lặp: √(x²+1)/x khi x → ∞ đạo hàm sẽ xoay vòng — mẹo nhanh: chia tử mẫu cho x ⇒ 1!",
    ),
    (
        "s10_summary",
        "Tóm lại: trước khi gọi Lô-pi-tan, luôn kiểm tra đúng dạng không chia không hoặc vô cực chia vô cực; đạo hàm riêng tử và mẫu; và đừng quên các mẹo chia bậc cao nhất hay lấy lô-ga-rít cho bài khó hơn!",
        "3 nguyên tắc L'Hôpital: (1) Check đúng 0/0 hoặc ∞/∞  •  (2) Đạo hàm riêng f′/g′  •  (3) Tránh bẫy vòng lặp!",
    ),
]
