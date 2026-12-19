---
layout: post
title: "Tọa độ trụ và tọa độ cầu"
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

- giải thích trực giác hình học của phần tử thể tích $dV=r\,dr\,d\theta\,dz$ (trụ) và $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$ (cầu);
- chứng minh định thức Jacobian $\rho^2\sin\varphi$ của tọa độ cầu;
- chọn hệ tọa độ (Descartes, trụ, hay cầu) tùy theo đối xứng của khối;
- tính mômen quán tính và giải thích vì sao quả cầu đặc lăn nhanh hơn bánh xe xuống dốc.

</div>

## 1. Bài toán mở đầu: Quả cầu đặc và bánh xe rỗng/đặc — cái nào lăn nhanh hơn?

Thả đồng thời một **bánh xe trụ đặc** và một **quả cầu đặc** có cùng khối lượng $M$ và cùng bán kính $R$ lăn không trượt từ đỉnh một mặt phẳng nghiêng xuống. Cái nào về đích trước?

Trong vật lý, mức độ cản trở chuyển động quay được đo bằng **mômen quán tính** quanh trục quay:

$$I_z = \iiint_E (x^2 + y^2)\,\rho_m\,dV.$$

Nhưng nếu tính $I_z$ trên quả cầu $x^2+y^2+z^2 \le R^2$ bằng tọa độ $(x, y, z)$, ta vấp phải các căn thức ba tầng cực kỳ nặng nề.

**Câu hỏi:** Làm thế nào đổi sang hệ tọa độ khớp tự nhiên với đối xứng của hình trụ và hình cầu để mọi cận đều thành hằng số, và hệ số thể tích $dV$ mới trông như thế nào?

## 2. Trực giác hình học của $dV$ trong Tọa độ trụ và Tọa độ cầu

![Hệ tọa độ cầu và phần tử thể tích dV = rho^2 sin phi drho dphi dtheta]({{ site.baseurl }}/img/chapter13/13_05_cylindrical_spherical_dv.svg)
*Trong tọa độ cầu $(\rho, \theta, \phi)$, phần tử thể tích là $dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta$.*

- **Tọa độ trụ** $(r, \theta, z)$: chỉ là tọa độ cực trên mặt phẳng $Oxy$ ghép thêm chiều cao $z$ giữ nguyên. Ô đáy có diện tích $r\,dr\,d\theta$, nhân chiều cao $dz$ cho ngay phần tử thể tích:
  $$dV = r\,dr\,d\theta\,dz.$$
- **Tọa độ cầu** $(\rho, \varphi, \theta)$: $x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$ ($\rho\ge 0$, $0\le\varphi\le\pi$, $0\le\theta<2\pi$).
  Một ô cầu nhỏ $(\Delta\rho, \Delta\varphi, \Delta\theta)$ có $3$ cạnh gần vuông góc từng đôi:
  1. Dọc theo bán kính: $d\rho$.
  2. Dọc theo kinh tuyến (thay đổi vĩ độ $\varphi$ trên đường tròn bán kính $\rho$): $\rho\,d\varphi$.
  3. Dọc theo vĩ tuyến (thay đổi kinh độ $\theta$ trên đường tròn ngang bán kính $\rho\sin\varphi$): $\rho\sin\varphi\,d\theta$.
  Nhân ba cạnh lại cho thể tích hình hộp cong nhỏ: $dV = \rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$.

### Video ngắn: Tọa độ trụ và tọa độ cầu

{% include reel.html src="calc-1305-cylindrical-spherical.mp4" caption="Trực giác hình học của nhân tử Jacobian r trong tọa độ trụ và ρ² sin φ trong tọa độ cầu khi biến đổi phần tử thể tích cong dV (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-1305-cyl-sph-decision.mp4" subtitle="calc-1305-cyl-sph-decision.vtt" caption="Quy tắc nhận diện nhanh 5 giây giữa tọa độ trụ và tọa độ cầu, nhân tử Jacobian và ví dụ cây kem nón–cầu (video có lời thuyết minh, khoảng 3 phút)." %}

## 3. Định lý Jacobian tọa độ cầu và Chứng minh

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phần tử thể tích tọa độ cầu).** Định thức Jacobi của phép đổi biến tọa độ cầu là $\dfrac{\partial(x,y,z)}{\partial(\rho,\varphi,\theta)}=\rho^2\sin\varphi$. Vì $\sin\varphi\ge 0$ trên $[0,\pi]$, ta có

$$dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Lập ma trận Jacobi $3\times 3$:

