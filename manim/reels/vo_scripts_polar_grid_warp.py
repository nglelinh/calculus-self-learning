"""Lời dẫn tiếng Việt cho reel polar_grid_warp.py (bài 09_04, video polar-grid-warp.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Lấy một tờ giấy kẻ ô. Chiều ngang ghi góc thê-ta, từ không tới hai pi. Chiều dọc ghi bán kính r."),
    (5.6, "warp",
     "Giờ cuộn tờ giấy lại: mép dưới, nơi r bằng không, co thành một điểm, còn hai mép trái phải dán vào nhau. "
     "Ta được lưới cực. Mỗi đường r bằng hằng số thành một đường tròn, mỗi đường thê-ta bằng hằng số thành một tia từ tâm. "
     "Một điểm giờ được mô tả bằng hai câu hỏi: đi bao xa, và theo hướng nào. Đổi về x, y bằng x bằng r cos thê-ta, y bằng r sin thê-ta."),
    (29.0, "cells",
     "Trên tờ giấy, các ô đều bằng nhau. Nhưng sau khi cuộn, ô gần tâm bé tí, còn ô ngoài rìa phình to. "
     "Diện tích một ô cực xấp xỉ r nhân d r nhân d thê-ta: càng xa tâm, ô càng phình theo r. Đó là lý do có chữ r trong tích phân cực."),
    (45.1, "rose",
     "Toạ độ cực vẽ được những đường rất đẹp. Cho bút chạy r bằng cos k thê-ta khi thê-ta đi một vòng. "
     "k bằng hai: bốn cánh. k bằng ba: chỉ ba cánh, vì bút đi qua mỗi cánh hai lần. k bằng bốn: tám cánh. k bằng năm: năm cánh. "
     "Quy luật: k lẻ thì k cánh, k chẵn thì hai k cánh."),
    (81.5, "sphere",
     "Lên ba chiều, thêm một góc phi đo từ trục đứng: đó là toạ độ cầu, rô, thê-ta, phi. "
     "Kinh tuyến là thê-ta bằng hằng, vĩ tuyến là phi bằng hằng, và thể tích một ô xấp xỉ rô bình sin phi, nhân d rô d thê-ta d phi."),
    (97.1, "disk",
     "Dùng d A bằng r d r d thê-ta để tính diện tích hình tròn. Bóc hình tròn thành từng vành mỏng: vành bán kính r dài hai pi r, dày d r. "
     "Duỗi thẳng các vành rồi xếp chồng lên, ta được gần đúng một tam giác, đáy hai pi R, cao R. Diện tích bằng một nửa đáy nhân cao, tức tích phân hai pi r d r, bằng pi R bình."),
    (112.1, "cardioid",
     "Đường tim r bằng một cộng cos thê-ta. Mỗi lát quạt mỏng có diện tích một nửa r bình d thê-ta, nên diện tích miền cực là một nửa tích phân r bình. "
     "Với đường tim, kết quả là ba pi chia hai, khoảng bốn phẩy bảy một hai."),
    (123.5, "spirals",
     "Hai đường xoắn ốc. Xoắn ốc Archimedes, r bằng a thê-ta: các vòng cách đều nhau, như rãnh đĩa than. "
     "Xoắn ốc lô-ga-rít, r bằng e mũ không phẩy hai bốn thê-ta: mỗi vòng to gấp khoảng bốn phẩy năm lần vòng trước, như vỏ ốc anh vũ."),
    (137.6, "convert",
     "Đổi phương trình sang toạ độ cực: x bình cộng y bình bằng hai x trở thành r bình bằng hai r cos thê-ta, tức r bằng hai cos thê-ta, một đường tròn đi qua gốc. "
     "Còn đường thẳng y bằng một thì thành r bằng một chia sin thê-ta. Mỗi kiểu toạ độ hợp với một kiểu hình."),
    (149.7, "gauss",
     "Và mẹo nổi tiếng nhất của toạ độ cực: tích phân e mũ trừ x bình trên cả trục số. Hàm này không có nguyên hàm sơ cấp. "
     "Bình phương nó lên thành tích phân kép trên cả mặt phẳng, đổi sang toạ độ cực thì xuất hiện thêm thừa số r, "
     "và r nhân e mũ trừ r bình lại có nguyên hàm. Kết quả bằng pi, nên tích phân ban đầu bằng căn pi."),
    (164.8, "summary",
     "Tóm lại: x bằng r cos thê-ta, y bằng r sin thê-ta, r bình bằng x bình cộng y bình. "
     "Diện tích ô cực là r d r d thê-ta. Hoa hồng cos k thê-ta có k cánh nếu k lẻ, hai k cánh nếu k chẵn. Diện tích miền cực là một nửa tích phân r bình d thê-ta. "
     "Với toạ độ cầu, d V bằng rô bình sin phi d rô d thê-ta d phi."),
    (179.3, "puzzle",
     "Đố bạn: một cánh của hoa hồng r bằng cos ba thê-ta có diện tích bao nhiêu? Để lại đáp án nhé."),
]
