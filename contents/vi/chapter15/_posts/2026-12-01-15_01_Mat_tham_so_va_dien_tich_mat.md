---
layout: post
title: "Mặt tham số và diện tích mặt"
chapter: '15'
order: 1
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "Tham số hoá mặt cầu, mặt trụ, đồ thị và mặt xuyến; vectơ pháp tuyến r_u × r_v và công thức diện tích mặt; định lý của Archimedes về đới cầu và phép chiếu bảo toàn diện tích."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tham số hoá mặt cầu, mặt trụ, mặt nón, đồ thị $z=g(x,y)$ và mặt xuyến;
- tính vectơ pháp tuyến $r_u\times r_v$ và mặt phẳng tiếp xúc;
- tính diện tích mặt bằng $\iint\lVert r_u\times r_v\rVert\,du\,dv$.

</div>

## Vì sao cần bài này

Chương 14 tích phân dọc đường cong (một tham số). Để tính thông lượng chất lỏng qua một tấm lưới, điện tích trên một vỏ cầu hay lượng nhiệt thoát qua thành nồi, ta cần tích phân trên **mặt** (hai tham số). Bước đầu tiên là mô tả mặt và đo diện tích của nó.

## Mặt tham số

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **mặt tham số** là ảnh của hàm $r(u,v)=(x(u,v),y(u,v),z(u,v))$ với $(u,v)$ thuộc miền $D\subset\mathbb R^2$. Các vectơ $r_u=\partial r/\partial u$ và $r_v=\partial r/\partial v$ tiếp xúc với mặt; nếu $r_u\times r_v\ne0$, mặt **trơn** tại đó và $r_u\times r_v$ là một **vectơ pháp tuyến**.
</div>

- Mặt cầu bán kính $R$: $r(\varphi,\theta)=(R\sin\varphi\cos\theta,\,R\sin\varphi\sin\theta,\,R\cos\varphi)$, $0\le\varphi\le\pi$, $0\le\theta\le2\pi$.
- Mặt trụ: $r(\theta,z)=(R\cos\theta,R\sin\theta,z)$.
- Đồ thị $z=g(x,y)$: $r(x,y)=(x,y,g(x,y))$.
- Mặt xuyến: $r(u,v)=\big((a+b\cos v)\cos u,\,(a+b\cos v)\sin u,\,b\sin v\big)$, $0<b<a$.

## Diện tích mặt

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Diện tích của mặt trơn $S$ tham số hoá một-một bởi $r:D\to\mathbb R^3$ là

$$A(S)=\iint_D\lVert r_u\times r_v\rVert\,du\,dv.$$

Với đồ thị $z=g(x,y)$: $A(S)=\iint_D\sqrt{1+g_x^2+g_y^2}\,dA$.
</div>

<div class="textbook-proof" markdown="1">
**Lý do.** Như bài 13_03, ô nhỏ $[u,u+\Delta u]\times[v,v+\Delta v]$ có ảnh gần với hình bình hành cạnh $r_u\Delta u$ và $r_v\Delta v$, diện tích $\lVert r_u\times r_v\rVert\Delta u\Delta v$. Cộng lại và cho lưới mịn dần được tích phân (đây là định nghĩa diện tích mặt; người ta chứng minh nó không phụ thuộc cách tham số hoá, nhờ công thức đổi biến). Với đồ thị, $r_x=(1,0,g_x)$, $r_y=(0,1,g_y)$, nên $r_x\times r_y=(-g_x,-g_y,1)$ có độ dài $\sqrt{1+g_x^2+g_y^2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mặt cầu).** $r_\varphi=(R\cos\varphi\cos\theta,R\cos\varphi\sin\theta,-R\sin\varphi)$, $r_\theta=(-R\sin\varphi\sin\theta,R\sin\varphi\cos\theta,0)$. Tính ra $r_\varphi\times r_\theta=R\sin\varphi\cdot r$, độ dài $R^2\sin\varphi$. Vậy

$$A=\int_0^{2\pi}\int_0^\pi R^2\sin\varphi\,d\varphi\,d\theta=4\pi R^2.$$

Pháp tuyến cùng phương với $r$: hướng ra ngoài tâm, như hình học dự đoán.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Paraboloid).** Phần $z=x^2+y^2$ với $z\le1$: $\sqrt{1+4x^2+4y^2}$ trên hình tròn đơn vị, trong toạ độ cực

$$A=\int_0^{2\pi}\int_0^1\sqrt{1+4r^2}\,r\,dr\,d\theta=\frac\pi6\big(5\sqrt5-1\big)\approx5.33.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Mặt xuyến).** Tính được $\lVert r_u\times r_v\rVert=b(a+b\cos v)$, nên $A=\int_0^{2\pi}\int_0^{2\pi}b(a+b\cos v)\,du\,dv=4\pi^2ab$: bằng chu vi đường tròn nhỏ $2\pi b$ nhân quãng đường tâm của nó đi được $2\pi a$ (định lý Pappus).
</div>

## Ứng dụng: định lý của Archimedes và bản đồ

Phần mặt cầu bán kính $R$ nằm giữa hai mặt phẳng song song cách nhau $h$ (một **đới cầu**, ứng với $\varphi_1\le\varphi\le\varphi_2$) có diện tích

$$\int_0^{2\pi}\int_{\varphi_1}^{\varphi_2}R^2\sin\varphi\,d\varphi\,d\theta=2\pi R^2(\cos\varphi_1-\cos\varphi_2)=2\pi Rh,$$

