---
layout: post
title: "Định lý cơ bản của giải tích"
chapter: '04'
order: 3
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Hai phần của định lý cơ bản: đạo hàm của hàm diện tích bằng hàm dưới dấu tích phân, và công thức Newton–Leibniz tính tích phân bằng nguyên hàm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu và chứng minh hai phần của định lý cơ bản của giải tích;
- tính tích phân xác định bằng công thức Newton–Leibniz;
- đạo hàm các hàm dạng $\int_{u(x)}^{v(x)}f(t)\,dt$;
- nhận ra khi nào không được dùng Newton–Leibniz (hàm không liên tục trên đoạn).

</div>

## Vì sao cần bài này

Tính $\int_0^1x^2\,dx$ bằng tổng Riemann cần công thức $\sum i^2$ và một giới hạn. Với $\int_0^\pi\sin x\,dx$ cách đó rất vất vả. Newton và Leibniz nhận ra: tích phân và đạo hàm là hai phép toán ngược nhau. Nếu tìm được một hàm có đạo hàm là $f$, tích phân chỉ còn là một phép trừ.

Hình dung: $v(t)$ là vận tốc, $s(t)$ là vị trí. Ta biết $s\'=v$, và quãng đường trên $[a,b]$ là $\int_a^bv\,dt$, cũng bằng $s(b)-s(a)$. Định lý cơ bản biến nhận xét này thành định lý cho mọi hàm liên tục.

## Hàm diện tích

Cho $f$ liên tục trên $[a,b]$. Đặt

$$F(x)=\int_a^xf(t)\,dt,\qquad a\le x\le b .$$

$F(x)$ là diện tích có dấu dưới đồ thị từ $a$ đến $x$. Khi $x$ tăng một lượng nhỏ $h$, diện tích tăng thêm một dải hẹp gần như hình chữ nhật cao $f(x)$, rộng $h$. Vậy $F(x+h)-F(x)\approx f(x)h$, tức $F\'(x)=f(x)$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý cơ bản, phần 1).** Nếu $f$ liên tục trên $[a,b]$ thì $F(x)=\int_a^xf(t)\,dt$ khả vi trên $(a,b)$ (đạo hàm một phía tại hai đầu) và

$$F'(x)=f(x).$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét $h>0$ (trường hợp $h<0$ tương tự). Theo tính cộng khoảng,

$$\frac{F(x+h)-F(x)}h=\frac1h\int_x^{x+h}f(t)\,dt .$$

Gọi $m_h$, $M_h$ là giá trị nhỏ nhất và lớn nhất của $f$ trên $[x,x+h]$ (tồn tại theo định lý Weierstrass). Tính chất chặn cho $m_h\le\dfrac1h\int_x^{x+h}f\le M_h$. Khi $h\to0^+$, do $f$ liên tục tại $x$, cả $m_h$ và $M_h$ dần về $f(x)$. Theo nguyên lý kẹp, thương sai phân dần về $f(x)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý cơ bản, phần 2: công thức Newton–Leibniz).** Nếu $f$ liên tục trên $[a,b]$ và $G$ là một nguyên hàm của $f$, tức $G\'=f$ trên $[a,b]$, thì

$$\int_a^bf(x)\,dx=G(b)-G(a)=\Big[G(x)\Big]_a^b .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo định lý 1, $F(x)=\int_a^xf$ cũng thoả $F\'=f$. Vậy $(F-G)\'=0$ trên $[a,b]$, nên $F-G$ là hằng số $C$ (hệ quả của định lý giá trị trung bình, bài 02_05). Thay $x=a$: $C=F(a)-G(a)=-G(a)$. Thay $x=b$: $\int_a^bf=F(b)=G(b)+C=G(b)-G(a)$.
</div>

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Dùng các nguyên hàm quen thuộc (bài 04_04 sẽ lập bảng):

