"""Lời dẫn tiếng Việt cho reel taylor_hugs_sine.py (bài 08_03, video taylor-hugs-sine.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Đây là đồ thị sin x, một làn sóng lặp mãi không dứt. Một đa thức, thứ chỉ gồm cộng và nhân, liệu có bắt chước được nó không?"),
    (7.8, "deg1",
     "Bắt đầu với bậc một: P một của x bằng x. Nó có cùng giá trị và cùng độ dốc với sin tại gốc. "
     "Dải vàng đánh dấu chỗ đa thức lệch dưới không phẩy không năm, mới chỉ tới khoảng không phẩy sáu tám."),
    (17.6, "hug",
     "Thêm trừ x mũ ba chia ba giai thừa: đường thẳng uốn cong theo sin. "
     "Thêm cộng x mũ năm chia năm giai thừa: ôm qua đỉnh sóng đầu tiên. Thêm số hạng bậc bảy: vùng khớp tới gần cộng trừ pi. "
     "Để ý: mỗi số hạng mới chỉ chỉnh phần ở xa, gần gốc thì gần như không đổi. "
     "Bậc càng cao, vùng khớp càng rộng, cứ thêm hai bậc là rộng thêm khoảng không phẩy bảy sáu. Bậc mười bảy đã ôm gần trọn hai chu kỳ."),
    (75.6, "probe",
     "Thử tại x bằng pi, nơi sin bằng không. Bậc một cho ba phẩy mười bốn, bậc ba cho trừ hai, "
     "rồi không phẩy năm hai, trừ không phẩy không bảy, và cứ thế dồn sát về không."),
    (93.9, "coeffs",
     "Các hệ số từ đâu ra? Đạo hàm của sin tại không lặp lại theo chu kỳ bốn: không, một, không, trừ một. "
     "Đa thức được chọn để mọi đạo hàm tại không đều khớp với sin, nên hệ số bậc en bằng đạo hàm cấp en tại không chia cho en giai thừa. "
     "Các bậc chẵn có hệ số bằng không, chỉ còn bậc lẻ với dấu đan xen."),
    (109.5, "error",
     "Sai bao nhiêu? Với P ba trên đoạn từ không đến hai, đường sai số thật luôn nằm dưới cận x mũ năm chia năm giai thừa. "
     "Tại x bằng hai, sai không phẩy hai bốn ba, cận là không phẩy hai sáu bảy. Tại x bằng một, sai chỉ không phẩy không không tám một bốn, sát với cận một phần một trăm hai mươi."),
    (123.7, "cosine",
     "Với cos x cũng làm y hệt: đạo hàm tại không là một, không, trừ một, không, nên chỉ còn các bậc chẵn: một trừ x bình chia hai giai thừa cộng x mũ bốn chia bốn giai thừa. "
     "Đạo hàm chuỗi sin từng số hạng sẽ ra đúng chuỗi cos, ví dụ đạo hàm của x mũ ba chia ba giai thừa là x bình chia hai giai thừa. "
     "Các đa thức chẵn cũng lần lượt ôm lấy cos."),
    (148.9, "factorial",
     "Ở xa thì sao? Tại x bằng mười, các số hạng mười mũ en chia en giai thừa lúc đầu phình to, lớn nhất khoảng hai nghìn bảy trăm năm mươi sáu ở en bằng chín và mười. "
     "Rồi giai thừa thắng: tới en bằng ba mươi chỉ còn không phẩy không không ba tám. Chuỗi vẫn hội tụ, chỉ là cần nhiều số hạng hơn."),
    (162.9, "summary",
     "Tóm lại: sin x bằng x trừ x mũ ba trên ba giai thừa cộng x mũ năm trên năm giai thừa, và cứ thế. "
     "Mỗi đa thức khớp với sin về giá trị và các đạo hàm tại không. Sai số bị chặn bởi x mũ en cộng hai chia en cộng hai giai thừa: "
     "giai thừa lớn nhanh hơn luỹ thừa, nên chuỗi hội tụ về sin với mọi x."),
    (177.0, "puzzle",
     "Đố bạn: tại x bằng hai pi, cần đa thức bậc nhỏ nhất là bao nhiêu để sai dưới không phẩy không một? Để lại đáp án nhé."),
]
