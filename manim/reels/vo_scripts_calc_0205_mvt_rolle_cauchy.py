"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0205_mvt_rolle_cauchy.py:
Định lý giá trị trung bình: Từ Rolle đến Lagrange và các hệ quả quan trọng.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Một chiếc xe đi quãng đường một trăm hai mươi ki-lô-mét trong đúng hai giờ, nên tốc độ trung bình là sáu mươi ki-lô-mét một giờ. Có chắc chắn tồn tại một khoảnh khắc nào đó kim đồng hồ tốc độ chỉ đúng con số sáu mươi không? Định lý giá trị trung bình khẳng định: chắc chắn có!",
        "Đi 120 km hết 2 giờ ⇒ tốc độ trung bình 60 km/h. Có chắc chắn một lúc kim đồng hồ chỉ đúng 60 km/h? Định lý giá trị trung bình khẳng định: chắc chắn có!",
    ),
    (
        "s02_rolle_setup",
        "Để hiểu vì sao, hãy bắt đầu từ trường hợp đặc biệt và trực quan nhất: định lý Rôn. Xét một đường cong trơn mượt đi từ điểm A lên rồi xuống, sao cho hai đầu mút có cùng độ cao: ép tại a bằng ép tại b.",
        "Trường hợp đặc biệt — Định lý Rolle: hàm f liên tục trên [a, b], khả vi trên (a, b) và f(a) = f(b).",
    ),
    (
        "s03_rolle_peak",
        "Vì đường cong trơn mượt không thể đứng yên mãi trừ khi là đường thẳng ngang, nó bắt buộc phải đạt đỉnh cao nhất hoặc đáy thấp nhất ở một điểm cê nằm bên trong. Ngay tại đỉnh hoặc đáy đó, tiếp tuyến phải nằm hoàn toàn ngang — nghĩa là đạo hàm ép phẩy tại cê bằng đúng không!",
        "Khi đường cong không hằng, nó đạt đỉnh hoặc đáy tại c ∈ (a, b): tại đó tiếp tuyến nằm ngang, tức f'(c) = 0!",
    ),
    (
        "s04_tilt_to_mvt",
        "Bây giờ, ta không đòi hai đầu mút cao bằng nhau nữa. Nối điểm đầu A và điểm cuối B bằng một đường dây cung nghiêng có hệ số góc bằng ép b trừ ép a, chia b trừ a. Đó chính là tốc độ biến thiên trung bình trên cả đoạn.",
        "Nối A(a, f(a)) và B(b, f(b)) bằng dây cung có hệ số góc [f(b) − f(a)] / (b − a) — chính là tốc độ trung bình.",
    ),
    (
        "s05_slide_tangent",
        "Hãy tưởng tượng ta trượt đường dây cung này song song lên trên hoặc xuống dưới cho đến khi nó vừa vặn chạm tiếp xúc với đường cong tại một điểm cê nằm giữa a và b. Khoảnh khắc ấy, tiếp tuyến tại cê song song hoàn toàn với dây cung AB!",
        "Trượt dây cung song song đến khi vừa chạm tiếp xúc đồ thị tại c ∈ (a, b): tại đó f'(c) = [f(b) − f(a)] / (b − a).",
    ),
    (
        "s06_mvt_proof_idea",
        "Về mặt đại số, ta chỉ việc lấy độ cao của đường cong trừ đi độ cao của đường dây cung để tạo ra hàm mới h của ích. Hai đầu mút của hàm h đều bằng không, nên theo định lý Rôn, tồn tại điểm cê sao cho h phẩy tại cê bằng không — đúng bằng điều phải chứng minh.",
        "Mẹo chứng minh: xét h(x) = f(x) − [f(a) + k(x − a)]. Vì h(a) = h(b) = 0, định lý Rolle cho h'(c) = 0 ⇒ f'(c) = k!",
    ),
    (
        "s07_parabola_check",
        "Kiểm chứng nhanh với hàm parabol y bằng ích bình trên đoạn từ không đến hai. Dây cung có hệ số góc bằng bốn trừ không, chia hai trừ không, ra đúng hai. Đạo hàm là hai ích, giải hai ích bằng hai được điểm cê bằng một — nằm ngay chính giữa đoạn!",
        "Ví dụ f(x) = x² trên [0, 2]: độ dốc dây cung là (4 − 0)/(2 − 0) = 2. Giải f'(c) = 2c = 2 ⇒ c = 1 (chính giữa đoạn!).",
    ),
    (
        "s08_counterexample",
        "Nhưng hãy cẩn thận với giả thiết khả vi! Xét hàm trị tuyệt đối y bằng trị tuyệt đối của ích trên đoạn âm một đến một. Hai đầu mút bằng nhau, hàm liên tục khắp nơi, nhưng vì bị gãy góc nhọn tại không nên không có bất kỳ điểm nào có tiếp tuyến nằm ngang.",
        "Phản ví dụ: f(x) = |x| trên [−1, 1] liên tục và f(−1) = f(1) = 1, nhưng gãy góc tại x = 0 nên không có c nào để f'(c) = 0!",
    ),
    (
        "s09_lipschitz_est",
        "Định lý giá trị trung bình cho ta một công cụ ước lượng cực mạnh: lấy hàm xin trên đoạn bất kỳ từ a đến b. Vì đạo hàm cốt của ích luôn bị chặn không vượt quá một, nên độ chênh lệch trị tuyệt đối của xin b trừ xin a luôn nhỏ hơn hoặc bằng khoảng cách từ a đến b.",
        "Hệ quả ước lượng: với f(x) = sin x, |f'(c)| = |cos c| ≤ 1 ⇒ |sin b − sin a| ≤ |b − a| với mọi số thực a, b!",
    ),
    (
        "s10_zero_deriv",
        "Một hệ quả vàng nữa: nếu đạo hàm ép phẩy bằng không ở mọi điểm trên một khoảng, thì mọi cặp điểm trên khoảng đó đều cho hiệu ép b trừ ép a bằng không — nghĩa là hàm ép bắt buộc là một hàm hằng số.",
        "Hệ quả vàng: f'(x) = 0 trên khoảng (a, b) ⇒ f(x) = C (hàm hằng). Đây là nền tảng để tìm mọi nguyên hàm!",
    ),
    (
        "s11_summary",
        "Tóm lại: hễ đường cong liên tục và trơn mượt trên một đoạn, luôn có ít nhất một điểm mà tốc độ tức thời bắt kịp đúng tốc độ trung bình. Từ định lý Rôn đến định lý giá trị trung bình, mọi thứ đều gói gọn trong hình ảnh tiếp tuyến song song với dây cung.",
        "Định lý giá trị trung bình: liên tục trên [a, b], khả vi trên (a, b) ⇒ ∃c ∈ (a, b) với f'(c) = [f(b) − f(a)] / (b − a).",
    ),
]