- $\int_0^1x^2\,dx=\Big[\tfrac{x^3}3\Big]_0^1=\tfrac13$, khớp với bài 04_01.
- $\int_0^\pi\sin x\,dx=\Big[-\cos x\Big]_0^\pi=1-(-1)=2$.
- $\int_0^1\sqrt x\,dx=\Big[\tfrac23x^{3/2}\Big]_0^1=\tfrac23$.
- $\int_0^1\dfrac{dx}{1+x^2}=\Big[\arctan x\Big]_0^1=\dfrac\pi4$. Kết hợp với bài tập 6 bài 04_01: $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac n{n^2+i^2}=\frac\pi4$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cận là hàm của $x$).** Tính $\dfrac{d}{dx}\displaystyle\int_0^{x^2}\sin(t^2)\,dt$.

Đặt $F(u)=\int_0^u\sin(t^2)\,dt$, khi đó biểu thức là $F(x^2)$. Theo định lý 1 và quy tắc chuỗi: $\dfrac{d}{dx}F(x^2)=F\'(x^2)\cdot2x=2x\sin(x^4)$.

Tổng quát, với $f$ liên tục và $u,v$ khả vi:

$$\frac{d}{dx}\int_{u(x)}^{v(x)}f(t)\,dt=f\bigl(v(x)\bigr)v'(x)-f\bigl(u(x)\bigr)u'(x).$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Không liên tục thì không được dùng).** Tính "ngây thơ": $\int_{-1}^1\dfrac{dx}{x^2}=\Big[-\dfrac1x\Big]_{-1}^1=-1-1=-2$. Kết quả âm cho một hàm dương: sai. Lý do: $1/x^2$ không bị chặn gần $0$, không khả tích trên $[-1,1]$, và định lý 2 đòi $f$ liên tục trên cả đoạn. Đây là tích phân suy rộng, phân kỳ (bài 05_05).
</div>

## Video ngắn

{% include reel.html src="fundamental-theorem.mp4" caption="Định lý cơ bản của giải tích: đồ thị vận tốc, diện tích tích luỹ được vẽ thành đồ thị quãng đường, độ dốc của đồ thị này bằng chiều cao đồ thị vận tốc; độ dời và quãng đường thật ∫|v|, tính ∫₀² x² dx bằng nguyên hàm thay cho tổng Riemann, hằng số C và giá trị trung bình của hàm (video không lời, khoảng 3 phút 2 giây)." %}

## Ứng dụng

**Vật lý: rơi tự do.** Vận tốc $v(t)=9.8t$ (m/s). Quãng đường rơi trong 3 giây đầu: $\int_0^39.8t\,dt=\Big[4.9t^2\Big]_0^3=44.1$ m.

**Kinh tế: chi phí biên.** Với $C\'(q)=50-0.2q$, chi phí tăng thêm khi sản xuất từ 0 lên 100 sản phẩm là $C(100)-C(0)=\int_0^{100}(50-0.2q)\,dq=\Big[50q-0.1q^2\Big]_0^{100}=4000$ nghìn đồng, đúng như tổng giữa ở bài 04_01.

**Học máy và xác suất: hàm phân phối.** Nếu $X$ có hàm mật độ $p$, hàm phân phối $F(x)=P(X\le x)=\int_{-\infty}^xp(t)\,dt$ có $F\'=p$ (định lý 1). Ví dụ phân phối mũ (thời gian chờ) có $p(t)=\lambda e^{-\lambda t}$ với $t\ge0$, nên

$$P(X\le x)=\int_0^x\lambda e^{-\lambda t}\,dt=\Big[-e^{-\lambda t}\Big]_0^x=1-e^{-\lambda x}.$$

## Bài tập

**Cơ bản.**

1. Tính $\int_1^4\left(2x-\dfrac1{\sqrt x}\right)dx$ và $\int_0^{\pi/2}\cos x\,dx$.
2. Tính $\dfrac{d}{dx}\displaystyle\int_1^x\sqrt{1+t^3}\,dt$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\Big[x^2-2\sqrt x\Big]_1^4=(16-4)-(1-2)=13$; $\Big[\sin x\Big]_0^{\pi/2}=1$.
2. $\sqrt{1+x^3}$.

</details>

**Trung bình.**

