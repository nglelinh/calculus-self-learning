---
layout: post
title: "Tích phân suy rộng"
chapter: '05'
order: 5
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Tích phân trên khoảng vô hạn và tích phân của hàm không bị chặn: định nghĩa qua giới hạn, tích phân p, tiêu chuẩn so sánh và hội tụ tuyệt đối."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa tích phân suy rộng loại 1 (cận vô hạn) và loại 2 (hàm không bị chặn) qua giới hạn;
- biết khi nào $\int_1^\infty x^{-p}\,dx$ và $\int_0^1x^{-p}\,dx$ hội tụ;
- xét hội tụ bằng tiêu chuẩn so sánh, so sánh giới hạn và hội tụ tuyệt đối;
- tính vận tốc thoát, giá trị hiện tại của dòng tiền vĩnh viễn và biến đổi Laplace của các hàm đơn giản.

</div>

## Vì sao cần bài này

Xác suất để thời gian chờ lớn hơn 10 phút là tích phân của hàm mật độ từ 10 đến vô cùng. Công để đưa một vệ tinh ra xa Trái Đất mãi mãi là tích phân lực hấp dẫn đến vô cùng. Ở bài 04_03 ta thấy $\int_{-1}^1\frac{dx}{x^2}$ cho kết quả vô lý vì hàm không bị chặn. Tích phân Riemann chỉ định nghĩa cho hàm bị chặn trên đoạn hữu hạn; bài này mở rộng nó bằng giới hạn.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích phân suy rộng).**

**Loại 1.** Nếu $f$ khả tích trên $[a,b]$ với mọi $b>a$:

$$\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^bf(x)\,dx .$$

Tương tự cho $\int_{-\infty}^b$. Với $\int_{-\infty}^\infty f$, chọn $c$ bất kỳ và yêu cầu cả $\int_{-\infty}^cf$ và $\int_c^\infty f$ cùng hội tụ.
**Loại 2.** Nếu $f$ khả tích trên $[a,c]$ với mọi $c<b$ nhưng không bị chặn gần $b$:

$$\int_a^bf(x)\,dx=\lim_{c\to b^-}\int_a^cf(x)\,dx .$$

Tương tự khi $f$ không bị chặn gần $a$, hoặc gần một điểm bên trong (khi đó tách tại điểm đó).

Nếu giới hạn tồn tại và hữu hạn, tích phân **hội tụ**; ngược lại, tích phân **phân kỳ**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $\int_0^\infty e^{-x}\,dx=\lim_{b\to\infty}\bigl(1-e^{-b}\bigr)=1$.
- $\int_{-\infty}^\infty\dfrac{dx}{1+x^2}=\lim_{b\to\infty}\arctan b-\lim_{a\to-\infty}\arctan a=\dfrac\pi2+\dfrac\pi2=\pi$.
- $\int_0^1\ln x\,dx=\lim_{c\to0^+}\Big[x\ln x-x\Big]_c^1=-1-\lim_{c\to0^+}(c\ln c-c)=-1$ (vì $c\ln c\to0$, bài 02_06).
- $\int_{-1}^1\dfrac{dx}{x^2}$: tách tại 0; $\int_0^1\dfrac{dx}{x^2}=\lim_{c\to0^+}\left(\dfrac1c-1\right)=\infty$. Phân kỳ.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai đầu vô hạn phải xét riêng.** $\int_{-b}^bx\,dx=0$ với mọi $b$, nhưng $\int_0^\infty x\,dx=\infty$, nên $\int_{-\infty}^\infty x\,dx$ phân kỳ. Giới hạn đối xứng $\lim_{b\to\infty}\int_{-b}^b$ gọi là giá trị chính Cauchy; nó không phải định nghĩa của tích phân suy rộng.
</div>

## Tích phân p

<div class="textbook-theorem" markdown="1">
**Định lý 1.**

