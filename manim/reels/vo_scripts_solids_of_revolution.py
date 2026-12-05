"""Lời dẫn tiếng Việt cho reel solids_of_revolution.py (bài 06_01, video solids-of-revolution.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.0, "hook",
     "Lấy miền nằm dưới đường y bằng căn x, từ không tới bốn, rồi quay nó quanh trục hoành một vòng. "
     "Ta được một vật thể trông như cái loa. Thể tích của nó bằng bao nhiêu?"),
    (16.4, "disks",
     "Cách thứ nhất: cắt thành những đĩa mỏng. Đĩa thứ i có bán kính căn x i, nên thể tích là pi nhân x i nhân bề dày. "
     "Bốn đĩa cho mười tám phẩy tám lăm, còn thiếu, vì bán kính lấy ở mép trái. "
     "Thêm đĩa, cho mỏng hơn: tám, mười sáu, sáu mươi tư, hai trăm năm mươi sáu đĩa. Tổng tiến dần về tám pi."),
    (45.6, "camera",
     "Xoay góc nhìn một chút: các đĩa giống như những đồng xu xếp dọc theo trục."),
    (57.6, "shells",
     "Cách thứ hai: cuộn vật thể thành các vỏ trụ lồng vào nhau quanh trục. "
     "Vỏ có bán kính y, dài bốn trừ y bình, dày một chút đen-ta y, nên thể tích là hai pi y nhân bốn trừ y bình nhân đen-ta y. "
     "Càng nhiều vỏ, tổng càng sát."),
    (88.1, "same",
     "Hai cách cắt khác nhau, nhưng cùng một đáp số: tám pi, khoảng hai mươi lăm phẩy một ba."),
    (99.1, "sphere",
     "Cùng cách cắt đĩa cho hình cầu bán kính hai: quay nửa đường tròn, đĩa tại x có bán kính căn bốn trừ x trừ hai bình. "
     "Tám, mười sáu, sáu mươi tư đĩa cho tổng tiến về ba mươi hai pi chia ba, khoảng ba mươi ba phẩy năm một. Đúng công thức bốn phần ba pi R mũ ba: công thức thể tích cầu đến từ tích phân."),
    (115.0, "cone",
     "Quay đường thẳng y bằng x chia hai thì được hình nón bán kính hai, cao bốn. Thể tích là mười sáu pi chia ba, đúng một phần ba pi r bình h. "
     "Thừa số một phần ba đến từ tích phân của x bình."),
    (124.2, "washer",
     "Giờ quay miền nằm giữa y bằng căn x và y bằng x chia hai. Mỗi lát là một vòng đệm: đĩa lớn bị khoét một đĩa nhỏ. "
     "Thể tích bằng tám pi trừ mười sáu pi chia ba, bằng tám pi chia ba: thể tích cái loa trừ đi hình nón."),
    (136.9, "pappus",
     "Cách thứ ba là định lý Pappus: thể tích bằng diện tích miền nhân quãng đường mà trọng tâm của nó đi được. "
     "Miền dưới căn x có diện tích mười sáu phần ba, trọng tâm ở độ cao không phẩy bảy lăm, đi một vòng dài một phẩy năm pi. Nhân lại: tám pi, khớp với hai cách trước."),
    (148.4, "torus",
     "Pappus còn biến bài khó thành dễ. Quay một hình tròn bán kính không phẩy năm, tâm cách trục một phẩy hai, ta được hình xuyến, giống chiếc bánh donut. "
     "Diện tích hình tròn là pi trên bốn, tâm đi một vòng dài hai pi nhân một phẩy hai, nên thể tích bằng không phẩy sáu pi bình, khoảng năm phẩy chín hai. "
     "Tổng quát là hai pi bình nhân R nhân a bình. Làm bằng vòng đệm thì phải tính một tích phân, còn Pappus chỉ cần một phép nhân."),
    (160.0, "summary",
     "Tóm lại: theo đĩa, thể tích là tích phân pi f x bình, bằng tích phân pi x từ không tới bốn, bằng tám pi. "
     "Theo vỏ trụ, là tích phân hai pi y nhân bốn trừ y bình, y từ không tới hai, cũng bằng tám pi."),
    (173.5, "puzzle",
     "Đố bạn: nếu quay cùng miền đó quanh trục tung thì thể tích bằng bao nhiêu? Để lại đáp án nhé."),
]
