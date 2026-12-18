"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0601_volume_disk_shell.py:
Thể tích vật thể tròn xoay: Đĩa tròn và Vỏ trụ — hai góc nhìn một thể tích.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Để tính thể tích một vật thể tròn xoay, ta có hai vũ khí mạnh nhất: cắt thành những lát đĩa nằm ngang hoặc bóc thành những lớp vỏ trụ lồng nhau như củ hành tây! Dù cắt kiểu nào, thể tích cuối cùng vẫn phải khớp nhau tuyệt đối.",
        "Tính thể tích tròn xoay: cắt lát ĐĨA (π r² dx) hay bóc VỎ TRỤ (2π r h dx)? Cả hai đều khớp nhau 100%!",
    ),
    (
        "s02_disk_idea",
        "Phương pháp đĩa: cắt vật thể bằng những lát phẳng vuông góc với trục quay. Mỗi lát là một hình tròn bán kính Rờ, dày đê ích, có thể tích bằng pi Rờ bình đê ích. Nếu ở giữa có lỗ rỗng bán kính trong rờ, ta trừ đi thành vành khăn.",
        "Phương pháp Đĩa / Vành khăn:  dV = π (R² − r²) · (độ dày)  — lát cắt VUÔNG GÓC trục quay.",
    ),
    (
        "s03_shell_idea",
        "Phương pháp vỏ trụ: cắt những dải song song với trục quay. Khi quay quanh trục, mỗi dải quét thành một ống trụ mỏng bán kính rờ, cao hát, dày đê ích. Trải phẳng ống trụ ra thành tấm chữ nhật dài hai pi rờ, cao hát!",
        "Phương pháp Vỏ trụ:  dV = 2π · r · h · (độ dày)  — dải cắt SONG SONG trục quay (trải phẳng thành hộp chữ nhật!).",
    ),
    (
        "s04_same_solid",
        "Hãy kiểm chứng cả hai phương pháp trên cùng một khối vật thể: miền nằm dưới đường cong y bằng ích trừ ích bình trên đoạn không đến một, đem quay quanh trục tung O y!",
        "Cùng một khối: miền dưới y = x − x² (trên [0, 1]) đem quay quanh trục tung Oy!",
    ),
    (
        "s05_solve_shell",
        "Dùng vỏ trụ cực kỳ nhẹ nhàng: với mỗi ích từ không đến một, khoảng cách tới trục quay O y chính là rờ bằng ích, còn chiều cao là y bằng ích trừ ích bình. Tích phân hai pi nhân ích bình trừ ích mũ ba từ không đến một ra ngay pi chia sáu!",
        "Cách 1 — Vỏ trụ:  V = 2π ∫₀¹ x(x − x²) dx = 2π [x³/3 − x⁴/4]₀¹ = 2π (1/12) = π/6!",
    ),
    (
        "s06_solve_washer",
        "Nếu cố dùng lát vành khăn vuông góc trục O y, ta phải giải phương trình bậc hai ích trừ ích bình bằng y để tìm bán kính ngoài Rờ và bán kính trong rờ theo y: một cộng trừ căn của một trừ bốn y chia hai!",
        "Cách 2 — Vành khăn: giải x − x² = y ⇒ x = ½(1 ± √(1 − 4y)),  y ∈ [0, 1/4].",
    ),
    (
        "s07_washer_result",
        "Thế vào công thức pi nhân Rờ bình trừ rờ bình, các số hạng rút gọn đẹp đẽ thành pi nhân căn của một trừ bốn y. Lấy tích phân từ không đến một phần tư, ta lại nhận đúng pi chia sáu — trùng khớp tuyệt đối!",
        "V = π ∫₀^{1/4} (R² − r²) dy = π ∫₀^{1/4} √(1 − 4y) dy = π [−(1/6)(1 − 4y)^{3/2}]₀^{1/4} = π/6 ✓!",
    ),
    (
        "s08_when_which",
        "Từ ví dụ này thấy ngay mẹo chọn siêu nhanh: nếu dải cắt tiện theo biến ích mà trục quay là O ích, dùng đĩa. Nếu vẫn tiện theo ích mà trục quay là O y, dùng vỏ trụ — khỏi mất công giải ngược hàm!",
        "Mẹo chọn: quay quanh Ox (hàm y(x)) → ĐĨA  |  quay quanh Oy (hàm y(x)) → VỎ TRỤ (khỏi giải ngược!).",
    ),
    (
        "s09_axis_shift",
        "Nếu trục quay dịch sang đường thẳng ích bằng c hoặc y bằng d, bạn chỉ cần cập nhật lại bán kính: đó luôn là khoảng cách không âm từ dải cắt tới đúng trục quay đó.",
        "Trục quay dịch x = c: bán kính vỏ trụ đổi thành r = |x − c|. Luôn giữ r ≥ 0!",
    ),
    (
        "s10_summary",
        "Tóm lại: đĩa và vành khăn cắt vuông góc trục quay, còn vỏ trụ cắt song song trục quay. Chọn đúng phương pháp giúp bạn biến một tích phân cồng kềnh thành phép tính hai dòng cực kỳ thanh thoát!",
        "Đĩa: vuông góc (π r² dx)  •  Vỏ trụ: song song (2π r h dx) — chọn cách nào không phải giải ngược hàm!",
    ),
]
