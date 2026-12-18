"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0202_product_chain_geometry.py:
Hình học của Quy tắc tích và Quy tắc chuỗi.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Rất nhiều người mới học giải tích hay đoán nhầm rằng đạo hàm của một tích bằng tích các đạo hàm. Chỉ cần nhìn vào một hình chữ nhật đang nở ra, ta sẽ thấy ngay vì sao dự đoán đó sai, và công thức đúng thực ra đẹp đến bất ngờ.",
        "Nhiều người hay đoán nhầm (u·v)' = u'·v'. Chỉ cần nhìn một hình chữ nhật đang nở ra, ta sẽ thấy ngay công thức đúng đẹp đến bất ngờ.",
    ),
    (
        "s02_rect_setup",
        "Hãy tưởng tượng một hình chữ nhật có chiều rộng u phụ thuộc vào ích, và chiều cao vê cũng phụ thuộc vào ích. Diện tích của nó chính là tích u nhân vê.",
        "Xét hình chữ nhật có chiều rộng u(x) và chiều cao v(x). Diện tích của nó chính là tích A(x) = u(x)·v(x).",
    ),
    (
        "s03_rect_grow",
        "Khi biến ích nhích thêm một đoạn nhỏ đen-ta ích, chiều rộng tăng thêm đen-ta u và chiều cao tăng thêm đen-ta vê. Diện tích hình chữ nhật nở thêm đúng ba mảnh rõ rệt.",
        "Khi x tăng thêm Δx, chiều rộng tăng Δu và chiều cao tăng Δv. Diện tích nở thêm đúng ba mảnh rõ rệt.",
    ),
    (
        "s04_three_pieces",
        "Mảnh màu xanh bên phải có diện tích vê nhân đen-ta u. Mảnh màu vàng phía trên có diện tích u nhân đen-ta vê. Và ở góc trên bên phải là một ô vuông tí hon màu đỏ có diện tích đen-ta u nhân đen-ta vê.",
        "Mảnh phải: v·Δu. Mảnh trên: u·Δv. Và ô góc nhỏ màu đỏ ở góc trên phải: Δu·Δv.",
    ),
    (
        "s05_shrink_corner",
        "Bây giờ chia cả ba mảnh cho đen-ta ích để tìm tốc độ thay đổi diện tích, rồi cho đen-ta ích co dần về không. Hai dải xanh và vàng hội tụ về vê nhân u phẩy cộng u nhân vê phẩy. Riêng ô góc đỏ bị thu nhỏ theo cấp bậc hai nên biến mất hoàn toàn về không!",
        "Chia cho Δx rồi cho Δx → 0: hai dải tiến về v·u' + u·v', còn ô góc đỏ (Δu/Δx)·Δv → 0 và biến mất hoàn toàn!",
    ),
    (
        "s06_numeric_check",
        "Kiểm chứng nhanh bằng số: lấy u bằng ích bình và vê bằng ích lập phương tại ích bằng hai. Tích bằng ích mũ năm nên đạo hàm đúng phải là năm nhân hai mũ bốn, bằng tám mươi. Quy tắc tích cho bốn nhân tám cộng bốn nhân mười hai, đúng bằng tám mươi; còn đoán sai u phẩy nhân vê phẩy chỉ ra bốn mươi tám.",
        "Kiểm chứng với u = x², v = x³ tại x = 2: (x⁵)' = 5·2⁴ = 80. Quy tắc tích: 4·8 + 4·12 = 80; còn u'·v' chỉ ra 48 (sai!).",
    ),
    (
        "s07_chain_hook",
        "Tiếp theo là quy tắc chuỗi cho hàm hợp ép của gờ của ích. Thay vì nhớ máy móc, hãy hình dung hàm hợp như một cỗ máy phóng đại gồm hai tầng nối tiếp nhau trên ba trục số song song.",
        "Với quy tắc chuỗi cho hàm hợp f(g(x)), hãy hình dung đó là một cỗ máy phóng đại gồm hai tầng nối tiếp trên ba trục số song song.",
    ),
    (
        "s08_three_axes",
        "Trục thứ nhất là biến đầu vào ích. Hàm gờ ánh xạ ích sang biến trung gian u ở trục giữa. Rồi hàm ép lại ánh xạ u sang đầu ra y ở trục cuối cùng.",
        "Trục 1: đầu vào x. Hàm g ánh xạ x → u = g(x) ở trục giữa. Hàm f ánh xạ u → y = f(u) ở trục cuối.",
    ),
    (
        "s09_stage1_stretch",
        "Giả sử tại ích bằng một, ta lấy một khoảng nhỏ đen-ta ích có độ dài không phẩy một. Với u bằng ích bình, đạo hàm tại một bằng hai, nên tầng thứ nhất kéo giãn khoảng này rộng gấp đôi thành đen-ta u bằng không phẩy hai.",
        "Tại x = 1, khoảng Δx = 0,1 qua u = x² (có u'(1) = 2) bị kéo giãn gấp đôi thành Δu ≈ 0,2.",
    ),
    (
        "s10_stage2_stretch",
        "Ngay sau đó, khoảng đen-ta u này đi vào tầng thứ hai, ví dụ y bằng u lập phương. Tại u bằng một, đạo hàm bằng ba, nên tầng thứ hai lại kéo giãn tiếp gấp ba lần nữa, tạo thành đen-ta y bằng không phẩy sáu.",
        "Tiếp theo, Δu ≈ 0,2 đi qua y = u³ (có f'(1) = 3) bị kéo giãn tiếp gấp 3 lần thành Δy ≈ 0,6.",
    ),
    (
        "s11_multiply_rates",
        "Nhìn từ đầu vào ích sang thẳng đầu ra y: khoảng không phẩy một đã biến thành không phẩy sáu, tức là tổng hệ số phóng đại đúng bằng hai nhân ba bằng sáu! Đó chính là lý do các tốc độ thay đổi nhân với nhau trong quy tắc chuỗi.",
        "Tổng hệ số phóng đại từ x sang y là 2 × 3 = 6! Đó là lý do các đạo hàm nhân với nhau: dy/dx = (dy/du)·(du/dx).",
    ),
    (
        "s12_summary",
        "Tóm lại: quy tắc tích đến từ hai dải diện tích nở thêm của hình chữ nhật, còn quy tắc chuỗi đơn giản là phép nhân hai hệ số phóng đại nối tiếp. Nắm được hai hình ảnh này, bạn sẽ không bao giờ nhầm lẫn khi tính đạo hàm nữa.",
        "Quy tắc tích = hai dải diện tích nở thêm (u'v + uv'). Quy tắc chuỗi = nhân hai hệ số phóng đại nối tiếp f'(g(x))·g'(x).",
    ),
]
