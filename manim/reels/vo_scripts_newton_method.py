"""Lời dẫn tiếng Việt cho reel newton_method.py (bài 03_05, video newton-method.mp4, khoảng 2 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.2, "hook",
     "Máy tính không có nút căn. Vậy làm sao tính căn hai? Căn hai chính là chỗ đồ thị y bằng x bình trừ hai cắt trục hoành."),
    (11.1, "step1",
     "Đoán bừa x không bằng ba. Đi thẳng lên đồ thị, rồi trượt theo tiếp tuyến xuống trục. "
     "Tiếp tuyến cắt trục ở một phẩy tám ba ba, gần căn hai hơn hẳn."),
    (26.8, "step2",
     "Lặp lại đúng như vậy từ điểm mới. Lần này ta tới một phẩy bốn sáu."),
    (38.2, "zoom",
     "Phóng to quanh căn hai. Bước thứ ba đưa ta tới một phẩy bốn một năm, phóng ba mươi lăm lần mà vẫn gần như trùng."),
    (56.6, "digits",
     "Bước bốn và năm nhỏ quá, không vẽ được nữa. Nhìn bảng: số chữ số đúng là một, ba, sáu, rồi mười ba. Mỗi bước gần như gấp đôi."),
    (69.6, "bisect",
     "So với cách chia đôi: kẹp căn hai trong đoạn một, hai, rồi mỗi lần bỏ đi một nửa. "
     "Mười bước chia đôi mới được ba chữ số, trong khi Newton năm bước đã được mười ba."),
    (99.1, "summary",
     "Tóm lại: x mới bằng x cũ trừ f chia f phẩy. Với x bình trừ hai, đó là trung bình của x và hai chia x. "
     "Sai số mới cỡ bình phương sai số cũ, nên chữ số đúng tăng gấp đôi."),
    (111.9, "puzzle",
     "Đố bạn: nếu muốn tìm căn bậc ba của hai bằng Newton, công thức lặp sẽ là gì? Để lại đáp án nhé."),
]
