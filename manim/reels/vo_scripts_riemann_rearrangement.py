"""Lời dẫn tiếng Việt cho reel riemann_rearrangement.py (bài 07_05, video riemann-rearrangement.mp4, khoảng 2 phút).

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
    (80.3, "summary",
     "Tóm lại: chuỗi điều hoà đan dấu hội tụ về ln hai nhưng không hội tụ tuyệt đối. Vì thế sắp xếp lại được để tổng bằng mọi số L. "
     "Còn nếu chuỗi hội tụ tuyệt đối, mọi thứ tự đều cho cùng một tổng."),
    (98.6, "puzzle",
     "Đố bạn: muốn tổng bằng không, số hạng đầu tiên của thứ tự tham lam là gì? Còn nếu muốn tổng bằng hai? Để lại đáp án nhé."),
]
