# Narration for the toon 3D reel "Thể tích bằng tích phân" (volume-by-integration-toon.mp4).
# One TTS request per scene (free-tier quota); sentence start times inside a scene are
# found from pauses in the audio (see build_vo.py) and written to vo_timings.json.
# SCENES: (scene_id, [sentences]). Times in vo_timings.json are seconds from reel start.

SCENES = [
 ("s1_hook", [
  "Cái ly này đựng được bao nhiêu nước?",
  "Thành ly cong, nên công thức hình trụ không dùng được.",
  "Mình thử từng cách, cách nào hỏng thì sửa.",
 ]),
 ("s2_cylinder", [
  "Cách thứ nhất: úp một hình trụ bao ngoài ly.",
  "Bán kính hai, cao bốn, thể tích là mười sáu pi, khoảng năm mươi.",
  "Nhưng nhìn kìa, phần trống quanh đáy ly rất lớn.",
  "Hình trụ chứa gấp đôi lượng nước thật. Quá thô.",
 ]),
 ("s3_discs", [
  "Cách thứ hai: cắt khối nước thành bốn lát nằm ngang.",
  "Mỗi lát gần giống một cái đĩa, tức là một hình trụ thấp.",
  "Cộng bốn đĩa được mười pi. Gần hơn nhiều, nhưng mép đĩa vẫn lồi ra ngoài thành ly.",
  "Cắt mỏng hơn: tám đĩa, được chín pi.",
  "Mười sáu đĩa, tám phẩy năm pi.",
  "Sáu mươi tư đĩa, tám phẩy một hai năm pi. Phần thừa nhỏ dần.",
  "Cắt mỏng mãi, tổng tiến về đúng tám pi.",
 ]),
 ("s4_one_disc", [
  "Phóng to một cái đĩa.",
  "Bán kính là căn x, với x là độ cao của lát.",
  "Bề dày là đê x, rất mỏng.",
  "Thể tích đĩa bằng pi nhân bán kính bình phương, nhân đê x.",
  "Cộng tất cả các đĩa từ đáy lên miệng ly, ta được tích phân từ không đến bốn của pi x đê x, bằng tám pi.",
 ]),
 ("s5_washers", [
  "Giờ đổi sang một vật rỗng ruột.",
  "Lấy miền phẳng nằm giữa đường y bằng x và đường y bằng x bình phương.",
  "Quay miền này quanh trục hoành, ta được một khối giống cái kèn, rỗng ở giữa.",
  "Cắt một lát. Lát này không còn là đĩa đặc, mà là vòng đệm có lỗ.",
  "Bán kính ngoài là x, bán kính trong là x bình phương.",
  "Diện tích vòng đệm bằng pi nhân hiệu hai bình phương: R bình trừ r bình.",
  "Cộng các vòng đệm từ không đến một, thể tích là hai pi trên mười lăm.",
 ]),
 ("s6_shells", [
  "Vẫn miền phẳng đó, nhưng giờ quay quanh trục tung.",
  "Muốn dùng vòng đệm thì phải viết lại mọi thứ theo y. Có cách khác.",
  "Lấy một dải đứng mỏng ở vị trí x.",
  "Quay dải này quanh trục, nó quét ra một vỏ trụ mỏng, như cái lon không nắp không đáy.",
  "Cắt dọc vỏ trụ rồi trải phẳng ra.",
  "Ta được một tấm gần như hình hộp: dài hai pi x, cao x trừ x bình phương, dày đê x.",
  "Khối tròn xoay là nhiều vỏ trụ lồng vào nhau, như các lớp củ hành.",
  "Cộng hết các vỏ, thể tích là pi trên sáu.",
  "Tính lại bằng vòng đệm theo y cũng ra pi trên sáu. Hai cách khớp nhau.",
 ]),
 ("s7_cavalieri", [
  "Không phải khối nào cũng là khối tròn xoay.",
  "Nhìn hai chồng xu này: một chồng thẳng, một chồng xô lệch.",
  "Mỗi lát có cùng diện tích, nên hai chồng có cùng thể tích. Đây là nguyên lý Cavalieri.",
  "Áp dụng cho kim tự tháp đáy vuông: lát ở độ sâu x là một hình vuông.",
  "Diện tích lát là A của x. Cộng các lát mỏng, thể tích bằng tích phân của A x đê x.",
  "Với kim tự tháp cạnh đáy a, cao h, ta được một phần ba a bình phương h.",
 ]),
 ("s8_summary", [
  "Tóm lại, chỉ có một ý: cắt vật thành các mảnh mỏng mà ta tính được, rồi cộng lại.",
  "Mảnh là đĩa: pi f bình phương đê x.",
  "Mảnh là vòng đệm: pi nhân R bình trừ r bình, đê x.",
  "Mảnh là vỏ trụ: hai pi x nhân chiều cao, đê x.",
  "Mảnh là lát cắt bất kỳ: A x đê x.",
  "Câu đố cho bạn: dùng đĩa, chứng minh quả cầu bán kính R có thể tích bốn phần ba pi R mũ ba.",
  "Viết lời giải của bạn ở phần bình luận nhé.",
 ]),
]

# Short on-screen captions (1-3 words each), in the same order as the sentences.
# Built automatically from the sentences in build_vo.py unless overridden here.

