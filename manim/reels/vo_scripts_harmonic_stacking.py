"""Lời dẫn tiếng Việt cho reel harmonic_stacking.py (bài 07_02, video harmonic-stacking.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Một khối gỗ dài một đơn vị nằm trên bàn. Đẩy nó ra mép bàn được bao xa mà không đổ? "
     "Chỉ cần trọng tâm, chấm vàng này, còn nằm trên bàn: vậy là nhô được đúng nửa khối."),
    (9.6, "stack",
     "Mẹo là thế này: mỗi lần, chèn một khối mới xuống đáy, rồi đẩy cả chồng ra thêm một chia hai en. "
     "Trọng tâm của mỗi chồng con luôn nằm đúng trên mép khối bên dưới, nên không khối nào đổ. "
     "Đến khối thứ tư, độ nhô là hai mươi lăm phần hai mươi tư, lớn hơn một: khối trên cùng đã nằm hẳn ngoài mép bàn! "
     "Thêm khối thì nhô thêm, nhưng mỗi lần một ít hơn: một phần mười, một phần mười hai, một phần mười bốn."),
    (45.4, "chart",
     "Độ nhô chính là một nửa của một cộng một phần hai cộng một phần ba, cứ thế tới một phần en. "
     "Muốn nhô hai khối cần ba mươi mốt khối, ba khối cần hai trăm hai mươi bảy, bốn khối cần hơn một nghìn sáu. "
     "Chậm kinh khủng, nhưng không bao giờ dừng. Một triệu khối thì nhô khoảng bảy phẩy hai chiều dài."),
    (72.5, "why",
     "Vì sao không có trần? Gom các số hạng thành nhóm: một phần ba cộng một phần tư, rồi bốn số tiếp theo, rồi tám số. "
     "Nhóm nào cũng phủ kín vạch vàng dài một phần hai. Có vô hạn nhóm, mỗi nhóm thêm ít nhất một nửa, "
     "nên tổng vượt qua mọi con số."),
    (98.5, "summary",
     "Tóm lại: độ nhô của en khối bằng một nửa tổng điều hoà H en. H en xấp xỉ lô-ga-rít tự nhiên của en, "
     "và tiến ra vô cùng: chuỗi điều hoà phân kỳ. Số hạng dần về không vẫn chưa đủ để chuỗi hội tụ."),
    (112.8, "puzzle",
     "Đố bạn: cần khoảng bao nhiêu khối để chồng nhô ra mười chiều dài khối? Gợi ý: H en xấp xỉ lô-ga-rít của en cộng không phẩy năm bảy bảy. Để lại đáp án nhé."),
]
