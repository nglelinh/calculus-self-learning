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
    (93.9, "summary",
     "Tóm lại: sin x bằng x trừ x mũ ba trên ba giai thừa cộng x mũ năm trên năm giai thừa, và cứ thế. "
     "Mỗi đa thức khớp với sin về giá trị và các đạo hàm tại không. Sai số bị chặn bởi x mũ en cộng hai chia en cộng hai giai thừa: "
     "giai thừa lớn nhanh hơn luỹ thừa, nên chuỗi hội tụ về sin với mọi x."),
    (108.0, "puzzle",
     "Đố bạn: tại x bằng hai pi, cần đa thức bậc nhỏ nhất là bao nhiêu để sai dưới không phẩy không một? Để lại đáp án nhé."),
]
