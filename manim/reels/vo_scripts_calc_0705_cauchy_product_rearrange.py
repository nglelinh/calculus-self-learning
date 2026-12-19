"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0705_cauchy_product_rearrange.py:
Hội tụ tuyệt đối vs bán hội tụ, định lý sắp xếp lại Riemann và tích Cauchy của hai chuỗi số.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Trong phép cộng hữu hạn, đổi chỗ các số hạng chẳng bao giờ làm đổi tổng. Nhưng với chuỗi vô hạn, đổi thứ tự cộng có thể biến tổng từ lô-ga-rít hai thành một triệu — thậm chí thành âm vô cực!",
        "Đổi thứ tự cộng chuỗi vô hạn: tổng có thể biến thành MỌI SỐ L!",
    ),
    (
        "s02_abs_vs_cond",
        "Chìa khóa nằm ở ranh giới giữa hai loại chuỗi: chuỗi hội tụ tuyệt đối — khi tổng các trị tuyệt đối vẫn hữu hạn; và chuỗi bán hội tụ — chỉ sống sót nhờ các số hạng dương và âm triệt tiêu nhau!",
        "Hội tụ tuyệt đối: Σ|a_n| < ∞  •  Bán hội tụ: Σ a_n hội tụ nhưng Σ|a_n| = ∞.",
    ),
    (
        "s03_dirichlet_safe",
        "Định lý Đi-rích-lê khẳng định một tin siêu vui: nếu chuỗi hội tụ tuyệt đối, bạn muốn xáo trộn thứ tự cộng kiểu gì đi nữa thì tổng mới vẫn giữ nguyên y hệt tổng cũ — an toàn một trăm phần trăm!",
        "Hội tụ tuyệt đối ⇒ đổi thứ tự bất kỳ, tổng KHÔNG BAO GIỜ đổi ✓",
    ),
    (
        "s04_riemann_paradox",
        "Ngược lại, định lý Ri-man gây sốc cho chuỗi bán hội tụ: vì riêng phần dương cộng ra dương vô cực và riêng phần âm cộng ra âm vô cực, bạn chỉ cần nhặt đủ số dương để vượt mục tiêu e lờ, rồi nhặt số âm để kéo xuống — ép tổng về bất kỳ số thực nào!",
        "Định lý Riemann (bán hội tụ): sắp xếp lại có thể hội tụ về BẤT KỲ số L ∈ ℝ!",
    ),
    (
        "s05_ln2_demo",
        "Ví dụ kinh điển: chuỗi một trừ một phần hai cộng một phần ba trừ một phần tư bằng lô-ga-rít hai. Nhưng nếu cứ lấy một số dương rồi hai số âm, tổng tụt ngay xuống đúng một nửa lô-ga-rít hai!",
        "1 − ½ + ⅓ − ¼ + ... = ln 2   •   1 − ½ − ¼ + ⅓ − ⅙ − ⅛ + ... = ½ ln 2!",
    ),
    (
        "s06_cauchy_def",
        "Còn khi nhân hai chuỗi vô hạn với nhau thì sao? Ta dùng tích Cô-si: gom từng đường chéo có tổng chỉ số i cộng di bằng n, hoàn toàn giống nhân hai đa thức rồi nhóm theo cùng bậc!",
        "Tích Cauchy:  c_n = Σ (k=0..n) a_k · b_(n−k)   (nhóm theo đường chéo!).",
    ),
    (
        "s07_mertens_theorem",
        "Khi nào tích Cô-si hội tụ về đúng tích A nhân B? Định lý Méc-ten cho câu trả lời cực đẹp: chỉ cần một trong hai chuỗi hội tụ tuyệt đối và chuỗi kia hội tụ là đủ bảo chứng!",
        "Định lý Mertens: 1 chuỗi HT tuyệt đối + 1 chuỗi HT ⇒ Σ c_n = A · B ✓",
    ),
    (
        "s08_cauchy_trap",
        "Còn nếu cả hai chuỗi đều chỉ bán hội tụ thì coi chừng sập bẫy! Xét chính chuỗi âm một mũ n chia căn n cộng một nhân với chính nó: số hạng tổng quát c n không hề tiến về không, nên tích Cô-si phân kỳ thẳng!",
        "Bẫy: a_n = b_n = (−1)ⁿ / √(n+1) đều bán HT ⇒ |c_n| ≥ 1 ⇒ tích Cauchy PHÂN KỲ ✗",
    ),
    (
        "s09_power_series_safe",
        "Tin tốt là bên trong khoảng hội tụ của chuỗi lũy thừa, mọi chuỗi đều tự động hội tụ tuyệt đối! Nhờ đó ta nhân thoải mái hai chuỗi lũy thừa của e mũ ích và sin ích bằng tích Cô-si mà không lo sai!",
        "Trong (|x| < R), chuỗi lũy thừa HT tuyệt đối ⇒ nhân tích Cauchy luôn ĐÚNG ✓",
    ),
    (
        "s10_summary",
        "Tóm lại: hội tụ tuyệt đối là giấy thông hành vàng — cho phép đổi thứ tự và nhân tích Cô-si thoải mái; còn với chuỗi bán hội tụ, hãy luôn cảnh giác trước cả sắp xếp lại lẫn phép nhân chuỗi!",
        "Ghi nhớ: HT tuyệt đối = an toàn tuyệt đối • Bán HT = cẩn thận Riemann & Cauchy!",
    ),
]
