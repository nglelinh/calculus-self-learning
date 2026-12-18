"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1301_fubini_volume_slices.py:
Định lý Fubini: Cắt lát ổ bánh mì theo hai hướng đều cho cùng một thể tích.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Nếu bạn cầm một ổ bánh mì và cắt nó thành thật nhiều lát mỏng theo chiều dọc rồi cộng thể tích từng lát lại, bạn được tổng thể tích ổ bánh. Bây giờ xoay ngang con dao và cắt lại theo chiều vuông góc — tổng thể tích chắc chắn phải y hệt! Đó chính là linh hồn của định lý Fubini.",
        "Cắt ổ bánh mì theo chiều dọc hay chiều ngang rồi cộng từng lát mỏng lại, thể tích chắc chắn như nhau — đó là định lý Fubini!",
    ),
    (
        "s02_volume_setup",
        "Trên mặt phẳng ích y, xét một vùng hình chữ nhật Rờ gồm ích từ không đến hai và y từ không đến hai. Phía trên vùng đó là mặt cong z bằng ích bình nhân y. Ta muốn tính đúng thể tích khối bị kẹp giữa đáy Rờ và trần mặt cong này.",
        "Xét khối dưới mặt z = x²·y trên hình chữ nhật R = [0, 2] × [0, 2]. Ta tính thể tích V = ∬_R x²y dA bằng 2 cách cắt lát.",
    ),
    (
        "s03_slice_y_first",
        "Cách thứ nhất: giữ cố định ích trước, cắt thành một lát mỏng dựng đứng song song trục y. Diện tích của lát cắt tại vị trí ích là tích phân theo y từ không đến hai của ích bình nhân y — ra đúng hai ích bình.",
        "Cách 1 (tính theo y trước): diện tích lát cắt tại x là A(x) = ∫₀² x²y dy = x² · [y²/2]₀² = 2x².",
    ),
    (
        "s04_int_x_second",
        "Bây giờ gom toàn bộ các lát cắt này lại bằng cách lấy tích phân theo ích từ không đến hai của hai ích bình. Kết quả bằng hai nhân tám phần ba, ra mười sáu phần ba!",
        "Gom các lát theo x: V = ∫₀² 2x² dx = 2 · (8/3) = 16/3 ≈ 5,333.",
    ),
    (
        "s05_slice_x_first",
        "Bây giờ xoay ngang con dao! Cách thứ hai: giữ cố định y trước, cắt thành các lát song song trục ích. Diện tích lát cắt tại y là tích phân theo ích từ không đến hai của ích bình nhân y — ra tám phần ba nhân y.",
        "Cách 2 (tính theo x trước): diện tích lát cắt tại y là B(y) = ∫₀² x²y dx = y · (8/3) = (8/3)y.",
    ),
    (
        "s06_int_y_second",
        "Gom lại bằng tích phân theo y từ không đến hai của tám phần ba nhân y: ta thu được tám phần ba nhân hai, lại đúng bằng mười sáu phần ba! Hai hướng cắt hoàn toàn trùng khớp từng chữ số.",
        "Gom các lát theo y: V = ∫₀² (8/3)y dy = (8/3) · 2 = 16/3 ≈ 5,333 — khớp hoàn toàn với Cách 1!",
    ),
    (
        "s07_fubini_theorem",
        "Định lý Fubini khẳng định điều đó một cách chặt chẽ: hễ hàm ép liên tục trên hình chữ nhật Rờ, ta có quyền đổi thứ tự lấy tích phân đê y đê ích hay đê ích đê y tùy thích mà kết quả luôn bảo toàn tuyệt đối.",
        "Định lý Fubini: với f liên tục trên R = [a, b] × [c, d], ∫ₐᵇ(∫꜀ᵈ f dy)dx = ∫꜀ᵈ(∫ₐᵇ f dx)dy.",
    ),
    (
        "s08_separable_trick",
        "Đặc biệt khi hàm ép tách được thành tích gờ của ích nhân h của y trên hình chữ nhật, tích phân kép tách thẳng thành tích của hai tích phân một biến độc lập — tính nhanh gấp đôi!",
        "Mẹo tách biến: nếu f(x, y) = g(x)·h(y) trên hình chữ nhật, ∬ g(x)h(y) dA = (∫ₐᵇ g(x) dx) · (∫꜀ᵈ h(y) dy)!",
    ),
    (
        "s09_why_order_matters",
        "Và khi áp dụng vào bài toán thực tế, việc chọn đúng thứ tự có thể biến một tích phân bất khả thi thành một dòng gọn nhẹ! Ví dụ tích phân ích nhân xin ích bình nếu tích theo y trước sẽ mọc ra đúng thừa số ích giúp đổi biến siêu dễ.",
        "Chọn đúng thứ tự biến tích phân khó thành dễ: luôn nhìn xem tích theo x trước hay y trước sẽ cho nguyên hàm đơn giản hơn!",
    ),
    (
        "s10_summary",
        "Tóm lại, định lý Fubini biến tích phân kép thành hai lần tích phân một biến nối tiếp. Dù cắt lát theo hướng dọc hay ngang, thể tích luôn bất biến — hãy luôn chọn hướng cắt nào giúp bạn tính toán nhẹ nhàng nhất.",
        "Định lý Fubini: tích phân kép = hai tích phân một biến nối tiếp. Đổi thứ tự thoải mái để chọn hướng cắt dễ nhất!",
    ),
]
