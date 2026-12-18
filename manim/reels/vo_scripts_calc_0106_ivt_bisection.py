"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0106_ivt_bisection.py:
Định lý giá trị trung gian (IVT), thuật toán chia đôi tìm nghiệm và phản ví dụ mất tính liên tục.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Hàm ép đổi dấu từ âm sang dương trên đoạn a đến b — liệu chắc chắn có nghiệm không? Câu trả lời là chưa chắc! Chỉ cần một cú nhảy đứt gãy nhỏ xíu thôi, đồ thị có thể vượt qua trục hoành mà không hề chạm vào nó.",
        "f(a) < 0 và f(b) > 0 chưa chắc có nghiệm nếu thiếu tính LIÊN TỤC!",
    ),
    (
        "s02_ivt_statement",
        "Định lý giá trị trung gian khẳng định: nếu ép liên tục trên đoạn đóng a b, và có ép a nhỏ hơn không nhỏ hơn ép b, thì chắc chắn tồn tại ít nhất một điểm xê nằm giữa a và b sao cho ép xê bằng không.",
        "IVT: f liên tục trên [a, b], f(a)·f(b) < 0  ⇒  ∃ c ∈ (a, b): f(c) = 0.",
    ),
    (
        "s03_geom_intuition",
        "Trực giác cực kỳ đời thường: bạn đi bộ liền mạch từ bờ dưới mặt sông lên bờ trên mặt sông thì kiểu gì cũng phải bước qua mực nước số không. Nghiệm ở đây có thể là một hoặc nhiều điểm cắt trục hoành.",
        "Đi liền mạch từ dưới lên trên trục hoành ⇒ bắt buộc phải cắt y = 0!",
    ),
    (
        "s04_jump_counter",
        "Còn nếu đồ thị bị gián đoạn như hàm một phần ích trên đoạn âm một đến một, tại âm một hàm âm, tại dương một hàm dương, nhưng tại không đồ thị vọt ra vô cực — hoàn toàn không có nghiệm nào cả!",
        "Phản ví dụ: f(x) = 1/x trên [−1, 1] đổi dấu nhưng gián đoạn tại 0 ⇒ VÔ NGHIỆM!",
    ),
    (
        "s05_bisection_idea",
        "Từ định lý giá trị trung gian, ta có ngay một thuật toán tìm nghiệm cực bền: phương pháp chia đôi. Ta lấy trung điểm m bằng a cộng b chia hai, rồi xem ép m cùng dấu với đầu nào.",
        "Chia đôi: lấy m = (a + b)/2, kiểm tra dấu f(m) để giữ nửa đoạn vẫn đổi dấu.",
    ),
    (
        "s06_bisection_example",
        "Thử giải ích mũ ba cộng ích trừ một bằng không trên đoạn không đến một: tại không giá trị âm một, tại một giá trị dương một. Trung điểm không phẩy năm cho âm không phẩy ba bảy lăm — nghiệm nằm ở nửa phải!",
        "f(x) = x³ + x − 1: f(0) = −1, f(1) = +1, f(0.5) = −0.375 ⇒ giữ [0.5, 1]!",
    ),
    (
        "s07_step2",
        "Tiếp tục chia đôi đoạn không phẩy năm đến một: trung điểm không phẩy bảy lăm cho giá trị dương khoảng không phẩy một bảy hai. Giờ nghiệm đã bị nhốt gọn trong khoảng từ không phẩy năm đến không phẩy bảy lăm!",
        "Bước 2: f(0.75) ≈ +0.172 > 0  ⇒  nhốt nghiệm trong [0.5, 0.75]!",
    ),
    (
        "s08_error_bound",
        "Điểm mạnh tuyệt vời của chia đôi là sai số sau en nờ bước luôn bị chặn chắc chắn bởi b trừ a chia hai mũ en nờ. Chỉ cần mười bước thôi, khoảng chứa nghiệm đã co lại hơn một nghìn lần!",
        "Sai số sau n bước: |c − mₙ| ≤ (b − a) / 2ⁿ  (10 bước ⇒ co lại > 1000×).",
    ),
    (
        "s09_checklist",
        "Ba điều cần kiểm tra trước khi dùng định lý giá trị trung gian: một, xác định rõ đoạn đóng a b; hai, chứng minh hàm liên tục trên cả đoạn đó; ba, kiểm tra ép a và ép b trái dấu.",
        "3 bước: (1) Đoạn đóng [a, b]  →  (2) Liên tục  →  (3) f(a)·f(b) < 0.",
    ),
    (
        "s10_summary",
        "Tóm lại: liên tục trên đoạn đóng chính là chiếc cầu nối không đứt giúp định lý giá trị trung gian đảm bảo nghiệm tồn tại, còn chia đôi biến bảo đảm đó thành con số chính xác đến tùy ý!",
        "Ghi nhớ: Liên tục bảo đảm có nghiệm • Chia đôi bắt gọn nghiệm tới mọi độ chính xác!",
    ),
]
