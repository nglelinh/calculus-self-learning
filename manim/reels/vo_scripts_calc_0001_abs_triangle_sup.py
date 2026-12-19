"""Vietnamese voiceover script for calc-0001-abs-triangle-sup.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đừng bao giờ nghĩ giá trị tuyệt đối chỉ là một hàm xóa dấu trừ cho trẻ con! Trong giải tích hiện đại, trị tuyệt đối chính là chiếc thước đo khoảng cách duy nhất chống đỡ toàn bộ định nghĩa giới hạn và sự hội tụ!",
        "Giá trị tuyệt đối là thước đo khoảng cách nền tảng của toàn bộ giải tích!",
    ),
    (
        "s02_distance",
        "Trên trục số thực, trị tuyệt đối của x trừ a chính là khoảng cách không âm giữa điểm x và điểm a. Nhờ cách nhìn hình học này, bất đẳng thức x trừ a nhỏ hơn delta đọc thẳng thành: x nằm trong khoảng mở từ a trừ delta đến a cộng delta!",
        "Ý nghĩa hình học: |x − a| < δ  ⇔  a − δ < x < a + δ.",
    ),
    (
        "s03_triangle",
        "Vũ khí quan trọng bậc nhất khi chứng minh giới hạn là bất đẳng thức tam giác: trị tuyệt đối của a cộng b luôn nhỏ hơn hoặc bằng trị tuyệt đối của a cộng trị tuyệt đối của b. Dấu bằng xảy ra đúng khi a và b cùng dấu!",
        "Bất đẳng thức tam giác: |a + b| ≤ |a| + |b|  (mọi a, b ∈ ℝ).",
    ),
    (
        "s04_reverse_tri",
        "Từ bất đẳng thức tam giác suy ra ngay phiên bản ngược dùng cực nhiều để chặn mẫu số: trị tuyệt đối của trị tuyệt đối a trừ trị tuyệt đối b luôn nhỏ hơn hoặc bằng trị tuyệt đối của a trừ b!",
        "Bất đẳng thức tam giác ngược: ||a| − |b|| ≤ |a − b|.",
    ),
    (
        "s05_add_sub_trick",
        "Mẹo chèn số không huyền thoại trong giải tích: muốn ước lượng khoảng cách từ x đến z qua điểm trung gian y, ta viết x trừ z bằng x trừ y cộng y trừ z, rồi bật bất đẳng thức tam giác tách thành hai khoảng cách dễ xử lý hơn!",
        "Kỹ thuật chèn trung gian: |x − z| ≤ |x − y| + |y − z|.",
    ),
    (
        "s06_max_vs_sup",
        "Bây giờ tới khái niệm sâu sắc nhất của số thực: giá trị lớn nhất max so với cận trên đúng supremum! Khoảng mở từ không đến một không có số lớn nhất vì lúc nào cũng chen thêm được số lớn hơn, nhưng nó vẫn có supremum đúng bằng một!",
        "Khoảng (0, 1): KHÔNG có max, nhưng có sup(0, 1) = 1 và inf(0, 1) = 0!",
    ),
    (
        "s07_completeness",
        "Tiên đề đầy đủ của tập số thực khẳng định: mọi tập con khác rỗng của R bị chặn trên đều có một cận trên đúng sup thuộc chính tập R! Đây là điểm khác biệt sống còn khiến số thực liền mạch còn số hữu tỷ Q thì thủng lỗ chỗ!",
        "Tiên đề đầy đủ: tập S ≠ ∅ bị chặn trên trong ℝ ⇒ tồn tại sup S ∈ ℝ!",
    ),
    (
        "s08_eps_sup",
        "Đặc trưng epsilon của supremum cực kỳ tiện khi làm bài chứng minh: s là cận trên đúng của S khi và chỉ khi mọi phần tử đều nhỏ hơn hoặc bằng s, và với mọi epsilon dương luôn tồn tại một phần tử trong S lớn hơn s trừ epsilon!",
        "Đặc trưng ε: ∀ε > 0, ∃x ∈ S sao cho s − ε < x ≤ s.",
    ),
    (
        "s09_archimedean",
        "Hệ quả trực tiếp là tính chất Archimedes: không có số thực nào lớn mãi mãi so với số tự nhiên, nên dãy một chia n luôn tiến sát về không bao nhiêu tùy ý. Mọi định nghĩa hội tụ đều đứng trên nền đá này!",
        "Tính chất Archimedes: ∀ε > 0, ∃n ∈ ℕ sao cho 0 < 1/n < ε.",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: trị tuyệt đối đo khoảng cách; bất đẳng thức tam giác giúp tách và chặn sai số; cận trên đúng sup lấp kín mọi khe hở của số thực; và Archimedes đảm bảo một chia n nhỏ hơn mọi epsilon dương!",
        "|x − a| < δ • |a + b| ≤ |a| + |b| • sup/inf & Tiên đề đầy đủ • 1/n < ε.",
    ),
]
