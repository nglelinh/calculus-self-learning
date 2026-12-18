"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1203_lagrange_parallel_gradients.py:
Nhân tử Lagrange: Vì sao cực trị có điều kiện xảy ra khi hai gradient cùng phương?

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Khi leo núi tự do, bạn chỉ cần dừng lại ở nơi mặt đất nằm ngang để đạt đỉnh. Nhưng nếu bị bắt buộc chỉ được đi theo một con đường mòn cố định, điểm cao nhất bạn chạm tới gần như không bao giờ nằm trên đỉnh núi! Vậy điều kiện toán học của nó là gì?",
        "Nếu chỉ được đi theo một con đường mòn cố định, điểm cao nhất hiếm khi là đỉnh núi. Vậy ta nhận ra nó bằng cách nào?",
    ),
    (
        "s02_setup",
        "Hãy xét một bài toán cụ thể rất đẹp: tìm giá trị lớn nhất của tích ép bằng ích nhân y, với điều kiện điểm ích y phải nằm trên đường tròn ích bình cộng y bình bằng hai.",
        "Bài toán: cực đại hóa f(x, y) = x·y trên đường ràng buộc g(x, y) = x² + y² = 2 (đường tròn bán kính √2).",
    ),
    (
        "s03_contours",
        "Trên mặt phẳng tọa độ, mỗi mức giá trị cê của hàm ép là một cặp đường hypebol đồng mức ích nhân y bằng cê. Khi ta tăng cê từ nhỏ lên lớn, các đường đồng mức dịch dần ra xa gốc tọa độ.",
        "Mỗi giá trị c tạo thành một đường đồng mức hypebol x·y = c. Tăng c dần, các đường mức dịch chuyển ra xa gốc tọa độ.",
    ),
    (
        "s04_crossing",
        "Hãy quan sát một điểm mà đường đồng mức còn cắt xuyên qua đường tròn ràng buộc. Tại đó, véctơ gradient của hàm ép hướng xiên sang một bên, nghĩa là ta vẫn có thể trượt dọc theo đường tròn theo hướng đó để giá trị ép tiếp tục tăng thêm nữa!",
        "Khi đường mức cắt xuyên qua đường tròn: đi dọc đường tròn về phía có thành phần ∇f dương, giá trị f vẫn tiếp tục tăng!",
    ),
    (
        "s05_tangent_moment",
        "Ta tiếp tục đẩy mức cê lên cao hơn, cho đến đúng khoảnh khắc đường hypebol không còn cắt mà vừa vặn tiếp xúc với đường tròn! Nếu đẩy cê lớn hơn dù chỉ một chút nữa, đường đồng mức sẽ tách hẳn khỏi đường tròn và không còn điểm nào thỏa mãn điều kiện.",
        "Tăng c đến khi đường mức vừa chạm tiếp xúc đường tròn: không thể tăng c thêm nữa mà vẫn còn nằm trên đường tròn!",
    ),
    (
        "s06_parallel_gradients",
        "Tại điểm tiếp xúc này, đường đồng mức của ép và đường ràng buộc gờ có chung một tiếp tuyến. Vì véctơ gradient luôn vuông góc với đường đồng mức của chính nó, nên hai véctơ gradient của ép và gradient của gờ buộc phải nằm cùng một phương!",
        "Hai đường cong chung tiếp tuyến ⇒ hai pháp tuyến cùng phương: ∇f = λ·∇g tại điểm cực trị có điều kiện!",
    ),
    (
        "s07_lambda_meaning",
        "Hệ số tỷ lệ lam-đa chính là nhân tử Lagrange. Nó đo độ nhạy của giá trị tối ưu khi ta nới rộng đường ràng buộc thêm một đơn vị — trong kinh tế học người ta thường gọi là giá bóng của tài nguyên.",
        "Nhân tử λ đo độ nhạy của giá trị tối ưu khi nới nhẹ ràng buộc g(x, y) = k (thường gọi là “giá bóng”).",
    ),
    (
        "s08_solve_algebra",
        "Bây giờ giải hệ phương trình Lagrange cho bài toán của chúng ta: y bằng hai lam-đa ích, ích bằng hai lam-đa y, và ích bình cộng y bình bằng hai. Ta nhanh chóng tìm được bốn điểm ứng viên nằm đối xứng tại bốn góc phần tư: cộng trừ một, cộng trừ một.",
        "Hệ Lagrange: y = 2λx, x = 2λy và x² + y² = 2 ⇒ 4 điểm ứng viên: (1, 1), (−1, −1), (1, −1), (−1, 1).",
    ),
    (
        "s09_max_and_min",
        "Hai điểm cùng dấu một một và âm một âm một cho giá trị lớn nhất bằng dương một, ứng với lam-đa bằng một phần hai. Hai điểm trái dấu cho giá trị nhỏ nhất bằng âm một, ứng với lam-đa bằng âm một phần hai — lúc này hai véctơ gradient ngược chiều nhau!",
        "Tại (1, 1) và (−1, −1): cực đại f = +1 (λ = +1/2, cùng chiều). Tại (1, −1) và (−1, 1): cực tiểu f = −1 (λ = −1/2, ngược chiều).",
    ),
    (
        "s10_shadow_price",
        "Kiểm tra nhanh ý nghĩa của lam-đa: khi nới bán kính ràng buộc từ k bằng hai lên k bằng hai phẩy hai, tức tăng đen-ta k bằng không phẩy hai, giá trị lớn nhất của ích nhân y tăng từ một lên một phẩy một — đúng bằng lam-đa nhân đen-ta k là không phẩy năm nhân không phẩy hai!",
        "Kiểm tra giá bóng: nới k từ 2 lên 2,2 (Δk = 0,2) ⇒ f_max tăng từ 1,0 lên 1,1 = λ·Δk = 0,5·0,2!",
    ),
    (
        "s11_summary",
        "Tóm lại, cực trị có điều kiện xảy ra khi bạn không còn đi ngang qua các đường đồng mức được nữa — tức là đường đồng mức vừa chạm đường ràng buộc và hai véctơ gradient thẳng hàng. Hiểu được hình ảnh này, nhân tử Lagrange trở nên hoàn toàn tự nhiên.",
        "Nguyên lý vàng: Cực trị có điều kiện ⇔ đường mức tiếp xúc ràng buộc ⇔ ∇f = λ·∇g và g(x, y) = k.",
    ),
]
