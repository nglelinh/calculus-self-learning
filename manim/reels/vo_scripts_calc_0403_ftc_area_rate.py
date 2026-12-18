"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0403_ftc_area_rate.py:
Định lý cơ bản của giải tích: Vì sao đạo hàm của diện tích lại chính là chiều cao?

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đạo hàm đo độ dốc của tiếp tuyến, còn tích phân đo diện tích dưới đường cong. Thoạt nghe, hai bài toán này chẳng có gì liên quan đến nhau. Thế nhưng định lý cơ bản của giải tích lại khẳng định chúng thực chất là hai phép toán ngược chiều nhau.",
        "Đạo hàm đo độ dốc tiếp tuyến, tích phân đo diện tích dưới đường cong. Định lý cơ bản của giải tích khẳng định chúng là hai phép toán ngược nhau!",
    ),
    (
        "s02_area_function",
        "Để nhìn thấy mối liên hệ ấy, hãy biến tích phân thành một hàm số chuyển động. Ta cố định điểm đầu a, rồi cho ranh giới phải ích trượt dọc theo trục hoành. Khi ích tiến lên, phần diện tích được quét dưới đường cong lớn dần theo, ta gọi nó là hàm diện tích A của ích.",
        "Cố định a và cho ranh giới phải x trượt dọc trục hoành. Diện tích quét được dưới đường cong tạo thành hàm diện tích A(x) = ∫ₐˣ f(t) dt.",
    ),
    (
        "s03_tiny_strip",
        "Bây giờ đặt câu hỏi then chốt: tại vị trí ích, diện tích A đang tăng nhanh với tốc độ bao nhiêu? Ta cho ích nhích thêm một đoạn nhỏ h. Phần diện tích tăng thêm chính là một dải hẹp màu vàng nằm giữa ích và ích cộng h.",
        "Tại x, A(x) đang tăng nhanh bao nhiêu? Nhích x thêm một đoạn nhỏ h: phần diện tích tăng thêm ΔA là dải hẹp nằm giữa x và x + h.",
    ),
    (
        "s04_strip_approx",
        "Hãy nhìn kỹ dải hẹp này: đáy của nó rộng h, còn chiều cao gần như bằng đúng tung độ ép của ích. Vì vậy, phần diện tích tăng thêm xấp xỉ chiều cao ép của ích nhân với độ rộng h. Phía trên chỉ chênh một phần chóp cong cực kỳ nhỏ.",
        "Dải hẹp rộng h, cao xấp xỉ f(x), nên ΔA ≈ f(x)·h. Phần chóp cong phía trên chênh lệch rất nhỏ so với toàn bộ dải.",
    ),
    (
        "s05_divide_h",
        "Chia hai vế cho h, ta thu được tốc độ tăng trung bình của diện tích trên đoạn nhỏ vừa rồi gần bằng ép của ích. Bây giờ ta bóp nhỏ h dần về không: phần chóp cong biến mất, chiều cao thấp nhất và cao nhất của dải đều kẹp chặt vào ép của ích.",
        "Chia cả hai vế cho h: ΔA/h ≈ f(x). Khi cho h → 0, chiều cao min và max trên [x, x+h] đều hội tụ về đúng f(x)!",
    ),
    (
        "s06_ftc1_result",
        "Chính vì vậy, đạo hàm của hàm diện tích A phẩy của ích bằng đúng chiều cao ép của ích! Chỗ nào đồ thị cao, diện tích phình ra nhanh; chỗ nào đồ thị sát trục hoành, diện tích tăng rất chậm; còn khi đồ thị xuống dưới trục hoành, diện tích có dấu sẽ giảm đi.",
        "Do đó A'(x) = f(x)! Đồ thị càng cao, diện tích tăng càng nhanh; khi f(x) < 0, diện tích có dấu giảm dần.",
    ),
    (
        "s07_car_intuition",
        "Để thấy rõ hơn, hãy xem ví dụ thực tế quen thuộc nhất: một chiếc xe chạy với vận tốc thay đổi theo thời gian. Diện tích dưới đường cong vận tốc chính là quãng đường tích lũy mà xe đã đi được.",
        "Ví dụ thực tế: diện tích dưới đường cong vận tốc v(t) chính là quãng đường s(t) mà xe đã đi được.",
    ),
    (
        "s08_ftc2_telescope",
        "Nếu ta biết một nguyên hàm Ép lớn của ép nhỏ, thì hàm diện tích A của ích chỉ có thể sai khác Ép lớn một hằng số Cê. Thay giá trị tại điểm đầu a để tìm hằng số ấy, ta ngay lập tức có công thức kỳ diệu: tích phân từ a đến b bằng Ép lớn tại b trừ Ép lớn tại a.",
        "Nếu F' = f thì A(x) = F(x) + C. Vì A(a) = 0 nên C = −F(a), suy ra ∫ₐᵇ f(x) dx = F(b) − F(a).",
    ),
    (
        "s09_numeric_demo",
        "Hãy kiểm chứng trực tiếp với hàm ép của ích bằng ích bình trên đoạn từ không đến hai. Thay vì cộng hàng nghìn hình chữ nhật Riemann, ta chỉ cần nguyên hàm ích mũ ba chia ba. Thay hai vào được tám phần ba, thay không vào được không, hiệu đúng bằng tám phần ba!",
        "Kiểm chứng với ∫₀² x² dx: nguyên hàm F(x) = x³/3. Tính ngay F(2) − F(0) = 8/3 − 0 = 8/3 ≈ 2,667!",
    ),
    (
        "s10_two_directions",
        "Cầu nối của định lý cơ bản làm việc theo cả hai chiều: lấy đạo hàm của tích phân thì quay về hàm ban đầu; lấy tích phân của đạo hàm thì trả lại đúng độ chênh lệch giữa điểm cuối và điểm đầu.",
        "Hai chiều ngược nhau: d/dx ∫ₐˣ f(t) dt = f(x) và ∫ₐᵇ F'(x) dx = F(b) − F(a).",
    ),
    (
        "s11_summary",
        "Tóm lại, định lý cơ bản biến bài toán cộng vô hạn những mảnh nhỏ thành một phép trừ gọn gàng tại hai đầu mút. Nắm được hình ảnh dải diện tích mỏng h tiến về không, bạn đã hiểu trọn vẹn trái tim của giải tích.",
        "Định lý cơ bản biến tổng vô hạn thành phép trừ gọn gàng tại hai đầu mút — trái tim kết nối vi phân và tích phân.",
    ),
]
