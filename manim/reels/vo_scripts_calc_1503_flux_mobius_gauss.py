"""Vietnamese voiceover script for calc-1503-flux-mobius-gauss.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao đo lượng nước chảy xuyên qua một tấm lưới đánh cá đặt nghiêng giữa dòng suối? Và tại sao có một bề mặt kỳ quái đến mức bạn không thể định nghĩa nổi hướng đi xuyên qua là vào trong hay ra ngoài?",
        "Thông lượng qua bề mặt & nghịch lý dải Möbius không có hai mặt!",
    ),
    (
        "s02_orientation",
        "Trước khi nói về dòng chảy xuyên qua mặt, ta phải chọn một chiều dương bằng trường vectơ pháp tuyến đơn vị n liên tục trên toàn mặt. Với mặt kín như mặt cầu, quy ước chuẩn luôn là pháp tuyến hướng ra ngoài!",
        "Định hướng mặt: chọn trường pháp tuyến đơn vị n liên tục (mặt kín → hướng ra ngoài).",
    ),
    (
        "s03_flux_def",
        "Thông lượng của trường vectơ F qua mặt S đo tổng lưu lượng thành phần vuông góc xuyên qua bề mặt. Ta lấy tích vô hướng F nhân n rồi tích phân với d S. Dấu dương nghĩa là chảy cùng chiều n, âm là ngược chiều!",
        "Thông lượng: Φ = ∬_S F · n dS = ∬_S F · dS.",
    ),
    (
        "s04_cancel_norm",
        "Tin vui khi tính toán thực tế: vì n bằng r u nhân r v chia cho độ dài của nó, còn d S lại nhân ngược lại với đúng độ dài ấy, nên phần căn bậc hai tự triệt tiêu hoàn toàn! Công thức trở nên siêu gọn!",
        "Phép khử kỳ diệu: ∬_S F · n dS = ± ∬_D F(r(u, v)) · (r_u × r_v) du dv.",
    ),
    (
        "s05_graph_flux",
        "Nếu bề mặt là đồ thị hàm z bằng g của x phẩy y định hướng hướng lên trên, tích có hướng chỉ đơn giản là trừ g x, trừ g y, một. Nhân vô hướng với F là ra ngay tích phân phẳng trên hình chiếu D!",
        "Đồ thị z = g(x, y) hướng lên: Φ = ∬_D (−P g_x − Q g_y + R) dx dy.",
    ),
    (
        "s06_flip_sign",
        "Hãy nhớ quy tắc dấu tối quan trọng: nếu ta đảo ngược chiều pháp tuyến từ hướng ra ngoài sang hướng vào trong, thông lượng sẽ đổi dấu thành trừ Phi. Trong mọi bài thi, phải đọc kỹ cụm từ định hướng mặt trước khi tính!",
        "Đảo chiều pháp tuyến n → −n ⇒ thông lượng đổi dấu: Φ → −Φ!",
    ),
    (
        "s07_mobius",
        "Giờ là nghịch lý nổi tiếng nhất hình học: dải Möbius tạo bằng cách xoắn nửa vòng một băng giấy rồi dán hai đầu lại. Nếu trượt một vectơ pháp tuyến n đi đúng một vòng kín, nó quay về chỗ cũ trong tư thế bị lộn ngược hoàn toàn!",
        "Dải Möbius: mặt KHÔNG định hướng được ⇒ không thể định nghĩa thông lượng!",
    ),
    (
        "s08_gauss_point",
        "Ứng dụng vĩ đại nhất của thông lượng là định luật Gauss cho điện tích điểm q tại gốc tọa độ. Trường điện E giảm theo nghịch đảo bình phương khoảng cách, nhưng diện tích mặt cầu lại tăng theo bình phương — hai yếu tố khử sạch nhau!",
        "Định luật Gauss: Φ_E = ∯_S E · dS = q / ε₀  (không phụ thuộc bán kính R!).",
    ),
    (
        "s09_gauss_any",
        "Nhờ sự cân bằng hoàn hảo giữa nghịch đảo bình phương và diện tích cầu, thông lượng điện qua bất kỳ mặt kín nào bao quanh điện tích q đều bằng đúng q chia epsilon không — bất kể mặt đó méo mó ra sao!",
        "Mọi mặt kín bao quanh q đều cho đúng thông lượng q / ε₀!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: thông lượng đo dòng chảy xuyên qua mặt định hướng; căn bậc hai tự triệt tiêu khi dùng r u nhân r v; dải Möbius không định hướng được; và định luật Gauss cho kết quả bất biến q chia epsilon không!",
        "Φ = ∬ F·(r_u×r_v)dudv • Đổi hướng → −Φ • Möbius (1 phía) • Gauss: q/ε₀.",
    ),
]
