---
layout: post
title: "Giá trị lớn nhất, nhỏ nhất trên miền đóng"
chapter: '12'
order: 2
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Định lý Weierstrass trên tập đóng bị chặn có chứng minh, quy trình điểm tới hạn bên trong và trên biên; nhiệt độ trên đĩa kim loại và hộp không nắp có diện tích nhỏ nhất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- phát biểu và chứng minh định lý Weierstrass cho hàm hai biến;
- tìm giá trị lớn nhất, nhỏ nhất trên miền đóng bị chặn bằng cách xét bên trong và biên;
- giải bài toán tối ưu thực tế trên miền không đóng bằng lập luận bổ sung.

</div>

## Vì sao cần bài này

Bài 12_01 tìm cực trị *địa phương*. Trong thực tế ta cần giá trị lớn nhất, nhỏ nhất *toàn cục* trên một miền: nhiệt độ cao nhất trên tấm kim loại, chi phí thấp nhất trong giới hạn kỹ thuật. Giá trị đó có thể nằm trên biên, nơi $\nabla f$ không cần bằng 0.

## Định lý Weierstrass

Một tập $D\subset\mathbb R^2$ là **đóng** nếu chứa mọi điểm biên của nó, **bị chặn** nếu nằm trong một hình tròn nào đó.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Weierstrass).** Hàm $f$ liên tục trên tập đóng, bị chặn $D$ đạt giá trị lớn nhất và nhỏ nhất trên $D$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta dùng định lý Bolzano–Weierstrass hai chiều: mọi dãy bị chặn trong $\mathbb R^2$ có dãy con hội tụ (lấy dãy con hội tụ theo toạ độ $x$, rồi từ đó dãy con hội tụ theo $y$, như ở bài 01_06).

*$f$ bị chặn trên.* Nếu không, có $p_n\in D$ với $f(p_n)>n$. Một dãy con $p_{n_k}\to p$; $p\in D$ vì $D$ đóng. Do liên tục, $f(p_{n_k})\to f(p)$ hữu hạn, mâu thuẫn.

*Đạt giá trị lớn nhất.* Đặt $M=\sup_Df$ và chọn $p_n\in D$ với $f(p_n)>M-1/n$. Một dãy con hội tụ về $p\in D$, và $f(p)=\lim f(p_{n_k})=M$. Giá trị nhỏ nhất: áp dụng cho $-f$.
</div>

**Quy trình.** (1) Tìm các điểm tới hạn bên trong $D$ và tính $f$ tại đó. (2) Tìm giá trị lớn nhất, nhỏ nhất của $f$ trên biên (thường tham số hoá biên thành bài toán một biến). (3) So sánh tất cả các giá trị.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f=x^2-2xy+2y$ trên hình chữ nhật $[0,3]\times[0,2]$.

- Bên trong: $\nabla f=(2x-2y,\,-2x+2)=0$ cho $(1,1)$, $f=1$.
- $y=0$: $f=x^2\in[0,9]$. $x=3$: $f=9-4y\in[1,9]$. $y=2$: $f=(x-2)^2\in[0,4]$. $x=0$: $f=2y\in[0,4]$.

Giá trị lớn nhất $9$ tại $(3,0)$, nhỏ nhất $0$ tại $(0,0)$ và $(2,2)$, đều trên biên.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $f=x^2+y^2-2x$ trên đĩa $x^2+y^2\le4$. Bên trong: $(1,0)$, $f=-1$. Trên biên $x^2+y^2=4$: $f=4-2x$ với $x\in[-2,2]$, từ $0$ đến $8$. Lớn nhất $8$ tại $(-2,0)$, nhỏ nhất $-1$ tại $(1,0)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Nhiệt độ trên đĩa).** $T=x^2+2y^2-x$ trên $x^2+y^2\le1$.

- Bên trong: $(1/2,0)$, $T=-1/4$.
- Biên: $y^2=1-x^2$, $T=2-x^2-x$ với $x\in[-1,1]$; đạo hàm $-2x-1=0$ tại $x=-1/2$, $T=9/4$; hai đầu $T(1)=0$, $T(-1)=2$.

Nóng nhất $9/4$ tại $(-1/2,\pm\sqrt3/2)$, lạnh nhất $-1/4$ tại $(1/2,0)$.
</div>

## Ứng dụng: hộp không nắp

Hộp chữ nhật không nắp thể tích $32$ có diện tích vật liệu $S=xy+2xz+2yz$ nhỏ nhất bằng bao nhiêu? Thay $z=32/(xy)$: $S=xy+\dfrac{64}{y}+\dfrac{64}{x}$ với $x,y>0$. $\nabla S=0$ cho $y=64/x^2$, $x=64/y^2$, nên $x=y=4$, $z=2$, $S=48$.

Miền $x,y>0$ không đóng, nên phải lập luận thêm: khi $x$ hoặc $y$ tiến tới $0$ hay $\infty$ thì $S\to\infty$ (nếu $x\to0$ thì $64/x\to\infty$; nếu $x\to\infty$ thì $xy$ hoặc $64/y$ lớn). Vì vậy giá trị nhỏ nhất đạt trên một tập đóng bị chặn kiểu $[\varepsilon,R]^2$, tại điểm tới hạn duy nhất.

## Bài tập

**Cơ bản.**

1. Giá trị lớn nhất, nhỏ nhất của $f=x+y$ trên hình vuông $[0,1]^2$.
2. Giá trị lớn nhất, nhỏ nhất của $f=xy$ trên đĩa $x^2+y^2\le2$.

