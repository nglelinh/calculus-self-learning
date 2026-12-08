---
layout: post
title: "Hội tụ đều và chuỗi Fourier (giới thiệu)"
chapter: '08'
order: 5
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Hội tụ từng điểm và hội tụ đều của dãy hàm; tiêu chuẩn Weierstrass; giới hạn đều giữ tính liên tục và tích phân; chuỗi Fourier của sóng vuông và hiện tượng Gibbs."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phân biệt hội tụ từng điểm và hội tụ đều của dãy hàm;
- dùng tiêu chuẩn Weierstrass (tiêu chuẩn M) để chứng minh chuỗi hàm hội tụ đều;
- biết hội tụ đều cho phép đổi chỗ giới hạn với liên tục và tích phân;
- tính hệ số Fourier của sóng vuông và giải thích hiện tượng Gibbs.

</div>

## Vì sao cần bài này

Ở bài 08_04 ta đã đổi chỗ "tích phân" và "tổng vô hạn". Phép đổi chỗ này không phải lúc nào cũng đúng. Bài này cho điều kiện an toàn, hội tụ đều, rồi giới thiệu một loại chuỗi hàm thứ hai rất quan trọng: chuỗi Fourier, biểu diễn một hàm tuần hoàn bằng tổng các sóng $\sin$, $\cos$.

## Hội tụ từng điểm và hội tụ đều

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Dãy hàm $f_n$ trên tập $I$:

**Hội tụ từng điểm** về $f$ nếu với mỗi $x\in I$, $f_n(x)\to f(x)$.

**Hội tụ đều** về $f$ nếu $\displaystyle\sup_{x\in I}\vert f_n(x)-f(x)\vert \to0$, tức là với mọi $\varepsilon>0$ có $N$ (không phụ thuộc $x$) sao cho $\vert f_n(x)-f(x)\vert <\varepsilon$ với mọi $n\ge N$ và mọi $x\in I$.
</div>

Hình ảnh: hội tụ đều nghĩa là khi $n$ lớn, cả đồ thị $f_n$ nằm trong một "ống" bề rộng $2\varepsilon$ quanh đồ thị $f$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f_n(x)=x^n$ trên $[0,1]$ hội tụ từng điểm về $f(x)=0$ khi $x<1$ và $f(1)=1$. Hàm giới hạn **không liên tục**, dù mọi $f_n$ liên tục. Sự hội tụ không đều: $\sup_{[0,1)}x^n=1$ với mọi $n$. Trên $[0,0.9]$ thì hội tụ đều về 0, vì $\sup=0.9^n\to0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tích phân không đổi chỗ được).** $f_n(x)=nxe^{-nx^2}$ trên $[0,1]$ hội tụ từng điểm về 0, nhưng $\int_0^1f_n\,dx=\tfrac{1-e^{-n}}2\to\tfrac12\ne0$. Đỉnh của $f_n$ cao $\sqrt{n/2}\,e^{-1/2}$, ngày càng nhọn và cao.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f_n\to f$ đều trên $[a,b]$ và mọi $f_n$ liên tục thì $f$ liên tục và $\displaystyle\int_a^bf_n\,dx\to\int_a^bf\,dx$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** *Liên tục.* Cho $\varepsilon>0$, chọn $n$ với $\sup\vert f_n-f\vert <\tfrac\varepsilon3$. Vì $f_n$ liên tục tại $x_0$, có $\delta$ để $\vert f_n(x)-f_n(x_0)\vert <\tfrac\varepsilon3$ khi $\vert x-x_0\vert <\delta$. Khi đó

$$|f(x)-f(x_0)|\le|f(x)-f_n(x)|+|f_n(x)-f_n(x_0)|+|f_n(x_0)-f(x_0)|<\varepsilon .$$

