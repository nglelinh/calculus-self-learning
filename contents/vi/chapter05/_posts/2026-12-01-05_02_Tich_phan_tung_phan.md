---
layout: post
title: "Tích phân từng phần"
chapter: '05'
order: 2
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Công thức tích phân từng phần từ quy tắc đạo hàm của tích, cách chọn u, tích phân lặp và công thức truy hồi."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- suy ra công thức $\int u\,dv=uv-\int v\,du$ từ quy tắc đạo hàm của tích;
- chọn $u$ và $dv$ hợp lý (thứ tự ưu tiên: logarit, lượng giác ngược, đa thức, lượng giác, mũ);
- xử lý tích phân "quay vòng" như $\int e^x\sin x\,dx$;
- lập và dùng công thức truy hồi như $\int_0^{\pi/2}\sin^nx\,dx$.

</div>

## Vì sao cần bài này

Đổi biến xử lý được hàm hợp, nhưng không xử lý được tích của hai loại hàm khác nhau như $xe^x$, $x\sin x$, $\ln x$ (xem như $1\cdot\ln x$). Quy tắc đạo hàm của tích $(uv)\'=u\'v+uv\'$, khi lấy tích phân, cho một cách chuyển đạo hàm từ thừa số này sang thừa số kia.

## Công thức

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tích phân từng phần).** Cho $u,v$ có đạo hàm liên tục. Khi đó

$$\int u\,dv=uv-\int v\,du,\qquad \int_a^bu(x)v'(x)\,dx=\Big[u(x)v(x)\Big]_a^b-\int_a^bv(x)u'(x)\,dx .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $(uv)\'=u\'v+uv\'$, nên $uv$ là một nguyên hàm của $u\'v+uv\'$. Lấy tích phân hai vế rồi chuyển $\int u\'v$ sang vế phải. Với tích phân xác định, áp dụng Newton–Leibniz cho $(uv)\'$ trên $[a,b]$.
</div>

**Chọn $u$.** Chọn $u$ là thừa số đơn giản đi khi lấy đạo hàm, $dv$ là phần lấy nguyên hàm được. Thứ tự ưu tiên cho $u$ (hay dùng): logarit, lượng giác ngược, đa thức, lượng giác, mũ.

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $\int xe^x\,dx$: $u=x$, $dv=e^x\,dx$, nên $du=dx$, $v=e^x$. Được $xe^x-\int e^x\,dx=(x-1)e^x+C$.
- $\int\ln x\,dx$: $u=\ln x$, $dv=dx$, nên $du=\tfrac{dx}x$, $v=x$. Được $x\ln x-\int1\,dx=x\ln x-x+C$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Lặp hai lần).** $\int x^2\sin x\,dx$. Lần 1: $u=x^2$, $dv=\sin x\,dx$:

$$\int x^2\sin x\,dx=-x^2\cos x+\int2x\cos x\,dx .$$

Lần 2: $u=2x$, $dv=\cos x\,dx$: $\int2x\cos x\,dx=2x\sin x-\int2\sin x\,dx=2x\sin x+2\cos x$. Vậy

$$\int x^2\sin x\,dx=-x^2\cos x+2x\sin x+2\cos x+C .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Quay vòng).** $I=\int e^x\sin x\,dx$. Từng phần với $u=\sin x$, $dv=e^x\,dx$: $I=e^x\sin x-\int e^x\cos x\,dx$. Từng phần lần nữa với $u=\cos x$: $\int e^x\cos x\,dx=e^x\cos x+I$. Vậy $I=e^x\sin x-e^x\cos x-I$, nên

$$I=\frac{e^x(\sin x-\cos x)}2+C .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Công thức truy hồi).** Đặt $I_n=\int_0^{\pi/2}\sin^nx\,dx$. Với $n\ge2$, $u=\sin^{n-1}x$, $dv=\sin x\,dx$:

$$I_n=\Big[-\sin^{n-1}x\cos x\Big]_0^{\pi/2}+(n-1)\int_0^{\pi/2}\sin^{n-2}x\cos^2x\,dx=(n-1)(I_{n-2}-I_n),$$

