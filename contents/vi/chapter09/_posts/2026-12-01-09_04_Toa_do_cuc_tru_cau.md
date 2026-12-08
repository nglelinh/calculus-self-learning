---
layout: post
title: "Toạ độ cực, trụ, cầu"
chapter: '09'
order: 4
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Toạ độ cực và đường cong cực (đường tròn, cardioid, hoa hồng); diện tích trong toạ độ cực; toạ độ trụ và toạ độ cầu, khoảng cách trên mặt Trái Đất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- chuyển đổi giữa toạ độ Descartes và toạ độ cực;
- vẽ phác các đường cong cực quen thuộc;
- tính diện tích miền giới hạn bởi đường cong cực bằng $\tfrac12\int r^2\,d\theta$;
- chuyển đổi giữa toạ độ Descartes, trụ và cầu, và nhận ra các mặt đơn giản trong mỗi hệ.

</div>

## Vì sao cần bài này

Một hệ toạ độ tốt làm bài toán dễ đi nhiều. Đường tròn $x^2+y^2=4$ trong toạ độ cực chỉ là $r=2$. Radar, vị trí trên mặt đất (vĩ độ, kinh độ), trường hấp dẫn quanh một hành tinh đều "tròn" tự nhiên. Chương 13 sẽ dùng các hệ này để tính tích phân bội.

## Toạ độ cực

Điểm $P$ trong mặt phẳng được xác định bởi khoảng cách $r$ đến gốc và góc $\theta$ từ trục $Ox$ dương:

$$x=r\cos\theta,\quad y=r\sin\theta;\qquad r=\sqrt{x^2+y^2},\quad\tan\theta=\frac yx .$$

Góc $\theta$ phải chọn đúng góc phần tư (hàm `atan2(y, x)` trong lập trình làm việc này). Một điểm có nhiều toạ độ cực: $(r,\theta)$, $(r,\theta+2\pi)$, và $(-r,\theta+\pi)$ nếu cho phép $r<0$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $(-1,\sqrt3)$: $r=2$, điểm nằm ở góc phần tư thứ II nên $\theta=\tfrac{2\pi}3$ (không phải $-\tfrac\pi3$).

Đường $r=2\cos\theta$: nhân với $r$ được $x^2+y^2=2x$, tức $(x-1)^2+y^2=1$, đường tròn tâm $(1,0)$ bán kính 1.
</div>

**Một số đường cong cực.**

- $r=a$: đường tròn; $\theta=\alpha$: đường thẳng qua gốc.
- $r=1+\cos\theta$: **cardioid** (hình trái tim), đi qua gốc khi $\theta=\pi$.
- $r=\cos k\theta$: **hoa hồng**, có $k$ cánh nếu $k$ lẻ và $2k$ cánh nếu $k$ chẵn.
- $r=e^{a\theta}$: xoắn ốc logarit (vỏ ốc, thiên hà xoắn).

## Diện tích trong toạ độ cực

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f\ge0$ liên tục trên $[\alpha,\beta]$ với $\beta-\alpha\le2\pi$, diện tích miền giới hạn bởi $r=f(\theta)$ và hai tia $\theta=\alpha$, $\theta=\beta$ là

$$A=\frac12\int_\alpha^\beta f(\theta)^2\,d\theta .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Chia $[\alpha,\beta]$ thành các góc nhỏ $\Delta\theta_i$. Miền ứng với mỗi góc gần như một hình quạt tròn bán kính $f(\theta_i^*)$, diện tích $\tfrac12f(\theta_i^*)^2\Delta\theta_i$ (hình quạt góc $\Delta\theta$ chiếm $\tfrac{\Delta\theta}{2\pi}$ diện tích $\pi r^2$). Cộng lại được tổng Riemann của $\tfrac12f^2$. Kẹp mỗi miền con giữa hai hình quạt với bán kính nhỏ nhất và lớn nhất cho thấy giới hạn chính là diện tích.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cardioid).** $A=\tfrac12\int_0^{2\pi}(1+\cos\theta)^2d\theta=\tfrac12\int_0^{2\pi}\left(1+2\cos\theta+\cos^2\theta\right)d\theta=\tfrac12(2\pi+0+\pi)=\tfrac{3\pi}2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Một cánh hoa hồng).** $r=\cos2\theta$ có một cánh trên $-\tfrac\pi4\le\theta\le\tfrac\pi4$: $A=\tfrac12\int_{-\pi/4}^{\pi/4}\cos^22\theta\,d\theta=\tfrac12\cdot\tfrac\pi4=\tfrac\pi8$. Bốn cánh: $\tfrac\pi2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Miền giữa hai đường).** Phần bên trong $r=2\cos\theta$ và bên ngoài $r=1$: hai đường cắt nhau khi $\cos\theta=\tfrac12$, $\theta=\pm\tfrac\pi3$. Diện tích $\tfrac12\int_{-\pi/3}^{\pi/3}\left(4\cos^2\theta-1\right)d\theta=\tfrac\pi3+\tfrac{\sqrt3}2\approx1.913$.
</div>

