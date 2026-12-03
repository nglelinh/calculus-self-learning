"""Lời dẫn tiếng Việt cho reel riemann_sums.py (bài 04_01, video riemann-sums.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.2, "hook",
     "Đây là parabol y bằng x bình, từ không tới hai. Phần tô vàng bên dưới có diện tích bao nhiêu?"),
    (10.7, "left4",
     "Thử xấp xỉ bằng bốn hình chữ nhật, chiều cao lấy ở mép trái. Tổng là một phẩy bảy lăm. "
     "Hơi thiếu, vì đồ thị đi lên, nên mép trái luôn thấp hơn."),
    (22.1, "refine",
     "Chia đôi mỗi hình chữ nhật: tám, mười sáu, ba mươi hai. Phần thiếu nhỏ dần. Biểu đồ bên dưới ghi lại từng tổng."),
    (39.1, "right",
     "Lấy mép phải thì ngược lại, bị dư. Diện tích thật bị kẹp ở giữa hai tổng. "
     "Khe hở giữa chúng đúng bằng tám chia en, nên khi en lớn, hai tổng dính vào nhau, ở tám phần ba."),
    (71.4, "mid",
     "Còn nếu lấy chiều cao ở điểm giữa? Phần dư và phần thiếu gần như bù trừ. "
     "Sai số giảm như một chia en bình, nhanh hơn hẳn: en bằng sáu mươi tư đã chỉ sai một phần mười nghìn."),
    (97.7, "summary",
     "Tóm lại: tổng Riemann cộng các chiều cao nhân bề rộng. Tổng trái, tổng phải kẹp diện tích, "
     "khe hở về không, và diện tích chính là tích phân từ không tới hai của x bình, bằng tám phần ba."),
    (112.0, "puzzle",
     "Đố bạn: cần en bằng bao nhiêu để tổng trái sai dưới một phần nghìn? Để lại đáp án nhé."),
]
