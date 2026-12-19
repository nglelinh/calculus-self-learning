---
layout: post
title: "Quy tắc chuỗi và ma trận Jacobi"
chapter: '11'
order: 1
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Đạo hàm của hàm hợp nhiều biến, chứng minh quy tắc chuỗi từ tính khả vi, ma trận Jacobi và quy tắc chuỗi dạng nhân ma trận; ứng dụng hạch toán tăng trưởng Cobb–Douglas."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích quy tắc chuỗi như sự truyền tốc độ biến thiên qua các biến trung gian;
- tính đạo hàm hàm hợp $z=f(x(t),y(t))$ và $z=f(x(s,t),y(s,t))$;
- chứng minh quy tắc chuỗi từ định nghĩa khả vi;
- lập ma trận Jacobi và viết quy tắc chuỗi tổng quát dưới dạng nhân ma trận $J_{F\circ G} = J_F\,J_G$.

</div>

## 1. Bài toán mở đầu: Tác động gián tiếp qua nhiều mắt xích

Trong thực tế, các đại lượng hiếm khi phụ thuộc trực tiếp vào một biến gốc duy nhất:
- Nhiệt độ trên đồng bằng phụ thuộc vị trí $(x, y)$, trong khi một thiết bị bay không người lái di chuyển theo quỹ đạo $(x(t), y(t))$ theo thời gian $t$. Cảm biến trên thiết bị đo được nhiệt độ biến thiên với tốc độ nào theo $t$?
- Sản lượng kinh tế $Q(K, L)$ phụ thuộc vốn $K$ và lao động $L$, nhưng cả $K(t)$ và $L(t)$ đều biến động theo từng năm.

**Câu hỏi:** Khi biến gốc $t$ nhích một lượng nhỏ $\Delta t$, sự thay đổi đó lan truyền qua nhiều nhánh trung gian $(x, y)$ để làm $z = f(x, y)$ biến đổi ra sao? Và nếu có nhiều biến đầu vào lẫn nhiều biến đầu ra ($\mathbb{R}^n \to \mathbb{R}^p \to \mathbb{R}^m$), cấu trúc toán học nào gom gọn toàn bộ quy tắc chuỗi thành một phép tính duy nhất?

## 2. Trực giác: Cộng đóng góp theo từng nhánh

![Quy tắc chuỗi nhiều biến và ma trận Jacobi]({{ site.baseurl }}/img/chapter11/11_01_chain_rule_jacobian.svg)
*Ma trận Jacobi $J_f$ ánh xạ vi phân đầu vào $dt$ sang $du$, và đạo hàm hàm hợp là phép nhân ma trận $J_g J_f$.*

Khi $t$ nhích một lượng nhỏ $\Delta t$:
- Biến $x$ thay đổi xấp xỉ $\Delta x \approx x'(t)\,\Delta t$.
- Biến $y$ thay đổi xấp xỉ $\Delta y \approx y'(t)\,\Delta t$.
Nhờ tính khả vi của $f$ (bài 10_04), sự thay đổi của $z$ bằng tổng đóng góp tuyến tính từ từng nhánh:

$$\Delta z \approx f_x\,\Delta x + f_y\,\Delta y \approx \bigl(f_x\,x'(t) + f_y\,y'(t)\bigr)\,\Delta t.$$

Chia cho $\Delta t$ và cho $\Delta t \to 0$, ta thu được ngay tốc độ biến thiên tổng hợp theo $t$: mỗi đường đi từ $t$ đến $z$ nhân các đạo hàm dọc theo đường đó, rồi cộng tất cả các đường lại.

## 3. Quy tắc chuỗi một tham số và nhiều tham số

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Quy tắc chuỗi một tham số).** Nếu $x(t)$, $y(t)$ khả vi tại $t$ và $f$ khả vi tại $(x(t),y(t))$ thì $z(t)=f(x(t),y(t))$ khả vi tại $t$ và

$$\frac{dz}{dt}=f_x\,\frac{dx}{dt}+f_y\,\frac{dy}{dt}.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $\Delta x=x(t+\Delta t)-x(t)$, $\Delta y=y(t+\Delta t)-y(t)$. Vì $f$ khả vi tại $(x(t),y(t))$:

$$\Delta z=f_x\Delta x+f_y\Delta y+\varepsilon(\Delta x,\Delta y)\sqrt{\Delta x^2+\Delta y^2},$$

với $\varepsilon\to 0$ khi $(\Delta x,\Delta y)\to(0,0)$ (quy ước $\varepsilon(0,0)=0$). Chia cho $\Delta t\ne 0$:

