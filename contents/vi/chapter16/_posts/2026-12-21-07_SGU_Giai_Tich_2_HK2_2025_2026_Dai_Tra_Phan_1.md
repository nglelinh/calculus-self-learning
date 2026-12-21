---
layout: post
title: "Đề Giải tích 2 — HK2 2025–2026 (Đại trà), Phần 1: Câu 1–4 — Trường Đại học Sài Gòn"
chapter: "16"
order: 7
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

<p class="exam-note"><small>Ngôn ngữ: <strong>Tiếng Việt</strong> · <a href="{{ '/contents/en/chapter16/07_SGU_Giai_Tich_2_HK2_2025_2026_Dai_Tra_Phan_1/' | relative_url }}">English</a></small></p>

Trường Đại học Sài Gòn · Giải tích 2 · Đề thi học kỳ 2, năm học 2025–2026 (đại trà). Ảnh gốc chỉ có **Phần 1 gồm Câu 1–4** (tổng 5 điểm); các câu sau chưa có trong ảnh.

## 1. Đề thi gốc (Phần 1: Câu 1–4)

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/sgu-giai-tich-2-hk2-2025-2026-dai-tra-p1.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/sgu-giai-tich-2-hk2-2025-2026-dai-tra-p1.jpg" alt="Đề Giải tích 2 SGU HK2 2025–2026 đại trà, Phần 1 Câu 1–4" loading="lazy" width="669" height="824"></a><figcaption>Phần 1 · Câu 1–4</figcaption></figure>
</div>

<p class="exam-note"><small>Bấm vào ảnh để xem kích thước đầy đủ.</small></p>

## 2. Bảng đáp án và bài học tham chiếu

| Câu | Đáp án | Chủ đề | Bài học tham chiếu |
|---:|:---|---|---|
| [Câu 1](#g1-2) | $$\dfrac{\partial w}{\partial s}=0$$, $$\dfrac{\partial w}{\partial t}=-2e^{x-y}$$ | Đạo hàm riêng, quy tắc chuỗi | [11-01]({{ '/contents/vi/chapter11/11_01_Quy_tac_chuoi_va_ma_tran_Jacobi/' | relative_url }}), [10-03]({{ '/contents/vi/chapter10/10_03_Dao_ham_rieng_va_mat_phang_tiep_xuc/' | relative_url }}) |
| [Câu 2](#g1-2) | Cực tiểu địa phương $$-\dfrac{32}{7}$$ tại $$\left(\dfrac{2}{7},\dfrac{10}{7}\right)$$ | Cực trị hàm hai biến | [12-01]({{ '/contents/vi/chapter12/12_01_Diem_toi_han_va_kiem_tra_Hessian/' | relative_url }}) |
| [Câu 3](#g3-4) | $$16\pi$$ | Thể tích bằng tích phân ba, tọa độ trụ | [13-05]({{ '/contents/vi/chapter13/13_05_Toa_do_tru_va_toa_do_cau/' | relative_url }}), [13-06]({{ '/contents/vi/chapter13/13_06_Ung_dung_cua_tich_phan_boi/' | relative_url }}) |
| [Câu 4](#g3-4) | $$\dfrac{8}{3}$$ | Tích phân kép trên hình chữ nhật | [13-01]({{ '/contents/vi/chapter13/13_01_Tich_phan_kep_tren_hinh_chu_nhat_va_dinh_ly_Fubini/' | relative_url }}) |

## 3. Lời giải ngắn gọn theo từng nhóm câu

Bấm vào tiêu đề nhóm để mở lời giải. Đề bài chi tiết xem ở ảnh gốc phía trên.

<details markdown="1" id="g1-2">
<summary>Câu 1–2: Đạo hàm riêng theo quy tắc chuỗi và cực trị <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter11/11_01_Quy_tac_chuoi_va_ma_tran_Jacobi/' | relative_url }}">11-01</a>, <a href="{{ '/contents/vi/chapter10/10_03_Dao_ham_rieng_va_mat_phang_tiep_xuc/' | relative_url }}">10-03</a>, <a href="{{ '/contents/vi/chapter12/12_01_Diem_toi_han_va_kiem_tra_Hessian/' | relative_url }}">12-01</a></span></summary>

- **Câu 1:** Theo quy tắc chuỗi, $$w_s=w_x+w_y=e^{x-y}-e^{x-y}=0$$ và $$w_t=-w_x+w_y=-2e^{x-y}$$ ([11-01]({{ '/contents/vi/chapter11/11_01_Quy_tac_chuoi_va_ma_tran_Jacobi/' | relative_url }})). Kiểm tra trực tiếp: thay $$x=s-t$$, $$y=s+t$$ được $$w=e^{-2t}$$. Do đó $$\dfrac{\partial w}{\partial s}=0$$ và $$\dfrac{\partial w}{\partial t}=-2e^{-2t}=-2e^{x-y}$$.
- **Câu 2:** $$f_x=2x+y-2$$, $$f_y=x+4y-6$$ ([12-01]({{ '/contents/vi/chapter12/12_01_Diem_toi_han_va_kiem_tra_Hessian/' | relative_url }})). Giải hệ: $$x=\tfrac{2}{7}$$, $$y=\tfrac{10}{7}$$. Hessian $$f_{xx}=2$$, $$f_{yy}=4$$, $$f_{xy}=1$$, nên $$\Delta=8-1=7>0$$ và $$f_{xx}>0$$: cực tiểu địa phương $$f\left(\tfrac27,\tfrac{10}{7}\right)=-\dfrac{32}{7}$$.

</details>

<details markdown="1" id="g3-4">
<summary>Câu 3–4: Thể tích khối và tích phân kép <span class="exam-refs">— Bài học: <a href="{{ '/contents/vi/chapter13/13_05_Toa_do_tru_va_toa_do_cau/' | relative_url }}">13-05</a>, <a href="{{ '/contents/vi/chapter13/13_06_Ung_dung_cua_tich_phan_boi/' | relative_url }}">13-06</a>, <a href="{{ '/contents/vi/chapter13/13_01_Tich_phan_kep_tren_hinh_chu_nhat_va_dinh_ly_Fubini/' | relative_url }}">13-01</a></span></summary>

- **Câu 3:** Trên hình tròn $$x^{2}+y^{2}\le 4$$ ta có $$5-y\ge 3>1$$, nên khối nằm giữa $$z=1$$ và $$z=5-y$$ ([13-06]({{ '/contents/vi/chapter13/13_06_Ung_dung_cua_tich_phan_boi/' | relative_url }})). Dùng tọa độ trụ ([13-05]({{ '/contents/vi/chapter13/13_05_Toa_do_tru_va_toa_do_cau/' | relative_url }})):
  $$V=\int_0^{2\pi}\!\!\int_0^2(4-r\sin\theta)\,r\,dr\,d\theta.$$
  Cụ thể $$\displaystyle\int_0^2 4r\,dr=8$$ và $$\displaystyle\int_0^{2\pi}\sin\theta\,d\theta=0$$, nên $$V=16\pi$$.
- **Câu 4:** $$D=[0,2]\times[-1,1]$$ ([13-01]({{ '/contents/vi/chapter13/13_01_Tich_phan_kep_tren_hinh_chu_nhat_va_dinh_ly_Fubini/' | relative_url }})):
  $$A=\int_0^2(x+1)\,dx\int_{-1}^1 y^{2}\,dy=4\cdot\dfrac23=\dfrac{8}{3}.$$

</details>

</div>
