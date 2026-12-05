"""Lời dẫn tiếng Việt cho reel fundamental_theorem.py (bài 04_03, video fundamental-theorem.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Hộp đen của một chiếc xe ghi lại vận tốc v theo thời gian. Từ đồ thị này, ta có tính được quãng đường không?"),
    (9.1, "area",
     "Quãng đường đi được tới lúc t chính là diện tích dưới đồ thị vận tốc, tính từ không tới t. "
     "Ghi diện tích đó xuống đồ thị bên dưới: mỗi lúc t cho một điểm, nối lại ta được đồ thị quãng đường S của t."),
    (27.2, "slope",
     "Bây giờ nhìn độ dốc của S, là tiếp tuyến màu hồng, và so với chiều cao của v ở cùng lúc. Hai số luôn bằng nhau. "
     "Khi v cao, diện tích lớn nhanh nên S dốc; khi v thấp, S thoải."),
    (41.2, "strip",
     "Vì sao vậy? Thêm một khoảng thời gian nhỏ d t, diện tích thêm một dải mỏng cao v, rộng d t. "
     "d t càng nhỏ, dải càng giống hình chữ nhật, nên phần tăng của S xấp xỉ v nhân d t. Chia cho d t: đạo hàm của S bằng v."),
    (57.0, "negative",
     "Khi v âm, tức xe đang lùi, phần diện tích nằm dưới trục được tính là âm, và S đi xuống. "
     "Đúng lúc v bằng không, S đổi chiều: tiếp tuyến nằm ngang ở đỉnh và ở đáy của S."),
    (74.8, "interval",
     "Muốn biết diện tích từ a tới b thì không cần đếm lại từ đầu: chỉ cần lấy S của b trừ S của a, hiệu hai độ cao trên đồ thị quãng đường. "
     "Nếu đoạn có phần vận tốc âm, phần đó tự được trừ đi."),
    (90.1, "odometer",
     "S của sáu là độ dời: đoạn xe lùi đã bị trừ đi. Còn đồng hồ công tơ mét thì đếm cả đoạn lùi. "
     "Lật phần diện tích âm lên trên, ta được tích phân của trị tuyệt đối của v, là quãng đường thật. "
     "Hai số chênh nhau đúng hai lần phần lùi: tích phân thì có dấu, còn công tơ mét thì không."),
    (103.3, "antideriv",
     "Ứng dụng: tính tích phân từ không tới hai của x bình phương. Cách cũ là cộng diện tích các hình chữ nhật: "
     "bốn hình cho ba phẩy bảy lăm, tám hình cho ba phẩy một tám, rồi hai phẩy chín hai, hai phẩy bảy ba, hai phẩy sáu tám, tiến dần về một số. "
     "Cách mới: tìm một hàm S có đạo hàm bằng x bình phương, chẳng hạn x mũ ba chia ba, rồi lấy S của hai trừ S của không, bằng tám phần ba. "
     "Một phép trừ thay cho vô hạn phép cộng. Tương tự, tích phân từ một tới ba của hai x bằng ba bình trừ một bình, bằng tám."),
    (126.9, "constant",
     "Nhưng x mũ ba chia ba cộng một, hay trừ không phẩy năm, cũng có đạo hàm x bình phương. Nguyên hàm chỉ xác định sai khác một hằng số C. "
     "Tại mỗi x, mọi đường đều có cùng độ dốc, nên chúng song song theo chiều dọc, chỉ khác điểm xuất phát. "
     "Khi lấy S của hai trừ S của không, hằng số C triệt tiêu. Nếu biết thêm điểm xuất phát, ví dụ S của không bằng một, thì chọn được đúng một đường: x mũ ba chia ba cộng một."),
    (145.5, "average",
     "Giá trị trung bình của f trên đoạn không, hai bằng một phần hai nhân tích phân, tức tám phần ba chia hai, bằng bốn phần ba. "
     "Hình chữ nhật cao bốn phần ba, rộng hai, có cùng diện tích với miền dưới đồ thị. "
     "Và có một điểm c, ở đây là hai chia căn ba, mà f của c bằng đúng giá trị trung bình: đó là định lý giá trị trung bình cho tích phân."),
    (158.0, "summary",
     "Tóm lại: S của t là tích phân từ không tới t của v, một diện tích có dấu. Đạo hàm của S bằng v. "
     "Tích phân từ a tới b của v bằng S của b trừ S của a. Tích phân và đạo hàm là hai phép toán ngược nhau. "
     "Nguyên hàm sai khác một hằng số, và giá trị trung bình là tích phân chia độ dài đoạn."),
    (172.0, "puzzle",
     "Đố bạn: nếu vận tốc v bằng hai t, quãng đường S từ không tới t là gì? Để lại đáp án nhé."),
]
