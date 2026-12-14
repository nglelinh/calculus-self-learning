---
layout: post
title: introduction
order: 1
chapter: home
---

# Giải tích 1 và 2: Ngôn ngữ Toán học của Sự biến thiên và Tích lũy

Thước thẳng chỉ đo được đoạn thẳng; đại số sơ cấp chỉ xử lý được những đại lượng đứng yên hoặc biến đổi đều đặn. Thế nhưng tự nhiên, kỹ thuật và khoa học dữ liệu lại vận hành liên tục trong từng khoảnh khắc: quỹ đạo tàu vũ trụ bẻ cong dưới trường hấp dẫn biến thiên, dòng nhiệt khuếch tán qua vật rắn không đồng nhất, sóng âm thanh chồng chập từ hàng trăm tần số, hay hàng tỷ tham số của mạng nơ-ron trượt trên mặt mất mát nhiều chiều để tìm cực tiểu.

**Giải tích (Calculus)** ra đời để giải quyết trọn vẹn thách thức đó. Đây là ngôn ngữ toán học nghiên cứu **sự biến thiên cục bộ, tính liên tục, sự tích lũy toàn cục và phép xấp xỉ vô hạn** trong các hệ thống định lượng. Khởi nguồn từ hai bài toán hình học kinh điển là *kẻ tiếp tuyến của đường cong* và *tính diện tích miền cong*, khóa học này thống nhất toàn bộ chương trình Giải tích bậc đại học quanh **năm phần chính gắn kết chặt chẽ**:

- **Giới hạn:** xây dựng cơ sở logic chặt chẽ ($\varepsilon\text{--}\delta$, cận trên đúng $\sup$) để bước qua ranh giới từ hữu hạn sang vô hạn.
- **Đạo hàm:** phóng đại một đối tượng cong tại lân cận mỗi điểm để nắm bắt tốc độ biến thiên tức thời và xấp xỉ tuyến tính tốt nhất.
- **Tích phân:** cộng dồn vô hạn thành phần vô cùng bé để khôi phục đại lượng toàn cục (diện tích, thể tích, công cơ học, xác suất).
- **Chuỗi vô hạn:** phân tách và xấp xỉ những hàm số phức tạp bằng các viên gạch đơn giản với sai số kiểm soát được (đa thức Taylor, sóng điều hòa Fourier).
- **Giải tích nhiều biến và giải tích vector:** mở rộng đồng thời phép vi phân và tích phân lên không gian $\mathbb{R}^n$, mặt cong và trường vector (gradient, ma trận Jacobi, Hessian, thông lượng và độ xoáy).

<div class="content-box insight-box textbook-block" markdown="1">

**Tư tưởng hạt nhân xuyên suốt 16 chương.** Từ công thức Newton–Leibniz trên một đoạn thẳng ở Chương 04 đến các định lý Green, Stokes và Gauss trong không gian ba chiều ở Chương 15, toàn bộ môn Giải tích hội tụ về một nguyên lý đối ngẫu duy nhất:

$$\int_{\partial\Omega} \omega = \int_{\Omega} d\omega$$

Đó là **Công thức Stokes tổng quát** ([Bài 15_06]({{ site.baseurl }}/contents/vi/chapter15/15_06_Tong_ket_mot_cong_thuc_cho_moi_dinh_ly/)).

*Hiểu trực quan:* Khi ta chia một miền $\Omega$ thành vô số ô nhỏ rồi cộng dồn những biến thiên vi phân $d\omega$ bên trong miền, mọi thành phần ở vách ngăn chung giữa hai ô kề nhau đều ngược chiều và tự triệt tiêu lẫn nhau — kết quả cuối cùng chỉ còn phụ thuộc vào những gì diễn ra trên đường biên ngoài cùng $\partial\Omega$.

