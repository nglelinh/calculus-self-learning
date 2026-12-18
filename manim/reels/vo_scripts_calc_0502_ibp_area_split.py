"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0502_ibp_area_split.py:
Tích phân từng phần: Bí mật chia đôi hình chữ nhật và cách chọn u thông minh.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao tính tích phân của ích nhân cốt ích, hay lô-ga-rít tự nhiên của ích, khi phép đổi biến thông thường hoàn toàn bó tay? Tích phân từng phần thực chất chỉ là quy tắc tích viết ngược lại — và trên mặt phẳng u vê, nó là một bức tranh cắt hình chữ nhật đẹp tuyệt vời.",
        "Khi phép đổi biến bó tay với ∫x·cos x dx hay ∫ln x dx, tích phân từng phần chính là bức tranh cắt hình chữ nhật cực kỳ đẹp mắt!",
    ),
    (
        "s02_from_product",
        "Hãy bắt đầu từ quy tắc vi phân của một tích: đê của u nhân vê bằng u đê vê cộng vê đê u. Chuyển một số hạng sang vế kia rồi lấy tích phân hai vế, ta ngay lập tức có công thức: tích phân u đê vê bằng u nhân vê trừ đi tích phân vê đê u.",
        "Từ quy tắc tích d(u·v) = u dv + v du, lấy tích phân hai vế ta được: ∫u dv = u·v − ∫v du.",
    ),
    (
        "s03_rect_picture",
        "Nhưng hãy nhìn nó bằng mắt thường trên mặt phẳng tọa độ u vê! Xét một đường cong nối từ điểm xuất phát u một vê một đến điểm đích u hai vê hai. Hai vùng diện tích nằm hai bên đường cong bổ khuyết cho nhau thành một hình chữ L.",
        "Trên mặt phẳng (u, v), một đường cong từ (u₁, v₁) đến (u₂, v₂) chia hình chữ L thành hai vùng diện tích bổ khuyết cho nhau.",
    ),
    (
        "s04_two_integrals",
        "Vùng màu xanh nằm bên trái đường cong có các dải ngang rộng u, cao đê vê, nên diện tích chính là tích phân u đê vê. Vùng màu vàng nằm bên dưới đường cong có các dải dọc rộng đê u, cao vê, nên diện tích chính là tích phân vê đê u.",
        "Vùng xanh (bên trái): tổng dải ngang ∫u dv. Vùng vàng (bên dưới): tổng dải dọc ∫v du.",
    ),
    (
        "s05_area_subtraction",
        "Ghép hai vùng xanh và vàng lại, ta có đúng diện tích hình chữ nhật lớn u hai vê hai trừ đi hình chữ nhật nhỏ màu tối u một vê một ở góc dưới trái. Vì thế, muốn tìm vùng xanh khó tính, ta chỉ cần lấy hiệu hai hình chữ nhật trừ đi vùng vàng dễ tính!",
        "∫u dv + ∫v du = u₂v₂ − u₁v₁ ⇒ muốn tìm ∫u dv khó, chỉ cần lấy hiệu hai hình chữ nhật trừ đi ∫v du dễ!",
    ),
    (
        "s06_example_xcosx",
        "Áp dụng ngay cho tích phân ích nhân cốt ích đê ích. Nếu chọn u bằng ích thì khi lấy đạo hàm nó rơi xuống chỉ còn một, cực kỳ gọn! Phần còn lại đê vê là cốt ích đê ích, có nguyên hàm dễ dàng là xin ích.",
        "Ví dụ ∫x·cos x dx: chọn u = x (⇒ du = dx), dv = cos x dx (⇒ v = sin x).",
    ),
    (
        "s07_finish_xcosx",
        "Thay vào công thức: ta thu được ích nhân xin ích trừ đi tích phân xin ích đê ích. Tích phân mới chỉ còn một hàm lượng giác đơn giản, cho kết quả cuối cùng là ích xin ích cộng cốt ích cộng hằng số Cê!",
        "Thay vào: ∫x·cos x dx = x·sin x − ∫sin x dx = x·sin x + cos x + C!",
    ),
    (
        "s08_wrong_choice",
        "Điều gì xảy ra nếu ta chọn ngược lại: u bằng cốt ích và đê vê bằng ích đê ích? Lúc đó ích bị nâng bậc lên thành ích bình chia hai, khiến tích phân mới càng lúc càng phình to và rắc rối hơn ban đầu!",
        "Chọn ngược lại (u = cos x, dv = x dx): v = x²/2 làm bậc của x tăng vọt, tích phân mới càng phức tạp hơn!",
    ),
    (
        "s09_lnx_trick",
        "Một mẹo tuyệt hay nữa là tính tích phân lô-ga-rít tự nhiên của ích. Thoạt nhìn chỉ có một hàm duy nhất, nhưng ta có thể coi đê vê chính là một nhân đê ích! Chọn u bằng lốc-nê-pe ích, đạo hàm ra một chia ích; còn vê bằng ích. Nhân u phẩy với vê ra đúng một!",
        "Mẹo hay với ∫ln x dx: đặt u = ln x (du = dx/x), dv = 1·dx (v = x) ⇒ ∫ln x dx = x·ln x − ∫1 dx = x·ln x − x + C!",
    ),
    (
        "s10_liate_rule",
        "Để chọn u thật nhanh, hãy nhớ quy tắc ưu tiên quen thuộc từ trái sang phải: Lô-ga-rít, Hàm lượng giác ngược, Đại số đa thức, Lượng giác, và cuối cùng là Hàm mũ. Hàm nào đứng trước thì ưu tiên chọn làm u để khi đạo hàm nó đơn giản dần đi.",
        "Quy tắc chọn u ưu tiên (LIATE): Logarit → Lượng giác ngược (Inverse trig) → Đa thức (Algebraic) → Lượng giác (Trig) → Mũ (Exp).",
    ),
    (
        "s11_summary",
        "Tóm lại, tích phân từng phần không phải là công thức phải học vẹt. Đó là cách đổi một vùng diện tích khó lấy sang một vùng diện tích bù trừ dễ hơn nhờ hiệu hai hình chữ nhật — luôn nhớ chọn u sao cho đạo hàm của nó làm bài toán nhẹ đi.",
        "Tích phân từng phần: ∫u dv = uv − ∫v du — chuyển diện tích khó sang vùng bù trừ dễ nhờ chọn u hợp lý!",
    ),
]
