---
layout: post
title: "Ứng dụng của tích phân bội"
chapter: '13'
order: 6
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Khối lượng, trọng tâm, mômen quán tính của tấm phẳng; mật độ đồng thời, xác suất và kỳ vọng nhiều biến; chứng minh tích phân Gauss bằng toạ độ cực và chuẩn hoá phân phối chuẩn hai chiều."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tính khối lượng, trọng tâm và mômen quán tính của tấm phẳng có mật độ thay đổi;
- tính xác suất và kỳ vọng từ mật độ đồng thời;
- chứng minh $\int_0^\infty e^{-x^2}dx=\tfrac{\sqrt\pi}2$ và chuẩn hoá phân phối chuẩn hai chiều.

</div>

## Vì sao cần bài này

Tích phân bội là ngôn ngữ chung của cơ học (khối lượng, trọng tâm, quán tính) và xác suất (mật độ, kỳ vọng). Bài này cũng chứa một trong những phép tính đẹp nhất của giải tích: tích phân Gauss, không tính được bằng nguyên hàm sơ cấp nhưng dễ dàng khi lên hai chiều.

## Khối lượng và trọng tâm

Tấm phẳng chiếm miền $D$ với mật độ $\rho(x,y)$ có

$$m=\iint_D\rho\,dA,\qquad\bar x=\frac1m\iint_Dx\rho\,dA,\qquad\bar y=\frac1m\iint_Dy\rho\,dA,\qquad I_0=\iint_D(x^2+y^2)\rho\,dA.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tấm tam giác đỉnh $(0,0)$, $(1,0)$, $(0,2)$, mật độ $\rho=1+3x+y$. Miền $0\le x\le1$, $0\le y\le2-2x$:

$$m=\int_0^1\int_0^{2-2x}(1+3x+y)\,dy\,dx=\frac83,\qquad\bar x=\frac38,\qquad\bar y=\frac{11}{16}.$$

(Kiểm tra bằng tổng Riemann với lưới $2000\times2000$ cho $2.6676$, $0.3750$, $0.6877$.) Trọng tâm hình học của tam giác là $(\tfrac13,\tfrac23)$; mật độ lớn hơn ở phía $x$, $y$ lớn kéo trọng tâm về phía đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Nửa đĩa đồng chất $x^2+y^2\le R^2$, $y\ge0$: theo đối xứng $\bar x=0$, và

$$\bar y=\frac{1}{\pi R^2/2}\int_0^\pi\int_0^Rr\sin\theta\cdot r\,dr\,d\theta=\frac{2}{\pi R^2}\cdot\frac{R^3}3\cdot2=\frac{4R}{3\pi}.$$

</div>

## Xác suất và kỳ vọng

Nếu $(X,Y)$ có mật độ đồng thời $p\ge0$ với $\iint p\,dA=1$ thì $P((X,Y)\in D)=\iint_Dp\,dA$ và $E[g(X,Y)]=\iint g\,p\,dA$.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $p=4xy$ trên $[0,1]^2$. Kiểm tra: $\iint4xy\,dA=4\cdot\tfrac12\cdot\tfrac12=1$. $E[X]=\iint x\cdot4xy\,dA=4\cdot\tfrac13\cdot\tfrac12=\tfrac23$. $P(X+Y\le1)=\int_0^1\int_0^{1-x}4xy\,dy\,dx=\int_0^12x(1-x)^2\,dx=\tfrac16$.
</div>

## Tích phân Gauss

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $\displaystyle\int_0^\infty e^{-x^2}dx=\frac{\sqrt\pi}2$, do đó $\displaystyle\int_{-\infty}^\infty e^{-x^2/2}dx=\sqrt{2\pi}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $I(R)=\int_0^Re^{-x^2}dx$; tích phân suy rộng hội tụ (bài 05_05), gọi giới hạn là $I$. Theo bài 13_01 (hàm tách biến), $I(R)^2=\iint_{S_R}e^{-(x^2+y^2)}dA$ với $S_R=[0,R]^2$. Gọi $Q_R$ là phần tư hình tròn bán kính $R$ trong góc phần tư thứ nhất. Vì $Q_R\subset S_R\subset Q_{R\sqrt2}$ và hàm dương,

