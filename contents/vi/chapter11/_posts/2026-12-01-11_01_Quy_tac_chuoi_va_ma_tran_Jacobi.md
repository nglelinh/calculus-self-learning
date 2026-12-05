---
layout: post
title: "Quy tắc chuỗi và ma trận Jacobi"
chapter: '11'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Đạo hàm của hàm hợp nhiều biến, chứng minh quy tắc chuỗi từ tính khả vi, ma trận Jacobi và quy tắc chuỗi dạng nhân ma trận; ứng dụng hạch toán tăng trưởng Cobb–Douglas."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tính đạo hàm của hàm hợp $z=f(x(t),y(t))$ và $z=f(x(s,t),y(s,t))$;
- chứng minh quy tắc chuỗi từ định nghĩa khả vi;
- lập ma trận Jacobi và viết quy tắc chuỗi bằng phép nhân ma trận.

</div>

## Vì sao cần bài này

Trong thực tế các biến hiếm khi độc lập: nhiệt độ phụ thuộc vị trí, vị trí phụ thuộc thời gian; sản lượng phụ thuộc vốn và lao động, hai đại lượng này lại thay đổi theo năm. Quy tắc chuỗi cho biết đại lượng cuối thay đổi thế nào khi biến gốc thay đổi. Đây cũng là công cụ duy nhất đứng sau thuật toán lan truyền ngược (bài 11_05).

## Quy tắc chuỗi một tham số

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $x(t)$, $y(t)$ khả vi tại $t$ và $f$ khả vi tại $(x(t),y(t))$ thì $z(t)=f(x(t),y(t))$ khả vi tại $t$ và

$$\frac{dz}{dt}=f_x\,\frac{dx}{dt}+f_y\,\frac{dy}{dt}.$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $\Delta x=x(t+\Delta t)-x(t)$, $\Delta y=y(t+\Delta t)-y(t)$. Vì $f$ khả vi (bài 10_04),

$$\Delta z=f_x\Delta x+f_y\Delta y+\varepsilon(\Delta x,\Delta y)\sqrt{\Delta x^2+\Delta y^2},$$

với $\varepsilon\to0$ khi $(\Delta x,\Delta y)\to(0,0)$ (đặt $\varepsilon(0,0)=0$). Chia cho $\Delta t\ne0$:

$$\frac{\Delta z}{\Delta t}=f_x\frac{\Delta x}{\Delta t}+f_y\frac{\Delta y}{\Delta t}\pm\varepsilon\sqrt{\Big(\frac{\Delta x}{\Delta t}\Big)^2+\Big(\frac{\Delta y}{\Delta t}\Big)^2}.$$

Khi $\Delta t\to0$: $x$, $y$ liên tục nên $(\Delta x,\Delta y)\to0$ và $\varepsilon\to0$, còn căn thức tiến tới $\sqrt{x\'^2+y\'^2}$ hữu hạn. Vậy số hạng cuối tiến tới 0, ta được công thức.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $z=x^2y$, $x=\cos t$, $y=\sin t$. Theo quy tắc chuỗi:

$$\frac{dz}{dt}=2xy\cdot(-\sin t)+x^2\cos t=-2\cos t\sin^2t+\cos^3t.$$

Kiểm tra trực tiếp: $z=\cos^2t\sin t$, $z\'=-2\cos t\sin^2t+\cos^3t$. Khớp.
</div>

## Nhiều tham số

Nếu $x=x(s,t)$, $y=y(s,t)$ thì, giữ một tham số cố định và áp dụng định lý 1:

$$z_s=f_x\,x_s+f_y\,y_s,\qquad z_t=f_x\,x_t+f_y\,y_t.$$

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Toạ độ cực).** Với $x=r\cos\theta$, $y=r\sin\theta$:

$$z_r=f_x\cos\theta+f_y\sin\theta,\qquad z_\theta=-f_x\,r\sin\theta+f_y\,r\cos\theta.$$

Với $f=x^2+y^2$: $z_r=2x\cos\theta+2y\sin\theta=2r$, đúng với $z=r^2$.
</div>

{% include reel.html src="chain-rule-jacobian.mp4" caption="Quy tắc chuỗi và ma trận Jacobi: điểm chạy trên đường tròn, ô lưới nhỏ qua hai phép biến đổi G rồi F, hệ số phóng diện tích nhân với nhau, kiểm tra bằng số, sơ đồ đường đi, nhân ma trận, toạ độ cực và tốc độ tăng trưởng (video không lời, khoảng 3 phút 12 giây)." %}

## Ma trận Jacobi

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Với $F=(F_1,\dots,F_m):\mathbb R^n\to\mathbb R^m$ khả vi, **ma trận Jacobi** là ma trận $m\times n$

$$J_F=\begin{pmatrix}\dfrac{\partial F_1}{\partial x_1}&\cdots&\dfrac{\partial F_1}{\partial x_n}\\\vdots&&\vdots\\\dfrac{\partial F_m}{\partial x_1}&\cdots&\dfrac{\partial F_m}{\partial x_n}\end{pmatrix}.$$

