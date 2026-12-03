"""Lời dẫn tiếng Việt cho reel gabriel_horn.py (bài 05_05, video gabriel-horn.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.0, "hook",
     "Vẽ đường y bằng một chia x, từ một chạy mãi ra vô cùng, rồi quay nó quanh trục hoành. "
     "Ta được một cái sừng dài vô tận. Hỏi: cần bao nhiêu sơn?"),
    (13.1, "volume",
     "Trước hết, đổ sơn vào trong sừng. Mỗi lát cắt mỏng là một cái đĩa, diện tích pi chia x bình. "
     "Cộng dồn lại, lượng sơn tăng nhưng chậm dần, và chỉ tiến sát tới pi, không bao giờ vượt qua."),
    (39.1, "area",
     "Bây giờ thử sơn mặt trong. Diện tích mặt luôn lớn hơn hai pi nhân lô-ga-rít của X. "
     "Mà lô-ga-rít thì không bị chặn: kéo sừng dài thêm, diện tích cứ lớn mãi, chẳng có giới hạn nào."),
    (62.0, "both",
     "Vậy cùng một cái sừng: thể tích hữu hạn, bằng pi, nhưng diện tích mặt lại vô hạn."),
    (82.5, "paradox",
     "Nghe như nghịch lý: đổ đầy sừng chỉ tốn pi lít sơn, mà lại không đủ sơn để quét mặt trong? "
     "Mấu chốt là lớp sơn thật có độ dày. Tới chỗ sừng còn mảnh hơn lớp sơn, sơn đã lấp kín cả lòng sừng. "
     "Nên công thức diện tích nhân độ dày không còn đúng nữa, và chẳng có mâu thuẫn nào cả."),
    (99.9, "summary",
     "Tóm lại: thể tích bằng pi nhân tích phân một chia x bình, hội tụ về pi. "
     "Diện tích lớn hơn hai pi nhân tích phân một chia x, mà tích phân này phân kỳ. "
     "Một chia x bình hội tụ, một chia x thì không."),
    (113.7, "puzzle",
     "Đố bạn: nếu quay đường y bằng một chia x bình thì diện tích mặt hữu hạn hay vô hạn? Để lại đáp án nhé."),
]
