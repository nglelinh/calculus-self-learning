"""Lời dẫn tiếng Việt cho reel euler_formula_series.py (bài 08_03, video euler-formula-series.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "e mũ x bằng một cộng x cộng x bình trên hai giai thừa cộng x mũ ba trên ba giai thừa, và cứ thế. "
     "Nếu thay x bằng i nhân x, với i là đơn vị ảo, thì chuyện gì xảy ra?"),
    (10.0, "x1",
     "Mỗi số hạng của chuỗi là một mũi tên trong mặt phẳng phức. Bắt đầu từ một. Nhân với i là quay chín mươi độ ngược chiều kim đồng hồ. "
     "Với x bằng một, ta thêm lần lượt i x, rồi i x bình trên hai giai thừa, và các số hạng tiếp theo. "
     "Mỗi lần nhân i x: quay chín mươi độ và nhân độ dài với x. Chia cho k giai thừa nên các mũi tên nhỏ dần. "
     "Đường gấp khúc cuộn lại về một điểm trên đường tròn đơn vị: cos một cộng i sin một."),
    (36.0, "split",
     "Tách phần thực và phần ảo. Vì i bình bằng trừ một, i mũ ba bằng trừ i, i mũ bốn bằng một, các số hạng chẵn nằm trên trục thực, các số hạng lẻ nằm trên trục ảo. "
     "Phần thực là một trừ x bình trên hai giai thừa cộng x mũ bốn trên bốn giai thừa, chính là chuỗi của cos x. "
     "Phần ảo là x trừ x mũ ba trên ba giai thừa, chính là chuỗi của sin x. "
     "Vậy e mũ i x bằng cos x cộng i sin x: đó là công thức Euler."),
    (46.3, "graphs",
     "Phía dưới là đồ thị cos x và sin x theo x. Hai chấm là phần thực và phần ảo của tổng riêng."),
    (54.0, "x2",
     "Tăng x lên hai. Các mũi tên dài hơn, đường gấp khúc vung ra xa hơn trước khi cuộn lại. Nhưng điểm cuối vẫn nằm trên đường tròn đơn vị, và hai chấm bám theo đồ thị cos và sin."),
    (63.5, "xpi",
     "Với x bằng pi, đường gấp khúc vung rất xa, nhưng điểm cuối vẫn về trừ một. Đó là đẳng thức nổi tiếng e mũ i pi bằng trừ một."),
    (73.9, "rotate",
     "Bây giờ bỏ đường gấp khúc, chỉ giữ điểm cos x cộng i sin x. Cho x chạy tiếp từ pi thêm một vòng, điểm quay đều đúng một vòng trên đường tròn đơn vị, "
     "còn hai chấm phía dưới chạy dọc đồ thị cos và sin."),
    (93.2, "summary",
     "Tóm lại: chuỗi của e mũ i x là một đường gấp khúc trong mặt phẳng phức, mỗi số hạng quay thêm chín mươi độ. "
     "Các số hạng chẵn cho cos x, các số hạng lẻ cho sin x, nên e mũ i x bằng cos x cộng i sin x, một điểm quay trên đường tròn đơn vị."),
    (107.5, "puzzle",
     "Đố bạn: với x bằng pi, tổng riêng chỉ gồm phần thực là bao nhiêu sau một, ba, năm số hạng? Có tiến về trừ một không? Để lại đáp án nhé."),
]
