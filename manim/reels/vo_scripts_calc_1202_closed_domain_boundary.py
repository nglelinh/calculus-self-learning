"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1202_closed_domain_boundary.py:
Giá trị lớn nhất và nhỏ nhất trên miền đóng — quét đủ bên trong, biên và đỉnh góc.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tìm giá trị lớn nhất của một hàm hai biến trên hình vuông đóng: liệu cứ giải gradient bằng không là đủ? Hoàn toàn không! Cực trị toàn cục rất hay nằm nấp ngay trên cạnh biên hoặc tại bốn đỉnh góc.",
        "Max/Min trên miền đóng bị chặn: đừng chỉ giải ∇f = 0 — rất hay nằm trên BIÊN hoặc ĐỈNH GÓC!",
    ),
    (
        "s02_weierstrass",
        "Định lý Weierstrass bảo đảm một trăm phần trăm rằng hàm liên tục trên miền đóng và bị chặn luôn đạt cả giá trị lớn nhất lẫn nhỏ nhất. Việc của ta chỉ là lập danh sách đầy đủ mọi ứng viên rồi so sánh!",
        "Định lý Weierstrass: hàm liên tục trên miền đóng, bị chặn ⇒ LUÔN có cả Max và Min toàn cục!",
    ),
    (
        "s03_three_zones",
        "Quy trình vàng quét đủ ba vùng: một, các điểm dừng bên trong miền nơi gradient bằng không; hai, các điểm tới hạn một biến trên từng cạnh biên; ba, tất cả các đỉnh góc nơi hai cạnh gặp nhau.",
        "Quét đủ 3 vùng:  (1) Bên trong (∇f = 0)  •  (2) Từng cạnh biên  •  (3) Các đỉnh góc!",
    ),
    (
        "s04_example_fn",
        "Cùng thực hành trên ví dụ cực đẹp: hàm ép ích y bằng ích bình trừ hai ích y cộng hai y, trên hình chữ nhật ích từ không đến ba, y từ không đến hai.",
        "Ví dụ: f(x, y) = x² − 2xy + 2y  trên hình chữ nhật  D = [0, 3] × [0, 2].",
    ),
    (
        "s05_interior",
        "Vùng một, bên trong miền mở: đạo hàm theo ích bằng hai ích trừ hai y bằng không, suy ra ích bằng y. Đạo hàm theo y bằng trừ hai ích cộng hai bằng không, suy ra ích bằng một — được duy nhất điểm dừng một một, có giá trị ép bằng một.",
        "Vùng 1 (bên trong): fₓ = 2x − 2y = 0, f_y = −2x + 2 = 0 ⇒ P(1, 1) nằm trong D: f(1, 1) = 1.",
    ),
    (
        "s06_bottom_right",
        "Vùng hai, quét bốn cạnh biên thành hàm một biến. Cạnh dưới y bằng không: ép ích không bằng ích bình, đạt min không tại không và max chín tại ba. Cạnh phải ích bằng ba: ép ba y bằng chín trừ bốn y, đạt min một tại hai và max chín tại không.",
        "Cạnh y=0: f = x² ∈ [0, 9]  •  Cạnh x=3: f = 9 − 4y ∈ [1, 9] (giảm từ (3,0) đến (3,2)).",
    ),
    (
        "s07_top_left",
        "Cạnh trên y bằng hai: ép ích hai bằng ích bình trừ bốn ích cộng bốn, tức ích trừ hai bình phương — có điểm dừng mới tại hai hai cho giá trị không! Cạnh trái ích bằng không: ép không y bằng hai y, tăng từ không đến bốn.",
        "Cạnh y=2: f = (x − 2)² ⇒ điểm biên (2, 2) cho f = 0!  •  Cạnh x=0: f = 2y ∈ [0, 4].",
    ),
    (
        "s08_compare_all",
        "Gom hết mọi ứng viên lên bàn cân: bên trong có một; cạnh trên có thêm hai hai cho không; bốn đỉnh góc cho không, chín, bốn và một. Kết quả rõ như ban ngày: Max bằng chín tại ba không, Min bằng không tại ba điểm không không, hai hai và không hai!",
        "So sánh hết: Max = 9 tại (3, 0)  •  Min = 0 tại (0, 0) và (2, 2)!",
    ),
    (
        "s09_no_hessian",
        "Một mẹo tiết kiệm cực lớn: để tìm Max Min toàn cục trên miền đóng, bạn hoàn toàn không cần lập ma trận Hessian để phân loại từng điểm dừng! Cứ tính thẳng giá trị ép rồi lấy số lớn nhất và nhỏ nhất.",
        "Mẹo siêu nhanh: KHÔNG cần kiểm tra Hessian! Chỉ cần tính f tại tất cả ứng viên rồi so sánh!",
    ),
    (
        "s10_summary",
        "Ba bước chắc thắng: tìm điểm dừng bên trong, biến từng cạnh biên thành hàm một biến, và không bao giờ quên các đỉnh góc. Gom đủ ứng viên rồi so sánh thẳng là xong!",
        "Ghi nhớ: (1) ∇f = 0 bên trong → (2) Từng cạnh biên → (3) Đỉnh góc → So sánh thẳng f!",
    ),
]