- $\displaystyle\int_1^\infty\frac{dx}{x^p}$ hội tụ khi và chỉ khi $p>1$, và khi đó bằng $\dfrac1{p-1}$.
- $\displaystyle\int_0^1\frac{dx}{x^p}$ hội tụ khi và chỉ khi $p<1$, và khi đó bằng $\dfrac1{1-p}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $p\ne1$: $\int_1^bx^{-p}\,dx=\dfrac{b^{1-p}-1}{1-p}$. Khi $b\to\infty$, $b^{1-p}\to0$ nếu $p>1$ và $\to\infty$ nếu $p<1$. Với $p=1$: $\int_1^b\frac{dx}x=\ln b\to\infty$. Phần thứ hai tương tự với $\int_c^1x^{-p}\,dx=\dfrac{1-c^{1-p}}{1-p}$ khi $c\to0^+$: $c^{1-p}\to0$ khi và chỉ khi $p<1$; với $p=1$ được $-\ln c\to\infty$.
</div>

Nhớ: ở vô cùng, hàm phải giảm **nhanh hơn** $1/x$; gần 0, hàm phải tăng **chậm hơn** $1/x$. Hàm $1/x$ phân kỳ ở cả hai đầu.

## Tiêu chuẩn so sánh

<div class="textbook-theorem" markdown="1">
**Định lý 2 (So sánh).** Giả sử $0\le f(x)\le g(x)$ với $x\ge a$, và $f,g$ khả tích trên mọi $[a,b]$.

- Nếu $\int_a^\infty g$ hội tụ thì $\int_a^\infty f$ hội tụ.
- Nếu $\int_a^\infty f$ phân kỳ thì $\int_a^\infty g$ phân kỳ.

**Định lý 3 (So sánh giới hạn).** Nếu $f,g>0$ và $\displaystyle\lim_{x\to\infty}\frac{f(x)}{g(x)}=L\in(0,\infty)$ thì $\int_a^\infty f$ và $\int_a^\infty g$ cùng hội tụ hoặc cùng phân kỳ.

**Định lý 4 (Hội tụ tuyệt đối).** Nếu $\int_a^\infty\lvert f\rvert$ hội tụ thì $\int_a^\infty f$ hội tụ.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (định lý 2).** $F(b)=\int_a^bf$ là hàm tăng theo $b$ vì $f\ge0$, và $F(b)\le\int_a^bg\le\int_a^\infty g$. Một hàm tăng và bị chặn trên có giới hạn hữu hạn khi $b\to\infty$ (tính đầy đủ của $\mathbb R$, bài 00_01). Phần thứ hai là phản đảo của phần thứ nhất.
</div>

Định lý 3 suy ra từ định lý 2: với $x$ đủ lớn, $\tfrac L2g\le f\le2Lg$. Định lý 4: $0\le f+\lvert f\rvert\le2\lvert f\rvert$, áp dụng định lý 2 rồi trừ đi $\int\lvert f\rvert$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.**

- $\int_1^\infty e^{-x^2}\,dx$ hội tụ: với $x\ge1$, $e^{-x^2}\le e^{-x}$ và $\int_1^\infty e^{-x}$ hội tụ.
- $\int_1^\infty\dfrac{1+\sin^2x}x\,dx$ phân kỳ: hàm $\ge\dfrac1x$.
- $\int_1^\infty\dfrac{dx}{\sqrt{x^3+1}}$ hội tụ: so sánh giới hạn với $x^{-3/2}$ ($p=\tfrac32>1$), tỉ số dần về 1.
- $\int_1^\infty\dfrac{\sin x}{x^2}\,dx$ hội tụ tuyệt đối: $\left\lvert\dfrac{\sin x}{x^2}\right\rvert\le\dfrac1{x^2}$.
</div>

{% include interactive-frame.html path="interactives/chapter05/improper-integral.html" title="Tích phân suy rộng của 1/xᵖ" description="Kéo cận ra xa và kéo p qua ngưỡng 1." height="680px" %}

## Video ngắn

