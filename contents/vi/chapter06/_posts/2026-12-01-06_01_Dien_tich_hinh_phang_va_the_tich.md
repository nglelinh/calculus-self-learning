---
layout: post
title: "Diện tích hình phẳng và thể tích vật thể"
chapter: '06'
order: 1
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Diện tích giữa hai đường cong, thể tích bằng lát cắt, phương pháp đĩa, vòng đệm và vỏ trụ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính diện tích giữa hai đường cong, theo $x$ hoặc theo $y$;
- tính thể tích vật thể khi biết diện tích thiết diện $A(x)$;
- tính thể tích vật thể tròn xoay bằng phương pháp đĩa, vòng đệm và vỏ trụ, và chọn phương pháp thuận tiện;
- tính thể tích bồn chứa có thành cong.

</div>

## Vì sao cần bài này

Mọi công thức trong chương này đến từ cùng một ý: chia đại lượng cần tính thành nhiều phần nhỏ, xấp xỉ mỗi phần bằng một biểu thức đơn giản (hình chữ nhật, đĩa mỏng, vỏ trụ mỏng), cộng lại, rồi lấy giới hạn. Kết quả là một tổng Riemann, nên giới hạn là một tích phân. Khi đã quen cách nghĩ "phần tử nhỏ" này, ta tự lập được công thức thay vì học thuộc.

## Diện tích giữa hai đường cong

Nếu $f\ge g$ trên $[a,b]$, dải hẹp tại $x$ có chiều cao $f(x)-g(x)$ và bề rộng $dx$. Cộng lại:

$$A=\int_a^b\bigl(f(x)-g(x)\bigr)\,dx .$$

Nếu hai đường cắt nhau, tìm các giao điểm và chia đoạn, hoặc dùng $\int_a^b\lvert f-g\rvert\,dx$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính diện tích giới hạn bởi $y=x^2-2$ và $y=x$.

Giao điểm: $x^2-2=x$, tức $x=-1$ hoặc $x=2$. Trên $[-1,2]$, $x\ge x^2-2$. Vậy

$$A=\int_{-1}^2\bigl(x-x^2+2\bigr)\,dx=\Big[\tfrac{x^2}2-\tfrac{x^3}3+2x\Big]_{-1}^2=\tfrac{10}3-\left(-\tfrac76\right)=\tfrac92 .$$

</div>

Đôi khi tích phân theo $y$ đơn giản hơn: $A=\int_c^d\bigl(\text{phải}-\text{trái}\bigr)\,dy$.

## Thể tích bằng lát cắt

Nếu thiết diện vuông góc với trục $x$ tại $x$ có diện tích $A(x)$, lát cắt dày $dx$ có thể tích xấp xỉ $A(x)\,dx$:

$$V=\int_a^bA(x)\,dx .$$

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hình chóp).** Hình chóp đáy vuông cạnh $a$, cao $h$. Ở độ sâu $y$ tính từ đỉnh, thiết diện là hình vuông cạnh $\tfrac{ay}h$. Vậy

$$V=\int_0^h\frac{a^2y^2}{h^2}\,dy=\frac{a^2h}3,$$

đúng công thức "một phần ba diện tích đáy nhân chiều cao".
</div>

## Vật thể tròn xoay

<div class="textbook-theorem" markdown="1">
**Công thức (Đĩa, vòng đệm, vỏ trụ).** Cho $0\le g\le f$ trên $[a,b]$.

- Quay miền dưới $y=f(x)$ quanh trục $x$ (**đĩa**): $V=\pi\displaystyle\int_a^bf(x)^2\,dx$.
- Quay miền giữa $g$ và $f$ quanh trục $x$ (**vòng đệm**): $V=\pi\displaystyle\int_a^b\bigl(f(x)^2-g(x)^2\bigr)\,dx$.
- Quay miền giữa $g$ và $f$, với $0\le a<b$, quanh trục $y$ (**vỏ trụ**): $V=2\pi\displaystyle\int_a^bx\bigl(f(x)-g(x)\bigr)\,dx$.
</div>

