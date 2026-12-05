"""Lời dẫn tiếng Việt cho reel integration_by_parts_picture.py (bài 05_02, video integration-by-parts-picture.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Công thức tích phân từng phần, tích phân u dv bằng u v trừ tích phân v du, trông khô khan. Thật ra nó là một bức tranh diện tích."),
    (7.1, "vdu",
     "Vẽ một đường cong trong mặt phẳng u, v, đi từ điểm u một, v một tới điểm u hai, v hai. "
     "Miền nằm dưới đường cong, quét theo u, có diện tích là tích phân v du."),
    (14.1, "udv",
     "Miền nằm bên trái đường cong, quét theo v, có diện tích là tích phân u dv."),
    (21.1, "rects",
     "Ghép hai miền lại, ta được hình chữ nhật lớn u hai v hai, bỏ đi góc nhỏ u một v một. "
     "Vậy tích phân u dv cộng tích phân v du bằng u hai v hai trừ u một v một. Chuyển vế là ra công thức tích phân từng phần."),
    (33.8, "endpoint",
     "Kéo hai đầu mút đi đâu, đẳng thức vẫn đúng: hai số cuối luôn bằng nhau."),
    (45.8, "example",
     "Ví dụ tích phân từ không tới một của x e mũ x. Đặt u bằng x, v bằng e mũ x, đúng là đường cong này, từ x bằng không tới một. "
     "Góc nhỏ bằng không. Miền xanh dễ tính: tích phân e mũ x bằng e trừ một. Hình chữ nhật lớn bằng một nhân e, tức e. "
     "Vậy miền đỏ, tích phân của x e mũ x, bằng e trừ e trừ một, bằng một."),
    (61.1, "why",
     "Vì sao vậy? Hình chữ nhật u v lớn thêm một chút: thêm một dải u dv ở trên và v du ở bên phải. "
     "Tức d của u v bằng u dv cộng v du, góc trắng nhỏ không đáng kể. Cộng dồn dọc đường cong là ra công thức."),
    (71.8, "xcos",
     "Ví dụ hai: tích phân x cos x từ không đến pi trên hai. Đặt u bằng x, v bằng sin x, ta có đường cong x, sin x. "
     "Miền xanh là tích phân sin x, bằng một. Miền đỏ là thứ cần tìm. Hình chữ nhật pi trên hai nhân một, góc nhỏ bằng không, "
     "nên miền đỏ bằng pi trên hai trừ một, khoảng không phẩy năm bảy một."),
    (92.2, "x2ex",
     "Ví dụ ba: tích phân x bình e mũ x từ không đến một. Đặt u bằng x bình, v bằng e mũ x. "
     "Miền xanh là tích phân e mũ x nhân hai x, bằng hai lần kết quả ví dụ đầu, tức hai. "
     "Hình chữ nhật bằng e, nên miền đỏ bằng e trừ hai. Đây là từng phần hai lần liên tiếp."),
    (112.6, "loop",
     "Mẹo vòng lặp: I bằng tích phân e mũ x sin x. Từng phần hai lần, tích phân quay lại chính nó: "
     "I bằng e mũ x nhân sin x trừ cos x, trừ I. Chuyển vế, hai I bằng e mũ x nhân sin x trừ cos x, nên I bằng một nửa biểu thức đó."),
    (129.2, "choice",
     "Chọn u và v rất quan trọng. Nếu chọn ngược, u bằng e mũ x, v bằng x bình trên hai, tích phân mới còn khó hơn. "
     "Quy tắc gợi ý: chọn u là hàm trở nên đơn giản hơn khi lấy đạo hàm, theo thứ tự log, lượng giác ngược, đa thức, lượng giác, mũ."),
    (142.9, "lnx",
     "Tích phân ln x từ một đến e: đặt u bằng ln x, v bằng x. Đường cong ln x, x chính là đường cong v bằng e mũ u ban đầu. "
     "Miền xanh bằng tích phân x nhân một trên x, tức e trừ một. Hình chữ nhật bằng e. Vậy tích phân ln x bằng một."),
    (163.2, "summary",
     "Tóm lại: tích phân u dv cộng tích phân v du bằng hiệu hai tích u v ở hai đầu. Đó là tích phân từng phần, nhìn bằng diện tích. Chọn u, v để miền xanh dễ tính; có thể lặp lại, hoặc vòng về chính tích phân cũ."),
    (175.2, "puzzle",
     "Đố bạn: vẽ bức tranh này cho tích phân từ không tới một của arctan x, với u bằng arctan x, v bằng x. Kết quả bằng bao nhiêu? Để lại đáp án nhé."),
]
