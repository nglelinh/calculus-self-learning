"""Lời dẫn tiếng Việt cho reel surface_and_level_curves.py (bài 10_01, video surface-and-level-curves.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Hàm hai biến z bằng f của x, y gán cho mỗi điểm trên mặt phẳng một độ cao. Vẽ hết lên, ta được một ngọn đồi có hai đỉnh."),
    (10.0, "slice",
     "Cắt ngọn đồi bằng một mặt phẳng nằm ngang z bằng c. Vết cắt là một đường mức: mọi điểm có cùng độ cao c. "
     "In nó xuống bản đồ bên dưới. Tăng c đều đặn: không phẩy hai, không phẩy bốn, không phẩy sáu. "
     "Lên trên một, chỉ còn đỉnh cao, và đường mức thu lại thành một vòng nhỏ quanh đỉnh."),
    (37.0, "topdown",
     "Giờ nâng camera lên thẳng đứng, nhìn từ trên xuống. Mặt cong hoá thành chính tấm bản đồ đường mức, giống bản đồ địa hình của dân leo núi."),
    (53.5, "hike",
     "Một người leo núi đi theo đường thẳng trên bản đồ. Chỗ các đường mức sít nhau, độ cao đổi rất nhanh: đó là sườn dốc đứng. "
     "Chỗ đường mức thưa ra là chỗ thoai thoải."),
    (70.1, "saddle",
     "Đổi sang hàm z bằng không phẩy tám cộng không phẩy ba nhân x bình trừ y bình: một cái yên ngựa. "
     "Đường mức giờ là các hyperbol, và mức không phẩy tám đi qua điểm yên ngựa thành hai đường thẳng cắt nhau."),
    (91.3, "cone",
     "Thử thêm vài mặt khác. Mặt nón z bằng không phẩy năm nhân căn x bình cộng y bình: đường mức là các đường tròn. "
     "Các vòng tròn cách đều nhau không phẩy năm, vì sườn nón dốc như nhau ở mọi nơi."),
    (108.0, "plane",
     "Mặt phẳng nghiêng: đường mức là các đường thẳng song song và cách đều. Mặt phẳng dốc y hệt nhau ở mọi điểm, theo cùng một hướng."),
    (126.6, "egg",
     "Khay trứng: z bằng không phẩy tám cộng không phẩy bốn lăm sin một phẩy bốn x nhân cos một phẩy bốn y. Nhiều đỉnh, nhiều hố, nhiều yên ngựa. "
     "Quanh đỉnh và hố là những vòng kín. Mức không phẩy tám là một lưới đường thẳng cắt nhau tại các điểm yên ngựa."),
    (145.3, "perp",
     "Đặt vài mũi tên chỉ hướng lên dốc nhất: mũi tên nào cũng vuông góc với đường mức đi qua điểm đó. "
     "Đi dọc đường mức thì độ cao không đổi, còn đi vuông góc với nó thì độ cao đổi nhanh nhất."),
    (158.9, "summary",
     "Tóm lại: đồ thị của f là một mặt trong không gian. Đường mức là tập các điểm x, y có f bằng c. "
     "Với các mức cách đều, đường sít nhau nghĩa là dốc. Đồi cho những vòng kín quanh đỉnh, yên ngựa cho các hyperbol, nón cho các vòng tròn cách đều, mặt phẳng cho các đường thẳng song song. Và hướng dốc nhất luôn vuông góc với đường mức."),
    (175.0, "puzzle",
     "Đố bạn: với f bằng x bình cộng y bình, các đường mức c bằng một, hai, ba, bốn có cách đều nhau trên bản đồ không? Để lại đáp án nhé."),
]
