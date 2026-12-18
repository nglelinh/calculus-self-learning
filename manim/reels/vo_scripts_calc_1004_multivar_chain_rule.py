"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1004_multivar_chain_rule.py:
Quy tắc dây chuyền nhiều biến: Nhân theo nhánh, cộng mọi con đường!

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Ở giải tích một biến, quy tắc dây chuyền chỉ là một đường thẳng duy nhất. Nhưng khi hàm zét phụ thuộc vào cả ích lẫn y, còn ích và y lại cùng biến thiên theo thời gian tê, thì một thay đổi nhỏ của tê sẽ truyền đến zét qua hai con đường song song!",
        "Quy tắc dây chuyền nhiều biến: thay đổi của t truyền tới z qua NHIỀU con đường song song!",
    ),
    (
        "s02_tree_rule",
        "Bí quyết không bao giờ sai là vẽ sơ đồ cây phụ thuộc: từ zét rẽ xuống hai nhánh ích và y; từ mỗi biến lại rẽ xuống tê. Luật vàng cực ngắn: đi dọc theo một nhánh thì nhân các đạo hàm, rồi cộng tổng tất cả các nhánh cùng dẫn tới tê!",
        "Luật vàng sơ đồ cây:  NHÂN dọc từng nhánh  →  CỘNG tất cả các nhánh cùng kết thúc ở biến đó!",
    ),
    (
        "s03_formula_1t",
        "Viết thành công thức cho trường hợp một tham số tê: đạo hàm toàn phần đê zét trên đê tê bằng đạo hàm riêng zét theo ích nhân đê ích trên đê tê, cộng đạo hàm riêng zét theo y nhân đê y trên đê tê.",
        "dz/dt  =  (∂z/∂x)·(dx/dt)  +  (∂z/∂y)·(dy/dt)   (đạo hàm toàn phần theo t).",
    ),
    (
        "s04_dot_grad",
        "Nhìn kỹ hơn, bạn sẽ nhận ra nó chính là tích vô hướng siêu đẹp giữa vectơ gradient của zét và vectơ vận tốc rờ phẩy của quỹ đạo ích tê, y tê! Hai khái niệm tưởng chừng khác nhau thực ra là một!",
        "Góc nhìn vectơ:  dz/dt  =  ∇z · r′(t)  =  (zₓ, zᵧ) · (x′(t), y′(t))!",
    ),
    (
        "s05_ex_setup",
        "Hãy thử một ví dụ cụ thể: zét bằng ích bình nhân y, trong khi vật chuyển động theo ích bằng tê bình và y bằng sin tê. Ta muốn tìm tốc độ thay đổi đê zét trên đê tê tại mọi thời điểm tê.",
        "Ví dụ: z = x² y   với   x(t) = t²,  y(t) = sin t.  Tìm dz/dt!",
    ),
    (
        "s06_ex_branches",
        "Tính nhanh bốn mảnh ghép trên hai nhánh: zét theo ích là hai ích y, nhân ích phẩy bằng hai tê; zét theo y là ích bình, nhân y phẩy bằng cô-sin tê. Cộng hai nhánh lại ta được hai ích y nhân hai tê cộng ích bình nhân cô-sin tê.",
        "Nhánh x: (2xy)(2t) = 4t³ sin t  •  Nhánh y: (x²)(cos t) = t⁴ cos t ⇒ tổng: 4t³ sin t + t⁴ cos t!",
    ),
    (
        "s07_ex_verify",
        "Kiểm chứng bằng cách thế trực tiếp trước khi đạo hàm: zét bằng tê mũ bốn nhân sin tê. Lấy đạo hàm theo quy tắc tích ta ra ngay bốn tê mũ ba sin tê cộng tê mũ bốn cô-sin tê — khớp hoàn toàn tuyệt đối!",
        "Kiểm chứng: z(t) = t⁴ sin t ⇒ dz/dt = 4t³ sin t + t⁴ cos t  (khớp 100%!).",
    ),
    (
        "s08_two_params",
        "Còn nếu ích và y phụ thuộc vào hai biến trung gian u và v? Không có gì thay đổi! Để tìm zét phẩy theo u, cứ vẽ sơ đồ cây rồi nhân và cộng đúng các nhánh kết thúc ở u — nhớ dùng ký hiệu đạo hàm riêng!",
        "Nhiều biến trung gian x(u,v), y(u,v):  ∂z/∂u = (∂z/∂x)(∂x/∂u) + (∂z/∂y)(∂y/∂u).",
    ),
    (
        "s09_notation_trap",
        "Cẩn thận ký hiệu dờ thẳng và đê cong: dờ thẳng dùng khi hàm cuối chỉ phụ thuộc một biến độc lập tê; còn đê cong luôn dùng khi hàm phụ thuộc nhiều biến độc lập như ích, y hay u, v.",
        "Ký hiệu chuẩn: d/dt (1 biến độc lập duy nhất)  •  ∂/∂u (đạo hàm riêng khi có nhiều biến độc lập).",
    ),
    (
        "s10_summary",
        "Tóm lại: gặp hàm hợp nhiều biến, luôn vẽ nhanh sơ đồ cây phụ thuộc. Nhớ quy tắc bất biến: nhân đạo hàm dọc theo từng nhánh và cộng tất cả các nhánh cùng dẫn tới biến cần tính!",
        "Sơ đồ cây: nhân theo nhánh, cộng các nhánh!  dz/dt = ∇z · r′(t)!",
    ),
]
