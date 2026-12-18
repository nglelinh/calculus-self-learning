"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0505_improper_p_test_limit.py:
Tích phân suy rộng: Cắt cụt, lấy giới hạn và ranh giới vàng p = 1.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Một dải diện tích kéo dài mãi ra vô cực có thể có giá trị hữu hạn được không? Câu trả lời là có — nhưng chỉ khi đường cong hạ xuống đủ nhanh! Hôm nay ta sẽ giải mã tích phân suy rộng và ranh giới vàng p bằng một.",
        "Dải diện tích kéo dài vô hạn có thể hữu hạn không? Có — nếu đường cong hạ xuống đủ nhanh! Khám phá ranh giới vàng p = 1.",
    ),
    (
        "s02_cutoff_idea",
        "Vì ta không thể thay trực tiếp ký hiệu vô cực vào nguyên hàm, ta dùng mẹo cắt cụt: chỉ tính tích phân từ một đến một số hữu hạn R lớn, rồi mới cho R chạy dần ra vô cực. Nếu giới hạn đó là một số hữu hạn, tích phân hội tụ.",
        "Mẹo cắt cụt: ∫₁^∞ f(x) dx = lim_{R→∞} ∫₁^R f(x) dx. Giới hạn hữu hạn ⇒ hội tụ!",
    ),
    (
        "s03_one_over_x2",
        "Thử với một chia ích bình từ một đến R: nguyên hàm là âm một chia ích, nên diện tích từ một đến R bằng một trừ một chia R. Khi R càng lớn, phần còn thiếu co về không, và tổng diện tích khóa chặt đúng bằng một!",
        "∫₁^R (1/x²) dx = 1 − 1/R → 1 khi R → ∞ ⇒ hội tụ về đúng 1!",
    ),
    (
        "s04_one_over_sqrt",
        "Bây giờ đổi sang một chia căn ích: nhìn mắt thường đường cong vẫn hạ về không, nhưng nó hạ quá chậm! Diện tích từ một đến R bằng hai căn R trừ hai — khi R ra vô cực, con số này phình mãi lên vô cực!",
        "∫₁^R (1/√x) dx = 2√R − 2 → +∞ khi R → ∞ ⇒ phân kỳ dù đường cong vẫn tiến về 0!",
    ),
    (
        "s05_harmonic_edge",
        "Nằm đúng giữa hai thế giới đó là hàm một chia ích. Nguyên hàm của nó là lô-ga-rít tự nhiên của R. Dù lô-ga-rít tăng chậm đến phát sốt, nó vẫn không bị chặn trên — nên tích phân từ một đến vô cực vẫn phân kỳ!",
        "Ranh giới p = 1: ∫₁^R (1/x) dx = ln(R) → +∞ (tăng cực chậm nhưng không bao giờ dừng ⇒ phân kỳ).",
    ),
    (
        "s06_p_test_inf",
        "Tổng quát hóa cho họ một chia ích mũ p trên đoạn một đến vô cực: tích phân hội tụ khi và chỉ khi p lớn hơn một, và khi đó giá trị đúng bằng một chia p trừ một. Còn với mọi p nhỏ hơn hoặc bằng một, nó phân kỳ.",
        "Suy rộng loại 1 (đầu ∞): ∫₁^∞ (1/xᵖ) dx hội tụ ⇔ p > 1 (giá trị = 1/(p−1)); phân kỳ ⇔ p ≤ 1.",
    ),
    (
        "s07_type2_intro",
        "Đừng quên suy rộng loại hai: miền tích phân chỉ dài hữu hạn từ không đến một, nhưng hàm số lại vọt thẳng lên vô cực sát trục tung tại ích bằng không! Ta vẫn cắt cụt bằng số ép-xi-lon dương nhỏ rồi đẩy ép-xi-lon về không.",
        "Suy rộng loại 2 (tiệm cận đứng tại x = 0): ∫₀¹ f(x) dx = lim_{ε→0⁺} ∫_ε¹ f(x) dx.",
    ),
    (
        "s08_type2_flip",
        "Điều kỳ diệu là luật p hoàn toàn đảo ngược trên đoạn không đến một! Một chia căn ích giờ lại hội tụ về hai, vì đỉnh cao sát không đủ gầy. Trong khi đó một chia ích bình lại quá béo sát trục tung nên phân kỳ ra vô cực!",
        "Trên (0, 1], vai trò đảo ngược: ∫₀¹ (1/√x) dx = 2 (hội tụ), còn ∫₀¹ (1/x²) dx = +∞ (phân kỳ)!",
    ),
    (
        "s09_symmetry_table",
        "Đặt hai trường hợp cạnh nhau để nhớ trọn đời: ở xa vô cực, ta cần số mũ lớn hơn một để đuôi tụt đủ nhanh; còn gần không, ta cần số mũ nhỏ hơn một để gai không quá nhọn. Riêng ranh giới p bằng một phân kỳ ở cả hai đầu!",
        "Bảng đối xứng:  [1, ∞) cần p > 1  |  (0, 1] cần p < 1  |  p = 1 phân kỳ ở cả hai phía!",
    ),
    (
        "s10_summary",
        "Tóm lại: gặp vô cực hay điểm gián đoạn không xác định, luôn cắt cụt bằng tham số rồi lấy giới hạn. Và hãy khắc sâu ranh giới vàng p bằng một — chiếc la bàn nhanh nhất cho mọi bài kiểm tra hội tụ.",
        "Tích phân suy rộng: cắt cụt → lấy giới hạn. Ghi nhớ la bàn p = 1: ở ∞ cần p > 1, gần 0 cần p < 1!",
    ),
]
