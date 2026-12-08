---
layout: post
title: "Độ dài cung và diện tích mặt tròn xoay"
chapter: '06'
order: 2
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Độ dài đường cong là giới hạn độ dài đường gấp khúc; công thức cho đồ thị và đường tham số; diện tích mặt tròn xoay."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- suy ra công thức độ dài cung $\int_a^b\sqrt{1+f\'(x)^2}\,dx$ từ đường gấp khúc;
- tính độ dài của đồ thị và của đường cong tham số;
- tính diện tích mặt tròn xoay $2\pi\int f\sqrt{1+f\'^2}\,dx$;
- biết rằng nhiều tích phân độ dài cung không có dạng sơ cấp và tính chúng bằng số.

</div>

## Vì sao cần bài này

Một dây điện treo giữa hai cột dài bao nhiêu? Một quả bóng ném xiên bay qua quãng đường dài bao nhiêu trong không khí? Độ dài đoạn thẳng thì dễ; với đường cong, ta xấp xỉ bằng đường gấp khúc rồi cho số đoạn tăng lên.

## Độ dài cung

Chia $[a,b]$ bởi $x_0<\dots<x_n$. Đoạn thẳng nối $(x_{i-1},f(x_{i-1}))$ và $(x_i,f(x_i))$ dài

$$\sqrt{\Delta x_i^2+\Delta y_i^2}=\sqrt{1+\left(\frac{\Delta y_i}{\Delta x_i}\right)^2}\,\Delta x_i=\sqrt{1+f'(\xi_i)^2}\,\Delta x_i,$$

với $\xi_i\in(x_{i-1},x_i)$ theo định lý Lagrange. Tổng độ dài các đoạn là một tổng Riemann của $\sqrt{1+f\'^2}$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Độ dài cung).** Nếu $f$ có đạo hàm liên tục trên $[a,b]$, độ dài đồ thị của $f$ là

$$L=\int_a^b\sqrt{1+f'(x)^2}\,dx .$$

Với đường cong tham số $x=x(t)$, $y=y(t)$, $t\in[\alpha,\beta]$, có đạo hàm liên tục và không đi lại một đoạn nào hai lần:

$$L=\int_\alpha^\beta\sqrt{x'(t)^2+y'(t)^2}\,dt .$$

</div>

Công thức tham số có ý nghĩa vật lý: $\sqrt{x\'^2+y\'^2}$ là tốc độ, và quãng đường là tích phân của tốc độ.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Độ dài của $y=x^{3/2}$, $0\le x\le4$. $f\'=\tfrac32x^{1/2}$, nên

$$L=\int_0^4\sqrt{1+\tfrac94x}\,dx=\frac8{27}\Big[\left(1+\tfrac94x\right)^{3/2}\Big]_0^4=\frac8{27}\left(10\sqrt{10}-1\right)\approx9.073 .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dây xích).** Dây treo tự do có dạng $y=\cosh x=\tfrac{e^x+e^{-x}}2$. Vì $1+\sinh^2x=\cosh^2x$, độ dài trên $[-1,1]$ là

$$L=\int_{-1}^1\cosh x\,dx=2\sinh1\approx2.350 .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Cycloid).** Một điểm trên vành bánh xe bán kính $r$ lăn trên mặt đường vẽ ra $x=r(t-\sin t)$, $y=r(1-\cos t)$. Một vòm ứng với $t\in[0,2\pi]$:

$$x'^2+y'^2=r^2\bigl((1-\cos t)^2+\sin^2t\bigr)=2r^2(1-\cos t)=4r^2\sin^2\tfrac t2,$$

nên $L=\int_0^{2\pi}2r\sin\tfrac t2\,dt=8r$. Một vòm dài đúng 8 lần bán kính.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Độ dài cung thường không tính được bằng hàm sơ cấp.** Với $y=x^2$ trên $[0,1]$ vẫn tính được (thế $2x=\sinh u$): $L=\tfrac14\bigl(2\sqrt5+\ln(2+\sqrt5)\bigr)\approx1.479$. Nhưng chu vi elip $x=2\cos t$, $y=\sin t$ là $\int_0^{2\pi}\sqrt{4\sin^2t+\cos^2t}\,dt$, một "tích phân elliptic" không có nguyên hàm sơ cấp; Simpson cho $\approx9.688$.
</div>

## Diện tích mặt tròn xoay

Quay đoạn gấp khúc nhỏ dài $ds=\sqrt{1+f\'^2}\,dx$ ở độ cao $f(x)$ quanh trục $x$ được một dải nón cụt có diện tích xấp xỉ $2\pi f(x)\,ds$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Diện tích mặt tròn xoay).** Với $f\ge0$ có đạo hàm liên tục, mặt tạo bởi quay đồ thị $f$ trên $[a,b]$ quanh trục $x$ có diện tích

$$S=2\pi\int_a^bf(x)\sqrt{1+f'(x)^2}\,dx .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Mặt cầu).** $f=\sqrt{R^2-x^2}$, $f\'=-\dfrac x{\sqrt{R^2-x^2}}$, nên $f\sqrt{1+f\'^2}=R$. Vậy $S=2\pi\int_{-R}^RR\,dx=4\pi R^2$. Hơn nữa, đới cầu giữa hai mặt phẳng cách nhau $h$ có diện tích $2\pi Rh$, không phụ thuộc vị trí (Archimedes).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5 (Sừng Gabriel).** Quay $y=\tfrac1x$, $x\ge1$, quanh trục $x$. Thể tích $\pi\int_1^\infty\tfrac{dx}{x^2}=\pi$, hữu hạn. Diện tích mặt $2\pi\int_1^\infty\tfrac1x\sqrt{1+\tfrac1{x^4}}\,dx\ge2\pi\int_1^\infty\tfrac{dx}x=\infty$. Một cái sừng chứa được lượng sơn hữu hạn nhưng không sơn được hết mặt trong.
</div>

## Video ngắn

{% include reel.html src="arc-length-polyline.mp4" caption="Độ dài cung bằng đường gấp khúc: bánh xe lăn vẽ cycloid, đường gấp khúc 4, 16, 64 đoạn dần khít đường cong, tam giác vuông nhỏ cho Δs = √(Δx² + Δy²); cái bẫy bậc thang (độ dài luôn 2, không về √2), y = x² trên [0, 1] với L ≈ 1,4789, đa giác nội tiếp của Archimedes tiến về 2π, độ dài cycloid bằng diện tích dưới đường tốc độ, và đường Koch dài vô hạn (video không lời, khoảng 3 phút 9 giây)." %}

## Ứng dụng

**Vật lý: quãng đường bay.** Quả bóng bay theo $y=x-\tfrac{x^2}{20}$ (m) từ $x=0$ đến $x=20$. Đặt $u=1-\tfrac x{10}$:

$$L=\int_0^{20}\sqrt{1+\left(1-\tfrac x{10}\right)^2}\,dx=20\int_0^1\sqrt{1+u^2}\,du=10\bigl(\sqrt2+\ln(1+\sqrt2)\bigr)\approx22.96\ \text{m},$$

dài hơn tầm xa 20 m khoảng 15%.

**Kỹ thuật: dây điện và cầu treo.** Dây treo giữa hai cột có dạng dây xích $y=a\cosh\tfrac xa$. Độ dài dây giữa $x=-d$ và $x=d$ là $2a\sinh\tfrac da$; từ độ võng cho phép, kỹ sư tính được chiều dài dây cần mua.

**Học máy.** Độ dài đường đi của tham số trong quá trình huấn luyện, $\int\lVert\theta\'(t)\rVert\,dt$ (bản nhiều chiều của công thức tham số), được dùng để so sánh các thuật toán tối ưu: hai thuật toán đến cùng một điểm nhưng một thuật toán "đi vòng" xa hơn.

## Bài tập

**Cơ bản.**

1. Tính độ dài đoạn $y=2x+1$, $0\le x\le3$, bằng tích phân và kiểm tra bằng Pythagoras.
2. Tính chu vi đường tròn bán kính $r$ bằng $x=r\cos t$, $y=r\sin t$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\int_0^3\sqrt5\,dx=3\sqrt5$; đoạn nối $(0,1)$ và $(3,7)$ dài $\sqrt{9+36}=3\sqrt5$.
2. $\int_0^{2\pi}r\,dt=2\pi r$.

</details>

**Trung bình.**

3. Tính độ dài của $y=\tfrac{x^2}4-\tfrac{\ln x}2$, $1\le x\le e$.
4. Tính độ dài toàn bộ đường astroid $x=\cos^3t$, $y=\sin^3t$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $1+f\'^2=\left(\tfrac x2+\tfrac1{2x}\right)^2$, nên $L=\int_1^e\left(\tfrac x2+\tfrac1{2x}\right)dx=\dfrac{e^2+1}4\approx2.097$.
4. $\sqrt{x\'^2+y\'^2}=3\lvert\sin t\cos t\rvert$; bốn phần bằng nhau: $4\int_0^{\pi/2}3\sin t\cos t\,dt=6$.
{: start="3"}

</details>

**Nâng cao.**

5. Tính diện tích mặt tạo bởi quay $y=\sqrt x$, $0\le x\le2$, quanh trục $x$.
6. Chứng minh khẳng định của Archimedes trong ví dụ 4: đới cầu giữa $x=c$ và $x=c+h$ ($-R\le c<c+h\le R$) có diện tích $2\pi Rh$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $f\sqrt{1+f\'^2}=\sqrt{x+\tfrac14}$: $S=2\pi\cdot\tfrac23\Big[(x+\tfrac14)^{3/2}\Big]_0^2=\tfrac{4\pi}3\left(\tfrac{27}8-\tfrac18\right)=\tfrac{13\pi}3\approx13.61$.
6. Như ví dụ 4, hàm dưới dấu tích phân là hằng số $R$: $2\pi\int_c^{c+h}R\,dx=2\pi Rh$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính độ dài cung đường cong dây xích $y=a\cosh\dfrac{x}{a}$ trên $[-a,a]$ ($a>0$).
8. Tính độ dài cung đường cong $y=\ln(\cos x)$ với $0\le x\le \dfrac{\pi}{3}$.
9. Tính độ dài toàn bộ đường hình tim (cardioid) $r=a(1+\cos\theta)$ ($a>0$).
10. Tính diện tích mặt tròn xoay tạo bởi quay cung $y=x^3$ ($0\le x\le 1$) quanh trục $Ox$.
11. Tính diện tích mặt tròn xoay tạo bởi quay đường astroid $x=a\cos^3 t$, $y=a\sin^3 t$ ($0\le t\le \pi$) quanh trục $Ox$.
12. (Kèn Gabriel) Quay đường $y=\dfrac{1}{x}$ ($x\ge 1$) quanh trục $Ox$. Chứng minh thể tích hữu hạn nhưng diện tích mặt xung quanh vô hạn.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $y'=\sinh\dfrac{x}{a}$, $\sqrt{1+(y')^2}=\cosh\dfrac{x}{a}$. $L=\int_{-a}^a\cosh\dfrac{x}{a}\,dx = 2a\sinh 1 = a\left(e-\dfrac{1}{e}\right)$.
8. $y'=-\tan x$, $\sqrt{1+(y')^2}=\sec x$. $L=\int_0^{\pi/3}\sec x\,dx = \ln(2+\sqrt{3})$.
9. $L=2\int_0^\pi\sqrt{r^2+(r')^2}\,d\theta = 2a\int_0^\pi\sqrt{2+2\cos\theta}\,d\theta = 4a\int_0^\pi\cos\dfrac{\theta}{2}\,d\theta = 8a$.
10. $S=2\pi\int_0^1 x^3\sqrt{1+9x^4}\,dx = \dfrac{\pi}{27}(10\sqrt{10}-1)$.
11. Trên $[0,\pi/2]$, $ds=3a\sin t\cos t\,dt$. Theo tính đối xứng: $S=4\pi\int_0^{\pi/2}(a\sin^3 t)(3a\sin t\cos t)\,dt = \dfrac{12\pi a^2}{5}$.
12. $V=\pi\int_1^\infty\dfrac{dx}{x^2}=\pi < \infty$, nhưng $S=2\pi\int_1^\infty\dfrac{1}{x}\sqrt{1+\dfrac{1}{x^4}}\,dx \ge 2\pi\int_1^\infty\dfrac{dx}{x}=\infty$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Độ dài đồ thị: $L=\int_a^b\sqrt{1+f\'^2}\,dx$; đường tham số: $L=\int\sqrt{x\'^2+y\'^2}\,dt$ (tích phân của tốc độ).
- Diện tích mặt tròn xoay quanh trục $x$: $S=2\pi\int f\sqrt{1+f\'^2}\,dx$.
- Dây xích $\cosh x$ và cycloid cho tích phân đẹp; elip thì không, khi đó tính bằng số.
- Sừng Gabriel: thể tích hữu hạn, diện tích mặt vô hạn.
</div>
