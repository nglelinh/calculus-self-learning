"""Vietnamese voiceover script for calc-0605-surplus-poiseuille.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao một mảng xơ vữa làm hẹp mạch máu chỉ mười phần trăm lại làm lưu lượng máu tụt gần ba mươi lăm phần trăm? Câu trả lời đến từ định luật Poiseuille với lũy thừa bậc bốn — cùng họ tích phân lát cắt với thặng dư kinh tế!",
        "Mạch máu hẹp 10% làm lưu lượng máu tụt ~35% — bí mật của định luật bậc 4!",
    ),
    (
        "s02_consumer_surplus",
        "Trong kinh tế học, người mua sẵn sàng trả mức giá cao hơn giá thị trường P sao. Phần chênh lệch giữa đường cầu D q và đường giá ngang P sao, tích phân từ không đến Q sao, chính là thặng dư tiêu dùng: số tiền mà người mua cảm thấy mình tiết kiệm được!",
        "Thặng dư tiêu dùng: CS = ∫₀^{Q*} [ D(q) − P* ] dq.",
    ),
    (
        "s03_producer_surplus",
        "Ngược lại, nhà sản xuất sẵn sàng bán ở mức giá thấp hơn P sao theo đường cung S q. Phần diện tích giữa đường giá P sao và đường cung S q là thặng dư sản xuất. Tổng hai phần diện tích là tổng phúc lợi xã hội đạt cực đại tại điểm cân bằng!",
        "Thặng dư sản xuất: PS = ∫₀^{Q*} [ P* − S(q) ] dq • Cân bằng: D(Q*) = S(Q*).",
    ),
    (
        "s04_present_value",
        "Chuyển sang tài chính liên tục: một đồng thu được sau t năm chỉ có giá trị hiện tại bằng e mũ trừ r t đồng. Với dòng thu nhập liên tục f t chảy suốt T năm ở lãi suất ghép liên tục r, giá trị hiện tại là tích phân của f t nhân e mũ trừ r t!",
        "Giá trị hiện tại dòng tiền liên tục: PV = ∫₀ᵀ f(t) e^{−rt} dt.",
    ),
    (
        "s05_poiseuille_setup",
        "Giờ quay lại ống mạch máu bán kính R, chiều dài L, chênh áp delta P. Dòng chảy tầng nhanh nhất ở tâm ống và đứng yên sát thành ống theo hồ sơ parabol: vận tốc v r bằng k nhân R bình trừ r bình!",
        "Hồ sơ parabol: v(r) = (ΔP / 4ηL) (R² − r²) — cực đại ở tâm, = 0 sát thành.",
    ),
    (
        "s06_ring_slice",
        "Để tính tổng lưu lượng máu Q qua mặt cắt tròn, ta cắt ống thành các vòng đồng tâm bán kính r, bề dày d r. Diện tích mỗi vòng là hai pi r d r. Nhân với vận tốc v r rồi tích phân từ không đến R!",
        "Lưu lượng: Q = ∫₀ᴿ v(r) · (2πr dr) = (πΔP / 2ηL) ∫₀ᴿ (R²r − r³) dr.",
    ),
    (
        "s07_poiseuille_law",
        "Tích phân của R bình r trừ r mũ ba từ không đến R cho đúng R mũ bốn chia bốn. Nhân vào ta được định luật Poiseuille huyền thoại: lưu lượng Q tỷ lệ thuận với lũy thừa bậc bốn của bán kính R!",
        "Định luật Poiseuille: Q = (π ΔP R⁴) / (8 η L) — tỷ lệ với R⁴!",
    ),
    (
        "s08_plaque_math",
        "Hãy thử con số thực tế! Khi bán kính giảm còn chín mươi phần trăm, tức không phẩy chín R, ta lấy không phẩy chín mũ bốn bằng khoảng không phẩy sáu năm sáu. Nghĩa là lưu lượng máu sụt tới hơn ba mươi bốn phần trăm! Bán kính giảm một nửa thì lưu lượng giảm tới mười sáu lần!",
        "R giảm 10% (0.9⁴ ≈ 0.656) ⇒ Q tụt 34.4%! • R giảm ½ ⇒ Q giảm 16 lần!",
    ),
    (
        "s09_cardiac_output",
        "Cùng một tư duy cộng dồn lưu lượng, bác sĩ đo cung lượng tim bằng phương pháp pha loãng thuốc nhuộm. Lượng thuốc M chia cho tích phân nồng độ c t theo thời gian cho đúng lưu lượng máu F chảy qua tim mỗi giây!",
        "Pha loãng thuốc nhuộm: F = M / ∫₀ᵀ c(t) dt (lưu lượng máu qua tim).",
    ),
    (
        "s10_summary",
        "Dù là thặng dư thị trường, giá trị hiện tại dòng tiền, định luật Poiseuille trong y học hay cung lượng tim, tất cả đều xoay quanh một nguyên lý: nhân hàm cường độ với phần tử diện tích hoặc thời gian rồi lấy tích phân!",
        "Cùng 1 tư duy: CS/PS (giá×lượng) • PV (chiết khấu e^{−rt}) • Poiseuille (R⁴).",
    ),
]
