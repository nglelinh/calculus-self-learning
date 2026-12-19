"""Vietnamese voiceover script for calc-0402-signed-area-properties.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đừng bao giờ nhầm tích phân xác định với diện tích hình học! Tích phân từ không đến hai pi của sin x bằng đúng không, dù đồ thị có hai bướu sóng rất lớn. Chìa khóa nằm ở hai chữ: diện tích có dấu!",
        "Tích phân xác định là diện tích có dấu: ∫₀^{2π} sin(x) dx = 0!",
    ),
    (
        "s02_signed_area",
        "Phần đồ thị nằm phía trên trục hoành được tính dấu cộng, phần nằm dưới trục hoành bị tính dấu trừ. Vì vậy tích phân xác định bằng diện tích phần trên trừ diện tích phần dưới. Muốn tính diện tích hình học thuần túy, bạn bắt buộc phải gắn dấu giá trị tuyệt đối vào hàm số!",
        "Tích phân = S_trên − S_dưới • Diện tích hình học = ∫ |f(x)| dx.",
    ),
    (
        "s03_bounds_rules",
        "Ba quy tắc đổi cận giúp bạn không bao giờ sai dấu. Thứ nhất, tích phân từ a đến a luôn bằng không. Thứ hai, đảo ngược hai cận từ b đến a sẽ làm đổi dấu tích phân. Thứ ba, tính chất cộng đoạn cho phép tách cận tại mọi điểm c bất kỳ, kể cả khi c nằm ngoài đoạn a b!",
        "3 quy tắc cận: ∫ₐᵃ = 0 • ∫_b^a = −∫ₐᵇ • ∫ₐᵇ = ∫ₐᶜ + ∫_c^b (c bất kỳ).",
    ),
    (
        "s04_symmetry_even_odd",
        "Mẹo tăng tốc số một là đối xứng trên đoạn đối xứng từ trừ a đến a. Nếu f là hàm lẻ như x mũ ba hay sin x, hai phần dương và âm triệt tiêu hoàn toàn nên kết quả bằng không ngay! Nếu f là hàm chẵn như x bình hay cos x, ta chỉ cần tính hai lần tích phân từ không đến a.",
        "Trên [−a, a]: hàm lẻ ⇒ 0 • hàm chẵn ⇒ 2∫₀ᵃ f(x) dx.",
    ),
    (
        "s05_periodicity",
        "Với hàm tuần hoàn chu kỳ T, tích phân trên bất kỳ đoạn nào có độ dài đúng một chu kỳ T đều cho cùng một giá trị như nhau! Nhờ đó bạn có thể tịnh tiến cận tích phân về đoạn đẹp nhất như từ không đến T hoặc trừ T chia hai đến T chia hai.",
        "Hàm tuần hoàn chu kỳ T: ∫ₐ^{a+T} f(x) dx = ∫₀ᵀ f(x) dx (mọi a).",
    ),
    (
        "s06_king_property",
        "Đây là tuyệt chiêu ít người nhớ nhưng cực kỳ lợi hại: tính chất vua! Tích phân từ a đến b của f x bằng đúng tích phân từ a đến b của f của a cộng b trừ x. Mẹo này biến nhiều tích phân lượng giác phức tạp thành một phép cộng đơn giản!",
        "Tính chất vua: ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx.",
    ),
    (
        "s07_king_example",
        "Thử ngay tích phân I từ không đến pi chia hai của sin mũ ba chia cho sin mũ ba cộng cos mũ ba. Đổi x thành pi chia hai trừ x, sin biến thành cos và ngược lại. Cộng hai tích phân lại ta được hai I bằng tích phân của một từ không đến pi chia hai, suy ra ngay I bằng pi chia bốn!",
        "Ví dụ: I = ∫₀^{π/2} sin³x / (sin³x + cos³x) dx → 2I = π/2 → I = π/4!",
    ),
    (
        "s08_inequalities",
        "Khi không tính được nguyên hàm, các bất đẳng thức tích phân sẽ chặn giá trị giúp bạn. Nếu m nhỏ hơn hoặc bằng f x nhỏ hơn hoặc bằng M trên đoạn a b, thì tích phân luôn nằm kẹp giữa m nhân b trừ a và M nhân b trừ a. Đây là cơ sở để chứng minh định lý giá trị trung bình!",
        "Định lý kẹp: m(b − a) ≤ ∫ₐᵇ f(x) dx ≤ M(b − a).",
    ),
    (
        "s09_traps",
        "Hãy tránh hai sai lầm kinh điển. Thứ nhất, tích phân của tích không bao giờ bằng tích hai tích phân: f nhân g không tách rời được như phép cộng! Thứ hai, nếu hàm không liên tục và có tiệm cận đứng bên trong đoạn a b, không được áp dụng công thức Newton Leibniz một cách mù quáng!",
        "2 bẫy lớn: ∫ f·g ≠ (∫ f)(∫ g) • Coi chừng điểm gián đoạn trong [a, b].",
    ),
    (
        "s10_summary",
        "Tóm lại: luôn nhớ tích phân là diện tích có dấu, quét nhanh tính đối xứng chẵn lẻ và tuần hoàn trước khi tìm nguyên hàm, tận dụng tính chất vua cho phân thức đối xứng và kiểm tra dấu cùng tính liên tục trên đoạn lấy tích phân!",
        "Tóm tắt: diện tích có dấu → đối xứng & tuần hoàn → tính chất vua → kiểm tra bẫy.",
    ),
]
