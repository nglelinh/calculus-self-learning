"""Lời dẫn tiếng Việt (audio-first, không dùng ẩn dụ trò chơi) cho reel epsilon_delta_game.py.

Tư tưởng xuyên suốt:
"Dù bóp nhỏ sai số ε quanh L đi bao nhiêu nữa, ta luôn tìm được một khoảng δ màu đỏ đủ gần a
sao cho toàn bộ mọi giá trị f(x) trong lân cận đó đều chui gọn vào bên trong khoảng ε quanh L."

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_intro",
        "Khi ích tiến dần về hai, ích bình tiến dần về bốn. Nghe rất trực quan, nhưng để làm toán chặt chẽ, ta không thể chỉ nói chung chung là tiến gần, mà phải đo chính xác mức độ gần đó bằng hai khoảng sai số ép-xi-lon và đen-ta.",
        "Khi x tiến về 2, x² tiến về 4. Để làm toán chặt chẽ, ta không nói chung chung là “gần”, mà đo chính xác bằng hai khoảng sai số ε và δ.",
    ),
    (
        "s02_core_idea",
        "Ý tưởng cốt lõi thực ra rất tự nhiên: trên trục tung, quanh giá trị bốn, ta khoanh một vùng sai số ép-xi-lon màu vàng. Câu hỏi đặt ra là: có thể kéo ích lại đủ gần hai hay không, để toàn bộ giá trị của hàm số đều chui gọn vào vùng ép-xi-lon này?",
        "Ý tưởng cốt lõi: trên trục tung, quanh 4, ta khoanh một vùng sai số ε màu vàng. Liệu có thể kéo x lại đủ gần 2 để mọi giá trị f(x) đều chui gọn vào vùng ε này?",
    ),
    (
        "s03_delta_too_wide",
        "Trên trục hoành quanh điểm hai, ta thử chọn một khoảng đen-ta màu đỏ. Nếu khoảng đen-ta đỏ này còn quá rộng, hãy quan sát tia chiếu từ các điểm ích gần hai đầu mút: giá trị ép của ích bị vọt ra ngoài vùng màu vàng. Nghĩa là khoảng đen-ta này chưa đủ gần.",
        "Trên trục hoành quanh 2, ta chọn một khoảng δ màu đỏ. Nếu δ còn quá rộng, các tia chiếu cho thấy f(x) bị vọt ra ngoài vùng ε vàng — tức là chưa đủ gần.",
    ),
    (
        "s04_delta_fits",
        "Giờ ta thu hẹp khoảng đen-ta đỏ lại gần điểm hai hơn, còn khoảng không phẩy hai ba. Hãy nhìn mọi điểm ích quét qua toàn bộ khoảng đỏ này: khi chiếu lên đồ thị rồi chiếu ngang sang trục tung, tất cả mọi giá trị ép của ích đều chui gọn vào bên trong vùng ép-xi-lon quanh bốn.",
        "Thu hẹp khoảng δ đỏ lại quanh 2 (δ ≈ 0,23): khi quét mọi điểm x trong khoảng đỏ, tất cả giá trị f(x) chiếu sang trục tung đều chui gọn vào vùng ε quanh 4.",
    ),
    (
        "s05_squeeze_1",
        "Nhưng một lần như vậy chưa đủ để gọi là giới hạn. Bản chất của định nghĩa nằm ở chỗ: dù ta bóp nhỏ sai số ép-xi-lon đi bao nhiêu nữa, ta vẫn luôn tìm được một khoảng đen-ta đỏ đủ nhỏ đáp ứng được điều đó.",
        "Một lần chưa đủ: bản chất của định nghĩa là dù bóp nhỏ sai số ε đi bao nhiêu nữa, ta vẫn luôn tìm được một khoảng δ đỏ đủ nhỏ đáp ứng được.",
    ),
    (
        "s06_zoom_4x",
        "Hãy thử bóp ép-xi-lon xuống chỉ còn không phẩy hai lăm và phóng to bốn lần trên lưới toạ độ mịn. Khoảng đen-ta đỏ lập tức co nhỏ lại theo, chỉ còn không phẩy không sáu. Quét lại toàn bộ lân cận đỏ quanh hai, mọi giá trị ép của ích một lần nữa chui gọn vào vùng ép-xi-lon.",
        "Bóp ε xuống 0,25 và phóng to ×4 trên lưới mịn: khoảng δ đỏ co lại còn 0,06. Quét toàn bộ lân cận đỏ quanh 2, mọi giá trị f(x) lại chui gọn vào vùng ε.",
    ),
    (
        "s07_zoom_16x",
        "Ta tiếp tục bóp ép-xi-lon xuống cực nhỏ, chỉ còn không phẩy không sáu, và phóng to mười sáu lần. Trên lưới siêu mịn này, đường cong ích bình duỗi gần như thẳng tắp, và ta vẫn tìm được một khoảng đen-ta đỏ nhỏ khoảng không phẩy không mười bốn để mọi giá trị của hàm số chui trọn vào vòng ép-xi-lon.",
        "Bóp tiếp ε xuống 0,06 và phóng to ×16: trên lưới siêu mịn, đường cong x² gần như thẳng tắp, và khoảng δ đỏ ≈ 0,014 vẫn giữ toàn bộ f(x) chui trọn vào vùng ε.",
    ),
    (
        "s08_why_order",
        "Từ đây ta hiểu ngay vì sao trong định nghĩa, ép-xi-lon luôn đứng trước còn đen-ta đứng sau. Nếu giữ cứng một khoảng đen-ta đỏ cố định rồi bóp nhỏ ép-xi-lon dần đi, các giá trị ở rìa khoảng đỏ sẽ lập tức lọt ra ngoài vùng vàng. Do đó, khoảng đen-ta đỏ bắt buộc phải chọn theo ép-xi-lon.",
        "Vì sao ε luôn đứng trước δ? Nếu giữ cứng một khoảng δ đỏ cố định rồi bóp nhỏ ε, các giá trị ở rìa lập tức lọt ra ngoài vùng vàng — nên δ bắt buộc phải chọn theo ε.",
    ),
    (
        "s09_formula_guarantee",
        "Và ta không cần phải phóng to mãi đến vô tận. Vì ích bình trừ bốn bằng ích trừ hai nhân ích cộng hai, chỉ cần giữ ích cách hai chưa tới một thì ích cộng hai nhỏ hơn năm. Vậy với mọi ép-xi-lon nhỏ đến đâu, chọn đen-ta bằng số nhỏ hơn giữa một và ép-xi-lon chia năm là luôn đảm bảo mọi giá trị rơi vào vùng ép-xi-lon.",
        "Không cần phóng to mãi: vì |x² − 4| = |x − 2|·|x + 2| < 5|x − 2| khi |x − 2| < 1, nên chọn δ = min(1, ε/5) luôn đảm bảo mọi f(x) chui vào vùng ε dù ε nhỏ đến đâu.",
    ),
    (
        "s10_punctured_hole",
        "Lùi ống kính về toàn cảnh. Giờ giả sử ta khoét một lỗ tại đúng ích bằng hai và đẩy riêng giá trị ép của hai nhảy lên tận sáu. Nếu định nghĩa tính cả đúng điểm hai, chấm đỏ lẻ loi này sẽ nằm tít ngoài vùng ép-xi-lon, dù mọi điểm lân cận xung quanh đều tiến rất đẹp về bốn.",
        "Lùi về toàn cảnh: nếu khoét lỗ tại x = 2 và đẩy riêng f(2) lên 6, điểm lẻ loi này nằm ngoài vùng ε dù mọi điểm xung quanh đều tiến sát về 4.",
    ),
    (
        "s11_why_gt_zero",
        "Chính vì vậy, định nghĩa thêm điều kiện khoảng cách từ ích tới a lớn hơn không. Ta bỏ qua đúng điểm ích bằng hai, chỉ kiểm tra toàn bộ các điểm khác hai trong khoảng đen-ta đỏ. Mọi giá trị lân cận vẫn chui gọn vào vùng ép-xi-lon, nên giới hạn vẫn bằng bốn.",
        "Vì vậy định nghĩa thêm 0 < |x − a|: bỏ qua đúng điểm x = 2, chỉ xét các điểm khác 2 trong khoảng δ đỏ — mọi giá trị lân cận vẫn chui gọn vào vùng ε, nên giới hạn vẫn là 4.",
    ),
    (
        "s12_jump_fail",
        "Ngược lại, khi nào một hàm số không có giới hạn? Hãy lùi về toàn cảnh và xét hàm bước nhảy tại ích bằng hai: nhánh trái tiến về bốn, nhưng nhánh phải nhảy lên năm. Chỉ cần bóp vùng ép-xi-lon quanh bốn xuống không phẩy năm.",
        "Khi nào hàm không có giới hạn? Xét hàm bước nhảy tại x = 2: nhánh trái tiến về 4, nhánh phải nhảy lên 5. Chỉ cần bóp vùng ε quanh 4 xuống 0,5.",
    ),
    (
        "s13_jump_zoom",
        "Bây giờ dù ta phóng to mười hai lần trên lưới mịn và bóp khoảng đen-ta đỏ nhỏ sát về hai đến mức nào, bên phải điểm hai trong khoảng đỏ vẫn luôn có những điểm mà giá trị ép của ích vọt lên tận năm, nằm ngoài hẳn vùng ép-xi-lon. Không có khoảng đen-ta đỏ nào giữ trọn được hàm số, nên giới hạn không tồn tại.",
        "Dù phóng to ×12 và bóp khoảng δ đỏ nhỏ sát về 2 đến đâu, các điểm bên phải trong khoảng đỏ vẫn cho f(x) ≥ 5, nằm ngoài hẳn vùng ε — nên giới hạn không tồn tại.",
    ),
    (
        "s14_read_formula",
        "Bây giờ lùi về toàn cảnh và đọc lại toàn bộ công thức định nghĩa: với mọi sai số ép-xi-lon dương quanh L, ta luôn tìm được một khoảng đen-ta đỏ dương quanh a, sao cho với mọi ích nằm trong khoảng đỏ đó và khác a, toàn bộ giá trị ép của ích đều chui gọn vào trong vùng ép-xi-lon quanh L.",
        "Đọc trọn vẹn định nghĩa: ∀ε > 0, ∃δ > 0, ∀x: 0 < |x − a| < δ ⇒ |f(x) − L| < ε — dù bóp ε nhỏ đến đâu, luôn có khoảng δ đỏ để mọi f(x) lân cận chui gọn vào vùng ε.",
    ),
    (
        "s15_outro",
        "Bỏ qua vẻ ngoài đầy ký hiệu, đó chính là toàn bộ linh hồn của giới hạn: bóp sai số ép-xi-lon nhỏ đến đâu, luôn có một lân cận đen-ta đủ gần để toàn bộ giá trị hàm số chui trọn vào bên trong.",
        "Linh hồn của giới hạn: bóp sai số ε nhỏ đến đâu, luôn có một lân cận δ đủ gần để toàn bộ giá trị hàm số chui trọn vào bên trong.",
    ),
]
