"""Lời dẫn tiếng Việt cho reel jacobian_area_scaling.py (bài 13_03, video jacobian-area-scaling.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Đổi biến trong tích phân kép giống như uốn một tờ lưới u, v thành lưới x, y. Câu hỏi là: mỗi ô vuông nhỏ bị kéo giãn bao nhiêu?"),
    (3.0, "linear",
     "Bắt đầu với một phép tuyến tính A. Ô vuông vàng biến thành hình bình hành, và diện tích của nó thành một phẩy ba tám. "
     "Đó đúng là định thức của A. Với phép tuyến tính, mọi ô đều phóng đúng chừng ấy lần: định thức là hệ số phóng diện tích."),
    (20.3, "nonlinear",
     "Giờ đến một phép cong: u, v đi tới u bình trừ v bình, hai u v. Lần này mỗi chỗ phóng một kiểu: ô gần gốc gần như giữ nguyên, ô ở xa phình to. "
     "Nhưng nhìn gần, ô nhỏ nào cũng gần như một hình bình hành, và tỉ lệ phóng đúng bằng định thức Jacobi tại chỗ đó, ở đây là bốn nhân u bình cộng v bình."),
    (50.5, "gauss",
     "Với toạ độ cực, định thức Jacobi là r. Dùng nó để tính tích phân của e mũ trừ x bình trừ y bình trên cả mặt phẳng. "
     "Cắt thành các vành khăn: vành bán kính r có diện tích xấp xỉ hai pi r d r, độ cao e mũ trừ r bình. "
     "Cộng dồn từng vành, tổng tiến về đúng pi. Mà tích phân kép này lại bằng bình phương của tích phân e mũ trừ x bình. "
     "Vậy tích phân e mũ trừ x bình trên cả trục số bằng căn pi."),
    (81.1, "polar_grid",
     "Vì sao toạ độ cực có thêm thừa số r? Uốn lưới chữ nhật r, theta thành lưới cực. "
     "Ô ở xa tâm bị kéo dài: cung tròn dài r d theta, bề dày d r, nên diện tích là r d r d theta. Đó chính là định thức Jacobi bằng r."),
    (101.8, "example",
     "Ví dụ: tích phân của x bình cộng y bình trên hình tròn bán kính hai. Đổi sang cực, hàm là r bình, d A là r d r d theta, "
     "tích phân bằng hai pi nhân hai mũ bốn trên bốn, tức tám pi. Tương tự, thể tích nửa cầu bán kính hai là mười sáu pi trên ba."),
    (119.5, "negative",
     "Định thức có thể âm. Phép đổi chỗ u và v có định thức trừ một: ô bị lật mặt, chiều đi quanh ô bị đảo, nhưng diện tích giữ nguyên. "
     "Giữa chừng định thức bằng không, lưới dẹt thành một đường. Vì vậy công thức dùng trị tuyệt đối của định thức."),
    (135.4, "uv_sub",
     "Đổi biến khéo: u bằng x cộng y, v bằng y trừ x. Hình thoi trị tuyệt đối x cộng trị tuyệt đối y không quá một trở thành hình vuông. "
     "Định thức Jacobi bằng một nửa, nên d x d y bằng một nửa d u d v. "
     "Tích phân x cộng y bình phương trên hình thoi trở thành một nửa tích phân u bình trên hình vuông, bằng hai phần ba."),
    (156.3, "summary",
     "Tóm lại: d x d y bằng giá trị tuyệt đối định thức Jacobi nhân d u d v. Phép tuyến tính phóng mọi ô như nhau. "
     "Toạ độ cực cho d x d y bằng r d r d thê-ta, và từ đó ta có tích phân Gauss bằng căn pi."),
    (169.8, "puzzle",
     "Đố bạn: phép u, v đi tới hai u, ba v biến đường tròn đơn vị thành một elip. Diện tích elip đó là bao nhiêu? Để lại đáp án nhé."),
]
