"""Lời dẫn tiếng Việt cho reel secant_to_tangent.py (bài 02_01, video secant-to-tangent.mp4, khoảng 2 phút 10 giây).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.2, "hook",
     "Một chiếc xe tăng tốc. Quãng đường là một phẩy năm tê bình, và đồng hồ chỉ tốc độ từng lúc. "
     "Lúc tê bằng hai, kim chỉ sáu mét một giây. Nhưng tốc độ tại đúng một thời điểm, nghĩa là gì?"),
    (16.2, "average",
     "Thứ ta đo được là quãng đường trong một khoảng thời gian, từ hai tới hai cộng hát. "
     "Với hát bằng hai, xe đi từ sáu tới hai mươi bốn mét, tốc độ trung bình là chín. Đó chính là độ dốc của cát tuyến."),
    (28.8, "shrink",
     "Thu nhỏ hát: một, rồi không phẩy năm, không phẩy một, không phẩy không một. "
     "Cát tuyến quay dần, và tốc độ trung bình tiến về sáu. Cát tuyến trở thành tiếp tuyến."),
    (59.7, "left",
     "Lấy hát âm, tức là nhìn về quá khứ. Tốc độ trung bình nhỏ hơn sáu một chút, nhưng cũng tiến tới sáu."),
    (81.5, "sync",
     "Giờ cho xe chạy lại. Tiếp tuyến trượt theo xe, và độ dốc của nó luôn khớp với số chỉ trên đồng hồ. "
     "Xe nhanh dần, nên tiếp tuyến dốc dần."),
    (111.3, "summary",
     "Tóm lại: tốc độ tức thời là giới hạn của tốc độ trung bình khi hát tiến về không. "
     "Đạo hàm là độ dốc tiếp tuyến, và cũng là số chỉ của đồng hồ tốc độ."),
    (122.3, "puzzle",
     "Đố bạn: tốc độ trung bình trên cả quãng từ không tới bốn giây bằng số chỉ đồng hồ vào lúc nào? Để lại đáp án nhé."),
]
