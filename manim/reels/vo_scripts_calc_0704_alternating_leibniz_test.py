"""Lời dẫn tiếng Việt (audio-first) cho reel calc_0704_alternating_leibniz_test.py:
Chuỗi đan dấu — tiêu chuẩn Leibniz, chặn sai số |R_N| ≤ b_{N+1}, hội tụ tuyệt đối vs bán hội tụ.

Mỗi phần tử: (seg_id, tts_text, vtt_text)
"""

SEGMENTS = [
    (
        "s01_hook",
        "Chuỗi điều hòa một cộng một phần hai cộng một phần ba phân kỳ ra vô cực! Nhưng chỉ cần đổi dấu cộng trừ xen kẽ thôi, chuỗi bỗng hội tụ gọn gàng về lốc hai! Điều kỳ diệu này đến từ tiêu chuẩn Leibniz.",
        "1 + 1/2 + 1/3 + ... = +∞  nhưng  1 − 1/2 + 1/3 − 1/4 + ... = ln 2!",
    ),
    (
        "s02_leibniz_cond",
        "Xét chuỗi đan dấu tổng âm một mũ en nờ trừ một nhân bê en nờ, với bê en nờ dương. Tiêu chuẩn Leibniz chỉ cần đúng hai điều kiện: dãy bê en nờ giảm dần, và tiến về không khi en nờ ra vô cực.",
        "Tiêu chuẩn Leibniz: bₙ > 0, (1) bₙ₊₁ ≤ bₙ (giảm), (2) lim bₙ = 0 ⇒ HỘI TỤ!",
    ),
    (
        "s03_zigzag_geom",
        "Hãy tưởng tượng con lắc lùi tiến trên trục số: bước một tiến một, bước hai lùi nửa, bước ba tiến một phần ba. Vì mỗi bước sau đều ngắn hơn bước trước, tổng riêng bị nhốt kẹt trong chiếc hộp ngày càng thu nhỏ về một điểm duy nhất!",
        "Tổng riêng Sₙ dao động qua lại với biên độ giảm dần → hội tụ về giới hạn S!",
    ),
    (
        "s04_error_bound",
        "Tuyệt vời hơn nữa: nếu bạn dừng lại ở tổng riêng ét en nờ, thì sai số tuyệt đối so với tổng thật không bao giờ vượt quá ngay số hạng đầu tiên bạn vừa bỏ lại là bê en nờ cộng một!",
        "Chặn sai số siêu gọn:  |S − Sₙ|  ≤  bₙ₊₁  (số hạng bỏ lại đầu tiên!).",
    ),
    (
        "s05_error_ex",
        "Thử áp dụng cho chuỗi điều hòa đan dấu: muốn sai số nhỏ hơn một phần trăm, ta chỉ cần một chia en nờ cộng một nhỏ hơn không phẩy không một — tức cộng tới chín mươi chín số hạng là bảo đảm chắc chắn!",
        "Muốn |Rₙ| < 0.01 cho Σ (−1)ⁿ⁻¹/n:  1/(n+1) < 0.01  ⇒  n ≥ 99!",
    ),
    (
        "s06_abs_vs_cond",
        "Giờ là phân biệt cực kỳ quan trọng: nếu tổng trị tuyệt đối các số hạng vẫn hội tụ, ta gọi là hội tụ tuyệt đối. Ngược lại, chuỗi gốc hội tụ nhưng tổng trị tuyệt đối phân kỳ thì gọi là bán hội tụ!",
        "Hội tụ tuyệt đối: Σ|aₙ| hội tụ  •  Bán hội tụ: Σaₙ hội tụ nhưng Σ|aₙ| phân kỳ.",
    ),
    (
        "s07_two_examples",
        "So hai ví dụ kinh điển: chuỗi âm một mũ en nờ chia en nờ bình hội tụ tuyệt đối vì chuỗi pê bằng hai hội tụ. Còn chuỗi âm một mũ en nờ chia en nờ chỉ bán hội tụ vì chuỗi điều hòa phân kỳ!",
        "Σ (−1)ⁿ/n² : HỘI TỤ TUYỆT ĐỐI  •  Σ (−1)ⁿ/n : BÁN HỘI TỤ!",
    ),
    (
        "s08_leibniz_trap",
        "Cẩn thận hai bẫy dễ mất điểm: một là quên kiểm tra tính giảm của bê en nờ; hai là thấy tiêu chuẩn Leibniz không thỏa rồi vội kết luận phân kỳ! Chỉ khi lim bê en nờ khác không mới chắc chắn phân kỳ!",
        "BẪY: Leibniz không thỏa ≠ phân kỳ! Chỉ chắc phân kỳ khi lim bₙ ≠ 0!",
    ),
    (
        "s09_workflow",
        "Quy trình chuẩn khi gặp chuỗi đan dấu: bước một kiểm tra lim bê en nờ; bước hai xét chuỗi trị tuyệt đối trước để xem có hội tụ tuyệt đối không; nếu phân kỳ mới dùng Leibniz để chốt bán hội tụ!",
        "3 bước: (1) lim bₙ = 0? → (2) Xét Σ|aₙ| trước → (3) Dùng Leibniz chốt bán hội tụ.",
    ),
    (
        "s10_summary",
        "Tóm lại: chuỗi đan dấu có hai món quà lớn là tiêu chuẩn Leibniz cực nhanh và công thức chặn sai số bằng đúng số hạng kế tiếp. Nhớ luôn phân biệt rạch ròi hội tụ tuyệt đối với bán hội tụ!",
        "Ghi nhớ: Leibniz (giảm + lim 0) • Sai số ≤ bₙ₊₁ • Xét Σ|aₙ| trước!",
    ),
]
