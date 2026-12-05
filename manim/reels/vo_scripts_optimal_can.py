"""Lời dẫn tiếng Việt cho reel optimal_can.py (bài 03_04, video optimal-can.mp4, khoảng 3 phút).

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
    (93.0, "second",
     "Làm sao chắc đó là nhỏ nhất? Đồ thị A phẩy đi lên suốt, tức A hai phẩy luôn dương: đồ thị A cong lên như một cái bát. "
     "Tiếp tuyến quay ngược chiều kim đồng hồ đều đặn, nên chỉ có một đáy, và đó là cực tiểu."),
    (108.1, "cost",
     "Thực tế nắp lon dày hơn thân. Giả sử kim loại làm nắp đắt gấp đôi: chi phí tỉ lệ với bốn pi r bình cộng sáu trăm sáu mươi chia r. "
     "Cho đạo hàm bằng không, ta được r bằng căn bậc ba của V chia bốn pi, khoảng hai phẩy chín bảy xăng ti mét, và chiều cao khoảng mười một phẩy chín, gấp bốn lần bán kính. "
     "Đáy dịch sang trái, lon cao hẳn lên, rất gần với lon nước ngọt ngoài đời."),
    (121.3, "volume",
     "Đổi thể tích: năm trăm xăng ti mét khối, rồi một lít. Bán kính tối ưu thay đổi theo căn bậc ba của V chia hai pi, nhưng chiều cao vẫn luôn bằng hai lần bán kính. "
     "Hình dạng tối ưu không phụ thuộc kích cỡ, chỉ phóng to hay thu nhỏ."),
    (135.3, "shapes",
     "So với các hình khác cùng ba trăm ba mươi xăng ti mét khối: hộp lập phương tốn khoảng hai trăm tám mươi sáu xăng ti mét vuông, lon tối ưu hai trăm sáu mươi tư, còn quả cầu chỉ khoảng hai trăm ba mươi mốt. "
     "Nhưng quả cầu khó xếp, khó cầm: lon hình trụ là thỏa hiệp giữa ít kim loại và dễ chế tạo."),
    (149.0, "flat",
     "Một điều dễ chịu: đáy của đồ thị rất phẳng. Lệch bán kính mười phần trăm, lon chỉ tốn thêm khoảng một phần trăm kim loại. "
     "Lý do là quanh đáy, A gần như một parabol: lệch một khoảng x thì phần tốn thêm cỡ x bình phương. "
     "Lệch hai mươi phần trăm thì tốn thêm bốn phẩy bảy phần trăm, gấp khoảng bốn lần."),
    (167.1, "summary",
     "Tóm lại: dùng ràng buộc để đưa diện tích về một biến, A của r. Điểm tối ưu là nơi A phẩy bằng không, tiếp tuyến nằm ngang; "
     "A phẩy đổi dấu từ âm sang dương nên đó là cực tiểu, và lúc ấy h bằng hai r. "
     "Nếu nắp đắt gấp đôi thì h bằng bốn r, và đạo hàm cấp hai dương xác nhận đó là cực tiểu."),
    (181.7, "puzzle",
     "Đố bạn: một cái cốc hình trụ không có nắp, thể tích cố định. Tỉ số h chia r tốt nhất bằng bao nhiêu? Để lại đáp án nhé."),
]
