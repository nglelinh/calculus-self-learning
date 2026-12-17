"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0803_taylor_local_match.py:
Đa thức Taylor & Maclaurin: Vì sao ta có thể xấp xỉ hàm cong bằng đa thức?

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Khi bạn bấm phím xin của không phẩy năm hay ê mũ một trên máy tính bỏ túi, bên trong con chip thực chất không hề có bảng lượng giác vô hạn. Nó chỉ biết cộng, trừ, nhân, chia! Bí mật giúp nó tính chính xác đến hàng chục chữ số chính là đa thức Taylor.",
        "Máy tính bỏ túi chỉ biết cộng, trừ, nhân, chia — làm sao tính chính xác sin(0,5) hay e¹? Bí mật nằm ở đa thức Taylor!",
    ),
    (
        "s02_order0_1",
        "Hãy thử bắt chước đường cong ép của ích bằng xin ích ngay quanh gốc tọa độ ích bằng không. Ở bậc không, ta chỉ khớp giá trị tại gốc: đường nằm ngang y bằng không. Ở bậc một, ta khớp thêm độ dốc tiếp tuyến: đường thẳng y bằng ích.",
        "Khớp sin x quanh x = 0: bậc 0 là y = 0 (cùng giá trị); bậc 1 là y = x (cùng giá trị & độ dốc tiếp tuyến).",
    ),
    (
        "s03_higher_derivs",
        "Muốn ôm sát đường cong xa hơn nữa, ta phải khớp thêm độ cong, rồi tốc độ đổi độ cong — tức là khớp đạo hàm bậc hai, bậc ba, bậc bốn! Mỗi bậc tiếp theo lấy đạo hàm bậc en-nờ tại gốc rồi chia cho en-nờ giai thừa để không bị đè chồng lên các bậc trước.",
        "Muốn khớp xa hơn, ta khớp thêm đạo hàm bậc n tại 0 và chia cho n! để hệ số mỗi bậc không làm hỏng bậc trước.",
    ),
    (
        "s04_sine_series",
        "Với hàm xin ích, các đạo hàm tại không lặp lại theo chu kỳ không, một, không, trừ một. Nhờ vậy toàn bộ số hạng bậc chẵn biến mất, chỉ còn lại chuỗi số lẻ đan dấu tuyệt đẹp: ích trừ ích mũ ba chia ba giai thừa, cộng ích mũ năm chia năm giai thừa, cứ thế tiếp tục.",
        "Chuỗi Maclaurin của sin x = x − x³/3! + x⁵/5! − x⁷/7! + … (chỉ còn các lũy thừa lẻ đan dấu!).",
    ),
    (
        "s05_hug_sine",
        "Hãy quan sát sự ôm khít kỳ diệu: đa thức bậc một chỉ khớp gần gốc; lên bậc ba nó uốn xuống ôm lấy đỉnh sóng; lên bậc năm và bậc bảy, vùng bám sát vươn xa qua cả hai nửa chu kỳ! Càng thêm số hạng, đa thức càng dính chặt lấy sóng xin.",
        "Tăng dần bậc P₁ → P₃ → P₅ → P₇ → P₉: vùng khớp giữa đa thức và đồ thị sin x ngày càng rộng xa!",
    ),
    (
        "s06_numeric_sin",
        "Thử bấm tay xin của không phẩy năm chỉ với ba số hạng đầu: không phẩy năm trừ không phẩy một hai năm chia sáu cộng không phẩy không ba một hai năm chia một trăm hai mươi, ra khoảng không phẩy bốn bảy chín bốn hai — khớp đúng giá trị thật đến bốn chữ số thập phân!",
        "Tính tay sin(0,5) ≈ 0,5 − 0,5³/6 + 0,5⁵/120 ≈ 0,47943 — khớp chính xác sin(0,5) = 0,47943 đến 5 chữ số!",
    ),
    (
        "s07_cos_and_exp",
        "Cũng từ quy luật ấy, đạo hàm chuỗi xin lập tức cho chuỗi cốt ích gồm toàn các số hạng bậc chẵn đan dấu. Còn hàm mũ ê mũ ích có mọi đạo hàm đều bằng chính nó, nên cho chuỗi đẹp nhất giải tích: một cộng ích cộng ích bình chia hai giai thừa cộng ích mũ ba chia ba giai thừa mãi mãi.",
        "cos x = 1 − x²/2! + x⁴/4! − …  |  eˣ = 1 + x + x²/2! + x³/3! + … (mọi đạo hàm đều bằng 1 tại 0!).",
    ),
    (
        "s08_radius_warning",
        "Nhưng hãy nhớ một cảnh báo quan trọng! Không phải chuỗi nào cũng hội tụ trên toàn bộ trục số. Ví dụ chuỗi một chia một trừ ích bằng một cộng ích cộng ích bình chỉ hội tụ khi trị tuyệt đối của ích nhỏ hơn một; ra ngoài khoảng đó, đa thức bùng nổ hoàn toàn.",
        "Cảnh báo: 1/(1 − x) = 1 + x + x² + … chỉ hội tụ khi |x| < 1! Ngoài khoảng này, đa thức phân kỳ.",
    ),
    (
        "s09_factorial_wins",
        "Ngược lại, chuỗi của xin, cốt và ê mũ ích hội tụ với mọi số thực ích! Bởi vì dù ích bằng mười hay một trăm đi nữa, khi en-nờ đủ lớn thì mẫu số en-nờ giai thừa luôn tăng nhanh áp đảo tử số ích mũ en-nờ và kéo phần dư về đúng không.",
        "Chuỗi sin x, cos x, eˣ hội tụ trên toàn bộ ℝ vì mẫu số n! luôn thắng áp đảo tử số xⁿ khi n đủ lớn!",
    ),
    (
        "s10_taylor_formula",
        "Tổng quát tại một tâm a bất kỳ, công thức Taylor viết hàm trơn thành tổng các đa thức quanh a: tổng của đạo hàm bậc ca tại a chia ca giai thừa, nhân với ích trừ a tất cả mũ ca. Khi a bằng không, ta gọi nó là khai triển Maclaurin.",
        "Công thức Taylor quanh a: f(x) ≈ ∑ [f⁽ᵏ⁾(a) / k!] · (x − a)ᵏ. Khi a = 0 gọi là khai triển Maclaurin.",
    ),
    (
        "s11_summary",
        "Tóm lại, đa thức Taylor biến những hàm cong phức tạp thành những phép cộng và nhân đơn giản mà cả con người lẫn máy tính đều xử lý tức thì. Chỉ cần khớp đúng các đạo hàm tại một điểm, bạn đã nắm trong tay chiếc chìa khóa xấp xỉ toàn bộ giải tích.",
        "Taylor & Maclaurin: khớp dần các đạo hàm tại một điểm để biến hàm cong phức tạp thành đa thức dễ tính!",
    ),
]
