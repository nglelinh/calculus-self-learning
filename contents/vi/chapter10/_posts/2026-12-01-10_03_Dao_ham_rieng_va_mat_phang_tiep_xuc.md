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

- giải thích đạo hàm riêng là độ dốc của lát cắt đứng dọc theo các trục tọa độ;
- tính thành thạo $f_x$, $f_y$ bằng cách cố định các biến còn lại;
- dựng phương trình mặt phẳng tiếp xúc với đồ thị $z=f(x,y)$ từ hai tiếp tuyến lát cắt;
- vận dụng đạo hàm riêng vào sản phẩm cận biên, phương trình nhiệt và gradient descent.

</div>

## 1. Bài toán mở đầu: Tốc độ thay đổi khi đứng trên sườn núi

Bạn đang đứng trên một sườn núi có độ cao $z = f(x, y)$ (trong đó $x$ hướng về phía Đông, $y$ hướng về phía Bắc). Nếu bạn bước thẳng về phía Đông (giữ nguyên vĩ độ $y$), độ cao thay đổi nhanh cỡ nào? Nếu bạn bước thẳng về phía Bắc (giữ nguyên kinh độ $x$), độ dốc ra sao?

**Câu hỏi:** Ta đã biết tính đạo hàm của hàm một biến. Làm thế nào tận dụng ngay công cụ một biến đó để đo độ dốc trên mặt cong nhiều biến, và từ hai độ dốc theo hai trục vuông góc liệu có dựng được mặt phẳng áp sát vào mặt cong tại chỗ bạn đứng?

## 2. Trực giác hình học: Cắt mặt cong bằng lát cắt đứng

![Đạo hàm riêng và mặt phẳng tiếp xúc trên mặt 3D]({{ site.baseurl }}/img/chapter10/10_03_partial_deriv_tangent_plane.svg)
*Hai đạo hàm riêng $f_x, f_y$ là độ dốc theo hai lát cắt song song trục tọa độ, cùng xác định mặt phẳng tiếp xúc tại điểm xét.*

Khi bạn đi thẳng về phía Đông tại điểm $(a, b)$, tọa độ $y$ bị **đóng băng** ở $y = b$. Mặt cong $z = f(x, y)$ bị mặt phẳng đứng $y = b$ cắt thành một đường cong một biến quen thuộc: $z = f(x, b)$. Độ dốc của đường cong này tại $x = a$ chính là đạo hàm riêng theo $x$, ký hiệu $f_x(a, b)$.

Tương tự, đóng băng $x = a$ cho lát cắt $z = f(a, y)$, có độ dốc là $f_y(a, b)$. Hai lát cắt này tạo thành hai đường tiếp tuyến vuông góc nhau về hình chiếu trên $Oxy$ — khung xương để dựng nên mặt phẳng tiếp xúc.

{% include interactive-frame.html path="interactives/chapter10/tangent-plane.html" title="Mặt phẳng tiếp xúc" description="Kéo (x₀, y₀); hai lát cắt cho f_x và f_y." height="720px" %}

## 3. Khám phá và Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Đạo hàm riêng của $f$ theo $x$ và theo $y$ tại $(a,b)$ là

$$f_x(a,b)=\frac{\partial f}{\partial x}(a,b)=\lim_{h\to 0}\frac{f(a+h,b)-f(a,b)}{h},\qquad f_y(a,b)=\frac{\partial f}{\partial y}(a,b)=\lim_{h\to 0}\frac{f(a,b+h)-f(a,b)}{h},$$

nếu các giới hạn này tồn tại.
</div>

