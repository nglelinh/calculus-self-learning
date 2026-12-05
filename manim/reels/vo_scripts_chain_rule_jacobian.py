"""Lời dẫn tiếng Việt cho reel chain_rule_jacobian.py (bài 11_01, video chain-rule-jacobian.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
Cảnh hook và one_param bắt đầu cùng lúc nên chỉ có một đoạn lời "hook".
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Quy tắc chuỗi: khi biến này phụ thuộc biến kia, đạo hàm truyền qua từng tầng thế nào? "
     "Cho một điểm chạy trên đường tròn, x bằng cos t, y bằng sin t, và độ cao z bằng x bình nhân y. "
     "Độ dốc của đồ thị z theo t luôn bằng f x nhân tốc độ của x, cộng f y nhân tốc độ của y. "
     "Giờ thay một điểm bằng cả một ô lưới nhỏ, đi qua hai phép biến đổi liên tiếp."),
    (28.6, "G",
     "Phép G đưa s, t thành s bình trừ t bình, và hai s t. Lưới vuông bị uốn cong, ô vàng được phóng diện tích khoảng ba phẩy hai lần."),
    (41.2, "F",
     "Tiếp theo, phép F tác động lên kết quả của G. Ô đã cong lại bị biến dạng thêm, lần này diện tích nhân khoảng không phẩy chín ba."),
    (53.8, "compose",
     "Đi thẳng từ s, t đến u, v là phép hợp F tròn G. Hệ số phóng diện tích là tích hai hệ số."),
    (59.6, "shrink",
     "Thu nhỏ ô vuông lại: các ảnh cong dần thành hình bình hành, tức ảnh của ánh xạ tuyến tính. "
     "Với ô vô cùng nhỏ, ma trận Jacobi của hợp bằng J F nhân J G. Đó là quy tắc chuỗi dạng ma trận."),
    (72.6, "numeric",
     "Kiểm tra bằng số: đo diện tích ảnh của ô cạnh h qua F tròn G, chia cho h bình. "
     "h càng nhỏ, tỉ số càng tiến về ba phẩy hai nhân không phẩy chín ba, khoảng hai phẩy chín sáu."),
    (92.3, "paths",
     "Vì sao lại là nhân ma trận? Vẽ sơ đồ phụ thuộc: s, t dẫn tới x, y, rồi tới z. "
     "Mỗi đường đi cho tích các đạo hàm trên cạnh, cộng mọi đường đi lại. Đó chính là phép nhân hàng với cột."),
    (107.2, "matrices",
     "Viết rõ hai ma trận Jacobi tại điểm đang xét, rồi nhân chúng. "
     "Định thức của tích bằng tích các định thức: các hệ số phóng diện tích nhân với nhau."),
    (125.7, "polar",
     "Ví dụ trong bài: toạ độ cực. Ma trận Jacobi có định thức bằng r. "
     "z r bằng f x cos theta cộng f y sin theta. Với f bằng x bình cộng y bình, z r bằng hai r, z theta bằng không, đúng vì z bằng r bình."),
    (144.8, "order",
     "Thứ tự nhân rất quan trọng. J F nhân J G khác J G nhân J F: hai đường chéo đổi chỗ cho nhau. Nhưng định thức vẫn bằng nhau."),
    (155.3, "growth",
     "Ứng dụng kinh tế: sản lượng Y bằng A nhân K mũ không phẩy ba nhân L mũ không phẩy bảy. "
     "Quy tắc chuỗi theo thời gian cho tốc độ tăng trưởng: A tăng một phần trăm, vốn tăng bốn phần trăm, lao động tăng một phần trăm, thì sản lượng tăng khoảng hai phẩy chín phần trăm mỗi năm."),
    (168.7, "summary",
     "Tóm lại: ma trận Jacobi là ánh xạ tuyến tính xấp xỉ tốt nhất một phép biến đổi gần một điểm. "
     "Định thức của nó là hệ số phóng diện tích. Hai phép liên tiếp thì hệ số nhân với nhau, và Jacobi của hợp bằng tích các Jacobi."),
    (183.0, "puzzle",
     "Đố bạn: G phóng diện tích ba lần, F phóng hai lần. Hợp F tròn G phóng bao nhiêu lần? Còn G tròn F thì sao? Để lại đáp án nhé."),
]
