"""Vietnamese voiceover script for calc-1502-surface-scalar-shell.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao tính đúng khối lượng của một chiếc chao đèn bằng đồng có độ dày không đều, hay nhiệt độ trung bình trên cả bề mặt Trái Đất? Câu trả lời chính là tích phân mặt loại một cho hàm vô hướng!",
        "Tích phân mặt loại một: cộng dồn khối lượng, nhiệt độ trên mọi bề mặt cong 3D!",
    ),
    (
        "s02_def",
        "Nếu biết khối lượng riêng tại mỗi điểm trên bề mặt là f của x phẩy y phẩy z, ta nhân f với diện tích mảnh nhỏ d S rồi cộng dồn toàn mặt S. Chữ d S vẫn chính là độ dài tích có hướng r u nhân r v nhân d u d v!",
        "Tích phân mặt loại một: ∬_S f(x, y, z) dS = ∬_D f(r(u, v)) |r_u × r_v| du dv.",
    ),
    (
        "s03_independence",
        "Điểm cực kỳ quan trọng: tích phân mặt loại một hoàn toàn không phụ thuộc cách ta chọn hướng pháp tuyến mặt trong hay mặt ngoài, cũng không phụ thuộc cách tham số hóa — bởi vì khối lượng vỏ luôn dương và duy nhất!",
        "Không phụ thuộc hướng pháp tuyến hay cách tham số hóa bề mặt!",
    ),
    (
        "s04_symmetry",
        "Trước khi lao vào tính toán nặng nhọc, hãy luôn kiểm tra tính đối xứng! Nếu mặt S đối xứng qua mặt phẳng x y còn hàm f lại là hàm lẻ theo z, hai nửa trên và dưới tự triệt tiêu nhau hoàn toàn về không!",
        "Mẹo đối xứng: mặt S đối xứng + hàm f lẻ ⇒ tích phân = 0 ngay lập tức!",
    ),
    (
        "s05_shell_mass",
        "Với một vỏ cầu mỏng bán kính R có mật độ khối lượng tỷ lệ theo vĩ độ, khối lượng M bằng tích phân mặt của mật độ rho d S. Thay d S bằng R bình sin phi d phi d theta là bài toán rút về tích phân một biến đơn giản!",
        "Khối lượng vỏ mỏng: M = ∬_S ρ(x, y, z) dS.",
    ),
    (
        "s06_centroid",
        "Khi biết tổng khối lượng M, trọng tâm vỏ mỏng có tọa độ bằng mômen bậc nhất chia cho M. Nhờ tính đối xứng quay quanh trục z, hai tọa độ x thanh và y thanh thường bằng không ngay, ta chỉ cần tính mỗi z thanh!",
        "Trọng tâm vỏ: z̄ = (1/M) ∬_S z · ρ dS  (đối xứng trục ⇒ x̄ = ȳ = 0).",
    ),
    (
        "s07_inertia_shell",
        "Còn mômen quán tính của một vỏ cầu đồng chất quanh trục z đi qua tâm? Vì khoảng cách bình phương tới trục là x bình cộng y bình bằng R bình sin bình phi, kết quả ra đúng hai phần ba M R bình — lớn hơn quả cầu đặc hai phần năm!",
        "Mômen quán tính vỏ cầu rỗng: I_z = ∬_S (x² + y²) ρ dS = (2/3) M R².",
    ),
    (
        "s08_avg_temp",
        "Một ứng dụng trực quan khác: giá trị trung bình của nhiệt độ T trên mặt cầu bằng tích phân mặt của T chia cho tổng diện tích bốn pi R bình. Ví dụ nếu T tỷ lệ với cos bình phi, nhiệt độ trung bình đúng bằng một phần ba giá trị cực đại!",
        "Giá trị TB trên mặt S: f_TB = (1 / S(S)) ∬_S f dS.",
    ),
    (
        "s09_vs_volume",
        "Đừng nhầm tích phân mặt với tích phân thể tích: quả cầu đặc có mômen quán tính hai phần năm M R bình vì khối lượng dồn gần tâm, còn vỏ cầu rỗng dồn toàn bộ ra bán kính R nên khó xoay hơn hẳn với hệ số hai phần ba!",
        "Vỏ cầu (2/3 M R²) > Quả cầu đặc (2/5 M R²) — khối lượng nằm xa trục quay hơn!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: tích phân mặt loại một nhân hàm vô hướng với d S; không phụ thuộc định hướng; luôn ưu tiên săn đối xứng để triệt tiêu nhanh; và ứng dụng thẳng vào khối lượng, trọng tâm, mômen quán tính lẫn giá trị trung bình!",
        "∬_S f dS • Không cần định hướng • Săn đối xứng • M, trọng tâm, I_z, f_TB.",
    ),
]
