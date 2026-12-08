---
layout: post
title: "Đạo hàm theo hướng và gradient"
chapter: '11'
order: 2
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Đạo hàm theo hướng, vectơ gradient, chứng minh gradient là hướng tăng nhanh nhất và vuông góc với đường mức; mặt phẳng tiếp xúc của mặt mức; gradient descent trong học máy."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tính đạo hàm theo hướng bằng công thức $D_uf=\nabla f\cdot u$;
- chứng minh gradient là hướng tăng nhanh nhất và vuông góc với đường mức;
- viết mặt phẳng tiếp xúc của mặt mức $F(x,y,z)=c$;
- hiểu bước cập nhật của gradient descent.

</div>

## Vì sao cần bài này

Đạo hàm riêng chỉ cho tốc độ thay đổi theo hai hướng trục. Người leo núi muốn biết: đi theo hướng bất kỳ thì dốc bao nhiêu, và hướng nào dốc nhất? Câu trả lời là vectơ gradient. Trong học máy, huấn luyện mô hình là đi ngược gradient của hàm mất mát.

## Đạo hàm theo hướng và gradient

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Với vectơ đơn vị $u$, **đạo hàm theo hướng** $u$ của $f$ tại $a$ là

$$D_uf(a)=\lim_{h\to0}\frac{f(a+hu)-f(a)}{h}.$$

**Gradient** của $f$ là vectơ các đạo hàm riêng: $\nabla f=(f_x,f_y)$ (hay $(f_x,f_y,f_z)$ trong không gian).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f$ khả vi tại $a$ thì $D_uf(a)=\nabla f(a)\cdot u$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $g(h)=f(a+hu)=f(a_1+hu_1,a_2+hu_2)$. Theo định nghĩa, $D_uf(a)=g\'(0)$. Theo quy tắc chuỗi (bài 11_01), $g\'(0)=f_x(a)u_1+f_y(a)u_2=\nabla f(a)\cdot u$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f=x^2+3xy$ tại $(1,2)$ theo hướng $(3,4)$. Vectơ đơn vị $u=(3,4)/5$; $\nabla f=(2x+3y,3x)=(8,3)$. Vậy $D_uf=(8\cdot3+3\cdot4)/5=36/5=7.2$.
</div>

## Hướng tăng nhanh nhất

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Giả sử $f$ khả vi tại $a$ và $\nabla f(a)\ne0$.

1. Giá trị lớn nhất của $D_uf(a)$ là $\lVert\nabla f(a)\rVert$, đạt khi $u=\nabla f(a)/\lVert\nabla f(a)\rVert$; giá trị nhỏ nhất là $-\lVert\nabla f(a)\rVert$, theo hướng ngược lại.
2. $\nabla f(a)$ vuông góc với đường mức (mặt mức) của $f$ đi qua $a$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Gọi $\theta$ là góc giữa $\nabla f$ và $u$. Vì $\lVert u\rVert=1$, $D_uf=\nabla f\cdot u=\lVert\nabla f\rVert\cos\theta$, lớn nhất khi $\theta=0$, nhỏ nhất khi $\theta=\pi$.

(2) Lấy đường cong khả vi $r(t)$ nằm trên mức $f=c$ với $r(0)=a$. Khi đó $f(r(t))=c$ với mọi $t$; lấy đạo hàm bằng quy tắc chuỗi: $\nabla f(r(t))\cdot r\'(t)=0$. Tại $t=0$, $\nabla f(a)$ vuông góc với vectơ tiếp tuyến $r\'(0)$. Điều này đúng với mọi đường cong như vậy, nên $\nabla f(a)$ vuông góc với mức.
</div>

{% include interactive-frame.html path="interactives/chapter11/gradient-directional.html" title="Đạo hàm theo hướng và gradient" description="Kéo điểm và xoay hướng u; D_u f lớn nhất theo hướng gradient." height="700px" %}

{% include reel.html src="gradient-steepest-ascent.mp4" caption="Quả bóng trên đồi: xoay hướng u để thấy D_u f = ∇f · u, gradient vuông góc đường mức và chỉ hướng dốc nhất; tính tay gradient của x² + 3y², đi dọc đường mức thì ∇f · u = 0, và gradient descent với các bước η khác nhau (êm, zíc zắc, phân kỳ) (video không lời, khoảng 3 phút 3 giây)." %}

