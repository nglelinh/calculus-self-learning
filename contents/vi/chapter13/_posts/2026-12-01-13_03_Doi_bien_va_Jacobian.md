---
layout: post
title: "Đổi biến và Jacobian"
chapter: '13'
order: 3
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Công thức đổi biến trong tích phân kép, trị tuyệt đối Jacobian là hệ số co giãn diện tích; toạ độ cực dA = r dr dθ, đổi biến tuyến tính; thể tích hình cầu và diện tích elip."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- phát biểu công thức đổi biến và giải thích vì sao xuất hiện $\lvert J\rvert$;
- tính tích phân trên hình tròn, hình vành khăn bằng toạ độ cực;
- chọn phép đổi biến tuyến tính để biến miền xiên thành hình chữ nhật.

</div>

## Vì sao cần bài này

Một biến, phép thế $x=g(u)$ cho $dx=g\'(u)\,du$. Hai biến, một ô nhỏ $du\,dv$ bị phép đổi biến kéo giãn thành hình bình hành, và hệ số co giãn diện tích là $\lvert\det J\rvert$. Với miền tròn, toạ độ cực biến bài toán khó thành dễ; với các miền xiên, đổi biến tuyến tính làm điều tương tự.

## Công thức đổi biến

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Cho $T(u,v)=(x(u,v),y(u,v))$ có đạo hàm riêng liên tục, song ánh từ miền $S$ lên $D$, với Jacobian $J=\dfrac{\partial(x,y)}{\partial(u,v)}=\det\begin{pmatrix}x_u&x_v\\\\y_u&y_v\end{pmatrix}\ne0$ (trừ trên tập diện tích 0). Với $f$ liên tục trên $D$:

$$\iint_Df(x,y)\,dx\,dy=\iint_Sf(T(u,v))\,\lvert J(u,v)\rvert\,du\,dv.$$

</div>

<div class="textbook-proof" markdown="1">
**Ý chính của chứng minh.** Ô chữ nhật nhỏ $[u,u+\Delta u]\times[v,v+\Delta v]$ bị $T$ biến thành một miền gần với hình bình hành có cạnh $T_u\Delta u$ và $T_v\Delta v$ (xấp xỉ tuyến tính $T(a+h)\approx T(a)+J_T(a)h$, bài 11_01). Diện tích hình bình hành là $\lvert\det(T_u,T_v)\rvert\Delta u\Delta v=\lvert J\rvert\Delta u\Delta v$. Do đó tổng Riemann $\sum f(T(u_i,v_j))\lvert J\rvert\Delta u\Delta v$ trên $S$ xấp xỉ tổng Riemann của $f$ trên $D$; đánh giá sai số đều (nhờ đạo hàm riêng liên tục) cho thấy hai giới hạn bằng nhau.
</div>

{% include reel.html src="jacobian-area-scaling.mp4" caption="Định thức Jacobi là hệ số phóng diện tích: từ phép biến đổi tuyến tính, phép cong, đến tích phân Gauss bằng toạ độ cực; lưới cực với dA = r dr dθ, ví dụ ∬(x² + y²) dA và nửa cầu, định thức âm làm lật hướng, và phép đổi biến u = x + y, v = y − x (video không lời, khoảng 3 phút 1 giây)." %}

{% include interactive-frame.html path="interactives/chapter13/change-of-variables.html" title="Lưới đổi biến và hệ số |J|" description="Toạ độ cực, phép tuyến tính, (u² − v², 2uv): so diện tích ô ảnh với |J|·ΔuΔv." height="720px" %}

## Toạ độ cực

Với $x=r\cos\theta$, $y=r\sin\theta$, $J=r$ (bài 11_01), nên

$$dA=r\,dr\,d\theta.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $\iint_{x^2+y^2\le4}(x^2+y^2)\,dA=\int_0^{2\pi}\int_0^2r^2\cdot r\,dr\,d\theta=2\pi\cdot4=8\pi.$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Thể tích hình cầu).** Hình cầu bán kính $R$ gồm hai nửa, mỗi nửa nằm dưới $z=\sqrt{R^2-x^2-y^2}$ trên hình tròn bán kính $R$:

$$V=2\int_0^{2\pi}\int_0^R\sqrt{R^2-r^2}\,r\,dr\,d\theta=4\pi\Big[-\tfrac13(R^2-r^2)^{3/2}\Big]_0^R=\frac43\pi R^3.$$

</div>

## Đổi biến tuyến tính

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $\iint_D(x+y)^2\,dA$, $D$ là hình vuông xoay $\lvert x+y\rvert\le1$, $\lvert x-y\rvert\le1$. Đặt $u=x+y$, $v=x-y$, tức $x=\tfrac{u+v}2$, $y=\tfrac{u-v}2$:

$$J=\det\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix}=-\tfrac12,\qquad\iint_D(x+y)^2\,dA=\int_{-1}^1\int_{-1}^1u^2\cdot\tfrac12\,du\,dv=\tfrac23.$$

</div>

## Ứng dụng

**Diện tích elip.** Với $x=au$, $y=bv$, elip $\tfrac{x^2}{a^2}+\tfrac{y^2}{b^2}\le1$ là ảnh của hình tròn đơn vị và $J=ab$, nên diện tích là $\pi ab$. Đây là ví dụ đơn giản nhất của nhận xét: phép biến đổi tuyến tính $A$ nhân mọi diện tích với $\lvert\det A\rvert$ (Đại số tuyến tính).

