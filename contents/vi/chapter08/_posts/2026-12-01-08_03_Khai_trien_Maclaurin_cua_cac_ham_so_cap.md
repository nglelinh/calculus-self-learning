---
layout: post
title: "Khai triển Maclaurin của các hàm sơ cấp"
chapter: '08'
order: 3
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Chuỗi Taylor, khi nào chuỗi bằng hàm; khai triển của e^x, sin x, cos x, ln(1+x), (1+x)^α; công thức Euler và các ứng dụng tính toán."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết chuỗi Taylor của một hàm và biết khi nào chuỗi hội tụ về đúng hàm đó;
- nhớ và chứng minh khai triển của $e^x$, $\sin x$, $\cos x$, $\ln(1+x)$, $(1+x)^\alpha$;
- kết hợp các khai triển có sẵn bằng thay biến, nhân và cộng;
- dùng khai triển để tính giá trị gần đúng.

</div>

## Vì sao cần bài này

Máy tính bỏ túi không "biết" $\sin$ hay $\ln$; nó chỉ cộng và nhân. Khai triển Maclaurin biến các hàm sơ cấp thành chuỗi lũy thừa, và năm khai triển trong bài này là bảng tra mà mọi kỹ sư dùng thường xuyên.

## Chuỗi Taylor

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Nếu $f$ có đạo hàm mọi cấp tại $a$, **chuỗi Taylor** của $f$ tại $a$ là $\displaystyle\sum_{n=0}^\infty\frac{f^{(n)}(a)}{n!}(x-a)^n$. Khi $a=0$ gọi là **chuỗi Maclaurin**.
</div>

Chuỗi Taylor bằng $f(x)$ đúng khi phần dư $R_n(x)\to0$ (bài 08_01). Điều này không tự động đúng: hàm $f(x)=e^{-1/x^2}$ (với $f(0)=0$) có mọi đạo hàm tại 0 bằng 0, nên chuỗi Maclaurin của nó là chuỗi 0, khác $f$ tại mọi $x\ne0$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu có $M$ sao cho $\vert f^{(n)}(t)\vert \le M$ với mọi $n$ và mọi $t$ trong khoảng $I$ chứa $a$, thì chuỗi Taylor của $f$ hội tụ về $f(x)$ với mọi $x\in I$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo định lý 1 bài 08_01, $\vert R_n(x)\vert \le\dfrac{M\vert x-a\vert ^{n+1}}{(n+1)!}$. Với mọi số $r$, $\tfrac{r^{n}}{n!}\to0$ (đây là số hạng của chuỗi hội tụ $\sum\tfrac{r^n}{n!}$, bài 07_03). Vậy $R_n(x)\to0$.
</div>

## Năm khai triển cơ bản

<div class="content-box insight-box textbook-block" markdown="1">
**Bảng khai triển Maclaurin.**

$$e^x=\sum_{n=0}^\infty\frac{x^n}{n!}=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots\qquad(x\in\mathbb R)$$

$$\sin x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1}}{(2n+1)!}=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\qquad(x\in\mathbb R)$$

$$\cos x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n}}{(2n)!}=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots\qquad(x\in\mathbb R)$$

$$\ln(1+x)=\sum_{n=1}^\infty\frac{(-1)^{n+1}x^n}{n}=x-\frac{x^2}2+\frac{x^3}3-\cdots\qquad(-1<x\le1)$$

$$(1+x)^\alpha=\sum_{n=0}^\infty\binom\alpha nx^n=1+\alpha x+\frac{\alpha(\alpha-1)}{2!}x^2+\cdots\qquad(|x|<1)$$

với $\binom\alpha n=\dfrac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}$.
</div>

**Lý do.** Với $e^x$: trên $[-r,r]$ mọi đạo hàm bị chặn bởi $e^r$, dùng định lý 1. Với $\sin$, $\cos$: mọi đạo hàm bị chặn bởi 1. Với $\ln(1+x)$: các đạo hàm $f^{(n)}(0)=(-1)^{n+1}(n-1)!$ cho các hệ số; chứng minh hội tụ về đúng hàm dễ nhất là tích phân chuỗi hình học, ở bài 08_04. Với $(1+x)^\alpha$: hệ số suy từ $f^{(n)}(0)=\alpha(\alpha-1)\cdots(\alpha-n+1)$; tỉ số hệ số $\tfrac{\alpha-n}{n+1}\to-1$ nên $R=1$ (khi $\alpha$ không phải số tự nhiên). Khi $\alpha$ là số tự nhiên, chuỗi dừng lại và ta được công thức nhị thức Newton.

