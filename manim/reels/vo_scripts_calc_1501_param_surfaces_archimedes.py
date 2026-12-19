"""Vietnamese voiceover script for calc-1501-param-surfaces-archimedes.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao lát cắt ngang của quả cam có chiều cao giống nhau lại luôn có đúng cùng một diện tích vỏ? Đó là định lý đới cầu tuyệt đẹp của Archimedes — và nó bật ra tự nhiên từ tích phân mặt tham số!",
        "Định lý đới cầu Archimedes: hai lát cầu cùng chiều cao luôn có cùng diện tích vỏ!",
    ),
    (
        "s02_param_def",
        "Đường cong cần một tham số t, còn bề mặt cong trong không gian ba chiều cần hai tham số u và v. Hàm vectơ r của u phẩy v trải một miền phẳng D lên không gian để uốn thành mặt cầu, mặt xuyến hay hình nón!",
        "Mặt tham số: r(u, v) = (x(u, v), y(u, v), z(u, v)) với (u, v) ∈ D ⊂ ℝ².",
    ),
    (
        "s03_cross_element",
        "Một ô chữ nhật vi phân d u nhân d v trên miền phẳng được uốn thành một mảnh hình bình hành nhỏ trên mặt cong có hai cạnh là r u d u và r v d v. Độ dài tích có hướng r u nhân r v chính là hệ số giãn diện tích!",
        "Phần tử diện tích mặt: dS = |r_u × r_v| du dv (diện tích hình bình hành tiếp xúc).",
    ),
    (
        "s04_graph_special",
        "Trường hợp riêng quen thuộc nhất là đồ thị hàm z bằng f của x phẩy y. Khi chọn tham số chính là x và y, độ dài tích có hướng rút gọn ngay thành căn bậc hai của một cộng f x bình cộng f y bình!",
        "Đồ thị z = f(x, y): dS = √(1 + f_x² + f_y²) dx dy.",
    ),
    (
        "s05_sphere_param",
        "Với mặt cầu bán kính R, ta dùng kinh độ theta và vĩ độ phi. Tính tích có hướng r phi nhân r theta cho ra kết quả siêu gọn là R bình nhân sin phi — càng gần hai cực càng co lại về không!",
        "Mặt cầu bán kính R: |r_φ × r_θ| = R² sin φ  (φ ∈ [0, π], θ ∈ [0, 2π]).",
    ),
    (
        "s06_archimedes_hat",
        "Bây giờ nhìn phép màu của Archimedes: lấy một hình trụ ngoại tiếp ôm vừa khít mặt cầu. Mỗi dải ngang cao d z có diện tích trên mặt cầu đúng bằng hai pi R nhân d z — bằng y hệt diện tích xung quanh hình trụ!",
        "Archimedes: dS_cầu = R² sin φ dφ dθ = R d(−R cos φ) dθ = R dz dθ = dS_trụ!",
    ),
    (
        "s07_torus_param",
        "Với mặt xuyến bán kính lớn R và bán kính ống r, chọn hai góc quay u và v. Hệ số diện tích là r nhân với R cộng r nhân cos v. Lấy tích phân trên cả vòng u và v, diện tích mặt xuyến đúng bằng bốn pi bình nhân R nhân r!",
        "Mặt xuyến (torus): dS = r(R + r cos v) du dv ⇒ S = 4π² R r.",
    ),
    (
        "s08_paraboloid",
        "Với mặt chảo paraboloid z bằng x bình cộng y bình trong bán kính a, ta đổi sang tọa độ cực để tính tích phân của căn một cộng bốn r bình. Chỉ một phép đặt u bằng một cộng bốn r bình là ra ngay diện tích chính xác!",
        "Paraboloid z = x² + y² (r ≤ a): S = (π/6)[(1 + 4a²)^(3/2) − 1].",
    ),
    (
        "s09_area_trap",
        "Cảnh giác một sai lầm phổ biến: diện tích mặt không chỉ phụ thuộc vào hình dáng mặt phẳng D mà còn phụ thuộc độ dốc bề mặt. Nơi bề mặt dốc đứng, hệ số r u nhân r v rất lớn nên một ô nhỏ trên D vẫn phình to gấp bội!",
        "Bẫy thường gặp: bỏ quên |r_u × r_v| sẽ tính sai diện tích vùng mặt dốc đứng!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: mọi diện tích mặt cong đều quy về tích phân của độ dài r u nhân r v; đồ thị cho căn một cộng đạo hàm bình phương; mặt cầu cho R bình sin phi và dẫn thẳng tới định lý đới cầu Archimedes!",
        "S = ∬_D |r_u × r_v| du dv • Cầu: R² sin φ • Xuyến: 4π² R r • Đới cầu: 2π R h.",
    ),
]
