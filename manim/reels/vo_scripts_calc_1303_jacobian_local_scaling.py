"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1303_jacobian_local_scaling.py:
Đổi biến và Jacobian: Vì sao luôn phải nhân thêm hệ số co giãn diện tích?

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Khi chuyển từ tọa độ Đề-các sang tọa độ cực để tính tích phân kép, tại sao ta không thể thay thẳng đê ích đê y bằng đê rờ đê tê-ta, mà bắt buộc phải chèn thêm một chữ rờ ở giữa? Câu trả lời nằm trọn ở cách phép đổi biến bóp méo diện tích của từng ô lưới.",
        "Tại sao dx dy không thay thẳng bằng dr dθ mà phải là r·dr dθ? Bí mật nằm ở cách phép đổi biến co giãn diện tích từng ô lưới!",
    ),
    (
        "s02_linear_map",
        "Hãy bắt đầu với một phép biến đổi tuyến tính đơn giản: biến một ô vuông đơn vị có diện tích bằng một trong mặt phẳng u vê thành một hình bình hành trong mặt phẳng ích y. Cạnh đáy biến thành véctơ cột thứ nhất, cạnh bên biến thành véctơ cột thứ hai.",
        "Phép biến đổi tuyến tính biến ô vuông đơn vị (diện tích 1) thành hình bình hành tạo bởi hai véctơ cột của ma trận biến đổi.",
    ),
    (
        "s03_det_area",
        "Diện tích của hình bình hành mới đúng bằng trị tuyệt đối định thức của ma trận hai nhân hai đó. Nếu định thức bằng ba, mọi vùng phẳng đều bị phóng đại diện tích gấp ba lần; nếu định thức bằng không, toàn bộ mặt phẳng bị ép bẹp xuống một đường thẳng hoặc một điểm.",
        "Diện tích hình bình hành = |det(A)|. Định thức chính là hệ số phóng đại (hoặc thu nhỏ) diện tích!",
    ),
    (
        "s04_nonlinear_grid",
        "Với phép đổi biến cong tổng quát, hình vuông nhỏ trong mặt phẳng u vê bị uốn thành một ô lưới hơi cong trong mặt phẳng ích y. Nhưng nếu ta phóng to vào một ô cực kỳ nhỏ, các cạnh cong duỗi gần như thẳng tắp — ô cong trông hệt như một hình bình hành!",
        "Với phép đổi biến cong, ô lưới rất nhỏ duỗi gần như thẳng thành hình bình hành sinh bởi hai véctơ đạo hàm riêng ∂(x,y)/∂u và ∂(x,y)/∂v.",
    ),
    (
        "s05_jacobian_def",
        "Chính vì vậy, định thức Jacobi tại mỗi điểm đo hệ số co giãn diện tích cục bộ ngay quanh điểm đó. Ta lấy trị tuyệt đối của định thức này để diện tích luôn dương, kể cả khi phép biến đổi có lật ngược hướng của mặt phẳng.",
        "Định thức Jacobi |J(u, v)| = |∂x/∂u · ∂y/∂v − ∂x/∂v · ∂y/∂u| là hệ số co giãn diện tích cục bộ.",
    ),
    (
        "s06_polar_setup",
        "Bây giờ hãy kiểm tra trường hợp nổi tiếng nhất: tọa độ cực, ích bằng rờ cốt tê-ta và y bằng rờ xin tê-ta. Tính bốn đạo hàm riêng xếp vào ma trận Jacobi: cột một là cốt tê-ta và xin tê-ta; cột hai là trừ rờ xin tê-ta và rờ cốt tê-ta.",
        "Tọa độ cực: x = r·cos θ, y = r·sin θ ⇒ cột 1 là (cos θ, sin θ), cột 2 là (−r·sin θ, r·cos θ).",
    ),
    (
        "s07_polar_det",
        "Lấy định thức: rờ cốt bình cộng rờ xin bình rút gọn đúng bằng rờ! Nghĩa là khi ta đi càng xa gốc tọa độ, cùng một bước đê rờ và đê tê-ta sẽ tạo ra một ô rẻ quạt có diện tích càng lớn tỷ lệ thuận với bán kính rờ.",
        "det(J) = r·cos²θ + r·sin²θ = r! Càng xa gốc tọa độ, ô lưới cực (r, θ) càng phình rộng theo bán kính r.",
    ),
    (
        "s08_polar_rings",
        "Hãy nhìn trực tiếp hai ô lưới cực có cùng độ rộng đê rờ và cùng góc đê tê-ta: ô nằm gần tâm ở bán kính rờ bằng một rất nhỏ gọn, trong khi ô nằm xa ở bán kính rờ bằng ba lớn gấp đúng ba lần! Chữ rờ trong rờ đê rờ đê tê-ta chính là để bù cho độ phình đó.",
        "So sánh hai ô cùng (Δr, Δθ): ô tại r = 3 có diện tích gấp ĐÚNG 3 lần ô tại r = 1 — vì vậy cần nhân thêm r!",
    ),
    (
        "s09_linear_example",
        "Một ví dụ biến đổi tuyến tính nữa rất hay gặp: đặt u bằng ích cộng y, và vê bằng y trừ ích. Giải ngược ra ích và y rồi tính định thức Jacobi được âm một phần hai. Vậy lấy trị tuyệt đối ta được hệ số co giãn là một phần hai.",
        "Ví dụ u = x + y, v = y − x ⇒ x = (u − v)/2, y = (u + v)/2. Định thức J = −1/2 ⇒ |J| = 1/2 (diện tích giảm một nửa).",
    ),
    (
        "s10_change_formula",
        "Từ đó, công thức đổi biến cho tích phân kép hoàn toàn rõ ràng: thay ích và y theo u và vê, đổi miền Dê sang miền Gờ, và tuyệt đối không bao giờ được quên nhân thêm trị tuyệt đối của định thức Jacobi đê u đê vê.",
        "Công thức đổi biến: ∬_D f(x, y) dx dy = ∬_G f(x(u,v), y(u,v)) · |J(u, v)| du dv.",
    ),
    (
        "s11_summary",
        "Tóm lại, định thức Jacobi không phải là một công thức khô khan, mà là tỷ số phóng đại diện tích cục bộ của phép đổi biến. Hễ bẻ cong hay kéo giãn lưới tọa độ, hãy nhân thêm trị tuyệt đối Jacobi để tổng diện tích luôn bảo toàn chính xác.",
        "Trị tuyệt đối định thức Jacobi = hệ số co giãn diện tích cục bộ, giúp tích phân kép bảo toàn chính xác khi đổi hệ tọa độ.",
    ),
]
