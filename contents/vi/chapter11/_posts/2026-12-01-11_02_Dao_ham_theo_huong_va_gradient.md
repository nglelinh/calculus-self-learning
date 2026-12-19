---
layout: post
title: "Đạo hàm theo hướng và gradient"
chapter: '11'
order: 2
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Đạo hàm theo hướng, vector gradient, chứng minh gradient là hướng tăng nhanh nhất và vuông góc với đường đồng mức; mặt phẳng tiếp xúc của mặt đồng mức; gradient descent trong học máy."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích đạo hàm theo hướng là tốc độ thay đổi dọc theo một hướng bất kỳ;
- tính $D_uf=\nabla f\cdot u$ và chứng minh được hai tính chất vàng của vector gradient $\nabla f$;
- dùng $\nabla F$ làm vector pháp tuyến để viết mặt phẳng tiếp xúc của mặt đồng mức $F(x,y,z)=c$;
- phân tích sự hội tụ và dao động của thuật toán gradient descent theo tốc độ học $\eta$.

</div>

## 1. Bài toán mở đầu: Hướng nào dốc nhất trên sườn núi?

Đạo hàm riêng $f_x$ và $f_y$ chỉ cho bạn độ dốc nếu bạn đi đúng về phía Đông hoặc phía Bắc. Nhưng người leo núi (hoặc một thuật toán tìm cực tiểu) cần tự do xoay theo **mọi hướng** $\mathbf{u}$:

1. Nếu đi theo hướng chéo $\mathbf{u} = (\cos\theta, \sin\theta)$, độ dốc thực tế là bao nhiêu?
2. Có tồn tại một hướng duy nhất giúp bạn leo lên **nhanh nhất**, và hướng nào khiến độ cao **không đổi** (đi ngang theo đường đồng mức)?

**Câu hỏi:** Ta có phải tính lại giới hạn cho vô số hướng $\mathbf{u}$, hay chỉ cần biết $f_x$ và $f_y$ là suy ra được độ dốc theo mọi hướng?

## 2. Trực giác và Định nghĩa: Kết hợp từ hai hướng trục

![Vector gradient vuông góc với đường đồng mức]({{ site.baseurl }}/img/chapter11/11_02_gradient_orthogonal_contours.svg)
*Vector gradient $\nabla f$ luôn vuông góc với đường đồng mức đi qua điểm xét và chỉ theo hướng hàm tăng nhanh nhất.*

Nhờ quy tắc chuỗi (bài 11_01), nếu hàm $f$ khả vi tại $a$, thì chuyển động thẳng $a + h\mathbf{u}$ với vector đơn vị $\mathbf{u} = (u_1, u_2)$ chỉ là sự kết hợp tuyến tính của hai thành phần $u_1$ theo trục $Ox$ và $u_2$ theo trục $Oy$. Do đó, ta không cần tính giới hạn lại cho từng hướng: chỉ cần gom $(f_x, f_y)$ thành một vector — **vector gradient** $\nabla f$ — rồi lấy tích vô hướng với $\mathbf{u}$.

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Với vector đơn vị $u$ ($\lVert u\rVert = 1$), **đạo hàm theo hướng** $u$ của $f$ tại $a$ là

$$D_uf(a)=\lim_{h\to 0}\frac{f(a+hu)-f(a)}{h}.$$

**Gradient** của $f$ là vector các đạo hàm riêng: $\nabla f=(f_x,f_y)$ (hoặc $(f_x,f_y,f_z)$ trong $\mathbb{R}^3$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức tính $D_uf$).** Nếu $f$ khả vi tại $a$ thì $D_uf(a)=\nabla f(a)\cdot u$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $g(h)=f(a+hu)=f(a_1+hu_1,a_2+hu_2)$. Theo định nghĩa, $D_uf(a)=g'(0)$. Áp dụng quy tắc chuỗi (bài 11_01), $g'(0)=f_x(a)u_1+f_y(a)u_2=\nabla f(a)\cdot u$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính đạo hàm của $f=x^2+3xy$ tại $(1,2)$ theo hướng vector $\mathbf{v}=(3,4)$.
- Chuẩn hóa thành vector đơn vị: $u=\dfrac{(3,4)}{5}$ (cần lưu ý chuẩn hóa vector hướng về độ dài đơn vị).
- Tính gradient: $\nabla f=(2x+3y,3x) \implies \nabla f(1,2)=(8,3)$.
- Đạo hàm theo hướng: $D_uf=(8\cdot 3+3\cdot 4)/5=36/5=7.2$.
</div>

