"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0104_equivalent_infinitesimals.py:
Vô cùng bé tương đương và cái bẫy triệt tiêu trong tổng, hiệu.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Khi ích tiến về không, sin ích xấp xỉ ích, tan ích cũng xấp xỉ ích. Vậy giới hạn của tan ích trừ sin ích chia ích mũ ba có bằng không không? Câu trả lời là không — đáp số đúng là một phần hai! Đây chính là cái bẫy kinh điển nhất khi dùng vô cùng bé tương đương.",
        "Khi x → 0: sin x ~ x và tan x ~ x. Vậy lim (tan x − sin x)/x³ có bằng 0 không? KHÔNG — đáp số là 1/2!",
    ),
    (
        "s02_meaning",
        "Hai đại lượng ép và gờ được gọi là vô cùng bé tương đương khi ích tiến về không nếu tỉ số ép chia gờ tiến tới đúng bằng một. Nhờ vậy, rất sát gốc không, ta có thể thay thế hàm phức tạp bằng đa thức cực gọn.",
        "f(x) ~ g(x) khi x → 0  ⇔  lim_{x→0} f(x) / g(x) = 1. Rất sát 0, hai đồ thị dính chặt vào nhau!",
    ),
    (
        "s03_toolkit",
        "Bộ năm cặp tương đương quen thuộc nhất cần nằm lòng khi ích về không: sin ích tương đương ích, tan ích tương đương ích, e mũ ích trừ một tương đương ích, lô-ga-rít tự nhiên của một cộng ích tương đương ích, và một trừ cô-sin ích tương đương ích bình chia hai.",
        "5 cặp vàng khi x → 0: sin x ~ x  •  tan x ~ x  •  eˣ − 1 ~ x  •  ln(1+x) ~ x  •  1 − cos x ~ x²/2.",
    ),
    (
        "s04_safe_prod",
        "Trong phép nhân hoặc phép chia, bạn được phép thay thế vô cùng bé tương đương một cách an toàn tuyệt đối. Ví dụ sin của ba ích chia tan của hai ích: thay tử bằng ba ích, mẫu bằng hai ích, rút gọn ích là ra ngay ba phần hai.",
        "An toàn trong TÍCH / THƯƠNG: lim (sin 3x) / (tan 2x) = lim (3x) / (2x) = 3/2!",
    ),
    (
        "s05_danger_diff",
        "Thế nhưng trong phép cộng hoặc phép trừ, nếu hai số hạng đầu triệt tiêu sạch sẽ cho nhau, bạn tuyệt đối không được thay bậc một nữa! Bởi lúc đó phần sai số bậc cao hơn — vốn bị bỏ qua trước đây — lại trở thành nhân vật chính.",
        "Cảnh báo trong TỔNG / HIỆU: nếu số hạng đầu triệt tiêu nhau (x − x = 0), sai số bậc cao sẽ trở thành nhân vật chính!",
    ),
    (
        "s06_wrong_way",
        "Quay lại bài toán ban đầu: tan ích trừ sin ích chia ích mũ ba. Nếu vội vàng thay tan ích bằng ích và sin ích bằng ích, tử số biến thành ích trừ ích bằng không, dẫn tới kết luận sai lầm là giới hạn bằng không.",
        "Cách làm SAI: thay thô tan x ~ x và sin x ~ x ⇒ (x − x) / x³ = 0 (MẤT HẾT phần bậc 3!).",
    ),
    (
        "s07_taylor_fix",
        "Để cứu vãn, ta giữ lại tới số hạng bậc ba: tan ích bằng ích cộng ích mũ ba chia ba, còn sin ích bằng ích trừ ích mũ ba chia sáu. Bây giờ lấy hiệu: phần bậc nhất ích triệt tiêu, còn phần bậc ba cộng dồn thành ích mũ ba chia hai!",
        "Cách làm ĐÚNG (giữ tới bậc 3): tan x ≈ x + x³/3  và  sin x ≈ x − x³/6 ⇒ hiệu ≈ (1/3 + 1/6)x³ = x³/2!",
    ),
    (
        "s08_exact_ans",
        "Chia kết quả đó cho ích mũ ba ở mẫu, ta thấy ích mũ ba rút gọn sạch sẽ, để lại đáp số chính xác tuyệt đối là một phần hai! Con số này khớp hoàn toàn với phép tách nhân tử sin ích nhân một trừ cô-sin ích chia cô-sin ích.",
        "Chia cho x³: lim (tan x − sin x)/x³ = lim (x³/2)/x³ = 1/2! Kiểm chứng: sin x(1 − cos x)/(x³ cos x) → 1 · (1/2) / 1 = 1/2.",
    ),
    (
        "s09_factor_rule",
        "Một quy tắc vàng siêu nhanh để khỏi bao giờ sai: trước khi thay vô cùng bé tương đương trong một hiệu, hãy thử đặt nhân tử chung để biến hiệu thành tích — hoặc nâng khai triển lên bậc cao hơn cho tới khi không còn triệt tiêu.",
        "Quy tắc vàng: (1) Biến hiệu thành tích nếu được, hoặc (2) Khai triển cao thêm cho tới khi khác 0!",
    ),
    (
        "s10_summary",
        "Tóm lại: vô cùng bé tương đương là chiếc kéo rút gọn siêu tốc trong phép nhân và chia. Riêng với phép cộng trừ có triệt tiêu, hãy nhớ nâng bậc khai triển — bí quyết giúp bạn không bao giờ đánh rơi đáp số thật!",
        "Ghi nhớ: tương đương an toàn trong × và ÷; trong + và − có triệt tiêu phải giữ thêm bậc cao!",
    ),
]
