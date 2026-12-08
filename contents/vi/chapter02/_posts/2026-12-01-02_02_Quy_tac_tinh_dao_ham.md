---
layout: post
title: "Quy tắc tính đạo hàm"
chapter: '02'
order: 2
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Quy tắc tổng, tích, thương và hàm hợp; đạo hàm của x^n, sin, cos, e^x; bảng đạo hàm các hàm sơ cấp; đạo hàm của sigmoid và lan truyền ngược."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chứng minh quy tắc tích và quy tắc hàm hợp;
- chứng minh $(\sin x)\'=\cos x$ và $(e^x)\'=e^x$ từ các giới hạn cơ bản;
- đạo hàm nhanh mọi hàm sơ cấp bằng bảng đạo hàm và bốn quy tắc;
- nhận ra quy tắc hàm hợp là cơ sở của lan truyền ngược trong mạng nơ-ron.

</div>

## Vì sao cần bài này

Tính đạo hàm của $f(x)=x^2\sin x$ bằng định nghĩa thì phải xử lý $\dfrac{(x+h)^2\sin(x+h)-x^2\sin x}h$, khá dài. Với $e^{-x^2/2}\sin(3x)$ thì gần như không làm nổi. Kỹ sư và máy tính không làm như vậy: họ dùng một bảng đạo hàm ngắn và bốn quy tắc ghép. Phần mềm học sâu như PyTorch cũng chỉ làm đúng điều đó, tự động.

## Bốn quy tắc

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f,g$ khả vi tại $x$ thì

1. $(f\pm g)\'=f\'\pm g\'$, $(cf)\'=cf\'$;
2. $(fg)\'=f\'g+fg\'$ (quy tắc tích);
3. $\left(\dfrac fg\right)\'=\dfrac{f\'g-fg\'}{g^2}$ nếu $g(x)\ne0$ (quy tắc thương).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (quy tắc tích).** Thêm bớt $f(x+h)g(x)$:

$$\frac{f(x+h)g(x+h)-f(x)g(x)}h=f(x+h)\frac{g(x+h)-g(x)}h+g(x)\frac{f(x+h)-f(x)}h .$$

Khi $h\to0$: $f(x+h)\to f(x)$ (khả vi nên liên tục, Định lý 1 bài 02_01), hai tỉ số sai phân tiến tới $g\'(x)$ và $f\'(x)$. Vậy giới hạn là $f(x)g\'(x)+g(x)f\'(x)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Quy tắc hàm hợp).** Nếu $g$ khả vi tại $x$ và $f$ khả vi tại $g(x)$ thì

$$(f\circ g)'(x)=f'(g(x))\,g'(x).$$

Viết theo Leibniz với $y=f(u)$, $u=g(x)$: $\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $b=g(x)$ và định nghĩa $\varphi(k)=\dfrac{f(b+k)-f(b)}k$ khi $k\ne0$, $\varphi(0)=f\'(b)$. Hàm $\varphi$ liên tục tại 0 và $f(b+k)-f(b)=\varphi(k)\,k$ với mọi $k$, kể cả $k=0$. Đặt $k=g(x+h)-g(x)$:

$$\frac{f(g(x+h))-f(g(x))}h=\varphi(k)\cdot\frac{g(x+h)-g(x)}h .$$

Khi $h\to0$ thì $k\to0$ (vì $g$ liên tục), nên $\varphi(k)\to f\'(b)$, còn thừa số sau tiến tới $g\'(x)$.
</div>

Hàm phụ $\varphi$ cần thiết vì $g(x+h)-g(x)$ có thể bằng 0 với những $h$ khác 0, khi đó không chia được.

## Đạo hàm các hàm cơ bản

<div class="textbook-theorem" markdown="1">
**Định lý 3.** $(\sin x)\'=\cos x$, $(\cos x)\'=-\sin x$, $(e^x)\'=e^x$, và $(x^n)\'=nx^{n-1}$ với $n$ nguyên dương.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Dùng công thức cộng:

$$\frac{\sin(x+h)-\sin x}h=\sin x\cdot\frac{\cos h-1}h+\cos x\cdot\frac{\sin h}h\to\sin x\cdot0+\cos x\cdot1 .$$

Ở đây $\dfrac{\cos h-1}h=-h\cdot\dfrac{1-\cos h}{h^2}\to0\cdot\tfrac12=0$ và $\dfrac{\sin h}h\to1$ (bài 01_04). Tương tự cho $\cos$. Với $e^x$: $\dfrac{e^{x+h}-e^x}h=e^x\dfrac{e^h-1}h\to e^x$. Với $x^n$: quy nạp bằng quy tắc tích, $(x^{n+1})\'=(x\cdot x^n)\'=x^n+x\cdot nx^{n-1}=(n+1)x^n$.
</div>

