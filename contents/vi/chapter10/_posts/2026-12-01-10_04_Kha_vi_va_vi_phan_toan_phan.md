---
layout: post
title: "Khả vi và vi phân toàn phần"
chapter: '10'
order: 4
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Định nghĩa khả vi của hàm hai biến; khả vi mạnh hơn có đạo hàm riêng; đạo hàm riêng liên tục kéo theo khả vi; vi phân toàn phần, xấp xỉ tuyến tính và lan truyền sai số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu định nghĩa khả vi của hàm hai biến;
- giải thích vì sao có đạo hàm riêng chưa đủ để khả vi;
- dùng điều kiện đủ: đạo hàm riêng liên tục thì khả vi;
- dùng vi phân toàn phần $df=f_x\,dx+f_y\,dy$ để xấp xỉ và ước lượng sai số đo.

</div>

## Vì sao cần bài này

Ở bài 10_03, hàm $\tfrac{xy}{x^2+y^2}$ có cả hai đạo hàm riêng tại gốc mà vẫn gián đoạn. Đạo hàm riêng chỉ nhìn theo hai hướng trục, nên không đủ để nói mặt "trơn" tại điểm đó. Khái niệm đúng là **khả vi**: mặt được xấp xỉ tốt bởi mặt phẳng tiếp xúc theo **mọi** hướng. Đây là điều kiện cần cho quy tắc dây chuyền và gradient ở chương 11.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** $f$ **khả vi** tại $(a,b)$ nếu có các số $A$, $B$ sao cho

$$f(a+h,b+k)=f(a,b)+Ah+Bk+\varepsilon(h,k)\sqrt{h^2+k^2},\qquad\varepsilon(h,k)\to0\text{ khi }(h,k)\to(0,0).$$

Biểu thức tuyến tính $df=A\,dx+B\,dy$ (với $dx=h$, $dy=k$) gọi là **vi phân toàn phần**.
</div>

Nói cách khác, sai số của xấp xỉ tuyến tính nhỏ hơn hẳn khoảng cách $\sqrt{h^2+k^2}$, giống $f(a+h)=f(a)+f\'(a)h+o(h)$ của hàm một biến (bài 02_04).

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f$ khả vi tại $(a,b)$ thì $f$ liên tục tại đó, các đạo hàm riêng tồn tại, và $A=f_x(a,b)$, $B=f_y(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho $(h,k)\to(0,0)$ trong định nghĩa: vế phải dần về $f(a,b)$, nên $f$ liên tục. Lấy $k=0$: $\tfrac{f(a+h,b)-f(a,b)}h=A+\varepsilon(h,0)\tfrac{\vert h\vert }h\to A$, nên $f_x(a,b)=A$. Tương tự $f_y(a,b)=B$.
</div>

Hệ quả: hàm $\tfrac{xy}{x^2+y^2}$ ($f(0,0)=0$) không khả vi tại gốc vì nó không liên tục ở đó.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Điều kiện đủ).** Nếu $f_x$, $f_y$ tồn tại gần $(a,b)$ và liên tục tại $(a,b)$, thì $f$ khả vi tại $(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết hiệu thành hai bước, mỗi bước chỉ đổi một biến:

$$f(a+h,b+k)-f(a,b)=\big[f(a+h,b+k)-f(a,b+k)\big]+\big[f(a,b+k)-f(a,b)\big].$$

Theo định lý Lagrange cho từng hàm một biến, có $\theta_1,\theta_2\in(0,1)$ với vế phải bằng $f_x(a+\theta_1h,b+k)\,h+f_y(a,b+\theta_2k)\,k$. Do đó sai số so với $f_xh+f_yk$ (tính tại $(a,b)$) là

$$\big[f_x(a+\theta_1h,b+k)-f_x(a,b)\big]h+\big[f_y(a,b+\theta_2k)-f_y(a,b)\big]k .$$

Chia cho $\sqrt{h^2+k^2}$, dùng $\vert h\vert ,\vert k\vert \le\sqrt{h^2+k^2}$, và tính liên tục của $f_x$, $f_y$ tại $(a,b)$: thương dần về 0.
</div>

Vì vậy mọi hàm sơ cấp (đa thức, $e^{xy}$, $\sin(x+y^2)$, …) khả vi tại mọi điểm trong miền mà các đạo hàm riêng của nó liên tục.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Có đạo hàm riêng, liên tục, vẫn không khả vi).** $f(x,y)=\sqrt{\vert xy\vert }$. Trên hai trục $f=0$, nên $f_x(0,0)=f_y(0,0)=0$; $f$ liên tục. Nếu khả vi, xấp xỉ tuyến tính tại gốc phải là $0$. Nhưng dọc $y=x$: $f=\vert x\vert $, còn khoảng cách đến gốc là $\sqrt2\vert x\vert $, tỉ số $\tfrac1{\sqrt2}$ không dần về 0. Vậy $f$ không khả vi tại gốc: đồ thị có "nếp gấp" dọc các đường chéo.
</div>

