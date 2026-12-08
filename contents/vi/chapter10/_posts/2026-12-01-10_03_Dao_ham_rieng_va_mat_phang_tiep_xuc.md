---
layout: post
title: "Đạo hàm riêng và mặt phẳng tiếp xúc"
chapter: '10'
order: 3
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Định nghĩa và ý nghĩa hình học của đạo hàm riêng; quy tắc tính; mặt phẳng tiếp xúc z = f(a,b) + f_x(x−a) + f_y(y−b); sản phẩm cận biên, phương trình nhiệt và gradient của hàm mất mát."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa và tính đạo hàm riêng $f_x$, $f_y$;
- giải thích đạo hàm riêng là độ dốc của lát cắt;
- viết phương trình mặt phẳng tiếp xúc với đồ thị $z=f(x,y)$;
- dùng đạo hàm riêng trong kinh tế, vật lý và học máy.

</div>

## Vì sao cần bài này

Muốn biết nhiệt độ thay đổi thế nào khi đi về phía đông, ta giữ nguyên vĩ độ và chỉ thay đổi kinh độ. Đạo hàm riêng làm đúng điều đó: cố định mọi biến trừ một, rồi lấy đạo hàm như hàm một biến. Đây là công cụ cơ bản nhất của giải tích nhiều biến, và là nền của gradient descent.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Đạo hàm riêng của $f$ theo $x$ và theo $y$ tại $(a,b)$ là

$$f_x(a,b)=\frac{\partial f}{\partial x}(a,b)=\lim_{h\to0}\frac{f(a+h,b)-f(a,b)}h,\qquad f_y(a,b)=\lim_{h\to0}\frac{f(a,b+h)-f(a,b)}h,$$

nếu các giới hạn tồn tại.
</div>

**Cách tính:** coi các biến còn lại là hằng số và dùng mọi quy tắc đạo hàm một biến.

**Ý nghĩa hình học:** cắt đồ thị bằng mặt phẳng $y=b$ được đường cong $z=f(x,b)$; $f_x(a,b)$ là độ dốc của đường cong này tại $x=a$. Tương tự $f_y$ là độ dốc của lát cắt $x=a$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f(x,y)=x^2+3xy-y^2$: $f_x=2x+3y$, $f_y=3x-2y$. Tại $(1,2)$: $f=3$, $f_x=8$, $f_y=-1$. Đi về hướng $x$ hàm tăng nhanh (độ dốc 8), đi về hướng $y$ hàm giảm chậm.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $f(x,y)=e^x\sin y$: $f_x=e^x\sin y$, $f_y=e^x\cos y$. $g(x,y)=x^y$ ($x>0$): $g_x=yx^{y-1}$ (lũy thừa với số mũ cố định), $g_y=x^y\ln x$ (hàm mũ với cơ số cố định).
</div>

## Mặt phẳng tiếp xúc

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f_x$, $f_y$ tồn tại tại $(a,b)$, mặt phẳng duy nhất chứa hai tiếp tuyến của hai lát cắt $y=b$ và $x=a$ tại điểm $(a,b,f(a,b))$ là

$$z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b),$$

có vectơ pháp tuyến $(f_x(a,b),f_y(a,b),-1)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Lát cắt $y=b$ là đường cong $t\mapsto(t,b,f(t,b))$, có vectơ tiếp tuyến tại $t=a$ là $\mathbf u=(1,0,f_x)$. Tương tự lát cắt $x=a$ có tiếp tuyến $\mathbf v=(0,1,f_y)$. Hai vectơ không cùng phương, nên mặt phẳng chứa chúng có pháp tuyến $\mathbf u\times\mathbf v=(-f_x,-f_y,1)$ (bài 09_01), cùng phương với $(f_x,f_y,-1)$. Mặt phẳng qua $(a,b,f(a,b))$ với pháp tuyến này là $f_x(x-a)+f_y(y-b)-(z-f(a,b))=0$.
</div>

Khi $f$ khả vi (bài 10_04), mặt phẳng này thật sự là xấp xỉ tốt nhất của mặt gần điểm tiếp xúc.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Với ví dụ 1 tại $(1,2)$: $z=3+8(x-1)-(y-2)$.

