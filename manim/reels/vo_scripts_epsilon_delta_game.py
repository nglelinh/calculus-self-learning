"""Lời dẫn tiếng Việt (audio-first) cho reel epsilon_delta_game.py (epsilon-delta-game.mp4).

Mỗi phần tử: (seg_id, tts_text, vtt_text)
- tts_text: văn bản tối ưu phát âm tự nhiên cho VieNeu-TTS (giọng Hải Đăng, 48 kHz).
- vtt_text: văn bản hiển thị chuẩn ký hiệu toán học cho phụ đề WebVTT.
"""

SEGMENTS = [
    (
        "act1_hook",
        "Khi ích tiến dần về hai, ích bình tiến tới bốn. Nghe rất hiển nhiên, nhưng trong toán học, nói tiến tới hay gần tuỳ ý lại quá mơ hồ.",
        "Khi x tiến dần về 2, x² tiến tới 4. Nghe rất hiển nhiên, nhưng trong toán học, nói “tiến tới” hay “gần tuỳ ý” lại quá mơ hồ.",
    ),
    (
        "act1_why_error",
        "Sai số không phẩy một đã gọi là gần chưa, hay phải đến một phần triệu? Để chấm dứt tranh cãi, Cauchy và Weierstrass biến chữ gần thành một trò chơi sai số cụ thể.",
        "Sai số 0,1 đã gọi là gần chưa, hay phải đến một phần triệu? Cauchy và Weierstrass biến chữ “gần” thành một trò chơi sai số cụ thể.",
    ),
    (
        "act1_sensor",
        "Hãy nghĩ như một kỹ sư chỉnh máy: khách hàng đặt trước sai số đầu ra cho phép, ví dụ không lệch quá một phần trăm, và bạn phải chỉnh độ chính xác đầu vào tương ứng. Đó chính là gốc rễ của cặp số ép-xi-lon và đen-ta.",
        "Hãy nghĩ như kỹ sư chỉnh máy: khách hàng đặt trước sai số đầu ra cho phép, và bạn phải chỉnh dung sai đầu vào tương ứng — đó chính là gốc rễ của cặp ε–δ.",
    ),
    (
        "act2_eps_first",
        "Vì sao ép-xi-lon luôn đứng trước đen-ta? Hãy nghĩ theo chiều đầu ra quyết định đầu vào: người thách chốt trước sai số đầu ra ép-xi-lon, tức một dải ngang màu vàng quanh bốn.",
        "Vì sao ε luôn đứng trước δ? Đầu ra quyết định đầu vào: người thách chốt trước sai số đầu ra ε — một dải ngang màu vàng quanh 4.",
    ),
    (
        "act2_delta_reply",
        "Ta đáp lại bằng dung sai đầu vào đen-ta: một dải dọc màu xanh quanh hai. Nếu đen-ta quá rộng, đoạn đồ thị sẽ tràn ra khỏi dải vàng, báo đỏ là thua. Thu hẹp đen-ta lại, toàn bộ đoạn cong chui gọn vào trong là thắng.",
        "Ta đáp lại bằng dung sai đầu vào δ — một dải dọc màu xanh quanh 2. δ quá rộng thì đồ thị tràn khỏi dải vàng (thua); thu hẹp δ để đoạn cong chui gọn vào trong (thắng).",
    ),
    (
        "act2_order_matters",
        "Điều gì xảy ra nếu ta đảo ngược thứ tự, chốt cứng một đen-ta cố định trước cho mọi ép-xi-lon? Chỉ cần người thách siết dải ngang ép-xi-lon nhỏ hơn nữa, đường cong lập tức xuyên thủng dải vàng. Nên đen-ta bắt buộc phải phụ thuộc vào ép-xi-lon.",
        "Nếu đảo ngược thứ tự, chốt cứng một δ cố định cho mọi ε: chỉ cần siết dải ngang ε nhỏ thêm, đồ thị lập tức xuyên thủng dải vàng — nên δ bắt buộc phải phụ thuộc vào ε.",
    ),
    (
        "act3_zoom1",
        "Giờ hãy phóng to mượt vào điểm hai bốn trên lưới toạ độ. Với ép-xi-lon bằng một, đen-ta khoảng không phẩy hai ba sáu giữ toàn bộ đường cong nằm gọn trong dải.",
        "Phóng to mượt vào điểm (2, 4) trên lưới toạ độ. Với ε = 1, chọn δ ≈ 0,236 giữ toàn bộ đường cong nằm gọn trong dải.",
    ),
    (
        "act3_zoom2",
        "Người thách siết ép-xi-lon xuống không phẩy hai lăm. Ống kính phóng to bốn lần, lưới toạ độ tự chia mịn thêm, và dải đen-ta co lại chỉ còn không phẩy không sáu mốt để tiếp tục thắng.",
        "Người thách siết ε xuống 0,25. Ống kính phóng to ×4, lưới toạ độ tự chia mịn thêm, và dải δ co lại còn 0,061 để tiếp tục thắng.",
    ),
    (
        "act3_zoom3",
        "Siết tiếp ép-xi-lon xuống không phẩy không sáu và phóng to mười sáu lần. Bạn thấy không: đường cong ích bình duỗi gần như thẳng tắp, và tỉ số ép-xi-lon chia đen-ta tiến sát về bốn, chính là độ dốc tại hai.",
        "Siết tiếp ε xuống 0,06 và phóng to ×16: đường cong x² duỗi gần như thẳng tắp, và tỉ số ε / δ tiến sát về 4 — chính là độ dốc tiếp tuyến tại 2.",
    ),
    (
        "act3_formula_bridge",
        "Chẳng lẽ ta phải phóng to mãi đến vô tận? Không cần! Vì ích bình trừ bốn bằng ích trừ hai nhân ích cộng hai. Chỉ cần ép ích nằm trong khoảng một đơn vị quanh hai thì ích cộng hai luôn nhỏ hơn năm. Vậy chọn đen-ta bằng số nhỏ hơn giữa một và ép-xi-lon chia năm là thắng mọi vòng ngay lập tức.",
        "Không cần phóng to mãi! Vì |x² − 4| = |x − 2|·|x + 2|, khi |x − 2| < 1 thì |x + 2| < 5, nên chọn δ = min(1, ε/5) sẽ thắng mọi vòng ngay lập tức.",
    ),
    (
        "act4_hole",
        "Lùi ống kính về toàn cảnh. Giờ ta khoét một lỗ tại ích bằng hai và đẩy riêng giá trị ép tại hai nhảy vọt lên sáu. Nếu không loại bỏ điểm hai, đúng một chấm đỏ lẻ loi này sẽ phá hỏng toàn bộ trò chơi dù xung quanh đẹp như mơ.",
        "Lùi ống kính về toàn cảnh. Khoét lỗ tại x = 2 và đẩy riêng f(2) lên 6: nếu không loại bỏ x = 2, chấm đỏ lẻ loi này sẽ phá hỏng trò chơi dù xung quanh đẹp như mơ.",
    ),
    (
        "act4_why_gt0",
        "Đó là lý do định nghĩa đòi hỏi khoảng cách từ ích tới hai lớn hơn không: ta khoét bỏ đúng đường ích bằng hai để giới hạn chỉ đo xu hướng lân cận.",
        "Đó là lý do định nghĩa đòi hỏi 0 < |x − a|: khoét bỏ đúng đường x = a để giới hạn chỉ đo xu hướng lân cận.",
    ),
    (
        "act5_jump",
        "Lùi lại toàn cảnh và đổi sang hàm bước nhảy tại ích bằng hai: nhánh trái tiến về bốn, nhưng nhánh phải nhảy vọt lên năm. Người thách chỉ cần chốt một dải ép-xi-lon bằng không phẩy năm. Dù ta phóng to mãi và thu hẹp đen-ta đến đâu, nhánh phải vẫn nằm ngoài dải vàng. Không đen-ta nào thắng, nên giới hạn không tồn tại.",
        "Đổi sang hàm bước nhảy tại x = 2: nhánh trái tiến về 4, nhánh phải nhảy lên 5. Chốt một dải ε = 0,5: dù phóng to mãi và siết δ đến đâu, nhánh phải vẫn nằm ngoài dải vàng — không tồn tại giới hạn.",
    ),
    (
        "act5_zoom_fail",
        "Nhìn kỹ trên lưới khi ta phóng to mười hai lần: khoảng nhảy một đơn vị trở nên khổng lồ, còn dải vàng ép-xi-lon thì đứng yên bên dưới. Đây chính là phép phủ định định nghĩa: chỉ cần chỉ ra một ép-xi-lon mà mọi đen-ta đều thất bại.",
        "Phóng to ×12: khoảng nhảy 1 đơn vị trở nên khổng lồ so với dải ε. Đây chính là phủ định định nghĩa: chỉ cần tồn tại một ε mà mọi δ đều thất bại.",
    ),
    (
        "act6_formula",
        "Ghép tất cả lại, ta có trọn vẹn định nghĩa ép-xi-lon đen-ta: với mọi sai số đầu ra ép-xi-lon dương, luôn tìm được dung sai đầu vào đen-ta dương, sao cho mọi ích khác a trong dải đen-ta đều cho ép của ích rơi gọn trong dải ép-xi-lon. Mọi ký hiệu đều có lý do sống còn của nó.",
        "Ghép tất cả lại: ∀ε > 0, ∃δ > 0, ∀x: 0 < |x − a| < δ ⇒ |f(x) − L| < ε. Mọi ký hiệu trong định nghĩa đều có lý do sống còn của nó.",
    ),
    (
        "act6_outro",
        "Hãy nhớ ba chìa khoá: ép-xi-lon luôn đi trước để thử thách, đen-ta đi sau để đáp trả, và điều kiện lớn hơn không giữ cho điểm a luôn đứng ngoài cuộc chơi. Nắm vững điều này, toàn bộ giải tích sẽ trở nên trong suốt.",
        "Ba chìa khoá: ε đi trước để thử thách, δ đi sau để đáp trả, và 0 < |x − a| giữ điểm a đứng ngoài cuộc chơi. Nắm vững điều này, giải tích sẽ trở nên trong suốt.",
    ),
]
