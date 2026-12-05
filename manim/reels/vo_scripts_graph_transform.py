"""Lời dẫn tiếng Việt cho reel graph_transform.py (bài 00_02, video graph-transform.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Đây là đồ thị y bằng sin x, một con sóng lặp mãi. Ta gắn cho nó bốn núm vặn, mỗi núm là một phép biến đổi."),
    (7.3, "shift_d",
     "Núm d: cộng thêm d vào hàm. Cả đồ thị trượt lên hoặc xuống, mỗi điểm cao thêm đúng d, hình dạng giữ nguyên."),
    (18.8, "shift_c",
     "Núm c: thay x bằng x trừ c. Với c dương, đồ thị đi sang phải. Dịch pi phần hai sang phải, sin trở thành trừ cos: đỉnh cũ ở pi phần hai giờ nằm ở pi. "
     "Với c âm, đồ thị sang trái. Trừ trong ngoặc mà lại đi sang phải, đây là chỗ dễ nhầm nhất."),
    (35.2, "stretch_b",
     "Núm b: nhân x với b. Khi b lớn hơn một, sóng dày lên, chu kỳ chỉ còn hai pi chia b. "
     "Khi b bằng không phẩy năm, sóng giãn ra, chu kỳ dài gấp đôi, bằng bốn pi."),
    (50.9, "amp_a",
     "Núm a: nhân cả hàm với a. Đỉnh sóng cao lên a lần. Khi a âm, đồ thị lật ngược qua trục hoành; a bằng trừ một cho đúng sin của trừ x."),
    (65.4, "combo",
     "Giờ vặn cả bốn núm cùng lúc. Cách đọc: những gì nằm trong ngoặc, b và c, tác động theo chiều ngang; những gì ngoài ngoặc, a và d, tác động theo chiều dọc."),
    (82.4, "compose",
     "Hợp hàm là cho x đi qua hai cỗ máy nối tiếp. Bình phương trước rồi mới lấy sin, ta được sin x bình phương: sóng dày dần khi ra xa gốc. "
     "Đổi thứ tự, lấy sin trước rồi bình phương: đồ thị không bao giờ âm và chu kỳ chỉ còn pi. "
     "Lấy trị tuyệt đối trước: nửa bên phải được soi gương sang nửa bên trái."),
    (116.3, "parabola",
     "Bốn núm này dùng được cho mọi hàm, không riêng gì sin. Với parabol y bằng a nhân x trừ c bình phương cộng d, "
     "đỉnh dời đúng tới điểm c, d. a lớn thì parabol hẹp lại, a âm thì nó úp xuống."),
    (128.2, "abs_f",
     "Còn trị tuyệt đối bên ngoài, trị tuyệt đối của sin x: phần nằm dưới trục được gập lên trên. "
     "Khác hẳn sin của trị tuyệt đối x lúc nãy, nơi nửa phải được soi gương sang trái."),
    (136.9, "mirror",
     "Hai tấm gương với hàm e mũ x. Dấu trừ đặt ngoài hàm lật đồ thị qua trục hoành. "
     "Dấu trừ đặt trong ngoặc, e mũ trừ x, lật đồ thị qua trục tung."),
    (148.5, "read",
     "Và làm ngược lại: nhìn một đồ thị, đọc ra bốn tham số. Đường giữa cho d, khoảng từ đường giữa tới đỉnh cho a, "
     "độ dài một chu kỳ cho b, còn chỗ sóng bắt đầu đi lên cho c. Ghép lại, đường liền phủ kín đường đứt."),
    (164.9, "summary",
     "Tóm lại: y bằng a nhân f của b nhân x trừ c, cộng d. d dịch dọc, c dịch ngang, b co ngang, a giãn dọc và lật khi âm. Với hợp hàm, thứ tự các cỗ máy rất quan trọng; dấu trừ và trị tuyệt đối là những tấm gương."),
    (177.9, "puzzle",
     "Đố bạn: đồ thị y bằng sin của hai x trừ pi là đồ thị sin hai x dịch sang phải bao nhiêu? Pi, hay một số khác? Để lại đáp án nhé."),
]
