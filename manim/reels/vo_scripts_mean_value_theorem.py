"""Lời dẫn tiếng Việt cho reel mean_value_theorem.py (bài 02_05, video mean-value-theorem.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Một chiếc xe đi một trăm hai mươi ki lô mét hết đúng hai giờ. Có lúc nào đồng hồ tốc độ chỉ đúng sáu mươi không? "
     "Xe lúc nhanh lúc chậm, nhưng tính trung bình là một trăm hai mươi chia hai, bằng sáu mươi ki lô mét một giờ."),
    (13.6, "graph",
     "Vẽ quãng đường theo thời gian. Độ dốc của đồ thị tại mỗi lúc chính là vận tốc lúc đó."),
    (26.7, "average",
     "Nối điểm đầu với điểm cuối, ta được cát tuyến. Độ dốc của cát tuyến là vận tốc trung bình, sáu mươi."),
    (34.6, "speedo",
     "Chạy lại chuyến đi, lần này nhìn đồng hồ tốc độ. Vạch vàng đánh dấu sáu mươi. "
     "Ở khoảng không phẩy ba bốn giờ, kim chỉ đúng sáu mươi, và tiếp tuyến của đồ thị song song với cát tuyến. "
     "Ở khoảng một phẩy sáu sáu giờ, lại đúng sáu mươi. Kim đã vượt qua vạch vàng thì phải chạm vạch vàng."),
    (64.6, "rolle",
     "Vì sao luôn có một lúc như vậy? Trừ đi phần chạy đều sáu mươi t, ta được hàm d bằng s trừ sáu mươi t. "
     "Cát tuyến trở thành nằm ngang: d bắt đầu và kết thúc ở cùng độ cao, như đi lên rồi quay về. "
     "Đi lên rồi quay về thì phải có đỉnh, và ở đỉnh tiếp tuyến nằm ngang, đạo hàm của d bằng không. "
     "Mà đạo hàm của d là v trừ sáu mươi, nên v bằng sáu mươi. Đó là định lý Rolle; nghiêng hình trở lại là xong."),
    (87.9, "parabola",
     "Thử với f bằng x bình phương. Cát tuyến từ a tới b có độ dốc b bình trừ a bình chia b trừ a, tức là a cộng b. "
     "Đạo hàm hai c bằng a cộng b khi c bằng trung bình cộng của a và b. Kéo a và b đi đâu, điểm c vẫn nằm đúng chính giữa."),
    (104.2, "corner",
     "Điều kiện khả vi là cần thiết. Lấy f bằng trị tuyệt đối của x trên đoạn trừ một, một. Cát tuyến nằm ngang, độ dốc bằng không. "
     "Nhưng độ dốc tiếp tuyến nhảy từ trừ một sang cộng một, không bao giờ bằng không. Định lý sai, vì đồ thị có góc nhọn tại gốc."),
    (117.6, "sine",
     "Định lý còn dùng để ước lượng. Với f bằng sin x, đạo hàm cos x luôn nằm giữa trừ một và một. "
     "Độ dốc mọi cát tuyến bằng cos c, nên không vượt quá một. Vậy trị tuyệt đối của sin b trừ sin a không vượt quá trị tuyệt đối của b trừ a, với mọi a và b. "
     "Lấy a bằng không thì được sin x nhỏ hơn hoặc bằng x với mọi x không âm, và tương tự cho cos."),
    (138.9, "sqrt",
     "Tính nhẩm căn một trăm lẻ một. Lấy f bằng căn x trên đoạn một trăm, một trăm lẻ một. "
     "Căn một trăm lẻ một trừ mười bằng một chia hai căn c, với c ở giữa một trăm và một trăm lẻ một. "
     "Nên kết quả nằm giữa mười phẩy không bốn chín bảy và mười phẩy không năm. Giá trị thật là mười phẩy không bốn chín tám tám: không cần máy tính, sai số dưới ba phần mười nghìn. Tương tự, căn hai mươi sáu xấp xỉ năm cộng một phần mười, bằng năm phẩy một."),
    (159.7, "summary",
     "Tóm lại: nếu f liên tục trên đoạn a b và khả vi bên trong, thì có một điểm c mà f phẩy của c bằng f của b trừ f của a, chia cho b trừ a. "
     "Tiếp tuyến tại c song song với cát tuyến: vận tốc tức thời bằng vận tốc trung bình. "
     "Hàm có góc nhọn thì định lý hỏng, còn khi dùng được, nó cho những ước lượng như sin b trừ sin a không vượt quá b trừ a."),
    (174.5, "puzzle",
     "Đố bạn: hai trạm thu phí cách nhau một trăm năm mươi ki lô mét, xe đi qua hết hai giờ, đường giới hạn bảy mươi. Có phạt được xe không? Để lại đáp án nhé."),
]