$$J = \begin{pmatrix}\sin\varphi\cos\theta&\rho\cos\varphi\cos\theta&-\rho\sin\varphi\sin\theta\\\sin\varphi\sin\theta&\rho\cos\varphi\sin\theta&\rho\sin\varphi\cos\theta\\\cos\varphi&-\rho\sin\varphi&0\end{pmatrix}.$$

Khai triển định thức theo hàng cuối (có một số $0$):

$$\begin{aligned}
\det J &= \cos\varphi\cdot\big(\rho^2\sin\varphi\cos\varphi\cos^2\theta+\rho^2\sin\varphi\cos\varphi\sin^2\theta\big) \\
&\quad +\rho\sin\varphi\cdot\big(\rho\sin^2\varphi\cos^2\theta+\rho\sin^2\varphi\sin^2\theta\big) \\
&= \rho^2\sin\varphi\cos^2\varphi+\rho^2\sin^3\varphi = \rho^2\sin\varphi.
\end{aligned}$$
</div>

## 4. Tính toán: Trụ, Cầu và Khối nón kem

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tọa độ trụ).** Tính $\iiint_E(x^2+y^2)\,dV$ với $E$ là hình trụ $r\le 1$, $0\le z\le 2$:

$$\int_0^2\int_0^{2\pi}\int_0^1 r^2\cdot r\,dr\,d\theta\,dz=2\cdot 2\pi\cdot\tfrac14=\pi.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Thể tích hình cầu).** Hình cầu bán kính $R$: $\int_0^{2\pi}\int_0^\pi\int_0^R \rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta=2\pi\cdot 2\cdot\tfrac{R^3}{3}=\tfrac43\pi R^3$ — ngắn gọn hơn nhiều so với cách tính ở bài 13_03.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Khối nón kem).** Tính thể tích khối nằm trên mặt nón $z=\sqrt{x^2+y^2}$ (tức $\varphi\le\pi/4$) và trong mặt cầu $\rho\le 1$:

$$V=\int_0^{2\pi}\int_0^{\pi/4}\int_0^1\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta=2\pi\Big(1-\frac{\sqrt 2}{2}\Big)\frac13=\frac{\pi(2-\sqrt 2)}{3}\approx 0.613.$$
</div>

## 5. Ứng dụng: Mômen quán tính (Giải bài toán mở đầu)

- **Bánh xe trụ đặc** (bán kính $R$, cao $h$, khối lượng $M$, mật độ đều $\tfrac{M}{\pi R^2 h}$):
  $$I_{\text{trụ}} = \frac{M}{\pi R^2 h}\cdot 2\pi h\int_0^R r^3\,dr = \frac{1}{2}MR^2 = 0.5\,MR^2.$$
- **Quả cầu đặc** (bán kính $R$, khối lượng $M$, mật độ $\tfrac{3M}{4\pi R^3}$): dùng $x^2+y^2=\rho^2\sin^2\varphi$,
  $$I_{\text{cầu}} = \frac{3M}{4\pi R^3}\int_0^R\rho^4\,d\rho\int_0^\pi\sin^3\varphi\,d\varphi\int_0^{2\pi}d\theta = \frac{3M}{4\pi R^3}\cdot\frac{R^5}{5}\cdot\frac{4}{3}\cdot 2\pi = \frac{2}{5}MR^2 = 0.4\,MR^2.$$

