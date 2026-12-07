"""Lời dẫn tiếng Việt cho reel monotone_extrema_probe.py (bài 03_01, video monotone-extrema-probe.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Đồ thị này đi lên, rồi đi xuống, rồi lại đi lên. Làm sao biết chỗ nào đang lên, chỗ nào đang xuống, mà không cần nhìn hình?"),
    (6.8, "slope",
     "Hãy cho một điểm chạy dọc theo đồ thị và vẽ tiếp tuyến tại điểm đó. Tiếp tuyến dốc lên thì tô màu xanh, dốc xuống thì tô màu hồng. "
     "Độ dốc của tiếp tuyến chính là đạo hàm."),
    (19.6, "sign",
     "Vẽ giá trị đạo hàm ở bảng dưới. Khi đạo hàm dương, đồ thị phía trên đang tăng. Khi đạo hàm âm, đồ thị đang giảm. "
     "Dấu của đạo hàm cho biết hướng đi của hàm số."),
    (27.4, "critical",
     "Chỗ đổi hướng phải có tiếp tuyến nằm ngang, tức đạo hàm bằng không. Với x³ − 3x, đạo hàm là 3x² − 3, bằng không tại x = −1 và x = 1. "
     "Bảng dấu của đạo hàm là cộng, trừ, cộng: tăng, giảm, tăng."),
    (35.5, "test",
     "Quanh x = −1, đạo hàm đổi từ dương sang âm: đồ thị lên rồi xuống, đó là đỉnh, cực đại địa phương, giá trị hai. "
     "Quanh x = 1, đạo hàm đổi từ âm sang dương: đáy thung lũng, cực tiểu địa phương, giá trị trừ hai."),
    (50.8, "fermat",
     "Vì sao đỉnh buộc phải có đạo hàm bằng không? Kẻ cát tuyến từ đỉnh sang hai phía rồi thu hẹp khoảng cách h. "
     "Bên trái cát tuyến dốc lên, bên phải dốc xuống, và cả hai cùng dần về đạo hàm tại đỉnh. Một số vừa không âm vừa không dương chỉ có thể bằng không."),
    (68.9, "cubic",
     "Cẩn thận: đạo hàm bằng không chưa chắc là cực trị. Với x³, đạo hàm tại không bằng không, nhưng đồ thị vẫn đi lên. "
     "Đạo hàm không đổi dấu, nên không có cực trị: tiếp tuyến nằm ngang mà đồ thị cứ đi lên."),
    (83.4, "corner",
     "Ngược lại, nơi không có đạo hàm cũng có thể là cực trị. Giá trị tuyệt đối của x nhọn xuống tại không: hai phía có độ dốc trừ một và cộng một, "
     "nên đạo hàm không tồn tại, nhưng dấu đổi từ âm sang dương, đó là cực tiểu. Điểm tới hạn gồm cả hai loại."),
    (97.7, "global",
     "Cực đại địa phương chưa chắc là lớn nhất. Trên cả trục số, x³ − 3x tăng mãi nên không có giá trị lớn nhất, và giảm mãi nên không có giá trị nhỏ nhất."),
    (113.7, "closed",
     "Trên một đoạn đóng, ta xét thêm hai đầu mút. Với đoạn từ −2 đến 3, so bốn giá trị: −2, 2, −2 và 18. "
     "Quét một đường ngang từ trên xuống, lần đầu chạm đồ thị là giá trị lớn nhất, 18 tại đầu mút. Quét từ dưới lên, giá trị nhỏ nhất là −2, đạt ở hai nơi."),
    (137.7, "ball",
     "Ví dụ đời thường: ném bóng lên, độ cao 20t − 5t². Đạo hàm là vận tốc, 20 − 10t. Tại t = 2 giây vận tốc bằng không, bóng dừng ở đỉnh, cao 20 mét. "
     "Vận tốc đổi từ dương sang âm: độ cao cực đại."),
    (155.8, "summary",
     "Tóm lại: đạo hàm dương thì hàm tăng, âm thì giảm. Điểm tới hạn là nơi đạo hàm bằng không hoặc không tồn tại. "
     "Đạo hàm đổi dấu cộng sang trừ là cực đại, trừ sang cộng là cực tiểu. Đạo hàm bằng không mà không đổi dấu thì không có cực trị. "
     "Trên đoạn đóng, so giá trị ở điểm tới hạn và hai đầu mút."),
    (170.8, "puzzle",
     "Câu đố: f(x) = x⁴ − 2x². Tìm các điểm tới hạn và các khoảng mà f tăng, giảm."),
]
