"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1104_taylor_2d_quad.py:
Công thức Taylor nhiều biến — xấp xỉ bậc 1, xấp xỉ bậc 2 dạng ma trận Hessian và liên hệ cực trị.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Hàm hai biến phức tạp quanh một điểm trông giống cái gì nhất? Ở bậc một nó là một mặt phẳng nghiêng; thêm bậc hai, nó biến thành một mặt bát, mặt vòm, hoặc yên ngựa nhờ ma trận Hessian!",
        "Taylor 2 biến: Bậc 1 = mặt phẳng nghiêng • Bậc 2 = bát / vòm / yên ngựa (Hessian)!",
    ),
    (
        "s02_recall_1d",
        "Nhắc lại Taylor một biến cực quen thuộc: giá trị hàm cộng đạo hàm nhân bước hát, cộng một phần hai đạo hàm cấp hai nhân hát bình — cấu trúc nhiều biến giữ nguyên đúng bộ khung này!",
        "1 biến: f(a + h) ≈ f(a) + f′(a)·h + ½ f″(a)·h².",
    ),
    (
        "s03_taylor_2d_order1",
        "Ở bậc một cho hàm hai biến, đạo hàm biến thành véc-tơ gradient! Công thức rút gọn thành ép tại a cộng tích vô hướng của gradient ép với véc-tơ bước nhảy hát — chính là mặt phẳng tiếp xúc.",
        "Bậc 1 (2D): f(a + h) ≈ f(a) + ∇f(a)ᵀ h  (mặt phẳng tiếp xúc).",
    ),
    (
        "s04_taylor_2d_order2",
        "Sang bậc hai, số hạng mới là một phần hai nhân hát chuyển vị nhân ma trận Hessian nhân hát! Ma trận Hessian đóng đúng vai trò của đạo hàm cấp hai trong không gian nhiều chiều.",
        "Bậc 2 (2D):  + ½ · hᵀ H(a) h   (dạng toàn phương của Hessian!).",
    ),
    (
        "s05_expand_xy",
        "Khai triển dạng toàn phương ra hai biến đê ích và đê y: ta có ép ích ích nhân đê ích bình, cộng hai ép ích y nhân đê ích đê y, cộng ép y y nhân đê y bình — đừng quên hệ số hai ở số hạng chéo!",
        "hᵀHh = f_xx·Δx² + 2 f_xy·ΔxΔy + f_yy·Δy²  (NHỚ hệ số 2 ở chéo!).",
    ),
    (
        "s06_why_factor2",
        "Tại sao có số hai ở giữa? Vì trong ma trận Hessian có cả ép ích y lẫn ép y ích, và nhờ định lý Schwarz hai đạo hàm chéo đó bằng nhau nên cộng lại thành hai lần!",
        "Nhờ định lý Schwarz: f_xy = f_yx  ⇒  f_xy·ΔxΔy + f_yx·ΔyΔx = 2 f_xy·ΔxΔy!",
    ),
    (
        "s07_example_exp",
        "Thử khai triển ép ích y bằng e mũ ích nhân cos y quanh gốc không không: tại gốc gradient bằng một không; đạo hàm cấp hai ra ép ích ích bằng một, ép ích y bằng không, ép y y bằng âm một!",
        "f(x, y) = eˣ cos y tại (0, 0):  f(x, y) ≈ 1 + x + ½(x² − y²)!",
    ),
    (
        "s08_saddle_seen",
        "Chỉ nhìn ngay hai số hạng bậc hai là ích bình trừ y bình, ta thấy đồ thị quanh gốc đi lên theo trục ích và đi xuống theo trục y — hiện nguyên hình một chiếc yên ngựa rõ mồn một!",
        "Bậc 2 có dạng x² − y²  ⇒  lên theo x, xuống theo y  ⇒  YÊN NGỰA!",
    ),
    (
        "s09_extrema_link",
        "Đó chính là lý do quy tắc kiểm tra cực trị bằng Hessian hoạt động: tại điểm dừng gradient bằng không, số hạng bậc một biến mất nên dấu của dạng toàn phương bậc hai quyết định đỉnh, đáy hay yên ngựa!",
        "Tại ∇f = 0: f(a+h) − f(a) ≈ ½ hᵀHh ⇒ dấu của Hessian quyết định cực trị!",
    ),
    (
        "s10_summary",
        "Tóm lại: Taylor nhiều biến là phiên bản ma trận cực đẹp của Taylor một biến — nhớ gradient cho độ nghiêng bậc một, Hessian kèm hệ số một phần hai cho độ cong bậc hai!",
        "Ghi nhớ: f(a + h) ≈ f(a) + ∇fᵀh + ½ hᵀHh (đừng quên hệ số 2 ở f_xy!).",
    ),
]
