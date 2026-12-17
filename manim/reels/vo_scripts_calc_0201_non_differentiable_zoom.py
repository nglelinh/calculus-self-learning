"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0201_non_differentiable_zoom.py:
Phóng to vô hạn: Khi nào hàm liên tục nhưng không khả vi?

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Một đồ thị vẽ liền một nét không nhấc bút, nghĩa là hàm số liên tục. Nhưng liệu mọi điểm trên đường cong liền nét đó đều có tiếp tuyến duy nhất hay không? Câu trả lời là không, và cách thấy rõ nhất chính là dùng kính lúp phóng to vô hạn.",
        "Một đồ thị vẽ liền một nét là hàm liên tục. Nhưng liệu mọi điểm trên đường cong đều có tiếp tuyến duy nhất? Cách thấy rõ nhất là dùng kính lúp phóng to vô hạn.",
    ),
    (
        "s02_smooth_parabola",
        "Trước hết, hãy xem một hàm khả vi mẫu mực: đường parabol y bằng ích bình tại điểm ích bằng một. Ban đầu đường cong uốn lượn rõ rệt. Nhưng khi ta phóng to dần lên năm lần, hai mươi lần, rồi một trăm lần, đoạn cong ngay quanh điểm đó duỗi phẳng ra gần như trùng khít với đường tiếp tuyến có hệ số góc bằng hai.",
        "Với hàm khả vi y = x² tại x = 1: khi phóng to ×5, ×20, rồi ×100, đoạn cong quanh điểm đó duỗi phẳng gần như trùng khít với tiếp tuyến có hệ số góc 2.",
    ),
    (
        "s03_local_linearity",
        "Đó chính là bản chất hình học của tính khả vi: tính tuyến tính cục bộ. Khả vi tại một điểm nghĩa là khi phóng to đủ mạnh, đồ thị trông hệt như một đường thẳng duy nhất không thẳng đứng.",
        "Bản chất hình học của tính khả vi là tính tuyến tính cục bộ: phóng to đủ mạnh, đồ thị trông hệt như một đường thẳng duy nhất không thẳng đứng.",
    ),
    (
        "s04_corner_intro",
        "Bây giờ, hãy thử trường hợp hỏng đầu tiên: hàm giá trị tuyệt đối y bằng trị tuyệt đối của ích tại gốc tọa độ. Đường vẽ hoàn toàn liền nét, không hề đứt gãy, nên hàm liên tục tại không.",
        "Trường hợp hỏng thứ nhất: y = |x| tại x = 0. Đồ thị hoàn toàn liền nét nên hàm liên tục tại 0.",
    ),
    (
        "s05_corner_zoom",
        "Nhưng hãy bật kính lúp phóng to năm lần, hai mươi lần, rồi một trăm lần tại gốc tọa độ. Chữ vê nhọn hoắt ấy không hề duỗi thẳng ra một chút nào! Nhánh bên trái luôn có độ dốc âm một, còn nhánh bên phải luôn giữ độ dốc dương một.",
        "Phóng to ×5, ×20, ×100 tại x = 0: chữ V không hề duỗi thẳng! Nhánh trái luôn có độ dốc −1, còn nhánh phải luôn có độ dốc +1.",
    ),
    (
        "s06_corner_verdict",
        "Đạo hàm trái bằng âm một, đạo hàm phải bằng dương một. Hai giới hạn một phía không khớp nhau, nên tại điểm gãy góc này, hàm liên tục nhưng không khả vi.",
        "Đạo hàm trái f'₋(0) = −1 khác đạo hàm phải f'₊(0) = +1. Tại điểm gãy góc, hàm liên tục nhưng không khả vi.",
    ),
    (
        "s07_cusp_intro",
        "Trường hợp thứ hai còn sắc nhọn hơn: hàm y bằng trị tuyệt đối của ích mũ hai phần ba. Đồ thị tạo thành một mũi nhọn chụm thẳng xuống gốc tọa độ, gọi là điểm nhọn.",
        "Trường hợp thứ hai: y = |x|^(2/3). Đồ thị tạo thành một mũi nhọn (cusp) chụm thẳng xuống gốc tọa độ.",
    ),
    (
        "s08_cusp_zoom",
        "Khi ta phóng to liên tục vào đỉnh nhọn này, hai nhánh không tách thành chữ vê mà càng lúc càng ép sát vào trục tung. Hệ số góc bên trái lao xuống âm vô cực, còn bên phải vọt lên dương vô cực. Tiếp tuyến bị dựng đứng nên đạo hàm hữu hạn không tồn tại.",
        "Phóng to vào điểm nhọn: hai nhánh càng lúc càng ép sát trục tung. Độ dốc bên trái → −∞, bên phải → +∞, không tồn tại đạo hàm hữu hạn.",
    ),
    (
        "s09_vertical_tangent",
        "Trường hợp thứ ba rất dễ gây nhầm lẫn: hàm căn bậc ba y bằng ích mũ một phần ba. Đường cong trông mượt mà, không gãy góc, cũng không có mũi nhọn. Thế nhưng ngay tại gốc tọa độ, đường cong đi qua theo phương hoàn toàn thẳng đứng.",
        "Trường hợp thứ ba: y = x^(1/3). Đường cong trơn mượt không gãy góc, nhưng tại x = 0 nó đi qua theo phương hoàn toàn thẳng đứng.",
    ),
    (
        "s10_vertical_zoom",
        "Phóng to vào gốc tọa độ, đường cong thực sự duỗi thành một đường thẳng, nhưng đó là trục tung thẳng đứng! Tỷ số sai phân bằng một chia ích mũ hai phần ba, tăng vọt lên dương vô cực khi ích tiến về không. Một tiếp tuyến thẳng đứng có độ dốc vô hạn, nên hàm vẫn không khả vi.",
        "Phóng to tại x = 0: đồ thị duỗi thành đường thẳng đứng! Tỷ số sai phân 1/x^(2/3) → +∞ nên hàm vẫn không khả vi tại 0.",
    ),
    (
        "s11_oscillation",
        "Cuối cùng là một ví dụ kinh điển của giải tích: y bằng ích nhân xin của một chia ích, và bằng không tại gốc. Nhờ bị kẹp chặt giữa hai đường thẳng y bằng ích và y bằng trừ ích, đồ thị hội tụ êm ái về không nên hàm vẫn liên tục.",
        "Trường hợp thứ tư: f(x) = x·sin(1/x) (f(0) = 0). Bị kẹp giữa hai đường y = ±x nên hàm liên tục tại 0.",
    ),
    (
        "s12_oscillation_zoom",
        "Thế nhưng khi nối gốc tọa độ với một điểm ích chạy về không, độ dốc của cát tuyến chính là xin của một chia ích. Phóng to bao nhiêu lần đi nữa, sóng dao động vẫn lặp lại vô hạn lần và cát tuyến cứ quét qua quét lại giữa âm một và dương một, không bao giờ dừng lại ở một hướng cố định.",
        "Độ dốc cát tuyến từ gốc là sin(1/x): phóng to bao nhiêu lần, cát tuyến vẫn quét qua lại vô hạn giữa −1 và +1, không hội tụ về một giá trị nào.",
    ),
    (
        "s13_summary",
        "Tóm lại: khả vi luôn suy ra liên tục, nhưng chiều ngược lại thì sai. Bốn rào cản quen thuộc phá vỡ tính khả vi là: điểm gãy góc, điểm nhọn, tiếp tuyến thẳng đứng, và dao động vô hạn. Hễ phóng to mà đồ thị không duỗi thành một đường thẳng nghiêng duy nhất, đạo hàm tại đó không tồn tại.",
        "Khả vi ⇒ liên tục, nhưng chiều ngược lại sai. Bốn rào cản: điểm gãy góc, điểm nhọn, tiếp tuyến đứng, và dao động vô hạn.",
    ),
]