Độ dài cung của đường cực $r=f(\theta)$ là $\int\sqrt{r^2+(dr/d\theta)^2}\,d\theta$ (áp dụng bài 09_03 cho $(f\cos\theta,f\sin\theta)$); cardioid dài 8.

{% include interactive-frame.html path="interactives/chapter09/polar-curves.html" title="Đường cong cực và diện tích" description="Vẽ dần r = f(θ) và cộng diện tích các hình quạt." height="720px" %}

## Toạ độ trụ và toạ độ cầu

<div class="textbook-definition" markdown="1">
**Toạ độ trụ** $(r,\theta,z)$: toạ độ cực cho $(x,y)$, giữ nguyên $z$. Mặt $r=a$ là mặt trụ.

**Toạ độ cầu** $(\rho,\varphi,\theta)$ với $\rho\ge0$ là khoảng cách đến gốc, $\varphi\in[0,\pi]$ là góc từ trục $Oz$ dương, $\theta$ như toạ độ cực:

$$x=\rho\sin\varphi\cos\theta,\quad y=\rho\sin\varphi\sin\theta,\quad z=\rho\cos\varphi .$$

Mặt $\rho=a$ là mặt cầu; $\varphi=\alpha$ là mặt nón; $\theta=\alpha$ là nửa mặt phẳng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5.** Điểm $(1,1,\sqrt2)$: $\rho=\sqrt{1+1+2}=2$, $\cos\varphi=\tfrac{\sqrt2}2$ nên $\varphi=\tfrac\pi4$, $\theta=\tfrac\pi4$. Toạ độ trụ: $(\sqrt2,\tfrac\pi4,\sqrt2)$. Mặt nón $z=\sqrt{x^2+y^2}$ trong toạ độ cầu là $\varphi=\tfrac\pi4$, trong toạ độ trụ là $z=r$.
</div>

## Video ngắn

{% include reel.html src="polar-grid-warp.mp4" caption="Tờ giấy kẻ ô (θ, r) cuộn thành lưới cực, ô diện tích r dr dθ, hoa hồng r = cos kθ và lưới cầu; diện tích hình tròn bằng cách bóc vành, đường tim với diện tích 3π/2, xoắn ốc Archimedes và lô-ga-rít, đổi phương trình sang toạ độ cực, và tích phân Gauss ∫ e^(−x²) dx = √π (video không lời, khoảng 3 phút 10 giây)." %}

## Ứng dụng

**Địa lý: khoảng cách trên mặt Trái Đất.** Vĩ độ là $90^\circ-\varphi$, kinh độ là $\theta$. Với bán kính $R=6371$ km, đổi vị trí ra toạ độ Descartes rồi dùng tích vô hướng, góc giữa hai vectơ vị trí cho khoảng cách theo đường tròn lớn $R\cdot\theta$. Hà Nội ($21.03^\circ$B, $105.85^\circ$Đ) và TP. Hồ Chí Minh ($10.78^\circ$B, $106.70^\circ$Đ): góc $0.1795$ rad, khoảng cách khoảng $1143$ km.

**Radar và robot.** Radar đo trực tiếp khoảng cách $r$ và góc $\theta$ của mục tiêu; robot hai khớp (bài 09_03) có vùng với tới là hình vành khăn, mô tả gọn nhất trong toạ độ cực: $\vert L_1-L_2\vert \le r\le L_1+L_2$.

## Bài tập

**Cơ bản.**

1. Đổi sang toạ độ cực: $(0,-3)$, $(-2,-2)$.
2. Đổi phương trình $r=4\sin\theta$ sang toạ độ Descartes và nhận dạng đường cong.

<details markdown="1">
<summary>Đáp án</summary>

1. $(3,\tfrac{3\pi}2)$; $(2\sqrt2,\tfrac{5\pi}4)$.
2. $x^2+y^2=4y$, tức $x^2+(y-2)^2=4$: đường tròn tâm $(0,2)$ bán kính 2.

</details>

**Trung bình.**