3. Tính $\dfrac{d}{dx}\displaystyle\int_x^{x^3}e^{t^2}\,dt$.
4. Tìm hàm liên tục $f$ thoả $\int_0^xf(t)\,dt=x^2+\sin x$ với mọi $x$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $3x^2e^{x^6}-e^{x^2}$.
4. Đạo hàm hai vế: $f(x)=2x+\cos x$. (Kiểm tra tại $x=0$: hai vế đều bằng 0.)
{: start="3"}

</details>

**Nâng cao.**

5. Tính $\displaystyle\lim_{x\to0}\frac1x\int_0^x\cos(t^2)\,dt$.
6. Tính $\displaystyle\lim_{x\to0}\frac{\int_0^x\sin(t^2)\,dt}{x^3}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Đây là thương sai phân của $F(x)=\int_0^x\cos(t^2)\,dt$ tại 0, nên giới hạn là $F\'(0)=\cos0=1$.
6. Dạng $0/0$; L'Hôpital và định lý 1: $\displaystyle\lim\frac{\sin(x^2)}{3x^2}=\frac13$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính $\dfrac{d}{dx}\displaystyle\int_{\sin x}^{\cos x} \frac{dt}{1+t^4}$.
8. Tìm các điểm cực trị địa phương của hàm $F(x)=\displaystyle\int_0^x (t^2-3t+2)e^{-t}\,dt$.
9. Tính $\displaystyle\lim_{x\to 0} \frac{\int_0^x t\sin(t^2)\,dt}{x^4}$.
10. Tìm hàm khả vi $f(x)$ thoả mãn $f(x) = 2 + \displaystyle\int_0^x \frac{f(t)}{1+t^2}\,dt$ với mọi $x\in\mathbb{R}$.
11. Tính $\displaystyle\int_{-1}^2 \lvert x^2-1\rvert\,dx$.
12. Cho $f$ liên tục trên $\mathbb{R}$ và $g(x)=\displaystyle\int_0^x f(t)(x-t)\,dt$. Chứng minh $g'(x)=\displaystyle\int_0^x f(t)\,dt$ và $g''(x)=f(x)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Áp dụng quy tắc Leibniz: $-\dfrac{\sin x}{1+\cos^4 x} - \dfrac{\cos x}{1+\sin^4 x}$.
8. $F'(x)=(x-1)(x-2)e^{-x}$. Đạo hàm đổi dấu từ $+$ sang $-$ tại $x=1$ (cực đại địa phương) và từ $-$ sang $+$ tại $x=2$ (cực tiểu địa phương).
9. Áp dụng quy tắc L'Hôpital (dạng $0/0$): $\lim_{x\to 0}\dfrac{x\sin(x^2)}{4x^3}=\lim_{x\to 0}\dfrac{\sin(x^2)}{4x^2}=\dfrac{1}{4}$.
10. Ta có $f(0)=2$ và $f'(x)=\dfrac{f(x)}{1+x^2}$. Do đó $\dfrac{d}{dx}\big(f(x)e^{-\arctan x}\big)=0$, suy ra $f(x)=2e^{\arctan x}$.
11. Tách đoạn tại $x=1$: $\int_{-1}^1(1-x^2)\,dx + \int_1^2(x^2-1)\,dx = \dfrac{4}{3}+\dfrac{4}{3}=\dfrac{8}{3}$.
12. Viết $g(x)=x\int_0^x f(t)\,dt - \int_0^x tf(t)\,dt$. Đạo hàm cho $g'(x)=\int_0^x f(t)\,dt + xf(x) - xf(x) = \int_0^x f(t)\,dt$, suy ra $g''(x)=f(x)$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phần 1: với $f$ liên tục, $\dfrac{d}{dx}\int_a^xf(t)\,dt=f(x)$. Tích phân với cận trên thay đổi là một nguyên hàm.
- Phần 2: $\int_a^bf=G(b)-G(a)$ với mọi nguyên hàm $G$ của $f$ liên tục.
- Cận là hàm: $\frac{d}{dx}\int_{u}^{v}f=f(v)v\'-f(u)u\'$.
- Newton–Leibniz cần $f$ liên tục trên cả đoạn; nếu không, kết quả có thể sai hoàn toàn.
- Quãng đường là hiệu vị trí; tổng chi phí là hiệu chi phí; xác suất là hiệu hàm phân phối.
</div>
