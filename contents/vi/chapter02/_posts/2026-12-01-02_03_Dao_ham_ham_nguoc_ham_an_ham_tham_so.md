---
layout: post
title: "Đạo hàm của hàm ngược, hàm ẩn, hàm cho bởi tham số"
chapter: '02'
order: 3
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Công thức đạo hàm hàm ngược, đạo hàm của ln, arcsin, arctan; đạo hàm hàm ẩn; đường cong tham số; đạo hàm logarit và độ co giãn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- dùng công thức $(f^{-1})\'(y)=\dfrac1{f\'(x)}$ để suy ra đạo hàm của $\ln x$, $\arcsin x$, $\arctan x$;
- tính $y\'$ khi $y$ cho ẩn bởi một phương trình $F(x,y)=0$;
- tính hệ số góc tiếp tuyến của đường cong cho bởi tham số $x=x(t)$, $y=y(t)$;
- dùng đạo hàm logarit cho hàm dạng $u(x)^{v(x)}$ và tính độ co giãn trong kinh tế.

</div>

## Vì sao cần bài này

Đường tròn $x^2+y^2=25$ không phải đồ thị của một hàm $y=f(x)$, nhưng tại điểm $(3,4)$ nó vẫn có tiếp tuyến. Quỹ đạo của quả bóng ném xiên được cho theo thời gian: $x(t)$, $y(t)$. Hàm $\arctan x$ được định nghĩa như hàm ngược, không có công thức tường minh để áp dụng các quy tắc bài trước. Cả ba trường hợp cần một cách lấy đạo hàm mà không cần công thức $y=f(x)$ tường minh.

## Đạo hàm của hàm ngược

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Cho $f$ liên tục, đơn điệu ngặt trên một khoảng, khả vi tại $x$ với $f\'(x)\ne0$. Khi đó $f^{-1}$ khả vi tại $y=f(x)$ và

