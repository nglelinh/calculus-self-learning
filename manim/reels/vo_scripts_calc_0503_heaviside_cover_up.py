"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0503_heaviside_cover_up.py:
Phân tích phân thức hữu tỉ và mẹo che tay Heaviside siêu tốc.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tách phân thức năm ích trừ ba chia ích trừ một nhân ích cộng ba thành hai phân số đơn giản — bạn thường giải hệ phương trình mất hai phút? Với mẹo che tay Heaviside, bạn đọc thẳng đáp số trong đúng năm giây!",
        "(5x − 3) / [(x − 1)(x + 3)] = A/(x − 1) + B/(x + 3). Đọc ngay A và B trong 5 giây!",
    ),
    (
        "s02_step0_deg",
        "Trước khi tách, luôn kiểm tra bậc tử và bậc mẫu! Nếu bậc tử lớn hơn hoặc bằng bậc mẫu, hãy thực hiện phép chia đa thức trước để đưa phần phân thức còn lại về bậc tử nhỏ hơn bậc mẫu.",
        "Bước 0: kiểm tra bậc! Nếu deg(tử) ≥ deg(mẫu) ⇒ PHẢI chia đa thức trước!",
    ),
    (
        "s03_cover_idea",
        "Bây giờ tới tuyệt chiêu che tay Heaviside cho các nghiệm đơn ở mẫu: muốn tìm hệ số A phía trên nhân tử ích trừ r, hãy lấy ngón tay che đúng nhân tử ích trừ r ở phân thức gốc rồi thay ích bằng r vào phần còn lại!",
        "Mẹo che tay: muốn tìm hệ số trên (x − r), che (x − r) ở mẫu rồi thay x = r vào phần còn lại!",
    ),
    (
        "s04_find_a",
        "Tìm A trên ích trừ một: che nhân tử ích trừ một ở mẫu, còn lại năm ích trừ ba chia ích cộng ba. Thay ích bằng một: tử bằng năm trừ ba là hai, mẫu bằng một cộng ba là bốn — ra ngay A bằng một phần hai!",
        "Tìm A (x = 1): che (x − 1)  ⇒  A = (5·1 − 3) / (1 + 3) = 2 / 4 = 1/2 ✓",
    ),
    (
        "s05_find_b",
        "Tìm B trên ích cộng ba: che nhân tử ích cộng ba ở mẫu, còn lại năm ích trừ ba chia ích trừ một. Thay ích bằng âm ba: tử bằng âm mười tám, mẫu bằng âm bốn — ra ngay B bằng chín phần hai!",
        "Tìm B (x = −3): che (x + 3)  ⇒  B = (5·(−3) − 3) / (−3 − 1) = (−18)/(−4) = 9/2 ✓",
    ),
    (
        "s06_integrate",
        "Bây giờ việc lấy tích phân dễ như ăn kẹo! Mỗi phân thức dạng hằng số chia ích trừ r đều cho ngay lô-ga-rít tự nhiên của trị tuyệt đối ích trừ r. Đáp số chốt gọn một dòng!",
        "Tích phân: ∫ [(½)/(x−1) + (9/2)/(x+3)] dx = ½ ln|x−1| + (9/2) ln|x+3| + C!",
    ),
    (
        "s07_repeat_warn",
        "Cẩn thận khi mẫu có nghiệm bội như ích trừ một bình phương! Ta phải ghi đủ cả hai số hạng là A chia ích trừ một cộng B chia ích trừ một bình phương. Mẹo che tay tìm thẳng được B trên lũy thừa cao nhất.",
        "Nghiệm bội (x − 1)²: phải tách thành A/(x − 1) + B/(x − 1)²! Che tay tìm ngay B!",
    ),
    (
        "s08_quad_warn",
        "Nếu mẫu chứa nhân tử bậc hai vô nghiệm như ích bình cộng một, tử số trên phân thức tách phải là đa thức bậc nhất A ích cộng B! Nguyên hàm của nó tách thành một phần hai lô-ga-rít và hàm ac-tang.",
        "Bậc hai vô nghiệm (x² + 1): tử là Ax + B ⇒ cho ra ½ ln(x² + 1) và arctan x!",
    ),
    (
        "s09_check_tip",
        "Mẹo kiểm tra siêu tốc để không bao giờ tính nhầm dấu: thay thử một giá trị ích bất kỳ khác nghiệm mẫu — chẳng hạn ích bằng không — vào cả hai vế. Khớp số là yên tâm tuyệt đối!",
        "Kiểm chứng nhanh tại x = 0:  vế trái = (−3)/(−3) = 1  •  vế phải = −1/2 + 3/2 = 1 ✓",
    ),
    (
        "s10_summary",
        "Tóm lại: chia đa thức nếu bậc tử chưa nhỏ hơn bậc mẫu; dùng che tay Heaviside quét sạch nghiệm đơn trong năm giây; nhớ đúng dạng cho nghiệm bội và bậc hai vô nghiệm!",
        "Ghi nhớ: chia trước nếu cần • che tay nghiệm đơn • đủ dạng cho bội & bậc hai vô nghiệm!",
    ),
]
