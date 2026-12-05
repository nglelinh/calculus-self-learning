"""Lời dẫn tiếng Việt cho reel lagrange_tangent_contours.py (bài 12_03, video lagrange-tangent-contours.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Bạn chỉ được đi trên một con đường hình elip, x bình chia bốn cộng y bình bằng một. Ở đâu trên đường đó, tích x nhân y lớn nhất?"),
    (7.1, "walk",
     "Cứ đi thử một vòng và đo f bằng x y. Đồ thị bên dưới ghi lại f theo vị trí: lên, xuống, lên, xuống. "
     "Lớn nhất bằng một, gặp hai lần mỗi vòng. Nhưng làm sao tìm ra mà không phải đi thử?"),
    (28.7, "contours",
     "Vẽ các đường mức x y bằng c, là những nhánh hyperbol. Tăng c dần: đường mức trượt ra xa gốc. "
     "Khi còn cắt elip tại hai điểm trên mỗi nhánh, ta vẫn đi tiếp được tới chỗ f lớn hơn. "
     "Đến c bằng một, hai giao điểm nhập làm một: đường mức vừa chạm, tiếp xúc với elip. "
     "Tăng nữa thì không còn chạm. Vậy giá trị lớn nhất là một."),
    (62.9, "gradients",
     "Tại điểm chạm, gradient của f và gradient của g cùng phương, vì cả hai cùng vuông góc với tiếp tuyến chung. "
     "So với một điểm cắt thường, hai mũi tên lệch nhau, nghĩa là vẫn còn đường để leo. "
     "Viết thành phương trình: nabla f bằng lam-đa nhân nabla g, cùng với ràng buộc. Giải ra lam-đa bằng một, x bằng căn hai, y bằng một trên căn hai, và f bằng một."),
    (87.4, "minimum",
     "Còn giá trị nhỏ nhất thì sao? Cho c giảm qua không xuống âm: đường mức xy bằng c chuyển sang góc phần tư thứ hai và thứ tư. "
     "Tới c bằng trừ một, nó lại tiếp xúc với elip, tại căn hai, trừ một trên căn hai. "
     "Ở đó nabla f bằng trừ một nhân nabla g: hai mũi tên ngược chiều, lam-đa âm. Cùng một hệ phương trình cho cả cực đại lẫn cực tiểu."),
    (107.1, "lambda",
     "Lam-đa có nghĩa gì? Nới ràng buộc thành x bình chia bốn cộng y bình bằng k. Elip to ra, và đường mức chạm nó ở c lớn hơn. "
     "Giá trị lớn nhất đúng bằng k: tăng k thêm một thì giá trị lớn nhất tăng thêm một, đúng bằng lam-đa. "
     "Thắt chặt lại, k bằng không phẩy năm, thì giá trị lớn nhất là không phẩy năm. Trong kinh tế học, lam-đa được gọi là giá bóng của ràng buộc. Cho k tiến về không, elip co về gốc và giá trị lớn nhất cũng về không: đồ thị giá trị lớn nhất theo k là đường thẳng có độ dốc lam-đa bằng một."),
    (131.7, "fence",
     "Ràng buộc cũng có thể là đường thẳng: x cộng hai y bằng hai, với x và y dương. Tìm hình chữ nhật có diện tích x nhân y lớn nhất. "
     "Ở c bằng không phẩy ba, đường mức cắt đường thẳng tại hai điểm, hình chữ nhật còn to thêm được. "
     "Tới c bằng một phần hai thì hai điểm cắt nhập làm một, tại điểm một, một phần hai. "
     "Hệ Lagrange cho y bằng lam-đa, x bằng hai lam-đa, nên lam-đa bằng một phần hai và diện tích lớn nhất là một phần hai. Thử x bằng không phẩy tám hay một phẩy hai đều chỉ được không phẩy bốn tám. Đời thường: có hai mét lưới rào một cái chuồng tựa vào tường, một cạnh x và hai cạnh y. Chuồng to nhất có kích thước một nhân một phần hai."),
    (158.2, "summary",
     "Tóm lại: muốn tìm cực trị của f với ràng buộc g bằng k, hãy tìm chỗ đường mức của f tiếp xúc với đường g bằng k. "
     "Ở đó nabla f bằng lam-đa nabla g. Đó là phương pháp nhân tử Lagrange. "
     "Trên elip, xy lớn nhất bằng một và nhỏ nhất bằng trừ một, còn lam-đa là tốc độ thay đổi của giá trị tối ưu khi nới ràng buộc."),
    (173.7, "puzzle",
     "Đố bạn: trên đường tròn x bình cộng y bình bằng một, x cộng y lớn nhất bằng bao nhiêu, và đạt tại đâu? Để lại đáp án nhé."),
]