$$(f^{-1})'(y)=\frac1{f'(x)}=\frac{1}{f'(f^{-1}(y))}.$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $g=f^{-1}$; $g$ liên tục (hàm ngược của hàm liên tục đơn điệu). Với $k\ne0$, đặt $h=g(y+k)-g(y)$; vì $g$ đơn ánh nên $h\ne0$, và $h\to0$ khi $k\to0$. Ta có $f(x+h)=y+k$, nên

$$\frac{g(y+k)-g(y)}k=\frac{h}{f(x+h)-f(x)}=\frac1{\dfrac{f(x+h)-f(x)}h}\to\frac1{f'(x)} .$$

</div>

Ý nghĩa hình học: đồ thị $f^{-1}$ là ảnh đối xứng của đồ thị $f$ qua $y=x$ (bài 00_02), nên hệ số góc đổi thành nghịch đảo.

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $y=\ln x$ là hàm ngược của $x=e^y$. Vậy $(\ln x)\'=\dfrac1{e^y}=\dfrac1x$.
- $y=\arcsin x$, $x=\sin y$ với $y\in(-\tfrac\pi2,\tfrac\pi2)$. Vậy $(\arcsin x)\'=\dfrac1{\cos y}=\dfrac1{\sqrt{1-x^2}}$ (lấy căn dương vì $\cos y>0$).
- $y=\arctan x$, $x=\tan y$. Vậy $(\arctan x)\'=\cos^2y=\dfrac1{1+\tan^2y}=\dfrac1{1+x^2}$.
- $a^x=e^{x\ln a}$, nên $(a^x)\'=a^x\ln a$. Với $x^\alpha=e^{\alpha\ln x}$ ($x>0$): $(x^\alpha)\'=x^\alpha\cdot\tfrac\alpha x=\alpha x^{\alpha-1}$.
</div>

## Đạo hàm hàm ẩn

Khi $y$ là hàm của $x$ cho bởi phương trình $F(x,y)=0$, ta lấy đạo hàm hai vế theo $x$, coi $y=y(x)$ và dùng quy tắc hàm hợp cho mọi biểu thức chứa $y$, rồi giải ra $y\'$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tiếp tuyến của đường tròn $x^2+y^2=25$ tại $(3,4)$.

Đạo hàm hai vế: $2x+2y\,y\'=0$, nên $y\'=-\dfrac xy$. Tại $(3,4)$: $y\'=-\tfrac34$. Tiếp tuyến $y=4-\tfrac34(x-3)$. Kiểm tra hình học: bán kính từ gốc đến $(3,4)$ có hệ số góc $\tfrac43$, vuông góc với tiếp tuyến vì $\tfrac43\cdot\left(-\tfrac34\right)=-1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Lá Descartes $x^3+y^3=6xy$. Tính $y\'$ tại $(3,3)$.

Đạo hàm: $3x^2+3y^2y\'=6y+6xy\'$. Giải: $y\'(3y^2-6x)=6y-3x^2$, $y\'=\dfrac{2y-x^2}{y^2-2x}$. Tại $(3,3)$: $y\'=\dfrac{6-9}{9-6}=-1$.
</div>

## Hàm cho bởi tham số

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Cho đường cong $x=x(t)$, $y=y(t)$ với $x,y$ khả vi và $x\'(t)\ne0$. Khi đó

$$\frac{dy}{dx}=\frac{y'(t)}{x'(t)} .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $x\'(t)\ne0$ và $x\'$ liên tục gần $t$ (giả thiết thêm), $x(t)$ đơn điệu ngặt gần $t$, nên có hàm ngược $t=t(x)$. Khi đó $y=y(t(x))$, và theo quy tắc hàm hợp cùng Định lý 1, $\dfrac{dy}{dx}=y\'(t)\cdot\dfrac1{x\'(t)}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Đường cycloid $x=t-\sin t$, $y=1-\cos t$ là quỹ đạo của một điểm trên vành bánh xe bán kính 1. Ta có $\dfrac{dy}{dx}=\dfrac{\sin t}{1-\cos t}$. Tại $t=\tfrac\pi2$: $\dfrac{dy}{dx}=1$. Khi $t\to0^+$, $\dfrac{\sin t}{1-\cos t}\sim\dfrac{t}{t^2/2}\to+\infty$: tiếp tuyến thẳng đứng tại điểm chạm đất.
</div>

## Đạo hàm logarit

Với $y=u(x)^{v(x)}$, $u>0$: lấy $\ln$ hai vế, $\ln y=v\ln u$, rồi đạo hàm:

$$\frac{y'}y=v'\ln u+v\frac{u'}u .$$

<div class="textbook-example" markdown="1">
**Ví dụ 5.** $y=x^x$, $x>0$: $\ln y=x\ln x$, $\dfrac{y\'}y=\ln x+1$, nên $y\'=x^x(\ln x+1)$. Đạo hàm bằng 0 tại $x=\tfrac1e$, nơi $x^x$ nhỏ nhất, giá trị $e^{-1/e}\approx0{,}692$.
</div>

## Ứng dụng

**Kinh tế: độ co giãn của cầu.** Độ co giãn $E=\dfrac{dQ/Q}{dp/p}=\dfrac{d\ln Q}{d\ln p}$ là phần trăm thay đổi lượng cầu khi giá tăng 1%. Với $Q=1000p^{-1{,}5}$: $\ln Q=\ln1000-1{,}5\ln p$, nên $E=-1{,}5$. Giá tăng 1% thì lượng cầu giảm khoảng 1,5%, và doanh thu $pQ$ giảm. Đạo hàm logarit cho kết quả ngay, không cần tính $Q\'$ rồi chia.

**Vật lý: hướng bay của vật ném xiên.** $x=v_0\cos\theta\,t$, $y=v_0\sin\theta\,t-\tfrac12gt^2$. Hệ số góc $\dfrac{dy}{dx}=\dfrac{v_0\sin\theta-gt}{v_0\cos\theta}$, bằng 0 tại $t=\dfrac{v_0\sin\theta}{g}$: đỉnh quỹ đạo. Với $v_0=20$ m/s, $\theta=30^\circ$, $g=9{,}8$: đỉnh đạt sau khoảng $1{,}02$ s.

## Bài tập

**Mức cơ bản.**

1. Tính đạo hàm của $\arctan(2x)$ và $\ln(\cos x)$.
2. Tìm $y\'$ nếu $xy+y^2=6$, tính tại $(1,2)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\dfrac{2}{1+4x^2}$; $-\tan x$.
2. $y+xy\'+2yy\'=0$, $y\'=-\dfrac{y}{x+2y}$. Tại $(1,2)$: $-\tfrac25$.

</details>

**Mức vận dụng.**

3. Đường cong $x=\cos^3t$, $y=\sin^3t$. Tính $\dfrac{dy}{dx}$.
4. Tính đạo hàm của $y=(\sin x)^{x}$ trên $(0,\pi)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\dfrac{3\sin^2t\cos t}{-3\cos^2t\sin t}=-\tan t$.
4. $y\'=(\sin x)^x\left(\ln\sin x+x\cot x\right)$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh $(\arccos x)\'=-\dfrac1{\sqrt{1-x^2}}$ bằng hai cách: Định lý 1, và từ $\arcsin x+\arccos x=\tfrac\pi2$.
6. Cho $f(x)=x^3+x$. Tính $(f^{-1})\'(2)$ mà không tìm công thức của $f^{-1}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $y=\arccos x$, $x=\cos y$, $y\in(0,\pi)$, $\sin y>0$: $(\arccos x)\'=-\tfrac1{\sin y}$. Cách hai: đạo hàm hằng đẳng thức.
6. $f(1)=2$, $f\'(1)=4$, nên $(f^{-1})\'(2)=\tfrac14$.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm $y\'$ theo $x, y$ từ phương trình hàm ẩn $x^3 + y^3 - 3axy = 0$ (lá Descartes, $a$ hằng số).
8. Cho đường cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$ ($a > 0$, $t \in (0, 2\pi)$). Tính $\dfrac{dy}{dx}$ và viết phương trình tiếp tuyến tại $t = \dfrac{\pi}{2}$.
9. Dùng đạo hàm logarit tính đạo hàm của $y = x^{x^x}$ ($x > 0$).
10. Dùng đạo hàm logarit tính đạo hàm của $y = \dfrac{(x - 1)^2\sqrt[3]{x + 2}}{(x^2 + 1)^4}$ ($x > 1$).
11. Cho $f(x) = x + e^x$. Chứng minh $f$ khả nghịch trên $\mathbb{R}$, rồi tính $(f^{-1})\'(1)$ và $(f^{-1})\'\'(1)$.
12. Tính $\dfrac{dy}{dx}$ và $\dfrac{d^2y}{dx^2}$ của hàm tham số $x = t^2 + 1$, $y = t^3 - t$ tại $t = 1$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Đạo hàm hai vế theo $x$: $3x^2 + 3y^2 y\' - 3a(y + xy\') = 0 \implies y\' = \dfrac{ay - x^2}{y^2 - ax}$.
8. $\dfrac{dy}{dx} = \dfrac{\sin t}{1 - \cos t} = \cot\dfrac{t}{2}$. Tại $t = \tfrac{\pi}{2}$: điểm $\big(a(\tfrac{\pi}{2} - 1),\, a\big)$, hệ số góc $1$, tiếp tuyến $y = x + a\left(2 - \tfrac{\pi}{2}\right)$.
9. $\ln y = x^x\ln x$. Vì $(x^x)\' = x^x(\ln x + 1)$, ta có $\dfrac{y\'}{y} = x^x(\ln x + 1)\ln x + x^{x-1}$, nên $y\' = x^{x^x} x^x\left(\ln^2 x + \ln x + \dfrac{1}{x}\right)$.
10. $\ln y = 2\ln(x-1) + \tfrac{1}{3}\ln(x+2) - 4\ln(x^2+1)$, suy ra $y\' = y\left(\dfrac{2}{x-1} + \dfrac{1}{3(x+2)} - \dfrac{8x}{x^2+1}\right)$.
11. $f\'(x) = 1 + e^x > 0$ nên $f$ tăng ngặt, $f(0) = 1$. Do đó $(f^{-1})\'(1) = \tfrac{1}{f\'(0)} = \tfrac{1}{2}$. Đạo hàm $f\'(f^{-1}(y))(f^{-1})\'(y) = 1$ cho $(f^{-1})\'\'(1) = -\dfrac{f\'\'(0)}{(f\'(0))^3} = -\dfrac{1}{8}$.
12. $y\'_x = \dfrac{3t^2 - 1}{2t}$, tại $t=1$ bằng $1$. $\dfrac{d^2y}{dx^2} = \dfrac{(y\'_x)\'_t}{x\'_t} = \dfrac{3t^2 + 1}{4t^3}$, tại $t=1$ bằng $1$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hàm ngược: $(f^{-1})\'(y)=1/f\'(x)$. Từ đó $(\ln x)\'=\tfrac1x$, $(\arcsin x)\'=\tfrac1{\sqrt{1-x^2}}$, $(\arctan x)\'=\tfrac1{1+x^2}$.
- Hàm ẩn: đạo hàm hai vế theo $x$, coi $y=y(x)$, rồi giải $y\'$.
- Tham số: $\dfrac{dy}{dx}=\dfrac{y\'(t)}{x\'(t)}$.
- Đạo hàm logarit cho $u^v$ và cho độ co giãn $E=\dfrac{d\ln Q}{d\ln p}$.
</div>
