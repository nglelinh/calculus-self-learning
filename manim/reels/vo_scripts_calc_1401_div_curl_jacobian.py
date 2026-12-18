"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1401_div_curl_jacobian.py:
Divergence, Curl và ma trận đạo hàm M: Một bảng 2×2 đọc vị trường vectơ.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Khi nhìn một trường vectơ phẳng ép gồm hai thành phần P và Q, làm sao biết ngay dòng chảy đang tỏa ra, hút vào hay xoay tròn tại từng điểm? Chỉ cần xếp bốn đạo hàm riêng thành một ma trận hai nhân hai — mọi thông tin đều hiện ra ngay lập tức!",
        "Tỏa ra, hút vào hay xoay tròn? Xếp 4 đạo hàm riêng vào 1 ma trận 2×2 để đọc vị ngay mọi trường vectơ!",
    ),
    (
        "s02_jacobian_m",
        "Ta lập ma trận đạo hàm riêng M của trường ép bằng P phẩy theo ích, P phẩy theo y ở hàng trên; và Q phẩy theo ích, Q phẩy theo y ở hàng dưới. Ma trận này mô tả chính xác cách trường vectơ kéo giãn và xoay một ô vuông nhỏ quanh điểm đang xét.",
        "Ma trận Jacobian:  M = [ Pₓ   Pᵧ ;  Qₓ   Qᵧ ]. Nó đo cách trường kéo giãn & xoay ô vuông nhỏ!",
    ),
    (
        "s03_trace_curl",
        "Kỳ diệu ở chỗ: tổng đường chéo chính P ích cộng Q y chính là độ phân kỳ divergence — đo tốc độ nở hay co diện tích! Còn hiệu hai phần tử chéo phụ Q ích trừ P y chính là độ xoáy curl — đo tốc độ quay ngược chiều kim đồng hồ!",
        "div F = Pₓ + Qᵧ = tr(M) (đường chéo chính)   |   curl F = Qₓ − Pᵧ (chênh chéo phụ)!",
    ),
    (
        "s04_source_ex",
        "Thử ngay trường nguồn ép bằng ích y: mọi mũi tên bắn thẳng tỏa ra từ gốc. Ma trận M là ma trận đơn vị một không không một. Đường chéo chính cộng lại bằng hai — dương nên chất lỏng đang nở ra! Chéo phụ trừ nhau bằng không — không hề xoay!",
        "Trường nguồn F = (x, y):  M = [1  0 ; 0  1] ⇒ div = 1+1 = +2 (nở),  curl = 0−0 = 0 (không xoay).",
    ),
    (
        "s05_swirl_ex",
        "Đổi sang trường xoáy ép bằng âm y ích: mọi mũi tên chạy vòng tròn quanh gốc. Ma trận M là không âm một một không. Đường chéo chính toàn không nên div bằng không — diện tích bảo toàn tuyệt đối! Còn chéo phụ cho một trừ âm một bằng dương hai — xoáy mạnh!",
        "Trường xoáy F = (−y, x):  M = [0  −1 ; 1  0] ⇒ div = 0 (bảo toàn diện tích),  curl = 1−(−1) = +2 (xoáy mạnh!).",
    ),
    (
        "s06_saddle_ex",
        "Bây giờ xem một trường rất bất ngờ: trường yên ngựa ép bằng ích âm y. Mũi tên kéo ngang sang hai bên và ép dọc từ trên xuống. Ma trận M là một không không âm một. Thật ngạc nhiên: div bằng một cộng âm một bằng không, và curl cũng bằng không!",
        "Trường yên ngựa F = (x, −y):  M = [1  0 ; 0  −1] ⇒ div = 0 VÀ curl = 0 (chỉ kéo dãn, không nở không xoáy!).",
    ),
    (
        "s07_spiral_ex",
        "Còn nếu ta cộng cả trường nguồn lẫn trường xoáy lại: ép bằng ích trừ y và ích cộng y. Ma trận M là một âm một một một. Lập tức cả hai chỉ số cùng khác không: div bằng hai và curl cũng bằng hai — một dòng xoắn ốc vừa phun ra vừa quay tròn!",
        "Xoắn ốc F = (x − y, x + y):  M = [1  −1 ; 1  1] ⇒ div = +2 (tỏa) VÀ curl = +2 (xoáy)!",
    ),
    (
        "s08_decomp_idea",
        "Đây là trực giác sâu sắc của đại số tuyến tính ẩn sau giải tích vectơ: mọi ma trận hai nhân hai đều tách được thành phần đối xứng — kiểm soát độ nở và biến dạng — và phần phản đối xứng — kiểm soát chuyển động quay thuần túy.",
        "Trực giác sâu: M = ½(M + Mᵀ) [nở & biến dạng]  +  ½(M − Mᵀ) [quay thuần túy]!",
    ),
    (
        "s09_sign_table",
        "Ghi nhớ dấu cực dễ: div dương là nguồn đang đẩy ra, div âm là giếng đang hút vào. Curl dương là bánh xe quay ngược chiều kim đồng hồ, curl âm là quay cùng chiều kim đồng hồ.",
        "Dấu nhanh: div > 0 (nguồn), div < 0 (giếng)  •  curl > 0 (ngược kim đồng hồ), curl < 0 (cùng chiều).",
    ),
    (
        "s10_summary",
        "Tóm lại: gặp bất kỳ trường vectơ phẳng nào, chỉ cần viết ma trận đạo hàm M hai nhân hai. Cộng chéo chính ra divergence, lấy hiệu chéo phụ ra curl — một cái nhìn duy nhất mở khóa toàn bộ hình học của dòng chảy!",
        "Tóm tắt: lập M = [Pₓ Pᵧ ; Qₓ Qᵧ] ⇒ div = tr(M) = Pₓ + Qᵧ,  curl = Qₓ − Pᵧ!",
    ),
]