Bảng đạo hàm (các dòng còn lại chứng minh ở bài 02_03):

| $f(x)$ | $f\'(x)$ | $f(x)$ | $f\'(x)$ |
|---|---|---|---|
| $x^\alpha$ | $\alpha x^{\alpha-1}$ | $\ln x$ | $\tfrac1x$ |
| $e^x$ | $e^x$ | $a^x$ | $a^x\ln a$ |
| $\sin x$ | $\cos x$ | $\cos x$ | $-\sin x$ |
| $\tan x$ | $\tfrac1{\cos^2x}$ | $\arctan x$ | $\tfrac1{1+x^2}$ |
| $\arcsin x$ | $\tfrac1{\sqrt{1-x^2}}$ | $\arccos x$ | $-\tfrac1{\sqrt{1-x^2}}$ |

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $(x^2\sin x)\'=2x\sin x+x^2\cos x$.
- $\left(\dfrac{x}{x^2+1}\right)\'=\dfrac{(x^2+1)-x\cdot2x}{(x^2+1)^2}=\dfrac{1-x^2}{(x^2+1)^2}$. Đạo hàm bằng 0 tại $x=\pm1$, đó là chỗ đồ thị đạt cực đại, cực tiểu (chương 3).
- $(\tan x)\'=\left(\dfrac{\sin x}{\cos x}\right)\'=\dfrac{\cos^2x+\sin^2x}{\cos^2x}=\dfrac1{\cos^2x}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hàm hợp).** Tách lớp ngoài, lớp trong rồi nhân.

- $\left((3x+1)^5\right)\'=5(3x+1)^4\cdot3=15(3x+1)^4$.
- $\left(\sin(x^2)\right)\'=\cos(x^2)\cdot2x$.
- $\left(e^{-x^2/2}\sin3x\right)\'=-x\,e^{-x^2/2}\sin3x+3e^{-x^2/2}\cos3x$.
- $\left(\sqrt{1+\cos^2x}\right)\'=\dfrac{1}{2\sqrt{1+\cos^2x}}\cdot2\cos x\cdot(-\sin x)=-\dfrac{\sin x\cos x}{\sqrt{1+\cos^2x}}$.
</div>

## Video ngắn

{% include reel.html src="why-sin-prime-is-cos.mp4" caption="Vì sao đạo hàm của sin là cos: vận tốc của điểm chuyển động tròn đều, phần dọc của vận tốc là cos t; vì sao sin t / t → 1 (và vì sao phải dùng radian), gia tốc cho (sin t)'' = −sin t, dịch pha π/2 với 4 lần đạo hàm quay về sin, và điểm chạy nhanh gấp đôi cho (sin 2t)' = 2 cos 2t (video không lời, khoảng 3 phút 11 giây)." %}

## Ứng dụng

**Vật lý: dao động.** Vật dao động $s(t)=5\sin2t$ (cm). Vận tốc $v=s\'=10\cos2t$, gia tốc $a=v\'=-20\sin2t=-4s$. Gia tốc tỉ lệ với li độ và ngược dấu: đúng phương trình của dao động điều hoà $s\'\'=-\omega^2s$ với $\omega=2$.

**Học máy: đạo hàm của sigmoid và lan truyền ngược.** Với $\sigma(x)=(1+e^{-x})^{-1}$, quy tắc hàm hợp cho

$$\sigma'(x)=\frac{e^{-x}}{(1+e^{-x})^2}=\sigma(x)\big(1-\sigma(x)\big).$$

Tại $x=0$: $\sigma\'(0)=\tfrac14$. Một nơ-ron $y=\sigma(wx+b)$ có $\dfrac{\partial y}{\partial w}=\sigma\'(wx+b)\cdot x$: đúng là quy tắc hàm hợp. Mạng nhiều lớp là hợp của nhiều hàm, và *lan truyền ngược* chỉ là áp dụng quy tắc hàm hợp từ lớp cuối về lớp đầu, lưu lại các tích trung gian để không tính lặp.

## Bài tập

**Mức cơ bản.**

1. Tính đạo hàm của $x^3e^x$ và $\dfrac{x^2-1}{x^2+1}$.
2. Tính đạo hàm của $\cos(5x-2)$ và $(1-x^2)^{10}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $(3x^2+x^3)e^x$; $\dfrac{4x}{(x^2+1)^2}$.
2. $-5\sin(5x-2)$; $-20x(1-x^2)^9$.