## 3. Hai tính chất vàng của Gradient

Từ công thức tích vô hướng $D_uf = \nabla f \cdot u = \lVert\nabla f\rVert\lVert u\rVert\cos\theta = \lVert\nabla f\rVert\cos\theta$, các tính chất hình học của gradient được suy ra trực tiếp:

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Ý nghĩa hình học của Gradient).** Giả sử $f$ khả vi tại $a$ và $\nabla f(a)\ne 0$.

1. Giá trị lớn nhất của $D_uf(a)$ là $\lVert\nabla f(a)\rVert$, đạt khi $u=\dfrac{\nabla f(a)}{\lVert\nabla f(a)\rVert}$; giá trị nhỏ nhất là $-\lVert\nabla f(a)\rVert$, đạt theo hướng ngược lại $-\nabla f(a)$.
2. $\nabla f(a)$ luôn **vuông góc** với đường đồng mức (hay mặt đồng mức) của $f$ đi qua $a$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Vì $\lVert u\rVert=1$, $D_uf=\lVert\nabla f\rVert\cos\theta$ đạt cực đại khi $\cos\theta=1$ ($\theta=0$, cùng hướng $\nabla f$) và cực tiểu khi $\cos\theta=-1$ ($\theta=\pi$, ngược hướng $\nabla f$).

(2) Xét đường cong khả vi $r(t)$ bất kỳ nằm hoàn toàn trên đường đồng mức $f=c$ và đi qua $r(0)=a$. Khi đó $f(r(t))=c$ với mọi $t$. Lấy đạo hàm hai vế theo $t$ bằng quy tắc chuỗi: $\nabla f(r(t))\cdot r'(t)=0$. Tại $t=0$, $\nabla f(a)\cdot r'(0)=0$, tức $\nabla f(a)$ vuông góc với vector tiếp tuyến của mọi đường cong nằm trên mức đi qua $a$.
</div>

{% include interactive-frame.html path="interactives/chapter11/gradient-directional.html" title="Đạo hàm theo hướng và gradient" description="Kéo điểm và xoay hướng u; D_u f lớn nhất theo hướng gradient." height="700px" %}

{% include reel.html src="gradient-steepest-ascent.mp4" caption="Quả bóng trên đồi: xoay hướng u để thấy D_u f = ∇f · u, gradient vuông góc đường mức và chỉ hướng dốc nhất; tính tay gradient của x² + 3y², đi dọc đường mức thì ∇f · u = 0, và gradient descent với các bước η khác nhau (êm, zíc zắc, phân kỳ) (video không lời, khoảng 3 phút 3 giây)." %}

{% include reel.html src="gradient-ascent-mountain-3d.mp4" caption="Leo núi 3D theo gradient: đường mức là các lát cắt cùng độ cao; xoay mũi tên quanh một điểm để đo đạo hàm theo hướng (xuống dốc, đi ngang, lên dốc, dốc nhất); gradient vuông góc đường mức và D_u h = |∇h| · cos α; leo từng bước, đo lại ở mỗi điểm, tới đỉnh thì ∇h = 0; bẫy cực đại địa phương và điểm yên ngựa; lật núi thành thung lũng để chạy gradient descent với η nhỏ, vừa, lớn (video không lời, 3 phút 20 giây)." %}

{% include reel.html src="calc-1102-dir-deriv-gradient-dot.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Góc nhìn tích vô hướng D_u f = ∇f · u = ‖∇f‖ cos θ trên f(x, y) = x² + 2y² tại P(1, 1), xoay u đồng bộ với sóng cos θ qua 3 mốc 0°, 90°, 180° và kiểm chứng chuẩn hóa hướng v = (3, 4) (khoảng 3 phút 4 giây)." %}

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Truyền nhiệt).** Nhiệt độ trên tấm kim loại là $T=100e^{-(x^2+2y^2)}$. Tại $(1,1)$: $\nabla T=100e^{-3}(-2x,-4y)=100e^{-3}(-2,-4)$. Để ấm lên nhanh nhất, cần đi theo hướng $u=(-1,-2)/\sqrt5$, với tốc độ tăng cực đại $100e^{-3}\sqrt{20}\approx 22.3$ độ/đơn vị dài.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Mặt phẳng tiếp xúc của mặt đồng mức).** Mặt cầu $F(x,y,z)=x^2+y^2+z^2=14$ đi qua $(1,2,3)$. Nhờ tính chất (2), $\nabla F=(2x,2y,2z)=(2,4,6)$ là vector pháp tuyến của mặt cầu tại đó, nên mặt phẳng tiếp xúc là $2(x-1)+4(y-2)+6(z-3)=0$, tức $x+2y+3z=14$.
</div>