$$\frac{\Delta z}{\Delta t}=f_x\frac{\Delta x}{\Delta t}+f_y\frac{\Delta y}{\Delta t}\pm\varepsilon\sqrt{\Big(\frac{\Delta x}{\Delta t}\Big)^2+\Big(\frac{\Delta y}{\Delta t}\Big)^2}.$$

Khi $\Delta t\to 0$: do $x, y$ liên tục nên $(\Delta x,\Delta y)\to(0,0)$ và $\varepsilon\to 0$, trong khi căn thức tiến tới $\sqrt{x'(t)^2+y'(t)^2}$ hữu hạn. Số hạng cuối triệt tiêu về $0$, cho ta công thức cần chứng minh.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $z=x^2y$ với $x=\cos t$, $y=\sin t$. Theo quy tắc chuỗi:

$$\frac{dz}{dt}=2xy\cdot(-\sin t)+x^2\cos t=-2\cos t\sin^2t+\cos^3t.$$

Kiểm tra trực tiếp bằng cách thế vào: $z=\cos^2t\sin t \implies z'=-2\cos t\sin^2t+\cos^3t$. Hai cách khớp hoàn toàn.
</div>

Nếu có **nhiều tham số** $x=x(s,t)$, $y=y(s,t)$, ta chỉ cần cố định từng tham số một và áp dụng Định lý 1:

$$z_s=f_x\,x_s+f_y\,y_s,\qquad z_t=f_x\,x_t+f_y\,y_t.$$

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đổi sang tọa độ cực).** Với $x=r\cos\theta$, $y=r\sin\theta$:

$$z_r=f_x\cos\theta+f_y\sin\theta,\qquad z_\theta=-f_x\,r\sin\theta+f_y\,r\cos\theta.$$

Thử với $f=x^2+y^2$: $z_r=2x\cos\theta+2y\sin\theta=2r$, khớp với $z=r^2$.
</div>

{% include reel.html src="chain-rule-jacobian.mp4" caption="Quy tắc chuỗi và ma trận Jacobi: điểm chạy trên đường tròn, ô lưới nhỏ qua hai phép biến đổi G rồi F, hệ số phóng diện tích nhân với nhau, kiểm tra bằng số, sơ đồ đường đi, nhân ma trận, tọa độ cực và tốc độ tăng trưởng (video không lời, khoảng 3 phút 12 giây)." %}

{% include reel.html src="calc-1004-multivar-chain-rule.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Quy tắc dây chuyền nhiều biến qua sơ đồ cây phụ thuộc, nhân dọc theo nhánh và cộng mọi con đường cho cả 1 tham số t (dz/dt = ∇z · r′(t)) lẫn 2 tham số (u, v) (khoảng 3 phút 4 giây)." %}

## 4. Ma trận Jacobi: Quy tắc chuỗi ở dạng tổng quát

Khi ánh xạ đi từ $\mathbb{R}^n$ vào $\mathbb{R}^m$, đạo hàm không còn là một số hay một vector, mà là một **ma trận** gom toàn bộ đạo hàm riêng cấp một:

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Với $F=(F_1,\dots,F_m):\mathbb R^n\to\mathbb R^m$ khả vi, **ma trận Jacobi** là ma trận $m\times n$:

$$J_F=\begin{pmatrix}\dfrac{\partial F_1}{\partial x_1}&\cdots&\dfrac{\partial F_1}{\partial x_n}\\\vdots&&\vdots\\\dfrac{\partial F_m}{\partial x_1}&\cdots&\dfrac{\partial F_m}{\partial x_n}\end{pmatrix}.$$

Khi $m=n$, định thức $\det J_F$ gọi là **Jacobian**.
</div>

Về bản chất, $J_F(a)$ là **ánh xạ tuyến tính xấp xỉ tốt nhất** $F$ gần điểm $a$: $F(a+h)\approx F(a)+J_F(a)h$. Vì đạo hàm của hàm hợp chính là hợp của các xấp xỉ tuyến tính, quy tắc chuỗi biến thành **phép nhân ma trận**:

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Quy tắc chuỗi dạng ma trận).** Nếu $G:\mathbb{R}^n\to\mathbb{R}^p$ khả vi tại $a$ và $F:\mathbb{R}^p\to\mathbb{R}^m$ khả vi tại $G(a)$ thì

$$J_{F\circ G}(a)=J_F(G(a))\,J_G(a).$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử hàng $i$, cột $j$ của vế trái là $\partial(F_i\circ G)/\partial x_j$. Áp dụng quy tắc chuỗi nhiều biến trung gian $u_k=G_k$ cho hàm số $F_i(u_1,\dots,u_p)$:

