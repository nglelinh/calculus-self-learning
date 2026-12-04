"""Lời dẫn tiếng Việt cho reel integration_by_parts_picture.py (bài 05_02, video integration-by-parts-picture.mp4, khoảng 1 phút 38 giây).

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
    (71.2, "summary",
     "Tóm lại: tích phân u dv cộng tích phân v du bằng hiệu hai tích u v ở hai đầu. Đó là tích phân từng phần, nhìn bằng diện tích."),
    (85.7, "puzzle",
     "Đố bạn: vẽ bức tranh này cho tích phân từ một tới e của ln x, với u bằng ln x, v bằng x. Kết quả bằng bao nhiêu? Để lại đáp án nhé."),
]
