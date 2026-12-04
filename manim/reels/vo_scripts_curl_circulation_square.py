"""Lời dẫn tiếng Việt cho reel curl_circulation_square.py (bài 14_01, video curl-circulation-square.mp4, khoảng 3 phút 05 giây).

Đã ghép lời thuyết minh tiếng Việt (Gemini TTS, Algenib). File này giữ lời dẫn và mốc giây. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
Phỏng theo reel tham khảo "旋度 Curl" (Facebook, kênh B4 THÀNH NIÊN KÝ): curl là lưu thông
quanh một ô vuông nhỏ chia cho diện tích của ô.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Nhìn ba bánh xe cánh quạt này. Chúng đang quay giữa dòng chảy, trường F bằng trừ y, x. "
     "Vì sao chúng quay? Và làm sao đo được độ xoáy ở một điểm?"),
    (19.03, "loop",
     "Ta lấy một hình vuông nhỏ và cho một chấm sáng đi một vòng quanh biên, ngược chiều kim đồng hồ."),
    (35.13, "proj",
     "Trên mỗi đoạn nhỏ của đường đi, trường F có thể đẩy xuôi hoặc đẩy ngược hướng đi. "
     "Ta chỉ cộng phần của F nằm theo hướng đi, tức là F chấm d r. Tổng cả vòng gọi là lưu thông."),
    (47.03, "sides",
     "Chia vòng thành bốn cạnh. Cạnh đáy: đi sang phải, F cũng đẩy sang phải, góp một phần dương. "
     "Cạnh bên phải: đi lên, F đẩy lên. Cạnh trên: đi sang trái, F đẩy sang trái. Cạnh bên trái: đi xuống, F đẩy xuống. "
     "Cạnh nào cũng góp phần dương."),
    (67.63, "oppose",
     "Cộng bốn cạnh lại, ta được lưu thông quanh hình vuông. Ở đây lưu thông dương."),
    (73.17, "deriv",
     "Vì sao? Thành phần ngang P của trường đổi theo y, nên cạnh trên và cạnh dưới khác nhau. "
     "Thành phần dọc Q đổi theo x, nên hai cạnh trái phải khác nhau. "
     "Chênh lệch đó cho lưu thông xấp xỉ đạo hàm của Q theo x trừ đạo hàm của P theo y, nhân với diện tích ô."),
    (102.43, "shrink",
     "Giờ thu nhỏ hình vuông lại. Lưu thông giảm, diện tích cũng giảm, nhưng tỉ số lưu thông chia diện tích vẫn đứng yên ở hai."),
    (120.63, "shear",
     "Đổi sang dòng trượt F bằng y, không. Dòng chảy thẳng, nhưng bánh xe vẫn quay, và quay ngược chiều."),
    (129.33, "shear2",
     "Đi quanh hình vuông: cạnh trên bị đẩy ngược hướng đi, cạnh dưới cũng bị đẩy ngược. "
     "Hai cạnh trái phải không góp gì. Lưu thông âm, và tỉ số bằng trừ một."),
    (150.27, "summary",
     "Tóm lại: lưu thông quanh biên ô vuông cạnh h xấp xỉ Q x trừ P y, nhân h bình phương. "
     "Cho ô nhỏ dần, tỉ số lưu thông trên diện tích tiến tới curl F, bằng đạo hàm của Q theo x trừ đạo hàm của P theo y. "
     "Với trường xoáy, curl bằng hai. Với dòng trượt, curl bằng trừ một."),
    (173.63, "puzzle",
     "Đố bạn: với F bằng hai y, trừ x, tỉ số lưu thông trên diện tích của ô vuông nhỏ tiến tới số nào? Để lại đáp án nhé."),
]