Lý do: quay dải hẹp tại $x$ quanh trục $x$ tạo một đĩa bán kính $f(x)$, dày $dx$, thể tích $\pi f(x)^2dx$. Quay cùng dải đó quanh trục $y$ tạo một vỏ trụ bán kính $x$, cao $f(x)-g(x)$, dày $dx$; trải phẳng ra là một tấm gần như hình hộp kích thước $2\pi x\times(f-g)\times dx$.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hình cầu).** Quay nửa hình tròn $y=\sqrt{R^2-x^2}$ quanh trục $x$:

$$V=\pi\int_{-R}^R(R^2-x^2)\,dx=\pi\Big[R^2x-\tfrac{x^3}3\Big]_{-R}^R=\frac43\pi R^3 .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Hai phương pháp, cùng một miền).** Miền giữa $y=x$ và $y=x^2$, $0\le x\le1$.

- Quay quanh trục $x$ (vòng đệm): $V=\pi\int_0^1(x^2-x^4)\,dx=\pi\left(\tfrac13-\tfrac15\right)=\tfrac{2\pi}{15}$.
- Quay quanh trục $y$ (vỏ trụ): $V=2\pi\int_0^1x(x-x^2)\,dx=2\pi\left(\tfrac13-\tfrac14\right)=\tfrac\pi6$.

Kiểm tra lần hai bằng vòng đệm theo $y$: với $y\in[0,1]$, bán kính ngoài $\sqrt y$, bán kính trong $y$, nên $V=\pi\int_0^1(y-y^2)\,dy=\tfrac\pi6$. Khớp.
</div>

{% include interactive-frame.html path="interactives/chapter06/solid-of-revolution.html" title="Vật thể tròn xoay" description="Dựng vật thể bằng đĩa hoặc vỏ trụ, tăng số lát để tổng gần thể tích đúng." height="720px" %}

## Video ngắn

{% include reel.html src="solids-of-revolution.mp4" caption="Vật thể tròn xoay của y = √x trên [0, 4]: cắt thành đĩa hay cuộn thành vỏ trụ đều ra 8π; thể tích quả cầu 32π/3 bằng đĩa, vì sao hình nón bằng 1/3 hình trụ, vòng đệm giữa y = √x và y = x/2, định lý Pappus (diện tích × quãng đường trọng tâm), và hình xuyến 0.6π² bằng Pappus (video không lời, khoảng 3 phút 3 giây)." %}

## Ứng dụng

**Kỹ thuật: thể tích bồn chứa.** Bồn hình paraboloid được tạo bằng cách quay $y=x^2$ (mét) quanh trục $y$, cao 4 m. Thiết diện ngang ở độ cao $y$ là hình tròn bán kính $\sqrt y$, nên $V=\pi\int_0^4y\,dy=8\pi\approx25.1$ m³. Khi mực nước cao $h$, thể tích $\tfrac\pi2h^2$: bồn đầy một nửa chiều cao chỉ chứa một phần tư thể tích.

**Kinh tế: hệ số Gini.** Diện tích giữa đường bình đẳng $y=p$ và đường cong Lorenz $L(p)$ là $\int_0^1\bigl(p-L(p)\bigr)\,dp$; hệ số Gini bằng hai lần diện tích này (bài 04_05).

**Học máy.** Diện tích giữa hai mật độ $\tfrac12\int\lvert p-q\rvert$ là khoảng cách biến phân toàn phần, dùng để đo hai phân phối khác nhau bao nhiêu, chẳng hạn giữa dữ liệu huấn luyện và dữ liệu thật.

## Bài tập

**Cơ bản.**

1. Tính diện tích giới hạn bởi $y=x^2$ và $y=2x$.
2. Quay miền dưới $y=\sqrt x$, $0\le x\le4$, quanh trục $x$. Tính thể tích.

<details markdown="1">
<summary>Đáp án</summary>

1. Giao điểm $x=0,2$: $\int_0^2(2x-x^2)\,dx=4-\tfrac83=\tfrac43$.
2. $\pi\int_0^4x\,dx=8\pi$.

</details>

**Trung bình.**

3. Tính diện tích miền giữa $y=\sin x$ và $y=\cos x$ với $\tfrac\pi4\le x\le\tfrac{5\pi}4$.
4. Quay miền dưới $y=x^2$, $0\le x\le2$, quanh trục $y$. Tính thể tích bằng vỏ trụ.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\int_{\pi/4}^{5\pi/4}(\sin x-\cos x)\,dx=\Big[-\cos x-\sin x\Big]_{\pi/4}^{5\pi/4}=2\sqrt2$.
4. $2\pi\int_0^2x\cdot x^2\,dx=8\pi$.
{: start="3"}

