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
    (97.7, "trap",
     "Thay vì hình chữ nhật, nối các điểm trên đồ thị bằng đoạn thẳng, ta được các hình thang. Tổng hình thang đúng bằng trung bình của tổng trái và tổng phải. "
     "Sai số của nó là cộng bốn chia ba en bình, còn tổng giữa sai trừ hai chia ba en bình: gấp đôi và ngược dấu. "
     "Trộn hai lần tổng giữa với một lần hình thang rồi chia ba thì hai sai số triệt tiêu: đó là quy tắc Simpson, và với x bình nó cho đúng tám phần ba."),
    (118.3, "algebra",
     "Ta có thể tính đúng giới hạn. Tổng phải với en hình có chiều cao hai k chia en bình phương, bề rộng hai chia en. "
     "Dùng công thức tổng các bình phương, ta được bốn phần ba nhân một cộng một chia en, nhân hai cộng một chia en. Cho en ra vô cùng: bốn phần ba nhân hai, bằng tám phần ba. "
     "Thử en bằng bốn: ra ba phẩy bảy lăm, đúng tổng phải lúc đầu."),
    (136.1, "signed",
     "Nếu đồ thị đi xuống dưới trục thì sao? Với f bằng x bình trừ một, các hình dưới trục có chiều cao âm và bị trừ đi. "
     "Tích phân là diện tích có dấu: phần trên trục trừ phần dưới trục, ở đây bằng hai phần ba."),
    (149.0, "tags",
     "Cuối cùng, chiều cao có thể lấy tại bất kỳ điểm nào trong mỗi khoảng, kể cả chọn ngẫu nhiên. "
     "Cách chọn nào cũng bị kẹp giữa tổng trái và tổng phải, nên cũng hội tụ về tám phần ba."),
    (165.7, "summary",
     "Tóm lại: tổng Riemann cộng các chiều cao nhân bề rộng. Tổng trái, tổng phải kẹp diện tích, "
     "khe hở về không, và diện tích chính là tích phân từ không tới hai của x bình, bằng tám phần ba."),
    (179.2, "puzzle",
     "Đố bạn: cần en bằng bao nhiêu để tổng trái sai dưới một phần nghìn? Để lại đáp án nhé."),
]