$$\frac{\partial(F_i\circ G)}{\partial x_j}=\sum_{k=1}^p\frac{\partial F_i}{\partial u_k}\frac{\partial G_k}{\partial x_j},$$

đúng bằng tích vô hướng hàng $i$ của $J_F$ với cột $j$ của $J_G$, tức phần tử $(i,j)$ của $J_F\,J_G$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hệ số phóng diện tích tọa độ cực).** Phép đổi $G(r,\theta)=(r\cos\theta,r\sin\theta)$ có

$$J_G=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix},\qquad\det J_G=r.$$

Ô nhỏ $dr\,d\theta$ bị biến thành ô cong có diện tích xấp xỉ $r\,dr\,d\theta$ (chương 13). Ví dụ 2 ở trên viết gọn bằng ma trận chính là $(z_r\ z_\theta)=(f_x\ f_y)\,J_G$.
</div>

## 5. Ứng dụng: Hạch toán tăng trưởng (Kinh tế học)

Với hàm sản xuất Cobb–Douglas $Q=AK^{0.3}L^{0.7}$, trong đó vốn $K(t)$, lao động $L(t)$ và công nghệ $A(t)$ biến đổi theo thời gian, lấy logarit rồi dùng quy tắc chuỗi cho:

$$\frac{Q'}{Q}=\frac{A'}{A}+0.3\,\frac{K'}{K}+0.7\,\frac{L'}{L}.$$