## 4. Ứng dụng: Gradient Descent trong Học máy

Muốn cực tiểu hóa hàm mất mát $L(w)$, tính chất (1) chỉ ra hướng giảm nhanh nhất tại chỗ là $-\nabla L(w)$:

$$w\leftarrow w-\eta\,\nabla L(w),$$

với $\eta>0$ là **tốc độ học** (learning rate).

Xét hàm mất mát có hai trục lệch tỷ lệ $L=(w_1-1)^2+10w_2^2$, $\nabla L=(2(w_1-1),20w_2)$. Mỗi bước cập nhật nhân $(w_1-1)$ với $(1-2\eta)$ và nhân $w_2$ với $(1-20\eta)$:
- Với $\eta=0.05$ từ $(0,1)$: $w_2$ nhảy ngay về $0$ sau một bước, còn $w_1$ tiến chậm tới $1$.
- Với $\eta=0.1$: $1 - 20(0.1) = -1$, nên $w_2$ dao động $1, -1, 1, \dots$ và không hội tụ.

Đường đồng mức bị kéo dẹt (tỷ lệ độ cong $10:1$) buộc $\eta$ phải rất nhỏ để không văng khỏi thung lũng hẹp, làm chậm trục còn lại — đó là động lực ra đời của momentum, Adam, và phương pháp Newton (bài 11_04).

{% include interactive-frame.html path="interactives/chapter11/gradient-descent.html" title="Đi xuống theo gradient" description="Đổi tốc độ học và điểm xuất phát, xem đường đi và giá trị f." height="700px" %}

## 5. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Cho $f=xe^y$. Tính $\nabla f(2,0)$ và $D_uf(2,0)$ với $u=(1,1)/\sqrt2$.
2. Cho $f=\ln(x^2+y^2)$. Tìm hướng và tốc độ tăng nhanh nhất tại $(1,1)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\nabla f=(e^y,xe^y)=(1,2)$; $D_uf=3/\sqrt2$.
2. $\nabla f=\big(\tfrac{2x}{x^2+y^2},\tfrac{2y}{x^2+y^2}\big)=(1,1)$; hướng $(1,1)/\sqrt2$, tốc độ $\sqrt2$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Dùng gradient của $F=x^2+y^2-z$, viết mặt phẳng tiếp xúc của $z=x^2+y^2$ tại $(1,1,2)$.
4. Tại $(2,1)$, cần đi theo hướng nào thì $f=x^2-y^2$ không thay đổi tức thời ($D_uf = 0$)?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\nabla F=(2,2,-1)$: $2(x-1)+2(y-1)-(z-2)=0$, tức $z=2x+2y-2$.
4. $\nabla f=(4,-2)$; hai hướng vuông góc với $\nabla f$ (tiếp xúc đường đồng mức): $\pm(1,2)/\sqrt5$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh quy tắc tích cho gradient: $\nabla(fg)=f\nabla g+g\nabla f$.
6. Với $L(w)=\lambda w^2$ ($\lambda>0$), chứng minh gradient descent hội tụ về $0$ với mọi điểm đầu $w_0 \ne 0$ khi và chỉ khi $0<\eta<1/\lambda$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Áp dụng quy tắc tích cho từng tọa độ đạo hàm riêng $\partial/\partial x_i$.
6. $w_{k+1}=(1-2\eta\lambda)w_k$, nên $w_k=(1-2\eta\lambda)^kw_0\to 0$ khi và chỉ khi $\lvert 1-2\eta\lambda\rvert < 1 \iff 0<\eta<1/\lambda$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Tại một điểm $a$, một bạn quên chuẩn hóa vector $\mathbf{v} = (3, 4)$ mà tính thẳng $\nabla f(a) \cdot \mathbf{v}$ rồi kết luận đó là đạo hàm theo hướng $\mathbf{v}$. Sai số giữa kết quả của bạn đó và $D_u f(a)$ thực sự là bao nhiêu lần?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Kết quả bị phóng đại đúng $\lVert\mathbf{v}\rVert = 5$ lần, vì $D_u f$ đo tốc độ thay đổi trên **một đơn vị độ dài** bước đi.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong hàm mất mát $L(w_1, w_2) = \lambda_1 w_1^2 + \lambda_2 w_2^2$ ($\lambda_2 \gg \lambda_1 > 0$), từ kết quả bài tập 6, ngưỡng $\eta$ tối đa để không phân kỳ bị khống chế bởi $\lambda_1$ hay $\lambda_2$? Và khi đó tốc độ hội tụ theo trục còn lại chậm như thế nào?
{: start="8"}

