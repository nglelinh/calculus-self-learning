"""Lời dẫn tiếng Việt cho reel unit_circle_trig.py (bài 00_03, video unit-circle-trig.mp4, khoảng 2 phút 9 giây).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.5, "hook",
     "Một điểm chạy đều trên đường tròn bán kính một. Nhìn bóng của nó thử xem, nó sẽ vẽ ra đường gì nhỉ?"),
    (8.1, "sin",
     "Mình theo dõi chiều cao của điểm. Chiều cao đó chính là sin của góc thê ta. "
     "Kéo ngang sang phải, ta được một làn sóng. Qua nửa vòng, điểm xuống dưới trục hoành, nên sin âm."),
    (25.7, "cos",
     "Giờ nhìn hoành độ của điểm, tức là bóng của nó trên trục ngang. Đó là cos thê ta. "
     "Đồ thị cos được vẽ dọc xuống dưới, cùng nhịp với sin."),
    (43.4, "period",
     "Đi hết một vòng, tức là hai pi, điểm quay về chỗ cũ, nên sin và cos lặp lại. "
     "Ở các góc pi trên hai, pi, ba pi trên hai, điểm nằm ngay trên trục, và sin, cos nhận giá trị không, một, hoặc trừ một."),
    (60.7, "pythagoras",
     "Hoành độ, tung độ và bán kính tạo thành một tam giác vuông có cạnh huyền bằng một. "
     "Vì vậy cos bình cộng sin bình luôn bằng một. Thanh màu đổi tỉ lệ, nhưng tổng chiều dài không bao giờ đổi."),
    (79.0, "shift",
     "Thử xoay đồ thị cos về cùng trục với sin. Rồi dời nó sang phải pi trên hai. Trùng khít! "
     "Cos chỉ là sin bị dời đi một phần tư vòng."),
    (93.1, "double",
     "Nếu điểm chạy nhanh gấp đôi thì sao? Ta được sin hai thê ta, làn sóng dày gấp đôi, lặp lại sau mỗi pi."),
    (111.5, "summary",
     "Tóm lại: điểm trên đường tròn là cos thê ta, sin thê ta; cos bình cộng sin bình bằng một; "
     "chu kỳ là hai pi; và cos là sin dời đi pi trên hai."),
    (121.6, "puzzle",
     "Câu đố cho bạn: trong một vòng, ở những góc nào thì sin bằng cos? Nhìn chỗ hai đồ thị cắt nhau, rồi để lại đáp án nhé."),
]
