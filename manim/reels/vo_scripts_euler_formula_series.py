"""Lời dẫn tiếng Việt cho reel euler_formula_series.py (bài 08_03, video euler-formula-series.mp4, khoảng 3 phút).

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
    (93.2, "angles",
     "Vì sao công thức này quý như vậy? Nhân hai số e mũ i a và e mũ i b thì được e mũ i của a cộng b: các góc cộng lại. "
     "Kéo a và b đi đâu, mũi tên tích luôn nằm ở góc tổng. "
     "Khai triển tích cos a cộng i sin a nhân cos b cộng i sin b, rồi so phần thực và phần ảo, ta ra luôn công thức cộng: "
     "cos của a cộng b bằng cos a cos b trừ sin a sin b, và sin của a cộng b bằng sin a cos b cộng cos a sin b."),
    (114.1, "spiral",
     "Thêm phần thực vào số mũ: e mũ của trừ không phẩy một lăm cộng i, nhân t, bằng e mũ trừ không phẩy một lăm t nhân e mũ i t. Điểm vừa quay vừa co lại: một đường xoắn ốc vào gốc. "
     "Phần thực của nó là e mũ trừ không phẩy một lăm t nhân cos t, một dao động tắt dần, như lò xo có ma sát hay mạch điện RLC. Công thức Euler biến dao động thành chuyển động quay. "
     "Nếu phần thực dương thì xoắn ốc đi ra, dao động lớn dần và hệ mất ổn định."),
    (136.8, "roots",
     "Giải phương trình z mũ n bằng một: các nghiệm là e mũ hai pi i k chia n, chia đều đường tròn. Ba nghiệm, năm nghiệm, tám nghiệm, và tổng của chúng luôn bằng không. "
     "Mỗi nghiệm quay một góc hai pi chia n; nhân với chính nó n lần là quay đủ một vòng, về lại một. "
     "Và trường hợp đẹp nhất, nửa vòng quay: e mũ i pi cộng một bằng không."),
    (158.6, "summary",
     "Tóm lại: chuỗi của e mũ i x là một đường gấp khúc trong mặt phẳng phức, mỗi số hạng quay thêm chín mươi độ. "
     "Các số hạng chẵn cho cos x, các số hạng lẻ cho sin x, nên e mũ i x bằng cos x cộng i sin x, một điểm quay trên đường tròn đơn vị. "
     "Phép nhân trở thành cộng góc, và nghiệm của z mũ n bằng một là e mũ hai pi i k chia n."),
    (174.3, "puzzle",
     "Đố bạn: với x bằng pi, tổng riêng chỉ gồm phần thực là bao nhiêu sau một, ba, năm số hạng? Có tiến về trừ một không? Để lại đáp án nhé."),
]