Với $f=e^x\sin y$ tại $\left(0,\tfrac\pi2\right)$: $f=1$, $f_x=1$, $f_y=0$, nên $z=1+x$. Xấp xỉ $f\left(0.1,\tfrac\pi2+0.1\right)\approx1.1$; giá trị thật $1.0996$.
</div>

{% include interactive-frame.html path="interactives/chapter10/tangent-plane.html" title="Mặt phẳng tiếp xúc" description="Kéo (x₀, y₀); hai lát cắt cho f_x và f_y." height="720px" %}

## Video ngắn

{% include reel.html src="partial-derivatives-slices.mp4" caption="Đạo hàm riêng là độ dốc của hai lát cắt: cố định y thì được fₓ, cố định x thì được fᵧ; hai tiếp tuyến dựng nên mặt phẳng tiếp xúc, cát tuyến quay về tiếp tuyến, xấp xỉ tuyến tính, ví dụ eˣ sin y và độ dốc theo mọi hướng (video không lời, khoảng 3 phút 12 giây)." %}

## Ứng dụng

**Kinh tế: sản phẩm cận biên.** Với $Q=K^{0.3}L^{0.7}$: $Q_L=0.7\tfrac QL$ là sản phẩm cận biên của lao động, $Q_K=0.3\tfrac QK$ của vốn. Tại $K=8$, $L=27$ ($Q\approx18.74$): $Q_L\approx0.486$, $Q_K\approx0.703$. Thêm một đơn vị vốn làm tăng sản lượng nhiều hơn thêm một đơn vị lao động; doanh nghiệp so sánh các con số này với giá vốn và lương.

**Vật lý: phương trình nhiệt.** Nhiệt độ $u(x,t)$ trên thanh kim loại thoả phương trình đạo hàm riêng $u_t=k\,u_{xx}$. Hàm $u=e^{-kt}\sin x$ là một nghiệm: $u_t=-ke^{-kt}\sin x$ và $u_{xx}=-e^{-kt}\sin x$. Biên độ giảm theo hàm mũ khi nhiệt lan ra.

**Học máy: gradient của hàm mất mát.** Với một điểm dữ liệu $(x,y)$ và mô hình $\hat y=wx+b$, mất mát $L=(wx+b-y)^2$ có $L_w=2(wx+b-y)x$, $L_b=2(wx+b-y)$. Gradient descent cập nhật $w\leftarrow w-\eta L_w$, $b\leftarrow b-\eta L_b$: mỗi tham số đi ngược độ dốc của lát cắt theo chính nó.

## Bài tập

**Cơ bản.**

1. Tính $f_x$, $f_y$ của $f=x^3y^2-4xy$ và $f=\ln(x^2+y^2)$.
2. Tính $f_x$, $f_y$ của $f=\sin(xy)$ và $f=\dfrac x{x+y}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $3x^2y^2-4y$, $2x^3y-4x$; $\tfrac{2x}{x^2+y^2}$, $\tfrac{2y}{x^2+y^2}$.
2. $y\cos(xy)$, $x\cos(xy)$; $\tfrac{y}{(x+y)^2}$, $-\tfrac{x}{(x+y)^2}$.

</details>

**Trung bình.**