**Quy tắc tính thực hành:** coi mọi biến khác là hằng số và dùng toàn bộ các quy tắc đạo hàm một biến.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $f(x,y)=x^2+3xy-y^2$. Khi đó $f_x=2x+3y$, $f_y=3x-2y$. Tại $(1,2)$: $f=3$, $f_x=8$, $f_y=-1$. Đi về hướng $x$ hàm tăng rất nhanh (độ dốc $+8$), đi về hướng $y$ hàm giảm nhẹ (độ dốc $-1$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phân biệt lũy thừa và hàm mũ).** Cho $g(x,y)=x^y$ ($x>0$).
- Cố định $y$: $g$ là hàm lũy thừa theo $x \implies g_x=yx^{y-1}$.
- Cố định $x$: $g$ là hàm mũ theo $y \implies g_y=x^y\ln x$.
Cũng với $f(x,y)=e^x\sin y$: $f_x=e^x\sin y$, $f_y=e^x\cos y$.
</div>

## 4. Mặt phẳng tiếp xúc và chứng minh

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Mặt phẳng tiếp xúc).** Nếu $f_x$, $f_y$ tồn tại tại $(a,b)$, mặt phẳng duy nhất chứa hai tiếp tuyến của hai lát cắt $y=b$ và $x=a$ tại điểm $P(a,b,f(a,b))$ có phương trình

$$z = f(a,b) + f_x(a,b)(x-a) + f_y(a,b)(y-b),$$

với vector pháp tuyến $\mathbf{n} = (f_x(a,b),\, f_y(a,b),\, -1)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Lát cắt $y=b$ là đường cong $t\mapsto(t,b,f(t,b))$, có vector tiếp tuyến tại $t=a$ là $\mathbf u=(1,0,f_x)$. Lát cắt $x=a$ là $t\mapsto(a,t,f(a,t))$, có tiếp tuyến $\mathbf v=(0,1,f_y)$. Hai vector không cùng phương, nên mặt phẳng chứa chúng có vector pháp tuyến là tích có hướng (bài 09_01):

$$\mathbf u\times\mathbf v = (-f_x,\,-f_y,\,1),$$

cùng phương với $(f_x,f_y,-1)$. Mặt phẳng đi qua $(a,b,f(a,b))$ với pháp tuyến này có phương trình $f_x(x-a)+f_y(y-b)-(z-f(a,b))=0$, rút gọn thành công thức trên.
</div>

Khi $f$ **khả vi** (bài 10_04), mặt phẳng này thực sự là xấp xỉ tuyến tính tốt nhất của mặt cong gần điểm tiếp xúc.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Với $f(x,y)=e^x\sin y$ tại $\left(0,\tfrac\pi2\right)$: $f=1$, $f_x=1$, $f_y=0$, nên mặt phẳng tiếp xúc là $z=1+x$. Dùng mặt phẳng này để xấp xỉ: $f\left(0.1,\tfrac\pi2+0.1\right)\approx 1.1$, trong khi giá trị chính xác là $1.0996$.
</div>

## 5. Video minh họa

{% include reel.html src="partial-derivatives-slices.mp4" caption="Đạo hàm riêng là độ dốc của hai lát cắt: cố định y thì được fₓ, cố định x thì được fᵧ; hai tiếp tuyến dựng nên mặt phẳng tiếp xúc, cát tuyến quay về tiếp tuyến, xấp xỉ tuyến tính, ví dụ eˣ sin y và độ dốc theo mọi hướng (video không lời, khoảng 3 phút 12 giây)." %}

{% include reel.html src="calc-1003-partial-tangent-plane.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Hai lát cắt vuông góc giữ cố định một biến trên mặt paraboloid z = x² + y², dựng hai tiếp tuyến xác định mặt phẳng tiếp xúc tại (1, 2) và so sánh xấp xỉ tuyến tính với giá trị thật tại (1,1; 1,9) (khoảng 3 phút 4 giây)." %}

## 6. Ứng dụng

**Kinh tế: sản phẩm cận biên.** Với hàm Cobb–Douglas $Q=K^{0.3}L^{0.7}$: $Q_L=0.7\tfrac QL$ là sản phẩm cận biên của lao động, $Q_K=0.3\tfrac QK$ là sản phẩm cận biên của vốn. Tại $K=8$, $L=27$ ($Q\approx18.74$): $Q_L\approx0.486$, $Q_K\approx0.703$. Thêm một đơn vị vốn làm tăng sản lượng nhiều hơn thêm một đơn vị lao động; doanh nghiệp đối chiếu các chỉ số này với chi phí vốn và tiền lương để tối ưu đầu tư.