{% include reel.html src="gradient-ascent-mountain-3d.mp4" caption="Leo núi 3D theo gradient: đường mức là các lát cắt cùng độ cao; xoay mũi tên quanh một điểm để đo đạo hàm theo hướng (xuống dốc, đi ngang, lên dốc, dốc nhất); gradient vuông góc đường mức và D_u h = |∇h| · cos α; leo từng bước, đo lại ở mỗi điểm, tới đỉnh thì ∇h = 0; bẫy cực đại địa phương và điểm yên ngựa; lật núi thành thung lũng để chạy gradient descent với η nhỏ, vừa, lớn (video không lời, 3 phút 20 giây)." %}

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhiệt độ).** Nhiệt độ trên tấm kim loại là $T=100e^{-(x^2+2y^2)}$. Tại $(1,1)$: $\nabla T=100e^{-3}(-2x,-4y)=100e^{-3}(-2,-4)$. Con kiến muốn ấm lên nhanh nhất phải đi theo hướng $(-1,-2)/\sqrt5$, với tốc độ tăng $100e^{-3}\sqrt{20}\approx22.3$ độ trên một đơn vị dài.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Mặt phẳng tiếp xúc của mặt mức).** Mặt cầu $x^2+y^2+z^2=14$ đi qua $(1,2,3)$. Pháp tuyến là $\nabla F=(2x,2y,2z)=(2,4,6)$, nên mặt phẳng tiếp xúc là $2(x-1)+4(y-2)+6(z-3)=0$, tức $x+2y+3z=14$.
</div>

## Ứng dụng: gradient descent (học máy)

Muốn giảm hàm mất mát $L(w)$, ta đi theo hướng giảm nhanh nhất $-\nabla L$:

$$w\leftarrow w-\eta\,\nabla L(w),$$

với $\eta>0$ là tốc độ học. Xét $L=(w_1-1)^2+10w_2^2$, $\nabla L=(2(w_1-1),20w_2)$. Mỗi bước nhân $w_2$ với $1-20\eta$ và $w_1-1$ với $1-2\eta$.

- $\eta=0.05$ từ $(0,1)$: một bước đến $(0.1,0)$. Thành phần $w_2$ hội tụ ngay, $w_1$ còn chậm.
- $\eta=0.1$: $w_2$ bị nhân với $-1$, dao động $1,-1,1,\dots$ mãi mãi.

Đường mức dẹt (hệ số 1 và 10 chênh nhau) làm gradient descent khó chọn $\eta$; đây là lý do có các phương pháp như momentum, Adam, hay Newton (bài 11_04).

{% include interactive-frame.html path="interactives/chapter11/gradient-descent.html" title="Đi xuống theo gradient" description="Đổi tốc độ học và điểm xuất phát, xem đường đi và giá trị f." height="700px" %}

## Bài tập

**Cơ bản.**

1. $f=xe^y$. Tính $\nabla f(2,0)$ và $D_uf(2,0)$ với $u=(1,1)/\sqrt2$.
2. $f=\ln(x^2+y^2)$. Tìm hướng và tốc độ tăng nhanh nhất tại $(1,1)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\nabla f=(e^y,xe^y)=(1,2)$; $D_uf=3/\sqrt2$.
2. $\nabla f=\big(\tfrac{2x}{x^2+y^2},\tfrac{2y}{x^2+y^2}\big)=(1,1)$; hướng $(1,1)/\sqrt2$, tốc độ $\sqrt2$.

</details>

**Trung bình.**