{% include interactive-frame.html path="interactives/chapter08/taylor-polynomial.html" title="Đa thức Maclaurin của các hàm sơ cấp" description="Để a = 0, tăng bậc n và so sánh sin x, eˣ với ln(1 + x), arctan x." height="720px" %}

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính $\cos0.2$).** $\cos0.2\approx1-\tfrac{0.04}2+\tfrac{0.0016}{24}=0.9800667$. Chuỗi đan dấu với số hạng giảm, nên sai số không quá số hạng kế tiếp $\tfrac{0.2^6}{720}=8.9\times10^{-8}$ (bài 07_04). Giá trị thật $0.98006658$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính $\ln2$ nhanh).** Chuỗi $1-\tfrac12+\tfrac13-\cdots$ hội tụ rất chậm: 10 số hạng chỉ cho $0.6456$. Trừ hai khai triển:

$$\ln\frac{1+x}{1-x}=\ln(1+x)-\ln(1-x)=2\left(x+\frac{x^3}3+\frac{x^5}5+\cdots\right).$$

Chọn $x=\tfrac13$ để $\tfrac{1+x}{1-x}=2$: bốn số hạng $2\left(\tfrac13+\tfrac1{81}+\tfrac1{1215}+\tfrac1{15309}\right)=0.693135$, sai số $1.2\times10^{-5}$ so với $\ln2=0.693147$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kết hợp khai triển).** Thay biến: $e^{-x^2}=1-x^2+\tfrac{x^4}{2}-\tfrac{x^6}6+\cdots$. Nhân: đến bậc 3,

$$e^x\sin x=\left(1+x+\tfrac{x^2}2+\tfrac{x^3}6\right)\left(x-\tfrac{x^3}6\right)+o(x^3)=x+x^2+\tfrac{x^3}3+o(x^3).$$

</div>

## Công thức Euler

Thay $x$ bằng $ix$ (với $i^2=-1$) trong chuỗi $e^x$ và tách phần chẵn, phần lẻ:

$$e^{ix}=\left(1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots\right)+i\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\right)=\cos x+i\sin x .$$

Với $x=\pi$: $e^{i\pi}+1=0$. Công thức này là nền tảng của dòng điện xoay chiều, xử lý tín hiệu và chuỗi Fourier (bài 08_05).

## Video ngắn

{% include reel.html src="taylor-hugs-sine.mp4" caption="Các đa thức Maclaurin bậc 1, 3, 5, …, 17 lần lượt ôm lấy đồ thị sin, vùng khớp rộng dần; các đa thức tại x = π tiến về sin π = 0, hệ số lấy từ đạo hàm tại 0 chia n!, cận sai số |x|⁵/5! cho P₃, chuỗi cos chỉ có bậc chẵn (và đạo hàm chuỗi sin ra chuỗi cos), và vì sao chuỗi vẫn hội tụ tại x = 10 khi giai thừa thắng 10ⁿ (video không lời, khoảng 3 phút 8 giây)." %}

{% include reel.html src="euler-formula-series.mp4" caption="Công thức Euler bằng chuỗi: các số hạng của e^(ix) xếp thành đường gấp khúc trong mặt phẳng phức, phần thực cho cos, phần ảo cho sin, điểm cuối quay trên đường tròn đơn vị; nhân là cộng góc (ra công thức cộng lượng giác), xoắn ốc e^((a + i)t) và dao động tắt dần, căn bậc n của 1 và e^(iπ) + 1 = 0 (video không lời, khoảng 3 phút 3 giây)." %}

## Ứng dụng

**Vật lý: động năng tương đối tính.** Động năng của vật khối lượng $m$ vận tốc $v$ là $mc^2(\gamma-1)$ với $\gamma=(1-v^2/c^2)^{-1/2}$. Khai triển nhị thức với $\alpha=-\tfrac12$:

$$\gamma=1+\frac12\frac{v^2}{c^2}+\frac38\frac{v^4}{c^4}+\cdots\quad\Rightarrow\quad mc^2(\gamma-1)=\frac12mv^2+\frac38m\frac{v^4}{c^2}+\cdots$$

Số hạng đầu là động năng Newton. Với $v=0.1c$: $\gamma-1=0.0050378$, hai số hạng cho $0.0050375$.

**Học máy: hàm kích hoạt gần 0.** Gần 0, $\tanh x=x-\tfrac{x^3}3+\cdots$ và hàm sigmoid $\sigma(x)=\tfrac12+\tfrac x4-\tfrac{x^3}{48}+\cdots$ gần như tuyến tính. Vì vậy khi khởi tạo trọng số quá nhỏ, mạng nhiều lớp với các hàm này hoạt động gần như một ánh xạ tuyến tính.

## Bài tập

**Cơ bản.**

