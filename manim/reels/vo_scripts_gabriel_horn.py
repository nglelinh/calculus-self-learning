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
    (99.9, "slices",
     "Vì sao thể tích bằng pi? Lát cắt tại x là một cái đĩa bán kính một chia x, diện tích pi chia x bình. "
     "Cộng dồn từ một tới X được pi nhân một trừ một chia X: X bằng hai cho nửa pi, X bằng mười cho không phẩy chín pi, X bằng một trăm cho không phẩy chín chín pi. Khi X ra vô cùng, thể tích tiến về pi."),
    (116.3, "pfamily",
     "Ranh giới nằm ở đâu? So sánh tích phân của một chia x mũ p với p bằng một nửa, một và hai. "
     "Khi X tăng tới một triệu, p bằng một nửa cho gần hai nghìn, p bằng một cho lô-ga-rít, khoảng mười ba phẩy tám, vẫn tăng mãi, còn p bằng hai dừng ở một. "
     "p lớn hơn một thì hội tụ, p nhỏ hơn hoặc bằng một thì phân kỳ. Thể tích dùng một chia x bình nên hữu hạn, diện tích cỡ một chia x nên vô hạn."),
    (133.4, "fat",
     "Thử một cái sừng béo hơn một chút: quay y bằng một chia căn x. Mỗi lát giờ có diện tích pi chia x, nên thể tích bằng pi nhân lô-ga-rít X, cũng vô hạn. "
     "Chỉ béo hơn chút xíu mà thể tích không còn hữu hạn."),
    (147.1, "slow",
     "Diện tích của sừng Gabriel lớn cực kỳ chậm. Muốn diện tích vượt một trăm, cần X khoảng tám triệu. Muốn vượt một nghìn, cần X cỡ mười mũ sáu mươi chín. "
     "Chậm đến thế, nhưng không bao giờ dừng."),
    (159.0, "harmonic",
     "Tích phân một trên x có một người họ hàng nổi tiếng: chuỗi điều hòa, một cộng một phần hai cộng một phần ba, cứ thế. "
     "Mỗi cột cao một trên k phủ lên đồ thị một trên x, nên tổng luôn lớn hơn tích phân, và cũng tiến ra vô cùng. "
     "Cộng một triệu số hạng mới được khoảng mười bốn phẩy bốn, gần bằng ln n cộng không phẩy năm bảy bảy."),
    (171.8, "summary",
     "Tóm lại: thể tích bằng pi nhân tích phân một chia x bình, hội tụ về pi. "
     "Diện tích lớn hơn hai pi nhân tích phân một chia x, mà tích phân này phân kỳ. "
     "Tổng quát, tích phân một chia x mũ p trên một tới vô cùng hội tụ khi và chỉ khi p lớn hơn một."),
    (184.8, "puzzle",
     "Đố bạn: nếu quay đường y bằng một chia x bình thì diện tích mặt hữu hạn hay vô hạn? Để lại đáp án nhé."),
]