**Vật lý: phương trình nhiệt.** Nhiệt độ $u(x,t)$ trên thanh kim loại thỏa phương trình đạo hàm riêng $u_t=k\,u_{xx}$. Hàm $u=e^{-kt}\sin x$ là một nghiệm vì $u_t=-ke^{-kt}\sin x$ và $u_{xx}=-e^{-kt}\sin x$. Nhiệt lan truyền làm biên độ sóng nhiệt tắt dần theo hàm mũ.

**Học máy: gradient của hàm mất mát.** Với một điểm dữ liệu $(x,y)$ và mô hình $\hat y=wx+b$, hàm mất mát $L=(wx+b-y)^2$ có $L_w=2(wx+b-y)x$, $L_b=2(wx+b-y)$. Gradient descent cập nhật $w\leftarrow w-\eta L_w$, $b\leftarrow b-\eta L_b$: mỗi tham số bước ngược lại độ dốc theo chính trục của nó.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $f_x$, $f_y$ của $f=x^3y^2-4xy$ và $f=\ln(x^2+y^2)$.
2. Tính $f_x$, $f_y$ của $f=\sin(xy)$ và $f=\dfrac x{x+y}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $3x^2y^2-4y$, $2x^3y-4x$; $\tfrac{2x}{x^2+y^2}$, $\tfrac{2y}{x^2+y^2}$.
2. $y\cos(xy)$, $x\cos(xy)$; $\tfrac{y}{(x+y)^2}$, $-\tfrac{x}{(x+y)^2}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Viết mặt phẳng tiếp xúc của $z=\sqrt{x^2+y^2}$ tại $(3,4)$.
4. Viết mặt phẳng tiếp xúc của $z=x^2+y^2$ tại $(1,1)$ và tìm giao điểm của nó với trục $Oz$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $f_x=\tfrac35$, $f_y=\tfrac45$: $z=5+\tfrac35(x-3)+\tfrac45(y-4)$.
4. $z=2+2(x-1)+2(y-1)=2x+2y-2$; cắt $Oz$ tại $(0,0,-2)$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $u=\sin(x-ct)$ thỏa phương trình sóng $u_{tt}=c^2u_{xx}$. Tổng quát hơn, chứng minh $u=F(x-ct)$ là nghiệm với mọi $F$ khả vi hai lần.
6. Cho $f(x,y)=\dfrac{xy}{x^2+y^2}$, $f(0,0)=0$. Chứng minh $f_x(0,0)=f_y(0,0)=0$, dù $f$ không liên tục tại gốc (bài 10_02).
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Quy tắc dây chuyền: $u_t=-cF\'(x-ct)$, $u_{tt}=c^2F\'\'$, $u_{xx}=F\'\'$.
6. $f(h,0)=0$ với mọi $h$, nên $\tfrac{f(h,0)-f(0,0)}h=0$. Đạo hàm riêng chỉ nhìn dọc hai trục, bỏ qua hành vi dọc các hướng khác.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Ở hàm một biến, có đạo hàm tại $a$ thì chắc chắn liên tục tại $a$. Qua bài tập 6, giải thích vì sao ở hàm nhiều biến điều này **không còn đúng** khi chỉ có đạo hàm riêng $f_x, f_y$?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Đạo hàm riêng chỉ kiểm tra giới hạn dọc theo đúng $2$ đường thẳng song song trục $Ox, Oy$, không kiểm soát các đường chéo hay đường cong khác tiến về $(a, b)$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Mặt nón $z = \sqrt{x^2 + y^2}$ có đỉnh nhọn tại $(0, 0, 0)$. Hãy tính $f_x(0, 0)$ bằng định nghĩa để thấy vì sao mặt nón không có mặt phẳng tiếp xúc tại gốc. Điều gì xảy ra với mặt $z = \sqrt{x^2 + y^2}$ ở những điểm khác gốc (như ở bài tập 3)?
{: start="8"}

