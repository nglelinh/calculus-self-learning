"""Lời dẫn tiếng Việt cho reel fundamental_theorem.py (bài 04_03, video fundamental-theorem.mp4, khoảng 2 phút).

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
    (90.1, "summary",
     "Tóm lại: S của t là tích phân từ không tới t của v, một diện tích có dấu. Đạo hàm của S bằng v. "
     "Tích phân từ a tới b của v bằng S của b trừ S của a. Tích phân và đạo hàm là hai phép toán ngược nhau."),
    (104.6, "puzzle",
     "Đố bạn: nếu vận tốc v bằng hai t, quãng đường S từ không tới t là gì? Để lại đáp án nhé."),
]
