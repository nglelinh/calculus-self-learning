"""Vietnamese voiceover script for calc-1506-stokes-forms-maxwell.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Từ định lý cơ bản giải tích một biến trên đoạn thẳng, tới Green trên mặt phẳng, Stokes trên mặt cong, và Gauss trong không gian ba chiều — tất cả hóa ra chỉ là các khuôn mặt khác nhau của đúng một công thức duy nhất!",
        "Đại hợp nhất giải tích: mọi định lý tích phân đều rút về ∫_{∂Ω} ω = ∫_Ω dω!",
    ),
    (
        "s02_master_eq",
        "Công thức tổng quát Stokes viết cực ngắn gọn: tích phân dạng vi phân omega trên biên của miền Omega bằng tích phân vi phân ngoài d omega trên chính miền Omega. Một dòng ký hiệu gói gọn toàn bộ giải tích hiện đại!",
        "Định lý Stokes tổng quát: ∫_{∂Ω} ω = ∫_Ω dω  (d là đạo hàm ngoài).",
    ),
    (
        "s03_ftc_1d",
        "Với miền Omega một chiều là đoạn thẳng từ a đến b, biên của nó chỉ gồm hai điểm đầu mút b và a. Hàm số f chính là dạng không, vi phân ngoài là f phẩy d x. Công thức biến ngay thành Newton–Leibniz quen thuộc!",
        "1D (Newton–Leibniz): f(b) − f(a) = ∫_a^b f'(x) dx  (biên ∂[a,b] = {b, −a}).",
    ),
    (
        "s04_ftc_line",
        "Với đường cong C trong không gian hai hay ba chiều, biên của C là hai đầu mút A và B. Vi phân ngoài của hàm thế năng phi chính là gradient nhân d r. Ta thu lại ngay định lý cơ bản cho tích phân đường!",
        "Đường cong C: ∫_C ∇φ · dr = φ(B) − φ(A)  (độc lập đường đi!).",
    ),
    (
        "s05_green",
        "Lên hai chiều với miền phẳng D có đường biên kín C, tích phân đường của P d x cộng Q d y bằng tích phân kép của Q x trừ P y trên D. Đó chính là định lý Green — liên kết hoàn hảo biên một chiều với miền hai chiều!",
        "2D (Green): ∮_C (P dx + Q dy) = ∬_D (∂Q/∂x − ∂P/∂y) dA.",
    ),
    (
        "s06_stokes_3d",
        "Bẻ cong miền phẳng đó thành mặt cong S trong không gian ba chiều, biên vẫn là đường cong kín C. Đạo hàm ngoài của trường vectơ F chính là độ xoáy curl F. Ta có ngay định lý Stokes cổ điển!",
        "Mặt cong S (Stokes): ∮_C F · dr = ∬_S (∇ × F) · dS.",
    ),
    (
        "s07_gauss_div",
        "Lên ba chiều với khối thể tích V có mặt kín biên S hướng ra ngoài, đạo hàm ngoài của dạng hai chiều chính là phân kỳ div F. Ta thu ngay định lý Gauss–Ostrogradsky nối thông lượng mặt với nguồn bên trong khối!",
        "3D (Gauss): ∯_S F · dS = ∭_V (∇ · F) dV.",
    ),
    (
        "s08_d_squared",
        "Tính chất phép màu nhất của vi phân ngoài là d bình phương luôn bằng không! Trong giải tích vectơ ba chiều, nó chính là hai đẳng thức vàng: curl của gradient luôn bằng không, và div của curl luôn bằng không!",
        "d² = 0  ⇔  ∇ × (∇φ) ≡ 0  và  ∇ · (∇ × F) ≡ 0  (biên của biên là rỗng!).",
    ),
    (
        "s09_maxwell",
        "Toàn bộ bốn phương trình Maxwell mô tả ánh sáng, sóng vô tuyến và điện từ trường đều chỉ là hai dạng vi phân và tích phân nối nhau bằng Stokes và Gauss — biến đổi giữa ngôn ngữ cục bộ và toàn cục!",
        "4 phương trình Maxwell: Stokes (Faraday, Ampère) & Gauss (điện, từ)!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: đạo hàm ngoài d thống nhất f phẩy, gradient, curl và div; định lý ∫_{∂Ω} ω = ∫_Ω dω thống nhất Newton–Leibniz, Green, Stokes và Gauss; và d bình bằng không vì biên của một biên luôn rỗng!",
        "d: f' → ∇ → ∇× → ∇· • ∫_{∂Ω} ω = ∫_Ω dω • d² = 0 ⇔ ∂² = ∅.",
    ),
]
