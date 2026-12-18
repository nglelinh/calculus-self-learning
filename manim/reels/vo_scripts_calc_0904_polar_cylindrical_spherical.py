"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0904_polar_cylindrical_spherical.py:
Vì sao phải nhân thêm r, r và ρ² sin φ khi đổi sang tọa độ cực, trụ, cầu?

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Khi chuyển tích phân sang tọa độ cực, ta luôn phải nhân thêm một chữ rờ. Sang tọa độ cầu, hệ số phình thành rô bình nhân sin phi! Chúng không hề từ trên trời rơi xuống — chúng chính là chiều dài của những cạnh cung thực sự trong không gian!",
        "Vì sao đổi sang cực phải nhân r, sang cầu phải nhân ρ² sin φ? Đó chính là độ dài thật của các cạnh cung!",
    ),
    (
        "s02_polar_box",
        "Bắt đầu ở mặt phẳng cực với bán kính rờ và góc tê-ta. Khi tăng bán kính thêm đê rờ, ta đi một đoạn thẳng dài đúng đê rờ. Nhưng khi quay góc thêm đê tê-ta, ta quét một cung tròn dài rờ nhân đê tê-ta — càng xa gốc, cung càng rộng!",
        "Tọa độ cực: cạnh hướng tâm = dr  |  cạnh cung tròn = r · dθ ⇒ ô diện tích dA = r dr dθ.",
    ),
    (
        "s03_polar_area",
        "Thử ngay với hình tròn đường kính hai nằm lệch bên phải, có phương trình cực rờ bằng hai cô-sin tê-ta với tê-ta chạy từ âm pi chia hai đến pi chia hai. Lấy tích phân một phần hai rờ bình đê tê-ta, ta thu gọn ra ngay pi — khớp chính xác bán kính bằng một!",
        "Ví dụ: r = 2 cos θ trên [−π/2, π/2] ⇒ A = ½ ∫ (2 cos θ)² dθ = 2 ∫ cos²θ dθ = π (= π·1²!).",
    ),
    (
        "s04_cyl_setup",
        "Lên ba chiều, hệ tọa độ trụ đơn giản là lấy mặt phẳng cực rồi đùn thẳng theo trục zét. Hai cạnh đáy vẫn là đê rờ và rờ nhân đê tê-ta, còn chiều cao là đê zét. Nhân ba cạnh lại, phần tử thể tích là rờ đê rờ đê tê-ta đê zét.",
        "Tọa độ trụ = cực + trục z:  dV = (r dr dθ) · dz = r dr dθ dz.",
    ),
    (
        "s05_cyl_when",
        "Dùng tọa độ trụ mỗi khi vật thể có tính đối xứng quanh một trục thẳng đứng — chẳng hạn hình trụ tròn, hình nón, hay mặt paraboloid. Mọi biểu thức ích bình cộng y bình lập tức hóa thân gọn gàng thành rờ bình.",
        "Mẹo nhận diện tọa độ trụ: thấy hình trụ, nón, paraboloid hoặc x² + y² ⇒ chọn (r, θ, z)!",
    ),
    (
        "s06_sph_setup",
        "Còn trong tọa độ cầu, mỗi điểm được định vị bởi khoảng cách rô tới gốc, góc cực phi tính từ trục zét đi xuống, và góc phương vị tê-ta quanh trục zét. Ba cạnh của một hộp cầu nhỏ luôn vuông góc từng đôi một!",
        "Tọa độ cầu (ρ, φ, θ): khoảng cách ρ từ gốc, góc cực φ từ +Oz (0 đến π), góc vòng θ (0 đến 2π).",
    ),
    (
        "s07_sph_edges",
        "Đo chiều dài ba cạnh hộp cầu: cạnh xuyên tâm dài đê rô; cạnh đi xuống theo kinh tuyến nằm trên đường tròn bán kính rô nên dài rô đê phi; còn cạnh quay theo vĩ tuyến nằm trên vòng ngang bán kính rô sin phi, nên dài rô sin phi đê tê-ta!",
        "3 cạnh hộp cầu:  dρ  ×  (ρ dφ)  ×  (ρ sin φ dθ)  ⇒  dV = ρ² sin φ dρ dφ dθ!",
    ),
    (
        "s08_sph_volume",
        "Nhân ba cạnh lại ta được rô bình sin phi! Kiểm chứng nhanh bằng thể tích hình cầu bán kính Rờ: tích phân rô bình cho Rờ mũ ba chia ba, sin phi từ không đến pi cho hai, tê-ta cho hai pi. Nhân lại đúng bằng bốn phần ba pi Rờ mũ ba!",
        "Kiểm chứng: V = (∫₀ᴿ ρ² dρ)(∫₀ᵖⁱ sin φ dφ)(∫₀²ᵖⁱ dθ) = (R³/3) · 2 · 2π = (4/3)πR³!",
    ),
    (
        "s09_pick_coord",
        "Cách chọn hệ tọa độ trong ba giây: đối xứng quanh gốc O và thấy ích bình cộng y bình cộng zét bình thì chọn cầu; đối xứng quanh trục zét và thấy ích bình cộng y bình thì chọn trụ; hai chiều hình quạt hay vành khuyên thì chọn cực.",
        "Chọn nhanh:  x²+y² (2D) → Cực  |  x²+y² (3D) → Trụ  |  x²+y²+z² → Cầu!",
    ),
    (
        "s10_summary",
        "Tóm lại: đừng học vẹt các hệ số biến đổi! Chỉ cần nhân độ dài thật của hai hoặc ba cạnh vuông góc, bạn sẽ luôn nhớ chính xác rờ đê rờ đê tê-ta cho cực và trụ, và rô bình sin phi đê rô đê phi đê tê-ta cho tọa độ cầu.",
        "Nhớ bằng hình học:  Cực: r dr dθ  •  Trụ: r dr dθ dz  •  Cầu: ρ² sin φ dρ dφ dθ!",
    ),
]
