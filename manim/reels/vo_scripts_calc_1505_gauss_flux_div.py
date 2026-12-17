"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1505_gauss_flux_div.py:
Định lý Gauss (Divergence): Tổng nguồn bên trong bằng lượng thoát ra ngoài vỏ kín.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Hãy tưởng tượng một dòng nước chảy tràn qua một chiếc lồng kín ba chiều. Làm sao biết tổng lượng nước ròng đang phun ra khỏi chiếc lồng mỗi giây? Định lý Gauss nói rằng bạn chỉ cần cộng toàn bộ các vòi phun và lỗ thoát nằm bên trong thể tích chiếc lồng đó!",
        "Làm sao đo tổng lượng chất lỏng thoát ra khỏi một mặt kín 3D? Định lý Gauss: cộng toàn bộ nguồn (và giếng) bên trong thể tích!",
    ),
    (
        "s02_one_cube",
        "Ta bắt đầu từ một khối lập phương thật nhỏ. Xét dòng chảy đi ra qua sáu mặt ngoài của khối: cặp mặt trước sau đo độ tăng tốc theo trục ích, cặp mặt trái phải đo theo trục y, và cặp mặt trên dưới đo theo trục dét.",
        "Trên một khối lập phương nhỏ, thông lượng ròng qua 3 cặp mặt đối diện đo đạo hàm riêng của F theo x, y và z.",
    ),
    (
        "s03_div_def",
        "Cộng cả ba hướng lại rồi chia cho thể tích khối, ta thu được đại lượng gọi là divergence, viết tắt là đíp của trường Ép: tổng đạo hàm riêng P theo ích, cộng Q theo y, cộng Rờ theo dét. Nó đo mật độ nguồn phun ra tại đúng một điểm.",
        "div F = ∂P/∂x + ∂Q/∂y + ∂R/∂z: mật độ nguồn (nếu > 0) hoặc giếng hút (nếu < 0) tại mỗi điểm trong không gian.",
    ),
    (
        "s04_two_cubes",
        "Bây giờ đặt hai khối lập phương sát cạnh nhau. Hãy nhìn vào mặt phẳng chung ở giữa: lượng nước chảy thoát ra khỏi khối bên trái chính là lượng nước chảy đi vào khối bên phải! Hai véc-tơ pháp tuyến chỉ ngược chiều nhau hoàn toàn.",
        "Đặt hai khối kề nhau: lượng chảy RA khỏi khối trái đúng bằng lượng chảy VÀO khối phải — hai thông lượng mặt chung triệt tiêu về 0!",
    ),
    (
        "s05_cancel_faces",
        "Vì thế thông lượng trên mặt chung tự hủy nhau đúng bằng không! Khi ghép hàng nghìn khối nhỏ lại lấp kín cả một khối thể tích Vê, toàn bộ các mặt nội bộ đều biến mất — chỉ còn lại duy nhất thông lượng thoát ra qua lớp vỏ kín bên ngoài.",
        "Ghép vô số khối nhỏ thành thể tích V: mọi mặt bên trong tự hủy sạch sẽ, chỉ còn thông lượng qua lớp vỏ kín ∂V bên ngoài!",
    ),
    (
        "s06_gauss_formula",
        "Ta thu được định lý Gauss, hay còn gọi là định lý phân kỳ: thông lượng qua mặt kín biên của Vê bằng tích phân ba của đíp Ép trên toàn bộ thể tích Vê bên trong. Mặt biên đóng là hai chiều, còn phần bên trong là ba chiều.",
        "Định lý Gauss (Divergence): ∬_∂V F · n dS = ∭_V div(F) dV (pháp tuyến n luôn hướng ra ngoài vỏ kín).",
    ),
    (
        "s07_example_linear",
        "Kiểm chứng ngay bằng một ví dụ cực kỳ gọn: cho trường véctơ Ép bằng ích, y, dét, và khối cầu bán kính Rờ. Thay vì tham số hóa mặt cầu rồi tích phân mặt phức tạp, ta chỉ tính đíp Ép bằng một cộng một cộng một, ra đúng hằng số ba!",
        "Ví dụ F = (x, y, z) trên khối cầu bán kính R: div F = 1 + 1 + 1 = 3!",
    ),
    (
        "s08_sphere_result",
        "Nhân hằng số ba với thể tích khối cầu bốn phần ba pi Rờ mũ ba, ta lập tức thu được thông lượng bằng bốn pi Rờ mũ ba! Chỉ trong một dòng duy nhất, không cần một góc cầu hay ma trận tọa độ nào.",
        "Thông lượng = ∭_V 3 dV = 3 · (4/3 πR³) = 4πR³ — xong trong đúng một dòng!",
    ),
    (
        "s09_incompressible",
        "Nếu một chất lỏng không nén được chảy êm, không có vòi phun cũng không có lỗ thoát ở bên trong, thì đíp Ép bằng không khắp nơi. Theo định lý Gauss, lượng chảy vào qua bất kỳ mặt kín nào cũng luôn bằng đúng lượng chảy ra!",
        "Chất lỏng không nén được: div F = 0 ⇒ tổng thông lượng qua mọi mặt kín đều bằng 0 (vào = ra).",
    ),
    (
        "s10_big_picture",
        "Hãy nhìn bức tranh thống nhất tuyệt đẹp của cả khóa học: định lý cơ bản dùng biên không chiều cho đoạn một chiều; định lý Green và Stokes dùng biên một chiều cho miền hay mặt hai chiều; còn định lý Gauss dùng vỏ kín hai chiều cho thể tích ba chiều!",
        "Bức tranh thống nhất: Cơ bản (1D → 0D)  •  Green / Stokes (2D → 1D)  •  Gauss (3D → 2D)!",
    ),
    (
        "s11_summary",
        "Tóm lại, định lý Gauss khẳng định mọi thay đổi ở lớp vỏ bên ngoài đều được tạo ra bởi tổng các nguồn và giếng nằm bên trong. Nắm được sự triệt tiêu giữa các mặt kề nhau, bạn đã làm chủ định lý đỉnh cao của giải tích véctơ.",
        "Định lý Gauss: tổng nguồn bên trong = thông lượng thoát ra ngoài vỏ kín. Đỉnh cao của giải tích véctơ!",
    ),
]
