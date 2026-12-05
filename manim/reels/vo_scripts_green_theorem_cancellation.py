"""Lời dẫn tiếng Việt cho reel green_theorem_cancellation.py (bài 14_05, video green-theorem-cancellation.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Tích phân đường quanh biên của một miền và tích phân kép bên trong miền liên hệ với nhau thế nào? "
     "Đây là trường F bằng trừ y, x, xoáy ngược chiều kim đồng hồ. Ta đo độ xoáy bằng lưu số quanh một vòng kín."),
    (5.7, "one_cell",
     "Xét một ô vuông cạnh một. Đi quanh ô ngược chiều kim đồng hồ, thuận theo dòng xoáy, lưu số bằng hai."),
    (13.2, "two_cells",
     "Đặt thêm một ô bên cạnh. Cạnh chung được đi hai lần: ô bên trái đi lên, ô bên phải đi xuống. "
     "Hai chiều ngược nhau triệt tiêu, nên cạnh chung biến mất. Chỉ còn biên ngoài của hình chữ nhật. "
     "Tổng lưu số của hai ô bằng bốn, đúng bằng lưu số quanh biên ngoài."),
    (31.3, "grid",
     "Bây giờ chia miền thành lưới các ô nhỏ. Mỗi ô đóng góp lưu số hai. Lưới càng mịn, các cạnh trong vẫn triệt tiêu từng đôi một."),
    (49.9, "cancel",
     "Xoá các cạnh trong: chỉ còn vòng ngoài. Tổng lưu số của ba mươi sáu ô là hai nhân ba mươi sáu, bằng bảy mươi hai, "
     "đúng bằng lưu số quanh biên ngoài. Đó là định lý Green: tích phân đường quanh C của P dx cộng Q dy bằng tích phân kép trên D của Q theo x trừ P theo y."),
    (62.3, "circle",
     "Còn nếu miền có biên cong? Ta dùng lưới bậc thang xấp xỉ hình tròn. Các cạnh trong lại triệt tiêu, chỉ còn biên bậc thang bám theo đường tròn. "
     "Tổng lưu số xấp xỉ hai pi r bình."),
    (76.8, "walk",
     "Kiểm tra trực tiếp: đi quanh đường tròn bán kính hai, cộng dồn F chấm d r dọc đường. "
     "Kết quả là tám pi, khoảng hai mươi lăm phẩy một ba, đúng bằng hai lần diện tích hình tròn. "
     "Một bánh xe nhỏ đặt ở đâu cũng quay đều, vì độ xoáy bằng hai ở mọi nơi."),
    (91.5, "area",
     "Green cho cả công thức diện tích: chọn P bằng trừ y trên hai, Q bằng x trên hai, thì độ xoáy bằng một. "
     "Diện tích bằng một nửa tích phân đường của x d y trừ y d x. Đi quanh elip bán trục ba và hai, ta được pi a b, tức sáu pi. "
     "Đó là nguyên lý của máy đo diện tích: chỉ cần đi một vòng quanh biên."),
    (106.7, "gradient",
     "Với trường không xoáy F bằng x, y, độ xoáy bằng không. Đi quanh hình vuông, tổng cộng dồn lúc tăng lúc giảm, "
     "nhưng về lại điểm xuất phát thì đúng bằng không, khớp với tích phân kép của không."),
    (121.6, "hole",
     "Cẩn thận với lỗ: trường trừ y, x chia x bình cộng y bình có độ xoáy bằng không ở mọi nơi trừ gốc, nơi trường không xác định. "
     "Vòng không chứa gốc cho không, nhưng vòng quanh gốc cho hai pi. Định lý Green chỉ đúng khi trường trơn trên cả miền bên trong."),
    (138.0, "flux",
     "Green còn có dạng thông lượng: lượng chảy ra qua biên bằng tích phân kép của div F. "
     "Với F bằng x, y, div F bằng hai, thông lượng ra khỏi đường tròn bán kính hai là tám pi. "
     "Cùng một ý tưởng: thông lượng của các ô nhỏ qua cạnh chung cũng triệt tiêu, chỉ còn biên ngoài."),
    (155.0, "summary",
     "Tóm lại: chia miền D thành nhiều ô nhỏ. Mỗi ô có lưu số xấp xỉ Q theo x trừ P theo y, nhân diện tích ô. "
     "Cạnh chung của hai ô kề nhau được đi ngược chiều nên triệt tiêu, chỉ còn biên ngoài C. "
     "Vì thế tích phân đường quanh C bằng tích phân kép trên D."),
    (170.7, "puzzle",
     "Đố bạn: với lưới ba nhân ba ô, mỗi ô lưu số hai, có bao nhiêu cạnh trong bị triệt tiêu? Lưu số quanh biên ngoài bằng bao nhiêu? Để lại đáp án nhé."),
]
