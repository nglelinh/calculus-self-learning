"""Vietnamese voiceover script for calc-1306-multiple-integral-prob-phys.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Cùng một tích phân bội, nhà vật lý dùng để tính khối lượng và mô men quán tính của bánh đà, còn nhà xác suất dùng để tính kỳ vọng hai biến! Hôm nay ta gom trọn mọi ứng dụng trong một bản đồ duy nhất!",
        "Một bộ khung tích phân bội giải trọn cả Cơ học (M, G, I) lẫn Xác suất (P, E)!",
    ),
    (
        "s02_density_mass",
        "Bắt đầu từ khối lượng. Nếu bản phẳng D có mật độ diện tích rho x y không đồng chất, khối lượng một mẩu siêu nhỏ là rho d A, nên tổng khối lượng bằng tích phân kép của rho x y trên miền D. Trong không gian ba chiều, chỉ thay d A bằng d V!",
        "Khối lượng: M = ∬_D ρ(x, y) dA  (3D: M = ∭_E ρ(x, y, z) dV).",
    ),
    (
        "s03_center_of_mass",
        "Để tìm tọa độ trọng tâm, ta tính trung bình có trọng số của tọa độ theo mật độ khối lượng. X ngang bằng mô men quanh trục y chia M, tức tích phân x nhân rho chia M; tương tự y ngang bằng tích phân y nhân rho chia M!",
        "Trọng tâm: x̄ = (1/M) ∬_D x·ρ dA  •  ȳ = (1/M) ∬_D y·ρ dA.",
    ),
    (
        "s04_moment_inertia",
        "Mô men quán tính đo mức độ chống lại chuyển động quay. Nguyên tắc cực dễ nhớ: luôn lấy bình phương khoảng cách từ điểm đang xét đến trục quay rồi nhân mật độ! Quanh trục x khoảng cách là y nên nhân y bình; quanh trục y nhân x bình; quanh trục z nhân x bình cộng y bình!",
        "Mô men quán tính = ∬ (r²) · ρ dA: I_x (y²), I_y (x²), I_z = I_x + I_y (x² + y²).",
    ),
    (
        "s05_disc_example",
        "Thử ngay đĩa tròn đồng chất bán kính R, mật độ rho. Tính mô men quán tính quanh tâm bằng tọa độ cực cực gọn: tích phân r bình nhân r d r d theta cho một phần hai M R bình. Khối lượng dồn càng xa tâm càng khó quay!",
        "Đĩa tròn đồng chất: I_z = ∬ r² ρ r dr dθ = ½ M R².",
    ),
    (
        "s06_joint_pdf",
        "Giờ đổi lăng kính sang xác suất thống kê! Một hàm mật độ xác suất đồng thời p x y đóng vai trò hệt như mật độ khối lượng dương trên mặt phẳng. Điều kiện chuẩn hóa nói rằng tổng xác suất trên toàn mặt phẳng phải bằng đúng một!",
        "Mật độ đồng thời: p(x, y) ≥ 0 và ∬_{ℝ²} p(x, y) dx dy = 1 (giống M = 1!).",
    ),
    (
        "s07_prob_region",
        "Muốn tìm xác suất cặp ngẫu nhiên X Y rơi vào một vùng D bất kỳ, ta chỉ cần tích phân kép hàm mật độ p x y trên đúng vùng D đó. Trong hình học, nó là thể tích khối không gian nằm giữa mặt z bằng p x y và sàn D!",
        "Xác suất: P((X, Y) ∈ D) = ∬_D p(x, y) dx dy.",
    ),
    (
        "s08_expectation_marginal",
        "Mật độ biên p X x thu được bằng cách tích phân dồn theo biến y từ trừ vô cùng đến cộng vô cùng. Còn kỳ vọng của X và Y chính xác là tọa độ trọng tâm x ngang và y ngang khi tổng khối lượng bằng một!",
        "Mật độ biên p_X(x) = ∫ p(x, y) dy • Kỳ vọng (E[X], E[Y]) = Trọng tâm!",
    ),
    (
        "s09_variance_inertia",
        "Chưa hết đâu! Phương sai của biến ngẫu nhiên X chính là mô men quán tính của phân phối xác suất quanh đường thẳng đứng x bằng kỳ vọng E X! Vật lý và xác suất thực chất dùng chung một ngôn ngữ giải tích!",
        "Phương sai Var(X) = ∬ (x − E[X])² p(x, y) dx dy = Mô men quán tính!",
    ),
    (
        "s10_summary",
        "Hãy nhớ bảng quy đổi vàng: mật độ khối lượng ứng với mật độ xác suất; tổng khối lượng bằng một; trọng tâm chính là kỳ vọng; và mô men quán tính chính là phương sai. Hiểu một lần là làm chủ cả hai lĩnh vực!",
        "Bảng quy đổi vàng: ρ ↔ p • M=1 ↔ tổng XS=1 • Trọng tâm ↔ E • Quán tính ↔ Var.",
    ),
]
