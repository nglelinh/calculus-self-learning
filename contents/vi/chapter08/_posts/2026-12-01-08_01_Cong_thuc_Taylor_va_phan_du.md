---
layout: post
title: "Công thức Taylor và phần dư"
chapter: '08'
order: 1
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Đa thức Taylor bậc n, phần dư dạng Lagrange và dạng Peano, ước lượng sai số khi xấp xỉ hàm bằng đa thức."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết đa thức Taylor bậc $n$ của một hàm tại một điểm;
- phát biểu và chứng minh công thức Taylor với phần dư dạng Lagrange;
- ước lượng sai số khi xấp xỉ, và chọn bậc đủ để đạt độ chính xác cho trước;
- dùng phần dư dạng Peano để tính giới hạn.

</div>

## Vì sao cần bài này

Xấp xỉ tuyến tính $f(x)\approx f(a)+f\'(a)(x-a)$ (bài 02_04) khớp giá trị và độ dốc tại $a$. Muốn chính xác hơn, ta khớp thêm độ cong, rồi các đạo hàm bậc cao hơn. Kết quả là một đa thức, thứ máy tính tính được bằng cộng và nhân. Câu hỏi quan trọng là: **sai bao nhiêu?** Công thức Taylor trả lời câu hỏi đó.

## Đa thức Taylor

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Cho $f$ có đạo hàm đến cấp $n$ tại $a$. **Đa thức Taylor bậc $n$** của $f$ tại $a$ là

$$T_n(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k=f(a)+f'(a)(x-a)+\frac{f''(a)}{2!}(x-a)^2+\cdots+\frac{f^{(n)}(a)}{n!}(x-a)^n .$$

Khi $a=0$ ta gọi là đa thức **Maclaurin**. Hiệu $R_n(x)=f(x)-T_n(x)$ là **phần dư**.
</div>

Hệ số $\tfrac{f^{(k)}(a)}{k!}$ được chọn để $T_n^{(k)}(a)=f^{(k)}(a)$ với $k=0,\dots,n$: đạo hàm cấp $k$ của $(x-a)^k$ là $k!$, còn các số hạng khác triệt tiêu tại $a$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $f(x)=e^x$, mọi đạo hàm bằng $e^x$, bằng 1 tại 0, nên $T_n(x)=1+x+\tfrac{x^2}{2!}+\cdots+\tfrac{x^n}{n!}$. Với $f(x)=\sin x$, các đạo hàm tại 0 lặp lại $0,1,0,-1$, nên $T_5(x)=x-\tfrac{x^3}{6}+\tfrac{x^5}{120}$ (và $T_6=T_5$).
</div>

## Phần dư dạng Lagrange

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Taylor).** Nếu $f$ có đạo hàm đến cấp $n+1$ trên một khoảng chứa $a$ và $x$, thì có $c$ nằm giữa $a$ và $x$ sao cho

$$f(x)=T_n(x)+\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cố định $x$ và đặt, với $t$ giữa $a$ và $x$,

$$\varphi(t)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(t)}{k!}(x-t)^k,\qquad \psi(t)=(x-t)^{n+1}.$$

Ta có $\varphi(x)=0$, $\varphi(a)=R_n(x)$, $\psi(x)=0$, $\psi(a)=(x-a)^{n+1}$. Khi lấy đạo hàm $\varphi$, các số hạng triệt tiêu từng cặp (tổng lồng), chỉ còn $\varphi\'(t)=-\dfrac{f^{(n+1)}(t)}{n!}(x-t)^n$. Còn $\psi\'(t)=-(n+1)(x-t)^n$. Theo định lý giá trị trung bình Cauchy (bài 02_05), có $c$ giữa $a$ và $x$ với

$$\frac{\varphi(a)-\varphi(x)}{\psi(a)-\psi(x)}=\frac{\varphi'(c)}{\psi'(c)}=\frac{f^{(n+1)}(c)}{(n+1)!},$$

tức $R_n(x)=\dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$.
</div>

Với $n=0$ đây chính là định lý Lagrange $f(x)-f(a)=f\'(c)(x-a)$. Hệ quả thực hành: nếu $\vert f^{(n+1)}\vert \le M$ giữa $a$ và $x$ thì