dùng $\cos^2x=1-\sin^2x$. Suy ra $I_n=\dfrac{n-1}nI_{n-2}$. Với $I_0=\tfrac\pi2$, $I_1=1$: $I_4=\tfrac34\cdot\tfrac12\cdot\tfrac\pi2=\tfrac{3\pi}{16}$, $I_5=\tfrac45\cdot\tfrac23\cdot1=\tfrac8{15}$.
</div>

## Video ngắn

{% include reel.html src="integration-by-parts-picture.mp4" caption="Tích phân từng phần bằng hình: trong mặt phẳng (u, v), diện tích ∫u dv cộng ∫v du bằng hiệu hai hình chữ nhật uv; ví dụ ∫x cos x, ∫x²eˣ (dùng hai lần), vòng lặp ∫eˣ sin x, chọn u theo LIATE và ∫ln x (video không lời, khoảng 3 phút 6 giây)." %}

## Ứng dụng

**Vật lý: điện lượng.** Dòng điện $i(t)=te^{-t}$ (A). Điện lượng chạy qua trong giây đầu: $Q=\int_0^1te^{-t}\,dt=\Big[-(t+1)e^{-t}\Big]_0^1=1-\tfrac2e\approx0.264$ C.

**Kinh tế: dòng tiền tăng dần.** Dòng tiền $R(t)=t$ (triệu đồng/năm) trong 10 năm, lãi suất liên tục $r=0.08$. Từng phần với $u=t$, $dv=e^{-rt}dt$:

$$PV=\int_0^{10}te^{-rt}\,dt=\frac{1-e^{-rT}(1+rT)}{r^2}=\frac{1-1.8e^{-0.8}}{0.0064}\approx29.88\ \text{triệu đồng}.$$

**Học máy và xác suất: kỳ vọng.** Kỳ vọng của phân phối mũ là $E[X]=\int_0^\infty t\lambda e^{-\lambda t}\,dt$. Từng phần với $u=t$ cho $\int_0^bt\lambda e^{-\lambda t}\,dt=\dfrac1\lambda-\Bigl(b+\dfrac1\lambda\Bigr)e^{-\lambda b}$, và khi $b\to\infty$ được $E[X]=\dfrac1\lambda$ (tích phân suy rộng, bài 05_05). Thời gian chờ trung bình bằng nghịch đảo tần suất.

## Bài tập

**Cơ bản.**

1. Tính $\int x\cos x\,dx$ và $\int\arctan x\,dx$.
2. Tính $\int_1^ex\ln x\,dx$.

<details markdown="1">
<summary>Đáp án</summary>

1. $x\sin x+\cos x+C$; $x\arctan x-\tfrac12\ln(1+x^2)+C$.
2. $u=\ln x$, $v=\tfrac{x^2}2$: $\Big[\tfrac{x^2}2\ln x-\tfrac{x^2}4\Big]_1^e=\dfrac{e^2+1}4\approx2.097$.

</details>

**Trung bình.**

3. Tính $\int e^{2x}\cos x\,dx$.
4. Tính $\int(\ln x)^2\,dx$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Quay vòng như ví dụ 3: $\dfrac{e^{2x}(2\cos x+\sin x)}5+C$.
4. $u=(\ln x)^2$, $dv=dx$, rồi dùng ví dụ 1: $x(\ln x)^2-2x\ln x+2x+C$.
{: start="3"}

</details>

**Nâng cao.**

