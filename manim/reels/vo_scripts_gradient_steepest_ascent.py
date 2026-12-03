"""Lời dẫn tiếng Việt cho reel gradient_steepest_ascent.py (bài 11_02, video gradient-steepest-ascent.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Một quả bóng đứng trên sườn đồi. Phía dưới là bản đồ đường mức của chính ngọn đồi đó. Hỏi: đi hướng nào thì lên cao nhanh nhất?"),
    (8.5, "direction",
     "Chọn một hướng u, mũi tên xanh. Độ dốc khi đi theo hướng đó gọi là đạo hàm theo hướng, D u f. "
     "Xoay mũi tên một vòng và xem thước bên phải: có hướng thì lên, có hướng thì xuống, và dọc theo đường mức thì bằng không."),
    (27.6, "gradient",
     "Hướng dốc nhất có tên riêng: gradient, nabla f, gồm hai đạo hàm riêng f x và f y. Độ dốc lớn nhất chính là độ dài của nó. "
     "Lệch khỏi gradient một góc an-pha thì độ dốc giảm theo cos an-pha: D u f bằng nabla f chấm u. "
     "Lệch đúng chín mươi độ là đi dọc đường mức, không lên không xuống. Vậy gradient luôn vuông góc với đường mức."),
    (44.7, "field",
     "Vẽ gradient ở khắp nơi: mũi tên nào cũng cắt vuông góc đường mức và chỉ về phía cao."),
    (55.3, "climb",
     "Giờ thả bóng đi theo gradient từng bước nhỏ. Nó leo dốc nhanh nhất và tới đỉnh cao. Tại đỉnh, gradient bằng không: không còn hướng nào đi lên."),
    (73.2, "local",
     "Nhưng thả từ chỗ khác thì sao? Bóng leo lên đỉnh thấp rồi dừng lại, vì gradient chỉ nhìn thấy độ dốc ngay dưới chân. "
     "Đỉnh thấp cũng có gradient bằng không: đó là một cực đại địa phương."),
    (85.9, "summary",
     "Tóm lại: gradient là vectơ các đạo hàm riêng. Đạo hàm theo hướng bằng gradient chấm u, bằng độ dài gradient nhân cos an-pha. "
     "Lớn nhất khi u cùng hướng gradient. Gradient vuông góc đường mức, và bằng không tại đỉnh."),
    (102.0, "puzzle",
     "Đố bạn: hàm x bình cộng y bình, tại điểm một, hai, tăng nhanh nhất theo hướng nào, với tốc độ bao nhiêu? Để lại đáp án nhé."),
]
