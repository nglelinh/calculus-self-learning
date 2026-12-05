"""Lời dẫn tiếng Việt cho reel partial_derivatives_slices.py (bài 10_03, video partial-derivatives-slices.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Đứng trên một ngọn đồi. Đi về phía đông, hay đi về phía bắc, độ dốc có giống nhau không?"),
    (10.0, "slice_x",
     "Xét mặt z bằng x bình cộng ba x y trừ y bình, và điểm P có toạ độ một, hai. "
     "Cắt mặt bằng mặt phẳng đứng y bằng hai. Vết cắt là một đường cong chỉ phụ thuộc x. "
     "Độ dốc của tiếp tuyến với đường cong này tại P là đạo hàm riêng theo x: hai x cộng ba y, tại đây bằng tám."),
    (22.3, "slice_y",
     "Bây giờ cắt bằng mặt phẳng đứng x bằng một. Vết cắt là đường cong chỉ phụ thuộc y. "
     "Độ dốc tiếp tuyến của nó tại P là đạo hàm riêng theo y: ba x trừ hai y, tại đây bằng trừ một. "
     "Cùng một điểm, đi theo hướng x thì dốc lên nhanh, đi theo hướng y thì hơi dốc xuống."),
    (36.1, "plane",
     "Hai tiếp tuyến cắt nhau tại P. Mặt phẳng duy nhất chứa cả hai chính là mặt phẳng tiếp xúc: z bằng ba cộng tám nhân x trừ một, trừ y trừ hai. "
     "Quanh P, mặt phẳng này áp sát mặt cong."),
    (58.4, "move",
     "Di chuyển điểm P trên mặt: hai lát cắt đổi chỗ, hai độ dốc thay đổi, và mặt phẳng tiếp xúc nghiêng theo."),
    (78.5, "flatten",
     "Trải lát cắt y bằng hai ra mặt phẳng: đó là đồ thị một biến z bằng f của x, hai. "
     "Nối P với một điểm lân cận bằng cát tuyến. Cho bước h nhỏ dần, cát tuyến quay về tiếp tuyến, và hệ số góc tiến tới tám."),
    (97.4, "flat_y",
     "Làm tương tự với lát cắt x bằng một: đồ thị z bằng một cộng ba y trừ y bình, tiếp tuyến tại y bằng hai hơi dốc xuống, hệ số góc trừ một."),
    (107.3, "approx",
     "Dùng mặt phẳng tiếp xúc để xấp xỉ giá trị gần P. Tại một phẩy một, hai phẩy một, mặt phẳng cho ba phẩy bảy, giá trị thật ba phẩy bảy ba. "
     "Càng gần P, sai số càng nhỏ so với khoảng cách: đây là xấp xỉ tuyến tính tốt nhất."),
    (124.9, "example2",
     "Ví dụ khác: f bằng e mũ x nhân sin y tại không, pi trên hai. Ở đó f bằng một, f x bằng một, f y bằng không. "
     "Mặt phẳng tiếp xúc là z bằng một cộng x: nằm ngang theo hướng y, chỉ nghiêng theo hướng x."),
    (137.5, "compare",
     "Hàm một biến chỉ có một hướng để đi, nên chỉ có một tiếp tuyến. Hàm hai biến có vô số hướng. "
     "Hai đạo hàm riêng là độ dốc theo hai hướng trục, và mặt phẳng tiếp xúc ghép chúng lại."),
    (151.7, "directions",
     "Đi theo một hướng bất kỳ, góc theta. Độ dốc bằng f x cos theta cộng f y sin theta, tức tám cos theta trừ sin theta. "
     "Quay một vòng: độ dốc lớn nhất là căn sáu mươi lăm, khoảng tám phẩy không sáu, theo hướng tám, trừ một. "
     "Hai đạo hàm riêng chỉ là hai trường hợp góc không và chín mươi độ."),
    (168.9, "summary",
     "Tóm lại: cố định y, độ dốc của lát cắt là f x. Cố định x, độ dốc của lát cắt là f y. "
     "Hai tiếp tuyến xác định mặt phẳng tiếp xúc z bằng f tại a b, cộng f x nhân x trừ a, cộng f y nhân y trừ b."),
    (183.2, "puzzle",
     "Đố bạn: f bằng x bình nhân y, tại điểm một, ba. Tính f x, f y và viết mặt phẳng tiếp xúc. Để lại đáp án nhé."),
]
