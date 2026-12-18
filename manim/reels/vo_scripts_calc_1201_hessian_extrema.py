"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1201_hessian_extrema.py:
Cực trị hàm hai biến: Phân loại bằng biệt thức Hessian D.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Ở hàm một biến, đạo hàm cấp hai dương là đáy cực tiểu, âm là đỉnh cực đại. Nhưng trên mặt cong ba chiều, đồ thị có thể ngửa lên theo hướng này và úp xuống theo hướng kia — tạo thành điểm yên ngựa! Biệt thức Hessian D sẽ phân biệt sạch sẽ cả ba dạng!",
        "Trên mặt cong 3D: đáy bát, đỉnh vòm hay yên ngựa? Biệt thức Hessian D phân loại ngay lập tức!",
    ),
    (
        "s02_crit_point",
        "Bước đầu tiên vẫn giống một biến: tìm các điểm dừng nơi mặt phẳng tiếp xúc nằm ngang hoàn toàn. Điều đó xảy ra khi cả hai đạo hàm riêng cấp một ép ích và ép y đồng thời bằng không — tức gradient bằng vectơ không.",
        "Bước 1 — Điểm dừng: giải hệ  fₓ(x, y) = 0  và  fᵧ(x, y) = 0  (∇f = 0).",
    ),
    (
        "s03_hessian_d",
        "Bước hai: lập biệt thức Hessian D tại điểm dừng. D bằng tích hai độ cong chính ép ích ích nhân ép y y, trừ đi bình phương đạo hàm hỗn hợp ép ích y. Đây chính là định thức của ma trận Hessian hai nhân hai!",
        "Bước 2 — Biệt thức Hessian:  D = det(H) = fₓₓ · fᵧᵧ − (fₓᵧ)².",
    ),
    (
        "s04_three_cases",
        "Quy luật phân loại cực kỳ gọn: nếu D dương, hai hướng cùng cong một chiều — lúc đó nhìn dấu ép ích ích: dương là cực tiểu, âm là cực đại. Nếu D âm, hai hướng cong ngược chiều nhau — chắc chắn là điểm yên ngựa!",
        "• D > 0, fₓₓ > 0: cực tiểu  • D > 0, fₓₓ < 0: cực đại  • D < 0: yên ngựa  • D = 0: chưa kết luận!",
    ),
    (
        "s05_mixed_why",
        "Vì sao phải trừ đi bình phương đạo hàm hỗn hợp ép ích y? Vì nếu mặt cong bị vặn chéo theo đường chéo bốn mươi lăm độ, ngay cả khi hai trục ích và y đều cong lên, hướng chéo vẫn có thể sụp xuống thành yên ngựa!",
        "Đừng quên số hạng −(fₓᵧ)²: độ vặn chéo có thể biến một điểm tưởng là đáy thành yên ngựa!",
    ),
    (
        "s06_example_fn",
        "Hãy thử ngay một ví dụ cực hay: ép của ích y bằng ích mũ ba cộng y mũ ba trừ ba ích y. Đạo hàm riêng cho hệ ba ích bình trừ ba y bằng không và ba y bình trừ ba ích bằng không.",
        "Ví dụ: f(x, y) = x³ + y³ − 3xy ⇒ hệ  x² = y  và  y² = x.",
    ),
    (
        "s07_two_pts",
        "Giải hệ ích bình bằng y và y bình bằng ích, ta tìm được đúng hai điểm dừng: gốc tọa độ không không, và điểm một một. Giờ tính các đạo hàm cấp hai: ép ích ích bằng sáu ích, ép y y bằng sáu y, và ép ích y luôn bằng âm ba.",
        "2 điểm dừng:  (0, 0)  và  (1, 1).   Đạo hàm cấp 2:  fₓₓ = 6x,  fᵧᵧ = 6y,  fₓᵧ = −3.",
    ),
    (
        "s08_pt_origin",
        "Kiểm tra gốc không không: ép ích ích bằng không, ép y y bằng không, ép ích y bằng âm ba. Biệt thức D bằng không trừ âm ba bình phương bằng âm chín, nhỏ hơn không! Vậy gốc không không chính là một điểm yên ngựa!",
        "Tại (0, 0):  D = 0·0 − (−3)² = −9 < 0  ⇒  ĐIỂM YÊN NGỰA!",
    ),
    (
        "s09_pt_one",
        "Kiểm tra điểm một một: ép ích ích bằng sáu, ép y y bằng sáu, ép ích y bằng âm ba. Biệt thức D bằng ba mươi sáu trừ chín bằng hai mươi bảy, dương! Cộng thêm ép ích ích bằng sáu dương, vậy một một là cực tiểu địa phương với giá trị âm một!",
        "Tại (1, 1):  D = 6·6 − (−3)² = 27 > 0,  fₓₓ = 6 > 0  ⇒  CỰC TIỂU ĐỊA PHƯƠNG (f = −1)!",
    ),
    (
        "s10_summary",
        "Tóm lại: giải hệ gradient bằng không để tìm điểm dừng, tính biệt thức Hessian D bằng ép ích ích nhân ép y y trừ ép ích y bình. Nhớ quy tắc: D dương xem dấu ép ích ích, D âm là yên ngựa, còn D bằng không phải kiểm tra sâu hơn!",
        "Quy trình Hessian:  ∇f = 0  →  D = fₓₓfᵧᵧ − fₓᵧ²  →  D>0 (cực trị), D<0 (yên ngựa), D=0 (chưa rõ)!",
    ),
]
