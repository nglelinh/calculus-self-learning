"""Lời dẫn tiếng Việt cho reel mean_value_theorem.py (bài 02_05, video mean-value-theorem.mp4, khoảng 2 phút).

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
    (87.3, "summary",
     "Tóm lại: nếu f liên tục trên đoạn a b và khả vi bên trong, thì có một điểm c mà f phẩy của c bằng f của b trừ f của a, chia cho b trừ a. "
     "Tiếp tuyến tại c song song với cát tuyến: vận tốc tức thời bằng vận tốc trung bình."),
    (101.3, "puzzle",
     "Đố bạn: hai trạm thu phí cách nhau một trăm năm mươi ki lô mét, xe đi qua hết hai giờ, đường giới hạn bảy mươi. Có phạt được xe không? Để lại đáp án nhé."),
]