5. Với $J_n=\int_0^1x^ne^x\,dx$, chứng minh $J_n=e-nJ_{n-1}$ và tính $J_3$.
6. Dùng $I_{2n+1}\le I_{2n}\le I_{2n-1}$ (vì $0\le\sin x\le1$) và ví dụ 4 để chứng minh công thức Wallis $\dfrac\pi2=\displaystyle\lim_{n\to\infty}\frac{2\cdot2\cdot4\cdot4\cdots2n\cdot2n}{1\cdot3\cdot3\cdot5\cdots(2n-1)(2n+1)}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $u=x^n$, $dv=e^xdx$. $J_0=e-1$, $J_1=1$, $J_2=e-2$, $J_3=6-2e\approx0.563$.
6. Chia bất đẳng thức cho $I_{2n+1}$: $1\le\dfrac{I_{2n}}{I_{2n+1}}\le\dfrac{I_{2n-1}}{I_{2n+1}}=\dfrac{2n+1}{2n}\to1$. Viết $I_{2n}$, $I_{2n+1}$ dưới dạng tích từ công thức truy hồi.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính $\displaystyle\int x^2 e^{-x}\,dx$ và $\displaystyle\int x\arctan x\,dx$.
8. Tính $\displaystyle\int \arcsin x\,dx$ và $\displaystyle\int \ln(x^2+1)\,dx$.
9. Tính $\displaystyle\int \sin(\ln x)\,dx$ ($x>0$).
10. Thiết lập công thức truy hồi cho $I_n = \displaystyle\int \frac{dx}{(x^2+1)^n}$ ($n\ge 1$) bằng tích phân từng phần, rồi áp dụng tính $I_2$.
11. Tính $\displaystyle\int_0^1 x^3\sqrt{1-x^2}\,dx$.
12. Cho $f$ có đạo hàm cấp hai liên tục trên $[a,b]$. Chứng minh:
$$\int_a^b (x-a)(b-x)f''(x)\,dx = (b-a)\big(f(a)+f(b)\big) - 2\int_a^b f(x)\,dx.$$
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) $-(x^2+2x+2)e^{-x}+C$. (b) Đặt $u=\arctan x$, $dv=x\,dx$ (chọn $v=\frac{x^2+1}{2}$): $\dfrac{x^2+1}{2}\arctan x - \dfrac{x}{2} + C$.
8. (a) $x\arcsin x + \sqrt{1-x^2} + C$. (b) $x\ln(x^2+1) - 2x + 2\arctan x + C$.
9. Tích phân từng phần hai lần (dạng vòng lặp): $\dfrac{x}{2}\big(\sin(\ln x)-\cos(\ln x)\big) + C$.
10. Với $u=\dfrac{1}{(x^2+1)^n}$, $dv=dx$: $I_n = \dfrac{x}{(x^2+1)^n} + 2n(I_n - I_{n+1})$, suy ra $I_{n+1} = \dfrac{x}{2n(x^2+1)^n} + \dfrac{2n-1}{2n}I_n$. Với $n=1$: $I_2 = \dfrac{x}{2(x^2+1)} + \dfrac{1}{2}\arctan x + C$.
11. Đặt $u=x^2$, $dv=x\sqrt{1-x^2}\,dx$: $\left[-\dfrac{x^2}{3}(1-x^2)^{3/2}\right]_0^1 + \dfrac{2}{3}\int_0^1 x(1-x^2)^{3/2}\,dx = \dfrac{2}{15}$.
12. Từng phần lần 1 với $u=(x-a)(b-x)$, $dv=f''(x)\,dx$ (số hạng biên bằng $0$): thu được $\int_a^b(2x-a-b)f'(x)\,dx$. Từng phần lần 2 với $u=2x-a-b$, $dv=f'(x)\,dx$ cho $(b-a)(f(a)+f(b)) - 2\int_a^b f(x)\,dx$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Công thức truy hồi cho $\int \tan^m x\,dx$

Demidovich (Chương 4, §7, Ví dụ 5 & §11) thường hạ bậc $\tan^m x$ bằng đồng nhất thức $\tan^2 x = \sec^2 x - 1$ (không cần tích phân từng phần), hoặc dùng từng phần để lập công thức truy hồi cho $I_n = \int \dfrac{dx}{(x^2 + a^2)^n}$.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Tính $\int \tan^5 x\,dx$.

Tách $\tan^5 x = \tan^3 x(\sec^2 x - 1)$:
$$\int \tan^5 x\,dx = \int \tan^3 x\,d(\tan x) - \int \tan x(\sec^2 x - 1)\,dx = \frac{\tan^4 x}{4} - \frac{\tan^2 x}{2} - \ln\lvert\cos x\rvert + C.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\int u\,dv=uv-\int v\,du$, là quy tắc đạo hàm của tích đọc ngược.
- Chọn $u$ đơn giản đi khi lấy đạo hàm (logarit, lượng giác ngược, đa thức trước), $dv$ lấy nguyên hàm được.
- Đa thức nhân mũ hoặc lượng giác: lặp từng phần đến khi đa thức hết.
- Mũ nhân lượng giác: từng phần hai lần rồi giải phương trình theo $I$.
- Công thức truy hồi giảm số mũ, ví dụ $I_n=\tfrac{n-1}nI_{n-2}$.
</div>