**Bổ sung (phong cách Demidovich).**

9. Tính các đạo hàm riêng cấp một của $f(x, y) = x^y$ ($x > 0$) và $g(x, y, z) = \ln\!\left(x + \sqrt{x^2 + y^2 + z^2}\right)$.
10. Viết phương trình mặt phẳng tiếp xúc và đường thẳng pháp tuyến của mặt $z = x^2 - 2xy + y^3$ tại điểm $(1, 2, 5)$.
11. Tìm điểm trên mặt paraboloid $z = x^2 + 2y^2$ sao cho mặt phẳng tiếp xúc tại đó song song với mặt phẳng $4x - 8y - z = 10$.
12. Cho $u(x, y) = \dfrac{x^2 y}{x + y}$ ($x + y \ne 0$). Chứng minh $x u_x + y u_y = 2u$.
13. Cho $f(x, y) = \begin{cases} \dfrac{xy(x^2 - y^2)}{x^2 + y^2}, & (x, y) \ne (0, 0) \\ 0, & (x, y) = (0, 0). \end{cases}$ Tính $f_x(0, 0)$ và $f_y(0, 0)$ bằng định nghĩa.
14. Chứng minh rằng mọi mặt phẳng tiếp xúc của mặt $z = x\,\varphi\!\left(\dfrac{y}{x}\right)$ (với $\varphi$ khả vi, $x \ne 0$) đều đi qua gốc tọa độ $O(0, 0, 0)$.
{: start="9"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

9. $f_x = y x^{y-1}$, $f_y = x^y \ln x$. Đặt $r = \sqrt{x^2 + y^2 + z^2}$: $g_x = \frac{1}{r}$, $g_y = \frac{y}{r(x+r)}$, $g_z = \frac{z}{r(x+r)}$.
10. $f_x(1, 2) = -2$, $f_y(1, 2) = 10$. Tiếp diện: $2x - 10y + z + 13 = 0$; pháp tuyến: $\frac{x - 1}{2} = \frac{y - 2}{-10} = \frac{z - 5}{1}$.
11. Pháp tuyến $(2x, 4y, -1)$ cùng phương với $(4, -8, -1) \implies x = 2$, $y = -2$, $z = 12$. Điểm $(2, -2, 12)$.
12. $u_x = \frac{x^2 y + 2xy^2}{(x+y)^2}$, $u_y = \frac{x^3}{(x+y)^2} \implies x u_x + y u_y = \frac{2x^2 y(x+y)}{(x+y)^2} = 2u$.
13. $f_x(0, 0) = \lim_{h\to 0}\frac{f(h, 0) - 0}{h} = 0$, và tương tự $f_y(0, 0) = 0$.
14. $z_x = \varphi(\frac{y}{x}) - \frac{y}{x}\varphi'(\frac{y}{x})$, $z_y = \varphi'(\frac{y}{x})$. Tại $(x_0, y_0, z_0)$, thay $(0, 0, 0)$ vào tiếp diện được $-z_0 = -x_0 z_x - y_0 z_y$, đúng vì $x_0 z_x + y_0 z_y = x_0\varphi(\frac{y_0}{x_0}) = z_0$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $f_x$: đạo hàm theo $x$ khi cố định $y$, là độ dốc của lát cắt đứng $y=b$.
- Mặt phẳng tiếp xúc: $z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)$, pháp tuyến $(f_x,f_y,-1)$.
- Chỉ có đạo hàm riêng $f_x, f_y$ chưa đảm bảo hàm liên tục hoặc trơn theo mọi hướng.
- Ứng dụng: sản phẩm cận biên, phương trình truyền nhiệt – sóng, và hướng cập nhật gradient descent.
</div>
