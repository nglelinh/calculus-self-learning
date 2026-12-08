---
layout: post
title: "Tích phân Gauss và hàm Gamma"
chapter: '05'
order: 6
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Hàm Gamma mở rộng giai thừa, công thức Γ(s+1) = sΓ(s), tích phân Gauss ∫e^{-x²}dx = √π và việc chuẩn hoá phân phối chuẩn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa hàm Gamma và chứng minh nó hội tụ với $s>0$;
- chứng minh $\Gamma(s+1)=s\Gamma(s)$ và $\Gamma(n)=(n-1)!$;
- dùng tích phân Gauss $\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi$ (chứng minh ở chương 13) để tính $\Gamma(\tfrac12)$ và chuẩn hoá phân phối chuẩn;
- đưa các tích phân dạng $\int_0^\infty x^ne^{-ax}\,dx$, $\int_0^\infty x^ne^{-x^2}\,dx$ về hàm Gamma.

</div>

## Vì sao cần bài này

Hàm mật độ của phân phối chuẩn là $\dfrac1{\sqrt{2\pi}}e^{-x^2/2}$. Hằng số $\sqrt{2\pi}$ ở đâu ra? Hàm $e^{-x^2}$ không có nguyên hàm sơ cấp (bài 04_04), nhưng tích phân trên cả trục số lại tính đúng được. Tương tự, $n!$ chỉ định nghĩa cho số nguyên, nhưng thống kê cần "$(\tfrac12)!$". Cả hai câu hỏi dẫn đến cùng một họ tích phân suy rộng.

## Hàm Gamma

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm Gamma).** Với $s>0$,

$$\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx .$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Tích phân $\Gamma(s)$ hội tụ với mọi $s>0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tách tại 1. Trên $(0,1]$: $0<x^{s-1}e^{-x}\le x^{s-1}=\dfrac1{x^{1-s}}$, và $1-s<1$, nên hội tụ theo định lý 1 bài 05_05. Trên $[1,\infty)$: $x^{s-1}e^{-x/2}\to0$ khi $x\to\infty$ (hàm mũ thắng lũy thừa, bài 02_06), nên có $C$ để $x^{s-1}e^{-x/2}\le C$, tức $x^{s-1}e^{-x}\le Ce^{-x/2}$; tích phân $\int_1^\infty Ce^{-x/2}$ hội tụ. Áp dụng tiêu chuẩn so sánh.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hàm Gamma mở rộng giai thừa).** $\Gamma(1)=1$ và $\Gamma(s+1)=s\,\Gamma(s)$ với $s>0$. Do đó $\Gamma(n)=(n-1)!$ với mọi số nguyên dương $n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\Gamma(1)=\int_0^\infty e^{-x}\,dx=1$. Từng phần với $u=x^s$, $dv=e^{-x}dx$ trên $[c,b]$ rồi cho $c\to0^+$, $b\to\infty$:

$$\Gamma(s+1)=\Big[-x^se^{-x}\Big]_0^\infty+s\int_0^\infty x^{s-1}e^{-x}\,dx=0+s\,\Gamma(s),$$

vì $b^se^{-b}\to0$ và $c^s\to0$. Quy nạp: $\Gamma(n)=(n-1)\Gamma(n-1)=\dots=(n-1)!\,\Gamma(1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $a>0$, đổi biến $t=ax$:

$$\int_0^\infty x^ne^{-ax}\,dx=\frac1{a^{n+1}}\int_0^\infty t^ne^{-t}\,dt=\frac{\Gamma(n+1)}{a^{n+1}}=\frac{n!}{a^{n+1}} .$$

Ví dụ $\int_0^\infty x^3e^{-2x}\,dx=\dfrac{3!}{2^4}=\dfrac38$.
</div>

## Tích phân Gauss

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Tích phân Gauss).**

$$\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi,\qquad\int_0^\infty e^{-x^2}\,dx=\frac{\sqrt\pi}2 .$$

</div>

