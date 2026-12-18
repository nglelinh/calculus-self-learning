"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1405_green_micro_to_macro.py:
Định lý Green: Từ xoáy vi mô bên trong đến lưu thông vĩ mô ngoài biên.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao để biết tổng công của một trường lực dọc theo đường biên bao quanh cả một miền phẳng mà không cần phải đi hết quãng đường biên ngoằn ngoèo đó? Định lý Green cho thấy câu trả lời nằm trọn ở những vòng xoáy tí hon bên trong miền.",
        "Làm sao tính lưu thông dọc theo đường biên ngoằn ngoèo? Định lý Green biến nó thành tổng các vòng xoáy tí hon bên trong miền!",
    ),
    (
        "s02_one_cell",
        "Hãy bắt đầu với một ô vuông thật nhỏ. Khi đi ngược chiều kim đồng hồ quanh bốn cạnh của ô này, lưu thông đo mức độ trường lực đẩy ta quay quanh tâm ô. Theo xấp xỉ tuyến tính, đại lượng đó chính là độ xoáy vĩ mô chia diện tích ô: đạo hàm riêng Q theo ích trừ đạo hàm riêng P theo y.",
        "Quanh một ô vuông nhỏ (ngược chiều kim đồng hồ), lưu thông ≈ (∂Q/∂x − ∂P/∂y) · ΔxΔy — tức độ xoáy vi mô nhân diện tích ô.",
    ),
    (
        "s03_two_cells",
        "Bây giờ đặt hai ô vuông nằm sát cạnh nhau và tính tổng lưu thông của cả hai ô. Hãy nhìn kỹ vào cạnh chung màu đỏ ở giữa: ô bên trái đi từ dưới lên, còn ô bên phải lại đi từ trên xuống!",
        "Đặt hai ô kề nhau: trên cạnh chung ở giữa, ô trái đi lên còn ô phải đi xuống — hai mũi tên ngược chiều nhau!",
    ),
    (
        "s04_cancel_interior",
        "Vì đi qua đúng cùng một đoạn thẳng theo hai chiều hoàn toàn ngược nhau, phần tích phân trên cạnh chung triệt tiêu nhau đúng bằng không! Tổng lưu thông của hai ô tự động rút gọn chỉ còn lại đúng đường viền chữ nhật bên ngoài.",
        "Hai tích phân trên cạnh chung ngược dấu nên triệt tiêu về 0! Chỉ còn lại lưu thông trên đường biên ngoài cùng.",
    ),
    (
        "s05_grid_2x2",
        "Mở rộng ra lưới hai nhân hai gồm bốn ô vuông: toàn bộ bốn cạnh chung bên trong đều bắt cặp ngược chiều và biến mất đồng loạt. Không một mẩu thông tin nào sót lại ở giữa, tất cả đều dồn ra vòng biên ngoài.",
        "Với lưới 2×2: cả 4 cạnh chung bên trong đều triệt tiêu từng cặp, chỉ còn lại vòng biên ngoài cùng ngược chiều kim đồng hồ.",
    ),
    (
        "s06_grid_4x4",
        "Tiếp tục chia nhỏ thành lưới bốn nhân bốn gồm mười sáu ô, rồi lưới tám nhân tám gồm sáu mươi tư ô. Dù có hàng trăm cạnh nội bộ, mọi cạnh nằm bên trong đều tự hủy sạch sẽ, còn tổng độ xoáy của tất cả các ô cộng lại vẫn đúng bằng lưu thông dọc theo đường biên ngoài cùng!",
        "Chia mịn 4×4 rồi 8×8: mọi cạnh bên trong đều tự hủy sạch sẽ, tổng xoáy vi mô = lưu thông vĩ mô ngoài biên!",
    ),
    (
        "s07_green_formula",
        "Khi kích thước ô co dần về không, tổng các ô biến thành tích phân kép trên toàn miền Dê. Ta thu được công thức Green kinh điển: tích phân đường kín P đê ích cộng Q đê y bằng tích phân kép của đạo hàm Q theo ích trừ đạo hàm P theo y.",
        "Định lý Green: ∮_∂D (P dx + Q dy) = ∬_D (∂Q/∂x − ∂P/∂y) dA (đường biên định hướng ngược chiều kim đồng hồ).",
    ),
    (
        "s08_area_trick",
        "Định lý Green có một ứng dụng kỳ diệu: tính diện tích chỉ bằng cách đi một vòng quanh biên! Chọn P bằng trừ một phần hai y và Q bằng một phần hai ích, khi đó độ xoáy bên trong luôn bằng đúng hằng số một.",
        "Chọn P = −y/2, Q = x/2 ⇒ ∂Q/∂x − ∂P/∂y = 1/2 − (−1/2) = 1. Khi đó ∬_D 1 dA chính là diện tích của miền D!",
    ),
    (
        "s09_ellipse_demo",
        "Áp dụng ngay cho hình elip có hai bán trục a và b: tham số hóa ích bằng a cốt tê, y bằng b xin tê với tê chạy từ không đến hai pi. Thay vào tích phân biên, hai số hạng cộng lại đúng bằng a nhân b, tích phân từ không đến hai pi rồi chia hai cho kết quả pi a b!",
        "Với elip x = a·cos t, y = b·sin t: ½∮(x dy − y dx) = ½∫₀²π ab(cos²t + sin²t) dt = πab!",
    ),
    (
        "s10_conservative_hint",
        "Một hệ quả nữa rất đáng nhớ: nếu trường lực không xoáy, tức đạo hàm Q theo ích bằng đạo hàm P theo y ở mọi nơi trong miền không có lỗ, thì theo định lý Green, lưu thông quanh mọi vòng kín đều bằng đúng không!",
        "Hệ quả: nếu ∂Q/∂x = ∂P/∂y trên miền không có lỗ (đơn liên), lưu thông quanh mọi vòng kín đều bằng 0!",
    ),
    (
        "s11_summary",
        "Tóm lại, định lý Green nối liền góc nhìn vi mô và vĩ mô: cộng toàn bộ độ xoáy tí hon ở bên trong luôn bằng đúng độ lưu thông đo được dọc theo hàng rào bên ngoài. Đây chính là bước đệm đẹp nhất để tiến lên định lý Stokes và định lý Gauss trong không gian ba chiều.",
        "Định lý Green: tổng xoáy vi mô bên trong = lưu thông vĩ mô ngoài biên. Bước đệm trực tiếp đến Stokes & Gauss!",
    ),
]
