"""Lời dẫn tiếng Việt cho reel stokes_soap_film.py (bài 15_04, video stokes-soap-film.mp4, khoảng 3 phút).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Một vòng dây tròn đặt trong dòng nước đang xoáy, trường vận tốc F bằng trừ y, x, không."),
    (7.0, "circulation",
     "Đi một vòng trên dây và cộng dồn F chấm d r: đó là lưu số, cho biết dòng nước đẩy ta đi quanh vòng bao nhiêu. "
     "Hết một vòng, lưu số bằng hai pi, khoảng sáu phẩy hai tám."),
    (22.7, "flat",
     "Giờ căng một màng xà phòng phẳng trên vòng dây. Curl của F là không, không, hai: những mũi tên đỏ xuyên thẳng qua màng. "
     "Thông lượng của curl qua màng phẳng bằng hai nhân diện tích pi, tức là hai pi. Bằng đúng lưu số!"),
    (35.7, "bubble",
     "Thổi màng phồng lên thành bong bóng, vòng dây vẫn giữ nguyên. Thông lượng vẫn là sáu phẩy hai tám: "
     "màng to hơn, nhưng curl xuyên xiên nên phần lớn hơn bù trừ vừa khít. "
     "Bóp méo màng kiểu gì cũng vậy, cả khi màng võng xuống dưới. Chỉ biên quyết định thông lượng của curl."),
    (71.7, "why",
     "Vì sao? Nhìn từ trên xuống, chia màng thành những ô nhỏ. Lưu số quanh hai ô kề nhau triệt tiêu ở cạnh chung, "
     "vì hai ô đi cạnh đó theo hai chiều ngược nhau. Chỉ còn lại những cạnh nằm trên vòng dây, và tổng của chúng là lưu số quanh biên."),
    (88.5, "radius",
     "Giờ đổi vòng dây. Với bán kính R, curl đều bằng hai nên thông lượng bằng hai nhân pi R bình, và lưu số cũng vậy: vòng nhỏ lại thì ít, to ra thì nhiều."),
    (102.0, "tilt",
     "Nghiêng vòng dây một góc an-pha. Pháp tuyến màu tím lệch khỏi curl màu đỏ, và chỉ phần curl dọc theo pháp tuyến mới đi qua màng: lưu số bằng hai pi cos an-pha. "
     "Ở chín mươi độ, vòng dựng đứng, nước chảy ngang qua, lưu số bằng không. Ở một trăm tám mươi độ, vòng lật ngược và đi theo chiều kia: trừ hai pi. Chiều của biên quyết định dấu. "
     "Lưu số lớn nhất khi pháp tuyến trùng với curl: curl chỉ ra trục xoáy và độ mạnh của xoáy."),
    (129.9, "cubic",
     "Thử một trường khác: F bằng trừ y mũ ba, x mũ ba, không. Curl bằng không, không, ba nhân x bình cộng y bình: xoáy mạnh dần ra phía mép. "
     "Lưu số quanh vòng tròn bằng ba pi chia hai, khoảng bốn phẩy bảy một hai, và thông lượng curl qua màng cũng đúng bằng vậy. "
     "Thổi phồng màng lên hay cho võng xuống, con số vẫn giữ nguyên. "
     "Khi màng phẳng nằm trong mặt z bằng không, định lý Stokes thu về đúng định lý Green trong mặt phẳng."),
    (154.9, "summary",
     "Tóm lại, định lý Stokes: tích phân mặt của curl F chấm pháp tuyến bằng tích phân đường của F quanh biên. "
     "Với trường xoáy này, mọi màng có biên là đường tròn đơn vị đều cho hai pi. Chỉ biên quyết định, không phải hình dạng của mặt. "
     "Nghiêng vòng thì lưu số nhân thêm cos an-pha, và đổi chiều biên thì đổi dấu."),
    (172.0, "puzzle",
     "Đố bạn: nếu thổi bong bóng thành một mặt cầu kín, không còn biên nữa, thì thông lượng của curl bằng bao nhiêu? Để lại đáp án nhé."),
]
