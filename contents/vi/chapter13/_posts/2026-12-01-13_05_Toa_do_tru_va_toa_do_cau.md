---
layout: post
title: "Toạ độ trụ và toạ độ cầu"
chapter: '13'
order: 5
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Phần tử thể tích trong toạ độ trụ và toạ độ cầu, chứng minh Jacobian ρ² sin φ; thể tích hình cầu, khối nón kem; mômen quán tính của bánh xe và quả cầu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- viết $dV=r\,dr\,d\theta\,dz$ (trụ) và $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$ (cầu), và chứng minh công thức thứ hai;
- chọn hệ toạ độ phù hợp với đối xứng của khối;
- tính mômen quán tính của các vật đối xứng.

</div>

## Vì sao cần bài này

Ống, bánh xe, quả cầu, hình nón: mô tả các khối này bằng $x,y,z$ cho cận rất rối, còn bằng toạ độ trụ hay toạ độ cầu (bài 09_04) thì cận là hằng số. Tích phân trở nên ngắn gọn, nếu ta nhớ thêm hệ số Jacobian.

## Toạ độ trụ

$x=r\cos\theta$, $y=r\sin\theta$, $z=z$. Jacobian bằng $r$ (toạ độ cực, thêm $z$ không đổi), nên

$$dV=r\,dr\,d\theta\,dz.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $\iiint_E(x^2+y^2)\,dV$ với $E$ là trụ $r\le1$, $0\le z\le2$: $\int_0^2\int_0^{2\pi}\int_0^1r^2\cdot r\,dr\,d\theta\,dz=2\cdot2\pi\cdot\tfrac14=\pi$.
</div>

## Toạ độ cầu

$x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$, với $\rho\ge0$, $0\le\varphi\le\pi$, $0\le\theta<2\pi$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $\dfrac{\partial(x,y,z)}{\partial(\rho,\varphi,\theta)}=\rho^2\sin\varphi$, nên $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ma trận Jacobi là

$$\begin{pmatrix}\sin\varphi\cos\theta&\rho\cos\varphi\cos\theta&-\rho\sin\varphi\sin\theta\\\sin\varphi\sin\theta&\rho\cos\varphi\sin\theta&\rho\sin\varphi\cos\theta\\\cos\varphi&-\rho\sin\varphi&0\end{pmatrix}.$$

Khai triển theo hàng cuối:

$$\cos\varphi\cdot\big(\rho^2\sin\varphi\cos\varphi\cos^2\theta+\rho^2\sin\varphi\cos\varphi\sin^2\theta\big)+\rho\sin\varphi\cdot\big(\rho\sin^2\varphi\cos^2\theta+\rho\sin^2\varphi\sin^2\theta\big)$$

$$=\rho^2\sin\varphi\cos^2\varphi+\rho^2\sin^3\varphi=\rho^2\sin\varphi.$$

Vì $\sin\varphi\ge0$ trên $[0,\pi]$, $\lvert J\rvert=\rho^2\sin\varphi$. Về hình học: ô nhỏ có ba cạnh $d\rho$, $\rho\,d\varphi$ và $\rho\sin\varphi\,d\theta$ (bán kính vĩ tuyến là $\rho\sin\varphi$), vuông góc từng đôi.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Thể tích hình cầu: $\int_0^{2\pi}\int_0^\pi\int_0^R\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta=2\pi\cdot2\cdot\tfrac{R^3}3=\tfrac43\pi R^3$, gọn hơn nhiều so với bài 13_03.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Nón kem).** Khối nằm trên nón $z=\sqrt{x^2+y^2}$ (tức $\varphi\le\pi/4$) và trong cầu $\rho\le1$:

$$V=\int_0^{2\pi}\int_0^{\pi/4}\int_0^1\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta=2\pi\Big(1-\frac{\sqrt2}2\Big)\frac13=\frac{\pi(2-\sqrt2)}3\approx0.613.$$

</div>

## Ứng dụng: mômen quán tính (vật lý)

Mômen quán tính quanh trục $z$ là $I_z=\iiint_E(x^2+y^2)\,\rho_m\,dV$, đo độ "khó quay" của vật.

- **Bánh xe** (trụ đặc bán kính $R$, cao $h$, khối lượng $M$, mật độ đều $\tfrac M{\pi R^2h}$): $I_z=\tfrac M{\pi R^2h}\cdot2\pi h\int_0^Rr^3\,dr=\tfrac12MR^2$.
- **Quả cầu đặc** bán kính $R$, khối lượng $M$: $x^2+y^2=\rho^2\sin^2\varphi$, nên $\iiint(x^2+y^2)\,dV=\int_0^R\rho^4d\rho\int_0^\pi\sin^3\varphi\,d\varphi\int_0^{2\pi}d\theta=\tfrac{R^5}5\cdot\tfrac43\cdot2\pi$. Nhân với mật độ $\tfrac{3M}{4\pi R^3}$: $I_z=\tfrac25MR^2$.

