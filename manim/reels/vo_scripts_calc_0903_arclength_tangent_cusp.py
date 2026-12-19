"""Vietnamese voiceover script for calc-0903-arclength-tangent-cusp.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Một đường cong vẽ bằng phương trình hoàn toàn trơn tru, thế mà lại bỗng dưng gãy gập thành một cái mũi nhọn như đầu chim! Tại sao lại có nghịch lý đó? Và làm sao đo chính xác chiều dài của một sợi dây uốn lượn trong không gian?",
        "Đường cong trơn tru vẫn gãy thành mũi nhọn khi r'(t) = 0 — bí mật tham số!",
    ),
    (
        "s02_param_curve",
        "Thay vì ép y phải là hàm của x, đường cong tham số r t cho biết vị trí của một hạt đang chuyển động ở thời điểm t. Nhờ đó ta biểu diễn dễ dàng cả đường tròn, đường xoắn ốc, lẫn những quỹ đạo tự cắt nhau phức tạp!",
        "Hàm vectơ r(t) = (x(t), y(t), z(t)) — mô tả quỹ đạo hạt theo thời gian t.",
    ),
    (
        "s03_tangent_vector",
        "Đạo hàm r phẩy t cho ta vectơ tiếp tuyến chỉ hướng chuyển động và vận tốc tức thời của hạt. Trên mặt phẳng, độ dốc tiếp tuyến d y chia d x bằng đúng đạo hàm y phẩy t chia x phẩy t — miễn là x phẩy khác không!",
        "Vectơ tiếp tuyến r'(t) = (x'(t), y'(t), z'(t)) • Độ dốc: dy/dx = y'(t)/x'(t).",
    ),
    (
        "s04_cusp_trap",
        "Chuyện gì xảy ra nếu tại thời điểm t không, cả x phẩy lẫn y phẩy đều bằng không? Khi ấy hạt tạm đứng yên một tích tắc rồi bất ngờ đổi hướng! Trên đồ thị hiện ra điểm gãy mũi nhọn dù hàm r t hoàn toàn khả vi!",
        "Điểm mũi nhọn (cusp): xảy ra khi r'(t₀) = 0 (hạt dừng lại rồi quay ngược!).",
    ),
    (
        "s05_cycloid_example",
        "Ví dụ kinh điển là đường cycloid do một điểm trên vành bánh xe lăn vẽ ra: mỗi khi điểm đó chạm mặt đường, vận tốc của nó bằng không tròn trĩnh rồi bật thẳng lên, tạo thành một dãy mũi nhọn đều tăm tắp!",
        "Cycloid: điểm trên vành bánh xe chạm đất có r'(t) = 0 ⇒ tạo mũi nhọn!",
    ),
    (
        "s06_arc_length",
        "Để đo tổng chiều dài của đường cong từ a đến b, ta cộng dồn vô số đoạn thẳng vi phân nhỏ d s có độ dài bằng tốc độ r phẩy t nhân d t. Lấy tích phân của độ dài r phẩy t ta thu ngay công thức độ dài cung chuẩn!",
        "Độ dài cung: L = ∫_a^b |r'(t)| dt = ∫_a^b √(x'² + y'² + z'²) dt.",
    ),
    (
        "s07_reparam_intuition",
        "Một đường cong có thể đi qua nhanh hay chậm tùy cách chọn tham số t. Muốn chỉ giữ lại hình dạng thuần túy của đường cong mà không bận tâm tốc độ, ta tham số hóa lại theo chính quãng đường đã đi s!",
        "Hàm độ dài cung: s(t) = ∫_a^t |r'(u)| du — đo bằng thước dây dọc đường!",
    ),
    (
        "s08_unit_speed",
        "Khi dùng tham số độ dài cung s, hạt luôn chạy với tốc độ đơn vị không đổi: độ dài r phẩy theo s luôn bằng đúng một! Tính chất tuyệt vời đi kèm là vectơ tiếp tuyến và vectơ gia tốc luôn vuông góc hoàn hảo với nhau!",
        "Tham số tự nhiên s: |r'(s)| ≡ 1 ⇒ r'(s) ⊥ r''(s) tại mọi điểm!",
    ),
    (
        "s09_animation_app",
        "Trong đồ họa máy tính và game, nếu cho nhân vật chạy theo tham số t của đường cong Bézier thì chỗ thưa nó chạy vù vù, chỗ dày nó bò chậm rì. Muốn chuyển động đều tăm tắp, lập trình viên phải tham số hóa lại theo độ dài cung s!",
        "Ứng dụng đồ họa/game: arc-length parameterization giúp chuyển động đều tốc độ!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: r phẩy chỉ hướng tiếp tuyến; r phẩy bằng không báo hiệu điểm gãy mũi nhọn; tích phân độ dài r phẩy đo chiều dài cung; và tham số s cho tốc độ đơn vị bằng một!",
        "r'(t) (tiếp tuyến) • r'=0 (mũi nhọn) • L = ∫|r'|dt • |r'(s)| ≡ 1.",
    ),
]
