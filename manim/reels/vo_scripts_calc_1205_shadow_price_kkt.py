"""Vietnamese voiceover script for calc-1205-shadow-price-kkt.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Trong bài toán tối ưu có ràng buộc, con số nhân tử Lagrange lambda không hề là biến phụ vô nghĩa! Nó cho bạn biết ngay: nếu ngân sách tăng thêm đúng một đồng, lợi nhuận tối ưu sẽ tăng thêm bao nhiêu!",
        "Nhân tử Lagrange λ chính là 'giá bóng' của ràng buộc — tăng 1 đơn vị tài nguyên, tối ưu tăng λ!",
    ),
    (
        "s02_multi_constraints",
        "Khi có m ràng buộc đẳng thức g một bằng không đến g m bằng không, điều kiện cực trị Lagrange cực kỳ đẹp: gradient của hàm mục tiêu f phải là một tổ hợp tuyến tính của các gradient ràng buộc!",
        "Nhiều ràng buộc: ∇f(x*) = λ₁∇g₁(x*) + … + λ_m∇g_m(x*) và g_i(x*) = 0.",
    ),
    (
        "s03_licq_condition",
        "Nhưng coi chừng điều kiện chính quy! Các vectơ gradient ràng buộc tại điểm tối ưu phải độc lập tuyến tính với nhau. Nếu hai ràng buộc tiếp xúc trùng phương, quy tắc nhân tử Lagrange có thể sụp đổ!",
        "Điều kiện chính quy (LICQ): các vectơ ∇g₁, …, ∇g_m phải độc lập tuyến tính.",
    ),
    (
        "s04_shadow_price",
        "Giờ hãy giải mã ý nghĩa thực sự của lambda bằng định lý bao! Xét bài toán phụ thuộc mức ràng buộc c: g x bằng c. Đạo hàm giá trị tối ưu f sao theo c bằng đúng nhân tử lambda sao!",
        "Định lý Bao (Envelope): d f*(c) / dc = λ*(c) — chính là giá bóng (shadow price)!",
    ),
    (
        "s05_budget_example",
        "Thử ngay trong kinh tế: tối đa hóa hữu dụng với ràng buộc ngân sách c. Nếu giải ra lambda sao bằng hai, nghĩa là có thêm một trăm nghìn đồng ngân sách, mức hữu dụng tối ưu sẽ tăng xấp xỉ hai trăm nghìn đơn vị mà không cần giải lại toàn bộ bài toán!",
        "Δf* ≈ λ* · Δc — ước lượng tức thì giá trị của việc nới lỏng ràng buộc!",
    ),
    (
        "s06_kkt_intro",
        "Thực tế hầu hết ràng buộc là bất đẳng thức g x nhỏ hơn hoặc bằng không, ví dụ chi tiêu không vượt quá ngân sách. Khi đó hệ phương trình Lagrange được nâng cấp thành điều kiện KKT gồm bốn mảnh ghép chuẩn mực!",
        "Bất đẳng thức g_i(x) ≤ 0: nâng cấp Lagrange thành điều kiện KKT!",
    ),
    (
        "s07_kkt_four",
        "Bốn điều kiện KKT cho bài toán cực tiểu hóa f với ràng buộc g i nhỏ hơn hoặc bằng không: một là dừng gradient; hai là khả thi gốc g i nhỏ hơn hoặc bằng không; ba là khả thi đối ngẫu lambda i lớn hơn hoặc bằng không; và bốn là độ lệch bù lambda i nhân g i bằng không!",
        "4 điều kiện KKT (min f, g_i ≤ 0): dừng • g_i ≤ 0 • λ_i ≥ 0 • λ_i·g_i = 0.",
    ),
    (
        "s08_complementary_slack",
        "Phương trình độ lệch bù lambda i nhân g i bằng không có ý nghĩa trực quan cực hay! Nếu ràng buộc chưa chạm biên, tức g i âm, nó không cản trở gì nên giá bóng lambda i bằng không. Chỉ khi ràng buộc kích hoạt chạm biên g i bằng không thì lambda i mới có thể dương!",
        "Độ lệch bù: g_i < 0 (chưa chạm biên) ⇒ λ_i = 0 • λ_i > 0 ⇒ bắt buộc g_i = 0!",
    ),
    (
        "s09_svm_app",
        "Đó chính là trái tim của máy vectơ hỗ trợ SVM trong học máy! Hàng nghìn điểm dữ liệu nằm xa lề đều có lambda i bằng không nên bị loại khỏi mô hình. Chỉ một số ít điểm chạm đúng biên lề có lambda i dương — gọi là các vectơ hỗ trợ!",
        "Ứng dụng SVM: điểm nằm xa lề có λ_i = 0 • điểm chạm lề có λ_i > 0 (Support Vectors!).",
    ),
    (
        "s10_summary",
        "Tóm lại: nhiều ràng buộc ghép tuyến tính các gradient dưới điều kiện độc lập; nhân tử lambda là giá bóng đo độ nhạy theo định lý bao; còn KKT và độ lệch bù phân biệt rõ ràng buộc nào đang thực sự khóa chặt điểm tối ưu!",
        "Tóm tắt: ∇f = Σλ_i∇g_i • λ = df*/dc (giá bóng) • KKT & độ lệch bù λ_i·g_i = 0.",
    ),
]
