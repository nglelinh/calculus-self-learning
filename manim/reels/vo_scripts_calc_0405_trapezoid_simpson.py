"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0405_trapezoid_simpson.py:
Xấp xỉ tích phân: Từ hình thang đến quy tắc Simpson.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Không phải hàm số nào cũng tìm được nguyên hàm gọn đẹp — ngay cả hàm chuông Gauss e mũ trừ ích bình! Khi đó ta tính tích phân bằng cách xấp xỉ đồ thị bằng các hình đơn giản hơn: từ hình chữ nhật, lên hình thang, và đỉnh cao là đường parabol Simpson!",
        "Không tìm được nguyên hàm? Xấp xỉ tích phân bằng Hình thang (bậc 1) và Simpson (bậc 2 parabol)!",
    ),
    (
        "s02_ladder",
        "Hãy nhìn bậc thang nâng cấp tuyệt đẹp của giải tích số: tổng Riemann dùng các đoạn ngang bậc không; quy tắc hình thang nối hai đầu bằng đoạn thẳng bậc một; còn quy tắc Simpson nối ba điểm liên tiếp bằng một cung parabol bậc hai!",
        "3 bậc xấp xỉ:  Riemann (nằm ngang, bậc 0)  →  Hình thang (đoạn thẳng, bậc 1)  →  Simpson (parabol, bậc 2)!",
    ),
    (
        "s03_trap_formula",
        "Ở quy tắc hình thang, mỗi khoảng con rộng hát có diện tích là hát chia hai nhân tổng hai chiều cao trái phải. Cộng dồn en-nờ khoảng con, mọi điểm ở giữa đều xuất hiện đúng hai lần — tạo nên dãy hệ số một, hai, hai, ..., hai, một!",
        "Hình thang Tₙ = (h/2) [ y₀ + 2y₁ + 2y₂ + … + 2yₙ₋₁ + yₙ ]   (với h = (b − a)/n).",
    ),
    (
        "s04_trap_ex",
        "Thử trên tích phân quen thuộc ích bình từ không đến hai với en-nờ bằng hai, bước hát bằng một. Ta có ba điểm không không, một một, hai bốn. Thế vào công thức hình thang: một phần hai nhân không cộng hai nhân một cộng bốn, ra ba phẩy không không!",
        "Ví dụ ∫₀² x² dx (n = 2, h = 1):  T₂ = (1/2)[0 + 2(1) + 4] = 3,00  (so với đáp số đúng 8/3 ≈ 2,667).",
    ),
    (
        "s05_trap_error",
        "Vì đường parabol ích bình lõm lên, mọi dây cung thẳng đều nằm nhô phía trên đường cong — nên hình thang bị lệch dương không phẩy ba ba ba. Tin vui là sai số hình thang giảm tỉ lệ với một chia en-nờ bình: tăng gấp mười lần số đoạn thì sai số giảm tận một trăm lần!",
        "Sai số Hình thang cỡ O(1/n²):  tăng n lên 10 lần ⇒ sai số giảm 100 lần!",
    ),
    (
        "s06_simpson_formula",
        "Còn quy tắc Simpson ghép từng cặp hai khoảng con thành một đường parabol mượt mà. Yêu cầu số khoảng con en-nờ phải là số chẵn, và dãy hệ số vàng cực kỳ dễ nhớ: một, bốn, hai, bốn, ..., bốn, một — nhân với hát chia ba!",
        "Simpson Sₙ = (h/3) [ y₀ + 4y₁ + 2y₂ + 4y₃ + … + 4yₙ₋₁ + yₙ ]   (bắt buộc n chẵn!).",
    ),
    (
        "s07_simpson_ex",
        "Áp dụng ngay cho ích bình từ không đến hai với vẫn đúng ba điểm cũ: một phần ba nhân không cộng bốn nhân một cộng bốn, bằng đúng tám phần ba — sai số bằng không tuyệt đối! Vì bản thân đường cong đã là parabol!",
        "Cùng 3 điểm trên ∫₀² x² dx:  S₂ = (1/3)[0 + 4(1) + 4] = 8/3 ≈ 2,667  (đúng tuyệt đối, sai số = 0!).",
    ),
    (
        "s08_simpson_bonus",
        "Điều kỳ diệu hơn nữa: do sự triệt tiêu đối xứng của các số hạng lẻ, quy tắc Simpson không chỉ chính xác cho đa thức bậc hai mà còn chính xác tuyệt đối cho cả đa thức bậc ba! Sai số của nó co siêu nhanh theo một chia en-nờ mũ bốn!",
        "Phép màu đối xứng: Simpson đúng tuyệt đối tới cả đa thức bậc 3! Sai số cỡ O(1/n⁴)!",
    ),
    (
        "s09_power_compare",
        "Thử tăng en-nờ lên mười lần: quy tắc điểm giữa và hình thang giảm sai số một trăm lần, còn Simpson giảm tận mười nghìn lần! Đó là lý do các máy tính khoa học và phần mềm kỹ thuật luôn ưa chuộng Simpson.",
        "Tăng n lên 10×:  Hình thang tốt hơn 100×   •   Simpson tốt hơn 10 000×!",
    ),
    (
        "s10_summary",
        "Tóm lại: hình thang dùng dây cung thẳng với hệ số một hai hai một và sai số một chia en-nờ bình; Simpson dùng cung parabol với số đoạn chẵn, hệ số một bốn hai bốn một và sai số siêu nhỏ một chia en-nờ mũ bốn!",
        "Ghi nhớ:  Hình thang (1-2-2-1, O(1/n²))   •   Simpson (n chẵn, 1-4-2-4-1, O(1/n⁴))!",
    ),
]
