"""Lời dẫn tiếng Việt cho reel riemann_rearrangement.py (bài 07_05, video riemann-rearrangement.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Chuỗi một trừ một phần hai cộng một phần ba trừ một phần tư, và cứ thế, có tổng bằng ln hai, khoảng không phẩy sáu chín ba. "
     "Nếu đổi thứ tự các số hạng, tổng có đổi không?"),
    (1.8, "original",
     "Vẽ tổng riêng theo số số hạng, theo thứ tự gốc. Đường đi lên rồi đi xuống, dao động nhỏ dần và tiến về ln hai."),
    (17.6, "one_two",
     "Bây giờ sắp xếp lại: sau mỗi số hạng dương, lấy hai số hạng âm. Tổng riêng vẫn dao động, nhưng tiến về một nửa ln hai, khoảng không phẩy ba bốn bảy. "
     "Cùng các số hạng, chỉ đổi thứ tự, mà tổng giảm một nửa."),
    (35.3, "greedy",
     "Thuật toán tham lam: chọn một mục tiêu L. Lấy các số hạng dương tới khi tổng vượt L, rồi lấy các số hạng âm tới khi tổng xuống dưới L, và lặp lại. "
     "Với L bằng một phẩy năm, tổng riêng nhảy qua lại quanh đường L. Mỗi lần vượt qua L là đổi dấu. Số hạng nhỏ dần nên dao động nhỏ dần."),
    (61.8, "change_L",
     "Đổi mục tiêu thành L bằng trừ không phẩy năm. Cùng các số hạng ấy, chỉ đổi thứ tự, tổng riêng bây giờ bám sát trừ không phẩy năm. "
     "Đó là định lý sắp xếp lại của Riemann: với mọi L đều có một cách sắp xếp như vậy."),
    (80.3, "pq",
     "Thử một mẫu khác: hai số hạng dương rồi một số hạng âm. Tổng mới khoảng một phẩy không bốn, bằng ba phần hai ln hai. "
     "Quy luật chung: lấy p số hạng dương rồi q số hạng âm luân phiên, tổng bằng ln hai cộng một nửa ln của p chia q. "
     "Một một cho ln hai, một hai cho một nửa ln hai, hai một cho ba phần hai ln hai. "
     "Muốn tổng bằng một phẩy năm thì p chia q bằng e mũ hai nhân một phẩy năm trừ ln hai, khoảng năm: thuật toán tham lam lấy chừng năm số dương cho mỗi số âm."),
    (110.2, "infinity",
     "Bây giờ cho mục tiêu tăng dần mãi, L bằng không phẩy ba ba nhân ln của một cộng k, không bị chặn. "
     "Tổng riêng leo lên vô cùng, chậm như hàm ln, mà vẫn dùng đúng các số hạng ấy, mỗi số một lần. "
     "Tương tự, ta có thể bắt tổng riêng dao động mãi giữa hai số bất kỳ."),
    (133.6, "why",
     "Vì sao làm được? Tách riêng phần dương và phần âm rồi cộng từng phần. Khi n tăng tới một triệu, cả hai tổng đều tăng mãi, như ln n, "
     "nhưng từng số hạng lại nhỏ dần về không. "
     "Nên lúc nào cũng còn đủ số dương để vượt lên trên L, đủ số âm để kéo xuống dưới, và mỗi bước nhảy cứ nhỏ dần."),
    (155.9, "absolute",
     "So sánh với chuỗi một trừ một phần tư cộng một phần chín trừ một phần mười sáu. Chuỗi này hội tụ tuyệt đối: tổng các trị tuyệt đối là pi bình phương chia sáu, hữu hạn. "
     "Thứ tự gốc màu trắng và thứ tự một dương hai âm màu tím đều về pi bình phương chia mười hai, khoảng không phẩy tám hai hai. "
     "Hội tụ tuyệt đối thì mọi cách sắp xếp cho cùng một tổng."),
    (177.8, "summary",
     "Tóm lại: chuỗi điều hoà đan dấu hội tụ về ln hai nhưng không hội tụ tuyệt đối. Vì thế sắp xếp lại được để tổng bằng mọi số L, thậm chí bằng vô cùng. "
     "Lấy p dương, q âm luân phiên thì tổng là ln hai cộng một nửa ln p chia q. "
     "Còn nếu chuỗi hội tụ tuyệt đối, mọi thứ tự đều cho cùng một tổng."),
    (198.9, "puzzle",
     "Đố bạn: muốn tổng bằng không, số hạng đầu tiên của thứ tự tham lam là gì? Còn nếu muốn tổng bằng hai? Để lại đáp án nhé."),
]
