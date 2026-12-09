---
layout: post
title: introduction
order: 1
chapter: home
---

# Giải tích 1 và 2: Ngôn ngữ Toán học của Sự biến thiên

Thước kẻ chỉ đo được đoạn thẳng; đại số sơ cấp chỉ giải được những đại lượng đứng yên. Nhưng tự nhiên và kỹ thuật lại vận hành trong trạng thái chuyển động liên tục: một hành tinh đổi hướng theo từng khoảnh khắc trên quỹ đạo, dòng nhiệt khuếch tán qua tấm kim loại, tín hiệu điện biến thiên theo tần số, hay hàng tỷ trọng số của một mạng nơ-ron liên tục dịch chuyển trên mặt mất mát để tìm cực tiểu.

**Giải tích (Calculus)** ra đời để trả lời đúng hai câu hỏi tưởng như tách rời nhau khi đối diện với thế giới liên tục ấy:

1. **Bài toán tiếp tuyến (Phép tính vi phân):** Biết quy luật chuyển động, làm sao xác định tốc độ tức thời tại *một khoảnh khắc* có độ dài bằng không? Khi phóng đại đủ lớn một đường cong trơn hay một mặt cong nhiều chiều, hình dạng cong phức tạp đó trông giống đường thẳng hay mặt phẳng nào?
2. **Bài toán diện tích (Phép tính tích phân):** Làm sao cộng gộp *vô hạn* các mảnh nhỏ vô cùng bé để đo được quãng đường, thể tích, công cơ học, thông lượng trường lực, hay xác suất tích lũy trên một miền liên tục?

<div class="content-box insight-box textbook-block" markdown="1">

**Mạch thống nhất xuyên suốt 16 chương.** Từ Chương 04 đến Chương 15, toàn bộ khóa học dẫn tới một nguyên lý đối ngẫu duy nhất nối liền phép lấy đạo hàm với phép lấy tích phân:

$$\int_{\partial\Omega} \omega = \int_{\Omega} d\omega$$

Đó là **Công thức Stokes tổng quát** ([Bài 15_06]({{ site.baseurl }}/contents/vi/chapter15/15_06_Tong_ket_mot_cong_thuc_cho_moi_dinh_ly/)). Công thức Newton–Leibniz trên đoạn thẳng, Định lý cơ bản cho tích phân đường, Định lý Green trên mặt phẳng, Định lý Stokes trên mặt cong và Định lý Gauss trong không gian ba chiều đều là năm biểu hiện khác nhau của cùng một định lý: *tích phân của một đại lượng "vi phân" bên trong miền $\Omega$ luôn bằng tổng đóng góp trên biên $\partial\Omega$ của miền đó*.

</div>

## Phương pháp giảng dạy: Từ trực giác đến chứng minh chặt chẽ

Khóa học gồm **16 chương (86 bài giảng song ngữ Việt – Anh)**, chia thành **Giải tích 1** (Chương 00–08, 48 bài) và **Giải tích 2** (Chương 09–15, 38 bài), được biên soạn cho sinh viên đại học khối kỹ thuật, công nghệ thông tin, khoa học dữ liệu và người tự học muốn nắm vững cả *bản chất hình học* lẫn *tư duy chứng minh*.

Khác với cách học chỉ thuộc công thức tính nhanh hay ngược lại chỉ sa vào ký hiệu trừu tượng ngay từ trang đầu, mỗi bài học được thiết kế theo **quy trình sư phạm 8 bước**:

- **Mục tiêu học tập & Bài toán mở đầu:** Xuất phát từ một tình huống vật lý, hình học, kinh tế hoặc học máy cụ thể trước khi phát biểu hình thức.
- **Trực giác và Khám phá:** Khai thác **82 Minh hoạ tương tác** (chạy trực tiếp trên trình duyệt để thay đổi tham số, kéo điểm $\varepsilon\text{--}\delta$, xoay mặt 3D, quan sát trường vector) và **38 video ngắn Manim** trực quan hóa chuyển động.
- **Định nghĩa, Định lý và Chứng minh chặt chẽ:** Không né tránh nền tảng giải tích thực ($\varepsilon\text{--}\delta$, cận trên đúng $\sup$, các định lý giá trị trung bình, bán kính hội tụ, điều kiện khả vi toàn phần, định thức Jacobian, nhân tử Lagrange).
- **Ví dụ tính tay & Ứng dụng hiện đại:** Từng bước tính toán có kiểm tra số liệu, gắn kết tới phương trình vi phân, xác suất liên tục, bình phương tối thiểu, thuật toán Newton, gradient descent và lan truyền ngược (*backpropagation*).
- **Hệ thống bài tập 5 bậc:** Phân tầng từ *(1) Tính toán cơ bản*, *(2) Hiểu khái niệm*, *(3) Phân tích và Chứng minh*, *(4) So sánh và Tư duy phản biện* (kèm lời giải chi tiết) đến *(5) Khám phá mở rộng*.

