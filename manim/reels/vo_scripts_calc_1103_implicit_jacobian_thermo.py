"""Vietnamese voiceover script for calc-1103-implicit-jacobian-thermo.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Không giải nổi y theo x từ phương trình x mũ năm cộng y mũ năm trừ năm x y bằng một, vậy làm sao vẫn tính được độ dốc tiếp tuyến? Định lý hàm ẩn giải quyết gọn ghẽ — và còn sinh ra một dấu trừ kỳ lạ trong nhiệt động lực học!",
        "Không tách được y(x) vẫn tính được y'! Bí mật của hàm ẩn & dấu trừ nhiệt động.",
    ),
    (
        "s02_ift_formula",
        "Xem phương trình F x y bằng không như một đường đồng mức. Lấy đạo hàm toàn phần theo x bằng quy tắc chuỗi: F x cộng F y nhân y phẩy bằng không. Chuyển vế ta thu ngay công thức vàng: y phẩy bằng trừ F x chia F y!",
        "Đạo hàm hàm ẩn: F_x + F_y · y' = 0 ⇒ y' = −F_x / F_y (khi F_y ≠ 0).",
    ),
    (
        "s03_vertical_tangent",
        "Dấu trừ rất dễ nhớ, nhưng điều kiện sống còn là F y phải khác không! Ngay tại điểm có F y bằng không, đường cong thường có tiếp tuyến dựng đứng — lân cận quanh đó không thể biểu diễn y như một hàm đơn trị theo x được nữa!",
        "Khi F_y = 0: tiếp tuyến đứng, định lý hàm ẩn đổ vỡ (như x = ±1 trên đường tròn).",
    ),
    (
        "s04_3var_case",
        "Mở rộng lên mặt cong ba biến F x y z bằng không: ta tính được ngay cả hai đạo hàm riêng của z theo x và theo y mà không cần rút z ra. Chỉ cần đặt dấu trừ trước tỷ số: đạo hàm riêng theo x bằng trừ F x chia F z!",
        "Hàm ẩn 3 biến F(x,y,z) = 0: ∂z/∂x = −F_x / F_z và ∂z/∂y = −F_y / F_z.",
    ),
    (
        "s05_econ_mrs",
        "Trong kinh tế học, người tiêu dùng giữ nguyên mức thỏa mãn U x y bằng U không dọc theo đường bàng quan. Theo công thức hàm ẩn, độ dốc của đường đó là trừ đạo hàm hữu dụng biên theo x chia theo y — chính là tỷ lệ thay thế biên MRS!",
        "Kinh tế: MRS = −dy/dx = MU_x / MU_y — sẵn sàng đổi bao nhiêu y để lấy 1 x!",
    ),
    (
        "s06_thermo_cycle",
        "Giờ xem phép màu trong nhiệt động lực học với ba biến áp suất P, thể tích V và nhiệt độ T liên hệ qua F P V T bằng không. Nhân ba đạo hàm riêng vòng quanh nhau, ta thu được con số trừ một chứ không phải cộng một!",
        "Hệ thức vòng nhiệt động: (∂P/∂V)_T · (∂V/∂T)_P · (∂T/∂P)_V = −1!",
    ),
    (
        "s07_why_minus_one",
        "Vì sao lại ra trừ một mà không triệt tiêu thành cộng một? Vì mỗi đạo hàm ẩn mang một dấu trừ phía trước! Ba dấu trừ nhân với nhau thành trừ một, còn các đạo hàm F P, F V, F T tự rút gọn sạch sẽ trên tử và dưới mẫu!",
        "Chứng minh 1 dòng: (−F_V/F_P) · (−F_T/F_V) · (−F_P/F_T) = (−1)³ = −1!",
    ),
    (
        "s08_jacobian_system",
        "Với hệ hai phương trình ẩn hai biến u v phụ thuộc x y, ta thay số F y bằng ma trận Jacobian hai nhân hai. Miễn là định thức Jacobian khác không, ma trận khả nghịch và ta giải ra ngay mọi đạo hàm riêng cùng lúc!",
        "Hệ hàm ẩn: cần định thức Jacobian det(∂(F,G)/∂(u,v)) ≠ 0 để tồn tại nghiệm trơn!",
    ),
    (
        "s09_practical_tip",
        "Mẹo tránh sai dấu khi làm bài: nếu hay quên dấu trừ trong công thức, bạn cứ vi phân hai vế phương trình F bằng không rồi gom y phẩy sang một bên. Làm theo bản năng quy tắc chuỗi luôn chính xác tuyệt đối!",
        "Mẹo: nếu sợ quên dấu trừ, cứ lấy vi phân dF = F_x dx + F_y dy = 0!",
    ),
    (
        "s10_summary",
        "Bốn mảnh ghép gắn kết chặt chẽ: y phẩy bằng trừ F x chia F y, ranh giới tiếp tuyến đứng F y bằng không, hệ thức vòng trừ một trong nhiệt động và điều kiện khả nghịch Jacobian cho hệ nhiều phương trình!",
        "y' = −F_x/F_y • MRS = MU_x/MU_y • Hệ thức vòng = −1 • det(J) ≠ 0.",
    ),
]