Vì $0.4\,MR^2 < 0.5\,MR^2$, quả cầu đặc tập trung nhiều khối lượng gần trục quay hơn bánh xe, nên có quán tính quay nhỏ hơn và **lăn xuống dốc nhanh hơn**.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính thể tích hình trụ $r\le 2$, $0\le z\le 3$ bằng tọa độ trụ.
2. Tính $\iiint_{\rho\le 1}(x^2+y^2+z^2)\,dV$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $3\cdot 2\pi\cdot 2=12\pi$.
2. $\int_0^1\rho^4\,d\rho\int_0^\pi\sin\varphi\,d\varphi\int_0^{2\pi}d\theta=\tfrac15\cdot 2\cdot 2\pi=\tfrac{4\pi}{5}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính khối lượng quả cầu bán kính $1$ có mật độ tại mỗi điểm bằng khoảng cách tới tâm.
4. Tính thể tích phần hình cầu $x^2+y^2+z^2\le 4$ nằm ngoài hình trụ $x^2+y^2\le 1$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\int_0^1\rho^3 d\rho\cdot 2\cdot 2\pi=\pi$.
4. Thể tích phần nằm trong trụ: $2\pi\int_0^1 2\sqrt{4-r^2}\,r\,dr=\tfrac{4\pi(8-3\sqrt 3)}{3}$. Lấy $\tfrac{32\pi}{3}$ trừ đi được $4\sqrt 3\pi\approx 21.77$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính $\iiint_{\rho\le R}\dfrac{dV}{\sqrt{x^2+y^2+z^2}}$. Giải thích vì sao tích phân suy rộng này hội tụ dù hàm dưới dấu tích phân tiến ra $\infty$ tại tâm.
6. Chứng minh mômen quán tính của vỏ cầu mỏng bán kính $R$, khối lượng $M$ bằng $\tfrac23 MR^2$ (gợi ý: lấy đạo hàm theo $R$ của $\iiint_{\rho\le R}(x^2+y^2)\,dV$).
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\int_0^R\rho\,d\rho\cdot 4\pi=2\pi R^2$. Hệ số $\rho^2$ trong $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$ triệt tiêu kỳ dị $1/\rho$.
6. $\tfrac{d}{dR}\tfrac{8\pi R^5}{15}=\tfrac{8\pi R^4}{3}$ là tích phân trên vỏ dày $dR$; khối lượng vỏ là $4\pi R^2 dR\cdot\text{mật độ}$. Chia ra: $I=\tfrac{8\pi R^4/3}{4\pi R^2}M=\tfrac23 MR^2$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Cho $3$ khối: *(a)* khối giữa paraboloid $z = x^2+y^2$ và mặt phẳng $z = 4$; *(b)* phần hình cầu $x^2+y^2+z^2 \le 4$ nằm trên nón $z = \sqrt{x^2+y^2}$; *(c)* tứ diện $x,y,z\ge 0, x+y+z\le 1$. Hãy chỉ ra hệ tọa độ tối ưu nhất (Descartes, Trụ, hay Cầu) cho từng khối và giải thích ngắn gọn tại sao.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. *(a)* Trụ (có $x^2+y^2$ và mặt phẳng $z=4$); *(b)* Cầu (biên gồm cầu $\rho=2$ và nón $\varphi=\pi/4$ đều là hằng số); *(c)* Descartes (các mặt biên đều phẳng).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong bài tập 5, ta thấy $1/\rho$ khả tích trong $\mathbb{R}^3$ nhờ $dV \sim \rho^2\,d\rho$. Vậy lực hấp dẫn/điện thế $1/\rho^2$ hay $1/\rho^3$ có khả tích trong hình cầu chứa gốc $\mathbb{R}^3$ không? Còn trong $\mathbb{R}^2$ (tích phân kép với $dA = r\,dr\,d\theta$) thì ngưỡng bậc kỳ dị $1/r^p$ hội tụ là bao nhiêu?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Dùng tọa độ trụ tính thể tích khối giới hạn dưới bởi paraboloid $z=x^2+y^2$ và trên bởi $z=2-x^2-y^2$.
10. Dùng tọa độ trụ tính $\iiint_E z\sqrt{x^2+y^2}\,dV$ với $E$ là hình trụ $x^2+y^2\le 4$, $0\le z\le 3$.
11. Dùng tọa độ cầu tính $\iiint_{\rho\le R}e^{-(x^2+y^2+z^2)^{3/2}}\,dV$.
12. Tính thể tích khối giới hạn dưới bởi mặt nón $z=\sqrt{x^2+y^2}$ và trên bởi mặt cầu $x^2+y^2+z^2=2z$.
13. Dùng tọa độ cầu tính thể tích phần hình cầu $x^2+y^2+z^2\le 4$ nằm phía trên mặt nón $z=\sqrt{3(x^2+y^2)}$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $\pi$.
10. $24\pi$.
11. $\dfrac{4\pi}{3}\big(1-e^{-R^3}\big)$.
12. Mặt cầu $\rho=2\cos\varphi$, mặt nón $\varphi=\pi/4 \implies \pi$.
13. Mặt nón $\varphi=\pi/6 \implies \dfrac{8\pi(2-\sqrt 3)}{3}$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tọa độ trụ:** $dV=r\,dr\,d\theta\,dz$, dùng cho hình trụ, paraboloid tròn xoay.
- **Tọa độ cầu:** $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$, dùng cho hình cầu và mặt nón qua gốc.
- **Mômen quán tính:** bánh xe trụ đặc $\tfrac12 MR^2$, quả cầu đặc $\tfrac25 MR^2$, vỏ cầu $\tfrac23 MR^2$.
</div>
