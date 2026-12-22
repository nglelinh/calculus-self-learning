---
layout: post
title: "Đề thi Giải tích 2 HK1 2026–2027 (đề chép lại) — Trường Đại học Sài Gòn"
chapter: "16"
order: 9
lang: vi
categories:
- chapter16
---

<style>
.exam-compact { font-size: 0.97em; }
.exam-compact h2 { margin: 1.1em 0 0.4em; font-size: 1.25em; }
.exam-compact p, .exam-compact ul { margin: 0.3em 0; }
.exam-gallery { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin: 6px 0; }
.exam-gallery.exam-gallery-single { grid-template-columns: minmax(0, 620px); justify-content: center; }
.exam-gallery figure { margin: 0; text-align: center; }
.exam-gallery img { width: 100%; height: auto; border: 1px solid #d0d7de; border-radius: 4px; display: block; }
.exam-gallery figcaption { font-size: 0.85em; color: #57606a; margin-top: 2px; }
.exam-compact table { font-size: 0.92em; margin: 6px 0; }
.exam-compact th, .exam-compact td { padding: 2px 8px; }
.exam-compact details { border: 1px solid #d0d7de; border-radius: 6px; padding: 4px 10px; margin: 6px 0; }
.exam-compact details[open] { background: #fafbfc; }
.exam-compact summary { cursor: pointer; font-weight: 600; padding: 2px 0; }
.exam-compact summary .exam-refs { font-weight: 400; font-size: 0.9em; color: #57606a; }
.exam-compact details > ul { padding-left: 1.2em; }
.exam-compact details li { margin: 0.35em 0; }
.exam-compact details li > ul { margin: 0.1em 0; }
@media (max-width: 560px) { .exam-gallery { grid-template-columns: 1fr; } }
</style>

<div class="exam-compact" markdown="1">

<p class="exam-note"><small>Ngôn ngữ: <strong>Tiếng Việt</strong> · <a href="{{ '/contents/en/chapter16/09_SGU_Giai_Tich_2_HK1_2026_2027_De_chep_lai/' | relative_url }}">English</a></small></p>

Trường Đại học Sài Gòn · Giải tích 2 · Học kỳ 1, năm học 2026–2027 · đề được chép lại · 7 câu tự luận (10 điểm). Đề bài nằm trong ảnh gốc bên dưới. Đề này khác với <a href="{{ '/contents/vi/chapter16/06_SGU_Giai_Tich_2_HK1_2026_2027/' | relative_url }}">đề kết thúc học phần Giải tích 2 (864006), HK1 2026–2027</a>.

## 1. Đề thi gốc

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/sgu-giai-tich-2-hk1-2026-2027-chep-lai.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/sgu-giai-tich-2-hk1-2026-2027-chep-lai.jpg" alt="Đề thi Giải tích 2 HK1 2026–2027 (đề chép lại), Trường Đại học Sài Gòn" loading="lazy" width="1437" height="2048"></a><figcaption>Giải tích 2 · HK1 2026–2027 · đề chép lại</figcaption></figure>
</div>

<p class="exam-note"><small>Bấm vào ảnh để xem kích thước đầy đủ.</small></p>

## 2. Bảng đáp án và bài học tham chiếu

| Câu | Đáp án | Chủ đề | Bài học tham chiếu |
|---:|:---|---|---|
| [Câu 1](#g1-2) | Liên tục tại $$A(0,0)$$ | Liên tục của hàm hai biến | [10-02]({{ '/contents/vi/chapter10/10_02_Gioi_han_va_lien_tuc_cua_ham_nhieu_bien/' | relative_url }}) |
| [Câu 2](#g1-2) | Cực đại có điều kiện $$15$$ tại $$(1,-2)$$; cực tiểu có điều kiện $$-5$$ tại $$(-1,2)$$ | Cực trị có điều kiện, nhân tử Lagrange | [12-03]({{ '/contents/vi/chapter12/12_03_Cuc_tri_co_dieu_kien_nhan_tu_Lagrange/' | relative_url }}) |
| [Câu 3](#g3-4) | $$24$$ | Tích phân ba trên hình hộp | [13-04]({{ '/contents/vi/chapter13/13_04_Tich_phan_ba/' | relative_url }}) |
| [Câu 4](#g3-4) | $$\dfrac{1}{6}$$ | Tích phân kép trên miền tổng quát | [13-02]({{ '/contents/vi/chapter13/13_02_Tich_phan_kep_tren_mien_tong_quat/' | relative_url }}), [13-01]({{ '/contents/vi/chapter13/13_01_Tich_phan_kep_tren_hinh_chu_nhat_va_dinh_ly_Fubini/' | relative_url }}) |
| [Câu 5](#g5-6) | $$4\pi$$ | Tích phân đường loại một | [14-02]({{ '/contents/vi/chapter14/14_02_Tich_phan_duong_loai_mot/' | relative_url }}) |
| [Câu 6](#g5-6) | $$\dfrac{16\sqrt{3}}{3}$$ | Tích phân mặt loại một | [15-02]({{ '/contents/vi/chapter15/15_02_Tich_phan_mat_loai_mot/' | relative_url }}), [15-01]({{ '/contents/vi/chapter15/15_01_Mat_tham_so_va_dien_tich_mat/' | relative_url }}) |
| [Câu 7](#g7) | $$y=\dfrac{3}{2}e^{x}+\dfrac{1}{2}e^{-x}$$ | Phương trình vi phân tuyến tính cấp hai hệ số hằng | [PTVP 02-02](https://differential-equation-self-learning.pages.dev/contents/vi/chapter02/02_02_Constant_Coeff_Real_Roots/) (khóa Phương trình vi phân) |

## 3. Lời giải ngắn gọn theo từng nhóm câu

Bấm vào tiêu đề nhóm để mở lời giải. Đề bài chi tiết xem ở ảnh gốc phía trên.

<details markdown="1" id="g1-2">
<summary>Câu 1–2: Liên tục và cực trị có điều kiện <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter10/10_02_Gioi_han_va_lien_tuc_cua_ham_nhieu_bien/' | relative_url }}">10-02</a>, <a href="{{ '/contents/vi/chapter12/12_03_Cuc_tri_co_dieu_kien_nhan_tu_Lagrange/' | relative_url }}">12-03</a></span></summary>

- **Câu 1:** Với $$(x,y)\ne(0,0)$$ ta có $$0\le \dfrac{x^{2}}{x^{2}+y^{2}}\le 1$$, nên
  $$\lvert f(x,y)-f(0,0)\rvert=\dfrac{x^{2}\lvert y\rvert}{x^{2}+y^{2}}\le \lvert y\rvert.$$
  Khi $$(x,y)\to(0,0)$$ thì $$\lvert y\rvert\to 0$$. Theo nguyên lý kẹp, $$\lim_{(x,y)\to(0,0)}f(x,y)=0=f(0,0)$$ ([10-02]({{ '/contents/vi/chapter10/10_02_Gioi_han_va_lien_tuc_cua_ham_nhieu_bien/' | relative_url }})). Vậy $$f$$ liên tục tại $$A(0,0)$$.
- **Câu 2:** Hàm Lagrange ([12-03]({{ '/contents/vi/chapter12/12_03_Cuc_tri_co_dieu_kien_nhan_tu_Lagrange/' | relative_url }})):
  $$L(x,y,\lambda)=x^{2}+y^{2}+2x-4y-\lambda(x^{2}+y^{2}-5).$$
  Hệ điều kiện dừng:
  $$2x+2=2\lambda x,\qquad 2y-4=2\lambda y,\qquad x^{2}+y^{2}=5.$$
  Nếu $$\lambda=1$$ thì phương trình thứ nhất cho $$2=0$$, vô lý. Do đó $$x=\dfrac{1}{\lambda-1}$$, $$y=\dfrac{-2}{\lambda-1}$$, suy ra $$y=-2x$$. Thay vào ràng buộc: $$5x^{2}=5$$, nên $$x=\pm 1$$.
  - $$M_1(1,-2)$$, $$\lambda=2$$: $$f(1,-2)=5+2+8=15$$.
  - $$M_2(-1,2)$$, $$\lambda=0$$: $$f(-1,2)=5-2-8=-5$$.
  Đường tròn $$x^{2}+y^{2}=5$$ compact và $$f$$ liên tục, nên $$f$$ đạt GTLN và GTNN trên ràng buộc. Vậy $$f$$ đạt cực đại có điều kiện $$15$$ tại $$(1,-2)$$ và cực tiểu có điều kiện $$-5$$ tại $$(-1,2)$$.

</details>

<details markdown="1" id="g3-4">
<summary>Câu 3–4: Tích phân ba và tích phân kép <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter13/13_04_Tich_phan_ba/' | relative_url }}">13-04</a>, <a href="{{ '/contents/vi/chapter13/13_02_Tich_phan_kep_tren_mien_tong_quat/' | relative_url }}">13-02</a>, <a href="{{ '/contents/vi/chapter13/13_01_Tich_phan_kep_tren_hinh_chu_nhat_va_dinh_ly_Fubini/' | relative_url }}">13-01</a></span></summary>

- **Câu 3:** $$V=[0,2]\times[0,1]\times[0,3]$$ ([13-04]({{ '/contents/vi/chapter13/13_04_Tich_phan_ba/' | relative_url }})):
  $$\iiint_V(2x+y+z)\,dx\,dy\,dz=\int_0^3\!\!\int_0^1\!\!\int_0^2(2x+y+z)\,dx\,dy\,dz=12+3+9=24.$$
- **Câu 4:** $$D$$ là tam giác $$0\le x\le 1$$, $$0\le y\le x$$ ([13-02]({{ '/contents/vi/chapter13/13_02_Tich_phan_kep_tren_mien_tong_quat/' | relative_url }})):
  $$\iint_D(x-y)\,dx\,dy=\int_0^1\!\!\int_0^x(x-y)\,dy\,dx=\int_0^1\left[xy-\dfrac{y^{2}}{2}\right]_0^x dx=\int_0^1\dfrac{x^{2}}{2}\,dx=\dfrac{1}{6}.$$

</details>

<details markdown="1" id="g5-6">
<summary>Câu 5–6: Tích phân đường và tích phân mặt loại một <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter14/14_02_Tich_phan_duong_loai_mot/' | relative_url }}">14-02</a>, <a href="{{ '/contents/vi/chapter15/15_01_Mat_tham_so_va_dien_tich_mat/' | relative_url }}">15-01</a>, <a href="{{ '/contents/vi/chapter15/15_02_Tich_phan_mat_loai_mot/' | relative_url }}">15-02</a></span></summary>

- **Câu 5:** Trên cung tròn $$C\colon x^{2}+y^{2}=4$$ hàm dưới dấu tích phân không đổi: $$x^{2}+y^{2}=4$$ ([14-02]({{ '/contents/vi/chapter14/14_02_Tich_phan_duong_loai_mot/' | relative_url }})). Cung $$C$$ nối $$(2,0)$$ và $$(0,2)$$ trong góc phần tư thứ nhất là một phần tư đường tròn bán kính $$2$$, có độ dài $$\dfrac{1}{4}\cdot 2\pi\cdot 2=\pi$$. Do đó
  $$\int_C(x^{2}+y^{2})\,ds=4\int_C ds=4\pi.$$
- **Câu 6:** Trên mặt $$z=4-x-y$$ ta có $$z_x=z_y=-1$$, nên $$dS=\sqrt{1+z_x^{2}+z_y^{2}}\,dx\,dy=\sqrt{3}\,dx\,dy$$ ([15-02]({{ '/contents/vi/chapter15/15_02_Tich_phan_mat_loai_mot/' | relative_url }})). Hình chiếu của $$S$$ lên mặt phẳng $$Oxy$$ là $$D\colon x\ge 0,\ y\ge 0,\ x+y\le 2$$:
  $$\iint_S z\,dS=\sqrt{3}\int_0^2\!\!\int_0^{2-x}(4-x-y)\,dy\,dx=\sqrt{3}\int_0^2\left[(4-x)(2-x)-\dfrac{(2-x)^{2}}{2}\right]dx=\sqrt{3}\int_0^2\left(6-3x+\dfrac{x^{2}}{2}\right)dx$$
  $$=\sqrt{3}\left[6x-\dfrac{3x^{2}}{2}+\dfrac{x^{3}}{6}\right]_0^2=\sqrt{3}\left(12-6+\dfrac{4}{3}\right)=\dfrac{16\sqrt{3}}{3}.$$

</details>

<details markdown="1" id="g7">
<summary>Câu 7: Bài toán Cauchy cho phương trình vi phân tuyến tính cấp hai <span class="exam-refs">— Bài học: <a href="https://differential-equation-self-learning.pages.dev/contents/vi/chapter02/02_02_Constant_Coeff_Real_Roots/">PTVP 02-02</a></span></summary>

- Phương trình $$y''-y=0$$ có phương trình đặc trưng $$r^{2}-1=0$$, với hai nghiệm thực phân biệt $$r=\pm 1$$. Nghiệm tổng quát: $$y=C_1e^{x}+C_2e^{-x}$$, nên $$y'=C_1e^{x}-C_2e^{-x}$$.
- Điều kiện đầu: $$y(0)=C_1+C_2=2$$, $$y'(0)=C_1-C_2=1$$, suy ra $$C_1=\dfrac{3}{2}$$, $$C_2=\dfrac{1}{2}$$.
- Nghiệm: $$y(x)=\dfrac{3}{2}e^{x}+\dfrac{1}{2}e^{-x}$$.

</details>

</div>
