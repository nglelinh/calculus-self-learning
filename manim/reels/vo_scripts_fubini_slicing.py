"""Lời dẫn tiếng Việt cho reel fubini_slicing.py (bài 13_01, video fubini-slicing.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Thể tích dưới mặt z bằng x bình nhân y, trên hình chữ nhật x từ không đến hai, y từ một đến hai. Tính thế nào?"),
    (8.0, "boxes",
     "Cách một: chia đáy thành n nhân n ô, dựng mỗi cột cao bằng giá trị f tại tâm ô. Tổng thể tích các cột xấp xỉ thể tích cần tìm. "
     "n càng lớn, tổng càng tiến về bốn. Nhưng cộng hàng nghìn cột thì quá mệt."),
    (24.6, "slice_x",
     "Cách hai: cắt bằng mặt phẳng x bằng hằng số. Mỗi lát là một miếng phẳng có diện tích A của x, bằng tích phân x bình y theo y, tức ba x bình trên hai. "
     "Cộng diện tích các lát, tức tích phân A của x từ không đến hai, ra đúng bốn."),
    (40.0, "slice_y",
     "Cắt theo cách khác, bằng mặt phẳng y bằng hằng số. Lát có diện tích B của y bằng tám y trên ba. "
     "Tích phân từ một đến hai cũng ra bốn. Đó là định lý Fubini: với f liên tục, cắt theo x hay theo y đều cho cùng một thể tích."),
    (54.4, "separable",
     "Khi f là tích của một hàm theo x và một hàm theo y, tích phân kép tách thành tích hai tích phân đơn: tám phần ba nhân ba phần hai, bằng bốn."),
    (62.0, "example2",
     "Ví dụ hai: z bằng sin của x cộng y trên hình vuông cạnh pi trên hai. Lát theo x có diện tích cos x cộng sin x, lớn nhất ở giữa. "
     "Tích phân lại được một cộng một, bằng hai."),
    (78.4, "average",
     "Giá trị trung bình của f bằng thể tích chia diện tích đáy, khoảng không phẩy tám một. "
     "Làm phẳng mặt cong thành một tấm cao không phẩy tám một: thể tích không đổi."),
    (90.4, "order",
     "Chọn thứ tự khéo léo: tích phân x nhân e mũ x y trên hình vuông đơn vị. Theo y trước thì dễ, ra e mũ x y; "
     "rồi tích phân e mũ x trừ một theo x, được e trừ hai. Theo x trước thì phải tích phân từng phần, rối hơn."),
    (102.3, "region",
     "Miền không phải hình chữ nhật: tam giác y từ không đến x, x từ không đến một. Cắt dọc: với mỗi x, y chạy từ không đến x, "
     "tích phân của x cộng y ra ba x bình trên hai, rồi tích phân theo x được một nửa. "
     "Đổi thứ tự, cắt ngang: với mỗi y, x chạy từ y đến một. Cận đổi theo, nhưng kết quả vẫn là một nửa."),
    (121.6, "prob",
     "Ứng dụng xác suất: X và Y ngẫu nhiên đều trên đoạn không một. Xác suất X cộng Y không quá một bằng diện tích tam giác, một nửa. "
     "Rải hai trăm bốn mươi điểm ngẫu nhiên, tỉ lệ điểm rơi vào miền tiến gần một nửa."),
    (133.2, "cavalieri",
     "Nguyên lý Cavalieri: hai khối có mọi lát cắt cùng diện tích thì cùng thể tích. Xô lệch chồng lát qua lại, thể tích không đổi. "
     "Đó chính là ý tưởng thể tích bằng tích phân diện tích lát."),
    (143.9, "fails",
     "Cẩn thận: Fubini cần f liên tục, hoặc ít nhất tích phân của trị tuyệt đối hữu hạn. "
     "Phản ví dụ: x bình trừ y bình chia x bình cộng y bình, bình phương, trên hình vuông đơn vị. "
     "Theo y trước ra pi trên bốn, theo x trước ra trừ pi trên bốn. Hàm phình vô hạn gần gốc, phần dương và phần âm đều vô hạn."),
    (156.6, "summary",
     "Tóm lại: tích phân kép là giới hạn tổng thể tích các cột. Cắt theo x hay theo y rồi cộng diện tích lát đều cho cùng kết quả khi f liên tục. "
     "Với miền cong, cận trong phụ thuộc biến ngoài. Chọn thứ tự khéo giúp tính dễ hơn."),
    (172.3, "puzzle",
     "Đố bạn: tính tích phân kép của x cộng y trên hình chữ nhật không một nhân không hai, bằng cả hai thứ tự. Có cùng kết quả không? Để lại đáp án nhé."),
]