*Tích phân.* $\left\lvert\int_a^b(f_n-f)\right\rvert\le(b-a)\sup\vert f_n-f\vert \to0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tiêu chuẩn Weierstrass).** Nếu $\vert u_n(x)\vert \le M_n$ với mọi $x\in I$ và $\sum M_n$ hội tụ thì $\sum u_n(x)$ hội tụ đều (và tuyệt đối) trên $I$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Chuỗi hội tụ tuyệt đối tại mỗi $x$ theo tiêu chuẩn so sánh. Phần dư thoả $\left\lvert\sum_{n>N}u_n(x)\right\rvert\le\sum_{n>N}M_n$, một số không phụ thuộc $x$ và dần về 0.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả cho chuỗi lũy thừa.** Nếu $\sum c_nx^n$ có bán kính $R$ và $0<r<R$, thì trên $[-r,r]$ ta có $\vert c_nx^n\vert \le\vert c_n\vert r^n=M_n$ và $\sum M_n$ hội tụ. Vậy chuỗi lũy thừa hội tụ đều trên mọi đoạn con nằm trong khoảng hội tụ: đây là lý do các phép tính của bài 08_04 hợp lệ.
</div>

## Chuỗi Fourier của sóng vuông

Một hàm tuần hoàn chu kỳ $2\pi$ có thể viết (với điều kiện thích hợp) thành

$$f(x)=\frac{a_0}2+\sum_{n=1}^\infty\big(a_n\cos nx+b_n\sin nx\big),\qquad a_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos nx\,dx,\quad b_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\sin nx\,dx .$$

Các công thức hệ số đến từ tính trực giao: $\int_{-\pi}^{\pi}\sin mx\sin nx\,dx=0$ khi $m\ne n$ và bằng $\pi$ khi $m=n$ (tương tự cho $\cos$, và $\int\sin mx\cos nx=0$). Nhân hai vế với $\sin nx$ rồi tích phân, chỉ số hạng thứ $n$ còn lại.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Sóng vuông).** Cho $f(x)=-1$ trên $(-\pi,0)$, $f(x)=1$ trên $(0,\pi)$, lặp lại tuần hoàn. Hàm lẻ nên $a_n=0$, và

$$b_n=\frac2\pi\int_0^\pi\sin nx\,dx=\frac{2}{n\pi}(1-\cos n\pi)=\begin{cases}\dfrac4{n\pi}&n\text{ lẻ}\\0&n\text{ chẵn.}\end{cases}$$

Vậy

$$f(x)=\frac4\pi\left(\sin x+\frac{\sin3x}3+\frac{\sin5x}5+\cdots\right).$$

Tại $x=\tfrac\pi2$: $1=\tfrac4\pi\left(1-\tfrac13+\tfrac15-\cdots\right)$, lại thu được chuỗi Leibniz $\tfrac\pi4$ của bài 08_04.
</div>

**Hiện tượng Gibbs.** Mỗi tổng riêng là hàm liên tục, còn sóng vuông nhảy tại $x=0$. Theo định lý 1, chuỗi không thể hội tụ đều trên một khoảng chứa điểm nhảy. Điều thấy được trên đồ thị: gần điểm nhảy, tổng riêng luôn vọt lên khoảng $1.179$ (vượt khoảng $9\%$ của bước nhảy 2), dù lấy bao nhiêu số hạng. Chỗ vọt chỉ hẹp lại, không thấp đi. (Tính số với 50 số hạng lẻ cho giá trị cực đại $1.1790$.)

{% include interactive-frame.html path="interactives/chapter08/fourier-partial-sums.html" title="Tổng riêng Fourier và hiện tượng Gibbs" description="Tăng số hài; so sóng vuông (hội tụ không đều) với sóng tam giác (hội tụ đều)." height="720px" %}

## Ứng dụng

