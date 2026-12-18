"""Lời dẫn tiếng Việt (audio-first) cho reel calc_1504_stokes_surface_curl.py:
Định lý Stokes: Vì sao mọi màng xà phòng trên cùng một vòng dây đều cho cùng thông lượng?

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Hãy nhúng một vòng dây thép vào nước xà phòng rồi thổi nhẹ cho màng phồng lên thành hình vòm, hình chóp hay uốn lượn bất kỳ. Thật kỳ diệu: dù màng xà phòng mang hình dáng nào đi nữa, tổng độ xoáy đi xuyên qua mặt màng vẫn luôn bằng đúng lưu thông đo dọc theo vòng dây thép!",
        "Dù màng xà phòng phồng thành vòm, chóp hay phẳng, thông lượng curl qua mặt màng luôn bằng đúng lưu thông dọc theo vòng dây biên!",
    ),
    (
        "s02_green_to_3d",
        "Định lý Stokes chính là phiên bản không gian ba chiều của định lý Green. Thay vì một miền phẳng nằm trên mặt đất, ta có một mặt cong Sê bất kỳ được căng trên một đường biên kín Cê trong không gian.",
        "Định lý Stokes mở rộng định lý Green lên không gian 3D: mặt cong S bất kỳ căng trên đường biên kín C.",
    ),
    (
        "s03_patch_mesh",
        "Để thấy lý do, ta chia nhỏ mặt cong Sê thành vô số mảnh vá tí hon. Mỗi mảnh đủ nhỏ nên gần như phẳng, và trên từng mảnh ta kẻ một vòng mũi tên lưu thông chạy ngược chiều khi nhìn từ phía véctơ pháp tuyến en-nờ.",
        "Chia mặt cong S thành vô số mảnh vá gần phẳng, mỗi mảnh mang một vòng lưu thông nhỏ theo quy tắc bàn tay phải.",
    ),
    (
        "s04_cancel_edges",
        "Khi ghép các mảnh vá lại sát nhau, mọi cạnh chung giữa hai mảnh kề nhau đều được đi qua theo hai chiều hoàn toàn ngược nhau. Vì thế toàn bộ các cạnh bên trong triệt tiêu sạch sẽ, chỉ còn lại đúng đường biên kín Cê bao quanh toàn bộ mặt cong!",
        "Mọi cạnh chung giữa hai mảnh kề nhau đều đi ngược chiều nên triệt tiêu về 0 — chỉ còn lại đường biên ngoài cùng C!",
    ),
    (
        "s05_curl_meaning",
        "Trên mỗi mảnh vá nhỏ, lưu thông chính là độ xoáy curl của trường véctơ Ép chiếu lên phương véctơ pháp tuyến en-nờ, nhân với diện tích mảnh đê Sê. Cộng toàn bộ lại, ta thu được thông lượng của curl Ép đi xuyên qua mặt cong.",
        "Lưu thông mỗi mảnh = (curl F · n) dS. Cộng lại chính là thông lượng của trường curl F xuyên qua mặt S.",
    ),
    (
        "s06_right_hand",
        "Một lưu ý sống còn là quy tắc bàn tay phải: ngón cái chỉ theo chiều véctơ pháp tuyến en-nờ của mặt cong, khi đó bốn ngón còn lại uốn cong đúng theo chiều dương của đường biên Cê. Đổi chiều mặt cong thì phải đổi dấu cả lưu thông!",
        "Quy tắc bàn tay phải: ngón cái chỉ theo pháp tuyến n, bốn ngón còn lại chỉ chiều dương của đường biên C.",
    ),
    (
        "s07_stokes_formula",
        "Ghép tất cả lại, ta có phương trình tuyệt đẹp của định lý Stokes: tích phân đường kín Ép đê rờ quanh biên Cê bằng tích phân mặt của curl Ép nhân vô hướng với đê véctơ Sê trên bất kỳ mặt định hướng Sê nào có cùng biên Cê.",
        "Định lý Stokes: ∮_C F · dr = ∬_S (curl F) · n dS — đúng với MỌI mặt S căng trên cùng biên C!",
    ),
    (
        "s08_soap_invariance",
        "Từ đó suy ra hệ quả cực mạnh: đổi một mặt cong phồng lên phức tạp thành một chiếc đĩa phẳng đơn giản! Vì hai mặt có cùng chung vòng dây biên Cê, giá trị thông lượng của curl chắc chắn phải hoàn toàn giống hệt nhau.",
        "Hệ quả: thay mặt vòm phức tạp S₁ bằng chiếc đĩa phẳng S₂ có cùng biên C ⇒ ∬_S₁ curl F · dS = ∬_S₂ curl F · dS!",
    ),
    (
        "s09_concrete_example",
        "Hãy thử một ví dụ số gọn gàng: trường véctơ Ép bằng trừ y, ích, không, và đường biên Cê là đường tròn bán kính Rờ trên mặt phẳng ích y. Ta tính được curl Ép bằng véctơ không, không, hai. Thông lượng qua đĩa phẳng chỉ là hai nhân diện tích pi Rờ bình, ra ngay hai pi Rờ bình!",
        "Ví dụ F = (−y, x, 0), biên là đường tròn bán kính R: curl F = (0, 0, 2) ⇒ ∬_đĩa 2 dA = 2πR² (dù mặt phồng thành bán cầu vẫn ra 2πR²!).",
    ),
    (
        "s10_maxwell_link",
        "Trong vật lý điện từ học, định lý Stokes chính là chìa khóa nối hai dạng của phương trình Maxwell: định luật cảm ứng Faraday và định luật Ampère — biến các định luật tích phân trên vòng dây thành phương trình vi phân cục bộ tại từng điểm trong không gian.",
        "Trong điện từ học: Stokes biến các định luật tích phân Faraday và Ampère thành phương trình Maxwell dạng vi phân cục bộ.",
    ),
    (
        "s11_summary",
        "Tóm lại, định lý Stokes khẳng định rằng muốn biết vòng xoáy tổng hợp chạy quanh biên, ta có thể tích phân curl trên bất kỳ mặt màng xà phòng nào căng trên biên đó. Hãy chọn mặt phẳng nhất, dễ tính nhất!",
        "Định lý Stokes: ∮_C F·dr = ∬_S (curl F)·dS. Luôn chọn mặt S đơn giản nhất cùng biên C để tính toán!",
    ),
]