## Xấp xỉ tuyến tính

$$f(a+\Delta x,b+\Delta y)\approx f(a,b)+f_x(a,b)\,\Delta x+f_y(a,b)\,\Delta y .$$

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $\sqrt{3.02^2+3.97^2}$. Với $f=\sqrt{x^2+y^2}$ tại $(3,4)$: $f=5$, $f_x=\tfrac35$, $f_y=\tfrac45$. Xấp xỉ $5+\tfrac35(0.02)+\tfrac45(-0.03)=4.988$; giá trị thật $4.98812$.
</div>

## Lan truyền sai số

Nếu $x$, $y$ đo với sai số $\vert \Delta x\vert $, $\vert \Delta y\vert $, sai số của $f$ khoảng $\vert f_x\vert \vert \Delta x\vert +\vert f_y\vert \vert \Delta y\vert $. Với dạng tích lũy thừa $f=Cx^my^n$, lấy logarit rồi vi phân: $\dfrac{df}f=m\dfrac{dx}x+n\dfrac{dy}y$, nên **sai số tương đối cộng lại, nhân với số mũ**.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Thể tích hình trụ $V=\pi r^2h$ với $r$ sai $1\%$, $h$ sai $1\%$: $\left\lvert\tfrac{dV}V\right\rvert\le2(1\%)+1\%=3\%$. Bán kính "đáng" đo kỹ gấp đôi chiều cao.
</div>

## Ứng dụng

**Vật lý: đo gia tốc trọng trường bằng con lắc.** $g=\dfrac{4\pi^2L}{T^2}$. Đo $L=1.000$ m (sai $0.5\%$) và $T=2.007$ s (sai $0.5\%$) cho $g\approx9.80$ m/s². Sai số tương đối $\tfrac{dL}L+2\tfrac{dT}T\le0.5\%+1\%=1.5\%$, tức khoảng $\pm0.15$ m/s². Muốn chính xác hơn, ưu tiên đo chu kỳ (ví dụ đo thời gian 20 dao động rồi chia).

**Học máy: vì sao gradient descent giảm mất mát.** Theo định nghĩa khả vi, với bước nhỏ $\Delta w$: $L(w+\Delta w)\approx L(w)+L_{w_1}\Delta w_1+L_{w_2}\Delta w_2$. Chọn $\Delta w_i=-\eta L_{w_i}$ được $\Delta L\approx-\eta\left(L_{w_1}^2+L_{w_2}^2\right)\le0$. Khả vi là điều cho phép lập luận này; với hàm có "nếp gấp" như ví dụ 1 (hay ReLU tại 0), các thư viện dùng đạo hàm một phía hoặc dưới vi phân.

## Bài tập

**Cơ bản.**

1. Tìm vi phân toàn phần của $f=x^2y^3$ và $f=e^x\cos y$.
2. Dùng xấp xỉ tuyến tính tính gần đúng $1.98^2\cdot1.01^3$.

<details markdown="1">
<summary>Đáp án</summary>

1. $2xy^3dx+3x^2y^2dy$; $e^x\cos y\,dx-e^x\sin y\,dy$.
2. Tại $(2,1)$: $f=4$, $df=4(-0.02)+12(0.01)=0.04$, nên $\approx4.04$; giá trị thật $4.0392$.

</details>

**Trung bình.**

3. Hình chữ nhật có các cạnh đo được $30$ cm và $40$ cm, mỗi cạnh sai tối đa $0.1$ cm. Ước lượng sai số của diện tích và của đường chéo.
4. Chứng minh trực tiếp từ định nghĩa rằng $f=x^2+y^2$ khả vi tại mọi điểm.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $dA=40(0.1)+30(0.1)=7$ cm². Đường chéo $d=50$: $dd=\tfrac{30(0.1)+40(0.1)}{50}=0.14$ cm.
4. $f(a+h,b+k)-f(a,b)-2ah-2bk=h^2+k^2$, và $\tfrac{h^2+k^2}{\sqrt{h^2+k^2}}=\sqrt{h^2+k^2}\to0$.
{: start="3"}

</details>

**Nâng cao.**