**Âm thanh và tín hiệu.** Một nốt nhạc là tổng của tần số cơ bản và các hoạ âm $2f,3f,\dots$; hệ số Fourier quyết định âm sắc. Sóng vuông chỉ có hoạ âm lẻ với biên độ $\tfrac1n$, nghe "rè" như tiếng clarinet. Bộ lọc thông thấp bỏ các hoạ âm cao, tức cắt chuỗi Fourier.

**Học máy: mã hoá vị trí.** Transformer mã hoá vị trí $p$ của một từ bằng vectơ $\big(\sin(\omega_kp),\cos(\omega_kp)\big)_k$ với nhiều tần số $\omega_k$, cùng ý tưởng như chuỗi Fourier: các tần số khác nhau mô tả vị trí ở các thang độ khác nhau.

## Bài tập

**Cơ bản.**

1. Dãy $f_n(x)=\tfrac{x}{n}$ có hội tụ đều trên $[0,1]$ không? Trên $\mathbb R$?
2. Chứng minh $\sum\dfrac{\sin nx}{n^2}$ hội tụ đều trên $\mathbb R$ và tổng là hàm liên tục.

<details markdown="1">
<summary>Đáp án</summary>

1. Trên $[0,1]$: $\sup=\tfrac1n\to0$, đều. Trên $\mathbb R$: $\sup=\infty$, không đều (dù hội tụ từng điểm về 0).
2. Tiêu chuẩn Weierstrass với $M_n=\tfrac1{n^2}$; định lý 1.

</details>

**Trung bình.**

3. Tìm chuỗi Fourier của $f(x)=x$ trên $(-\pi,\pi)$.
4. Dùng kết quả câu 3 tại $x=\tfrac\pi2$ để kiểm tra lại chuỗi Leibniz.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $f$ lẻ, $b_n=\tfrac2\pi\int_0^\pi x\sin nx\,dx=\tfrac{2(-1)^{n+1}}n$. Vậy $x=2\left(\sin x-\tfrac{\sin2x}2+\tfrac{\sin3x}3-\cdots\right)$.
4. $\sin\tfrac{n\pi}2$ bằng $1,0,-1,0,\dots$: $\tfrac\pi2=2\left(1-\tfrac13+\tfrac15-\cdots\right)$.
{: start="3"}

</details>

**Nâng cao.**

