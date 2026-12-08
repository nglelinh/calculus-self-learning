---
layout: post
title: "Tích phân hàm lượng giác và hàm vô tỉ"
chapter: '05'
order: 4
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Tích phân lũy thừa và tích của hàm lượng giác, phép thế lượng giác cho căn bậc hai của tam thức, và phép đổi biến t = tan(x/2)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính $\int\sin^mx\cos^nx\,dx$ bằng cách tách một thừa số (lũy thừa lẻ) hoặc hạ bậc (lũy thừa chẵn);
- dùng công thức biến tích thành tổng và quan hệ trực giao của $\sin nx$, $\cos nx$;
- chọn phép thế lượng giác cho $\sqrt{a^2-x^2}$, $\sqrt{a^2+x^2}$, $\sqrt{x^2-a^2}$;
- dùng $t=\tan\frac x2$ để đưa hàm hữu tỉ của $\sin x,\cos x$ về hàm hữu tỉ của $t$, và cẩn thận với điểm gián đoạn của phép thế.

</div>

## Vì sao cần bài này

Diện tích hình tròn, hình elip, giá trị hiệu dụng của dòng xoay chiều, hệ số Fourier của tín hiệu đều dẫn đến tích phân hàm lượng giác hoặc căn bậc hai. Bài này gom các phép thế chuẩn để đưa chúng về các dạng ở bài 05_01 và 05_03.

## Lũy thừa của sin và cos

- **Có một lũy thừa lẻ**, chẳng hạn $\sin^{2k+1}x$: tách $\sin x\,dx$, viết phần còn lại theo $\cos x$ bằng $\sin^2x=1-\cos^2x$, rồi đặt $u=\cos x$.
- **Cả hai lũy thừa chẵn**: hạ bậc bằng $\sin^2x=\dfrac{1-\cos2x}2$, $\cos^2x=\dfrac{1+\cos2x}2$, $\sin x\cos x=\dfrac{\sin2x}2$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $\int\sin^3x\,dx=\int(1-\cos^2x)\sin x\,dx$. Đặt $u=\cos x$: $-\int(1-u^2)\,du=-\cos x+\dfrac{\cos^3x}3+C$.
- $\int\sin^2x\cos^2x\,dx=\int\dfrac{\sin^22x}4\,dx=\int\dfrac{1-\cos4x}8\,dx=\dfrac x8-\dfrac{\sin4x}{32}+C$.
</div>

**Tích với tần số khác nhau.** Dùng công thức biến tích thành tổng, ví dụ $\sin mx\sin nx=\tfrac12\bigl(\cos(m-n)x-\cos(m+n)x\bigr)$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Trực giao).** Với số nguyên dương $m,n$:

$$\int_0^{2\pi}\sin mx\sin nx\,dx=\int_0^{2\pi}\cos mx\cos nx\,dx=\begin{cases}0,&m\ne n\\ \pi,&m=n\end{cases},\qquad\int_0^{2\pi}\sin mx\cos nx\,dx=0 .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (tích sin).** Với $m\ne n$: $\int_0^{2\pi}\tfrac12\bigl(\cos(m-n)x-\cos(m+n)x\bigr)dx=0$ vì $\int_0^{2\pi}\cos kx\,dx=\Big[\tfrac{\sin kx}k\Big]_0^{2\pi}=0$ với mọi số nguyên $k\ne0$. Với $m=n$: $\int_0^{2\pi}\tfrac12(1-\cos2nx)\,dx=\pi$. Hai đẳng thức còn lại làm tương tự với $\cos mx\cos nx=\tfrac12(\cos(m-n)x+\cos(m+n)x)$ và $\sin mx\cos nx=\tfrac12(\sin(m+n)x+\sin(m-n)x)$.
</div>

## Phép thế lượng giác

