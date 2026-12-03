"""Lời dẫn tiếng Việt cho reel lagrange_tangent_contours.py (bài 12_03, video lagrange-tangent-contours.mp4, khoảng 2 phút).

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
    (87.4, "summary",
     "Tóm lại: muốn tìm cực trị của f với ràng buộc g bằng k, hãy tìm chỗ đường mức của f tiếp xúc với đường g bằng k. "
     "Ở đó nabla f bằng lam-đa nabla g. Đó là phương pháp nhân tử Lagrange."),
    (103.4, "puzzle",
     "Đố bạn: trên đường tròn x bình cộng y bình bằng một, x cộng y lớn nhất bằng bao nhiêu, và đạt tại đâu? Để lại đáp án nhé."),
]