Tích phân hội tụ (ví dụ 2 bài 05_05). Giá trị $\sqrt\pi$ được chứng minh ở chương 13 bằng một mẹo: bình phương tích phân thành tích phân kép trên mặt phẳng rồi chuyển sang toạ độ cực. Bài 04_05 đã kiểm tra bằng số: $\int_0^1e^{-x^2}\,dx\approx0.7468$, và phần còn lại $\int_1^\infty$ khoảng $0.1394$, tổng $0.8862\approx\sqrt\pi/2$.

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($\Gamma(\frac12)$).** Đổi biến $x=u^2$, $dx=2u\,du$:

$$\Gamma\left(\tfrac12\right)=\int_0^\infty x^{-1/2}e^{-x}\,dx=\int_0^\infty\frac1ue^{-u^2}\,2u\,du=2\int_0^\infty e^{-u^2}\,du=\sqrt\pi .$$

Từ đó $\Gamma(\tfrac32)=\tfrac12\sqrt\pi$, $\Gamma(\tfrac52)=\tfrac32\cdot\tfrac12\sqrt\pi=\tfrac34\sqrt\pi$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $\int_0^\infty x^2e^{-x^2}\,dx$. Đặt $t=x^2$, $x=\sqrt t$, $dx=\dfrac{dt}{2\sqrt t}$:

$$\int_0^\infty t\,e^{-t}\frac{dt}{2\sqrt t}=\frac12\int_0^\infty t^{1/2}e^{-t}\,dt=\frac12\Gamma\left(\tfrac32\right)=\frac{\sqrt\pi}4 .$$

Tổng quát: $\int_0^\infty x^ne^{-x^2}\,dx=\tfrac12\Gamma\left(\tfrac{n+1}2\right)$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Công thức Stirling.** Với $n$ lớn, $n!=\Gamma(n+1)\approx\sqrt{2\pi n}\left(\dfrac ne\right)^n$. Với $n=10$: $3\,598\,696$ so với $10!=3\,628\,800$, sai 0.83%. Công thức này cũng chứng minh được từ tích phân Gamma và tích phân Gauss.
</div>

## Ứng dụng

**Học máy và xác suất: phân phối chuẩn.** Đổi biến $x=\mu+\sigma\sqrt2\,u$ trong định lý 3:

$$\int_{-\infty}^\infty e^{-(x-\mu)^2/(2\sigma^2)}\,dx=\sigma\sqrt{2\pi} .$$

Vậy $p(x)=\dfrac1{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)}$ có tổng xác suất bằng 1. Hằng số chuẩn hoá này xuất hiện trong hàm mất mát log-likelihood của hồi quy tuyến tính, trong mô hình hỗn hợp Gauss, và trong VAE.

**Thống kê: phân phối Gamma.** Thời gian chờ đến sự kiện thứ $k$ trong một dòng sự kiện ngẫu nhiên có mật độ $p(x)=\dfrac{x^{k-1}e^{-x/\theta}}{\Gamma(k)\,\theta^k}$, $x>0$. Ví dụ 1 cho $\int_0^\infty p=1$ và kỳ vọng $k\theta$ (bài tập 6). Phân phối khi bình phương là trường hợp riêng $\theta=2$, $k=\tfrac\nu2$, nên cần $\Gamma$ tại nửa số nguyên.

**Vật lý: phân bố Maxwell.** Tốc độ phân tử khí có mật độ tỉ lệ với $v^2e^{-av^2}$. Hằng số chuẩn hoá và tốc độ trung bình cần $\int_0^\infty v^2e^{-av^2}\,dv=\dfrac{\sqrt\pi}{4a^{3/2}}$ và $\int_0^\infty v^3e^{-av^2}\,dv=\dfrac1{2a^2}$, đều suy từ ví dụ 3 bằng đổi biến.

## Bài tập

**Cơ bản.**

1. Tính $\Gamma(5)$ và $\Gamma(\tfrac72)$.
2. Tính $\int_0^\infty x^4e^{-x}\,dx$ và $\int_0^\infty\sqrt x\,e^{-x}\,dx$.

<details markdown="1">
<summary>Đáp án</summary>

1. $4!=24$; $\tfrac52\cdot\tfrac32\cdot\tfrac12\sqrt\pi=\tfrac{15}8\sqrt\pi\approx3.323$.
2. $\Gamma(5)=24$; $\Gamma(\tfrac32)=\tfrac{\sqrt\pi}2\approx0.886$.

</details>

**Trung bình.**