</details>

**Nâng cao.**

5. Hình xuyến: quay hình tròn $(x-R)^2+y^2\le r^2$ ($0<r<R$) quanh trục $y$. Chứng minh $V=2\pi^2Rr^2$.
6. Vật thể có đáy là hình tròn $x^2+y^2\le1$, mọi thiết diện vuông góc với trục $x$ là hình vuông. Tính thể tích.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Vỏ trụ: $V=2\pi\int_{R-r}^{R+r}x\cdot2\sqrt{r^2-(x-R)^2}\,dx$. Đặt $u=x-R$: phần $\int u\sqrt{r^2-u^2}\,du=0$ (hàm lẻ), phần còn lại $2\pi R\cdot2\cdot\tfrac{\pi r^2}2$.
6. Cạnh hình vuông $2\sqrt{1-x^2}$: $V=\int_{-1}^14(1-x^2)\,dx=\tfrac{16}3$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính diện tích hình phẳng giới hạn bởi parabol $y=x^2-2x$ và đường thẳng $y=x$.
8. Tính diện tích hình phẳng giới hạn bởi hai đường $x=y^2$ và $x=2-y^2$.
9. Tính diện tích miền giới hạn bởi một nhịp đường cycloid $x=a(t-\sin t)$, $y=a(1-\cos t)$ ($0\le t\le 2\pi$) và trục $Ox$.
10. Quay miền giới hạn bởi $y=e^{-x}$, $y=0$, $x=0$, $x=1$ quanh trục $Oy$ và quanh trục $Ox$. Tính hai thể tích tương ứng.
11. Tính thể tích chỏm cầu chiều cao $h$ cắt từ hình cầu bán kính $R$ ($0<h\le R$).
12. Một vật thể có đáy là elip $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$; mọi thiết diện vuông góc với trục $Ox$ là tam giác đều. Tính thể tích vật thể.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Giao điểm tại $x=0$ và $x=3$. $S=\int_0^3 \big(x-(x^2-2x)\big)\,dx = \int_0^3 (3x-x^2)\,dx = \dfrac{9}{2}$.
8. Giao điểm tại $y=\pm 1$. $S=\int_{-1}^1 (2-2y^2)\,dy = \dfrac{8}{3}$.
9. $S=\int_0^{2\pi} y(t)x'(t)\,dt = a^2\int_0^{2\pi}(1-\cos t)^2\,dt = 3\pi a^2$.
10. Quanh $Oy$ (vỏ trụ): $V_y=2\pi\int_0^1 x e^{-x}\,dx = 2\pi\left(1-\dfrac{2}{e}\right)$. Quanh $Ox$ (đĩa): $V_x=\pi\int_0^1 e^{-2x}\,dx = \dfrac{\pi}{2}\left(1-\dfrac{1}{e^2}\right)$.
11. $V=\pi\int_{R-h}^R (R^2-x^2)\,dx = \dfrac{\pi h^2(3R-h)}{3}$.
12. Cạnh tam giác đều tại $x$ là $s=2b\sqrt{1-x^2/a^2}$, diện tích thiết diện $A(x)=\dfrac{\sqrt{3}}{4}s^2 = \sqrt{3}b^2\left(1-\dfrac{x^2}{a^2}\right)$. Tích phân trên $[-a,a]$ cho $V=\dfrac{4\sqrt{3}}{3}ab^2$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Diện tích giữa hai đường: $\int(\text{trên}-\text{dưới})\,dx$ hoặc $\int(\text{phải}-\text{trái})\,dy$; tìm giao điểm trước.
- Thể tích bằng lát cắt: $V=\int A(x)\,dx$.
- Quay quanh trục $x$: đĩa $\pi\int f^2$, vòng đệm $\pi\int(f^2-g^2)$. Quay quanh trục $y$: vỏ trụ $2\pi\int x(f-g)$.
- Cách lập công thức: chọn phần tử nhỏ, viết thể tích (diện tích) của nó, rồi tích phân.
</div>
