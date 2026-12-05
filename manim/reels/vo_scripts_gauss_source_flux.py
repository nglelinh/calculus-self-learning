"""Lời dẫn tiếng Việt cho reel gauss_source_flux.py (bài 15_05, video gauss-source-flux.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau,
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Một nguồn điểm phun chất lỏng đều ra mọi hướng. Nếu bao nó bằng một mặt kín, mỗi giây có bao nhiêu chất lỏng chảy ra ngoài?"),
    (6.0, "sphere",
     "Bao nguồn cường độ q bằng một bằng mặt cầu. Hạt còn bên trong có màu đỏ, vượt ra ngoài thì đổi màu xanh. "
     "Thông lượng là lượng chảy ra qua mặt mỗi giây, tính bằng tích phân mặt của F chấm n. Tính số ra đúng bằng một, bằng q."),
    (18.5, "radius",
     "Phóng to mặt cầu. Trường yếu đi theo một trên R bình, nhưng diện tích mặt cầu tăng theo R bình. "
     "Hai thứ triệt tiêu nhau, nên tích của chúng, tức thông lượng, luôn bằng một. Thu nhỏ lại cũng vậy."),
    (33.4, "deform",
     "Giờ bóp méo mặt thành một hình bất kỳ. Mỗi hạt phun ra vẫn phải băng qua mặt đúng một lần. "
     "Vì vậy hình dạng không quan trọng: thông lượng vẫn bằng một."),
    (50.4, "outside",
     "Kéo nguồn ra khỏi mặt cầu. Bây giờ hạt nào đi vào mặt cũng sẽ đi ra ở phía bên kia. "
     "Phần đi vào tính âm, phần đi ra tính dương, cộng lại bằng không."),
    (68.9, "two",
     "Thêm một nguồn cường độ hai bên trong. Thông lượng bằng tổng cường độ bên trong, là ba. "
     "Đẩy nguồn thứ nhất ra ngoài, chỉ còn nguồn hai: thông lượng bằng hai. "
     "Đó là định luật Gauss: thông lượng điện qua mặt kín chỉ phụ thuộc điện tích nằm bên trong."),
    (92.4, "sink",
     "Đổi nguồn thành giếng, cường độ trừ một: chất lỏng chảy vào từ mọi phía, thông lượng bằng trừ một. "
     "Đặt một nguồn cộng một cạnh giếng: đó là lưỡng cực. Trường khác không, nhưng tổng bên trong bằng không nên thông lượng bằng không. "
     "Kéo giếng ra ngoài, chỉ còn nguồn bên trong, thông lượng lại bằng một."),
    (119.0, "gravity",
     "Trọng trường cũng tuân theo định luật này. Lấy mặt cầu Gauss bán kính r quanh một hành tinh đặc đồng chất. "
     "g nhân bốn pi r bình bằng bốn pi G nhân khối lượng nằm bên trong mặt. "
     "Bên trong hành tinh, khối lượng bên trong tỉ lệ r mũ ba nên g tăng tuyến tính. Ra ngoài, toàn bộ khối lượng đã nằm trong mặt nên g giảm theo một trên r bình, đúng luật Newton."),
    (137.9, "divergence",
     "Tổng quát hơn, thông lượng ra bằng tổng các nguồn nhỏ bên trong, tức tích phân ba lớp của div F. "
     "Với F bằng x, y, z thì div F bằng ba ở mọi nơi, nên thông lượng qua mặt cầu bán kính R là ba nhân thể tích, bằng bốn pi R mũ ba. "
     "Kiểm tra trực tiếp: trên mặt cầu F chấm n bằng R, nhân diện tích bốn pi R bình, ra đúng bốn pi R mũ ba."),
    (152.5, "apps",
     "Ứng dụng: lượng chất trong một vùng giảm đúng bằng thông lượng chảy ra qua biên. "
     "Áp dụng định lý Gauss cho mọi vùng nhỏ, ta được phương trình liên tục: đạo hàm của mật độ theo thời gian cộng div của rho v bằng không."),
    (163.7, "summary",
     "Tóm lại: thông lượng ra khỏi mặt kín bằng tích phân ba lớp của div F bên trong. "
     "Nguồn bên trong cho thông lượng bằng cường độ của nó, với mọi hình dạng mặt. Nguồn bên ngoài cho tổng bằng không. Giếng cho thông lượng âm, lưỡng cực cho thông lượng không."),
    (179.4, "puzzle",
     "Đố bạn: đặt nguồn q bằng một đúng tâm một hình lập phương. Thông lượng qua một mặt của hình lập phương là bao nhiêu? Để lại đáp án nhé."),
]