</div>

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_concept.svg" alt="Trực giác Giải tích từ đạo hàm cục bộ, tích phân Riemann đến định lý Stokes tổng quát" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Ba bước nhảy tư duy của Giải tích: (1) Đạo hàm thay đường cong quanh một điểm bằng tiếp tuyến cục bộ $dy = f\'(x_0)\,dx$; (2) Tích phân cộng dồn vô hạn dải nhỏ thành đại lượng toàn cục; (3) Định lý Stokes cho thấy các vòng biến thiên nội miền tự triệt tiêu ở cạnh chung, nối liền đạo hàm bên trong $\Omega$ với tích phân dọc biên $\partial\Omega$.
  </figcaption>
</figure>

## Bốn giai đoạn nhận thức của khóa học

Khóa học gồm **16 chương (86 bài giảng song ngữ Việt – Anh)**, bao trọn **Giải tích 1** (Chương 00–08, 48 bài) và **Giải tích 2** (Chương 09–15, 38 bài), được tổ chức theo bốn bước trưởng thành của tư duy giải tích:

1. **Giai đoạn I · Chương 00–03 — Từ đại lượng tĩnh đến sự biến thiên (21 bài):** Cấu trúc đầy đủ của hệ số thực $\mathbb{R}$, hàm số, giới hạn $\varepsilon\text{--}\delta$, tính liên tục, đạo hàm, các định lý giá trị trung bình và bài toán tối ưu một biến.
2. **Giai đoạn II · Chương 04–08 — Từ sự biến thiên đến tích lũy và biểu diễn (27 bài):** Tích phân Riemann, Định lý cơ bản của giải tích, tích phân suy rộng (tích phân Gauss, hàm Gamma), chuỗi số, khai triển Taylor và nhập môn chuỗi Fourier.
3. **Giai đoạn III · Chương 09–12 — Từ một chiều lên không gian nhiều chiều (19 bài):** Hình học $\mathbb{R}^3$, mặt bậc hai, đạo hàm riêng, khả vi toàn phần, gradient, ma trận Jacobi, quy tắc chuỗi mạng tính toán, ma trận Hessian, nhân tử Lagrange và bình phương tối thiểu.
4. **Giai đoạn IV · Chương 13–15 — Từ cấu trúc cục bộ đến định lý tích phân toàn cục (19 bài):** Tích phân kép, tích phân bội ba, định thức Jacobian khi đổi biến, tích phân đường, tích phân mặt, toán tử $\nabla, \operatorname{div}, \operatorname{curl}$ và bộ ba định lý Green – Stokes – Gauss.

## Phương pháp sư phạm: Trực giác đi trước, chứng minh khóa chặt

Thay vì ép người học ghi nhớ bảng công thức tính nhanh hoặc ném ngay vào ký hiệu hình thức khô cứng, mỗi bài giảng đi theo **quy trình sư phạm thống nhất** kết hợp trực quan tương tác với lập luận toán học nghiêm ngặt:

- **Bài toán mở đầu giàu động lực:** Khởi phát từ một nghịch lý hình học, cơ học, mạch điện, kinh tế hoặc học máy trước khi định nghĩa khái niệm.
- **Trực quan hóa động trực tiếp trên trình duyệt:** Tích hợp **82 Minh hoạ tương tác** (kéo dải $\varepsilon\text{--}\delta$, tăng số lát cắt Riemann, xoay mặt yên ngựa 3D, thả hạt trôi trong trường vector) cùng hệ thống **video ngắn Manim** minh họa chuyển động hình học.
- **Định nghĩa, Định lý và Chứng minh đầy đủ:** Trình bày rõ ràng nền tảng giải tích thực ($\sup/\inf$, Định lý giá trị trung gian, Weierstrass, Rolle – Lagrange – Cauchy, hội tụ đều, định thức Jacobian, điều kiện cực trị bậc hai).
- **Ví dụ tính tay & Bài tập 5 bậc có lời giải:** Mọi ví dụ đều được kiểm chứng số liệu từng bước; bài tập phân tầng từ *Tính toán cơ bản*, *Hiểu bản chất*, *Chứng minh*, *Tư duy phản biện* đến *Ứng dụng hiện đại*.