{% include reel.html src="gabriel-horn.mp4" caption="Sừng Gabriel: thể tích hữu hạn bằng π nhưng diện tích mặt vô hạn, cùng lời giải nghịch lý lớp sơn; vì sao thể tích bằng π (lát đĩa π/x²), ranh giới p = 1 của họ 1/x^p, sừng béo hơn y = 1/√x có thể tích vô hạn, ln X lớn cực chậm (diện tích 100 cần X ≈ 8 triệu), và chuỗi điều hòa, họ hàng của ∫ dx/x (video không lời, khoảng 3 phút 12 giây)." %}

## Ứng dụng

**Vật lý: vận tốc thoát.** Công để đưa vật khối lượng $m$ từ mặt đất (bán kính $R$) ra vô cùng là

$$W=\int_R^\infty\frac{GMm}{r^2}\,dr=\frac{GMm}R .$$

Cho động năng $\tfrac12mv^2=W$ và dùng $g=GM/R^2$: $v=\sqrt{2gR}=\sqrt{2\cdot9.8\cdot6.37\cdot10^6}\approx11.2$ km/s.

**Kinh tế: dòng tiền vĩnh viễn.** Một trái phiếu vĩnh viễn trả $R=100$ triệu đồng/năm, lãi suất liên tục $r=8\%$: $PV=\int_0^\infty Re^{-rt}\,dt=\dfrac Rr=1250$ triệu đồng. So với 688.3 triệu cho 10 năm (bài 05_01).

**Kỹ thuật: biến đổi Laplace.** $\mathcal L\lbrace f\rbrace(s)=\int_0^\infty e^{-st}f(t)\,dt$. Ví dụ $\mathcal L\lbrace e^{at}\rbrace(s)=\int_0^\infty e^{-(s-a)t}\,dt=\dfrac1{s-a}$, hội tụ khi $s>a$. Khoá Phương trình vi phân dùng phép biến đổi này để giải phương trình tuyến tính.

**Học máy và xác suất.** Mật độ phải có $\int_{-\infty}^\infty p=1$, một tích phân suy rộng. Phân phối Cauchy $p(x)=\dfrac1{\pi(1+x^2)}$ thoả điều kiện này (ví dụ 1), nhưng $\int_{-\infty}^\infty\lvert x\rvert p(x)\,dx$ phân kỳ (so sánh giới hạn với $1/x$): phân phối Cauchy không có kỳ vọng, nên trung bình mẫu của nó không hội tụ.

## Bài tập

**Cơ bản.**

1. Tính $\int_1^\infty\dfrac{dx}{x^3}$ và $\int_0^1\dfrac{dx}{\sqrt x}$.
2. Tính $\int_0^\infty xe^{-x^2}\,dx$. Xét hội tụ của $\int_2^\infty\dfrac{dx}{x\ln x}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\tfrac12$; $2$.
2. $\Big[-\tfrac12e^{-x^2}\Big]_0^\infty=\tfrac12$. $\int_2^b\dfrac{dx}{x\ln x}=\ln\ln b-\ln\ln2\to\infty$: phân kỳ.

</details>

**Trung bình.**

3. Xét hội tụ: $\int_1^\infty\dfrac{dx}{x^2+\sqrt x}$ và $\int_1^\infty\dfrac{2+\cos x}{\sqrt x}\,dx$.
4. Tính $\displaystyle\int_0^\infty\frac{dx}{\sqrt x\,(1+x)}$ (tích phân suy rộng ở cả hai đầu).
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Hội tụ, vì hàm $\le\tfrac1{x^2}$. Phân kỳ, vì hàm $\ge\tfrac1{\sqrt x}$ ($p=\tfrac12$).
4. $u=\sqrt x$, $dx=2u\,du$: $\int_0^\infty\dfrac{2\,du}{1+u^2}=\pi$.
{: start="3"}

</details>

**Nâng cao.**

