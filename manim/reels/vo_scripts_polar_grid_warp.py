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
    (97.1, "summary",
     "Tóm lại: x bằng r cos thê-ta, y bằng r sin thê-ta, r bình bằng x bình cộng y bình. "
     "Diện tích ô cực là r d r d thê-ta. Hoa hồng cos k thê-ta có k cánh nếu k lẻ, hai k cánh nếu k chẵn. "
     "Với toạ độ cầu, d V bằng rô bình sin phi d rô d thê-ta d phi."),
    (112.2, "puzzle",
     "Đố bạn: một cánh của hoa hồng r bằng cos ba thê-ta có diện tích bao nhiêu? Để lại đáp án nhé."),
]