3. Viết mặt phẳng tiếp xúc của $z=\sqrt{x^2+y^2}$ tại $(3,4)$.
4. Viết mặt phẳng tiếp xúc của $z=x^2+y^2$ tại $(1,1)$ và tìm giao điểm của nó với trục $Oz$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $f_x=\tfrac35$, $f_y=\tfrac45$: $z=5+\tfrac35(x-3)+\tfrac45(y-4)$.
4. $z=2+2(x-1)+2(y-1)=2x+2y-2$; cắt $Oz$ tại $(0,0,-2)$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh $u=\sin(x-ct)$ thoả phương trình sóng $u_{tt}=c^2u_{xx}$. Tổng quát hơn, chứng minh $u=F(x-ct)$ là nghiệm với mọi $F$ khả vi hai lần.
6. Cho $f(x,y)=\dfrac{xy}{x^2+y^2}$, $f(0,0)=0$. Chứng minh $f_x(0,0)=f_y(0,0)=0$, dù $f$ không liên tục tại gốc (bài 10_02).
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Quy tắc dây chuyền: $u_t=-cF\'(x-ct)$, $u_{tt}=c^2F\'\'$, $u_{xx}=F\'\'$.
6. $f(h,0)=0$ với mọi $h$, nên $\tfrac{f(h,0)-f(0,0)}h=0$. Đạo hàm riêng chỉ nhìn dọc hai trục, không thấy hành vi theo các hướng khác.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Tính các đạo hàm riêng cấp một của $f(x, y) = x^y$ ($x > 0$) và $g(x, y, z) = \ln\!\left(x + \sqrt{x^2 + y^2 + z^2}\right)$.
8. Viết phương trình mặt phẳng tiếp xúc và đường thẳng pháp tuyến của mặt $z = x^2 - 2xy + y^3$ tại điểm $(1, 2, 5)$.
9. Tìm điểm trên mặt paraboloid $z = x^2 + 2y^2$ sao cho mặt phẳng tiếp xúc tại đó song song với mặt phẳng $4x - 8y - z = 10$.
10. Cho $u(x, y) = \dfrac{x^2 y}{x + y}$ ($x + y \ne 0$). Chứng minh $x u_x + y u_y = 2u$.
11. Cho $f(x, y) = \begin{cases} \dfrac{xy(x^2 - y^2)}{x^2 + y^2}, & (x, y) \ne (0, 0) \\ 0, & (x, y) = (0, 0). \end{cases}$ Tính $f_x(0, 0)$ và $f_y(0, 0)$ bằng định nghĩa.
12. Chứng minh rằng mọi mặt phẳng tiếp xúc của mặt $z = x\,\varphi\!\left(\dfrac{y}{x}\right)$ (với $\varphi$ khả vi, $x \ne 0$) đều đi qua gốc tọa độ $O(0, 0, 0)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $f_x = y x^{y-1}$, $f_y = x^y \ln x$. Đặt $r = \sqrt{x^2 + y^2 + z^2}$: $g_x = \frac{1}{r}$, $g_y = \frac{y}{r(x+r)}$, $g_z = \frac{z}{r(x+r)}$.
8. $f_x(1, 2) = -2$, $f_y(1, 2) = 10$. Tiếp diện: $2x - 10y + z + 13 = 0$; pháp tuyến: $\frac{x - 1}{2} = \frac{y - 2}{-10} = \frac{z - 5}{1}$.
9. Pháp tuyến $(2x, 4y, -1)$ cùng phương với $(4, -8, -1) \implies x = 2$, $y = -2$, $z = 12$. Điểm $(2, -2, 12)$.
10. $u_x = \frac{x^2 y + 2xy^2}{(x+y)^2}$, $u_y = \frac{x^3}{(x+y)^2} \implies x u_x + y u_y = \frac{2x^2 y(x+y)}{(x+y)^2} = 2u$.
11. $f_x(0, 0) = \lim_{h\to 0}\frac{f(h, 0) - 0}{h} = 0$, và tương tự $f_y(0, 0) = 0$.
12. $z_x = \varphi(\frac{y}{x}) - \frac{y}{x}\varphi'(\frac{y}{x})$, $z_y = \varphi'(\frac{y}{x})$. Tại $(x_0, y_0, z_0)$, thay $(0, 0, 0)$ vào tiếp diện $z - z_0 = z_x(x - x_0) + z_y(y - y_0)$ được $-z_0 = -x_0 z_x - y_0 z_y$, đúng vì $x_0 z_x + y_0 z_y = x_0\varphi(\frac{y_0}{x_0}) = z_0$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $f_x$: đạo hàm theo $x$ khi coi $y$ là hằng số; là độ dốc của lát cắt $y=b$.
- Mặt phẳng tiếp xúc: $z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)$, pháp tuyến $(f_x,f_y,-1)$.
- Có đạo hàm riêng chưa kéo theo liên tục.
- Ứng dụng: sản phẩm cận biên, phương trình nhiệt và sóng, gradient của hàm mất mát.
</div>
