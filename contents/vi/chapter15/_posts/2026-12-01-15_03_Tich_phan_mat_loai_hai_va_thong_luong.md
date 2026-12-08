---
layout: post
title: "Tích phân mặt loại hai và thông lượng"
chapter: '15'
order: 3
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "Mặt có hướng, thông lượng của trường vectơ qua mặt, công thức cho đồ thị và mặt cầu; dải Möbius không định hướng được; thông lượng điện trường của điện tích điểm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- chọn hướng cho mặt và hiểu vì sao dải Möbius không chọn được;
- tính thông lượng $\iint_SF\cdot n\,dS$ qua mặt tham số, đồ thị và mặt cầu;
- giải thích thông lượng bằng lượng chất lỏng chảy qua mặt trong một đơn vị thời gian.

</div>

## Vì sao cần bài này

Đặt một tấm lưới vào dòng nước: mỗi giây bao nhiêu nước chảy qua? Chỉ thành phần vận tốc vuông góc với lưới mới đưa nước qua, và ta phải nói rõ "qua" theo chiều nào. Đại lượng đó là thông lượng, trung tâm của định luật Gauss trong điện học và của định lý Stokes, Gauss ở hai bài sau.

## Mặt có hướng

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Mặt $S$ **định hướng được** nếu có thể chọn pháp tuyến đơn vị $n$ biến thiên liên tục trên toàn mặt. Một lựa chọn như vậy là một **hướng** của $S$. Mặt kín (biên của một khối) thường được định hướng bằng **pháp tuyến ngoài**.
</div>

Dải Möbius (một băng giấy xoắn nửa vòng rồi dán hai đầu) không định hướng được: đi một vòng dọc dải, pháp tuyến quay về chỉ ngược chiều ban đầu. Không thể nói thông lượng "qua" dải Möbius.

## Thông lượng

<div class="textbook-definition" markdown="1">
**Định nghĩa.** **Thông lượng** của trường liên tục $F$ qua mặt có hướng $S$ là

$$\iint_SF\cdot dS=\iint_SF\cdot n\,dS.$$

Nếu $r:D\to\mathbb R^3$ là tham số hoá với $r_u\times r_v$ cùng chiều $n$ thì $n\,dS=(r_u\times r_v)\,du\,dv$, nên

$$\iint_SF\cdot dS=\iint_DF(r(u,v))\cdot(r_u\times r_v)\,du\,dv.$$

</div>

Đổi hướng thì thông lượng đổi dấu. Với đồ thị $z=g(x,y)$ hướng lên ($r_x\times r_y=(-g_x,-g_y,1)$):

$$\iint_SF\cdot dS=\iint_D\big(-Pg_x-Qg_y+R\big)\,dA.$$

Với $F$ là vận tốc chất lỏng, $F\cdot n\,\Delta S$ xấp xỉ thể tích chảy qua mảnh $\Delta S$ trong một đơn vị thời gian (thể tích hình hộp xiên đáy $\Delta S$, cạnh $F$).