3. Tính $\int_0^\infty e^{-x^2/2}\,dx$ và $\int_0^\infty x^3e^{-x^2}\,dx$.
4. Chứng minh $\int_0^1\left(\ln\dfrac1x\right)^n\,dx=n!$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $x=\sqrt2u$: $\sqrt2\cdot\tfrac{\sqrt\pi}2=\sqrt{\tfrac\pi2}\approx1.2533$. $\tfrac12\Gamma(2)=\tfrac12$.
4. Đặt $x=e^{-t}$, $dx=-e^{-t}dt$, $x:0\to1$ ứng với $t:\infty\to0$: được $\int_0^\infty t^ne^{-t}\,dt=\Gamma(n+1)=n!$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh biến chuẩn tắc $Z$ có $E[Z^2]=\dfrac1{\sqrt{2\pi}}\int_{-\infty}^\infty x^2e^{-x^2/2}\,dx=1$.
6. Chứng minh phân phối Gamma ở phần ứng dụng có tổng xác suất 1 và kỳ vọng $k\theta$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Hàm chẵn: $\tfrac2{\sqrt{2\pi}}\int_0^\infty x^2e^{-x^2/2}\,dx$. Đặt $x=\sqrt2u$ và dùng ví dụ 3: $\tfrac2{\sqrt{2\pi}}\cdot2\sqrt2\cdot\tfrac{\sqrt\pi}4=1$.
6. Đặt $t=x/\theta$: $\int_0^\infty p=\tfrac{\Gamma(k)}{\Gamma(k)}=1$ và $\int_0^\infty xp=\theta\tfrac{\Gamma(k+1)}{\Gamma(k)}=k\theta$.
{: start="5"}

</details>

## Bài tập tổng hợp Demidovich (Chương 5)

Tuyển chọn $10$ bài tập Kỹ thuật Tính tích phân từ Demidovich (Chương 4 & Chương 5, §3):

1. Tính $\int \dfrac{x\,dx}{x^4 + 1}$.
2. Tính $\int \dfrac{dx}{x^2 - 5x + 6}$.
3. Tính $\int \dfrac{dx}{\sin x}$.
4. Tính $\int \sqrt{a^2 - x^2}\,dx$.
5. Tính $\int \arctan x\,dx$.
6. Tính $\int \dfrac{\ln x}{x^2}\,dx$.
7. Tính $\int \sin^3 x \cos^2 x\,dx$.
8. Tính tích phân suy rộng $\int_0^\infty x e^{-x}\,dx$.
9. Xét sự hội tụ của $\int_1^\infty \dfrac{dx}{x^p}$ theo tham số $p$.
10. Tính tích phân suy rộng loại II: $\int_0^1 \dfrac{dx}{\sqrt{1 - x^2}}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 5)</summary>

1. $\tfrac{1}{2}\arctan(x^2) + C$.
2. $\ln\left\lvert\dfrac{x-3}{x-2}\right\rvert + C$.
3. $\ln\left\lvert\tan\dfrac{x}{2}\right\rvert + C$.
4. $\tfrac{x}{2}\sqrt{a^2-x^2} + \tfrac{a^2}{2}\arcsin\dfrac{x}{a} + C$.
5. $x\arctan x - \tfrac{1}{2}\ln(1+x^2) + C$.
6. $-\dfrac{\ln x + 1}{x} + C$.
7. $-\dfrac{\cos^3 x}{3} + \dfrac{\cos^5 x}{5} + C$.
8. $1$.
9. Hội tụ khi $p > 1$, phân kỳ khi $p \le 1$.
10. $\dfrac{\pi}{2}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx$ hội tụ với $s>0$, $\Gamma(s+1)=s\Gamma(s)$, $\Gamma(n)=(n-1)!$.
- $\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi$ (chứng minh ở chương 13), $\Gamma(\tfrac12)=\sqrt\pi$.
- $\int_0^\infty x^ne^{-ax}\,dx=\dfrac{n!}{a^{n+1}}$, $\int_0^\infty x^ne^{-x^2}\,dx=\tfrac12\Gamma\left(\tfrac{n+1}2\right)$.
- Hằng số $\sigma\sqrt{2\pi}$ của phân phối chuẩn và $\Gamma(k)\theta^k$ của phân phối Gamma đều đến từ các tích phân này.
</div>
