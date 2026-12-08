---
layout: post
title: "Giới hạn cơ bản, vô cùng bé và vô cùng lớn"
chapter: '01'
order: 4
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Chứng minh sin x / x tiến tới 1, giới hạn (1 + 1/x)^x = e, vô cùng bé tương đương, ký hiệu o và O, và cách thay tương đương khi tính giới hạn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chứng minh $\lim_{x\to0}\dfrac{\sin x}x=1$ bằng định lý kẹp;
- dùng $\lim_{x\to\infty}\left(1+\tfrac1x\right)^x=e$ cho các dạng $1^\infty$;
- so sánh hai vô cùng bé bằng ký hiệu $\sim$, $o$, $O$;
- thay vô cùng bé tương đương trong tích và thương, và biết vì sao không được thay trong tổng.

</div>

## Vì sao cần bài này

Phương trình con lắc đơn là $\theta\'\'=-\tfrac gL\sin\theta$. Sách vật lý phổ thông thay $\sin\theta$ bằng $\theta$ và được dao động điều hoà với chu kỳ $2\pi\sqrt{L/g}$. Phép thay đó đúng đến mức nào? Với $\theta=10^\circ\approx0{,}17453$ rad, $\sin\theta\approx0{,}17365$, sai lệch khoảng $0{,}5\%$. Lý do sâu xa là $\sin\theta/\theta\to1$ khi $\theta\to0$: hai đại lượng là *vô cùng bé tương đương*. Bài này chứng minh giới hạn đó và xây dựng cách tính dựa trên nó.

## Giới hạn sin x / x

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $\displaystyle\lim_{x\to0}\frac{\sin x}{x}=1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét $0<x<\tfrac\pi2$ trên đường tròn đơn vị tâm $O$, $A=(1,0)$, $P=(\cos x,\sin x)$, và $T=(1,\tan x)$ là giao của tia $OP$ với tiếp tuyến tại $A$. So sánh ba diện tích: tam giác $OAP$ nằm trong hình quạt $OAP$, hình quạt nằm trong tam giác $OAT$. Do đó

$$\frac{\sin x}2<\frac x2<\frac{\tan x}2 .$$

Chia cho $\tfrac{\sin x}2>0$ rồi nghịch đảo: $\cos x<\dfrac{\sin x}x<1$. Khi $x\to0^+$, $\cos x\to1$, nên theo định lý kẹp $\tfrac{\sin x}x\to1$. Hàm $\tfrac{\sin x}x$ chẵn nên giới hạn trái cũng bằng 1.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $\lim_{x\to0}\dfrac{\sin3x}{x}=\lim_{x\to0}3\cdot\dfrac{\sin 3x}{3x}=3$.
- $\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\lim_{x\to0}\dfrac{2\sin^2(x/2)}{x^2}=\lim_{x\to0}\dfrac12\left(\dfrac{\sin(x/2)}{x/2}\right)^2=\dfrac12$.
</div>

## Số e

<div class="textbook-theorem" markdown="1">
**Định lý 2.** $\displaystyle\lim_{x\to\infty}\left(1+\frac1x\right)^x=e\approx2{,}71828$, và tương đương $\displaystyle\lim_{t\to0}(1+t)^{1/t}=e$.
</div>

Chương 7 chứng minh dãy $\left(1+\tfrac1n\right)^n$ tăng và bị chặn trên (dùng bất đẳng thức Bernoulli), nên hội tụ; giới hạn đó được *định nghĩa* là $e$. Ở đây ta dùng kết quả.

Hệ quả (dùng tính liên tục của $\ln$ và $e^x$, bài 01_05):

$$
\lim_{x\to0}\frac{\ln(1+x)}x=\lim_{x\to0}\ln(1+x)^{1/x}=\ln e=1,\qquad \lim_{x\to0}\frac{e^x-1}x=1 .
$$

Giới hạn thứ hai có được bằng cách đặt $t=e^x-1$, khi đó $x=\ln(1+t)$ và $\dfrac{e^x-1}x=\dfrac t{\ln(1+t)}\to1$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $\lim_{x\to\infty}\left(1+\dfrac2x\right)^x$.

Đặt $u=x/2$: $\left(1+\tfrac2x\right)^x=\left[\left(1+\tfrac1u\right)^u\right]^2\to e^2\approx7{,}389$. Tổng quát: $\left(1+\tfrac ax\right)^x\to e^a$.
</div>

## Vô cùng bé và vô cùng lớn

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** Hàm $\alpha(x)$ là *vô cùng bé* (VCB) khi $x\to a$ nếu $\lim_{x\to a}\alpha(x)=0$; là *vô cùng lớn* nếu $\lvert\alpha(x)\rvert\to\infty$. Với hai VCB $\alpha,\beta$ khi $x\to a$:

- $\alpha\sim\beta$ (*tương đương*) nếu $\lim\dfrac\alpha\beta=1$;
- $\alpha=o(\beta)$ ($\alpha$ là VCB *bậc cao hơn* $\beta$) nếu $\lim\dfrac\alpha\beta=0$;
- $\alpha=O(\beta)$ nếu $\left\lvert\dfrac\alpha\beta\right\rvert$ bị chặn gần $a$.
</div>

Các tương đương khi $x\to0$ suy ra từ phần trên:

| VCB | tương đương |
|---|---|
| $\sin x$, $\tan x$, $\arcsin x$, $\arctan x$ | $x$ |
| $1-\cos x$ | $\tfrac{x^2}2$ |
| $\ln(1+x)$, $e^x-1$ | $x$ |
| $(1+x)^\alpha-1$ | $\alpha x$ |

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Thay tương đương).** Nếu $\alpha\sim\alpha_1$ và $\beta\sim\beta_1$ khi $x\to a$, thì $\lim\dfrac{\alpha}{\beta}=\lim\dfrac{\alpha_1}{\beta_1}$ (nếu vế phải tồn tại).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $\dfrac\alpha\beta=\dfrac\alpha{\alpha_1}\cdot\dfrac{\alpha_1}{\beta_1}\cdot\dfrac{\beta_1}\beta$. Thừa số đầu và cuối tiến tới 1, nên theo quy tắc tích, giới hạn bằng $\lim\dfrac{\alpha_1}{\beta_1}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.**

- $\lim_{x\to0}\dfrac{\sin3x}{\tan5x}=\lim_{x\to0}\dfrac{3x}{5x}=\dfrac35$.
- $\lim_{x\to0}\dfrac{1-\cos4x}{x\sin x}=\lim_{x\to0}\dfrac{(4x)^2/2}{x\cdot x}=8$.
- $\lim_{x\to0}\dfrac{\ln(1+2x)}{e^{3x}-1}=\dfrac{2x}{3x}=\dfrac23$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý: không thay tương đương trong hiệu.** Với $\lim_{x\to0}\dfrac{\tan x-\sin x}{x^3}$, nếu thay $\tan x\sim x$ và $\sin x\sim x$ thì tử bằng 0, ra kết quả sai là 0. Cách đúng: $\tan x-\sin x=\tan x\,(1-\cos x)\sim x\cdot\dfrac{x^2}2$, nên giới hạn bằng $\dfrac12$. Máy tính với $x=0{,}01$ cho $0{,}500013$.
</div>

## Video ngắn

{% include reel.html src="squeeze-sinx-over-x.mp4" caption="Kẹp sin x / x: ba diện tích trên đường tròn đơn vị lồng nhau cho cos x < sin x / x < 1, cả hai đầu kẹp cùng về 1 khi x → 0; kẹp hàm dao động x · sin(1/x), dùng kết quả để có (1 − cos x)/x² → 1/2, kẹp ở vô cùng sin x / x → 0, sai số sin x ≈ x cỡ x³/6, và hệ quả tan x / x → 1 (video không lời, khoảng 3 phút 10 giây)." %}

## Ứng dụng

**Vật lý: xấp xỉ góc nhỏ.** $\sin\theta=\theta+o(\theta)$ khi $\theta\to0$. Với $\theta=0{,}1$ rad, $\theta-\sin\theta\approx0{,}000167$, sai số tương đối $0{,}17\%$. Bài 08 sẽ cho ước lượng chính xác hơn: $\theta-\sin\theta\approx\theta^3/6$.

**Kinh tế: lãi kép liên tục.** Gửi 1 đồng với lãi suất năm $r$, ghép lãi $n$ lần mỗi năm, sau một năm được $\left(1+\tfrac rn\right)^n$. Khi $n\to\infty$, theo Ví dụ 2 số tiền tiến tới $e^r$. Với $r=10\%$:

| ghép lãi | hằng năm | hằng tháng | hằng ngày | liên tục |
|---|---|---|---|---|
| số tiền | 1,1 | 1,104713 | 1,105156 | $e^{0{,}1}\approx1{,}105171$ |

Ghép lãi dày hơn có lợi hơn, nhưng lợi ích bị chặn bởi $e^r$.

## Bài tập

**Mức cơ bản.**

1. Tính $\lim_{x\to0}\dfrac{\tan 2x}{x}$.
2. Tính $\lim_{x\to\infty}\left(1-\dfrac3x\right)^x$.

<details markdown="1">
<summary>Đáp án</summary>

1. $2$.
2. $e^{-3}$.

</details>

**Mức vận dụng.**

