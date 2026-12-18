"""Vietnamese voiceover script for calc-0303-asymptotes-checklist.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Đừng vẽ đồ thị bằng cách chấm vài điểm rời rạc rồi nối bừa! Chỉ cần sót một tiệm cận đứng hay một tiệm cận xiên, toàn bộ dáng đồ thị sẽ sai lệch hoàn toàn.",
        "Đừng chấm điểm rời rạc để vẽ đồ thị — sót một tiệm cận là sai toàn bộ dáng đường cong.",
    ),
    (
        "s02_domain_sym",
        "Bước một luôn là tập xác định và đối xứng. Nếu f của trừ x bằng f x, đồ thị đối xứng qua trục tung; bằng trừ f x thì đối xứng qua gốc tọa độ, giúp giảm ngay một nửa công tính toán.",
        "Bước 1: Tập xác định & đối xứng chẵn (trục Oy) hoặc lẻ (gốc O).",
    ),
    (
        "s03_vert_asym",
        "Bước hai là săn tiệm cận đứng tại các điểm mẫu bằng không. Nhưng coi chừng bẫy không chia không: nếu tử cũng bằng không và triệt tiêu được nhân tử, đó chỉ là một lỗ hổng chứ không phải tiệm cận đứng!",
        "Bước 2: Tiệm cận đứng khi mẫu = 0, tử ≠ 0; dạng 0/0 triệt tiêu được chỉ là lỗ hổng.",
    ),
    (
        "s04_horiz_slant",
        "Bước ba là hành vi ở vô cùng. Nếu giới hạn khi x tiến ra vô cùng bằng hằng số L, ta có tiệm cận ngang y bằng L. Còn với hàm hữu tỷ bậc tử hơn bậc mẫu đúng một bậc, chia đa thức sẽ cho ngay tiệm cận xiên y bằng a x cộng b.",
        "Bước 3: Giới hạn hữu hạn → tiệm cận ngang; bậc tử = bậc mẫu + 1 → chia đa thức ra tiệm cận xiên.",
    ),
    (
        "s05_four_shapes",
        "Bước bốn là ghép dấu đạo hàm cấp một và cấp hai. Chỉ có đúng bốn dáng cung cong cơ bản: tăng lồi, tăng lõm, giảm lồi và giảm lõm. Biết dấu f phẩy và f hai phẩy trên từng khoảng là dáng đường cong hiện ra ngay lập tức.",
        "Bước 4: Ghép dấu f' và f'' → 4 dáng cung cơ bản (tăng/giảm × lồi/lõm).",
    ),
    (
        "s06_example_setup",
        "Hãy thử ngay hàm f x bằng x bình cộng một chia x trừ một. Tập xác định bỏ x bằng một. Chia đa thức ta viết gọn thành x cộng một cộng hai chia x trừ một: lộ ngay tiệm cận đứng x bằng một và tiệm cận xiên y bằng x cộng một!",
        "Ví dụ: f(x) = (x² + 1)/(x − 1) = x + 1 + 2/(x − 1) → TCĐ x = 1, TCX y = x + 1.",
    ),
    (
        "s07_example_deriv",
        "Tính đạo hàm từ dạng đã chia cực kỳ nhanh: f phẩy bằng một trừ hai chia x trừ một bình phương. Cho f phẩy bằng không ta được hai điểm dừng x bằng một trừ căn hai và một cộng căn hai.",
        "f'(x) = 1 − 2/(x − 1)² = 0 tại x = 1 − √2 và x = 1 + √2.",
    ),
    (
        "s08_example_concav",
        "Đạo hàm cấp hai f hai phẩy bằng bốn chia x trừ một lập phương. Với x nhỏ hơn một, f hai phẩy âm nên đồ thị lõm và đạt cực đại tại một trừ căn hai; với x lớn hơn một, f hai phẩy dương nên đồ thị lồi và đạt cực tiểu tại một cộng căn hai.",
        "f''(x) = 4/(x − 1)³: lõm khi x < 1 (CĐ tại 1 − √2), lồi khi x > 1 (CT tại 1 + √2).",
    ),
    (
        "s09_traps",
        "Nhớ tránh hai cái bẫy kinh điển. Thứ nhất, hàm chứa căn bậc hai như x chia căn x bình cộng một có tới hai tiệm cận ngang khác nhau ở cộng và trừ vô cùng. Thứ hai, đồ thị hoàn toàn có thể cắt tiệm cận ngang hoặc tiệm cận xiên ở vùng hữu hạn!",
        "2 bẫy kinh điển: hai tiệm cận ngang khác nhau ở ±∞, và đồ thị có thể cắt TCN/TCX!",
    ),
    (
        "s10_summary",
        "Tóm lại: kiểm tra tập xác định, săn tiệm cận đứng, ngang và xiên, ghép dấu f phẩy với f hai phẩy thành bảng biến thiên hoàn chỉnh. Làm đúng khung sáu bước này, bạn sẽ phác họa chính xác mọi đồ thị hàm số!",
        "Khung chuẩn: Tập xác định → 3 loại tiệm cận → Bảng dấu f' & f'' → Phác họa đồ thị.",
    ),
]
