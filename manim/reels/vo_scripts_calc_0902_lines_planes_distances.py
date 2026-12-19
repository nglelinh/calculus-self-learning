"""Vietnamese voiceover script for calc-0902-lines-planes-distances.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Trong không gian ba chiều, làm sao tính chính xác khoảng cách ngắn nhất giữa hai đường dây điện chéo nhau không hề cắt nhau? Chỉ với vectơ pháp tuyến và phép chiếu, mọi bài toán đường thẳng và mặt phẳng đều gọn trong vài dòng!",
        "Khoảng cách giữa 2 đường chéo nhau trong 3D — gọn nhẹ nhờ vectơ pháp tuyến!",
    ),
    (
        "s02_line_param",
        "Một đường thẳng trong không gian cần một điểm đi qua r không và một vectơ chỉ phương v. Mọi điểm trên đường có dạng r t bằng r không cộng t nhân v. Chỉ cần đổi t từ âm vô cực đến dương vô cực là vẽ trọn đường thẳng!",
        "Đường thẳng tham số: r(t) = r₀ + t · v (r₀: điểm đi qua, v: chỉ phương).",
    ),
    (
        "s03_plane_normal",
        "Còn một mặt phẳng cần một điểm đi qua và một vectơ pháp tuyến n vuông góc với mặt. Điều kiện duy nhất để điểm P nằm trên mặt phẳng là vectơ P trừ P không vuông góc với n, tức tích vô hướng bằng không!",
        "Mặt phẳng: n · (r − r₀) = 0 ⇔ Ax + By + Cz + D = 0, pháp tuyến n = (A,B,C).",
    ),
    (
        "s04_intersect_planes",
        "Hai mặt phẳng không song song sẽ cắt nhau theo một đường giao tuyến. Vì giao tuyến nằm trong cả hai mặt phẳng nên nó phải vuông góc với cả n một lẫn n hai! Vậy vectơ chỉ phương của nó chính là tích có hướng n một nhân n hai!",
        "Giao tuyến 2 mặt phẳng: vectơ chỉ phương v = n₁ × n₂!",
    ),
    (
        "s05_plane_angle",
        "Góc giữa hai mặt phẳng bằng đúng góc nhọn giữa hai vectơ pháp tuyến của chúng. Ta chỉ cần lấy trị tuyệt đối tích vô hướng n một chấm n hai chia tích hai độ dài, là ra ngay cosin của góc xen giữa!",
        "Góc giữa 2 mặt phẳng: cos φ = |n₁ · n₂| / (|n₁| |n₂|).",
    ),
    (
        "s06_point_plane_dist",
        "Khoảng cách từ điểm M đến mặt phẳng thực chất là độ dài hình chiếu của vectơ nối điểm P không tới M lên vectơ pháp tuyến n. Viết theo tọa độ ta được công thức quen thuộc: trị tuyệt đối A x không cộng B y không cộng C z không cộng D chia căn tổng bình phương!",
        "Khoảng cách điểm–mặt: d = |Ax₀ + By₀ + Cz₀ + D| / √(A² + B² + C²).",
    ),
    (
        "s07_skew_lines",
        "Trong không gian ba chiều, hai đường thẳng có thể không song song mà cũng chẳng cắt nhau — gọi là hai đường chéo nhau! Muốn tìm khoảng cách ngắn nhất, ta dựng pháp tuyến chung n bằng tích có hướng v một nhân v hai!",
        "2 đường chéo nhau: vectơ pháp tuyến chung duy nhất là n = v₁ × v₂!",
    ),
    (
        "s08_skew_distance",
        "Đoạn vuông góc chung chính là hình chiếu của vectơ nối một điểm P một trên đường một tới một điểm P hai trên đường hai lên pháp tuyến chung n. Công thức cực gọn: trị tuyệt đối tích hỗn tạp chia độ dài v một nhân v hai!",
        "Khoảng cách 2 đường chéo nhau: d = |(P₂−P₁) · (v₁×v₂)| / |v₁×v₂|.",
    ),
    (
        "s09_ray_tracing",
        "Trong đồ họa ba chiều và công nghệ ray tracing, mỗi tia sáng là một đường thẳng tham số r t. Thay r t vào phương trình mặt phẳng, ta giải ra đúng một con số t để biết tia sáng đập vào tường ở đâu — với điều kiện t dương!",
        "Ray-tracing 3D: thay r(t) vào mặt phẳng ⇒ t = [n·(P₀−r₀)] / (n·v) (cần t > 0!).",
    ),
    (
        "s10_summary",
        "Bốn công thức vàng để làm chủ không gian: đường thẳng dùng vectơ chỉ phương, mặt phẳng dùng pháp tuyến, giao tuyến dùng tích có hướng, và mọi bài toán khoảng cách đều rút gọn về một phép chiếu vuông góc!",
        "Đường (v) • Mặt (n) • Giao tuyến (n₁×n₂) • Khoảng cách (phép chiếu!).",
    ),
]
