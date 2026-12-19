"""Vietnamese voiceover script for calc-0905-quadric-slices-ruled.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao xây được một tháp làm mát nhà máy điện khổng lồ cong vút mềm mại mà chỉ dùng toàn những thanh thép thẳng tắp? Đó chính là bí mật của mặt hyperboloid một tầng — ngôi sao trong thế giới các mặt bậc hai ba chiều!",
        "Tháp làm mát cong vút nhưng dựng 100% từ thép thẳng — bí mật mặt bậc hai!",
    ),
    (
        "s02_slice_method",
        "Phương trình bậc hai tổng quát theo x, y, z nhìn có vẻ đáng sợ, nhưng ta có một kỹ thuật soi cực nhanh: cắt mặt bởi các mặt phẳng z bằng c, x bằng c, y bằng c. Nhìn hình dạng các lát cắt hai chiều là đọc ra ngay tên mặt!",
        "Bí quyết nhận diện: cắt mặt bởi z = c, x = c, y = c để xem đường cong 2D!",
    ),
    (
        "s03_complete_square",
        "Trước khi cắt, nếu thấy có số hạng bậc nhất như trừ bốn x hay cộng hai y, hãy dùng phép bù bình phương để đưa về tâm chuẩn. Lúc đó các dấu cộng và dấu trừ sẽ tự kể cho bạn nghe toàn bộ câu chuyện!",
        "Bước 1: bù bình phương gom (x−x₀)², (y−y₀)², (z−z₀)² rồi đếm dấu!",
    ),
    (
        "s04_ellipsoid",
        "Nếu cả ba bình phương đều mang dấu cộng và bằng một, mọi lát cắt đều là elip khép kín: đó là mặt Ellipsoid giống quả bóng bầu dục! Khi ba bán kính bằng nhau, nó trở thành mặt cầu hoàn hảo!",
        "Ellipsoid: x²/a² + y²/b² + z²/c² = 1 (3 dấu +, mọi lát cắt là elip!).",
    ),
    (
        "s05_paraboloids",
        "Khi z chỉ có bậc một ở vế kia: nếu x bình cộng y bình thì đó là Paraboloid elliptic giống chiếc chảo parabol thu sóng vệ tinh. Còn nếu x bình trừ y bình thì đó là Paraboloid hyperbolic — chính là chiếc yên ngựa nổi tiếng!",
        "z = x²+y² (chảo parabol) • z = x²−y² (yên ngựa hyperbolic)!",
    ),
    (
        "s06_hyperboloid_1",
        "Giờ đếm dấu trừ trên vế bằng một: đúng MỘT dấu trừ cho ta Hyperboloid một tầng. Mọi lát cắt ngang z bằng c đều là elip phình to dần, tạo thành hình dáng thắt eo quyến rũ liền một khối!",
        "Hyperboloid 1 tầng: x²/a² + y²/b² − z²/c² = 1 (1 dấu −, liền một khối!).",
    ),
    (
        "s07_hyperboloid_2",
        "Nếu tăng lên HAI dấu trừ, vế phải dương chỉ có nghiệm khi z bình đủ lớn. Khối mặt bị tách rời thành hai chiếc bát úp ngược đối xứng nhau: đó là Hyperboloid hai tầng!",
        "Hyperboloid 2 tầng: x²/a² + y²/b² − z²/c² = −1 (2 dấu −, tách 2 mảnh!).",
    ),
    (
        "s08_cone",
        "Và đứng ngay giữa một tầng và hai tầng là mặt nón bậc hai: x bình cộng y bình trừ z bình bằng đúng số không! Các lát cắt ngang là đường tròn co về một điểm đỉnh nhọn tại gốc tọa độ!",
        "Mặt nón: x²/a² + y²/b² − z²/c² = 0 (ranh giới giữa 1 tầng & 2 tầng!).",
    ),
    (
        "s09_ruled_surface",
        "Điều kỳ diệu nhất của Hyperboloid một tầng là nó là một mặt kẻ kép: qua mỗi điểm trên mặt đều có đúng hai đường thẳng nằm trọn vẹn trên bề mặt cong! Nhờ thế kiến trúc sư dùng dầm thẳng đan chéo nhau tạo ra kết cấu siêu bền!",
        "Mặt kẻ kép: 1 tầng = 2 họ đường thẳng đan chéo ⇒ siêu bền & dễ thi công!",
    ),
    (
        "s10_summary",
        "Chỉ cần đếm dấu trừ và xem bậc của z: không dấu trừ là ellipsoid; z bậc một là chảo hoặc yên ngựa; một dấu trừ là hyperboloid một tầng; hai dấu trừ là hai tầng; bằng không là mặt nón!",
        "0 dấu −: Ellipsoid • 1 dấu −: 1 tầng • 2 dấu −: 2 tầng • = 0: Nón.",
    ),
]
