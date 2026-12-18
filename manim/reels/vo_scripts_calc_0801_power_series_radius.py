"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0801_power_series_radius.py:
Chuỗi lũy thừa: Bán kính hội tụ R và bí mật tại hai đầu mút.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Một chuỗi lũy thừa giống như một đa thức dài vô tận theo ích. Nhưng không phải giá trị ích nào thay vào cũng cho kết quả hữu hạn! Bán kính hội tụ Rờ sẽ vạch ra chính xác ranh giới giữa vùng sống hội tụ và vùng chết phân kỳ.",
        "Chuỗi lũy thừa là đa thức dài vô tận: vùng nào hội tụ, vùng nào phân kỳ? Bí mật nằm ở bán kính hội tụ R!",
    ),
    (
        "s02_form",
        "Chuỗi lũy thừa tâm ích không có dạng tổng a en-nờ nhân ích trừ ích không mũ en-nờ. Tâm ích không luôn nằm chính giữa vùng hội tụ, và các điểm hội tụ luôn tạo thành một khoảng đối xứng hoàn hảo quanh tâm đó.",
        "Dạng chuẩn:  ∑ aₙ (x − x₀)ⁿ.  Tâm x₀ luôn nằm chính giữa khoảng hội tụ đối xứng!",
    ),
    (
        "s03_three_cases",
        "Định lý nền tảng khẳng định chỉ có đúng ba kịch bản cho bán kính hội tụ Rờ: hoặc chuỗi chỉ hội tụ duy nhất tại tâm ích không với Rờ bằng không; hoặc hội tụ trên cả trục số với Rờ bằng vô cực; hoặc hội tụ trong khoảng mở tâm ích không bán kính Rờ hữu hạn.",
        "3 kịch bản duy nhất:  R = 0 (chỉ tại x₀)  •  0 < R < ∞ (khoảng đối xứng)  •  R = ∞ (mọi x ∈ ℝ).",
    ),
    (
        "s04_ratio_formula",
        "Để tìm nhanh Rờ, ta dùng tiêu chuẩn tỉ số D'Alembert: tính giới hạn Lờ của trị tuyệt đối a en-nờ cộng một chia a en-nờ. Khi đó bán kính hội tụ Rờ đơn giản là nghịch đảo một chia Lờ!",
        "Tìm R cực nhanh bằng tiêu chuẩn tỉ số:  R = lim |aₙ / aₙ₊₁|   (với L = lim |aₙ₊₁/aₙ|, R = 1/L).",
    ),
    (
        "s05_ex_finite",
        "Xét ví dụ kinh điển: tổng của ích mũ en-nờ chia en-nờ. Tỉ số a en-nờ chia a en-nờ cộng một bằng en-nờ cộng một chia en-nờ, tiến tới một. Vậy bán kính hội tụ là Rờ bằng một — chắc chắn hội tụ trên khoảng mở âm một đến một!",
        "Ví dụ: ∑ xⁿ/n ⇒ R = lim (n+1)/n = 1. Chắc chắn hội tụ trên (−1, 1) và phân kỳ khi |x| > 1!",
    ),
    (
        "s06_endpoints_mystery",
        "Nhưng còn hai điểm biên ích bằng âm một và ích bằng một thì sao? Tiêu chuẩn tỉ số luôn cho giới hạn bằng một tại biên — nghĩa là hoàn toàn bó tay! Bắt buộc ta phải thay trực tiếp từng đầu mút vào chuỗi để kiểm tra riêng.",
        "Tại hai đầu mút |x − x₀| = R, tiêu chuẩn tỉ số BÓ TAY (L = 1). Bắt buộc thay từng biên vào kiểm tra riêng!",
    ),
    (
        "s07_check_ends",
        "Thay ích bằng một vào tổng ích mũ en-nờ chia en-nờ, ta thu được chuỗi điều hòa một chia en-nờ — phân kỳ! Còn thay ích bằng âm một, ta thu được chuỗi đan dấu âm một mũ en-nờ chia en-nờ — hội tụ nhờ tiêu chuẩn Leibniz!",
        "Tại x = 1: ∑ 1/n (điều hòa) ⇒ PHÂN KỲ!   •   Tại x = −1: ∑ (−1)ⁿ/n (đan dấu) ⇒ HỘI TỤ!",
    ),
    (
        "s08_half_open",
        "Kết hợp lại, miền hội tụ của chuỗi này là nửa khoảng từ âm một có lấy dấu ngoặc vuông, đến một không lấy dấu ngoặc tròn. Đừng bao giờ kết luận vội khoảng mở mà quên xét hai đầu mút!",
        "Miền hội tụ cuối cùng:  [−1, 1)  (nửa đóng nửa mở!). Quên kiểm tra biên là mất điểm ngay!",
    ),
    (
        "s09_r_inf_ex",
        "Còn với chuỗi e mũ ích gồm tổng ích mũ en-nờ chia en-nờ giai thừa, giai thừa ở mẫu phình nhanh khủng khiếp nên tỉ số tiến tới vô cực: bán kính Rờ bằng vô cực — hội tụ cho mọi số thực ích!",
        "Ví dụ R = ∞:  eˣ = ∑ xⁿ/n!  ⇒  R = lim (n+1) = ∞  (hội tụ tuyệt đối với mọi x ∈ ℝ!).",
    ),
    (
        "s10_summary",
        "Tóm lại: dùng tiêu chuẩn tỉ số để khóa nhanh bán kính hội tụ Rờ, vẽ trục số đối xứng quanh tâm ích không, rồi luôn thay trực tiếp cả hai đầu mút để chốt chính xác dấu ngoặc vuông hay ngoặc tròn!",
        "Quy trình chuẩn: Tìm R bằng tỉ số → Vẽ (x₀−R, x₀+R) → Kiểm tra RIÊNG hai đầu mút để chốt [ ] hay ( )!",
    ),
]