Khi $m=n$, định thức của nó gọi là **Jacobian**.
</div>

Ma trận Jacobi là ánh xạ tuyến tính xấp xỉ tốt nhất $F$ gần một điểm: $F(a+h)\approx F(a)+J_F(a)h$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Quy tắc chuỗi dạng ma trận).** Nếu $G$ khả vi tại $a$ và $F$ khả vi tại $G(a)$ thì

$$J_{F\circ G}(a)=J_F(G(a))\,J_G(a).$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử hàng $i$, cột $j$ của vế trái là $\partial(F_i\circ G)/\partial x_j$. Áp dụng quy tắc chuỗi (dạng nhiều biến trung gian $u_k=G_k$, chứng minh y hệt định lý 1) cho hàm số $F_i(u_1,\dots,u_p)$:

$$\frac{\partial(F_i\circ G)}{\partial x_j}=\sum_{k=1}^p\frac{\partial F_i}{\partial u_k}\frac{\partial G_k}{\partial x_j},$$

đúng là phần tử $(i,j)$ của tích $J_F J_G$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $G(r,\theta)=(r\cos\theta,r\sin\theta)$ có

$$J_G=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix},\qquad\det J_G=r.$$

Một ô nhỏ $dr\,d\theta$ bị biến thành ô có diện tích xấp xỉ $r\,dr\,d\theta$; ta sẽ dùng điều này ở chương 13. Ví dụ 2 chính là $(z_r\ z_\theta)=(f_x\ f_y)\,J_G$.
</div>

## Ứng dụng: hạch toán tăng trưởng (kinh tế)

Với hàm sản xuất Cobb–Douglas $Q=AK^{0.3}L^{0.7}$, vốn $K(t)$ và lao động $L(t)$ thay đổi theo thời gian. Quy tắc chuỗi cho

$$\frac{Q'}{Q}=\frac{A'}{A}+0.3\,\frac{K'}{K}+0.7\,\frac{L'}{L}.$$

Nếu vốn tăng 5%/năm, lao động tăng 1%/năm và $A$ không đổi thì sản lượng tăng khoảng $0.3\cdot5+0.7\cdot1=2.2$%/năm. Phần tăng trưởng thực tế vượt con số này được gán cho $A$, gọi là năng suất nhân tố tổng hợp.

## Bài tập

**Cơ bản.**

1. $z=e^{xy}$, $x=t^2$, $y=t^3$. Tính $dz/dt$ bằng quy tắc chuỗi và kiểm tra trực tiếp.
2. $w=xyz$, $x=t$, $y=t^2$, $z=t^3$. Tính $dw/dt$.

<details markdown="1">
<summary>Đáp án</summary>

1. $dz/dt=ye^{xy}\cdot2t+xe^{xy}\cdot3t^2=5t^4e^{t^5}$, khớp với $z=e^{t^5}$.
2. $yz\cdot1+xz\cdot2t+xy\cdot3t^2=t^5+2t^5+3t^5=6t^5$.

</details>

**Trung bình.**

3. Tìm ma trận Jacobi và Jacobian của $(u,v)=(x+y,\,xy)$.
4. Chứng minh $u(x,t)=f(x-ct)$ thoả $u_t+c\,u_x=0$ với mọi $f$ khả vi (phương trình vận chuyển).
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\begin{pmatrix}1&1\\\\y&x\end{pmatrix}$, Jacobian $x-y$.
4. Đặt $s=x-ct$: $u_t=f\'(s)\cdot(-c)$, $u_x=f\'(s)$, nên $u_t+cu_x=0$.
{: start="3"}

</details>

**Nâng cao.**

5. (Định lý Euler về hàm thuần nhất.) Nếu $f(tx,ty)=t^nf(x,y)$ với mọi $t>0$ thì $xf_x+yf_y=nf$. Kiểm tra với Cobb–Douglas $K^{0.3}L^{0.7}$.
6. Với $x=r\cos\theta$, $y=r\sin\theta$, chứng minh $f_x^2+f_y^2=z_r^2+\dfrac{1}{r^2}z_\theta^2$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Lấy đạo hàm hai vế theo $t$ rồi cho $t=1$: $xf_x+yf_y=nf$. Cobb–Douglas có $n=1$: $KQ_K+LQ_L=Q$, tức trả công theo năng suất biên vừa hết sản lượng.
6. Từ ví dụ 2, $z_r^2+z_\theta^2/r^2=(f_x\cos\theta+f_y\sin\theta)^2+(-f_x\sin\theta+f_y\cos\theta)^2=f_x^2+f_y^2$.
{: start="5"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\dfrac{dz}{dt}=f_xx\'+f_yy\'$; chứng minh dựa trên tính khả vi của $f$.
- Nhiều tham số: giữ cố định các tham số khác rồi áp dụng cùng công thức.
- Ma trận Jacobi gom mọi đạo hàm riêng; quy tắc chuỗi là $J_{F\circ G}=J_F\,J_G$.
- Toạ độ cực có Jacobian $r$; Cobb–Douglas cho công thức hạch toán tăng trưởng.
</div>