$$\iint_{Q_R}e^{-(x^2+y^2)}dA\le I(R)^2\le\iint_{Q_{R\sqrt2}}e^{-(x^2+y^2)}dA.$$

Bằng toạ độ cực, $\iint_{Q_\rho}e^{-(x^2+y^2)}dA=\int_0^{\pi/2}\int_0^\rho e^{-r^2}r\,dr\,d\theta=\tfrac\pi4(1-e^{-\rho^2})$. Hai vế ngoài cùng tiến tới $\tfrac\pi4$ khi $R\to\infty$, nên $I^2=\tfrac\pi4$, $I=\tfrac{\sqrt\pi}2$. Công thức thứ hai: tính đối xứng và đổi biến $x=\sqrt2\,u$.
</div>

Hệ quả: $\Gamma(\tfrac12)=\sqrt\pi$ (bài 05_06), và mật độ chuẩn hai chiều $p=\tfrac1{2\pi}e^{-(x^2+y^2)/2}$ có tổng xác suất $\tfrac1{2\pi}\int_0^{2\pi}\int_0^\infty e^{-r^2/2}r\,dr\,d\theta=1$.

## Bài tập

**Cơ bản.**

1. Tấm $[0,1]^2$, mật độ $x+y$. Tính khối lượng và $\bar x$.
2. Trọng tâm của phần tư đĩa đồng chất bán kính $R$ trong góc phần tư thứ nhất.

<details markdown="1">
<summary>Đáp án</summary>

1. $m=1$, $\bar x=\tfrac13+\tfrac14=\tfrac7{12}$.
2. $\big(\tfrac{4R}{3\pi},\tfrac{4R}{3\pi}\big)$.

</details>

**Trung bình.**

3. $p=ce^{-x-2y}$ với $x,y\ge0$. Tìm $c$ và $P(X>Y)$.
4. Mômen quán tính quanh tâm của đĩa đồng chất bán kính $R$, khối lượng $M$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\int e^{-x}\int e^{-2y}=\tfrac12$ nên $c=2$. $P(X>Y)=\int_0^\infty e^{-x}(1-e^{-2x})\,dx=1-\tfrac13=\tfrac23$.
4. $\tfrac M{\pi R^2}\cdot2\pi\int_0^Rr^3dr=\tfrac12MR^2$.
{: start="3"}

</details>

**Nâng cao.**

5. Với $(X,Y)$ có mật độ chuẩn hai chiều chuẩn tắc, tính $E[X^2+Y^2]$ và $P(X^2+Y^2\le r^2)$.
6. Dùng định lý 1 tính $\int_{-\infty}^\infty x^2e^{-x^2}dx$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $E=\int_0^\infty r^2e^{-r^2/2}r\,dr=2$; $P=1-e^{-r^2/2}$.
6. Từng phần với $u=x$, $dv=xe^{-x^2}dx$: $\tfrac12\int e^{-x^2}dx=\tfrac{\sqrt\pi}2$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tìm khối lượng và trọng tâm $(\bar x,\bar y)$ của bản phẳng $0\le x\le1$, $0\le y\le1-x^2$ với mật độ $\rho(x,y)=y$.
8. Tính mômen quán tính $I_z$ quanh trục đối xứng của hình trụ đặc đồng chất bán kính $R$, chiều cao $h$, khối lượng $M$.
9. Tìm trọng tâm của nửa quả cầu đặc đồng chất $x^2+y^2+z^2\le R^2$, $z\ge0$.
10. Tính mômen quán tính $I_z$ quanh một đường kính của quả cầu đặc đồng chất bán kính $R$, khối lượng $M$.
11. Cho $(X,Y)$ phân bố đều trên tam giác $x,y\ge0$, $x+y\le1$. Tính kỳ vọng $E[XY]$ và hiệp phương sai $\operatorname{Cov}(X,Y)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $m=\int_0^1\tfrac{(1-x^2)^2}{2}\,dx=\dfrac{4}{15}$; $\bar x=\dfrac{1}{m}\int_0^1 x\tfrac{(1-x^2)^2}{2}\,dx=\dfrac{5}{16}$; $\bar y=\dfrac{1}{m}\int_0^1\tfrac{(1-x^2)^3}{3}\,dx=\dfrac{4}{7}$.
8. $I_z=\dfrac{M}{\pi R^2 h}\int_0^h\int_0^{2\pi}\int_0^R r^3\,dr\,d\theta\,dz=\dfrac12 MR^2$.
9. Theo đối xứng $\bar x=\bar y=0$; $V=\tfrac23\pi R^3$ và $\bar z=\dfrac{1}{V}\int_0^{2\pi}\int_0^{\pi/2}\int_0^R\rho^3\cos\varphi\sin\varphi\,d\rho\,d\varphi\,d\theta=\dfrac{3R}{8}$.
10. Khoảng cách bình phương tới trục $z$ là $x^2+y^2=\rho^2\sin^2\varphi$: $I_z=\dfrac{M}{\frac43\pi R^3}\cdot2\pi\int_0^\pi\sin^3\varphi\,d\varphi\int_0^R\rho^4\,d\rho=\dfrac25 MR^2$.
11. Mật độ $p(x,y)=2$ trên tam giác: $E[X]=E[Y]=\tfrac13$, $E[XY]=\int_0^1\int_0^{1-x}2xy\,dy\,dx=\dfrac{1}{12}$, nên $\operatorname{Cov}(X,Y)=\dfrac{1}{12}-\dfrac19=-\dfrac{1}{36}$.
{: start="7"}