**Vật lý.** Đĩa bán kính $R$ có mật độ $\sigma=k\sqrt{x^2+y^2}$ (đặc hơn ở mép) có khối lượng $\int_0^{2\pi}\int_0^Rkr\cdot r\,dr\,d\theta=\tfrac23\pi kR^3$.

## Bài tập

**Cơ bản.**

1. $\iint_{x^2+y^2\le1}e^{-(x^2+y^2)}\,dA$.
2. $\iint_{1\le x^2+y^2\le4}\dfrac{dA}{x^2+y^2}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $2\pi\int_0^1e^{-r^2}r\,dr=\pi(1-e^{-1})$.
2. $2\pi\int_1^2\tfrac{dr}r=2\pi\ln2$.

</details>

**Trung bình.**

3. $\iint_Dxy\,dA$, $D$ là phần tư hình tròn đơn vị trong góc phần tư thứ nhất.
4. Chứng minh $\dfrac{\partial(x,y)}{\partial(u,v)}\cdot\dfrac{\partial(u,v)}{\partial(x,y)}=1$ và dùng nó tính Jacobian của phép đổi biến ở ví dụ 3 theo cách khác.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta\int_0^1r^3dr=\tfrac12\cdot\tfrac14=\tfrac18$.
4. Theo quy tắc chuỗi, tích hai ma trận Jacobi là ma trận đơn vị; lấy định thức. $\tfrac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}1&1\\\\1&-1\end{pmatrix}=-2$, nên $J=-\tfrac12$.
{: start="3"}

</details>

**Nâng cao.**

5. Tính $\iint_De^{(x-y)/(x+y)}\,dA$ với $D$ là tam giác $x,y\ge0$, $x+y\le1$.
6. Vì sao trong công thức có $\lvert J\rvert$ chứ không phải $J$, trong khi một biến ta viết $dx=g\'(u)\,du$ có dấu?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $u=x-y$, $v=x+y$, $\lvert J\rvert=\tfrac12$, miền $0\le v\le1$, $-v\le u\le v$: $\tfrac12\int_0^1v(e-e^{-1})\,dv=\tfrac{e-e^{-1}}4\approx0.588$.
6. Một biến, dấu được bù bởi việc đảo cận ($\int_a^b=-\int_b^a$). Tích phân kép trên miền không có hướng, nên ta dùng diện tích, luôn dương.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Chuyển sang toạ độ cực tính $\iint_D\sqrt{4-x^2-y^2}\,dA$ trên nửa đĩa $x^2+y^2\le4$, $y\ge0$.
8. Tính $\iint_D\arctan\dfrac yx\,dA$ với $D=\lbrace(x,y):1\le x^2+y^2\le4,\ 0\le y\le x\rbrace$.
9. Dùng phép đổi biến $u=xy$, $v=\dfrac yx$ tính $\iint_D\dfrac yx\,dA$ trên miền $1\le xy\le2$, $1\le\dfrac yx\le4$, $x,y>0$.
10. Dùng phép đổi biến tuyến tính $u=x+y$, $v=x-2y$ tính $\iint_D(x+y)^2\,dA$ trên hình bình hành giới hạn bởi $x+y=0$, $x+y=2$, $x-2y=0$, $x-2y=3$.
11. Đặt $I=\int_0^\infty e^{-x^2}\,dx$. Kẹp hình vuông $[0,R]^2$ giữa hai hình quạt $r\le R$ và $r\le R\sqrt2$ trong góc phần tư thứ nhất để chứng minh $I=\dfrac{\sqrt\pi}{2}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $\int_0^\pi\int_0^2\sqrt{4-r^2}\,r\,dr\,d\theta=\pi\cdot\tfrac83=\dfrac{8\pi}{3}$.
8. Trong cực, $\arctan(y/x)=\theta\in[0,\pi/4]$, $r\in[1,2]$: $\big(\int_0^{\pi/4}\theta\,d\theta\big)\big(\int_1^2 r\,dr\big)=\tfrac{\pi^2}{32}\cdot\tfrac32=\dfrac{3\pi^2}{64}$.
9. $\dfrac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}y&x\\\\-y/x^2&1/x\end{pmatrix}=2\dfrac yx=2v$, nên $\lvert J\rvert=\dfrac1{2v}$. Tích phân là $\int_1^4\int_1^2 v\cdot\dfrac1{2v}\,du\,dv=\dfrac32$.
10. $\lvert\partial(u,v)/\partial(x,y)\rvert=\lvert-2-1\rvert=3\Rightarrow \lvert J\rvert=\tfrac13$. Kết quả $\tfrac13\int_0^3\int_0^2 u^2\,du\,dv=\dfrac83$.
11. $\tfrac\pi4(1-e^{-R^2})\le\big(\int_0^R e^{-x^2}\,dx\big)^2\le\tfrac\pi4(1-e^{-2R^2})$. Cho $R\to\infty$ suy ra $I^2=\tfrac\pi4$, nên $I=\tfrac{\sqrt\pi}{2}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $dx\,dy=\lvert J\rvert\,du\,dv$; $\lvert J\rvert$ là hệ số co giãn diện tích.
- Toạ độ cực: $dA=r\,dr\,d\theta$, hợp với miền tròn và hàm của $x^2+y^2$.
- Đổi biến tuyến tính biến hình bình hành thành hình chữ nhật.
- Phép biến đổi tuyến tính $A$ nhân diện tích với $\lvert\det A\rvert$.
</div>
