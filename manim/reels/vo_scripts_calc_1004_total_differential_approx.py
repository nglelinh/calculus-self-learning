"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1004_total_differential_approx.py:
Khả vi và vi phân toàn phần — mặt phẳng tiếp xúc, ước lượng sai số đo đạc và bẫy đạo hàm riêng.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đo bán kính và chiều cao hình trụ lệch một milimét thì thể tích lệch bao nhiêu phần trăm? Bạn không cần bấm máy tính cồng kềnh — vi phân toàn phần biến bài toán sai số nhiều biến thành đúng một phép cộng tuyến tính!",
        "Vi phân toàn phần dz = f_x dx + f_y dy: tính nhanh sai số đo đạc trong 1 dòng!",
    ),
    (
        "s02_geom_plane",
        "Với hàm một biến, khả vi nghĩa là phóng to lên thấy đường thẳng tiếp tuyến. Với hàm hai biến, khả vi nghĩa là phóng to mặt cong lên, nó phẳng dần ra và áp sát một mặt phẳng tiếp xúc duy nhất!",
        "Khả vi (2D) ⇔ phóng to mặt cong z = f(x, y) áp sát mặt phẳng tiếp xúc!",
    ),
    (
        "s03_total_diff_formula",
        "Độ cao thay đổi trên chính mặt phẳng tiếp xúc đó gọi là vi phân toàn phần đê zét: bằng đạo hàm riêng theo ích nhân đê ích, cộng đạo hàm riêng theo y nhân đê y!",
        "Vi phân toàn phần:  dz = f_x(x₀, y₀)·dx + f_y(x₀, y₀)·dy  ≈  Δz.",
    ),
    (
        "s04_linear_approx",
        "Nhờ đê zét xấp xỉ cực sát số gia đên-ta zét khi đê ích và đê y đủ nhỏ, ta tính nhanh được giá trị hàm tại điểm lân cận chỉ bằng cộng tuyến tính mà không cần tính lũy thừa hay căn bậc hai!",
        "Xấp xỉ tuyến tính:  f(x₀ + Δx, y₀ + Δy) ≈ f(x₀, y₀) + f_x·Δx + f_y·Δy.",
    ),
    (
        "s05_cylinder_ex",
        "Thử ngay với thể tích hình trụ vê bằng pi e rờ bình hát: lấy vi phân toàn phần được đê vê bằng hai pi e rờ hát đê e rờ cộng pi e rờ bình đê hát.",
        "V = π r² h  ⇒  dV = 2π r h · dr  +  π r² · dh.",
    ),
    (
        "s06_relative_error",
        "Chia cả hai vế cho vê bằng pi e rờ bình hát, công thức gọn bất ngờ: sai số tương đối của thể tích bằng hai lần sai số tương đối của bán kính, cộng một lần sai số tương đối của chiều cao!",
        "dV / V  =  2 · (dr / r)  +  (dh / h)   (bán kính ảnh hưởng GẤP ĐÔI!).",
    ),
    (
        "s07_num_check",
        "Áp số luôn: nếu bán kính lệch một phần trăm và chiều cao lệch một phần trăm, thì thể tích có thể lệch tối đa hai nhân một cộng một bằng ba phần trăm — thấy ngay nên đầu tư thước đo bán kính chính xác hơn!",
        "dr/r = ±1%, dh/h = ±1%  ⇒  |dV/V| ≤ 2(1%) + 1% = 3%!",
    ),
    (
        "s08_partial_trap",
        "Cẩn thận bẫy lý thuyết kinh điển: tồn tại cả hai đạo hàm riêng ép ích và ép y tại một điểm KHÔNG đảm bảo hàm khả vi! Mặt cong có thể phẳng dọc hai trục tọa độ nhưng lại gãy nếp dọc đường chéo!",
        "BẪY: Tồn tại f_x và f_y  ≠  khả vi! (có thể gãy nếp theo hướng chéo!).",
    ),
    (
        "s09_c1_sufficient",
        "Vậy làm sao kiểm tra nhanh hàm có khả vi hay không? Dùng điều kiện đủ cực mạnh: chỉ cần ép ích và ép y tồn tại và liên tục quanh điểm đó — tức hàm lớp xê một — thì chắc chắn khả vi!",
        "Điều kiện đủ (C¹): f_x và f_y liên tục quanh (x₀, y₀)  ⇒  chắc chắn KHẢ VI ✓",
    ),
    (
        "s10_summary",
        "Tóm lại: khả vi là có mặt phẳng tiếp xúc mượt mà, lớp xê một bảo đảm khả vi, còn vi phân toàn phần đê zét là vũ khí số một để xấp xỉ tuyến tính và phân tích sai số đo đạc!",
        "Ghi nhớ: C¹ ⇒ khả vi • dz = f_x dx + f_y dy • Xấp xỉ & sai số trong 1 dòng!",
    ),
]