</details>

## Bài tập tổng hợp Demidovich (Chương 13)

Tuyển chọn $10$ bài tập Tích phân bội hai & bội ba từ Demidovich (Chương 7, §1–§4):

1. Tính $\int_0^1 \int_0^2 (x + y)\,dy\,dx$.
2. Đổi thứ tự lấy tích phân của $\int_0^1 dx \int_x^{\sqrt{x}} f(x, y)\,dy$.
3. Tính $\iint_D xy\,dx\,dy$ với $D$ giới hạn bởi $y = x^2$ và $y = x$.
4. Chuyển sang toạ độ cực tính $\iint_{x^2+y^2 \le R^2} e^{-(x^2+y^2)}\,dx\,dy$.
5. Dùng tích phân kép tính diện tích hình elip $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} \le 1$ bằng phép đổi biến $x = ar\cos\varphi, y = br\sin\varphi$.
6. Tính thể tích miền nằm dưới mặt $z = 4 - x^2 - y^2$ và phía trên $z = 0$.
7. Tính $\iiint_V z\,dx\,dy\,dz$ với $V$ là tứ diện $x, y, z \ge 0$, $x + y + z \le 1$.
8. Chuyển sang toạ độ trụ tính thể tích phần hình cầu $x^2 + y^2 + z^2 \le R^2$ nằm trong hình trụ $x^2 + y^2 \le R x$.
9. Chuyển sang toạ độ cầu tính $\iiint_{x^2+y^2+z^2 \le a^2} \sqrt{x^2+y^2+z^2}\,dx\,dy\,dz$.
10. Tính mômen quán tính $I_O = \iint_{x^2+y^2 \le R^2} (x^2 + y^2)\,dx\,dy$ của đĩa tròn đồng chất (mật độ $1$).

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 13)</summary>

1. $3$.
2. $\int_0^1 dy \int_{y^2}^y f(x, y)\,dx$.
3. $\int_0^1 \int_{x^2}^x xy\,dy\,dx = \dfrac{1}{24}$.
4. $\pi(1 - e^{-R^2})$.
5. Jacobian $abr \implies \pi a b$.
6. $\int_0^{2\pi}\int_0^2 (4 - r^2)r\,dr\,d\theta = 8\pi$.
7. $\dfrac{1}{24}$.
8. $\tfrac{2}{3}R^3(\pi - \tfrac{4}{3})$.
9. $\int_0^{2\pi}\int_0^\pi\int_0^a \rho^3 \sin\varphi\,d\rho\,d\varphi\,d\theta = \pi a^4$.
10. $\dfrac{\pi R^4}{2}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Khối lượng $\iint\rho$, trọng tâm $\tfrac1m\iint x\rho$, mômen quán tính $\iint r^2\rho$.
- Xác suất và kỳ vọng là tích phân của mật độ đồng thời.
- Tích phân Gauss: bình phương lên rồi dùng toạ độ cực, $\int_0^\infty e^{-x^2}=\tfrac{\sqrt\pi}2$.
- Phân phối chuẩn hai chiều được chuẩn hoá bằng cùng phép tính.
</div>