5. Cho $f(x,y)=\dfrac{x^2y}{x^2+y^2}$, $f(0,0)=0$. Chứng minh $f$ liên tục, có đạo hàm riêng tại gốc, nhưng không khả vi tại gốc.
6. Điện trở tương đương của hai điện trở song song là $R=\dfrac{R_1R_2}{R_1+R_2}$. Với $R_1=100\ \Omega$, $R_2=400\ \Omega$, mỗi cái sai $1\%$, ước lượng sai số của $R$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Liên tục: $\vert f\vert \le\vert y\vert $. $f_x(0,0)=f_y(0,0)=0$ (trên hai trục $f=0$). Dọc $y=x$: $f=\tfrac x2$, nhưng xấp xỉ tuyến tính là 0, tỉ số với $\sqrt2\vert x\vert $ là $\tfrac1{2\sqrt2}\not\to0$.
6. $R=80$. $R_{R_1}=\tfrac{R_2^2}{(R_1+R_2)^2}=0.64$, $R_{R_2}=\tfrac{R_1^2}{(R_1+R_2)^2}=0.04$. $dR\le0.64(1)+0.04(4)=0.8\ \Omega$, tức $1\%$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Tìm vi phân toàn phần $df$ của $f(x, y, z) = x\sin(yz) + \ln(x^2 + y^2)$.
8. Dùng vi phân toàn phần tính gần đúng $\sqrt{(3.02)^2 + (3.97)^2}$.
9. Dùng vi phân toàn phần tính gần đúng $\arctan\dfrac{1.02}{0.99}$.
10. Thể tích hình trụ $V = \pi r^2 h$ được tính từ bán kính $r = 10$ cm (sai số tối đa $0.05$ cm) và chiều cao $h = 20$ cm (sai số tối đa $0.1$ cm). Ước lượng sai số tương đối và sai số tuyệt đối tối đa của $V$.
11. Xét tính khả vi tại $(0, 0)$ của hàm $f(x, y) = \sqrt[3]{x^3 + y^3}$.
12. Chứng minh hàm $f(x, y) = (x^2 + y^2)\sin\dfrac{1}{\sqrt{x^2 + y^2}}$ ($f(0, 0) = 0$) khả vi tại $(0, 0)$, mặc dù các đạo hàm riêng $f_x, f_y$ không liên tục tại $(0, 0)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $df = \left(\sin(yz) + \frac{2x}{x^2+y^2}\right)dx + \left(xz\cos(yz) + \frac{2y}{x^2+y^2}\right)dy + xy\cos(yz)\,dz$.
8. Xét $f(x, y) = \sqrt{x^2 + y^2}$ tại $(3, 4)$ với $dx = 0.02$, $dy = -0.03$: $f(3, 4) = 5$, $df = \frac{3(0.02) + 4(-0.03)}{5} = -0.012 \implies \approx 4.988$.
9. Xét $f(x, y) = \arctan\frac{x}{y}$ tại $(1, 1)$ với $dx = 0.02$, $dy = -0.01$: $f_x(1,1) = \frac{1}{2}$, $f_y(1,1) = -\frac{1}{2} \implies df = 0.015$, nên $\approx \frac{\pi}{4} + 0.015 \approx 0.8004$.
10. $\left\lvert\frac{dV}{V}\right\rvert \le 2\frac{0.05}{10} + \frac{0.1}{20} = 1.5\%$; với $V = 2000\pi$, $\lvert dV\rvert \le 30\pi \approx 94.25\text{ cm}^3$.
11. $f_x(0,0) = f_y(0,0) = 1$. Dọc theo $k = h > 0$: $\frac{f(h,h) - h - h}{\sqrt{2}h} = \frac{\sqrt[3]{2} - 2}{\sqrt{2}} \not\to 0$. Vậy $f$ không khả vi tại $(0, 0)$.
12. $f_x(0,0) = f_y(0,0) = 0$, và $\frac{\lvert f(h,k)\rvert}{\sqrt{h^2+k^2}} = \sqrt{h^2+k^2}\left\lvert\sin\frac{1}{\sqrt{h^2+k^2}}\right\rvert \le \sqrt{h^2+k^2} \to 0 \implies$ khả vi tại $(0, 0)$. Tuy nhiên với $r = \sqrt{x^2+y^2} > 0$, $f_x = 2x\sin\frac{1}{r} - \frac{x}{r}\cos\frac{1}{r}$ không có giới hạn khi $(x, y) \to (0, 0)$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Định lý Euler về hàm thuần nhất

Trong Demidovich (Chương 6, §5), hàm $f(x, y)$ gọi là **thuần nhất bậc $k$** nếu $f(tx, ty) = t^k f(x, y)$ với mọi $t > 0$. Lấy đạo hàm hai vế theo $t$ tại $t = 1$ thu được **đồng nhất thức Euler**:
$$x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} = k\,f(x, y).$$

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Cho $u(x, y) = \arctan\dfrac{x + y}{x - y}$. Nhận thấy $u(tx, ty) = t^0 u(x, y)$ (thuần nhất bậc $k = 0$), nên theo định lý Euler:
$$x u_x + y u_y = 0 \cdot u = 0.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Khả vi: $f(a+h,b+k)=f(a,b)+f_xh+f_yk+o\left(\sqrt{h^2+k^2}\right)$.
- Khả vi kéo theo liên tục và có đạo hàm riêng; điều ngược lại sai (ví dụ $\sqrt{\vert xy\vert }$).
- Đạo hàm riêng liên tục thì khả vi; mọi hàm sơ cấp khả vi ở nơi đạo hàm riêng liên tục.
- $df=f_xdx+f_ydy$; với $f=Cx^my^n$, sai số tương đối là $m\tfrac{dx}x+n\tfrac{dy}y$.
</div>
