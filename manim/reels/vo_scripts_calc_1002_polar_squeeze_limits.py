"""Vietnamese voiceover script for calc-1002-polar-squeeze-limits.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Một hàm hai biến tiến về không theo mọi đường thẳng đi qua gốc tọa độ, thế mà giới hạn của nó vẫn không tồn tại! Nghe thật nghịch lý phải không? Hôm nay ta vạch trần bẫy đường thẳng và nắm chắc vũ khí tọa độ cực!",
        "Tiến về 0 theo MỌI đường thẳng vẫn không có giới hạn — bẫy kinh điển của ℝ²!",
    ),
    (
        "s02_many_paths",
        "Trên trục số một chiều, ta chỉ có hai hướng tiến tới điểm a là trái và phải. Nhưng trên mặt phẳng hai chiều, có vô số cách đi về gốc không không: đường thẳng, parabol, đường cong xoắn ốc. Muốn có giới hạn, mọi con đường đều phải ra cùng một đáp số!",
        "Trên ℝ¹ chỉ có 2 hướng (trái/phải); trên ℝ² có VÔ SỐ đường tiến về (0, 0)!",
    ),
    (
        "s03_eps_delta_2d",
        "Trong định nghĩa epsilon delta trên mặt phẳng, ta không còn dùng khoảng mở mà dùng hình tròn bán kính delta quanh điểm a b. Với mọi epsilon dương, phải tìm được một hình tròn nhỏ sao cho mọi điểm bên trong nó đều có f x y lọt gọn quanh L!",
        "ε–δ trên ℝ²: 0 < √((x−a)²+(y−b)²) < δ ⇒ |f(x,y) − L| < ε.",
    ),
    (
        "s04_line_test",
        "Để bác bỏ sự tồn tại của giới hạn, ta chỉ cần tìm hai đường tiến khác nhau cho hai giá trị khác nhau. Ví dụ hàm x y chia cho x bình cộng y bình: dọc đường thẳng y bằng k x, giới hạn bằng k chia một cộng k bình, phụ thuộc trực tiếp vào độ dốc k!",
        "f = xy/(x²+y²): dọc y = kx cho k/(1+k²) phụ thuộc k ⇒ KHÔNG tồn tại!",
    ),
    (
        "s05_parabola_trap",
        "Giờ xem cú lừa kinh điển: hàm x y bình phương chia cho x bình cộng y mũ bốn! Nếu bạn thử mọi đường thẳng y bằng k x, kết quả luôn bằng không khi x tiến về không. Nhưng đừng vội kết luận giới hạn bằng không!",
        "Bẫy: f = xy²/(x²+y⁴) — dọc mọi đường thẳng y = kx đều tiến về 0!",
    ),
    (
        "s06_parabola_reveal",
        "Hãy thử rẽ theo đường cong parabol x bằng y bình phương! Thay vào hàm, tử số là y mũ bốn, mẫu số là hai y mũ bốn, rút gọn còn đúng một phần hai. Một đường thẳng cho không, một parabol cho một phần hai, nên giới hạn không hề tồn tại!",
        "Dọc parabol x = y²: f = y⁴/(2y⁴) = 1/2 ≠ 0 ⇒ giới hạn KHÔNG tồn tại!",
    ),
    (
        "s07_polar_weapon",
        "Vậy làm sao để chứng minh một giới hạn thực sự tồn tại mà không thể thử hết vô số đường? Hãy đổi sang tọa độ cực: x bằng r cos theta, y bằng r sin theta. Điểm tiến về gốc tương đương duy nhất với bán kính r tiến về không!",
        "Tọa độ cực: x = r cos θ, y = r sin θ — mọi đường đều gói gọn trong r → 0!",
    ),
    (
        "s08_uniform_bound",
        "Bí quyết sống còn là phải chặn trị tuyệt đối f r theta trừ L bởi một hàm g r chỉ phụ thuộc vào r, không còn góc theta nữa! Nếu g r tiến về không khi r tiến về không, theo nguyên lý kẹp giới hạn chắc chắn tồn tại và bằng L!",
        "Nguyên lý kẹp: |f(r,θ) − L| ≤ g(r) → 0 (ĐỘC LẬP với θ!) ⇒ lim = L ✓.",
    ),
    (
        "s09_continuity_check",
        "Ví dụ hàm x mũ ba chia cho x bình cộng y bình: đổi sang tọa độ cực được r cos mũ ba theta. Vì trị tuyệt đối cos mũ ba nhỏ hơn hoặc bằng một, toàn bộ bị chặn bởi r, tiến về không khi r về không. Do đó giới hạn chắc chắn bằng không!",
        "Ví dụ: |x³/(x²+y²)| = r|cos³θ| ≤ r → 0 ⇒ giới hạn = 0 (bất chấp mọi góc θ!).",
    ),
    (
        "s10_summary",
        "Quy trình hai chiều chuẩn chỉnh: nghi ngờ không tồn tại thì thử đường thẳng rồi thử parabol để tìm mâu thuẫn; nghi ngờ có giới hạn thì đổi tọa độ cực và chặn bởi hàm g r độc lập với góc theta!",
        "Bác bỏ: thử y = kx & x = y² • Chứng minh: tọa độ cực + chặn g(r) độc lập θ!",
    ),
]
