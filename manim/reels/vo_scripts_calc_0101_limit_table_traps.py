"""Vietnamese voiceover script for calc-0101-limit-table-traps.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Hàm số không hề xác định tại x bằng hai, thậm chí bị đục một lỗ tròn rỗng ngay trên đồ thị — thế mà giải tích vẫn nói giới hạn tại hai bằng bốn! Vì sao lại thế, và vì sao bảng số máy tính đôi khi đánh lừa chúng ta?",
        "Giới hạn quan tâm điểm x ĐANG ĐI TỚI đâu, không quan tâm f(a)!",
    ),
    (
        "s02_near_not_at",
        "Định luật vàng đầu tiên của giới hạn: khi cho x tiến sát về a, ta chỉ nhìn giá trị của f x ở lân cận xung quanh a chứ tuyệt đối không chạm vào chính điểm a! Dù f a bằng một triệu hay không tồn tại, giới hạn vẫn không hề thay đổi!",
        "lim_{x→a} f(x) = L chỉ phụ thuộc x gần a (x ≠ a), KHÔNG phụ thuộc f(a)!",
    ),
    (
        "s03_hole_example",
        "Xét hàm x bình trừ bốn chia cho x trừ hai. Tại x bằng hai biểu thức bị chia cho không, nhưng với mọi x khác hai ta giản ước được thành x cộng hai. Vậy khi x tiến sát về hai từ hai phía, f x tiến mượt mà về bốn!",
        "f(x) = (x² − 4)/(x − 2) = x + 2 (x ≠ 2) ⇒ lim_{x→2} f(x) = 4!",
    ),
    (
        "s04_table_trap",
        "Cảnh giác bẫy bảng số! Khi bấm máy tính tính f của không phẩy một, không phẩy không một rồi không phẩy không không một, ta dễ tưởng nó hội tụ. Nhưng với hàm sin một chia x, nó dao động vô hạn giữa trừ một và một!",
        "Bẫy bảng số: sin(1/x) dao động vô hạn khi x → 0 ⇒ KHÔNG có giới hạn!",
    ),
    (
        "s05_cancel_trap",
        "Một bẫy khác từ máy tính là sai số làm tròn dấu phẩy động! Khi lấy một trừ cos x chia x bình tại x bằng mười mũ trừ tám, cos x bị làm tròn thành đúng một, khiến máy tính báo sai bét kết quả bằng không thay vì một phần hai!",
        "Bẫy làm tròn: (1 − cos x)/x² tại 10⁻⁸ cho 0 trên máy tính (thực tế = 1/2!).",
    ),
    (
        "s06_one_sided",
        "Giới hạn tồn tại khi và chỉ khi hai nhánh từ bên trái và bên phải gặp nhau ở đúng cùng một độ cao L! Nếu nhánh trái tiến về trừ một còn nhánh phải tiến về cộng một như hàm dấu, giới hạn hai phía không tồn tại!",
        "lim_{x→a} f(x) = L  ⇔  lim_{x→a⁻} f(x) = lim_{x→a⁺} f(x) = L.",
    ),
    (
        "s07_vertical_asym",
        "Với hàm một chia x bình, khi x càng sát không, giá trị càng vọt lên dương vô cực không ngừng. Ta viết giới hạn bằng cộng vô cực để mô tả xu hướng bùng nổ đó — nhưng về mặt nghiêm ngặt, giới hạn hữu hạn không tồn tại!",
        "1/x² → +∞ khi x → 0 (tiệm cận đứng x = 0, không hội tụ hữu hạn!).",
    ),
    (
        "s08_three_failures",
        "Có đúng ba cách điển hình khiến một giới hạn không tồn tại: một là nhảy bước hai phía lệch nhau, hai là bùng nổ ra vô cực, và ba là dao động điên cuồng không dừng như sin của một chia x!",
        "3 kiểu trượt giới hạn: nhảy bước • bùng nổ vô cực • dao động vô hạn.",
    ),
    (
        "s09_speed_idea",
        "Giới hạn chính là chiếc kính lúp phóng đại khoảnh khắc ngay trước khi chạm đích. Nó cho phép Newton và Leibniz thoát khỏi phép chia không chia không để khai sinh ra vận tốc tức thời và toàn bộ đạo hàm!",
        "Ý nghĩa sâu xa: vượt qua 0/0 để định nghĩa vận tốc tức thời & đạo hàm!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: giới hạn không quan tâm f tại a mà chỉ quan tâm x lân cận a; bảng số dễ bị lừa bởi dao động và làm tròn; giới hạn hai phía cần trái bằng phải; và nhớ ba kiểu không tồn tại kinh điển!",
        "x ≠ a • Bẫy dao động/làm tròn • Trái = Phải • 3 kiểu không tồn tại.",
    ),
]
