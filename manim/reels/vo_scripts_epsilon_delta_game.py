"""Lời dẫn tiếng Việt cho reel epsilon_delta_game.py (bài 01_02, video epsilon-delta-game.mp4, khoảng 2 phút 10 giây).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.2, "hook",
     "Hai điểm chạy dọc đồ thị y bằng x bình, từ hai phía về x bằng hai. Giá trị tiến tới bốn. "
     "Nhưng tiến tới, nói cho chính xác, là gì?"),
    (10.1, "rules",
     "Mình chơi một trò chơi. Người thách chọn một sai số ép xi lon: một dải ngang quanh bốn. "
     "Mình đáp lại bằng đen ta: một dải dọc quanh hai. Đen ta rộng quá thì có điểm rơi ra khỏi dải. Thua."),
    (24.4, "round1",
     "Thu hẹp đen ta lại, đến khi cả đoạn cong nằm gọn trong dải. Với ép xi lon bằng một, "
     "đen ta khoảng không phẩy hai ba sáu là thắng."),
    (36.3, "round2",
     "Người thách siết ép xi lon còn một nửa. Mình phóng to khung hình, rồi tìm đen ta mới, nhỏ hơn."),
    (49.7, "round3",
     "Ép xi lon không phẩy hai. Vẫn tìm được đen ta. Để ý cột cuối: tỉ số ép xi lon chia đen ta."),
    (63.1, "round4",
     "Ép xi lon không phẩy không năm, phóng to hai mươi lần. Ta vẫn thắng."),
    (76.5, "linear",
     "Phóng đủ gần thì đồ thị gần như một đường thẳng, nên đen ta xấp xỉ ép xi lon chia bốn. "
     "Số bốn đó là độ dốc của x bình tại hai. Chương sau ta gọi nó là đạo hàm."),
    (86.5, "jump",
     "Giờ đổi sang một hàm nhảy lên một đơn vị tại x bằng hai. Với ép xi lon bằng không phẩy năm, "
     "đen ta nhỏ đến mấy thì nhánh bên phải vẫn nằm ngoài dải. Không đen ta nào thắng, nên hàm này không có giới hạn tại hai."),
    (111.8, "summary",
     "Tóm lại: giới hạn bằng L nghĩa là với mọi ép xi lon dương, luôn có đen ta dương, "
     "sao cho x cách a dưới đen ta thì f của x cách L dưới ép xi lon."),
    (122.3, "puzzle",
     "Đố bạn: với f của x bằng ba x cộng một tại a bằng một, nên chọn đen ta theo ép xi lon thế nào? Để lại đáp án nhé."),
]
