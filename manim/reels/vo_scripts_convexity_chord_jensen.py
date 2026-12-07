"""Lời dẫn tiếng Việt cho reel convexity_chord_jensen.py (bài 03_02, video convexity-chord-jensen.mp4, khoảng 3 phút 17 giây).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Nối hai điểm bất kỳ trên đồ thị bằng một dây cung. Dây nằm trên hay nằm dưới đồ thị? "
     "Với y bằng x bình phương, dây cung luôn nằm trên đồ thị, kéo hai đầu đi đâu cũng vậy. Đó là hàm lồi. "
     "Với logarit, dây cung nằm dưới đồ thị: đó là hàm lõm, tức trừ f là hàm lồi."),
    (26.1, "slope",
     "Cách khác: đi dọc đồ thị lồi thì tiếp tuyến luôn quay ngược chiều kim đồng hồ, độ dốc chỉ tăng. "
     "Đạo hàm 2x là một đường thẳng đi lên, nên đạo hàm cấp hai bằng hai, dương. Quy tắc: f″ không âm thì lồi, f″ không dương thì lõm."),
    (42.8, "inflect",
     "Hàm bậc ba x³ − 3x² + 2 có f″ bằng 6x − 6: cong xuống ở bên trái, cong lên ở bên phải. "
     "Tại x bằng một, f″ đổi dấu, đó là điểm uốn. Tiếp tuyến tại đây xuyên qua đồ thị, vì chênh lệch giữa đồ thị và tiếp tuyến là (x − 1)³: âm bên trái, dương bên phải."),
    (67.3, "quartic",
     "Cẩn thận: f″ bằng không chưa đủ để là điểm uốn. Với x⁴, f″ bằng 12x² chạm không rồi lại dương. Hàm này lồi trên cả trục số, không có điểm uốn."),
    (79.0, "tangent",
     "Hàm lồi khả vi còn nằm trên mọi tiếp tuyến của nó. Kéo điểm tiếp xúc dọc đồ thị, đồ thị luôn ở phía trên tiếp tuyến. "
     "Tại điểm có đạo hàm bằng không, tiếp tuyến nằm ngang và cả đồ thị nằm trên nó: đó là cực tiểu toàn cục."),
    (101.7, "jensen",
     "Với hàm lõm, trung bình của các giá trị nhỏ hơn giá trị tại trung bình. Thử với logarit tại hai điểm 2 và 8. "
     "Tại x bằng 5, logarit của 5 xấp xỉ 1,61, còn trung bình của ln 2 và ln 8 là ln 4, khoảng 1,39. Vì logarit tăng, ta được 5 lớn hơn hoặc bằng 4: "
     "trung bình cộng lớn hơn hoặc bằng trung bình nhân."),
    (123.4, "risk",
     "Ngại rủi ro: có 100 triệu, tung đồng xu được 150 hoặc còn 50. Kỳ vọng là 100 triệu, nhưng độ thoả dụng logarit là hàm lõm, nên độ thoả dụng kỳ vọng nhỏ hơn. "
     "Mức chắc chắn cho cùng độ thoả dụng là căn của 7500, khoảng 86,6 triệu: sẵn sàng trả tới 13,4 triệu phí bảo hiểm."),
    (141.8, "ml",
     "Trong học máy, hạ gradient từ hai điểm xuất phát khác nhau. Hàm mất mát lồi ở trên luôn về cùng một đáy. "
     "Hàm không lồi ở dưới có nhiều đáy: hai điểm xuất phát rơi vào hai đáy khác nhau, một đáy tốt hơn đáy kia."),
    (167.4, "summary",
     "Tóm lại: lồi là dây cung nằm trên đồ thị, lõm là nằm dưới. f″ không âm thì lồi, không dương thì lõm. Điểm uốn là nơi f″ đổi dấu. "
     "Bất đẳng thức Jensen: giá trị tại trung bình không vượt quá trung bình các giá trị với hàm lồi. Logarit lõm cho AM–GM và mô tả người ngại rủi ro."),
    (182.4, "puzzle",
     "Câu đố: f(x) bằng e mũ trừ x bình phương lồi trên những khoảng nào? Gợi ý: tính f″ rồi xét dấu."),
]
