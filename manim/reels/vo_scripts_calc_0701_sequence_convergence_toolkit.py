"""Vietnamese voiceover script for calc-0701-sequence-convergence-toolkit.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Một dãy số có bị chặn là chắc chắn hội tụ không? Không! Dãy trừ một mũ n bị chặn chặt giữa trừ một và một nhưng vẫn nhảy loạn không bao giờ dừng. Hôm nay ta trang bị trọn bộ bốn công cụ xét hội tụ dãy số!",
        "Bị chặn chưa đủ hội tụ: (−1)ⁿ bị chặn nhưng phân kỳ! Trang bị 4 công cụ chuẩn.",
    ),
    (
        "s02_epsilon_intuition",
        "Hiểu định nghĩa giới hạn epsilon N bằng hình ảnh cực dễ: hãy vẽ một dải băng ngang quanh L có bề rộng hai epsilon hẹp tùy ý. Dãy hội tụ về L nếu từ một chỉ số N nào đó trở đi, toàn bộ vô số điểm còn lại đều chui lọt vào trong dải băng!",
        "lim a_n = L: mọi dải (L−ε, L+ε) đều chứa tất cả a_n khi n > N.",
    ),
    (
        "s03_limit_laws",
        "Khi hai dãy đã biết chắc hội tụ, ta cộng, trừ, nhân và chia giới hạn thoải mái, miễn mẫu số khác không. Ngoài ra, nếu hàm f liên tục tại L thì ta đưa thẳng giới hạn chui vào bên trong hàm: lim của f a n bằng f của L!",
        "Quy tắc giới hạn & hàm liên tục: a_n → L, f liên tục tại L ⇒ f(a_n) → f(L).",
    ),
    (
        "s04_dominant_terms",
        "Thang so sánh tốc độ tăng trưởng thần tốc khi n ra vô cùng: log n thua xa lũy thừa n mũ alpha, lũy thừa thua xa hàm mũ a mũ n, hàm mũ thua xa n giai thừa, và n giai thừa thua xa n mũ n! Nhìn số hạng thống trị là đoán ngay giới hạn!",
        "Thang tăng trưởng (n → ∞): ln n ≪ n^α ≪ a^n ≪ n! ≪ n^n.",
    ),
    (
        "s05_squeeze_theorem",
        "Công cụ số ba là định lý kẹp: khi dãy chứa sin n hoặc cos n dao động khó chịu, hãy chặn nó giữa hai dãy đơn giản b n và c n cùng tiến về L. Bị ép chặt từ hai phía, dãy a n bắt buộc phải hội tụ về đúng L!",
        "Định lý kẹp: b_n ≤ a_n ≤ c_n và b_n, c_n → L ⇒ a_n → L!",
    ),
    (
        "s06_squeeze_example",
        "Thử ngay dãy sin n chia n. Vì sin n luôn nằm trong đoạn trừ một đến một, nên dãy bị kẹp chặt giữa trừ một chia n và cộng một chia n. Hai dãy biên đều tiến về không, suy ra ngay sin n chia n tiến về không!",
        "Ví dụ: −1/n ≤ sin(n)/n ≤ 1/n ⇒ lim sin(n)/n = 0.",
    ),
    (
        "s07_monotone_bdd",
        "Công cụ tối thượng cho dãy truy hồi là định lý đơn điệu bị chặn: nếu dãy tăng và bị chặn trên, hoặc giảm và bị chặn dưới, nó chắc chắn hội tụ! Thật kỳ diệu: bạn biết dãy hội tụ ngay cả khi chưa cần biết giới hạn là số mấy!",
        "Đơn điệu bị chặn (Weierstrass): Tăng + Bị chặn trên ⇒ chắc chắn hội tụ!",
    ),
    (
        "s08_recursive_example",
        "Áp dụng ngay cho dãy truy hồi a n cộng một bằng căn của hai cộng a n với a một bằng căn hai. Quy nạp cho thấy dãy tăng và luôn nhỏ hơn hai nên chắc chắn có giới hạn L. Cho n ra vô cùng ta giải L bằng căn của hai cộng L, ra ngay L bằng hai!",
        "a_{n+1} = √(2 + a_n) → tăng & < 2 ⇒ giải L = √(2 + L) ⇒ L = 2!",
    ),
    (
        "s09_traps",
        "Coi chừng hai cái bẫy chết người với dãy truy hồi. Thứ nhất, giải phương trình L bằng f L trước khi chứng minh tồn tại giới hạn là sai logic hoàn toàn! Ví dụ dãy trừ một mũ n không có giới hạn dù giải phương trình điểm bất động vẫn ra nghiệm!",
        "Bẫy lớn: PHẢI chứng minh dãy hội tụ trước rồi mới được giải L = f(L)!",
    ),
    (
        "s10_summary",
        "Tóm lại: phân biệt ba kiểu hành vi (hội tụ, ra vô cùng, dao động); dùng thang tăng trưởng cho phân thức; dùng định lý kẹp cho hàm dao động; và dùng đơn điệu bị chặn trước khi giải phương trình giới hạn cho dãy truy hồi!",
        "4 công cụ chuẩn: dải ε–N • thang tăng trưởng • định lý kẹp • đơn điệu bị chặn.",
    ),
]