## Điều kiện đầu vào và lộ trình học cá nhân hóa

**Kiến thức cần có trước:** Đại số và lượng giác trung học phổ thông (bất phương trình, hàm mũ – logarit, lượng giác — được hệ thống lại trọn vẹn tại [Chương 00]({{ site.baseurl }}/contents/vi/chapter00/)). Từ Chương 09 có dùng vector, ma trận và định thức ở mức cơ sở và đều được nhắc lại tại chỗ để bạn tự học độc lập.

| Đối tượng người học | Lộ trình đề xuất | Trọng tâm chính cần nắm vững |
|---|---|---|
| **Sinh viên Kỹ thuật, CNTT & Khoa học tự nhiên** | Học tuần tự **Giải tích 1** (Chương 00–08) $\rightarrow$ **Giải tích 2** (Chương 09–15) | Giới hạn, vi tích phân một và nhiều biến, khai triển Taylor, đổi biến tích phân bội và giải tích vector |
| **Người làm AI, Học máy & Tối ưu hóa** | Chương 02–03 $\rightarrow$ Chương 08 $\rightarrow$ Chương 10–12 $\rightarrow$ Bài `05_06`, `13_06` | Xấp xỉ Taylor bậc hai, gradient, Jacobi/Hessian, [Lan truyền ngược]({{ site.baseurl }}/contents/vi/chapter11/11_05_Lan_truyen_nguoc_la_quy_tac_chuoi/), [Nhân tử Lagrange]({{ site.baseurl }}/contents/vi/chapter12/12_03_Cuc_tri_co_dieu_kien_nhan_tu_Lagrange/), [Bình phương tối thiểu]({{ site.baseurl }}/contents/vi/chapter12/12_04_Binh_phuong_toi_thieu_va_hoi_quy_tuyen_tinh/) |
| **Người rèn tư duy Toán lý thuyết & Chứng minh** | Đi sâu Chương 00–02 $\rightarrow$ Chương 04, 07–08 $\rightarrow$ Chương 15 | [Ngôn ngữ chứng minh]({{ site.baseurl }}/contents/vi/chapter00/00_04_Ngon_ngu_chung_minh_trong_giai_tich/), [Định nghĩa $\varepsilon\text{--}\delta$]({{ site.baseurl }}/contents/vi/chapter01/01_02_Dinh_nghia_epsilon_delta/), tính đầy đủ của $\mathbb{R}$, hội tụ đều và [Công thức Stokes tổng quát]({{ site.baseurl }}/contents/vi/chapter15/15_06_Tong_ket_mot_cong_thuc_cho_moi_dinh_ly/) |

## Vị trí trên Bản đồ Toán học và Kết nối Liên ngành

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_math_map.svg" alt="Bản đồ nhận thức Giải tích 1-2 và giao lộ sang các ngành toán học khác" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Giải tích đóng vai trò giao lộ trung tâm nối toán học sơ cấp với các khóa Toán cao cấp kế tiếp (màu xanh lục) và mở cánh cửa vào các chuyên ngành Toán hiện đại (màu tím viền đứt).
  </figcaption>
</figure>