3. Tính $\lim_{x\to0}\dfrac{\sqrt{1+x}-1}{\sin x}$.
4. Tính $\lim_{x\to0}(1+\sin x)^{1/x}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\sqrt{1+x}-1\sim\tfrac x2$, $\sin x\sim x$, nên giới hạn bằng $\tfrac12$.
4. $\ln$ của biểu thức là $\dfrac{\ln(1+\sin x)}x\sim\dfrac{\sin x}x\to1$, nên giới hạn bằng $e$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Tính $\lim_{x\to0}\dfrac{x-\sin x}{x^3}$ bằng cách dùng $\sin x=3\sin\tfrac x3-4\sin^3\tfrac x3$. (Đáp số sẽ được kiểm tra lại bằng Taylor ở chương 8.)
6. Chứng minh: nếu $\alpha\sim\beta$ khi $x\to a$ thì $\alpha-\beta=o(\beta)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Chấp nhận giới hạn $L$ tồn tại. Viết $x-\sin x=3\left(\tfrac x3-\sin\tfrac x3\right)+4\sin^3\tfrac x3$ rồi chia cho $x^3$: số hạng đầu tiến tới $\tfrac L9$, số hạng sau tiến tới $\tfrac4{27}$. Vậy $L=\tfrac L9+\tfrac4{27}$, tức $L=\tfrac16$.
6. $\dfrac{\alpha-\beta}\beta=\dfrac\alpha\beta-1\to0$.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tính $\lim_{x\to 0}\dfrac{1 - \cos 4x}{x\sin 2x}$.
8. Tính $\lim_{x\to 0}\dfrac{\ln(1 + 3x^2)}{e^{2x^2} - 1}$.
9. Tính $\lim_{x\to +\infty}\left(\dfrac{x + 2}{x - 1}\right)^{2x + 1}$.
10. Tính $\lim_{x\to 0}\dfrac{\sqrt[3]{1 + x} - \sqrt{1 - x}}{x}$.
11. Tính $\lim_{x\to 0}\dfrac{\tan x - \sin x}{x^3}$.
12. So sánh bậc vô cùng bé của $f(x) = \sqrt{1 + x^2} - 1$ và $g(x) = 1 - \cos x$ khi $x \to 0$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $1 - \cos 4x \sim \tfrac{(4x)^2}{2} = 8x^2$ và $x\sin 2x \sim 2x^2$, nên giới hạn bằng $4$.
8. $\ln(1 + 3x^2) \sim 3x^2$ và $e^{2x^2} - 1 \sim 2x^2$, nên giới hạn bằng $\dfrac{3}{2}$.
9. Viết $\dfrac{x+2}{x-1} = 1 + \dfrac{3}{x-1}$. Số mũ nhân phần dư là $(2x+1)\dfrac{3}{x-1} \to 6$, nên giới hạn bằng $e^6$.
10. Thêm bớt $1$: $\dfrac{\sqrt[3]{1+x} - 1}{x} + \dfrac{1 - \sqrt{1-x}}{x} \to \dfrac{1}{3} + \dfrac{1}{2} = \dfrac{5}{6}$.
11. $\tan x - \sin x = \tan x(1 - \cos x) \sim x \cdot \dfrac{x^2}{2} = \dfrac{x^3}{2}$, nên giới hạn bằng $\dfrac{1}{2}$.
12. $f(x) = \dfrac{x^2}{\sqrt{1 + x^2} + 1} \sim \dfrac{x^2}{2}$ và $g(x) \sim \dfrac{x^2}{2}$, suy ra $\lim_{x\to 0}\dfrac{f(x)}{g(x)} = 1$: hai vô cùng bé tương đương ($f \sim g$), cùng bậc $2$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Dạng $1^\infty$ và khử căn bậc $n$

Trong tuyển tập kinh điển của B. P. Demidovich (*Problems in Mathematical Analysis*, Chương 1, §3), hai kỹ thuật giới hạn xuất hiện xuyên suốt là **công thức $1^\infty$ tổng quát** và **đặt ẩn phụ khử căn bậc cao**.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.**
1. Tính $L = \lim_{x\to\infty}\left(\dfrac{x+a}{x+b}\right)^x$. Viết $\dfrac{x+a}{x+b} = 1 + \dfrac{a-b}{x+b}$, suy ra:
   $$L = \exp\left(\lim_{x\to\infty} x \cdot \frac{a-b}{x+b}\right) = e^{a-b}.$$
2. Tính $\lim_{x\to 1}\dfrac{\sqrt[3]{x}-1}{\sqrt{x}-1}$. Đặt $x = t^6$ ($t \to 1$):
   $$\lim_{t\to 1}\frac{t^2 - 1}{t^3 - 1} = \lim_{t\to 1}\frac{(t-1)(t+1)}{(t-1)(t^2+t+1)} = \frac{2}{3}.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\dfrac{\sin x}x\to1$ (kẹp bằng diện tích), $\left(1+\tfrac1x\right)^x\to e$, $\dfrac{\ln(1+x)}x\to1$, $\dfrac{e^x-1}x\to1$.
- VCB tương đương: $\sin x\sim\tan x\sim\ln(1+x)\sim e^x-1\sim x$, $1-\cos x\sim\tfrac{x^2}2$.
- Được thay tương đương trong tích và thương; không thay trong tổng, hiệu.
- Dạng $1^\infty$: đưa về $\left(1+\tfrac ax\right)^x\to e^a$, hoặc lấy $\ln$.
</div>