Quả cầu có $I$ nhỏ hơn bánh xe cùng khối lượng và bán kính, nên lăn xuống dốc nhanh hơn.

## Bài tập

**Cơ bản.**

1. Thể tích trụ $r\le2$, $0\le z\le3$ bằng toạ độ trụ.
2. $\iiint_{\rho\le1}(x^2+y^2+z^2)\,dV$.

<details markdown="1">
<summary>Đáp án</summary>

1. $3\cdot2\pi\cdot2=12\pi$.
2. $\int\rho^4\sin\varphi=\tfrac15\cdot2\cdot2\pi=\tfrac{4\pi}5$.

</details>

**Trung bình.**

3. Khối lượng quả cầu bán kính 1 với mật độ bằng khoảng cách tới tâm.
4. Thể tích phần hình cầu $x^2+y^2+z^2\le4$ nằm ngoài trụ $x^2+y^2\le1$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\int_0^1\rho^3d\rho\cdot2\cdot2\pi=\pi$.
4. Phần trong trụ: $2\pi\int_0^12\sqrt{4-r^2}\,r\,dr=\tfrac{4\pi(8-3\sqrt3)}3$. Lấy $\tfrac{32\pi}3$ trừ đi: $4\sqrt3\pi\approx21.77$.
{: start="3"}

</details>

**Nâng cao.**

5. Tính $\iiint_{\rho\le R}\dfrac{dV}{\sqrt{x^2+y^2+z^2}}$. Vì sao tích phân hội tụ dù hàm không bị chặn tại tâm?
6. Chứng minh mômen quán tính của vỏ cầu mỏng bán kính $R$, khối lượng $M$ là $\tfrac23MR^2$ (lấy đạo hàm theo $R$ của $\iiint_{\rho\le R}(x^2+y^2)\,dV$).
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\int_0^R\rho\,d\rho\cdot4\pi=2\pi R^2$. Hệ số $\rho^2$ trong $dV$ triệt tiêu điểm kỳ dị $1/\rho$.
6. $\tfrac{d}{dR}\tfrac{8\pi R^5}{15}=\tfrac{8\pi R^4}3$ là tích phân trên vỏ dày $dR$; khối lượng vỏ là $4\pi R^2\,dR\cdot$ mật độ. Chia ra: $I=\tfrac{8\pi R^4/3}{4\pi R^2}M=\tfrac23MR^2$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Dùng toạ độ trụ tính thể tích khối giới hạn dưới bởi paraboloid $z=x^2+y^2$ và trên bởi $z=2-x^2-y^2$.
8. Dùng toạ độ trụ tính $\iiint_E z\sqrt{x^2+y^2}\,dV$ với $E$ là hình trụ $x^2+y^2\le4$, $0\le z\le3$.
9. Dùng toạ độ cầu tính $\iiint_{\rho\le R}e^{-(x^2+y^2+z^2)^{3/2}}\,dV$.
10. Tính thể tích khối giới hạn dưới bởi mặt nón $z=\sqrt{x^2+y^2}$ và trên bởi mặt cầu $x^2+y^2+z^2=2z$.
11. Dùng toạ độ cầu tính thể tích phần hình cầu $x^2+y^2+z^2\le4$ nằm phía trên mặt nón $z=\sqrt{3(x^2+y^2)}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Giao tuyến tại $r=1$: $\int_0^{2\pi}\int_0^1(2-2r^2)r\,dr\,d\theta=\pi$.
8. $\int_0^{2\pi}\int_0^2\int_0^3 zr^2\,dz\,dr\,d\theta=2\pi\cdot\tfrac83\cdot\tfrac92=24\pi$.
9. $4\pi\int_0^R e^{-\rho^3}\rho^2\,d\rho=\dfrac{4\pi}{3}\big(1-e^{-R^3}\big)$.
10. Mặt cầu là $\rho=2\cos\varphi$, mặt nón là $\varphi=\pi/4$: $V=2\pi\int_0^{\pi/4}\int_0^{2\cos\varphi}\rho^2\sin\varphi\,d\rho\,d\varphi=\dfrac{16\pi}{3}\int_0^{\pi/4}\cos^3\varphi\sin\varphi\,d\varphi=\pi$.
11. Mặt nón ứng với $\varphi=\pi/6$: $V=2\pi\int_0^{\pi/6}\int_0^2\rho^2\sin\varphi\,d\rho\,d\varphi=\dfrac{16\pi}{3}\big(1-\tfrac{\sqrt3}{2}\big)=\dfrac{8\pi(2-\sqrt3)}{3}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Toạ độ trụ: $dV=r\,dr\,d\theta\,dz$, hợp với trụ, ống, khối tròn xoay.
- Toạ độ cầu: $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$, hợp với cầu và nón.
- Chọn hệ toạ độ để cận là hằng số.
- Mômen quán tính: bánh xe $\tfrac12MR^2$, quả cầu đặc $\tfrac25MR^2$.
</div>
