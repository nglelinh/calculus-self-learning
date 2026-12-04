"""Lời dẫn tiếng Việt cho reel arc_length_polyline.py (bài 06_02, video arc-length-polyline.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Thước kẻ chỉ đo được đoạn thẳng. Vậy làm sao đo độ dài của một đường cong?"),
    (4.0, "cycloid",
     "Hãy xem một bánh xe bán kính một lăn trên đường. Một điểm trên vành bánh xe vẽ nên một đường cong gọi là cycloid. "
     "Một vòm cycloid dài đúng tám lần bán kính, tức là tám. Ta sẽ kiểm tra điều này ở cuối video."),
    (18.8, "polyline",
     "Ý tưởng: chọn một vài điểm trên đường cong và nối chúng bằng các đoạn thẳng. Ta được một đường gấp khúc nội tiếp. "
     "Với bốn đoạn trên đồ thị y bằng sin x, từ không đến pi, độ dài gấp khúc khoảng ba phẩy bảy chín."),
    (27.4, "refine",
     "Chia nhỏ dần: mười sáu đoạn, rồi sáu mươi tư đoạn. Đường gấp khúc ép sát vào đường cong, "
     "và độ dài của nó tăng dần về ba phẩy tám hai. Đó chính là độ dài cung, tích phân từ không đến pi của căn một cộng cos bình phương x."),
    (43.4, "zoom",
     "Phóng to một đoạn nhỏ. Nó là cạnh huyền của một tam giác vuông có hai cạnh delta x và delta y. "
     "Độ dài đoạn là căn của delta x bình cộng delta y bình, bằng căn một cộng delta y trên delta x bình, nhân delta x. "
     "Khi đoạn nhỏ dần, delta y trên delta x dần thành đạo hàm f phẩy. "
     "Vì thế độ dài cung là giới hạn tổng các delta s, tức tích phân của căn một cộng f phẩy bình phương."),
    (56.5, "cycloid_len",
     "Quay lại cycloid. Chia vòm thành bốn, mười sáu, rồi sáu mươi tư đoạn thẳng. Độ dài gấp khúc tiến về tám. "
     "Tám bằng bốn bán kính cộng thêm bốn bán kính nữa: một vòm dài tám lần bán kính bánh xe."),
    (74.7, "stairs",
     "Nhưng cẩn thận: không phải đường gấp khúc nào cũng cho đúng độ dài. Xét đường chéo của hình vuông cạnh một, dài căn hai, khoảng một phẩy bốn một. "
     "Đi theo bậc thang ngang rồi dọc. Dù chia nhỏ bao nhiêu bậc, tổng độ dài luôn là một cộng một, bằng hai. "
     "Bậc thang ngày càng sát đường chéo, nhưng độ dài không tiến về căn hai, vì các bậc đi ngang rồi đi dọc, không nằm ép theo hướng của đường chéo."),
    (95.5, "summary",
     "Tóm lại: chia đường cong thành những đoạn thẳng nhỏ nằm ép theo đường cong. Mỗi đoạn dài căn một cộng f phẩy bình phương, nhân delta x. "
     "Cho số đoạn tiến ra vô cùng, ta được độ dài cung bằng tích phân căn một cộng f phẩy bình phương. "
     "Vòm cycloid bán kính r dài tám r."),
    (109.7, "puzzle",
     "Đố bạn: đồ thị y bằng cosh x trên đoạn từ trừ một đến một dài hai sinh một, khoảng hai phẩy ba năm. "
     "Còn đoạn thẳng nối hai đầu mút của nó dài bao nhiêu? Vì sao nó ngắn hơn? Để lại đáp án nhé."),
]