1. Viết khai triển Maclaurin của $x\cos x$ và $\dfrac1{1+x}$.
2. Viết 4 số hạng đầu của $\sqrt{1+x}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $x-\tfrac{x^3}2+\tfrac{x^5}{24}-\cdots$; $1-x+x^2-x^3+\cdots$ ($\vert x\vert <1$).
2. $1+\tfrac x2-\tfrac{x^2}8+\tfrac{x^3}{16}$.

</details>

**Trung bình.**

3. Tính $\displaystyle\lim_{x\to0}\frac{x-\ln(1+x)}{x^2}$ và $\displaystyle\lim_{x\to0}\frac{\sin x-x\cos x}{x^3}$.
4. Tính $e^{-0.5}$ với sai số dưới $10^{-3}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\tfrac12$; $-\tfrac16+\tfrac12=\tfrac13$.
4. Chuỗi đan dấu: $1-0.5+0.125-0.020833+0.002604=0.60677$, số hạng kế tiếp $0.00026$. Giá trị thật $0.60653$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh mọi đạo hàm của $f(x)=e^{-1/x^2}$ ($f(0)=0$) tại 0 bằng 0.
6. Dùng công thức Euler để suy ra $\cos(a+b)$ và $\sin(a+b)$ từ $e^{i(a+b)}=e^{ia}e^{ib}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Với $x\ne0$, quy nạp: $f^{(n)}(x)=P_n(1/x)e^{-1/x^2}$ với $P_n$ là đa thức. Với $t=1/x$, $t^ke^{-t^2}\to0$. Tại 0 dùng định nghĩa đạo hàm và cùng giới hạn.
6. Nhân $(\cos a+i\sin a)(\cos b+i\sin b)$ và so sánh phần thực, phần ảo.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Tìm khai triển Maclaurin của $\cosh x = \dfrac{e^x + e^{-x}}{2}$ và $\sinh x = \dfrac{e^x - e^{-x}}{2}$, kèm bán kính hội tụ.
8. Khai triển $f(x) = \dfrac{1}{\sqrt{1 - x^2}}$ thành chuỗi Maclaurin đến số hạng $x^6$ bằng chuỗi nhị thức.
9. Khai triển $f(x) = \ln\dfrac{1 + x}{1 - x}$ thành chuỗi Maclaurin và nêu miền hội tụ.
10. Khai triển $f(x) = \dfrac{x}{1 - 3x + 2x^2}$ thành chuỗi lũy thừa quanh $x = 0$ (nêu số hạng tổng quát và $4$ số hạng đầu).
11. Khai triển $f(x) = e^x \cos x$ đến số hạng $x^4$ bằng cách nhân hai chuỗi hoặc dùng công thức Euler.
12. Tính $f^{(10)}(0)$ với $f(x) = x^2 e^{-x^2}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\cosh x = \sum_{k=0}^\infty \frac{x^{2k}}{(2k)!}$, $\sinh x = \sum_{k=0}^\infty \frac{x^{2k+1}}{(2k+1)!}$, đều có $R = \infty$.
8. Dùng $(1+u)^{-1/2} = 1 - \frac{1}{2}u + \frac{3}{8}u^2 - \frac{5}{16}u^3 + \cdots$ với $u = -x^2$: $1 + \frac{1}{2}x^2 + \frac{3}{8}x^4 + \frac{5}{16}x^6 + \cdots$ ($R = 1$).
9. $\ln(1+x) - \ln(1-x) = 2\sum_{k=0}^\infty \frac{x^{2k+1}}{2k+1}$, hội tụ trên $(-1, 1)$.
10. Tách $\frac{x}{(1-x)(1-2x)} = \frac{1}{1-2x} - \frac{1}{1-x} = \sum_{n=1}^\infty (2^n - 1)x^n = x + 3x^2 + 7x^3 + 15x^4 + \cdots$ ($R = \frac{1}{2}$).
11. $e^x \cos x = \operatorname{Re}\big(e^{(1+i)x}\big) = 1 + x - \frac{x^3}{3} - \frac{x^4}{6} + \cdots$
12. $x^2 e^{-x^2} = \sum_{k=0}^\infty \frac{(-1)^k}{k!} x^{2k+2}$. Hệ số của $x^{10}$ ứng với $k = 4$ là $\frac{1}{4!} = \frac{1}{24}$, suy ra $f^{(10)}(0) = \frac{10!}{24} = 151200$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chuỗi Taylor bằng hàm khi $R_n\to0$; đủ khi mọi đạo hàm bị chặn đều.
- $e^x$, $\sin x$, $\cos x$ hội tụ trên $\mathbb R$; $\ln(1+x)$ trên $(-1,1]$; $(1+x)^\alpha$ khi $\vert x\vert <1$.
- Thay biến, nhân, trừ các khai triển có sẵn thay vì tính đạo hàm.
- $e^{ix}=\cos x+i\sin x$.
</div>