3. Tính diện tích miền bên trong $r=2\sin\theta$.
4. Viết phương trình mặt cầu $x^2+y^2+z^2=2z$ trong toạ độ cầu.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\tfrac12\int_0^\pi4\sin^2\theta\,d\theta=\pi$ (đường tròn bán kính 1).
4. $\rho^2=2\rho\cos\varphi$, tức $\rho=2\cos\varphi$.
{: start="3"}

</details>

**Nâng cao.**

5. Tính diện tích một cánh của $r=\sin3\theta$ và tổng diện tích hoa hồng.
6. Chứng minh độ dài cardioid $r=1+\cos\theta$ bằng 8.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Một cánh trên $[0,\tfrac\pi3]$: $\tfrac12\int_0^{\pi/3}\sin^23\theta\,d\theta=\tfrac\pi{12}$; ba cánh: $\tfrac\pi4$.
6. $r^2+r\'^2=(1+\cos\theta)^2+\sin^2\theta=2+2\cos\theta=4\cos^2\tfrac\theta2$; $\int_0^{2\pi}2\left\lvert\cos\tfrac\theta2\right\rvert d\theta=8$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Đổi điểm $M(1, \sqrt{3}, 2)$ từ tọa độ Descartes sang tọa độ trụ $(r, \theta, z)$ và tọa độ cầu $(\rho, \theta, \varphi)$ ($\varphi$ là góc cực tính từ trục $Oz$).
8. Tính diện tích miền giới hạn bởi một cánh hoa hồng $r = a\cos(2\theta)$ ($a > 0$).
9. Tính diện tích miền nằm bên trong đường tròn $r = 3\cos\theta$ và bên ngoài đường tim $r = 1 + \cos\theta$.
10. Tính độ dài chu vi của đường tim (cardioid) $r = a(1 + \cos\theta)$ ($a > 0$, $0 \le \theta \le 2\pi$).
11. Nhận dạng mặt có phương trình tọa độ trụ $r = 2\cos\theta$ và mặt có phương trình tọa độ cầu $\rho = 4\cos\varphi$.
12. Viết phương trình mặt nón $z = \sqrt{x^2 + y^2}$ trong tọa độ trụ và trong tọa độ cầu.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Tọa độ trụ: $\left(2, \frac{\pi}{3}, 2\right)$. Tọa độ cầu: $\rho = 2\sqrt{2}$, $\theta = \frac{\pi}{3}$, $\cos\varphi = \frac{2}{2\sqrt{2}} \implies \varphi = \frac{\pi}{4}$, tức $\left(2\sqrt{2}, \frac{\pi}{3}, \frac{\pi}{4}\right)$.
8. Một cánh ứng với $\theta \in \left[-\frac{\pi}{4}, \frac{\pi}{4}\right]$: $S = \frac{1}{2}\int_{-\pi/4}^{\pi/4} a^2\cos^2(2\theta)\,d\theta = \frac{\pi a^2}{8}$.
9. Hai đường cắt nhau tại $\cos\theta = \frac{1}{2} \implies \theta = \pm\frac{\pi}{3}$. $S = \frac{1}{2}\int_{-\pi/3}^{\pi/3}\big[(3\cos\theta)^2 - (1+\cos\theta)^2\big]\,d\theta = \pi$.
10. $\sqrt{r^2 + (r')^2} = a\sqrt{2 + 2\cos\theta} = 2a\lvert\cos\frac{\theta}{2}\rvert \implies L = 2\int_0^\pi 2a\cos\frac{\theta}{2}\,d\theta = 8a$.
11. $r^2 = 2r\cos\theta \iff (x-1)^2 + y^2 = 1$: mặt trụ tròn bán kính $1$. $\rho^2 = 4\rho\cos\varphi \iff x^2 + y^2 + (z-2)^2 = 4$: mặt cầu tâm $(0, 0, 2)$, bán kính $2$.
12. Tọa độ trụ: $z = r$ ($r \ge 0$). Tọa độ cầu: $\rho\cos\varphi = \rho\sin\varphi \implies \varphi = \frac{\pi}{4}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cực: $x=r\cos\theta$, $y=r\sin\theta$; chọn $\theta$ đúng góc phần tư.
- Diện tích cực: $\tfrac12\int_\alpha^\beta r^2\,d\theta$; cardioid $\tfrac{3\pi}2$, một cánh $\cos2\theta$ là $\tfrac\pi8$.
- Trụ $(r,\theta,z)$; cầu $x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$.
- Ứng dụng: khoảng cách địa lý, radar, vùng với tới của robot.
</div>
