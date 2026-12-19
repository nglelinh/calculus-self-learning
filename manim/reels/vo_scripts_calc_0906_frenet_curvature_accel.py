"""Vietnamese voiceover script for calc-0906-frenet-curvature-accel.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao khi phóng xe ô tô vào khúc cua càng gắt với tốc độ tăng gấp đôi, lực ép sang ngang lại tăng vọt lên tới gấp bốn lần? Hôm nay ta tách gia tốc thành hai phần trực giao bằng khung Frenet và giải mã khái niệm độ cong!",
        "Tốc độ tăng 2 lần ⇒ lực văng ngang tăng 4 lần (a_N = κ v²)!",
    ),
    (
        "s02_vel_speed_accel",
        "Từ hàm vị trí r t, đạo hàm bậc một cho ta vectơ vận tốc v t; độ dài của nó là tốc độ. Còn đạo hàm bậc hai cho ta vectơ gia tốc a t — mô tả cả sự thay đổi độ lớn lẫn sự đổi hướng của vận tốc!",
        "v(t) = r'(t) • Tốc độ: |v(t)| • Gia tốc: a(t) = r''(t).",
    ),
    (
        "s03_frenet_tn",
        "Để nhìn rõ chuyển động từ góc nhìn của tài xế ngồi trong xe, ta gắn hai vectơ đơn vị vuông góc ngay trên xe: vectơ tiếp tuyến T chỉ thẳng về phía trước, và vectơ pháp tuyến chính N chỉ thẳng vào tâm khúc cua!",
        "Khung Frenet trượt theo xe: T = r'/|r'| (trước) • N = T'/|T'| (tâm cua!).",
    ),
    (
        "s04_curvature_def",
        "Độ cong kappa đo xem hướng đi T quay nhanh đến mức nào trên mỗi mét đường đi. Đường thẳng không quay nên có độ cong bằng không. Đường tròn bán kính R có độ cong không đổi đúng bằng một chia R — vòng càng nhỏ cua càng gắt!",
        "Độ cong: κ = |dT/ds| = |T'|/|r'| • Đường tròn bán kính R: κ = 1/R!",
    ),
    (
        "s05_cross_formula",
        "Trong thực tế, tính kappa trực tiếp qua tham số độ dài cung s thường rất mệt. May mắn có công thức vectơ siêu gọn dùng thẳng tham số t gốc: độ dài r phẩy nhân có hướng r hai phẩy chia cho độ dài r phẩy mũ ba!",
        "Công thức 3D siêu gọn: κ(t) = |r'(t) × r''(t)| / |r'(t)|³!",
    ),
    (
        "s06_accel_split",
        "Giờ chiếu gia tốc a lên khung T và N của tài xế. Ta thu được hai thành phần tuyệt đẹp: gia tốc tiếp tuyến a T bằng đạo hàm tốc độ, tức chân ga hay chân phanh; còn gia tốc pháp tuyến a N bằng kappa nhân v bình phương, tức tay lái!",
        "Tách gia tốc: a = a_T · T + a_N · N   (a_T = v',  a_N = κ v²).",
    ),
    (
        "s07_no_binormal",
        "Điều thú vị là gia tốc không hề có thành phần nào dọc theo trục pháp tuyến phụ B vuông góc với mặt phẳng cua! Mọi lực đều nằm trọn trong mặt phẳng mật tiếp chứa vectơ T và N!",
        "Thành phần theo trục B luôn bằng 0: gia tốc chỉ nằm trong mặt phẳng (T, N)!",
    ),
    (
        "s08_helix_example",
        "Thử áp dụng vào đường xoắn ốc ba chiều bán kính a, bước xoắn b. Tốc độ không đổi nên a T bằng không; còn độ cong bằng a chia a bình cộng b bình — càng kéo giãn lên cao theo b, đường xoắn ốc càng duỗi thẳng!",
        "Xoắn ốc 3D: κ = a / (a² + b²) (hằng số!). Khi b tăng ⇒ κ giảm dần.",
    ),
    (
        "s09_road_design",
        "Kỹ sư đường cao tốc và tàu lượn siêu tốc dùng chính công thức a N bằng kappa v bình để thiết kế góc nghiêng mặt đường và giới hạn tốc độ an toàn. Khi tốc độ tăng gấp đôi, gia tốc ly tâm tăng gấp bốn lần!",
        "Thiết kế đường cao tốc: v gấp 2 ⇒ lực ngang κ v² gấp 4!",
    ),
    (
        "s10_summary",
        "Ghi nhớ trọn bộ bốn ý: khung trượt T vuông góc N; độ cong đo độ gắt khúc cua bằng một chia R; gia tốc tách thành chân ga a T và tay lái a N bằng kappa v bình; và công thức tích có hướng tính độ cong mọi quỹ đạo ba chiều!",
        "T ⊥ N • κ = 1/R = |r'×r''|/|r'|³ • a = v' T + κv² N.",
    ),
]
