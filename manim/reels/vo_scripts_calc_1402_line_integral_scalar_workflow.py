"""Vietnamese voiceover script for calc-1402-line-integral-scalar-workflow.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tính khối lượng một sợi dây thép uốn cong có mật độ thay đổi từng milimet: tích phân một biến trên trục thẳng không làm được! Đó chính là lý do tích phân đường loại một ra đời.",
        "Tính khối lượng sợi dây cong có mật độ thay đổi — đó là tích phân đường loại một.",
    ),
    (
        "s02_meaning",
        "Tích phân đường loại một có hai hình ảnh trực quan cực đẹp. Nếu f là mật độ tuyến tính, kết quả là tổng khối lượng sợi dây. Nếu f không âm trên mặt phẳng, kết quả là diện tích bức rèm dựng dọc theo đường cong C với chiều cao f!",
        "Ý nghĩa: khối lượng sợi dây cong hoặc diện tích bức rèm cao f(x, y) dựng trên C.",
    ),
    (
        "s03_ds_formula",
        "Trái tim của tích phân đường loại một là vi phân độ dài cung d s. Khi tham số hóa đường cong bởi x t và y t, định lý Pytago cho d s bằng căn bậc hai của x phẩy bình cộng y phẩy bình nhân d t. Trong không gian ba chiều, chỉ việc cộng thêm z phẩy bình!",
        "Vi phân độ dài cung: ds = √(x'(t)² + y'(t)²) dt (3D thêm + z'(t)²).",
    ),
    (
        "s04_three_steps",
        "Quy trình tính gồm đúng ba bước bất biến. Bước một: tham số hóa đường cong C với t chạy từ a đến b. Bước hai: tính tốc độ độ lớn r phẩy t để ra d s. Bước ba: thay x, y và d s vào tích phân một biến theo t rồi bấm kết quả!",
        "3 bước chuẩn: tham số hóa C → tính ‖r'(t)‖ dt → thay vào tích phân 1 biến theo t.",
    ),
    (
        "s05_param_toolkit",
        "Ghi nhớ ba kiểu tham số hóa kinh điển. Đoạn thẳng từ P đến Q dùng một trừ t nhân P cộng t nhân Q với t từ không đến một. Đồ thị y bằng g x thì chọn luôn x bằng t. Đường tròn bán kính R dùng R cos t, R sin t với d s gọn đẹp bằng đúng R d t!",
        "3 tham số hóa kinh điển: đoạn thẳng, đồ thị y = g(x), và đường tròn (ds = R dt).",
    ),
    (
        "s06_example_setup",
        "Làm ngay một ví dụ trọn vẹn: tính tích phân của hai cộng x bình y theo d s trên nửa đường tròn trên x bình cộng y bình bằng một. Chọn x bằng cos t, y bằng sin t với t chạy từ không đến pi. Ta có tốc độ bằng một nên d s bằng đúng d t!",
        "Ví dụ: ∫_C (2 + x²y) ds trên nửa đường tròn trên x² + y² = 1 → x = cos t, y = sin t, ds = dt.",
    ),
    (
        "s07_example_calc",
        "Thay vào tích phân theo t từ không đến pi của hai cộng cos bình t nhân sin t. Nguyên hàm của hai là hai t, còn nguyên hàm của cos bình t sin t là trừ cos mũ ba t chia ba. Thay cận từ không đến pi, ta thu được ngay hai pi cộng hai phần ba!",
        "∫₀^π (2 + cos²t sin t) dt = [2t − ⅓ cos³t]₀^π = 2π + 2/3.",
    ),
    (
        "s08_orientation",
        "Một tính chất cực quan trọng: tích phân đường loại một hoàn toàn không phụ thuộc vào chiều đi dọc đường cong! Dù đi từ A sang B hay ngược từ B về A, khối lượng sợi dây không hề đổi dấu. Điều này trái ngược hoàn toàn với tích phân đường loại hai!",
        "Đổi chiều cung C không đổi dấu: ∫_{−C} f ds = +∫_C f ds (khác tích phân đường loại hai!).",
    ),
    (
        "s09_symmetry_trap",
        "Và nhớ hai lưu ý vàng. Nếu cung C đối xứng qua trục tung mà hàm f lẻ theo x, tích phân bằng không ngay lập tức! Ngược lại, tuyệt đối không quên nhân tử độ lớn r phẩy t: thay d s bằng d t khi tốc độ khác một là sai ngay từ bước đầu!",
        "Mẹo: đối xứng hàm lẻ cho ngay 0 • Bẫy: quên nhân tử ‖r'(t)‖ khi đổi sang dt.",
    ),
    (
        "s10_summary",
        "Tóm lại: tham số hóa khéo đường cong C, tính chuẩn vi phân cung d s bằng độ lớn r phẩy t d t, tận dụng đối xứng và nhớ rằng chiều đi không làm đổi dấu tích phân đường loại một!",
        "Tóm tắt: tham số hóa → ds = ‖r'(t)‖ dt → tích phân 1 biến (không đổi dấu theo chiều).",
    ),
]
