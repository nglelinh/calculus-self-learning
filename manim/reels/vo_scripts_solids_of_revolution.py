"""Lời dẫn tiếng Việt cho reel solids_of_revolution.py (bài 06_01, video solids-of-revolution.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.0, "hook",
     "Lấy miền nằm dưới đường y bằng căn x, từ không tới bốn, rồi quay nó quanh trục hoành một vòng. "
     "Ta được một vật thể trông như cái loa. Thể tích của nó bằng bao nhiêu?"),
    (16.4, "disks",
     "Cách thứ nhất: cắt thành những đĩa mỏng. Đĩa thứ i có bán kính căn x i, nên thể tích là pi nhân x i nhân bề dày. "
     "Bốn đĩa cho mười tám phẩy tám lăm, còn thiếu, vì bán kính lấy ở mép trái. "
     "Thêm đĩa, cho mỏng hơn: tám, mười sáu, sáu mươi tư, hai trăm năm mươi sáu đĩa. Tổng tiến dần về tám pi."),
    (45.6, "camera",
     "Xoay góc nhìn một chút: các đĩa giống như những đồng xu xếp dọc theo trục."),
    (57.6, "shells",
     "Cách thứ hai: cuộn vật thể thành các vỏ trụ lồng vào nhau quanh trục. "
     "Vỏ có bán kính y, dài bốn trừ y bình, dày một chút đen-ta y, nên thể tích là hai pi y nhân bốn trừ y bình nhân đen-ta y. "
     "Càng nhiều vỏ, tổng càng sát."),
    (88.1, "same",
     "Hai cách cắt khác nhau, nhưng cùng một đáp số: tám pi, khoảng hai mươi lăm phẩy một ba."),
    (99.1, "summary",
     "Tóm lại: theo đĩa, thể tích là tích phân pi f x bình, bằng tích phân pi x từ không tới bốn, bằng tám pi. "
     "Theo vỏ trụ, là tích phân hai pi y nhân bốn trừ y bình, y từ không tới hai, cũng bằng tám pi."),
    (113.4, "puzzle",
     "Đố bạn: nếu quay cùng miền đó quanh trục tung thì thể tích bằng bao nhiêu? Để lại đáp án nhé."),
]
