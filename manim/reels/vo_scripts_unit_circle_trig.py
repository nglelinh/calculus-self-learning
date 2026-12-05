"""Lời dẫn tiếng Việt cho reel unit_circle_trig.py (bài 00_03, video unit-circle-trig.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.5, "hook",
     "Một điểm chạy đều trên đường tròn bán kính một. Nhìn bóng của nó thử xem, nó sẽ vẽ ra đường gì nhỉ?"),
    (8.0, "sin",
     "Mình theo dõi chiều cao của điểm. Chiều cao đó chính là sin của góc thê ta. "
     "Kéo ngang sang phải, ta được một làn sóng. Qua nửa vòng, điểm xuống dưới trục hoành, nên sin âm."),
    (25.6, "cos",
     "Giờ nhìn hoành độ của điểm, tức là bóng của nó trên trục ngang. Đó là cos thê ta. "
     "Đồ thị cos được vẽ dọc xuống dưới, cùng nhịp với sin."),
    (43.2, "period",
     "Đi hết một vòng, tức là hai pi, điểm quay về chỗ cũ, nên sin và cos lặp lại. "
     "Ở các góc pi trên hai, pi, ba pi trên hai, điểm nằm ngay trên trục, và sin, cos nhận giá trị không, một, hoặc trừ một."),
    (60.5, "pythagoras",
     "Hoành độ, tung độ và bán kính tạo thành một tam giác vuông có cạnh huyền bằng một. "
     "Vì vậy cos bình cộng sin bình luôn bằng một. Thanh màu đổi tỉ lệ, nhưng tổng chiều dài không bao giờ đổi."),
    (78.7, "shift",
     "Thử xoay đồ thị cos về cùng trục với sin. Rồi dời nó sang phải pi trên hai. Trùng khít! "
     "Cos chỉ là sin bị dời đi một phần tư vòng."),
    (92.7, "double",
     "Nếu điểm chạy nhanh gấp đôi thì sao? Ta được sin hai thê ta, làn sóng dày gấp đôi, lặp lại sau mỗi pi."),
    (111.0, "tan",
     "Còn tan thì sao? Kéo dài bán kính tới đường tiếp tuyến thẳng đứng tại x bằng một. "
     "Độ cao chỗ cắt chính là tan thê ta, bằng sin chia cos. Ở bốn mươi lăm độ, tan bằng một. "
     "Càng gần chín mươi độ, cos càng nhỏ, tan lớn vô hạn."),
    (124.2, "special",
     "Ba góc đặc biệt: ba mươi, bốn mươi lăm và sáu mươi độ. Toạ độ của điểm cho ngay cos và sin: "
     "sin ba mươi độ bằng một phần hai, sin bốn mươi lăm độ bằng căn hai trên hai, sin sáu mươi độ bằng căn ba trên hai."),
    (139.4, "amplitude",
     "Nhân sin với một số A thì sóng cao lên hoặc thấp xuống, nhưng chu kỳ vẫn là hai pi. "
     "Còn sin của thê ta trừ pi trên bốn thì cả làn sóng dời sang phải, gọi là đổi pha."),
    (152.5, "symmetry",
     "Góc âm thì điểm đối xứng qua trục hoành: sin đổi dấu, còn cos giữ nguyên. Sin là hàm lẻ, cos là hàm chẵn."),
    (162.6, "summary",
     "Tóm lại: điểm trên đường tròn là cos thê ta, sin thê ta; cos bình cộng sin bình bằng một; "
     "chu kỳ là hai pi; cos là sin dời đi pi trên hai; tan bằng sin chia cos; sin lẻ, cos chẵn."),
    (172.9, "puzzle",
     "Câu đố cho bạn: trong một vòng, ở những góc nào thì sin bằng cos? Nhìn chỗ hai đồ thị cắt nhau, rồi để lại đáp án nhé."),
]