{% include interactive-frame.html path="interactives/chapter15/surface-flux.html" title="Thông lượng qua mặt" description="Các ô tô màu theo dấu F · n; tổng của chúng là thông lượng." height="720px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $F=(x,y,z)$ qua mặt cầu bán kính $R$, hướng ra ngoài. Trên mặt cầu $n=r/R$, nên $F\cdot n=R$ và thông lượng là $R\cdot4\pi R^2=4\pi R^3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Mưa).** Mưa rơi thẳng đứng đều, $F=(0,0,-1)$. Thông lượng (hướng xuống) qua nửa mặt cầu trên bán kính $R$: với $n$ hướng vào trong, $F\cdot n=\cos\varphi$, nên thông lượng là $\int_0^{2\pi}\int_0^{\pi/2}\cos\varphi\,R^2\sin\varphi\,d\varphi\,d\theta=\pi R^2$. Mái vòm nhận đúng lượng mưa như cái đĩa bóng của nó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đồ thị).** $F=(y,x,z)$ qua paraboloid $z=1-x^2-y^2$, $z\ge0$, hướng lên. $g_x=-2x$, $g_y=-2y$:

$$\iint_D\big(2xy+2xy+1-x^2-y^2\big)\,dA=0+\int_0^{2\pi}\int_0^1(1-r^2)\,r\,dr\,d\theta=\frac\pi2.$$

(Số hạng $4xy$ có tích phân 0 trên hình tròn do đối xứng.)
</div>

## Ứng dụng: điện tích điểm

Điện tích $q$ ở gốc tạo điện trường $E=\dfrac{q}{4\pi\varepsilon_0}\dfrac{r}{\lVert r\rVert^3}$. Trên mặt cầu bán kính $R$, $E\cdot n=\dfrac q{4\pi\varepsilon_0R^2}$, nên thông lượng ra là $\dfrac q{4\pi\varepsilon_0R^2}\cdot4\pi R^2=\dfrac q{\varepsilon_0}$, **không phụ thuộc $R$**: số "đường sức" đi ra là cố định. Bài 15_05 chứng minh điều này cho mọi mặt kín bao điện tích (định luật Gauss).

**Nhiệt.** Theo định luật Fourier, dòng nhiệt là $q=-k\nabla T$. Thông lượng của $q$ qua thành nồi là công suất nhiệt thoát ra ngoài (W).

## Bài tập

**Cơ bản.**

1. Thông lượng của $F=(0,0,z)$ ra khỏi mặt cầu đơn vị.
2. Thông lượng của $F=(x,y,0)$ ra khỏi mặt bên của trụ $x^2+y^2=1$, $0\le z\le2$.

<details markdown="1">
<summary>Đáp án</summary>

1. $F\cdot n=z^2$: $\iint z^2\,dS=\tfrac{4\pi}3$ (bài 15_02).
2. $F\cdot n=x^2+y^2=1$: bằng diện tích $4\pi$.

</details>

**Trung bình.**

3. Thông lượng của $F=(1,1,1)$ qua tam giác $x+y+z=1$, $x,y,z\ge0$, hướng lên.
4. Thông lượng của $F=(0,0,1)$ ra khỏi mặt cầu đơn vị (cả mặt kín). Giải thích kết quả.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $g=1-x-y$: $-P(-1)-Q(-1)+R=3$, nhân diện tích $D$ là $\tfrac12$: $\tfrac32$.
4. Nửa trên cho $\pi$, nửa dưới cho $-\pi$: tổng 0. Trường đều đi vào bao nhiêu thì đi ra bấy nhiêu.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh thông lượng của $F=\dfrac{r}{\lVert r\rVert^3}$ qua một mảnh mặt cầu tâm gốc bằng góc khối (diện tích của mảnh chiếu lên mặt cầu đơn vị).
6. Viết tham số hoá dải Möbius $r(u,v)=\big((1+\tfrac v2\cos\tfrac u2)\cos u,\,(1+\tfrac v2\cos\tfrac u2)\sin u,\,\tfrac v2\sin\tfrac u2\big)$ và kiểm tra rằng tại $v=0$, $r_u\times r_v$ ở $u=0$ và $u=2\pi$ ngược chiều nhau.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Trên mặt cầu bán kính $R$, $F\cdot n=1/R^2$ và $dS=R^2\,d\Omega$, nên thông lượng $=\iint d\Omega$.
6. Tại $v=0$: $r_u=(-\sin u,\cos u,0)$, $r_v=\tfrac12(\cos\tfrac u2\cos u,\cos\tfrac u2\sin u,\sin\tfrac u2)$. Ở $u=0$: $r_v=(\tfrac12,0,0)$; ở $u=2\pi$: $r_v=(-\tfrac12,0,0)$, trong khi $r_u=(0,1,0)$ như nhau, nên tích có hướng đổi dấu.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tính thông lượng của $F=(x,y,z^2)$ hướng lên trên qua phần mặt paraboloid $z=x^2+y^2$ nằm dưới $z=1$.
8. Tính thông lượng của $F=(y,-x,z)$ hướng ra ngoài qua mặt xung quanh của hình trụ $x^2+y^2=R^2$, $0\le z\le h$.
9. Tính thông lượng của $F=(x^2,y^2,z^2)$ hướng lên trên qua phần mặt phẳng $x+y+z=1$ trong góc phần tám thứ nhất.
10. Tính thông lượng của $F=(x,y,0)$ hướng lên trên qua nửa mặt cầu $x^2+y^2+z^2=R^2$, $z\ge0$.
11. Cho $S$ là phần mặt phẳng $ax+by+cz=d$ ($c>0$) nằm phía trên miền phẳng $D$ có diện tích $A$, định hướng lên trên. Chứng minh thông lượng của trường hằng $F=(F_1,F_2,F_3)$ qua $S$ bằng $\dfrac{aF_1+bF_2+cF_3}{c}A$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $n\,dS=(-2x,-2y,1)\,dA$: $\iint_{r\le1}(-2r^2+r^4)\,dA=2\pi\int_0^1(-2r^3+r^5)\,dr=-\dfrac{2\pi}{3}$.
8. Pháp tuyến ngoài là $n=(x/R,y/R,0)$, nên $F\cdot n=\dfrac{xy-xy}{R}=0$: thông lượng bằng $0$.
9. $z=1-x-y$, $n\,dS=(1,1,1)\,dx\,dy$: $\int_0^1\int_0^{1-x}\big(x^2+y^2+(1-x-y)^2\big)\,dy\,dx=\dfrac14$.
10. Trên nửa mặt cầu, $n=\tfrac1R(x,y,z)$ và $dS=\tfrac Rz\,dA$, nên $F\cdot n\,dS=\dfrac{x^2+y^2}{z}\,dA$: $2\pi\int_0^R\dfrac{r^3}{\sqrt{R^2-r^2}}\,dr=\dfrac{4\pi R^3}{3}$.
11. Viết $z=\tfrac{d-ax-by}{c}$ nên $n\,dS=\big(\tfrac ac,\tfrac bc,1\big)\,dA$. Khi đó $F\cdot n\,dS=\dfrac{aF_1+bF_2+cF_3}{c}\,dA$; tích phân trên $D$ cho kết quả.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mặt có hướng: chọn pháp tuyến đơn vị liên tục; dải Möbius không làm được.
- Thông lượng $\iint F\cdot n\,dS=\iint F(r)\cdot(r_u\times r_v)\,du\,dv$; đổi hướng thì đổi dấu.
- Đồ thị hướng lên: $\iint(-Pg_x-Qg_y+R)\,dA$.
- Điện tích điểm: thông lượng qua mặt cầu là $q/\varepsilon_0$, không phụ thuộc bán kính.
</div>