## Điều kiện đầu vào và cách chọn lộ trình học

**Kiến thức cần biết trước:** Đại số và lượng giác trung học phổ thông, bất phương trình, logarit và đồ thị các hàm cơ bản (được hệ thống lại ở Chương 00). Từ Chương 09 trở đi có sử dụng vector, ma trận và định thức; Chương 09 nhắc lại phần tối thiểu để bạn học độc lập, đồng thời liên kết trực tiếp sang khóa *Đại số tuyến tính*.

Tùy mục tiêu học tập, bạn có thể chọn một trong ba lộ trình:

| Đối tượng | Lộ trình đề xuất | Trọng tâm cần nắm |
|---|---|---|
| **Sinh viên kỹ thuật & CNTT** | Học tuần tự **Giải tích 1** (Chương 00–08) $\rightarrow$ **Giải tích 2** (Chương 09–15) | Làm chủ công cụ vi tích phân, chuỗi Taylor, đạo hàm riêng, tích phân bội và giải tích vector |
| **Người làm AI, Tối ưu & Khoa học dữ liệu** | Chương 02–03 $\rightarrow$ Chương 08 $\rightarrow$ Chương 10–12 $\rightarrow$ Bài `13_06` | Xấp xỉ Taylor bậc hai, gradient, ma trận Jacobi/Hessian, [Lan truyền ngược]({{ site.baseurl }}/contents/vi/chapter11/11_05_Lan_truyen_nguoc_la_quy_tac_chuoi/), [Nhân tử Lagrange]({{ site.baseurl }}/contents/vi/chapter12/12_03_Cuc_tri_co_dieu_kien_nhan_tu_Lagrange/), [Bình phương tối thiểu]({{ site.baseurl }}/contents/vi/chapter12/12_04_Binh_phuong_toi_thieu_va_hoi_quy_tuyen_tinh/) |
| **Người rèn tư duy chứng minh toán học** | Chú trọng Chương 00–02, Chương 07–08 và Chương 15 | [Ngôn ngữ chứng minh]({{ site.baseurl }}/contents/vi/chapter00/00_04_Ngon_ngu_chung_minh_trong_giai_tich/), [Định nghĩa $\varepsilon\text{--}\delta$]({{ site.baseurl }}/contents/vi/chapter01/01_02_Dinh_nghia_epsilon_delta/), Định lý giá trị trung gian & Weierstrass, hội tụ đều, [Tổng kết Stokes]({{ site.baseurl }}/contents/vi/chapter15/15_06_Tong_ket_mot_cong_thuc_cho_moi_dinh_ly/) |

## Kết nối trong hệ sinh thái khóa học

Giải tích là trục xương sống nối trực tiếp tới các môn học kế tiếp:
- **Đại số tuyến tính (`linear-algebra-self-learning`):** Cộng hưởng mạnh từ Chương 09 đến 13 qua khái niệm không gian vector, biến đổi tuyến tính, ma trận Jacobi/Hessian, trị riêng và định thức như hệ số co giãn thể tích.
- **Phương trình vi phân (`differential-equation-self-learning`):** Dùng kỹ thuật tích phân và tích phân suy rộng (Chương 04–05) cho biến đổi Laplace, chuỗi lũy thừa và chuỗi Fourier (Chương 07–08) cho nghiệm chuỗi, cùng các toán tử $\nabla$, $\operatorname{div}$, $\operatorname{curl}$ (Chương 14–15) cho phương trình truyền nhiệt, sóng và Laplace.
- **Xác suất, Thống kê & Học sâu (`probability-and-statistics`, `bayesian-statistics`, `deep-learning`):** Dùng tích phân suy rộng, tích phân Gauss nhiều chiều (Chương 05, 13), định thức Jacobian khi đổi biến phân phối xác suất, và tối ưu bằng gradient bậc nhất – bậc hai (Chương 11–12).
