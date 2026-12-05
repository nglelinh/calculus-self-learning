"""Lời dẫn tiếng Việt cho reel saddle_point_hessian.py (bài 12_01, video saddle-point-hessian.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Gradient bằng không tại gốc. Đó là đỉnh, là đáy, hay một thứ khác? "
     "Mặt z bằng x bình trừ y bình: tại gốc cả hai đạo hàm riêng bằng không, mặt phẳng tiếp xúc nằm ngang."),
    (14.0, "slices",
     "Cắt theo trục x: z bằng x bình, cong lên, gốc là đáy. Cắt theo trục y: z bằng trừ y bình, cong xuống, gốc là đỉnh. "
     "Đáy theo hướng này, đỉnh theo hướng kia: đó là điểm yên ngựa, không phải cực trị."),
    (31.0, "hessian",
     "Gom các đạo hàm cấp hai lại thành ma trận Hessian. Ở đây H có hai trị riêng, hai và trừ hai, trái dấu: điểm yên ngựa."),
    (39.3, "direction",
     "Cắt theo một hướng u bất kỳ, góc theta. Độ cong của lát cắt là u chuyển vị H u, bằng hai cos hai theta. "
     "Ở bốn mươi lăm độ, độ cong bằng không: lát cắt là đường thẳng nằm trên mặt. Ở chín mươi độ, độ cong nhỏ nhất, trừ hai. "
     "Độ cong lớn nhất và nhỏ nhất chính là hai trị riêng."),
    (62.1, "three_kinds",
     "Đổi dấu hai trị riêng để so sánh ba trường hợp. Cùng dương: cái bát, cực tiểu. Cùng âm: cái mũ, cực đại. Trái dấu: yên ngựa."),
    (83.6, "xy",
     "Mặt z bằng x y là yên ngựa xoay bốn mươi lăm độ: hai lát cắt theo hai trục đều là đường thẳng. "
     "Theo đường chéo y bằng x thì cong lên, theo y bằng trừ x thì cong xuống. Hướng riêng của H chỉ đúng hai đường chéo này."),
    (101.7, "test",
     "Kiểm tra đạo hàm cấp hai: D bằng f x x nhân f y y trừ f x y bình, chính là tích hai trị riêng. "
     "D dương và f x x dương: cực tiểu. D dương và f x x âm: cực đại. D âm: yên ngựa. D bằng không: chưa kết luận được, "
     "ví dụ x mũ bốn cộng y mũ bốn là cực tiểu, còn x mũ bốn trừ y mũ bốn là yên ngựa, dù cả hai đều có D bằng không."),
    (118.1, "example",
     "Ví dụ: f bằng x lập phương trừ ba x cộng y bình. Gradient bằng không tại một, không và trừ một, không. "
     "Tại một, không: D bằng mười hai, f x x dương, là cực tiểu. Tại trừ một, không: D bằng trừ mười hai, là điểm yên ngựa."),
    (135.3, "ball",
     "Thả viên bi lăn theo hướng dốc nhất trên yên ngựa, bắt đầu gần trục x. Bi lăn về gần gốc, chậm dần, "
     "rồi chỉ cần lệch một chút là trượt mất theo hướng y: đây là cân bằng không bền. "
     "Lý do là x co lại theo e mũ trừ hai t, còn y phình ra theo e mũ hai t: hai trị riêng quyết định. "
     "Ngoài đời, đèo giữa hai ngọn núi là một điểm yên ngựa; trong học máy, gradient descent hay bị chậm lại gần những điểm như vậy."),
    (161.9, "summary",
     "Tóm lại: điểm tới hạn là nơi gradient bằng không. Độ cong theo hướng u là u chuyển vị H u. "
     "Hai trị riêng cùng dương là cực tiểu, cùng âm là cực đại, trái dấu là điểm yên ngựa."),
    (175.4, "puzzle",
     "Đố bạn: f bằng x lập phương cộng y lập phương trừ ba x y có hai điểm tới hạn, không không và một một. Điểm nào là yên ngựa? Để lại đáp án nhé."),
]
