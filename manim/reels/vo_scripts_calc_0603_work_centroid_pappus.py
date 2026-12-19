"""Vietnamese voiceover script for calc-0603-work-centroid-pappus.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Bơm cạn một bể nước hay tìm trọng tâm một mảnh kim loại cong: công thức vật lý phổ thông W bằng F nhân d lập tức bó tay! Bí quyết của giải tích chỉ nằm trong hai chữ: cắt lát!",
        "Khi lực hay quãng đường thay đổi, W = F·d bất lực — bí quyết giải tích là cắt lát vi phân.",
    ),
    (
        "s02_slice_idea",
        "Tại sao phải cắt lát? Khi bơm nước ra khỏi bể, lớp nước ở mặt trên chỉ cần nâng lên vài centimet, còn lớp nước dưới đáy phải nâng lên hết chiều cao bể. Mỗi lát nước mỏng có quãng đường nâng khác nhau!",
        "Mỗi lát nước mỏng ở độ cao y có quãng đường nâng h(y) khác nhau.",
    ),
    (
        "s03_work_steps",
        "Quy trình ba bước cho mọi bài toán công bơm nước: chọn trục tọa độ y, tính trọng lượng lát nước dF bằng khối lượng riêng nhân gia tốc trọng trường nhân diện tích mặt cắt A y d y, rồi nhân quãng đường nâng h y và lấy tích phân.",
        "3 bước tính công bơm nước: chọn trục y → dF = ρg·A(y)dy → W = ∫ h(y) dF.",
    ),
    (
        "s04_pump_example",
        "Thử ngay bể trụ đứng bán kính R, cao H đầy nước. Chọn y bằng không ở đáy bể. Mỗi lát nước có thể tích pi R bình d y và cần nâng một đoạn H trừ y. Tích phân từ không đến H cho kết quả cực đẹp: một nửa rho g pi R bình H bình!",
        "Bể trụ bán kính R, cao H: W = ∫₀ᴴ ρgπR²(H − y) dy = ½ ρgπR²H².",
    ),
    (
        "s05_pump_insight",
        "Hãy nhìn kỹ con số một nửa H trong đáp án! Toàn bộ công bơm cạn bể trụ đúng bằng công nâng trọn khối nước đó lên đúng độ cao của trọng tâm H chia hai. Một phép kiểm tra chéo siêu nhanh!",
        "Công bơm cạn đúng bằng nâng toàn bộ khối nước lên độ cao trọng tâm H/2!",
    ),
    (
        "s06_mass_1d",
        "Chuyển sang khối lượng thanh không đồng chất có mật độ rho x thay đổi dọc theo chiều dài. Ta cắt thanh thành các đoạn nhỏ d x, khối lượng mỗi đoạn là rho x d x. Tổng khối lượng là tích phân rho x d x, còn trọng tâm x ngang là mô men chia cho tổng khối lượng.",
        "Thanh 1D: M = ∫ ρ(x) dx và trọng tâm x̄ = (∫ x·ρ(x) dx) / M.",
    ),
    (
        "s07_centroid_2d",
        "Với bản phẳng đồng chất nằm giữa đồ thị y bằng f x và trục hoành, mật độ không đổi nên tự triệt tiêu. Tọa độ x ngang lấy trung bình có trọng số theo chiều cao f x, còn y ngang có thêm hệ số một phần hai vì trọng tâm mỗi dải đứng nằm đúng ở giữa chiều cao của nó!",
        "Bản phẳng đồng chất: x̄ = (1/A)∫ x f(x) dx, ȳ = (1/A)∫ ½[f(x)]² dx.",
    ),
    (
        "s08_symmetry",
        "Trước khi bấm tích phân tìm trọng tâm, luôn kiểm tra tính đối xứng! Nếu bản phẳng có trục đối xứng, trọng tâm chắc chắn nằm trên trục đó. Với nửa hình tròn trên trục hoành, ta biết ngay x ngang bằng không mà không cần tính một dòng nào!",
        "Trọng tâm luôn nằm trên trục đối xứng — nửa đĩa tròn trên Ox có ngay x̄ = 0!",
    ),
    (
        "s09_pappus",
        "Và đây là tuyệt chiêu Định lý Pappus: quay một miền phẳng diện tích A quanh trục ngoài, thể tích tạo thành bằng đúng diện tích A nhân quãng đường hai pi d mà trọng tâm vạch ra. Thể tích hình xuyến bán kính lớn R, bán kính nhỏ r ra ngay hai pi bình R r bình trong một dòng!",
        "Định lý Pappus: V = A · (2πd) → Hình xuyến có V = (πr²)(2πR) = 2π²Rr².",
    ),
    (
        "s10_summary",
        "Công cơ học, khối lượng, trọng tâm hay Định lý Pappus đều chung một linh hồn: chia nhỏ đại lượng biến thiên thành lát vi phân đồng nhất rồi cộng dồn bằng tích phân. Nắm vững tư duy cắt lát, mọi bài toán vật lý đều trở nên trong suốt!",
        "Chung một nguyên lý: cắt lát vi phân → nhân khoảng cách → cộng dồn bằng tích phân.",
    ),
]
