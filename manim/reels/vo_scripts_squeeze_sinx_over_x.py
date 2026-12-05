"""Lời dẫn tiếng Việt cho reel squeeze_sinx_over_x.py (bài 01_04, video squeeze-sinx-over-x.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Khi x tiến về không, cả sin x lẫn x đều về không. Vậy tỉ số sin x chia x tiến về đâu? "
     "Trên đường tròn bán kính một, góc x tính bằng radian chính là độ dài cung."),
    (8.0, "areas",
     "Tam giác nhỏ O A P có chiều cao sin x, đáy một, nên diện tích sin x phần hai. "
     "Hình quạt O A P có diện tích x phần hai, và chứa trọn tam giác nhỏ. "
     "Tam giác lớn O A T có chiều cao tan x, diện tích tan x phần hai, và chứa trọn hình quạt. "
     "Ba hình lồng nhau nên sin x nhỏ hơn x, x nhỏ hơn tan x, với mọi góc nhọn."),
    (32.5, "divide",
     "Chia cả ba vế cho sin x dương, rồi lật ngược, nhớ đổi chiều bất đẳng thức: cos x nhỏ hơn sin x chia x, và sin x chia x nhỏ hơn một."),
    (46.5, "squeeze",
     "Vẽ ba hàm: cos x ở dưới, hằng số một ở trên, còn sin x chia x bị kẹp ở giữa. "
     "Cho x tiến về không, cos x tiến về một. Hai đầu kẹp cùng về một, nên sin x chia x cũng phải về một. "
     "Trên hình tròn, ba diện tích gần như trùng nhau: khi x nhỏ, sin x xấp xỉ x."),
    (79.4, "degrees",
     "Vì sao phải dùng radian? Nếu đo x bằng độ, tỉ số tiến về pi chia một trăm tám mươi, khoảng không phẩy không một bảy bốn năm, chứ không phải một. "
     "Chỉ với radian, cung x và cạnh sin x mới đo cùng một đơn vị độ dài."),
    (96.3, "wiggle",
     "Định lý kẹp dùng được cả với những hàm dao động điên loạn, như x nhân sin của một chia x. "
     "Sin một chia x dao động ngày càng nhanh và không có giới hạn, nhưng cả hàm luôn bị kẹp giữa trừ trị tuyệt đối x và trị tuyệt đối x. Hai đầu kẹp cùng về không, nên hàm cũng về không."),
    (113.3, "cosine",
     "Dùng kết quả vừa có: một trừ cos x, chia x bình, tiến về đâu? Nhân với liên hợp một cộng cos x, ta được bình phương của sin x chia x, nhân một chia một cộng cos x. "
     "Giới hạn là một bình nhân một phần hai, bằng một phần hai. Bảng số xác nhận: không phẩy bốn chín chín chín... Tức là một trừ cos x xấp xỉ x bình chia hai khi x nhỏ."),
    (128.5, "infinity",
     "Kẹp cũng dùng được khi x ra vô cùng: sin x chia x nằm giữa trừ một chia x và một chia x. "
     "Sóng tắt dần, kẹt trong ống ngày càng hẹp, nên giới hạn bằng không. Khác hẳn với giới hạn bằng một khi x về không."),
    (140.3, "error",
     "Sin x xấp xỉ x khi x nhỏ, nhưng sai bao nhiêu? So x trừ sin x với x mũ ba chia sáu: hai cột gần như bằng nhau. "
     "Góc không phẩy một radian, khoảng năm phẩy bảy độ, chỉ sai không phẩy không không không mười bảy. Vì thế con lắc dao động nhỏ được tính với sin theta xấp xỉ theta."),
    (153.4, "tanx",
     "Một hệ quả nhanh: tan x chia x bằng sin x chia x, nhân một trên cos x. Cả hai thừa số đều tiến về một, nên tan x chia x cũng tiến về một. "
     "Trên đồ thị, sin x chia x chạm một từ phía dưới, còn tan x chia x chạm một từ phía trên."),
    (165.7, "summary",
     "Tóm lại: từ ba diện tích lồng nhau ta có cos x nhỏ hơn sin x chia x nhỏ hơn một. Theo định lý kẹp, giới hạn của sin x chia x khi x về không bằng một, với x đo bằng radian. Sin x xấp xỉ x với sai số cỡ x mũ ba chia sáu, và định lý kẹp còn cho x sin một chia x về không, sin x chia x về không khi x ra vô cùng."),
    (179.7, "puzzle",
     "Đố bạn: sin ba x chia x tiến về đâu khi x về không? Còn sin của x bình phương chia x thì sao? Để lại đáp án nhé."),
]
