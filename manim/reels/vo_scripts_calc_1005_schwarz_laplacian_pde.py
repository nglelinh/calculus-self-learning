"""Vietnamese voiceover script for calc-1005-schwarz-laplacian-pde.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đạo hàm theo x trước rồi theo y sau có luôn bằng đạo hàm theo y trước rồi theo x sau không? Câu trả lời thường là có, nhưng đôi khi lại ra hai con số trái dấu! Hôm nay ta khám phá định lý Schwarz, phản ví dụ Peano và toán tử Laplace trong xử lý ảnh!",
        "f_xy có luôn bằng f_yx? Khám phá định lý Schwarz, Peano & toán tử Laplace!",
    ),
    (
        "s02_hessian_matrix",
        "Với hàm hai biến f x y, ta có bốn đạo hàm riêng cấp hai: f x x, f y y, và hai đạo hàm hỗn hợp f x y cùng f y x. Xếp gọn bốn đại lượng này thành bảng vuông hai nhân hai, ta thu được ma trận Hessian mô tả độ cong của mặt cong theo mọi hướng!",
        "Ma trận Hessian H = [[f_xx, f_xy], [f_yx, f_yy]] — mô tả độ cong mặt 2 biến.",
    ),
    (
        "s03_schwarz_theorem",
        "Định lý Schwarz hay Clairaut khẳng định rằng: nếu các đạo hàm hỗn hợp f x y và f y x tồn tại trên một lân cận quanh điểm a b và liên tục tại điểm đó, thì hai đạo hàm hỗn hợp chắc chắn bằng nhau. Khi ấy ma trận Hessian hoàn toàn đối xứng!",
        "Định lý Schwarz: nếu f_xy, f_yx liên tục gần (a,b) ⇒ f_xy(a,b) = f_yx(a,b)!",
    ),
    (
        "s04_intuition",
        "Trực giác hình học rất đẹp: lấy sai phân kép trên một hình vuông nhỏ cạnh h. Cả f x y lẫn f y x đều đo cùng một độ xoắn của bốn góc hình vuông: cộng hai góc đối diện trừ đi hai góc còn lại rồi chia h bình phương!",
        "Trực giác: f_xy và f_yx đều đo độ xoắn Δ = [f(++) − f(+−) − f(−+) + f(−−)] / h²!",
    ),
    (
        "s05_peano_counter",
        "Nhưng điều kiện liên tục không phải để làm cảnh! Xét hàm Peano nổi tiếng: x y nhân x bình trừ y bình chia cho x bình cộng y bình, và gán bằng không tại gốc. Mọi đạo hàm riêng cấp một và cấp hai đều tồn tại tại gốc không không!",
        "Phản ví dụ Peano: f(x,y) = xy(x²−y²)/(x²+y²), f(0,0) = 0.",
    ),
    (
        "s06_peano_result",
        "Thế nhưng khi tính cẩn thận bằng định nghĩa giới hạn: đạo hàm theo x rồi theo y tại gốc lại bằng trừ một, còn đạo hàm theo y rồi theo x lại bằng cộng một! Thứ tự lấy đạo hàm làm đổi dấu hoàn toàn vì đạo hàm hỗn hợp bị gián đoạn tại gốc!",
        "Tại (0,0): f_xy(0,0) = −1 ≠ +1 = f_yx(0,0) — vì mất tính liên tục tại gốc!",
    ),
    (
        "s07_laplacian",
        "Cộng hai phần tử trên đường chéo chính của ma trận Hessian, f x x cộng f y y, ta thu được toán tử Laplace ký hiệu bằng dấu tam giác delta. Nó đo xem giá trị của hàm tại một điểm cao hơn hay thấp hơn so với trung bình xung quanh!",
        "Toán tử Laplace: Δf = f_xx + f_yy = tr(H) — so sánh điểm với trung bình lân cận!",
    ),
    (
        "s08_classic_pdes",
        "Ba phương trình đạo hàm riêng nổi tiếng nhất của vật lý đều sống nhờ đạo hàm cấp hai: phương trình Laplace mô tả cân bằng điện thế, phương trình nhiệt mô tả sự khuếch tán theo thời gian, và phương trình sóng mô tả dao động lan truyền!",
        "3 PDE cổ điển: Laplace (Δu = 0) • Nhiệt (u_t = α Δu) • Sóng (u_tt = c² Δu).",
    ),
    (
        "s09_edge_detection",
        "Trong thị giác máy tính, ảnh số là một ma trận cường độ sáng I x y. Dùng toán tử Laplace rời rạc lấy bốn điểm lân cận trừ bốn lần điểm giữa, vùng màu phẳng lập tức về không, còn các đường biên sắc nét sẽ bật sáng rực rỡ!",
        "Xử lý ảnh: Laplace rời rạc = trên + dưới + trái + phải − 4·giữa (tách biên!).",
    ),
    (
        "s10_summary",
        "Ghi nhớ trọn bộ: Hessian gom bốn đạo hàm cấp hai; định lý Schwarz bảo đảm tính đối xứng khi hàm đủ trơn; Peano nhắc nhở ta kiểm tra tính liên tục; và toán tử Laplace nối thẳng giải tích đa biến với vật lý và xử lý ảnh!",
        "Hessian • Schwarz (f_xy = f_yx) • Peano (−1 ≠ +1) • Laplace (PDE & tách biên).",
    ),
]
