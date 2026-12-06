"""Lời dẫn tiếng Việt cho reel line_integral_curtain.py (bài 14_02, video line-integral-curtain.mp4, 4 phút 20 giây (259,7 s)).

Bản phát hành đầu là video không tiếng. File này để thu âm và ghép lời sau (Gemini TTS hoặc ElevenLabs),
không dùng khi dựng video. Mốc giây lấy từ dòng "BEAT <tên> <giây>" khi render HQ 30 fps:
hook 0.0, curtain 12.5, riemann 34.2, zoom 57.6, param 79.1, unroll 106.8, reparam 137.4, circle 156.4,
wire 182.5, summary 231.1, puzzle 248.2, end 259.7.
Số liệu trong lời dẫn khớp với script: diện tích rèm 6,751; L ≈ 4,54; dải 6/12/24/48 cho 6,571 / 6,711 / 6,741 / 6,749.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, "hook",
     "Trên sàn nhà có một đường cong C. Phía trên là một mặt cong, z bằng f của x, y, giống như một trần nhà. "
     "Câu hỏi là: bức rèm treo giữa đường cong và trần nhà rộng bao nhiêu?"),
    (12.7, "curtain",
     "Cho một điểm chạy dọc đường cong, kéo theo một thanh dựng thẳng từ sàn lên tới trần. "
     "Thanh đó quét ra một bức rèm uốn lượn. "
     "Tích phân đường loại một, tích phân trên C của f d s, chính là diện tích bức rèm này: khoảng sáu phẩy bảy năm."),
    (34.4, "riemann",
     "Nhưng đáy rèm là đường cong, vậy tính diện tích thế nào? Ta cắt rèm thành những dải hẹp. "
     "Mỗi dải gần như một hình chữ nhật: cao f, rộng delta s. "
     "Sáu dải cho sáu phẩy năm bảy, mười hai dải cho sáu phẩy bảy một, bốn mươi tám dải đã sát sáu phẩy bảy năm. "
     "Dải càng hẹp, tổng càng gần diện tích thật."),
    (57.8, "zoom",
     "Giờ nhìn từ trên xuống, và phóng to một mẩu rất ngắn của đường cong. "
     "Phóng đủ gần thì mẩu đó phẳng lì như một đoạn thẳng. "
     "Theo định lý Pytago, d s bình bằng d x bình cộng d y bình, nên d s bằng căn của d x bình cộng d y bình."),
    (79.3, "param",
     "Tính trực tiếp trên đường cong thì khó, nên ta mượn một biến thời gian t, chạy đều từ không đến bốn. "
     "Thanh trượt màu vàng đi đều, nhưng điểm trên đường cong lúc nhanh lúc chậm. "
     "Tốc độ của nó là độ dài vectơ vận tốc, chuẩn của r phẩy t. "
     "Trong một khoảng thời gian d t, điểm đi được quãng đường d s bằng chuẩn r phẩy t nhân d t."),
    (107.0, "unroll",
     "Quay lại bức rèm, và trải phẳng nó ra, như gỡ một tấm vải khỏi khung. "
     "Trải theo độ dài cung s, đáy dài L, chiều cao vẫn là f, diện tích giữ nguyên. "
     "Bây giờ đổi trục đáy sang t. Ở đoạn điểm chạy nhanh, rèm bị kéo cao lên để bù diện tích. "
     "Diện tích vẫn là sáu phẩy bảy năm: tích phân trên C của f d s bằng tích phân từ không đến bốn của f của r t, nhân chuẩn r phẩy t, d t. "
     "Dải đỏ d t quét ngang chính là tổng Riemann quen thuộc."),
    (137.6, "reparam",
     "Thử một cách tham số khác, t bằng phi của u. Điểm chạy theo nhịp khác, nên hình dạng miền thay đổi. "
     "Nhưng con số diện tích vẫn đứng yên. "
     "Tích phân đường loại một không phụ thuộc cách tham số hoá."),
    (156.6, "circle",
     "Kiểm tra bằng một ví dụ. C là đường tròn bán kính hai, trần là f bằng x bình cộng y bình. "
     "Trên đường tròn, x bình cộng y bình luôn bằng bốn, nên rèm là một dải trụ cao bốn. "
     "Trải ra, ta được hình chữ nhật cao bốn, dài bằng chu vi bốn pi: diện tích mười sáu pi, khoảng năm mươi phẩy hai bảy. Khớp với công thức."),
    (182.7, "wire",
     "Giờ C là nửa vòng tròn bán kính một, trần là mặt phẳng z bằng một cộng y. "
     "Ép chiều cao xuống chính sợi dây: f trở thành mật độ rô bằng một cộng y. Dây đặc ở trên đỉnh, loãng ở hai đầu. "
     "Đi dọc dây và cộng dồn rô d s, ta được khối lượng: pi cộng hai, khoảng năm phẩy một bốn. "
     "Trọng tâm, y gạch bằng một phần m nhân tích phân y rô d s, khoảng không phẩy sáu chín: phần trên đặc hơn nên trọng tâm nằm cao. "
     "Nếu dây đồng chất, trọng tâm hạ xuống hai chia pi, khoảng không phẩy sáu bốn. "
     "Còn nửa đĩa đặc thì trọng tâm chỉ ở không phẩy bốn hai, thấp hơn, vì dây dồn hết khối lượng ra mép."),
    (231.3, "summary",
     "Tóm lại: tích phân trên C của f d s là diện tích bức rèm cao f dựng trên C. "
     "Mỗi mẩu nhỏ có d s bằng chuẩn r phẩy t nhân d t, nên ta tính bằng một tích phân theo t. "
     "Đổi tham số hay đổi chiều đi, kết quả không đổi. Và khi f là mật độ, ta được khối lượng của sợi dây."),
    (248.4, "puzzle",
     "Đố bạn: khi f bằng một, tích phân này đo cái gì? Và bức rèm trên đường tròn bán kính một, dưới trần z bằng một cộng x, có diện tích bao nhiêu? Để lại đáp án nhé."),
]
