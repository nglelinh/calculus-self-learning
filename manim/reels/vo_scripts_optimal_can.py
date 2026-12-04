"""Lời dẫn tiếng Việt cho reel optimal_can.py (bài 03_04, video optimal-can.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Một lon hình trụ phải đựng đúng ba trăm ba mươi xăng ti mét khối. Làm sao để tốn ít kim loại nhất?"),
    (5.3, "squeeze",
     "Bán kính nhỏ thì lon cao và gầy, phần thân rất tốn, dù thể tích vẫn là ba trăm ba mươi. "
     "Bán kính lớn thì lon lùn và bè, hai nắp tròn lại rất tốn. Hai phần kéo ngược nhau, nên ở giữa phải có một chỗ tốt nhất."),
    (25.3, "formula",
     "Thể tích pi r bình phương h bằng ba trăm ba mươi, nên h bằng ba trăm ba mươi chia pi r bình phương. "
     "Thay vào diện tích: A của r bằng hai pi r bình phương cộng sáu trăm sáu mươi chia r."),
    (35.3, "graph",
     "Vẽ A theo r. Kéo bán kính, điểm vàng chạy trên đồ thị. Đáy của đồ thị chính là chiếc lon tốt nhất. Nhưng tìm nó thế nào cho chính xác?"),
    (51.3, "derivative",
     "Tiếp tuyến màu hồng có độ dốc là A phẩy của r. Vẽ độ dốc đó ở đồ thị bên dưới. "
     "Bên trái, đồ thị dốc xuống nên A phẩy âm. Tới đáy, tiếp tuyến nằm ngang, A phẩy bằng không. "
     "Qua khỏi đáy, A phẩy đổi sang dương: lon to thêm lại tốn hơn."),
    (72.4, "optimum",
     "Giải A phẩy bằng bốn pi r trừ sáu trăm sáu mươi chia r bình phương bằng không, ta được r mũ ba bằng ba trăm ba mươi chia hai pi, r khoảng ba phẩy bảy bốn xăng ti mét. "
     "Khi đó h bằng bảy phẩy bốn chín, đúng bằng hai r: chiều cao bằng đường kính. "
     "Lon thật thường cao hơn một chút, vì mép gấp và nắp dày hơn cũng tốn kim loại, nên điểm tối ưu lệch đi."),
    (93.0, "summary",
     "Tóm lại: dùng ràng buộc để đưa diện tích về một biến, A của r. Điểm tối ưu là nơi A phẩy bằng không, tiếp tuyến nằm ngang; "
     "A phẩy đổi dấu từ âm sang dương nên đó là cực tiểu, và lúc ấy h bằng hai r."),
    (107.6, "puzzle",
     "Đố bạn: một cái cốc hình trụ không có nắp, thể tích cố định. Tỉ số h chia r tốt nhất bằng bao nhiêu? Để lại đáp án nhé."),
]
