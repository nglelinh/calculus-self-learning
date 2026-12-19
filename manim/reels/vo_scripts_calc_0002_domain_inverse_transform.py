"""Vietnamese voiceover script for calc-0002-domain-inverse-transform.
No chapter/lesson numbers. Natural pedagogical Vietnamese for VieNeu-TTS (Hải Đăng).
"""

SEGMENTS = [
    (
        "s01_hook",
        "Tại sao dịch đồ thị sang phải ba đơn vị lại phải thay x bằng x trừ ba chứ không phải x cộng ba? Và làm sao nhận biết ngay lập tức một hàm số có hàm ngược hay không chỉ bằng một đường kẻ ngang?",
        "Giải mã mẹo biến đổi đồ thị, hàm hợp & hàm ngược trong 3 phút!",
    ),
    (
        "s02_domain_range",
        "Trước khi bấm đạo hàm hay vẽ đồ thị, hãy luôn kiểm tra miền xác định! Ba điều kiện cấm kỵ phổ biến nhất trên tập số thực là: mẫu số khác không, biểu thức dưới căn bậc chẵn không âm, và ruột hàm logarit dương ngặt!",
        "3 rào chắn miền xác định: mẫu ≠ 0 • √(g ≥ 0) • ln(h > 0).",
    ),
    (
        "s03_vertical_test",
        "Để một đường cong thực sự là đồ thị của hàm số y bằng f của x, mọi đường thẳng đứng chỉ được phép cắt đường cong tại tối đa một điểm. Mỗi đầu vào x chỉ có duy nhất một đầu ra y!",
        "Kiểm tra đường thẳng đứng: mỗi x có đúng một giá trị y duy nhất.",
    ),
    (
        "s04_composition",
        "Hàm hợp f tròn g giống như một dây chuyền hai bước: lấy x đưa vào máy g trước để ra g x, rồi mới đẩy kết quả đó vào máy f. Lưu ý thứ tự cực kỳ quan trọng: f hợp g nói chung khác hẳn g hợp f!",
        "Hàm hợp: (f ∘ g)(x) = f(g(x)) — nói chung f ∘ g ≠ g ∘ f!",
    ),
    (
        "s05_inverse_horiz",
        "Hàm số có hàm ngược khi và chỉ khi nó đơn ánh — tức là không bao giờ cho cùng một đầu ra với hai đầu vào khác nhau. Trên đồ thị, dùng bài kiểm tra đường ngang: mọi đường ngang cắt đồ thị tối đa một điểm!",
        "Kiểm tra đường ngang: cắt ≤ 1 điểm ⇔ hàm đơn ánh ⇔ có hàm ngược f⁻¹!",
    ),
    (
        "s06_inverse_mirror",
        "Đồ thị của hàm ngược f mũ trừ một chính là ảnh phản chiếu của đồ thị f qua đường phân giác y bằng x! Ví dụ e mũ x và ln x đối xứng hoàn hảo qua đường thẳng này — đổi vai trò giữa đầu vào và đầu ra!",
        "Đồ thị f⁻¹ đối xứng với đồ thị f qua đường thẳng y = x.",
    ),
    (
        "s07_shift_inside",
        "Giờ là câu hỏi gây lú nhất: tại sao f của x trừ c lại dịch sang PHẢI c đơn vị? Bởi vì để f nhận lại đúng giá trị cũ như lúc x bằng không, ta buộc phải thay x bằng c! Quy tắc vàng: bên trong luôn ngược trực giác!",
        "Dịch ngang: f(x − c) dịch PHẢI c • f(x + c) dịch TRÁI c (ngược dấu!).",
    ),
    (
        "s08_shift_outside",
        "Còn mọi phép biến đổi nằm bên ngoài hàm f thì hoàn toàn thuận theo trực giác: cộng d thì nâng đồ thị lên trên d đơn vị, nhân a lớn hơn một thì kéo giãn thẳng đứng gấp a lần, nhân dấu trừ thì lật ngược qua trục hoành!",
        "Dịch dọc: a·f(x) + d — kéo giãn theo |a|, nâng lên d, âm thì lật qua Ox!",
    ),
    (
        "s09_order_transform",
        "Khi gặp dạng tổng hợp y bằng a nhân f của b x cộng c cộng d, hãy đọc theo đúng thứ tự: dịch ngang trước, co giãn ngang theo một chia b, rồi mới co giãn dọc theo a và dịch dọc lên d!",
        "y = a·f(bx + c) + d: dịch ngang → co giãn ngang (1/|b|) → dọc (a, +d).",
    ),
    (
        "s10_summary",
        "Tóm gọn lại: kiểm tra ba rào chắn miền xác định; đường đứng kiểm hàm số, đường ngang kiểm hàm ngược; đồ thị hàm ngược đối xứng qua y bằng x; và phép biến đổi trong ruột f luôn ngược dấu trực giác!",
        "Miền XĐ (mẫu/căn/ln) • Đứng (hàm) / Ngang (ngược) • Trong ngược, ngoài thuận!",
    ),
]