5. Với giá trị nào của $p$ thì $\int_2^\infty\dfrac{dx}{x(\ln x)^p}$ hội tụ?
6. Chứng minh $\mathcal L\lbrace t\rbrace(s)=\int_0^\infty te^{-st}\,dt=\dfrac1{s^2}$ với $s>0$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $u=\ln x$ đưa về $\int_{\ln2}^\infty\dfrac{du}{u^p}$: hội tụ khi và chỉ khi $p>1$.
6. Từng phần với $u=t$ (như phần kỳ vọng của phân phối mũ ở bài 05_02), dùng $be^{-sb}\to0$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính $\displaystyle\int_0^\infty \frac{dx}{(1+x^2)^2}$ và $\displaystyle\int_0^1 \ln x\,dx$.
8. Xét sự hội tụ của $\displaystyle\int_0^\infty \frac{\sin^2 x}{x^2}\,dx$.
9. Tìm tất cả các giá trị $\alpha\in\mathbb{R}$ để tích phân $\displaystyle\int_0^1 \frac{dx}{x^\alpha (1-x)^{1-\alpha}}$ hội tụ.
10. Chứng minh $\displaystyle\int_1^\infty \frac{\sin x}{x}\,dx$ hội tụ (bán hội tụ), nhưng không hội tụ tuyệt đối.
11. Tính giá trị chính Cauchy của $\displaystyle\int_{-1}^2 \frac{dx}{x}$ và giải thích vì sao tích phân suy rộng thông thường phân kỳ.
12. Tính $\displaystyle\int_0^\infty e^{-ax}\cos(bx)\,dx$ với $a>0$, $b\in\mathbb{R}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) $\left[\dfrac{x}{2(1+x^2)}+\dfrac{1}{2}\arctan x\right]_0^\infty = \dfrac{\pi}{4}$. (b) $\lim_{\varepsilon\to 0^+}[x\ln x - x]_\varepsilon^1 = -1$.
8. Tại $x=0$, $\lim_{x\to 0}\dfrac{\sin^2 x}{x^2}=1$ (khả triển liên tục). Trên $[1,\infty)$, $0\le\dfrac{\sin^2 x}{x^2}\le\dfrac{1}{x^2}$ nên hội tụ.
9. Tại $x=0^+$ cần $\alpha<1$; tại $x=1^-$ cần $1-\alpha<1 \iff \alpha>0$. Vậy hội tụ khi và chỉ khi $0<\alpha<1$.
10. Tích phân từng phần: $\int_1^B\dfrac{\sin x}{x}\,dx = \left[-\dfrac{\cos x}{x}\right]_1^B - \int_1^B\dfrac{\cos x}{x^2}\,dx$, hội tụ khi $B\to\infty$. Tuy nhiên $\int_{k\pi}^{(k+1)\pi}\dfrac{\lvert\sin x\rvert}{x}\,dx \ge \dfrac{2}{(k+1)\pi}$, nên không hội tụ tuyệt đối.
11. Tích phân thông thường phân kỳ vì $\int_0^2\dfrac{dx}{x}=\infty$. Giá trị chính Cauchy: $\lim_{\varepsilon\to 0^+}\left(\int_{-1}^{-\varepsilon}\dfrac{dx}{x}+\int_{\varepsilon}^2\dfrac{dx}{x}\right)=\ln 2$.
12. Tích phân từng phần hai lần cho nguyên hàm $\dfrac{e^{-ax}(b\sin bx - a\cos bx)}{a^2+b^2}$; với $a>0$, giá trị là $\dfrac{a}{a^2+b^2}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tích phân suy rộng là giới hạn của tích phân thường khi cận dần ra vô cùng hoặc dần tới điểm hàm không bị chặn.
- $\int_1^\infty x^{-p}$ hội tụ khi $p>1$; $\int_0^1x^{-p}$ hội tụ khi $p<1$.
- So sánh với $x^{-p}$ hoặc $e^{-x}$; so sánh giới hạn cho các hàm "cùng cỡ"; hội tụ tuyệt đối kéo theo hội tụ.
- $\int_{-\infty}^\infty$ cần cả hai nửa hội tụ; giới hạn đối xứng không đủ.
- Ứng dụng: vận tốc thoát, dòng tiền vĩnh viễn, biến đổi Laplace, chuẩn hoá mật độ.
</div>
