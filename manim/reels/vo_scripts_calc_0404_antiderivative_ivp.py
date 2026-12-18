"""Vietnamese voiceover script for calc-0404-antiderivative-ivp.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao mọi đáp án nguyên hàm đều phải cộng thêm C, và nếu thiếu đúng chữ C đó thì bài toán coi như mất bản chất? Hãy xem ý nghĩa hình học của hằng số C và cách khóa chặt nó bằng bài toán giá trị đầu!",
        "Vì sao nguyên hàm luôn phải cộng +C? Bí mật nằm ở họ đường cong song song!",
    ),
    (
        "s02_definition",
        "F là một nguyên hàm của f trên khoảng I nếu đạo hàm F phẩy bằng đúng f tại mọi điểm thuộc I. Khi đó tập hợp tất cả mọi nguyên hàm chính là tích phân bất định của f, ký hiệu kèm cộng C.",
        "Định nghĩa: F'(x) = f(x) trên khoảng I ⇒ ∫ f(x) dx = F(x) + C.",
    ),
    (
        "s03_parallel_curves",
        "Vì sao lại là cộng C? Nếu hai hàm F và G có cùng đạo hàm trên một khoảng liên thông, thì hiệu của chúng có đạo hàm bằng không, nên chúng chỉ hơn kém nhau một hằng số C. Về hình học, đó là cả một họ đường cong dịch chuyển thẳng đứng song song!",
        "F' = G' trên khoảng liên thông ⇒ F(x) − G(x) = C (họ đường cong song song).",
    ),
    (
        "s04_domain_trap",
        "Coi chừng bẫy miền rời rạc cực hay gặp! Xét nguyên hàm của một chia x. Miền xác định bị xẻ đôi tại x bằng không thành hai khoảng riêng biệt. Vì vậy, nhánh âm và nhánh dương có thể mang hai hằng số C một và C hai hoàn toàn độc lập nhau!",
        "Bẫy miền rời rạc: ∫ (1/x) dx = ln|x| + C₁ (x > 0) và ln|x| + C₂ (x < 0).",
    ),
    (
        "s05_core_table",
        "Năm công thức nguyên hàm lõi cần thuộc lòng như phản xạ: lũy thừa x mũ n cộng một chia n cộng một với n khác trừ một; một chia x ra lờ nờ trị tuyệt đối x; e mũ x giữ nguyên; sin ra trừ cos; và cos ra sin!",
        "5 công thức lõi: x^{n+1}/(n+1), ln|x|, eˣ, −cos x, sin x (+ C).",
    ),
    (
        "s06_linearity",
        "Tích phân bất định có tính tuyến tính hoàn toàn: tách được phép cộng, phép trừ và kéo hằng số ra ngoài. Nhưng tuyệt đối không có quy tắc tách tích hay tách thương — muốn xử lý tích và thương phải dùng đổi biến hoặc từng phần!",
        "Tuyến tính: ∫(αf + βg) = α∫f + β∫g • KHÔNG tách tích ∫f·g ≠ (∫f)(∫g).",
    ),
    (
        "s07_ivp_steps",
        "Để chọn duy nhất một đường cong trong họ vô số đường cong, ta thêm điều kiện đầu y tại x không bằng y không. Quy trình chỉ có ba bước: tìm nguyên hàm tổng quát cộng C, thay x không và y không để giải ra C, rồi viết lại hàm số hoàn chỉnh!",
        "Bài toán giá trị đầu (IVP): tìm F(x) + C → thay (x₀, y₀) tìm C → kết luận hàm duy nhất.",
    ),
    (
        "s08_ivp_example",
        "Thử ngay bài toán rơi tự do với gia tốc a bằng trừ g, vận tốc đầu v không và độ cao đầu h không. Tích phân lần một ra vận tốc trừ g t cộng v không. Tích phân lần hai ra vị trí trừ một phần hai g t bình cộng v không t cộng h không!",
        "Rơi tự do: a = −g ⇒ v(t) = −gt + v₀ ⇒ y(t) = −½gt² + v₀t + h₀.",
    ),
    (
        "s09_check_rule",
        "Và đây là lợi thế tuyệt đối của bài toán nguyên hàm so với mọi dạng toán khác: bạn luôn tự kiểm tra đáp án đúng một trăm phần trăm! Chỉ cần lấy đạo hàm ngược lại kết quả, nếu khớp từng dấu và từng hệ số với hàm dưới dấu tích phân là chắc chắn đúng!",
        "Tự kiểm tra 100%: đạo hàm kết quả F'(x) phải khớp từng dấu với f(x)!",
    ),
    (
        "s10_summary",
        "Tóm lại: cộng C đại diện cho họ đường cong song song trên từng khoảng liên thông; đừng quên trị tuyệt đối trong lờ nờ x; dùng điều kiện đầu để khóa hằng số C; và luôn đạo hàm ngược để kiểm chứng kết quả!",
        "Tóm tắt: +C trên từng khoảng • ln|x| • giải C bằng IVP • đạo hàm ngược kiểm tra.",
    ),
]
