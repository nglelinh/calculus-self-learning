"""Vietnamese voiceover script for calc-0506-gauss-gamma-tricks.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao e mũ trừ x bình không có nguyên hàm sơ cấp, nhưng tích phân từ trừ vô cùng đến cộng vô cùng lại cho đúng căn pi? Hãy xem tuyệt chiêu bình phương lên hai chiều cực kỳ thiên tài của Gauss!",
        "Không có nguyên hàm sơ cấp nhưng ∫_{−∞}^{∞} e^{−x²} dx = √π nhờ mẹo hai chiều!",
    ),
    (
        "s02_polar_trick",
        "Đặt I bằng tích phân Gauss từ trừ vô cùng đến cộng vô cùng. Bình phương I lên ta được tích phân kép của e mũ trừ x bình cộng y bình trên cả mặt phẳng. Chuyển sang tọa độ cực: r chạy từ không đến vô cùng, góc theta từ không đến hai pi, kèm nhân tử r d r d theta!",
        "Bình phương I² = ∬ e^{−(x²+y²)} dx dy → đổi sang tọa độ cực có nhân tử r!",
    ),
    (
        "s03_gauss_result",
        "Chính nhân tử r đó là phép màu! Nó biến e mũ trừ r bình nhân r thành một đạo hàm hoàn chỉnh. Tích phân theo góc ra hai pi, tích phân theo r ra một phần hai, nhân lại I bình bằng pi. Vì hàm dương nên I bằng đúng căn pi!",
        "I² = (2π) · [−½ e^{−r²}]₀^∞ = π ⇒ I = √π!",
    ),
    (
        "s04_gauss_scaled",
        "Từ gốc căn pi này, chỉ cần đổi biến u bằng căn a nhân x là bạn có ngay công thức tổng quát với mọi a dương: tích phân của e mũ trừ a x bình trên toàn trục số bằng căn của pi chia a. Và trên nửa trục từ không đến vô cùng thì chia đôi!",
        "Hệ quả: ∫_{−∞}^{∞} e^{−ax²} dx = √(π/a) • trên [0, ∞) bằng ½√(π/a).",
    ),
    (
        "s05_feynman_trick",
        "Nếu gặp thêm x bình nhân e mũ trừ a x bình thì sao? Đừng tích phân từng phần vất vả! Áp dụng mẹo Feynman: đạo hàm hai vế của công thức tổng quát theo tham số a. Số mũ trừ x bình rớt xuống ngay lập tức!",
        "Mẹo Feynman: đạo hàm theo a biến ∫ e^{−ax²} dx thành ∫ x² e^{−ax²} dx!",
    ),
    (
        "s06_gamma_def",
        "Mở rộng mạnh hơn nữa là hàm Gamma: tích phân từ không đến vô cùng của t mũ s trừ một nhân e mũ trừ t d t, xác định với mọi s dương. Nó chính là chiếc cầu nối đưa giai thừa từ số nguyên sang mọi số thực!",
        "Hàm Gamma: Γ(s) = ∫₀^∞ t^{s−1} e^{−t} dt  (s > 0).",
    ),
    (
        "s07_gamma_factorial",
        "Chỉ cần một bước tích phân từng phần, ta chứng minh ngay tính chất vàng: Gamma của s cộng một bằng s nhân Gamma của s. Vì Gamma của một bằng một, nên với mọi số nguyên dương n, Gamma của n cộng một bằng đúng n giai thừa!",
        "Tính chất vàng: Γ(s + 1) = s·Γ(s) • Γ(1) = 1 ⇒ Γ(n + 1) = n!",
    ),
    (
        "s08_gamma_half",
        "Và đây là cuộc gặp gỡ đẹp nhất giữa Gauss và Gamma! Khi thay s bằng một phần hai rồi đổi biến t bằng x bình, hàm Gamma biến thẳng thành hai lần tích phân Gauss nửa trục. Nghĩa là Gamma của một phần hai bằng đúng căn pi!",
        "Đổi biến t = x² cho cầu nối kỳ diệu: Γ(½) = √π!",
    ),
    (
        "s09_gamma_workflow",
        "Nhờ công thức lặp, bạn tính gọn ngay Gamma của ba phần hai bằng một nửa căn pi, Gamma của năm phần hai bằng ba phần tư căn pi. Mỗi khi gặp tích phân chứa x mũ p nhân e mũ trừ a x mũ q, chỉ cần đặt t bằng a x mũ q để đưa thẳng về hàm Gamma!",
        "Chiến lược: đặt t = a x^q để quy mọi tích phân dạng x^p e^{−ax^q} về Γ(s)!",
    ),
    (
        "s10_summary",
        "Tóm lại: bình phương tọa độ cực sinh ra căn pi của Gauss, đạo hàm theo tham số mở khóa mọi mô men chẵn, còn hàm Gamma đóng gói trọn vẹn n giai thừa và giá trị một phần hai bằng căn pi. Một bộ ba tuyệt đẹp của giải tích!",
        "Bộ ba thống nhất: Gauss (√π) • Feynman (∂/∂a) • Gamma (Γ(n+1)=n!, Γ(½)=√π).",
    ),
]
