"""Vietnamese voiceover script for calc-1001-contour-cobbdouglas-loss.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao nhìn một tấm bản đồ hai chiều phẳng lì mà vẫn biết ngay ngọn núi nào dốc đứng, thung lũng nào sâu thẳm và yên ngựa nằm ở đâu? Đó chính là phép màu của đường đồng mức trong giải tích nhiều biến!",
        "Đọc bản đồ 2D để thấy ngọn núi, thung lũng & yên ngựa 3D — sức mạnh của đường đồng mức!",
    ),
    (
        "s02_domain_2d",
        "Trước khi vẽ đồ thị mặt cong z bằng f x y, bước đầu tiên luôn là tìm miền xác định trên mặt phẳng x y. Hàm log đòi hỏi biểu thức bên trong dương chặt; căn bậc hai đòi hỏi không âm; và mẫu số tuyệt đối phải khác không!",
        "Miền xác định trên ℝ²: trong ln > 0 • trong căn ≥ 0 • mẫu số ≠ 0.",
    ),
    (
        "s03_level_curves",
        "Cắt mặt cong z bằng f x y bởi các mặt phẳng nằm ngang z bằng c rồi chiếu thẳng xuống mặt đất, ta thu được các đường đồng mức f x y bằng c. Mọi điểm nằm trên cùng một đường mức đều có đúng cùng một độ cao!",
        "Đường đồng mức: C_c = { (x, y) : f(x, y) = c } — tập các điểm cùng độ cao c.",
    ),
    (
        "s04_read_slope",
        "Mẹo đọc bản đồ cực nhanh: khi các đường mức xếp sát rịt nhau, địa hình đang dốc đứng như vách đá. Khi các đường mức thưa dần, mặt đất thoải ra. Còn các vòng tròn khép kín đồng tâm thường báo hiệu đỉnh núi hoặc đáy thung lũng!",
        "Sát nhau = dốc đứng • Thưa nhau = thoai thoải • Vòng kín = đỉnh hoặc đáy.",
    ),
    (
        "s05_saddle_shape",
        "Không phải giao điểm nào cũng là đỉnh hay đáy. Trên mặt yên ngựa z bằng x bình trừ y bình, các đường đồng mức là các đường hypebol. Riêng ở mức z bằng không, đường mức tách thành hai đường thẳng chéo nhau hình chữ X!",
        "Yên ngựa z = x² − y²: đường mức là hypebol; tại c = 0 tách thành y = ±x!",
    ),
    (
        "s06_level_surfaces",
        "Với hàm ba biến w bằng f x y z, ta không vẽ nổi đồ thị bốn chiều, nhưng vẫn hình dung được qua các mặt đồng mức f x y z bằng c trong không gian. Ví dụ hàm khoảng cách cho các mặt cầu đồng tâm, như mặt đẳng nhiệt quanh lò sưởi!",
        "Hàm 3 biến: mặt đồng mức f(x, y, z) = c (mặt đẳng nhiệt, đẳng thế!).",
    ),
    (
        "s07_cobb_douglas",
        "Trong kinh tế học, hàm sản xuất Cobb Douglas mô tả sản lượng theo lao động L và vốn K: Q bằng A nhân L mũ alpha nhân K mũ beta. Các đường đồng mức của nó gọi là đường đẳng lượng, cho thấy mọi cách phối hợp vốn và lao động để ra cùng một sản lượng!",
        "Cobb–Douglas: Q = A · L^α · K^β — đường đồng mức là đường đẳng lượng!",
    ),
    (
        "s08_returns_to_scale",
        "Nhân đôi cả lao động và vốn sẽ làm sản lượng tăng ra sao? Chỉ cần cộng số mũ alpha cộng beta! Nếu tổng bằng một thì hiệu suất không đổi theo quy mô; lớn hơn một là tăng theo quy mô; nhỏ hơn một là giảm theo quy mô!",
        "Quy mô: α+β = 1 (không đổi) • α+β > 1 (tăng) • α+β < 1 (giảm).",
    ),
    (
        "s09_loss_landscape",
        "Trong học máy, hàm mất mát L w một w hai là một địa hình nhiều biến khổng lồ. Đường đồng mức dạng elip dẹt cho biết thung lũng hẹp dài — nơi thuật toán gradient descent dễ bị giật qua giật lại, buộc ta phải chuẩn hóa dữ liệu!",
        "Hàm mất mát AI: đường mức elip dẹt làm gradient descent dao động zic-zắc!",
    ),
    (
        "s10_summary",
        "Tóm lại: luôn kiểm tra miền xác định trước; dùng đường đồng mức để biến bài toán 3D thành bản đồ 2D dễ đọc; và nhớ rằng từ kinh tế Cobb Douglas đến hàm mất mát AI đều sống nhờ cùng một ngôn ngữ đường mức!",
        "Miền ℝ² • Bản đồ đường mức • Đẳng lượng Cobb–Douglas • Hàm mất mát AI.",
    ),
]