**Bổ sung (phong cách Demidovich).**

9. Tính đạo hàm theo hướng của $f(x, y, z) = xy^2 - 4x^2 y + z^2$ tại điểm $P(1, -1, 2)$ theo hướng vector $\mathbf{v} = (6, 2, -3)$.
10. Tại điểm $P(1, 2)$, hàm $f(x, y) = x e^{x - y}$ tăng nhanh nhất theo hướng nào, với tốc độ tăng cực đại bằng bao nhiêu?
11. Viết phương trình mặt phẳng tiếp xúc và đường thẳng pháp tuyến của mặt đồng mức $x^2 + 2y^2 - 3z^2 = 3$ tại điểm $M(2, -1, 1)$.
12. Tìm góc giữa hai mặt $x^2 + y^2 + z^2 = 6$ và $z = x^2 + y^2$ tại giao điểm $P(1, 1, 2)$.
13. Chứng minh rằng với hàm đối xứng tròn $f(x, y) = \varphi(r)$ ($r = \sqrt{x^2 + y^2} > 0$, $\varphi$ khả vi), ta có $\nabla f(x, y) = \varphi'(r)\,\dfrac{\mathbf{r}}{r}$ và $\lVert\nabla f\rVert = \lvert\varphi'(r)\rvert$.
14. Trường nhiệt độ trên mặt phẳng là $T(x, y) = \dfrac{100}{1 + x^2 + 2y^2}$. Từ điểm $(1, 1)$, cần đi theo hướng vector đơn vị nào để nhiệt độ giảm nhanh nhất, và hướng nào để nhiệt độ không đổi tức thời ($D_{\mathbf{u}} T = 0$)?
{: start="9"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

9. $\nabla f(1, -1, 2) = (9, -6, 4)$; $\mathbf{u} = \frac{1}{7}(6, 2, -3) \implies D_{\mathbf{u}} f(P) = \frac{54 - 12 - 12}{7} = \frac{30}{7}$.
10. $\nabla f(1, 2) = (2e^{-1}, -e^{-1})$. Hướng tăng nhanh nhất $\frac{(2, -1)}{\sqrt{5}}$, tốc độ cực đại $\frac{\sqrt{5}}{e}$.
11. $\nabla F(2, -1, 1) = (4, -4, -6)$. Tiếp diện: $2x - 2y - 3z - 3 = 0$; pháp tuyến: $\frac{x - 2}{2} = \frac{y + 1}{-2} = \frac{z - 1}{-3}$.
12. $\nabla F_1(1, 1, 2) = (2, 2, 4)$, $\nabla F_2(1, 1, 2) = (2, 2, -1) \implies \cos\theta = \frac{\sqrt{6}}{9}$, nên $\theta = \arccos\!\left(\frac{\sqrt{6}}{9}\right)$.
13. Vì $\frac{\partial r}{\partial x} = \frac{x}{r}$, $\frac{\partial r}{\partial y} = \frac{y}{r}$, theo quy tắc chuỗi $\nabla f = \varphi'(r)\frac{\mathbf{r}}{r}$, suy ra $\lVert\nabla f\rVert = \lvert\varphi'(r)\rvert$.
14. $\nabla T(1, 1) = -\frac{25}{2}(1, 2)$. Giảm nhanh nhất theo $-\nabla T$: $\mathbf{u} = \frac{(1, 2)}{\sqrt{5}}$; không đổi theo $\pm\frac{(-2, 1)}{\sqrt{5}}$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $D_uf=\nabla f\cdot u=\lVert\nabla f\rVert\cos\theta$ (với $\lVert u\rVert=1$).
- **Gradient $\nabla f$:** chỉ hướng tăng nhanh nhất (độ lớn là tốc độ tăng cực đại) và luôn vuông góc với đường đồng mức/mặt đồng mức.
- **Mặt đồng mức $F=c$:** có vector pháp tuyến tại mọi điểm là $\nabla F$.
- **Gradient descent:** $w\leftarrow w-\eta\nabla L$; độ dẹt của đường đồng mức giới hạn tốc độ học $\eta$.
</div>