<details markdown="1">
<summary>Đáp án</summary>

1. Không có điểm tới hạn; lớn nhất $2$ tại $(1,1)$, nhỏ nhất $0$ tại $(0,0)$.
2. Bên trong: $(0,0)$, $f=0$. Biên $x=\sqrt2\cos t$, $y=\sqrt2\sin t$: $f=\sin2t$. Lớn nhất $1$ tại $\pm(1,1)$, nhỏ nhất $-1$ tại $\pm(1,-1)$.

</details>

**Trung bình.**

3. $f=x^2+y^2-x-y$ trên tam giác $x,y\ge0$, $x+y\le2$.
4. Chứng minh trong mọi hộp chữ nhật có nắp, thể tích $V$ cố định, hình lập phương có diện tích nhỏ nhất.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Bên trong $(1/2,1/2)$, $f=-1/2$. Cạnh $y=0$: $x^2-x\in[-1/4,2]$; cạnh $x=0$ tương tự; cạnh $x+y=2$: $2(x-1)^2\in[0,2]$. Lớn nhất $2$ tại $(2,0)$, $(0,2)$; nhỏ nhất $-1/2$.
4. $S=2(xy+V/x+V/y)$; $\nabla S=0$ cho $x=y=V^{1/3}$, $z=V^{1/3}$; lập luận biên như ví dụ hộp không nắp.
{: start="3"}

</details>

**Nâng cao.**

5. Cho ví dụ hàm liên tục trên đĩa mở $x^2+y^2<1$ không đạt giá trị lớn nhất, và hàm liên tục trên tập đóng không bị chặn không đạt giá trị nhỏ nhất.
6. Chứng minh: nếu $f$ liên tục trên $\mathbb R^2$ và $f(p)\to+\infty$ khi $\lVert p\rVert\to\infty$ thì $f$ đạt giá trị nhỏ nhất.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $f=x$ trên đĩa mở (giá trị tiến tới 1 nhưng không đạt); $f=e^{-x}$ trên nửa mặt phẳng $x\ge0$ (tiến tới 0 nhưng không đạt).
6. Chọn $R$ để $f>f(0)$ khi $\lVert p\rVert>R$. Trên đĩa đóng bán kính $R$, $f$ đạt nhỏ nhất (định lý 1); giá trị đó $\le f(0)$, nên cũng nhỏ nhất trên cả mặt phẳng.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y)=x^2+2y^2-2x$ trên đĩa đóng $x^2+y^2\le4$.
8. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y)=x^3+y^3-3xy$ trên hình vuông $[0,2]^2$.
9. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y)=xy(1-x-y)$ trên tam giác đóng $x\ge0$, $y\ge0$, $x+y\le1$.
10. Trong các hình hộp chữ nhật có ba mặt nằm trên ba mặt phẳng toạ độ và một đỉnh nằm trên mặt phẳng $\dfrac xa+\dfrac yb+\dfrac zc=1$ ($a,b,c>0$), tìm thể tích lớn nhất.
11. Tìm khoảng cách ngắn nhất từ điểm $(0,0,c)$ đến mặt paraboloid $z=x^2+y^2$ theo tham số $c\in\mathbb R$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Bên trong: $(1,0)$, $f=-1$. Trên biên $y^2=4-x^2$: $f=-x^2-2x+8$ với $x\in[-2,2]$, đạt cực đại tại $x=-1$ ($y=\pm\sqrt3$). Lớn nhất $9$ tại $(-1,\pm\sqrt3)$; nhỏ nhất $-1$ tại $(1,0)$.
8. Điểm tới hạn bên trong: $(1,1)$, $f=-1$. Trên các cạnh $x=0$ hoặc $y=0$: $f\in[0,8]$; trên cạnh $x=2$ (hoặc $y=2$): $f=t^3-6t+8$ có cực tiểu tại $t=\sqrt2$ ($8-4\sqrt2>0$) và cực đại tại $t=2$ ($f(2,2)=4$). Lớn nhất $8$ tại $(2,0)$ và $(0,2)$; nhỏ nhất $-1$ tại $(1,1)$.
9. Trên cả ba cạnh của tam giác, $f=0$. Bên trong: $f_x=y(1-2x-y)=0$, $f_y=x(1-x-2y)=0$ cho $(1/3,1/3)$ với $f=1/27$. Vậy GTLN là $1/27$, GTNN là $0$.
10. Tối đa $V=xyz$ với $z=c(1-x/a-y/b)$ trên tam giác $x,y\ge0$, $x/a+y/b\le1$. Trên biên $V=0$; bên trong $x=a/3$, $y=b/3$, $z=c/3$, thể tích lớn nhất $V_{\max}=\dfrac{abc}{27}$.
11. Bình phương khoảng cách là $D(r)=r^2+(r^2-c)^2$ với $r^2=x^2+y^2\ge0$. Nếu $c\le\tfrac12$, nhỏ nhất tại $r=0$, khoảng cách $\lvert c\rvert$; nếu $c>\tfrac12$, nhỏ nhất tại $r^2=c-\tfrac12$, khoảng cách $\sqrt{c-\tfrac14}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hàm liên tục trên tập đóng, bị chặn luôn đạt giá trị lớn nhất, nhỏ nhất.
- Quy trình: điểm tới hạn bên trong, cực trị trên biên, so sánh.
- Cực trị toàn cục thường nằm trên biên, nơi $\nabla f\ne0$.
- Miền không đóng: kiểm tra hành vi khi tiến ra biên hoặc vô cùng.
</div>
