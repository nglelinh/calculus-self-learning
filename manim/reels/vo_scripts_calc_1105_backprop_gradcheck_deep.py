"""Vietnamese voiceover script for calc-1105-backprop-gradcheck-deep.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Một mạng nơ-ron hiện đại có hàng tỷ tham số, thế mà máy tính vẫn tính xong toàn bộ đạo hàm của chúng chỉ trong đúng một lượt chạy ngược! Bí mật không có gì thần bí: đó chính là quy tắc chuỗi của giải tích mang tên lan truyền ngược!",
        "Tính đạo hàm hàng tỷ tham số chỉ trong 1 lượt chạy ngược — phép màu quy tắc chuỗi!",
    ),
    (
        "s02_comp_graph",
        "Bất kỳ biểu thức toán học phức tạp nào cũng có thể bẻ nhỏ thành một đồ thị tính toán gồm các nút sơ cấp như cộng, nhân, sin, mũ. Trong lượt chạy xuôi, dữ liệu chảy từ trái sang phải để cho ra giá trị hàm mất mát L ở cuối cùng!",
        "Đồ thị tính toán: bẻ hàm lớn thành các nút cộng, nhân, exp, σ đơn giản.",
    ),
    (
        "s03_local_grad",
        "Trong lượt chạy ngược, mỗi nút chỉ cần nhớ đúng một con số: đạo hàm cục bộ của đầu ra theo đầu vào của riêng nó. Khi nhận được gradient từ phía sau gửi về, nút đó chỉ việc nhân với đạo hàm cục bộ rồi chuyền tiếp về phía trước!",
        "Quy tắc chuỗi tại mỗi nút: ∂L/∂x = (∂L/∂z) · (∂z/∂x) (nhận về × cục bộ).",
    ),
    (
        "s04_sum_branches",
        "Chuyện gì xảy ra nếu một biến x được dùng ở hai nhánh khác nhau trong mạng? Theo quy tắc chuỗi nhiều biến, gradient đổ về từ tất cả các nhánh sẽ được cộng dồn lại với nhau. Hiểu đơn giản: phân nhánh ở lượt xuôi thì cộng ở lượt ngược!",
        "Quy tắc nhánh: x rẽ k nhánh khi xuôi ⇒ cộng k gradient khi chạy ngược!",
    ),
    (
        "s05_gate_intuition",
        "Có ba cổng siêu dễ nhớ khi tính tay. Cổng cộng là bộ phân phối: giữ nguyên gradient chia cho cả hai nhánh. Cổng nhân là bộ đổi chỗ: gradient của x được nhân với giá trị của y. Còn cổng max là bộ định tuyến: chuyển hết gradient cho nhánh thắng!",
        "3 cổng vàng: (+) giữ nguyên • (×) đổi chỗ • (max) gửi hết về nhánh lớn hơn!",
    ),
    (
        "s06_reverse_vs_forward",
        "Vì sao học sâu luôn chọn lan truyền ngược thay vì tính sai phân hay lan truyền xuôi? Vì hàm mất mát là một số vô hướng duy nhất ở đầu ra, còn tham số là hàng triệu chiều ở đầu vào. Một lượt ngược cho đủ đạo hàm của tất cả tham số cùng lúc!",
        "Chi phí: sai phân/xuôi O(N) lượt • ngược (backprop) chỉ đúng O(1) lượt!",
    ),
    (
        "s07_logistic_neuron",
        "Xét một nơ-ron logistic kinh điển với hàm kích hoạt sigmoid. Điều kỳ diệu là đạo hàm của sigmoid viết gọn theo chính nó: sigma phẩy bằng sigma nhân một trừ sigma. Nhờ đó, lúc tính lượt ngược ta tận dụng luôn kết quả đã lưu từ lượt xuôi!",
        "Nơ-ron logistic: σ'(z) = σ(z)(1 − σ(z)) — dùng lại trực tiếp giá trị lượt xuôi!",
    ),
    (
        "s08_vanishing_grad",
        "Nhưng cũng chính công thức đó giải thích căn bệnh mất gradient: vì sigma nhân một trừ sigma đạt cực đại chỉ bằng một phần tư, qua nhiều lớp mạng sâu các số không phẩy hai lăm nhân liên tiếp khiến gradient teo nhỏ dần về không!",
        "Cảnh báo: σ'(z) ≤ 0.25! Qua 10 lớp, 0.25¹⁰ ≈ 10⁻⁶ ⇒ tắt ngúm gradient!",
    ),
    (
        "s09_gradcheck",
        "Khi tự lập trình backprop, làm sao biết mình không viết sai dấu? Hãy dùng kiểm tra gradient bằng sai phân trung tâm: f tại x cộng h trừ f tại x trừ h chia hai h. Nếu sai lệch tương đối dưới mười mũ trừ bảy thì code của bạn đã chuẩn!",
        "Gradcheck: so khớp backprop với (f(w+h) − f(w−h))/(2h), sai lệch < 10⁻⁷ ✓.",
    ),
    (
        "s10_summary",
        "Nhớ trọn bộ ba chìa khóa: đồ thị tính toán tách nhỏ đạo hàm; phân nhánh thì cộng gradient; và chi phí một lượt ngược biến việc huấn luyện mạng nơ-ron khổng lồ trở thành hiện thực!",
        "Đồ thị tính toán • 3 cổng (+, ×, max) • O(1) lượt ngược • Gradcheck!",
    ),
]