chỉ phụ thuộc $h$, không phụ thuộc vị trí đới. Đó cũng là diện tích phần mặt trụ bao quanh cùng chiều cao. Archimedes tự hào nhất về kết quả này. Hệ quả: phép chiếu ngang từ mặt cầu lên mặt trụ tiếp xúc (phép chiếu trụ diện tích bằng nhau của Lambert) bảo toàn diện tích, dù làm méo hình dạng gần hai cực.

## Bài tập

**Cơ bản.**

1. Diện tích phần mặt phẳng $z=2x+y$ nằm trên hình vuông $[0,1]^2$.
2. Diện tích mặt trụ bán kính $R$, cao $h$ (không kể hai đáy).

<details markdown="1">
<summary>Đáp án</summary>

1. $\sqrt{1+4+1}=\sqrt6$.
2. $\lVert r_\theta\times r_z\rVert=R$: $2\pi Rh$.

</details>

**Trung bình.**

3. Diện tích phần mặt cầu bán kính 2 nằm trên mặt phẳng $z=1$.
4. Diện tích mặt nón $z=\sqrt{x^2+y^2}$, $0\le z\le1$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Đới cầu có $h=1$: $2\pi\cdot2\cdot1=4\pi$.
4. $\sqrt{1+g_x^2+g_y^2}=\sqrt2$ trên hình tròn đơn vị: $\sqrt2\pi$.
{: start="3"}

</details>

**Nâng cao.**

5. Với $E=r_u\cdot r_u$, $F=r_u\cdot r_v$, $G=r_v\cdot r_v$, chứng minh $\lVert r_u\times r_v\rVert^2=EG-F^2$.
6. Chứng minh mặt phẳng tiếp xúc của mặt tham số tại $r(u_0,v_0)$ có phương trình $(X-r(u_0,v_0))\cdot(r_u\times r_v)=0$, và kiểm tra với ví dụ 1.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Đồng nhất thức Lagrange: $\lVert a\times b\rVert^2=\lVert a\rVert^2\lVert b\rVert^2-(a\cdot b)^2$ (bài 09_01: $\lVert a\times b\rVert=\lVert a\rVert\lVert b\rVert\sin\theta$).
6. Các đường cong $u\mapsto r(u,v_0)$ và $v\mapsto r(u_0,v)$ có tiếp tuyến $r_u$, $r_v$, nằm trong mặt phẳng tiếp xúc, nên pháp tuyến là tích có hướng. Với mặt cầu, mặt phẳng tiếp xúc vuông góc bán kính.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tính diện tích phần mặt yên ngựa $z=xy$ nằm trong hình trụ $x^2+y^2\le1$.
8. Tính diện tích mặt xuyến (torus) tham số hoá bởi $r(u,v)=\big((R+r\cos v)\cos u,\ (R+r\cos v)\sin u,\ r\sin v\big)$ với $0<r<R$ và $0\le u,v\le2\pi$.
9. Tính diện tích một vòng mặt đinh ốc (helicoid) $r(u,v)=(u\cos v,\ u\sin v,\ v)$ với $0\le u\le1$, $0\le v\le2\pi$.
10. Tính diện tích phần mặt trụ $x^2+y^2=R^2$ nằm bên trong mặt trụ $x^2+z^2=R^2$.
11. (Cửa sổ Viviani.) Tính diện tích phần mặt cầu $x^2+y^2+z^2=a^2$ ($a>0$) nằm bên trong mặt trụ $x^2+y^2=ax$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $dS=\sqrt{1+x^2+y^2}\,dA$: $\int_0^{2\pi}\int_0^1\sqrt{1+\rho^2}\,\rho\,d\rho\,d\theta=\dfrac{2\pi(2\sqrt2-1)}{3}$.
8. $\lVert r_u\times r_v\rVert=r(R+r\cos v)$: $\int_0^{2\pi}\int_0^{2\pi}r(R+r\cos v)\,dv\,du=4\pi^2 Rr$.
9. $r_u=(\cos v,\sin v,0)$, $r_v=(-u\sin v,u\cos v,1)$, $\lVert r_u\times r_v\rVert=\sqrt{1+u^2}$: $2\pi\int_0^1\sqrt{1+u^2}\,du=\pi\big(\sqrt2+\ln(1+\sqrt2)\big)$.
10. Tham số trên trụ $x=R\cos\theta$, $y=R\sin\theta$ với $\lvert z\rvert\le R\lvert\sin\theta\rvert$ (hai nửa $\theta\in[-\pi/2,\pi/2]$ và $[\pi/2,3\pi/2]$ đối xứng): $S=4R^2\int_{-\pi/2}^{\pi/2}\cos\theta\,d\theta=8R^2$.
11. Hai chỏm đối xứng $z>0$ và $z<0$ trên hình tròn $r\le a\cos\theta$ ($\theta\in[-\pi/2,\pi/2]$): $S=2\int_{-\pi/2}^{\pi/2}\int_0^{a\cos\theta}\dfrac{a}{\sqrt{a^2-r^2}}\,r\,dr\,d\theta=4a^2\int_0^{\pi/2}(1-\sin\theta)\,d\theta=2(\pi-2)a^2$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mặt tham số $r(u,v)$; $r_u$, $r_v$ tiếp xúc, $r_u\times r_v$ pháp tuyến.
- Diện tích $\iint\lVert r_u\times r_v\rVert\,du\,dv$; với đồ thị là $\iint\sqrt{1+g_x^2+g_y^2}\,dA$.
- Mặt cầu: $dS=R^2\sin\varphi\,d\varphi\,d\theta$, diện tích $4\pi R^2$.
- Đới cầu cao $h$ có diện tích $2\pi Rh$ (Archimedes).
</div>