| Biểu thức | Phép thế | Đồng nhất thức dùng |
|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin t$, $t\in[-\tfrac\pi2,\tfrac\pi2]$ | $1-\sin^2t=\cos^2t$ |
| $\sqrt{a^2+x^2}$ | $x=a\tan t$, $t\in(-\tfrac\pi2,\tfrac\pi2)$ | $1+\tan^2t=\dfrac1{\cos^2t}$ |
| $\sqrt{x^2-a^2}$ | $x=\dfrac a{\cos t}$ | $\dfrac1{\cos^2t}-1=\tan^2t$ |

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Diện tích hình elip).** Elip $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ có diện tích $4\displaystyle\int_0^a\frac ba\sqrt{a^2-x^2}\,dx$. Đặt $x=a\sin t$, $dx=a\cos t\,dt$, $t$ đi từ $0$ đến $\tfrac\pi2$:

$$4\frac ba\int_0^{\pi/2}a^2\cos^2t\,dt=4ab\cdot\frac\pi4=\pi ab .$$

Với $a=b=1$: $\int_0^1\sqrt{1-x^2}\,dx=\tfrac\pi4$, một phần tư hình tròn đơn vị.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $\int\dfrac{dx}{\sqrt{x^2+a^2}}$. Đặt $x=a\tan t$: $dx=\dfrac{a\,dt}{\cos^2t}$, $\sqrt{x^2+a^2}=\dfrac a{\cos t}$, được $\int\dfrac{dt}{\cos t}=\ln\left\lvert\dfrac1{\cos t}+\tan t\right\rvert+C$. Quay về $x$:

$$\int\frac{dx}{\sqrt{x^2+a^2}}=\ln\left(x+\sqrt{x^2+a^2}\right)+C .$$

(Kiểm tra bằng đạo hàm.)
</div>

## Phép đổi biến $t=\tan\frac x2$

Với $t=\tan\dfrac x2$, $x\in(-\pi,\pi)$:

$$\sin x=\frac{2t}{1+t^2},\qquad\cos x=\frac{1-t^2}{1+t^2},\qquad dx=\frac{2\,dt}{1+t^2}.$$

Mọi hàm hữu tỉ của $\sin x,\cos x$ trở thành hàm hữu tỉ của $t$ (bài 05_03). Phép thế này luôn dùng được nhưng thường dài; chỉ dùng khi các cách trên không áp dụng được.

<div class="textbook-example" markdown="1">
**Ví dụ 4.** $\int\dfrac{dx}{2+\cos x}$. Thay vào: $\displaystyle\int\frac{2\,dt}{2(1+t^2)+1-t^2}=\int\frac{2\,dt}{t^2+3}=\frac2{\sqrt3}\arctan\frac t{\sqrt3}+C$. Vậy

$$\int\frac{dx}{2+\cos x}=\frac2{\sqrt3}\arctan\left(\frac{\tan(x/2)}{\sqrt3}\right)+C\quad\text{trên }(-\pi,\pi).$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cẩn thận với điểm gián đoạn.** Thay cận "ngây thơ" vào ví dụ 4 trên $[0,2\pi]$: $\tan\pi=\tan0=0$, nên kết quả bằng 0. Sai, vì hàm dưới dấu tích phân dương. Nguyên hàm trên chỉ đúng trên $(-\pi,\pi)$; $\tan(x/2)$ gián đoạn tại $x=\pi$. Cách đúng: do đối xứng, $\int_0^{2\pi}=2\int_0^\pi$, và khi $x\to\pi^-$ thì $\tan(x/2)\to+\infty$:

$$\int_0^{2\pi}\frac{dx}{2+\cos x}=2\cdot\frac2{\sqrt3}\cdot\frac\pi2=\frac{2\pi}{\sqrt3}\approx3.628 .$$

</div>

## Ứng dụng

