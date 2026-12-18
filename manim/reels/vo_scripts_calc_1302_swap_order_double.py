"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1302_swap_order_double.py:
Đổi thứ tự tích phân kép — giải cứu những tích phân không có nguyên hàm sơ cấp.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao tính được tích phân của e mũ y bình phương đê y, khi hàm này nổi tiếng không có nguyên hàm sơ cấp? Bí mật nằm ở việc xoay lát cắt đi chín mươi độ — đổi thứ tự đê y đê ích thành đê ích đê y!",
        "∫₀¹ ∫ₓ¹ e^(y²) dy dx: e^(y²) không có nguyên hàm! Bí mật: xoay lát cắt 90° sang dx dy!",
    ),
    (
        "s02_stuck",
        "Nhìn tích phân gốc: cận trong là y chạy từ ích đến một, cận ngoài là ích chạy từ không đến một. Vì đê y nằm trong cùng, ta bị kẹt cứng trước e mũ y bình phương.",
        "Thứ tự cũ (dy dx):  x ∈ [0, 1],  y ∈ [x, 1]  ⇒  KẸT CỨNG trước ∫ e^(y²) dy!",
    ),
    (
        "s03_draw_region",
        "Nguyên tắc vàng khi đổi thứ tự tích phân: tuyệt đối không đổi cận kiểu đánh tráo hai dòng! Hãy vẽ miền Đê ra giấy trước: đó là tam giác vuông nằm phía trên đường chéo y bằng ích, bị chặn bởi y bằng một và trục tung.",
        "Vẽ miền D trước: tam giác { (x, y) : 0 ≤ x ≤ 1,  x ≤ y ≤ 1 } phía trên đường y = x!",
    ),
    (
        "s04_read_new",
        "Bây giờ quét lại đúng tam giác đó bằng các lát cắt nằm ngang! Cận ngoài y chạy từ không đến một; với mỗi y cố định, thanh ngang chạy từ trục tung ích bằng không chạm tới đường chéo ích bằng y.",
        "Đọc lại theo lát ngang (dx dy):  y ∈ [0, 1],  x ∈ [0, y]!",
    ),
    (
        "s05_inner_easy",
        "Phép màu xảy ra ngay ở tích phân trong cùng! Vì e mũ y bình phương giờ chỉ là hằng số đối với biến ích, tích phân theo ích cho đúng y nhân e mũ y bình phương — xuất hiện ngay chữ y cứu tinh!",
        "Tích phân trong: ∫₀ʸ e^(y²) dx = e^(y²) · x |₀ʸ = y · e^(y²)  (chữ y xuất hiện!)",
    ),
    (
        "s06_outer_solve",
        "Lớp ngoài chỉ còn tích phân từ không đến một của y nhân e mũ y bình phương đê y. Đặt u bằng y bình phương, đê u bằng hai y đê y — ra ngay đáp số đẹp mê ly là một phần hai nhân e trừ một!",
        "Tích phân ngoài: ∫₀¹ y · e^(y²) dy = ½ [e^(y²)]₀¹ = (e − 1) / 2  ✓",
    ),
    (
        "s07_three_steps",
        "Quy trình ba bước đổi thứ tự không bao giờ sai: một, đọc bất đẳng thức gốc; hai, vẽ hình miền Đê có ghi rõ phương trình từng biên; ba, quét lại theo hướng vuông góc để lấy cận mới.",
        "3 bước chuẩn: (1) Đọc bất đẳng thức → (2) Vẽ miền D ghi biên → (3) Quét vuông góc!",
    ),
    (
        "s08_split_warn",
        "Một lưu ý thú vị: đôi khi đổi thứ tự sẽ biến một tích phân kép thành tổng của hai tích phân kép nếu biên trái hoặc biên phải bị gãy khúc — nhưng miễn bên trong dễ tính hơn thì hoàn toàn xứng đáng!",
        "Lưu ý: nếu biên bị gãy khúc khi quét ngang, chỉ cần tách miền D = D₁ ∪ D₂.",
    ),
    (
        "s09_classic_pair",
        "Ngoài e mũ y bình phương, ba nhân vật quen mặt cũng được giải cứu y hệt bằng chiêu đổi thứ tự này là: sin của y chia y, cô-sin của ích bình phương, và căn bậc hai của một cộng ích mũ ba.",
        "Các “khách quen” của chiêu đổi thứ tự: sin(y)/y  •  cos(x²)  •  √(1 + x³)!",
    ),
    (
        "s10_summary",
        "Tóm lại: hễ tích phân trong cùng bị tắc tịt, hãy dừng lại vẽ miền Đê và thử xoay lát cắt sang hướng vuông góc. Rất nhiều bài toán tưởng bất khả thi sẽ mở khóa chỉ trong hai dòng!",
        "Bị tắc ở tích phân trong? Vẽ miền D và xoay lát cắt 90° — mở khóa ngay trong 2 dòng!",
    ),
]
