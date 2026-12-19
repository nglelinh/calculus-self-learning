"""Vietnamese voiceover script for calc-0004-quantifiers-proof-toolkit.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đọc định nghĩa giới hạn epsilon delta mà thấy hoa mắt vì toàn ký hiệu chữ A ngược và chữ E ngược? Thực ra đó chỉ là bốn công cụ logic cực kỳ gọn nhẹ giúp ta nói chuyện chính xác tuyệt đối!",
        "4 công cụ chứng minh trong giải tích: ∀/∃, phản đảo, phản chứng & quy nạp!",
    ),
    (
        "s02_quantifiers",
        "Ký hiệu chữ A ngược đọc là với mọi, còn chữ E ngược đọc là tồn tại ít nhất một. Trong giải tích, thứ tự hai lượng từ này quyết định toàn bộ ý nghĩa! Với mọi người đều có một người mẹ khác hẳn tồn tại một người mẹ chung cho tất cả!",
        "THỨ TỰ LÀ TẤT CẢ: ∀x ∃y P(x, y)  ≠  ∃y ∀x P(x, y)!",
    ),
    (
        "s03_negation",
        "Để phủ định một mệnh đề có lượng từ, ta chỉ làm đúng hai thao tác như lật công tắc: đổi mọi thành tồn tại, đổi tồn tại thành mọi, rồi phủ định điều kiện ở cuối! Cách này dùng suốt khi bác bỏ tính hội tụ!",
        "Quy tắc phủ định: ¬(∀ε > 0, ∃δ > 0, P)  ⇔  ∃ε > 0, ∀δ > 0, ¬P!",
    ),
    (
        "s04_direct_proof",
        "Cách chứng minh tự nhiên nhất là chứng minh trực tiếp: giả sử P đúng, dùng các bước suy luận đại số và bất đẳng thức rõ ràng để đi thẳng tới Q. Trong chứng minh giới hạn, ta luôn làm nháp ngược từ Q trước rồi mới viết xuôi!",
        "Chứng minh trực tiếp (P ⇒ Q): nháp ngược tìm δ, trình bày xuôi từ δ!",
    ),
    (
        "s05_contrapositive",
        "Nếu P kéo theo Q khó quá, hãy thử chứng minh mệnh đề phản đảo: giả sử Q sai rồi suy ra P sai! Hai mệnh đề P kéo theo Q và không Q kéo theo không P hoàn toàn tương đương logic với nhau!",
        "Phản đảo: (P ⇒ Q)  ⇔  (¬Q ⇒ ¬P)  (tương đương logic tuyệt đối!).",
    ),
    (
        "s06_contradiction",
        "Chứng minh phản chứng là chiến thuật đánh vào mâu thuẫn: giả sử điều cần chứng minh là SAI, suy diễn hợp lệ cho tới khi va phải một điều phi lý như hai bằng một hoặc một số vừa chẵn vừa lẻ — suy ra giả thiết sai!",
        "Phản chứng: giả sử ¬P ⇒ gặp mâu thuẫn ⇒ kết luận P đúng!",
    ),
    (
        "s07_sqrt2_demo",
        "Ví dụ kinh điển nhất mọi thời đại: chứng minh căn hai là số vô tỷ bằng phản chứng! Giả sử căn hai bằng p chia q tối giản, bình phương suy ra cả p và q đều chẵn — mâu thuẫn ngay với giả thiết phân số tối giản!",
        "√2 ∉ ℚ: giả sử √2 = p/q tối giản ⇒ 2 | p và 2 | q (mâu thuẫn!).",
    ),
    (
        "s08_induction",
        "Để chứng minh một mệnh đề đúng với mọi số tự nhiên n, ta dùng domino quy nạp toán học gồm đúng hai bước: xô đổ quân cờ đầu tiên ở n bằng một, và chứng minh nếu quân k đổ thì quân k cộng một chắc chắn đổ theo!",
        "Quy nạp: (1) Cơ sở P(1) đúng • (2) P(k) ⇒ P(k+1) • Kết luận ∀n ∈ ℕ P(n)!",
    ),
    (
        "s09_counterexample",
        "Còn để bác bỏ một mệnh đề với mọi, bạn không cần chứng minh dài dòng — chỉ cần đưa ra đúng một phản ví dụ duy nhất! Ví dụ: hàm trị tuyệt đối liên tục tại không nhưng không có đạo hàm tại không!",
        "Bác bỏ ∀x P(x): chỉ cần 1 PHẢN VÍ DỤ duy nhất (vd: f(x) = |x| tại 0)!",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: giữ đúng thứ tự mọi và tồn tại; phủ định bằng cách lật công tắc lượng từ; dùng phản đảo khi ngược dễ hơn xuôi; phản chứng khi tìm mâu thuẫn; quy nạp cho mọi số tự nhiên; và một phản ví dụ để bác bỏ!",
        "∀/∃ & phủ định • Trực tiếp • Phản đảo • Phản chứng • Quy nạp • Phản ví dụ.",
    ),
]