3. Dùng gradient của $F=x^2+y^2-z$, viết mặt phẳng tiếp xúc của $z=x^2+y^2$ tại $(1,1,2)$.
4. Tại $(2,1)$, theo hướng nào thì $f=x^2-y^2$ không đổi (tức thời)?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\nabla F=(2,2,-1)$: $2(x-1)+2(y-1)-(z-2)=0$, tức $z=2x+2y-2$.
4. $\nabla f=(4,-2)$; hướng vuông góc: $\pm(1,2)/\sqrt5$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh $\nabla(fg)=f\nabla g+g\nabla f$.
6. Với $L(w)=\lambda w^2$, $\lambda>0$, chứng minh gradient descent hội tụ về 0 với mọi điểm đầu khi và chỉ khi $0<\eta<1/\lambda$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Áp dụng quy tắc tích cho từng đạo hàm riêng.
6. $w_{k+1}=(1-2\eta\lambda)w_k$, nên $w_k=(1-2\eta\lambda)^kw_0\to0$ khi và chỉ khi $\lvert1-2\eta\lambda\rvert<1$, tức $0<\eta<1/\lambda$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Tính đạo hàm theo hướng của $f(x, y, z) = xy^2 - 4x^2 y + z^2$ tại điểm $P(1, -1, 2)$ theo hướng vectơ $\mathbf{v} = (6, 2, -3)$.
8. Tại điểm $P(1, 2)$, hàm $f(x, y) = x e^{x - y}$ tăng nhanh nhất theo hướng nào, với tốc độ tăng cực đại bằng bao nhiêu?
9. Viết phương trình mặt phẳng tiếp xúc và đường thẳng pháp tuyến của mặt mức $x^2 + 2y^2 - 3z^2 = 3$ tại điểm $M(2, -1, 1)$.
10. Tìm góc giữa hai mặt $x^2 + y^2 + z^2 = 6$ và $z = x^2 + y^2$ tại giao điểm $P(1, 1, 2)$.
11. Chứng minh rằng với hàm đối xứng tròn $f(x, y) = \varphi(r)$ ($r = \sqrt{x^2 + y^2} > 0$, $\varphi$ khả vi), ta có $\nabla f(x, y) = \varphi'(r)\,\dfrac{\mathbf{r}}{r}$ và $\lVert\nabla f\rVert = \lvert\varphi'(r)\rvert$.
12. Trường nhiệt độ trên mặt phẳng là $T(x, y) = \dfrac{100}{1 + x^2 + 2y^2}$. Từ điểm $(1, 1)$, cần đi theo hướng vectơ đơn vị nào để nhiệt độ giảm nhanh nhất, và hướng nào để nhiệt độ không đổi tức thời ($D_{\mathbf{u}} T = 0$)?
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\nabla f(1, -1, 2) = (9, -6, 4)$; vectơ đơn vị $\mathbf{u} = \frac{1}{7}(6, 2, -3) \implies D_{\mathbf{u}} f(P) = \frac{54 - 12 - 12}{7} = \frac{30}{7}$.
8. $\nabla f = \big((1 + x)e^{x-y},\, -x e^{x-y}\big) \implies \nabla f(1, 2) = (2e^{-1}, -e^{-1})$. Hướng tăng nhanh nhất là $\frac{(2, -1)}{\sqrt{5}}$, tốc độ cực đại $\frac{\sqrt{5}}{e}$.
9. $\nabla F(2, -1, 1) = (4, -4, -6)$. Tiếp diện: $2x - 2y - 3z - 3 = 0$; pháp tuyến: $\frac{x - 2}{2} = \frac{y + 1}{-2} = \frac{z - 1}{-3}$.
10. $\nabla F_1(1, 1, 2) = (2, 2, 4)$, $\nabla F_2(1, 1, 2) = (2, 2, -1) \implies \cos\theta = \frac{4 + 4 - 4}{2\sqrt{6}\cdot 3} = \frac{\sqrt{6}}{9}$, nên $\theta = \arccos\!\left(\frac{\sqrt{6}}{9}\right)$.
11. Vì $\frac{\partial r}{\partial x} = \frac{x}{r}$ và $\frac{\partial r}{\partial y} = \frac{y}{r}$, theo quy tắc chuỗi $\nabla f = \varphi'(r)\left(\frac{x}{r}, \frac{y}{r}\right) = \varphi'(r)\frac{\mathbf{r}}{r}$, suy ra $\lVert\nabla f\rVert = \lvert\varphi'(r)\rvert$.
12. $\nabla T(1, 1) = -\frac{25}{2}(1, 2)$. Giảm nhanh nhất theo hướng $-\nabla T$: $\mathbf{u} = \frac{(1, 2)}{\sqrt{5}}$; nhiệt độ không đổi theo hai hướng vuông góc $\pm\frac{(-2, 1)}{\sqrt{5}}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $D_uf=\nabla f\cdot u=\lVert\nabla f\rVert\cos\theta$.
- Gradient chỉ hướng tăng nhanh nhất, độ lớn là tốc độ tăng đó; nó vuông góc với đường mức.
- Mặt mức $F=c$ có pháp tuyến $\nabla F$.
- Gradient descent: $w\leftarrow w-\eta\nabla L$; $\eta$ quá lớn gây dao động hoặc phân kỳ.
</div>
