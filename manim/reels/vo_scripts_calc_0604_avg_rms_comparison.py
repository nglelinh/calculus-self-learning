"""Vietnamese voiceover script for calc-0604-avg-rms-comparison.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Điện lưới gia đình ghi hai trăm hai mươi vôn, nhưng điện áp trung bình trong một chu kỳ lại bằng đúng không! Vậy con số hai trăm hai mươi vôn ở đâu ra? Câu trả lời nằm ở giá trị hiệu dụng RMS!",
        "Điện áp AC có trung bình = 0 nhưng RMS = 220 V! Bí mật của bình phương trung bình.",
    ),
    (
        "s02_avg_meaning",
        "Giá trị trung bình của hàm số trên đoạn a b bằng một chia b trừ a nhân tích phân từ a đến b của f x. Về hình học, đó chính là chiều cao của một hình chữ nhật cùng bề rộng b trừ a sao cho diện tích bằng khít phần dưới đường cong!",
        "f_avg = (1/(b−a)) ∫ₐᵇ f(x) dx — san phẳng đồ thị thành hình chữ nhật cùng diện tích.",
    ),
    (
        "s03_mvt_integral",
        "Nếu hàm f liên tục trên đoạn a b, định lý giá trị trung bình tích phân đảm bảo chắc chắn tồn tại ít nhất một điểm c trong đoạn sao cho f tại c bằng đúng giá trị trung bình. Đường ngang y bằng f trung bình luôn cắt đồ thị ít nhất một lần!",
        "Định lý GTTB tích phân: ∃ c ∈ [a, b] sao cho f(c) = f_avg.",
    ),
    (
        "s04_ac_avg_zero",
        "Áp dụng ngay cho dòng điện xoay chiều u t bằng U không nhân sin omega t trên một chu kỳ T. Nửa chu kỳ đầu dương, nửa chu kỳ sau âm đối xứng nên triệt tiêu nhau hoàn toàn. Giá trị trung bình đúng bằng không!",
        "Với u(t) = U₀ sin(ωt): trung bình cả chu kỳ = 0 (nửa dương khử nửa âm).",
    ),
    (
        "s05_power_needs_square",
        "Nhưng công suất tỏa nhiệt trên điện trở R bằng u bình chia R! Vì bình phương luôn dương nên dòng điện vẫn nung nóng dây tóc bóng đèn dù trung bình bằng không. Muốn đo đúng năng lượng, ta phải bình phương trước khi lấy trung bình!",
        "Công suất P = u²/R ≥ 0 — phải bình phương trước khi tính trung bình!",
    ),
    (
        "s06_rms_formula",
        "Đó chính là định nghĩa RMS: lấy căn bậc hai của trung bình bình phương! Công thức gồm đúng ba bước ngược tên tiếng Anh: bình phương hàm số, lấy trung bình trên đoạn a b, rồi khai căn bậc hai để trả về đúng đơn vị ban đầu!",
        "f_RMS = √[ (1/(b−a)) ∫ₐᵇ f(x)² dx ] — Bình phương → Trung bình → Khai căn.",
    ),
    (
        "s07_rms_sine",
        "Tính nhanh cho sóng sin U không sin omega t. Dùng công thức hạ bậc sin bình bằng một trừ cos hai góc chia hai. Trên một chu kỳ, cos hai góc có trung bình bằng không, nên trung bình của sin bình bằng đúng một phần hai. Khai căn ra ngay U không chia căn hai!",
        "Trung bình của sin²(ωt) = ½ ⇒ U_RMS = U₀ / √2 ≈ 0.707 U₀!",
    ),
    (
        "s08_220v_peak",
        "Vậy ổ cắm hai trăm hai mươi vôn hiệu dụng có đỉnh cao nhất là bao nhiêu? Nhân hai trăm hai mươi với căn hai, ta được khoảng ba trăm mười một vôn! Đó là lý do tụ điện và lớp cách điện phải chịu được điện áp vượt trên ba trăm mười vôn!",
        "U_RMS = 220 V ⇒ Điện áp đỉnh U₀ = 220√2 ≈ 311 V!",
    ),
    (
        "s09_cauchy_schwarz",
        "Một bất đẳng thức cực đẹp luôn đúng với mọi hàm liên tục: trị tuyệt đối của giá trị trung bình luôn nhỏ hơn hoặc bằng giá trị hiệu dụng RMS! Đây là hệ quả trực tiếp của bất đẳng thức Cauchy Schwarz. Dấu bằng chỉ xảy ra khi hàm là hằng số!",
        "Luôn đúng: |f_avg| ≤ f_RMS (dấu = chỉ khi hàm f không đổi trên [a, b]).",
    ),
    (
        "s10_summary",
        "Tóm lại: giá trị trung bình san phẳng diện tích có dấu, định lý giá trị trung bình bảo đảm có điểm c đạt mức đó, còn RMS đo đúng cường độ năng lượng bình phương với hệ số một chia căn hai cho sóng sin!",
        "Tóm tắt: f_avg (diện tích) • f_RMS (năng lượng) • |f_avg| ≤ f_RMS • sin: U₀/√2.",
    ),
]
