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
    (111.3, "algebra",
     "Ta có thể tính đúng bằng đại số, không cần thử từng hát. Một phẩy năm nhân hai cộng hát bình, trừ sáu, chia hát, rút gọn thành sáu cộng một phẩy năm hát. "
     "Cho hát về không: sáu mét một giây. Tổng quát, đạo hàm của một phẩy năm tê bình là ba tê."),
    (123.5, "brake",
     "Giờ một xe đang phanh: quãng đường mười hai tê trừ một phẩy năm tê bình. Lúc đầu mười hai mét một giây, rồi chậm dần, và dừng hẳn lúc tê bằng bốn. "
     "Tiếp tuyến thoải dần, kim đồng hồ tụt dần theo mười hai trừ ba tê. Lúc tê bằng bốn, tiếp tuyến nằm ngang, vận tốc bằng không."),
    (141.0, "corner",
     "Một xe lùi về mốc sáu mét rồi lập tức chạy tiến: vị trí là sáu cộng sáu nhân trị tuyệt đối tê trừ hai, đồ thị có một góc nhọn. "
     "Cát tuyến phía phải luôn có độ dốc cộng sáu, phía trái luôn là trừ sáu. Hai phía không gặp nhau, nên không có tiếp tuyến, không có đạo hàm tại tê bằng hai."),
    (161.3, "table",
     "Làm bằng số cho chắc. Với s bằng một phẩy năm t bình tại t bằng hai, tốc độ trung bình là sáu cộng một phẩy năm h: "
     "h bằng một cho bảy phẩy năm, h bằng không phẩy không không một cho sáu phẩy không không một năm, còn h âm thì hơi dưới sáu. "
     "Mẹo nhỏ: lấy khoảng đối xứng hai bên t bằng hai thì ra đúng sáu với mọi h, vì s là hàm bậc hai."),
    (172.7, "summary",
     "Tóm lại: tốc độ tức thời là giới hạn của tốc độ trung bình khi hát tiến về không. "
     "Đạo hàm là độ dốc tiếp tuyến, và cũng là số chỉ của đồng hồ tốc độ. Ở góc nhọn, hai phía cho hai giới hạn khác nhau, nên không có đạo hàm."),
    (183.7, "puzzle",
     "Đố bạn: tốc độ trung bình trên cả quãng từ không tới bốn giây bằng số chỉ đồng hồ vào lúc nào? Để lại đáp án nhé."),
]
