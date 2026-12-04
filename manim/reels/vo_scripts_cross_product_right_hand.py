"""Lời dẫn tiếng Việt cho reel cross_product_right_hand.py (bài 09_01, video cross-product-right-hand.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Hai vectơ trong không gian. Tích có hướng của chúng là gì?"),
    (2.5, "vectors",
     "Lấy u bằng hai, không, không, và v bằng một, hai, không. Hai vectơ cùng nằm trong mặt phẳng x y."),
    (8.0, "parallelogram",
     "u và v dựng nên một hình bình hành. Diện tích của nó bằng độ dài u nhân độ dài v nhân sin của góc giữa chúng."),
    (13.5, "normal",
     "Tích có hướng u nhân có hướng v là một vectơ vuông góc với cả u và v. Độ dài của nó đúng bằng diện tích hình bình hành. "
     "Ở đây u nhân có hướng v bằng không, không, bốn, và diện tích bằng bốn. Xoay hình để thấy vectơ này dựng đứng lên khỏi mặt phẳng."),
    (25.2, "right_hand",
     "Hướng của vectơ theo quy tắc bàn tay phải: các ngón tay cuộn từ u sang v, ngón cái chỉ hướng của u nhân có hướng v."),
    (31.2, "swap_order",
     "Nếu đổi thứ tự, v nhân có hướng u bằng trừ u nhân có hướng v. Vectơ quay ngược xuống dưới."),
    (38.7, "angle",
     "Bây giờ xoay v để đổi góc giữa u và v. Khi góc bằng chín mươi độ, sin bằng một, diện tích lớn nhất: hai nhân căn năm, khoảng bốn phẩy bốn bảy. "
     "Khi v song song với u, sin bằng không, hình bình hành dẹt lại và tích có hướng bằng vectơ không."),
    (62.2, "summary",
     "Tóm lại: u nhân có hướng v là vectơ vuông góc với cả u và v, độ dài bằng diện tích hình bình hành, hướng theo quy tắc bàn tay phải. "
     "Đổi thứ tự thì đổi chiều. Hai vectơ song song cho tích có hướng bằng không."),
    (76.5, "puzzle",
     "Đố bạn: u bằng một, không, không, v bằng không, một, không. Tính u nhân có hướng v. Còn v nhân có hướng u? Hai vectơ này hướng về đâu? Để lại đáp án nhé."),
]