$$|R_n(x)|\le\frac{M}{(n+1)!}|x-a|^{n+1}.$$

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính $e$).** Với $x=1$, $n=7$: $T_7(1)=1+1+\tfrac12+\cdots+\tfrac1{5040}=2.718254$. Vì $e^c\le e<3$ với $c\in(0,1)$, sai số không quá $\tfrac{3}{8!}=7.4\times10^{-5}$. Thực tế $e-T_7(1)=2.8\times10^{-5}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính $\sin0.5$).** Dùng $T_5=T_6$ và $\vert \sin^{(7)}\vert \le1$: $\sin0.5\approx0.5-\tfrac{0.125}6+\tfrac{0.03125}{120}=0.4794271$, với sai số không quá $\tfrac{0.5^7}{7!}=1.55\times10^{-6}$. Giá trị thật $0.4794255$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính $\sqrt{1.1}$).** Với $f(x)=\sqrt{1+x}$: $f\'(0)=\tfrac12$, $f\'\'(0)=-\tfrac14$, nên $T_2(x)=1+\tfrac x2-\tfrac{x^2}8$ và $\sqrt{1.1}\approx1.04875$. Ta có $f\'\'\'(c)=\tfrac38(1+c)^{-5/2}\le\tfrac38$ với $c>0$, nên $\vert R_2(0.1)\vert \le\tfrac{3/8}{6}(0.1)^3=6.25\times10^{-5}$. Giá trị thật $1.0488088$, sai số $5.9\times10^{-5}$.
</div>

## Phần dư dạng Peano và giới hạn

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Peano).** Nếu $f$ có đạo hàm đến cấp $n$ liên tục gần $a$ thì $f(x)=T_n(x)+o\big((x-a)^n\big)$ khi $x\to a$, nghĩa là $\dfrac{R_n(x)}{(x-a)^n}\to0$.
</div>

Với $f$ có đạo hàm cấp $n+1$ bị chặn, điều này suy ngay từ định lý 1. Dạng Peano thay thế nhiều lần dùng quy tắc L'Hôpital:

$$\lim_{x\to0}\frac{\sin x-x}{x^3}=\lim_{x\to0}\frac{-\tfrac{x^3}6+o(x^3)}{x^3}=-\frac16 .$$

{% include interactive-frame.html path="interactives/chapter08/taylor-polynomial.html" title="Đa thức Taylor và phần dư" description="Chọn hàm, tâm a và bậc n; đoạn đỏ là phần dư tại x." height="720px" %}

## Ứng dụng

**Vật lý: con lắc nhỏ.** Phương trình con lắc $\theta\'\'=-\tfrac gL\sin\theta$ không giải được bằng hàm sơ cấp. Với góc nhỏ, $\sin\theta\approx\theta$ cho dao động điều hoà chu kỳ $2\pi\sqrt{L/g}$. Sai số $\vert \sin\theta-\theta\vert \le\tfrac{\theta^3}6$: với $\theta=0.2$ rad (khoảng $11.5^\circ$) sai số tương đối dưới $0.7\%$.

**Học máy: xấp xỉ bậc hai và phương pháp Newton.** Gần điểm $w$, hàm mất mát $L(w+h)\approx L(w)+L\'(w)h+\tfrac12L\'\'(w)h^2$. Cực tiểu hoá đa thức bậc hai này theo $h$ cho $h=-\tfrac{L\'(w)}{L\'\'(w)}$: đó là bước Newton (bài 03_05). Gradient descent dùng xấp xỉ bậc một, nên cần chọn tốc độ học; Newton dùng thêm độ cong.

## Bài tập

**Cơ bản.**

1. Viết $T_3$ của $\ln(1+x)$ tại 0.
2. Viết $T_4$ của $\cos x$ tại 0, và $T_2$ của $\tfrac1x$ tại $a=1$.

<details markdown="1">
<summary>Đáp án</summary>

1. $x-\tfrac{x^2}2+\tfrac{x^3}3$.
2. $1-\tfrac{x^2}2+\tfrac{x^4}{24}$; $1-(x-1)+(x-1)^2$.

</details>

**Trung bình.**

