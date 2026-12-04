"""Lời dẫn tiếng Việt cho reel why_sin_prime_is_cos.py (bài 02_02, video why-sin-prime-is-cos.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Một điểm chạy đều trên đường tròn bán kính một. Góc tăng một radian mỗi giây."),
    (5.5, "height",
     "Chiều cao của điểm là sin t. Chiếu chiều cao sang bên phải và vẽ theo thời gian, ta được đồ thị sin quen thuộc."),
    (21.6, "velocity",
     "Vận tốc của điểm là một mũi tên tiếp tuyến với đường tròn, vuông góc với bán kính. "
     "Bán kính bằng một, góc tăng một radian mỗi giây, nên mỗi giây điểm đi được cung dài một: tốc độ bằng một."),
    (35.9, "vertical",
     "Tách vận tốc thành hai phần, ngang và dọc. Phần dọc chính là tốc độ đi lên hay đi xuống. "
     "Mũi tên vận tốc lệch khỏi phương thẳng đứng đúng một góc t, nên phần dọc dài cos t."),
    (48.0, "trace",
     "Vẽ chiều dài phần dọc theo thời gian, dương khi đi lên, âm khi đi xuống. "
     "Đường tiếp tuyến màu hồng trên đồ thị sin có độ dốc đúng bằng phần dọc này. "
     "Và đường vừa vẽ ra chính là đồ thị cos t. Vậy đạo hàm của sin t là cos t."),
    (73.0, "horizontal",
     "Còn phần ngang thì sao? Hoành độ của điểm là cos t, và phần ngang của vận tốc là trừ sin t. "
     "Ở nửa trên đường tròn, điểm chạy sang trái nên phần ngang âm. Vậy đạo hàm của cos t là trừ sin t."),
    (92.3, "summary",
     "Tóm lại: vị trí là cos t, sin t; vận tốc là trừ sin t, cos t, vuông góc bán kính và dài một. Từ đó đạo hàm của sin là cos, đạo hàm của cos là trừ sin, với t đo bằng radian."),
    (106.9, "puzzle",
     "Đố bạn: nếu điểm chạy nhanh gấp đôi, góc là hai t. Đạo hàm của sin hai t bằng gì? Để lại đáp án nhé."),
]
