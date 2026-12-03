"""Lời dẫn tiếng Việt cho reel field_flow_div_curl.py (bài 14_01, video field-flow-div-curl.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Một trường vectơ gắn cho mỗi điểm một mũi tên vận tốc, như dòng nước. Thả những hạt bụi vào, chúng trôi theo mũi tên."),
    (2.5, "rot",
     "Trường xoáy F bằng trừ y, x. Ta đặt hai dụng cụ đo: một bánh xe nhỏ màu vàng đo độ xoáy, và một vòng chất lỏng màu tím đo độ giãn. "
     "Bánh xe quay đều: curl bằng hai. Vòng tím xoay theo dòng nước nhưng không to ra: div bằng không. "
     "Các hạt chạy vòng tròn quanh gốc, và vòng tím giữ đúng diện tích ban đầu."),
    (32.5, "src",
     "Trường nguồn F bằng không phẩy sáu nhân x, y: mọi hạt chạy ra xa gốc. "
     "Vòng tím phình to theo e mũ một phẩy hai t: div bằng một phẩy hai. Bánh xe đứng yên: curl bằng không. "
     "Không có xoáy, các hạt chạy thẳng theo những tia xuất phát từ gốc."),
    (54.5, "shear",
     "Trường trượt F bằng y, không: dòng chảy thẳng, nhưng tầng trên nhanh hơn tầng dưới. "
     "Bất ngờ: dòng thẳng mà bánh xe vẫn quay, curl bằng trừ một. Vòng tím bị kéo méo, nhưng diện tích giữ nguyên. "
     "Bánh xe quay vì nước phía trên đẩy mạnh hơn phía dưới, và curl đo chính chênh lệch đó."),
    (82.5, "summary",
     "Tóm lại: với F bằng P, Q, div F bằng đạo hàm riêng của P theo x cộng của Q theo y, là tốc độ giãn diện tích. "
     "Curl F bằng đạo hàm của Q theo x trừ đạo hàm của P theo y, bằng hai lần tốc độ quay."),
    (98.5, "puzzle",
     "Đố bạn: với F bằng x trừ y, x cộng y, vòng chất lỏng giãn hay co, và bánh xe quay chiều nào? Để lại đáp án nhé."),
]