3. Cần bậc $n$ nhỏ nhất bằng bao nhiêu để $T_n(0.1)$ xấp xỉ $e^{0.1}$ với sai số dưới $10^{-6}$?
4. Tính $\displaystyle\lim_{x\to0}\frac{e^x-1-x}{x^2}$ và $\displaystyle\lim_{x\to0}\frac{1-\cos x}{x^2}$ bằng khai triển Taylor.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Sai số $\le\tfrac{e^{0.1}(0.1)^{n+1}}{(n+1)!}$. Với $n=3$: $4.6\times10^{-6}$, chưa đủ; với $n=4$: $9.2\times10^{-8}$. Vậy $n=4$.
4. $\tfrac12$ và $\tfrac12$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh $\cos x\ge1-\tfrac{x^2}2$ với mọi $x$.
6. Chứng minh $e$ là số vô tỉ. Gợi ý: giả sử $e=\tfrac pq$, nhân $e=T_q(1)+R_q(1)$ với $q!$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Đặt $g(x)=\cos x-1+\tfrac{x^2}2$. Ta có $g(0)=0$, $g\'(x)=x-\sin x\ge0$ khi $x\ge0$; $g$ chẵn.
6. $q!\,e$ và $q!\,T_q(1)$ là số nguyên, nên $q!\,R_q(1)=q!\tfrac{e^c}{(q+1)!}=\tfrac{e^c}{q+1}$ là số nguyên. Nhưng $0<\tfrac{e^c}{q+1}<\tfrac3{q+1}<1$ khi $q\ge2$ (và $e$ không là số nguyên). Mâu thuẫn.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Khai triển đa thức $f(x) = x^3 - 2x^2 + 3x + 5$ theo lũy thừa của $(x - 2)$.
8. Viết đa thức Taylor bậc $n$ của $f(x) = \dfrac{1}{x}$ tại $a = 1$ và viết biểu thức phần dư Lagrange $R_n(x)$.
9. Dùng công thức Taylor tại $0$ của $(1 + x)^{1/3}$ để tính gần đúng $\sqrt[3]{1.03}$ với sai số nhỏ hơn $10^{-5}$.
10. Dùng phần dư Peano tính giới hạn $\displaystyle\lim_{x\to 0}\frac{\tan x - \sin x}{x^3}$.
11. Tính $\displaystyle\lim_{x\to 0}\frac{\ln(1+x) - x + \frac{x^2}{2}}{x^3}$ và $\displaystyle\lim_{x\to 0}\frac{e^x \sin x - x(1+x)}{x^3}$.
12. Chứng minh $x - \dfrac{x^3}{6} < \sin x < x$ với mọi $x > 0$ bằng công thức Taylor với phần dư Lagrange.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $f(2) = 11$, $f'(2) = 7$, $f''(2) = 8$, $f'''(2) = 6$, nên $f(x) = 11 + 7(x-2) + 4(x-2)^2 + (x-2)^3$.
8. $f^{(k)}(1) = (-1)^k k!$, nên $T_n(x) = \sum_{k=0}^n (-1)^k (x-1)^k$ và $R_n(x) = \dfrac{(-1)^{n+1}}{c^{n+2}}(x-1)^{n+1}$ với $c$ nằm giữa $1$ và $x$.
9. $T_2(x) = 1 + \frac{1}{3}x - \frac{1}{9}x^2$. Tại $x = 0.03$: $T_2(0.03) = 1.0099$. Phần dư $\lvert R_2(0.03)\rvert = \frac{5}{81(1+c)^{8/3}}(0.03)^3 < 2 \times 10^{-6} < 10^{-5}$.
10. $\tan x = x + \frac{x^3}{3} + o(x^3)$, $\sin x = x - \frac{x^3}{6} + o(x^3) \implies \frac{\tan x - \sin x}{x^3} = \frac{1}{2} + o(1) \to \frac{1}{2}$.
11. Giới hạn thứ nhất: $\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} + o(x^3) \implies \frac{1}{3}$. Giới hạn thứ hai: $e^x\sin x = (1 + x + \frac{x^2}{2} + o(x^2))(x - \frac{x^3}{6} + o(x^3)) = x + x^2 + \frac{x^3}{3} + o(x^3) \implies \frac{1}{3}$.
12. Với $x \in (0, \pi)$: $\sin x = x - \frac{\sin c_1}{2}x^2 < x$ và $\sin x = x - \frac{x^3}{6} + \frac{\sin c_2}{24}x^4 > x - \frac{x^3}{6}$ (vì $c_1, c_2 \in (0, \pi)$ nên $\sin c_i > 0$). Với $x \ge \pi$, hiển nhiên $\sin x \le 1 < x$ và $x - \frac{x^3}{6} < -2 < \sin x$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $T_n(x)=\sum_{k=0}^n\tfrac{f^{(k)}(a)}{k!}(x-a)^k$ khớp $f$ đến đạo hàm cấp $n$ tại $a$.
- Lagrange: $R_n(x)=\tfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$, nên $\vert R_n\vert \le\tfrac{M\vert x-a\vert ^{n+1}}{(n+1)!}$.
- Peano: $R_n=o\big((x-a)^n\big)$, dùng để tính giới hạn.
- Ứng dụng: $\sin\theta\approx\theta$ cho con lắc, xấp xỉ bậc hai dẫn đến phương pháp Newton.
</div>