Nếu vốn tăng $5\%/\text{năm}$, lao động tăng $1\%/\text{năm}$ và $A$ không đổi thì sản lượng tăng khoảng $0.3(5\%)+0.7(1\%)=2.2\%/\text{năm}$. Phần tăng trưởng thực tế vượt mức $2.2\%$ này được quy cho $\tfrac{A'}{A}$ — gọi là **năng suất nhân tố tổng hợp (TFP)**.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Cho $z=e^{xy}$, $x=t^2$, $y=t^3$. Tính $dz/dt$ bằng quy tắc chuỗi và kiểm tra trực tiếp.
2. Cho $w=xyz$, $x=t$, $y=t^2$, $z=t^3$. Tính $dw/dt$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $dz/dt=ye^{xy}\cdot 2t+xe^{xy}\cdot 3t^2=5t^4e^{t^5}$, khớp với $z=e^{t^5}$.
2. $yz\cdot 1+xz\cdot 2t+xy\cdot 3t^2=t^5+2t^5+3t^5=6t^5$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm ma trận Jacobi và Jacobian của phép biến đổi $(u,v)=(x+y,\,xy)$.
4. Chứng minh $u(x,t)=f(x-ct)$ thỏa phương trình vận chuyển $u_t+c\,u_x=0$ với mọi $f$ khả vi. Giải thích ý nghĩa vật lý của nghiệm này.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\begin{pmatrix}1&1\\y&x\end{pmatrix}$, Jacobian $x-y$.
4. Đặt $s=x-ct$: $u_t=f'(s)\cdot(-c)$, $u_x=f'(s) \implies u_t+cu_x=0$. Đây là sóng giữ nguyên hình dạng $f$ dịch chuyển sang phải với vận tốc $c$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. *(Định lý Euler về hàm thuần nhất)* Chứng minh rằng nếu $f(tx,ty)=t^nf(x,y)$ với mọi $t>0$ thì $xf_x+yf_y=nf$. Kiểm tra lại với hàm Cobb–Douglas $Q=K^{0.3}L^{0.7}$.
6. Với phép đổi $x=r\cos\theta$, $y=r\sin\theta$, chứng minh bất biến độ dài gradient: $f_x^2+f_y^2=z_r^2+\dfrac{1}{r^2}z_\theta^2$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đạo hàm hai vế $f(tx,ty)=t^nf(x,y)$ theo $t$ bằng quy tắc chuỗi, rồi thay $t=1$: $xf_x+yf_y=nf$. Với Cobb–Douglas ($n=1$): $KQ_K+LQ_L=Q$ (nếu trả công theo sản phẩm biên thì chia vừa hết sản lượng).
6. Từ Ví dụ 2: $z_r^2+z_\theta^2/r^2=(f_x\cos\theta+f_y\sin\theta)^2+(-f_x\sin\theta+f_y\cos\theta)^2=f_x^2+f_y^2$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Cho $F(x,y)=(u(x,y), v(x,y))$ là hàm từ $\mathbb{R}^2 \to \mathbb{R}^2$ và $G$ là hàm ngược của $F$. Từ Định lý 2 ($J_{G\circ F} = I$), giải thích vì sao ma trận Jacobi của hàm ngược chính là **ma trận nghịch đảo** $(J_F)^{-1}$, và điều gì xảy ra nếu $\det J_F = 0$?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Vì $G(F(x,y))=(x,y)$, lấy Jacobi hai vế được $J_G(F(a))\,J_F(a)=I_2 \implies J_G=(J_F)^{-1}$. Nếu $\det J_F = 0$, ánh xạ làm suy biến diện tích về $0$ (mất thông tin theo một phương), nên không thể đảo ngược cục bộ.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy vẽ sơ đồ cây phụ thuộc cho hàm hợp $w = f(u, v)$ với $u = g(x, y)$, $v = h(y, z)$, rồi viết công thức tính $\dfrac{\partial w}{\partial y}$ bằng cách cộng tích các đạo hàm theo mọi đường đi từ $y$ đến $w$.
{: start="8"}

**Bổ sung (phong cách Demidovich).**

9. Cho $z = \ln(u^2 + v^2)$ với $u = e^x\cos y$ và $v = e^x\sin y$. Tính $\dfrac{\partial z}{\partial x}$ và $\dfrac{\partial z}{\partial y}$ bằng quy tắc chuỗi.
10. Tính đạo hàm toàn phần $\dfrac{dw}{dt}$ của $w = x^2 y - y^2 z + z^2 x$ dọc theo đường cong $x = t$, $y = t^2$, $z = t^3$ tại $t = 1$.
11. Cho $u(x, y) = f(x^2 - y^2,\, y^2 - x^2)$ với $f$ khả vi. Chứng minh $y\,\dfrac{\partial u}{\partial x} + x\,\dfrac{\partial u}{\partial y} = 0$.
12. Dùng quy tắc chuỗi trong phép đổi biến tọa độ cực $x = r\cos\theta$, $y = r\sin\theta$ để biểu diễn toán tử Laplace $\dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2}$ theo $r$ và $\theta$.
13. Tính ma trận Jacobi $J_F(r, \theta)$ và định thức $\det J_F$ của phép biến đổi $F(r, \theta) = (r\cos\theta,\, r\sin\theta)$.
14. Cho $F(x, y) = (x^2 - y^2,\, 2xy)$ và $G(u, v) = (e^u\cos v,\, e^u\sin v)$. Tính ma trận Jacobi của hàm hợp $H = G \circ F$ tại $(1, 0)$ bằng quy tắc nhân ma trận Jacobi.
{: start="9"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

9. $z_x = \frac{2u}{u^2+v^2}(e^x\cos y) + \frac{2v}{u^2+v^2}(e^x\sin y) = 2$; $z_y = \frac{2u(-v) + 2v(u)}{u^2+v^2} = 0$.
10. Tại $t = 1$: $(x, y, z) = (1, 1, 1)$, $(x', y', z') = (1, 2, 3)$, và $\nabla w(1, 1, 1) = (3, -1, 1) \implies \frac{dw}{dt}\big\vert_{t=1} = 3(1) + (-1)(2) + 1(3) = 4$.
11. $u_x = 2x(f_1 - f_2)$, $u_y = -2y(f_1 - f_2) \implies y u_x + x u_y = 0$.
12. $u_x = u_r\cos\theta - \frac{\sin\theta}{r}u_\theta$, $u_y = u_r\sin\theta + \frac{\cos\theta}{r}u_\theta \implies u_{xx} + u_{yy} = u_{rr} + \frac{1}{r}u_r + \frac{1}{r^2}u_{\theta\theta}$.
13. $J_F = \begin{pmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{pmatrix}$, $\det J_F = r$.
14. $F(1, 0) = (1, 0)$, $J_F(1, 0) = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix}$, $J_G(1, 0) = \begin{pmatrix} e & 0 \\ 0 & e \end{pmatrix} \implies J_H(1, 0) = \begin{pmatrix} 2e & 0 \\ 0 & 2e \end{pmatrix}$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy tắc chuỗi:** $\dfrac{dz}{dt}=f_xx'+f_yy'$; chứng minh trực tiếp từ định nghĩa khả vi.
- **Nhiều biến trung gian:** cộng tích các đạo hàm dọc theo mọi nhánh nối từ biến gốc đến đầu ra.
- **Ma trận Jacobi:** xấp xỉ tuyến tính tốt nhất của $F:\mathbb{R}^n\to\mathbb{R}^m$; quy tắc chuỗi là phép nhân ma trận $J_{F\circ G}=J_F\,J_G$.
- **Tọa độ cực:** Jacobian bằng $r$; ứng dụng vào hạch toán tăng trưởng kinh tế.
</div>