**Xử lý tín hiệu và học máy: chuỗi Fourier.** Định lý 1 nói các hàm $1,\cos x,\sin x,\cos2x,\dots$ "vuông góc" với nhau trên $[0,2\pi]$. Nhờ đó hệ số của tín hiệu $f$ theo tần số $n$ tính được riêng rẽ: $a_n=\tfrac1\pi\int_0^{2\pi}f(x)\cos nx\,dx$. Đặc trưng Fourier (Fourier features) và phổ tần số của âm thanh trong học máy dựa trên đúng tính chất này.

**Vật lý: điện trường của dây tích điện.** Dây thẳng dài $2L$, mật độ điện tích $\lambda$, điểm cách dây $a$ trên đường trung trực. Thành phần vuông góc của điện trường là $E=k\lambda a\displaystyle\int_{-L}^{L}\frac{dx}{(x^2+a^2)^{3/2}}$. Thế $x=a\tan t$ cho $\displaystyle\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}$, nên $E=\dfrac{2k\lambda L}{a\sqrt{L^2+a^2}}$; khi $L\to\infty$, $E\to\dfrac{2k\lambda}a$.

**Kỹ thuật điện.** $\int_0^{2\pi}\sin^2t\,dt=\pi$ cho giá trị trung bình của $\sin^2$ trên một chu kỳ bằng $\tfrac12$: đây là nguồn gốc hệ số $\tfrac1{\sqrt2}$ của điện áp hiệu dụng (bài 06_04).

## Bài tập

**Cơ bản.**

1. Tính $\int\cos^3x\,dx$ và $\int_0^\pi\sin^2x\,dx$.
2. Tính $\int\dfrac{dx}{\sqrt{4-x^2}}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\sin x-\dfrac{\sin^3x}3+C$; $\dfrac\pi2$.
2. $x=2\sin t$: $\arcsin\dfrac x2+C$.

</details>

**Trung bình.**

