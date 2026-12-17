"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0702_geometric_p_series.py:
Hình vuông vô hạn của chuỗi hình học và ranh giới hội tụ của p-chuỗi.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Làm sao ta có thể cộng vô hạn những số dương lại với nhau mà tổng vẫn hữu hạn, không vượt quá một con số cố định? Hãy để một hình vuông đơn vị và một đường cong đơn giản trả lời câu hỏi này hoàn toàn bằng mắt thường.",
        "Làm sao cộng vô hạn số dương lại mà tổng vẫn hữu hạn? Một hình vuông đơn vị và một đường cong sẽ trả lời ngay bằng mắt thường.",
    ),
    (
        "s02_half_square",
        "Bắt đầu với một hình vuông cạnh bằng một, diện tích đúng bằng một. Ta tô màu nửa bên trái diện tích một phần hai. Nửa còn lại, ta cắt đôi tô một phần tư. Rồi lại cắt đôi phần dư tô một phần tám, một phần mười sáu, một phần ba mươi hai, cứ thế mãi mãi.",
        "Hình vuông diện tích 1: tô 1/2, rồi 1/4, 1/8, 1/16, 1/32… mỗi bước lấp đúng một nửa phần diện tích còn lại.",
    ),
    (
        "s03_half_sum",
        "Sau mỗi bước, khoảng trống màu tối còn sót lại giảm đi đúng một nửa và co dần về không. Vì mọi mảnh ghép nằm khít trong hình vuông đơn vị, tổng vô hạn một phần hai cộng một phần tư cộng một phần tám mãi mãi bằng đúng một.",
        "Phần trống còn lại (1/2)ⁿ → 0. Toàn bộ mảnh ghép lấp kín hình vuông đơn vị nên ∑ (1/2)ⁿ = 1.",
    ),
    (
        "s04_quarter_square",
        "Bây giờ thử với công bội rờ bằng một phần tư: tổng một phần tư cộng một phần mười sáu cộng một phần sáu mươi tư. Ta chia hình vuông đơn vị thành bốn góc phần tư bằng nhau, tô màu vàng góc dưới trái, màu xanh và màu tím hai góc kề, còn góc trên phải giữ lại để tiếp tục chia bốn.",
        "Với r = 1/4: chia hình vuông thành 4 phần bằng nhau, tô 3 màu (vàng, xanh, tím) cho 3 góc, và lặp lại vô hạn ở góc trên phải.",
    ),
    (
        "s05_quarter_sum",
        "Hãy để ý tính đối xứng tuyệt đẹp: ở mọi cấp độ chia nhỏ, ba màu vàng, xanh và tím luôn có diện tích hoàn toàn bằng nhau và cùng nhau lấp kín cả hình vuông đơn vị. Vậy riêng phần màu vàng phải chiếm đúng một phần ba diện tích, tức là tổng chuỗi bằng một phần ba!",
        "Ở mọi cấp chia, ba màu vàng, xanh, tím luôn có diện tích bằng nhau và lấp kín hình vuông. Vậy phần màu vàng chiếm đúng 1/3!",
    ),
    (
        "s06_general_geo",
        "Tổng quát với mọi công bội có trị tuyệt đối nhỏ hơn một, phần dư rờ mũ en-nờ co nhanh về không, nên chuỗi hình học luôn hội tụ về a chia một trừ rờ. Ngược lại, khi trị tuyệt đối của rờ lớn hơn hoặc bằng một, các số hạng không tiến về không nên tổng bùng nổ ra vô cực.",
        "Với |r| < 1, phần dư rⁿ → 0 nên ∑ a·rⁿ = a / (1 − r). Khi |r| ≥ 1, số hạng không tiến về 0 nên chuỗi phân kỳ.",
    ),
    (
        "s07_p_series_intro",
        "Nhưng không phải chuỗi nào có số hạng tiến về không cũng hội tụ! Hãy bước sang họ pê-chuỗi nổi tiếng: tổng của một chia en-nờ mũ pê. Chỉ cần thay đổi nhẹ số mũ pê quanh giá trị một, số phận của chuỗi đảo ngược hoàn toàn.",
        "Số hạng tiến về 0 chưa chắc hội tụ! Với p-chuỗi ∑ 1/nᵖ, chỉ cần thay đổi số mũ p quanh ngưỡng p = 1, số phận chuỗi đảo ngược hoàn toàn.",
    ),
    (
        "s08_p1_harmonic",
        "Đầu tiên là trường hợp pê bằng một, chính là chuỗi điều hòa một cộng một phần hai cộng một phần ba cộng một phần tư. Ta dựng các cột hình chữ nhật rộng một, cao một phần en-nờ nằm trùm lên trên đường cong y bằng một chia ích.",
        "Khi p = 1 (chuỗi điều hòa ∑ 1/n): dựng các cột chữ nhật rộng 1, cao 1/n nằm trùm lên trên đường cong y = 1/x.",
    ),
    (
        "s09_p1_diverge",
        "Vì tổng diện tích các cột luôn lớn hơn diện tích dưới đường cong y bằng một chia ích, mà tích phân từ một đến en-nờ của một chia ích bằng lô-ga-rít tự nhiên của en-nờ, tăng mãi không có trần, nên chuỗi điều hòa chắc chắn phân kỳ ra vô cực dù nó tăng rất chậm.",
        "Tổng các cột luôn lớn hơn ∫₁ᴺ (1/x) dx = ln(N) → +∞. Chuỗi điều hòa tăng rất chậm nhưng vẫn phân kỳ ra vô cực.",
    ),
    (
        "s10_p2_basel",
        "Giờ nâng số mũ lên pê bằng hai: tổng một cộng một phần tư cộng một phần chín cộng một phần mười sáu. Từ cột thứ hai trở đi, ta dịch các cột hình chữ nhật sang trái một bước để chúng chui gọn xuống bên dưới đường cong y bằng một chia ích bình.",
        "Khi p = 2 (∑ 1/n²): từ cột thứ hai trở đi, các cột rộng 1, cao 1/n² chui gọn hoàn toàn xuống dưới đường cong y = 1/x².",
    ),
    (
        "s11_p2_converge",
        "Diện tích dưới đường cong một chia ích bình từ một đến vô cực hữu hạn và bằng đúng một. Cộng thêm cột đầu tiên có diện tích một, tổng chuỗi luôn bị chặn dưới hai, và Ơ-le đã chứng minh nó hội tụ chính xác về pi bình chia sáu, xấp xỉ một phẩy sáu bốn bốn chín.",
        "Vì ∫₁^∞ (1/x²) dx = 1, toàn bộ tổng bị chặn dưới 1 + 1 = 2 và hội tụ chính xác về π²/6 ≈ 1,6449 (bài toán Basel).",
    ),
    (
        "s12_summary",
        "Như vậy, số mũ pê bằng một chính là ranh giới sắc bén của pê-chuỗi: hễ pê lớn hơn một, phần đuôi tụt đủ nhanh để diện tích dưới đường cong hữu hạn và chuỗi hội tụ; còn khi pê nhỏ hơn hoặc bằng một, chuỗi luôn phân kỳ.",
        "Ranh giới sắc bén của p-chuỗi: hội tụ khi và chỉ khi p > 1, phân kỳ khi p ≤ 1.",
    ),
]