5. Đẳng thức Parseval cho $\tfrac1\pi\int_{-\pi}^{\pi}f^2=\tfrac{a_0^2}2+\sum(a_n^2+b_n^2)$. Áp dụng cho sóng vuông để tính $\sum\tfrac1{(2k+1)^2}$, rồi suy ra $\sum\tfrac1{n^2}=\tfrac{\pi^2}6$.
6. Chứng minh $\int_{-\pi}^{\pi}\sin mx\sin nx\,dx=0$ khi $m\ne n$ là số nguyên dương.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Vế trái bằng 2. Vế phải $\tfrac{16}{\pi^2}\sum\tfrac1{(2k+1)^2}$, nên $\sum\tfrac1{(2k+1)^2}=\tfrac{\pi^2}8$. Với $S=\sum\tfrac1{n^2}$: $S=\tfrac{\pi^2}8+\tfrac S4$, nên $S=\tfrac{\pi^2}6$.
6. $\sin mx\sin nx=\tfrac12\big(\cos(m-n)x-\cos(m+n)x\big)$, và $\int_{-\pi}^{\pi}\cos kx\,dx=0$ khi $k\ne0$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Xét dãy hàm $f_n(x) = \dfrac{nx}{1 + n^2 x^2}$ trên $[0, 1]$. Dãy có hội tụ từng điểm về $0$ không? Có hội tụ đều trên $[0, 1]$ không?
8. Dùng tiêu chuẩn Weierstrass chứng minh chuỗi $\displaystyle\sum_{n=1}^{\infty} \frac{\cos(nx)}{n^2 + 1}$ hội tụ đều trên $\mathbb{R}$, suy ra tổng chuỗi là hàm liên tục trên $\mathbb{R}$.
9. Khai triển hàm $f(x) = \lvert x\rvert$ trên $[-\pi, \pi]$ (tuần hoàn chu kỳ $2\pi$) thành chuỗi Fourier.
10. Từ chuỗi Fourier của $f(x) = \lvert x\rvert$ ở bài 9, chọn $x = 0$ để tính tổng $\displaystyle\sum_{k=1}^{\infty} \frac{1}{(2k - 1)^2}$.
11. Cho hàm tuần hoàn chu kỳ $2\pi$ xác định trên $[-\pi, \pi)$ bởi $f(x) = 0$ nếu $-\pi \le x < 0$ và $f(x) = \pi - x$ nếu $0 \le x < \pi$. Theo định lý Dirichlet, chuỗi Fourier của $f$ hội tụ về giá trị nào tại $x = 0$ và $x = \pi$?
12. Áp dụng đồng nhất thức Parseval $\dfrac{a_0^2}{2} + \displaystyle\sum_{n=1}^{\infty}(a_n^2 + b_n^2) = \frac{1}{\pi}\int_{-\pi}^{\pi} [f(x)]^2\,dx$ cho hàm $f(x) = x$ trên $(-\pi, \pi)$ (có $a_n = 0$, $b_n = \dfrac{2(-1)^{n+1}}{n}$) để suy ra $\displaystyle\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Hội tụ từng điểm về $0$ với mọi $x \in [0, 1]$. Không hội tụ đều vì tại $x_n = \frac{1}{n}$, $f_n(x_n) = \frac{1}{2} \not\to 0$.
8. Ta có $\left\lvert \frac{\cos(nx)}{n^2 + 1}\right\rvert \le \frac{1}{n^2 + 1} < \frac{1}{n^2}$ với mọi $x \in \mathbb{R}$, mà $\sum \frac{1}{n^2}$ hội tụ nên chuỗi hội tụ đều theo tiêu chuẩn M của Weierstrass.
9. Hàm chẵn nên $b_n = 0$; $a_0 = \pi$, $a_n = \frac{2}{\pi}\int_0^\pi x\cos(nx)\,dx = \frac{2((-1)^n - 1)}{\pi n^2}$. Vậy $\lvert x\rvert = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=1}^\infty \frac{\cos((2k-1)x)}{(2k-1)^2}$.
10. Tại $x = 0$ hàm liên tục nên $0 = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=1}^\infty \frac{1}{(2k-1)^2} \implies \sum_{k=1}^\infty \frac{1}{(2k-1)^2} = \frac{\pi^2}{8}$.
11. Tại $x = 0$: $\frac{f(0^-) + f(0^+)}{2} = \frac{0 + \pi}{2} = \frac{\pi}{2}$. Tại $x = \pi$: $\frac{f(\pi^-) + f(-\pi^+)}{2} = \frac{0 + 0}{2} = 0$.
12. Vế trái là $\sum_{n=1}^\infty \frac{4}{n^2}$; vế phải là $\frac{1}{\pi}\int_{-\pi}^\pi x^2\,dx = \frac{2\pi^2}{3}$. Chia hai vế cho $4$ được $\sum_{n=1}^\infty \frac{1}{n^2} = \frac{\pi^2}{6}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hội tụ đều: $\sup\vert f_n-f\vert \to0$; mạnh hơn hội tụ từng điểm.
- Giới hạn đều của hàm liên tục là liên tục, và được đổi chỗ với tích phân.
- Tiêu chuẩn Weierstrass: $\vert u_n\vert \le M_n$, $\sum M_n<\infty$ cho hội tụ đều; chuỗi lũy thừa hội tụ đều trên đoạn $[-r,r]$, $r<R$.
- Sóng vuông $=\tfrac4\pi\sum_{n\text{ lẻ}}\tfrac{\sin nx}n$; gần điểm nhảy có hiện tượng Gibbs (vọt khoảng $9\%$).
</div>