### Mở rộng sang các ngành Toán học hiện đại
- **Giải tích thực và Lý thuyết độ đo (*Measure Theory & Lebesgue Integration*):** Khi tích phân Riemann gặp giới hạn trước các hàm gián đoạn phức tạp và phép đổi chỗ giới hạn – tích phân, tư duy "chia nhỏ trục hoành" của Chương 04 được nâng cấp thành "chia nhỏ trục tung" của độ đo và tích phân Lebesgue — nền tảng tiên đề của xác suất hiện đại.
- **Giải tích hàm (*Functional Analysis*):** Đưa các khái niệm khoảng cách, tính hội tụ, tính liên tục và đạo hàm từ không gian hữu hạn chiều $\mathbb{R}^n$ lên không gian vô hạn chiều của các hàm số (không gian Banach, không gian Hilbert, đạo hàm Fréchet).
- **Phép tính biến phân (*Calculus of Variations*):** Mở rộng bài toán tìm điểm dừng $f\'(x) = 0$ ở Chương 03 và Chương 12 thành bài toán tìm *đường cong hoặc bề mặt tối ưu* làm cực tiểu một phiếm hàm tích phân (phương trình Euler–Lagrange trong cơ học giải tích và đường trắc địa).
- **Đối đồng điều de Rham (*de Rham Cohomology*):** Từ tính chất triệt tiêu hai lần vi phân ($\operatorname{curl}(\nabla f) = \mathbf{0}$, $\operatorname{div}(\operatorname{curl}\mathbf{F}) = 0$, hay tổng quát $d(d\omega) = 0$) kết hợp Công thức Stokes ở Chương 15, giải tích vi phân trở thành công cụ đại số phát hiện số "lỗ hổng" tô-pô của một đa tạp.

### Liên thông trực tiếp trong hệ sinh thái khóa học
- **[Đại số tuyến tính](https://nglelinh.github.io/linear-algebra-self-learning/):** Cộng hưởng trực tiếp từ Chương 09–13 qua không gian vector, ánh xạ tuyến tính, ma trận Jacobi/Hessian, dạng toàn phương xác định dấu cực trị và ý nghĩa hình học của định thức như hệ số co giãn thể tích.
- **[Phương trình vi phân](https://nglelinh.github.io/differential-equation-self-learning/) & [Giải tích phức](https://nglelinh.github.io/complex-analysis-self-learning/):** Mở rộng kỹ thuật tích phân suy rộng, chuỗi lũy thừa, chuỗi Fourier và toán tử $\nabla, \Delta$ sang bài toán tiến hóa theo thời gian – không gian và hàm chỉnh hình trên mặt phẳng phức $\mathbb{C}$.
- **[Tô-pô học](https://nglelinh.github.io/topology-self-learning/) & [Hình học vi phân](https://nglelinh.github.io/differential-geometry-self-learning/):** Khái quát hóa định nghĩa $\varepsilon\text{--}\delta$ và tính compact trên $\mathbb{R}^n$ lên không gian tô-pô tổng quát, đồng thời đưa phép tính vi tích phân của Chương 14–15 lên các bề mặt cong và đa tạp Riemann.
- **[Tối ưu hóa](https://nglelinh.github.io/optimization-for-data-science-self-learning/), [Xác suất & Thống kê](https://nglelinh.github.io/probability-and-statistics-self-learning/) & [Thống kê Bayes](https://nglelinh.github.io/bayesian-statistics-self-learning/):** Sử dụng trực tiếp tích phân Gauss nhiều chiều, đổi biến mật độ xác suất bằng Jacobian, điều kiện nhân tử Lagrange/KKT và các thuật toán hạ gradient bậc nhất – bậc hai.

---

*English Overview: **Calculus I & II Self-Learning** is a rigorous yet visually intuitive bilingual course spanning **16 chapters (86 lessons in both Vietnamese and English)**, enriched with **82 interactive browser illustrations** and **Manim animations**. Starting from completeness of $\mathbb{R}$ and $\varepsilon\text{--}\delta$ limits, it progresses through single-variable derivatives, Riemann integration, infinite series, multivariable optimization, and vector calculus, culminating in the generalized Stokes theorem $\int_{\partial\Omega}\omega = \int_\Omega d\omega$. Switch to English on any lesson via the top language toggle, beginning at [Chapter 00 (EN)]({{ site.baseurl }}/contents/en/chapter00/).*