</details>

**Mức vận dụng.**

3. Tính đạo hàm của $e^{\sin x}\cos x$ và $\ln(x^2+1)$ (dùng $(\ln u)\'=\tfrac{u\'}u$).
4. Tìm điểm trên đồ thị $y=x^3-3x$ mà tiếp tuyến nằm ngang.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $e^{\sin x}(\cos^2x-\sin x)$; $\dfrac{2x}{x^2+1}$.
4. $3x^2-3=0$, $x=\pm1$: các điểm $(1,-2)$ và $(-1,2)$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh quy tắc thương từ quy tắc tích và $(1/g)\'=-g\'/g^2$.
6. Cho $\tanh x$. Chứng minh $(\tanh x)\'=1-\tanh^2x$ và giải thích vì sao hàm kích hoạt $\tanh$ "bão hoà" (gradient gần 0) khi $\lvert x\rvert$ lớn.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $(1/g)\'$: hàm hợp của $u\mapsto1/u$ với $g$. Rồi $(f\cdot\tfrac1g)\'=\tfrac{f\'}g-\tfrac{fg\'}{g^2}$.
6. Quy tắc thương với $\sinh\'=\cosh$, $\cosh\'=\sinh$ và $\cosh^2-\sinh^2=1$. Khi $\lvert x\rvert$ lớn, $\tanh x\to\pm1$ nên đạo hàm $\to0$.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tính đạo hàm và rút gọn: $y = \dfrac{\sin x - x\cos x}{\cos x + x\sin x}$.
8. Tính đạo hàm của $y = \ln\left(x + \sqrt{x^2 + a^2}\right)$ ($a \ne 0$).
9. Tính đạo hàm và rút gọn: $y = \ln\left(\tan\dfrac{x}{2}\right)$ với $x \in (0, \pi)$.
10. Tìm các điểm trên đồ thị $y = \dfrac{x - 1}{x + 1}$ mà tiếp tuyến song song với đường thẳng $x - 2y + 5 = 0$.
11. Tính đạo hàm và rút gọn: $y = \arctan(\tanh x)$.
12. Cho $f(x) = (x - 1)(x - 2)\cdots(x - n)$. Tính $f\'(1)$ và $f\'(n)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Tử đạo hàm ra $x\sin x$, mẫu đạo hàm ra $x\cos x$. Suy ra $y\' = \dfrac{x\sin x(\cos x + x\sin x) - x\cos x(\sin x - x\cos x)}{(\cos x + x\sin x)^2} = \dfrac{x^2}{(\cos x + x\sin x)^2}$.
8. $y\' = \dfrac{1 + \tfrac{x}{\sqrt{x^2 + a^2}}}{x + \sqrt{x^2 + a^2}} = \dfrac{1}{\sqrt{x^2 + a^2}}$.
9. $y\' = \dfrac{1}{\tan(x/2)} \cdot \dfrac{1}{2\cos^2(x/2)} = \dfrac{1}{2\sin(x/2)\cos(x/2)} = \dfrac{1}{\sin x}$.
10. Hệ số góc đường thẳng là $\tfrac{1}{2}$. Giải $\dfrac{2}{(x+1)^2} = \dfrac{1}{2}$ được $x = 1$ hoặc $x = -3$: hai điểm $(1, 0)$ và $(-3, 2)$.
11. $y\' = \dfrac{1}{1 + \tanh^2 x} \cdot \dfrac{1}{\cosh^2 x} = \dfrac{1}{\cosh^2 x + \sinh^2 x} = \dfrac{1}{\cosh 2x}$.
12. Dùng quy tắc tích tổng quát: các số hạng chứa $(x-1)$ đều triệt tiêu tại $x = 1$, nên $f\'(1) = (1-2)(1-3)\cdots(1-n) = (-1)^{n-1}(n-1)!$. Tương tự $f\'(n) = (n-1)!$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $(fg)\'=f\'g+fg\'$, $\left(\tfrac fg\right)\'=\tfrac{f\'g-fg\'}{g^2}$, $(f\circ g)\'=f\'(g)\,g\'$.
- $(\sin x)\'=\cos x$ và $(e^x)\'=e^x$ đến từ $\tfrac{\sin h}h\to1$ và $\tfrac{e^h-1}h\to1$.
- Đạo hàm hàm phức tạp: tách thành các lớp, dùng bảng đạo hàm cho từng lớp, nhân lại.
- $\sigma\'=\sigma(1-\sigma)$; lan truyền ngược là quy tắc hàm hợp áp dụng có hệ thống.
</div>
