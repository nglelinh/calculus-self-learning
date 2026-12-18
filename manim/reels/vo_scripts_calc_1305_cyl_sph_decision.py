"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1305_cyl_sph_decision.py:
Quy tắc 5 giây chọn tọa độ Trụ vs tọa độ Cầu trong tích phân ba, nhân tử Jacobian và ví dụ nón kem.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đứng trước một bài tích phân ba có đầy dấu căn bậc hai, làm sao chỉ mất năm giây để quyết định ngay nên đổi sang tọa độ Trụ hay tọa độ Cầu — và không bao giờ quên hệ số Da-cô-bi?",
        "5 giây chọn chuẩn Tọa độ Trụ vs Tọa độ Cầu trong tích phân ba!",
    ),
    (
        "s02_signature_rule",
        "Mẹo nhận diện siêu tốc: nhìn vào phương trình mặt biên! Nếu thấy cặp ích bình cộng y bình tách riêng khỏi dét như hình trụ hay pa-ra-bô-lô-ít, chọn ngay tọa độ Trụ. Nếu thấy bộ ba ích bình cộng y bình cộng dét bình, chọn ngay tọa độ Cầu!",
        "x² + y² riêng với z ⇒ TRỤ  •  x² + y² + z² đi cùng nhau ⇒ CẦU!",
    ),
    (
        "s03_cylindrical",
        "Tọa độ Trụ thực chất là tọa độ cực trên sàn Ô ích y ghép thêm chiều cao dét giữ nguyên! Công thức đổi biến là ích bằng rờ cốt thê-ta, y bằng rờ sin thê-ta, dét bằng dét, và phần tử thể tích đê vê bằng rờ đê dét đê rờ đê thê-ta.",
        "Tọa độ Trụ: x = r cos θ, y = r sin θ, z = z  ⇒  dV = r dz dr dθ.",
    ),
    (
        "s04_spherical",
        "Tọa độ Cầu dùng bán kính rô đo từ gốc tọa độ, góc cực phi tính từ trục Ô dét dương đi xuống từ không đến pi, và góc phương vị thê-ta xoay quanh trục dét từ không đến hai pi!",
        "Tọa độ Cầu: (ρ, φ, θ) với φ ∈ [0, π] (từ +Oz xuống), θ ∈ [0, 2π].",
    ),
    (
        "s05_sph_jacobian",
        "Nhân tử Da-cô-bi bắt buộc phải thuộc lòng trong tọa độ Cầu là rô bình sin phi! Thiếu mỗi hệ số rô bình sin phi này là mất trắng điểm cả bài tích phân — nhớ kiểm tra ngay khi viết lại dấu tích phân!",
        "Phần tử thể tích Cầu:  dV = ρ² sin φ  dρ dφ dθ   (đừng quên ρ² sin φ!).",
    ),
    (
        "s06_icecream_ex",
        "Xét bài toán nón kem kinh điển: khối E nằm bên trên mặt nón dét bằng căn ích bình cộng y bình và bên dưới mặt cầu ích bình cộng y bình cộng dét bình bằng bốn!",
        "Khối nón kem:  z ≥ √(x² + y²)  và  x² + y² + z² ≤ 4.",
    ),
    (
        "s07_icecream_bounds",
        "Đổi sang tọa độ Cầu, cả hai mặt cong biến thành hằng số tuyệt đẹp! Mặt cầu bán kính hai cho rô từ không đến hai; mặt nón góc bốn mươi lăm độ cho phi từ không đến pi chia bốn; còn thê-ta xoay đủ một vòng hai pi!",
        "Cận Cầu siêu gọn:  0 ≤ ρ ≤ 2  •  0 ≤ φ ≤ π/4  •  0 ≤ θ ≤ 2π!",
    ),
    (
        "s08_icecream_calc",
        "Vì cả ba cận đều là hằng số, ta tách thẳng thành tích ba tích phân một biến độc lập! Theo thê-ta ra hai pi, theo rô bình ra tám phần ba, theo sin phi ra một trừ căn hai chia hai — kết quả siêu gọn!",
        "V = (2π) · (8/3) · (1 − √2/2) = (8π/3)(2 − √2) ✓",
    ),
    (
        "s09_common_traps",
        "Hai cái bẫy hay mất điểm nhất: một là nhầm góc phi tính từ mặt sàn Ô ích y thay vì từ trục Ô dét dương; hai là gặp hình trụ ích bình cộng y bình bằng một lại cố ép sang tọa độ Cầu khiến cận rối tung!",
        "Bẫy: φ luôn đo từ trục +Oz xuống • Hình trụ x²+y²=1 tuyệt đối dùng Trụ!",
    ),
    (
        "s10_summary",
        "Tóm lại: thấy ích bình cộng y bình chọn Trụ với đê vê bằng rờ; thấy tổng ba bình phương hoặc mặt nón cộng mặt cầu chọn Cầu với rô bình sin phi — và luôn kiểm tra lại góc phi đo từ trục dét dương!",
        "Ghi nhớ: Trụ (r dz dr dθ) • Cầu (ρ² sin φ dρ dφ dθ) • φ đo từ +Oz!",
    ),
]
