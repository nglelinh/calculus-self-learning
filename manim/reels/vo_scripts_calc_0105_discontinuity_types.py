"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0105_discontinuity_types.py:
Hàm liên tục và 3 loại gián đoạn (bỏ được, bước nhảy, vô cực) + bài toán tìm tham số k để liên tục.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đồ thị chỉ bị khoét mất đúng một hạt cát nhỏ xíu có gọi là gián đoạn không? Có đấy! Nhưng tin vui là điểm gián đoạn kiểu lỗ hổng đó vá lại được ngay trong một giây — khác hẳn với bước nhảy hay tiệm cận đứng!",
        "3 kiểu gián đoạn: Lỗ hổng (vá được!)  •  Bước nhảy  •  Vô cực!",
    ),
    (
        "s02_three_conds",
        "Để hàm ép liên tục tại điểm a, phải đủ cả ba điều kiện cùng lúc: một là ép a xác định; hai là giới hạn khi ích tiến tới a tồn tại hữu hạn; ba là giới hạn đó bằng đúng ép a!",
        "Liên tục tại a ⇔ (1) f(a) xác định, (2) lim f(x) tồn tại, (3) lim f(x) = f(a).",
    ),
    (
        "s03_removable",
        "Loại một là gián đoạn bỏ được — tức lỗ hổng! Giới hạn trái và phải bằng nhau và hữu hạn, chỉ bị sai hoặc thiếu đúng giá trị tại điểm a, giống như hàm sin ích chia ích tại không.",
        "Loại 1 — Bỏ được (lỗ hổng): lim(x→a) f(x) = L hữu hạn, nhưng f(a) ≠ L hoặc thiếu!",
    ),
    (
        "s04_patch_hole",
        "Cách vá điểm gián đoạn bỏ được siêu gọn: chỉ cần định nghĩa lại ép tại a bằng đúng giới hạn e lờ! Với sin ích chia ích, gán ép không bằng một là đồ thị liền mạch hoàn hảo ngay!",
        "Vá lỗ hổng: đặt f(0) = lim (sin x / x) = 1 ⇒ hàm liên tục hoàn toàn ✓",
    ),
    (
        "s05_jump",
        "Loại hai là gián đoạn bước nhảy: cả giới hạn trái và giới hạn phải đều hữu hạn, nhưng hai bên không chịu gặp nhau! Ví dụ kinh điển là hàm dấu hoặc hàm phần nguyên sàn ích tại mọi số nguyên.",
        "Loại 2 — Bước nhảy: lim⁻ f(x) ≠ lim⁺ f(x) (cả hai hữu hạn, không vá được!).",
    ),
    (
        "s06_infinite",
        "Loại ba là gián đoạn vô cực: ít nhất một phía phóng thẳng lên dương vô cực hoặc âm vô cực, tạo thành tiệm cận đứng như hàm một phần ích tại không — hoàn toàn không thể vá nổi!",
        "Loại 3 — Vô cực: lim⁻ hoặc lim⁺ = ±∞  (tiệm cận đứng, ví dụ 1/x tại 0).",
    ),
    (
        "s07_piecewise_ex",
        "Dạng bài thi phổ biến nhất: cho hàm chia nhánh, nhánh trái là ích bình cộng ca, nhánh phải là ba ích trừ một tại ranh giới ích bằng hai — tìm tham số ca để hàm liên tục tại hai!",
        "Tìm k để liên tục tại x = 2:  x < 2: x² + k  •  x ≥ 2: 3x − 1.",
    ),
    (
        "s08_piecewise_solve",
        "Rất dễ: ta chỉ cần ép giới hạn trái bằng giới hạn phải và bằng giá trị tại hai! Nhánh trái tiến về bốn cộng ca, nhánh phải bằng năm — giải ngay ra ca bằng một!",
        "lim⁻ = 2² + k = 4 + k  •  lim⁺ = f(2) = 5  ⇒  4 + k = 5  ⇒  k = 1 ✓",
    ),
    (
        "s09_elementary_rule",
        "Mẹo tiết kiệm thời gian: mọi hàm sơ cấp như đa thức, phân thức hữu tỉ, lượng giác, mũ hay lô-ga-rít đều tự động liên tục trên miền xác định của chúng — bạn chỉ cần kiểm tra các điểm ranh giới hoặc mẫu bằng không!",
        "Hàm sơ cấp luôn liên tục trên miền xác định ⇒ chỉ soi điểm ranh giới & mẫu = 0!",
    ),
    (
        "s10_summary",
        "Tóm lại: thuộc lòng ba điều kiện liên tục, phân biệt rõ ba kiểu gián đoạn lỗ hổng, bước nhảy, vô cực, và khi gặp hàm chia nhánh chỉ cần ép giới hạn trái bằng giới hạn phải bằng ép a!",
        "Ghi nhớ: lim⁻ = lim⁺ = f(a) • Lỗ hổng (vá được) • Nhảy & Vô cực (không vá được)!",
    ),
]