3. Tính $\int\dfrac{x^2}{\sqrt{1-x^2}}\,dx$.
4. Tính $\int\dfrac{dx}{1+\sin x}$ bằng $t=\tan\frac x2$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $x=\sin t$: $\int\sin^2t\,dt=\tfrac t2-\tfrac{\sin2t}4$, tức $\dfrac{\arcsin x-x\sqrt{1-x^2}}2+C$.
4. $\displaystyle\int\frac{2\,dt}{(1+t)^2}=-\frac2{1+\tan(x/2)}+C$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh $\int_0^{2\pi}\cos mx\cos nx\,dx=0$ với $m\ne n$, và tính $\int_0^{2\pi}(3\sin x+4\cos2x)^2\,dx$.
6. Chứng minh $\displaystyle\int_0^{2\pi}\frac{dx}{a+b\cos x}=\frac{2\pi}{\sqrt{a^2-b^2}}$ với $a>\lvert b\rvert$, và áp dụng với $a=5$, $b=3$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Biến tích thành tổng. Khai triển bình phương, các tích chéo có tích phân 0: $9\pi+16\pi=25\pi$.
6. Làm như ví dụ 4 và lời cảnh báo: $t=\tan\frac x2$ cho $\displaystyle2\int_0^\infty\frac{2\,dt}{(a+b)+(a-b)t^2}=\frac{2\pi}{\sqrt{a^2-b^2}}$. Với $a=5$, $b=3$: $\dfrac\pi2$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính $\displaystyle\int \frac{dx}{\cos x}$ và $\displaystyle\int \tan^3 x\,dx$.
8. Tính $\displaystyle\int \frac{dx}{2+\sin x+\cos x}$ bằng phép thế vạn năng $t=\tan\dfrac{x}{2}$.
9. Tính $\displaystyle\int \frac{dx}{(1+x^2)^{3/2}}$ bằng phép thế lượng giác $x=\tan\theta$.
10. Tính $\displaystyle\int \sqrt{a^2-x^2}\,dx$ ($a>0$) bằng $x=a\sin\theta$, từ đó suy ra diện tích hình tròn bán kính $a$.
11. Tính $\displaystyle\int \frac{dx}{x+\sqrt{x^2+x+1}}$ bằng phép thế Euler $\sqrt{x^2+x+1}=t-x$.
12. Tính $\displaystyle\int_0^{\pi/2} \frac{\sin^3 x}{\sin^3 x + \cos^3 x}\,dx$ và $\displaystyle\int \frac{dx}{\sqrt{x^2+4x+5}}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) $\ln\lvert\sec x+\tan x\rvert+C$. (b) $\int\tan x(\sec^2 x-1)\,dx = \dfrac{1}{2}\tan^2 x + \ln\lvert\cos x\rvert + C$.
8. Thế $t=\tan\frac{x}{2}$ đưa về $\int\dfrac{2\,dt}{t^2+2t+3} = \sqrt{2}\arctan\dfrac{\tan(x/2)+1}{\sqrt{2}}+C$.
9. Thế $x=\tan\theta$: $\int\cos\theta\,d\theta = \sin\theta + C = \dfrac{x}{\sqrt{1+x^2}} + C$.
10. $\dfrac{x}{2}\sqrt{a^2-x^2} + \dfrac{a^2}{2}\arcsin\dfrac{x}{a} + C$; diện tích nửa hình tròn trên $[-a,a]$ là $\dfrac{\pi a^2}{2}$, cả hình tròn là $\pi a^2$.
11. Đặt $t=x+\sqrt{x^2+x+1}$, suy ra $x=\dfrac{t^2-1}{2t+1}$, $dx=\dfrac{2(t^2+t+1)}{(2t+1)^2}\,dt$. Phân tích hữu tỉ cho $2\ln\lvert t\rvert - \dfrac{3}{2}\ln\lvert 2t+1\rvert + \dfrac{3}{2(2t+1)} + C$.
12. (a) Đổi biến $u=\dfrac{\pi}{2}-x$ cho $\dfrac{\pi}{4}$. (b) $\ln\big(x+2+\sqrt{x^2+4x+5}\big)+C$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Phép thế Euler cho $\sqrt{ax^2 + bx + c}$

Khi hàm dưới dấu tích phân chứa $\sqrt{ax^2 + bx + c}$ không thể khử ngay bằng lượng giác, Demidovich (Chương 4, §9) dùng **phép thế Euler thứ nhất** (khi $a > 0$): đặt $\sqrt{ax^2 + bx + c} = \pm \sqrt{a}\,x + t$, biến đổi tích phân về dạng **hữu tỉ** theo $t$.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Tính $I = \int \dfrac{dx}{\sqrt{x^2 + 1}}$.

Đặt $\sqrt{x^2 + 1} = t - x \implies x^2 + 1 = t^2 - 2tx + x^2 \implies x = \dfrac{t^2 - 1}{2t}$, $dx = \dfrac{t^2 + 1}{2t^2}\,dt$, và $\sqrt{x^2 + 1} = \dfrac{t^2 + 1}{2t}$. Khi đó:
$$I = \int \frac{dt}{t} = \ln\lvert t\rvert + C = \ln\left(x + \sqrt{x^2 + 1}\right) + C.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Lũy thừa lẻ: tách một thừa số rồi đổi biến; lũy thừa chẵn: hạ bậc.
- Tích khác tần số: biến tích thành tổng; trên $[0,2\pi]$ các hàm $\sin nx$, $\cos nx$ trực giao.
- $\sqrt{a^2-x^2}$: $x=a\sin t$; $\sqrt{a^2+x^2}$: $x=a\tan t$; $\sqrt{x^2-a^2}$: $x=a/\cos t$.
- $t=\tan\frac x2$ đưa hàm hữu tỉ của $\sin,\cos$ về hàm hữu tỉ, nhưng chỉ đúng trên $(-\pi,\pi)$: tách cận tại điểm gián đoạn.
</div>
