---
layout: post
title: "Phương pháp Newton và tốc độ liên quan"
chapter: '03'
order: 5
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Dùng tiếp tuyến để giải gần đúng phương trình (phương pháp Newton, hội tụ bậc hai) và dùng quy tắc chuỗi để liên hệ tốc độ thay đổi của các đại lượng phụ thuộc nhau."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết công thức lặp Newton cho một phương trình $f(x)=0$ và tính vài bước lặp;
- giải thích vì sao Newton hội tụ bậc hai gần nghiệm đơn, và nhận ra các trường hợp Newton thất bại;
- giải bài toán tốc độ liên quan: lập hệ thức giữa các đại lượng, đạo hàm theo thời gian, thay số;
- dùng Newton để tìm cực tiểu của một hàm (bước Newton trong tối ưu).

</div>

## Vì sao cần bài này

Phương trình $x^3-2x-5=0$ có nghiệm giữa 2 và 3 (định lý giá trị trung gian, bài 01_06), nhưng không có công thức đơn giản. Máy tính tìm nghiệm như thế nào? Ý tưởng: thay đồ thị bằng tiếp tuyến (xấp xỉ tuyến tính, bài 02_04), giải phương trình tuyến tính, rồi lặp lại.

Ý thứ hai của bài: khi các đại lượng liên hệ với nhau và cùng thay đổi theo thời gian, quy tắc chuỗi cho biết tốc độ của chúng liên hệ ra sao. Ví dụ: chân thang trượt ra xa tường với tốc độ biết trước, đỉnh thang trượt xuống nhanh bao nhiêu?

## Phương pháp Newton

Tại $x_n$, tiếp tuyến của đồ thị là $y=f(x_n)+f\'(x_n)(x-x_n)$. Cho $y=0$ được điểm tiếp theo.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Lặp Newton).** Cho $f$ khả vi và điểm xuất phát $x_0$. Dãy Newton là

$$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)},\qquad n=0,1,2,\dots$$

với điều kiện $f\'(x_n)\ne0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính $\sqrt2$).** Với $f(x)=x^2-2$: $x_{n+1}=x_n-\dfrac{x_n^2-2}{2x_n}=\dfrac12\left(x_n+\dfrac2{x_n}\right)$. Từ $x_0=1$:

| $n$ | $x_n$ | sai số $\lvert x_n-\sqrt2\rvert$ |
|---|---|---|
| 0 | 1 | $4.1\cdot10^{-1}$ |
| 1 | 1.5 | $8.6\cdot10^{-2}$ |
| 2 | 1.416667 | $2.5\cdot10^{-3}$ |
| 3 | 1.4142157 | $2.1\cdot10^{-6}$ |
| 4 | 1.41421356237 | $1.6\cdot10^{-12}$ |

Số chữ số đúng gần như gấp đôi sau mỗi bước. Đây chính là phương pháp "Babylon" tính căn bậc hai.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hội tụ bậc hai).** Giả sử $f$ có đạo hàm cấp hai liên tục gần $r$, $f(r)=0$ và $f\'(r)\ne0$. Khi đó với $x_n$ đủ gần $r$,

$$x_{n+1}-r=\frac{f''(\xi_n)}{2f'(x_n)}(x_n-r)^2$$

với $\xi_n$ nằm giữa $x_n$ và $r$. Do đó tồn tại $\delta>0$ và $M$ sao cho nếu $\lvert x_0-r\rvert<\delta$ thì dãy hội tụ về $r$ và $\lvert x_{n+1}-r\rvert\le M\lvert x_n-r\rvert^2$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khai triển Taylor bậc nhất có phần dư Lagrange (chương 4) quanh $x_n$:

$$0=f(r)=f(x_n)+f'(x_n)(r-x_n)+\tfrac12f''(\xi_n)(r-x_n)^2 .$$

Chia cho $f\'(x_n)$ và chuyển vế: $x_n-\dfrac{f(x_n)}{f\'(x_n)}-r=\dfrac{f\'\'(\xi_n)}{2f\'(x_n)}(x_n-r)^2$, vế trái là $x_{n+1}-r$.

Vì $f\'(r)\ne0$ và $f\',f\'\'$ liên tục, có $\delta>0$ để trên $[r-\delta,r+\delta]$ ta có $\lvert f\'\rvert\ge m>0$ và $\lvert f\'\'\rvert\le K$. Đặt $M=K/(2m)$ và thu nhỏ $\delta$ để $M\delta<1$. Nếu $\lvert x_n-r\rvert<\delta$ thì $\lvert x_{n+1}-r\rvert\le M\lvert x_n-r\rvert^2\le (M\delta)\lvert x_n-r\rvert<\delta$. Quy nạp, sai số giảm ít nhất theo cấp số nhân công bội $M\delta<1$, nên dãy hội tụ về $r$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Khi nào Newton thất bại.**

- $f\'(x_n)=0$ hoặc rất nhỏ: tiếp tuyến gần nằm ngang, bước nhảy rất xa.
- Xuất phát quá xa nghiệm: dãy có thể dao động hoặc chạy sang nghiệm khác.
- $f\'(r)$ không tồn tại: với $f(x)=x^{1/3}$, $x_{n+1}=x_n-\dfrac{x_n^{1/3}}{\tfrac13x_n^{-2/3}}=-2x_n$, dãy phân kỳ với mọi $x_0\ne0$.
- Nghiệm bội ($f\'(r)=0$): vẫn hội tụ nhưng chỉ tuyến tính (bài tập 6).
</div>

{% include interactive-frame.html path="interactives/chapter03/newton-method.html" title="Phương pháp Newton" description="Kéo x₀, tăng số bước và xem sai số giảm." height="700px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Giải $x^3-2x-5=0$ với $x_0=2$: $f\'(x)=3x^2-2$.

$x_1=2-\dfrac{-1}{10}=2.1$, $x_2=2.1-\dfrac{0.061}{11.23}\approx2.094568$, $x_3\approx2.0945515$. Nghiệm $r\approx2.0945515$ (đúng 7 chữ số sau 3 bước).
</div>

## Video ngắn

{% include reel.html src="newton-method.mp4" caption="Phương pháp Newton tìm √2 từ x₀ = 3: số chữ số đúng gần như gấp đôi mỗi bước, so với chia đôi; cách người Babylon tính √2 bằng trung bình hai cạnh hình chữ nhật, giải cos x = x đúng 7 chữ số thập phân sau ba bước, khi Newton kẹt vòng 0 → 1 → 0 với x³ − 2x + 2, và nghiệm kép f(x) = x² làm nó chậm như chia đôi (video không lời, khoảng 3 phút 11 giây)." %}

## Tốc độ liên quan

Nếu các đại lượng $x(t),y(t)$ liên hệ bởi một phương trình $F(x,y)=0$ đúng với mọi $t$, đạo hàm hai vế theo $t$ (quy tắc chuỗi, đạo hàm hàm ẩn ở bài 02_03) cho hệ thức giữa $\dfrac{dx}{dt}$ và $\dfrac{dy}{dt}$.

Quy trình:

1. Vẽ hình, đặt tên các đại lượng thay đổi theo thời gian.
2. Viết hệ thức giữa chúng (đúng tại mọi thời điểm, chưa thay số).
3. Đạo hàm theo $t$.
4. Bây giờ mới thay các giá trị tại thời điểm cần tính.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Cái thang).** Thang dài 5 m dựa vào tường. Chân thang trượt ra xa tường với tốc độ 0.5 m/s. Khi chân thang cách tường 3 m, đỉnh thang trượt xuống nhanh bao nhiêu?

Gọi $x$ là khoảng cách chân thang đến tường, $y$ là độ cao đỉnh thang. $x^2+y^2=25$. Đạo hàm theo $t$: $2x\dfrac{dx}{dt}+2y\dfrac{dy}{dt}=0$. Khi $x=3$ thì $y=4$, nên

$$\frac{dy}{dt}=-\frac xy\frac{dx}{dt}=-\frac34\cdot0.5=-0.375\ \text{m/s}.$$

Đỉnh thang đi xuống với tốc độ 0.375 m/s. Khi $y\to0$ thì $\lvert dy/dt\rvert\to\infty$: mô hình không còn đúng khi đỉnh thang rời tường.
</div>

{% include interactive-frame.html path="interactives/chapter03/ladder-related-rates.html" title="Cái thang trượt" description="Bấm Chạy hoặc kéo chân thang; so dx/dt với dy/dt." height="700px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bể hình nón).** Bể hình nón ngược có bán kính đáy 2 m và cao 4 m. Nước chảy vào với tốc độ 2 m³/phút. Khi mực nước cao 3 m, mực nước dâng nhanh bao nhiêu?

Ở độ cao $h$, mặt nước có bán kính $r=h/2$ (tam giác đồng dạng). Thể tích $V=\tfrac13\pi r^2h=\dfrac{\pi h^3}{12}$. Đạo hàm: $\dfrac{dV}{dt}=\dfrac{\pi h^2}{4}\dfrac{dh}{dt}$. Tại $h=3$:

$$\frac{dh}{dt}=\frac{4\cdot2}{9\pi}=\frac{8}{9\pi}\approx0.283\ \text{m/phút}.$$

</div>

## Ứng dụng

**Học máy: bước Newton trong tối ưu.** Tìm cực tiểu của $f$ là tìm nghiệm của $f\'(x)=0$. Áp dụng Newton cho $f\'$:

$$x_{n+1}=x_n-\frac{f'(x_n)}{f''(x_n)} .$$

Ví dụ $f(x)=x-\ln x$ trên $(0,\infty)$: $f\'=1-\tfrac1x$, $f\'\'=\tfrac1{x^2}$, nên $x_{n+1}=2x_n-x_n^2$ và $1-x_{n+1}=(1-x_n)^2$. Từ $x_0=0.5$: $0.75,\ 0.9375,\ 0.99609,\dots\to1$, sai số bình phương lên mỗi bước. So với gradient descent $x_{n+1}=x_n-\eta f\'(x_n)$, bước Newton tự chọn "tốc độ học" $\eta=1/f\'\'(x_n)$. Trong nhiều biến, $f\'\'$ được thay bằng ma trận Hessian (chương 12).

**Kinh tế: chi phí thay đổi theo thời gian.** Chi phí $C(q)=0.01q^2+5q+200$ và sản lượng tăng $10$ đơn vị/tuần. Khi $q=100$: $\dfrac{dC}{dt}=C\'(q)\dfrac{dq}{dt}=(0.02\cdot100+5)\cdot10=70$ (nghìn đồng/tuần).

## Bài tập

**Cơ bản.**

1. Viết công thức lặp Newton tính $\sqrt[3]{5}$ và tính $x_1,x_2$ từ $x_0=2$.
2. Bóng bay hình cầu được bơm với tốc độ 100 cm³/s. Bán kính tăng nhanh bao nhiêu khi $r=5$ cm?

<details markdown="1">
<summary>Đáp án</summary>

1. $f(x)=x^3-5$: $x_{n+1}=x_n-\dfrac{x_n^3-5}{3x_n^2}=\dfrac{2x_n^3+5}{3x_n^2}$. $x_1=\tfrac{21}{12}=1.75$, $x_2\approx1.7109$ (giá trị đúng $1.70998$).
2. $V=\tfrac43\pi r^3$, $\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}$, nên $\dfrac{dr}{dt}=\dfrac{100}{100\pi}=\dfrac1\pi\approx0.318$ cm/s.

</details>

**Trung bình.**

3. Chứng minh lặp Newton cho $f(x)=\tfrac1x-a$ ($a>0$) là $x_{n+1}=x_n(2-ax_n)$: tính $1/a$ chỉ bằng phép nhân và trừ.
4. Một người cao 1.8 m đi ra xa cột đèn cao 6 m với tốc độ 1.2 m/s. Bóng người dài ra nhanh bao nhiêu? Đầu bóng di chuyển nhanh bao nhiêu?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $f\'(x)=-\tfrac1{x^2}$, $x_{n+1}=x_n+x_n^2\left(\tfrac1{x_n}-a\right)=2x_n-ax_n^2$.
4. Gọi $x$ là khoảng cách đến cột, $s$ là chiều dài bóng. Tam giác đồng dạng: $\dfrac{s}{1.8}=\dfrac{x+s}{6}$, nên $s=\tfrac37x$. $\dfrac{ds}{dt}=\tfrac37\cdot1.2\approx0.514$ m/s. Đầu bóng ở vị trí $x+s$, tốc độ $1.2+0.514\approx1.714$ m/s, không phụ thuộc $x$.
{: start="3"}

</details>

**Nâng cao.**

5. Với $f(x)=\arctan x$, thử Newton từ $x_0=1$ và $x_0=1.5$. Hiện tượng gì xảy ra?
6. Áp dụng Newton cho $f(x)=x^2$ (nghiệm kép $r=0$). Chứng minh $x_{n+1}=x_n/2$. Vì sao định lý 1 không áp dụng được? Đề xuất một sửa đổi cho nghiệm bội $m$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $x_{n+1}=x_n-(1+x_n^2)\arctan x_n$. Từ $x_0=1$: $x_1\approx-0.571$, $x_2\approx0.117$, $x_3\approx-0.001$, hội tụ về 0. Từ $x_0=1.5$: $x_1\approx-1.694$, $x_2\approx2.321$, dãy đổi dấu và $\lvert x_n\rvert$ tăng, phân kỳ. Ngưỡng chuyển là $x_0\approx1.39$.
6. $x_n-\dfrac{x_n^2}{2x_n}=\dfrac{x_n}2$: hội tụ tuyến tính. Định lý 1 cần $f\'(r)\ne0$. Với nghiệm bội $m$, dùng $x_{n+1}=x_n-m\dfrac{f(x_n)}{f\'(x_n)}$ (với $f=x^2$, $m=2$ cho nghiệm đúng sau một bước).
{: start="5"}

</details>

## Bài tập tổng hợp Demidovich (Chương 3)

Tuyển chọn $10$ bài tập Khảo sát hàm số và Cực trị từ Demidovich (Chương 3, §1–§4):

1. Tìm cực trị của $y = x - 2\sin x$ trên $[0, 2\pi]$.
2. Tìm cực trị của $y = x^2 e^{-x}$.
3. Tìm GTLN và GTNN của $y = \sin^4 x + \cos^4 x$.
4. Tìm điểm uốn và khoảng lồi/lõm của đường cong $y = e^{-x^2}$.
5. Tìm tiệm cận xiên của $y = \dfrac{x^3}{x^2 + 1}$.
6. Tìm tiệm cận của $y = \sqrt{x^2 + 2x}$.
7. Chứng minh $e^x > 1 + x$ với mọi $x \ne 0$.
8. Chứng minh $x - \dfrac{x^2}{2} < \ln(1 + x) < x$ với mọi $x > 0$.
9. Trong các hình chữ nhật nội tiếp đường tròn bán kính $R$, tìm hình có diện tích lớn nhất.
10. Chia số dương $a$ thành hai phần sao cho tích của một phần với bình phương phần kia lớn nhất.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 3)</summary>

1. $y' = 1 - 2\cos x = 0 \implies$ cực tiểu tại $\tfrac{\pi}{3}$, cực đại tại $\tfrac{5\pi}{3}$.
2. Cực tiểu tại $x = 0$ ($y = 0$); cực đại tại $x = 2$ ($y = 4e^{-2}$).
3. $y = 1 - \tfrac{1}{2}\sin^2 2x \implies \max = 1$, $\min = \tfrac{1}{2}$.
4. $y'' = (4x^2 - 2)e^{-x^2} \implies$ điểm uốn $x = \pm\tfrac{1}{\sqrt{2}}$.
5. $y = x - \dfrac{x}{x^2+1} \implies$ tiệm cận xiên $y = x$.
6. $y = x + 1$ khi $x \to +\infty$; $y = -x - 1$ khi $x \to -\infty$.
7. $f(x) = e^x - 1 - x$ có cực tiểu duy nhất $f(0) = 0$.
8. Xét đạo hàm hai hiệu trên $(0, \infty)$.
9. Hình vuông cạnh $R\sqrt{2}$, diện tích $2R^2$.
10. Tối đa hoá $x(a-x)^2 \implies x = \dfrac{a}{3}$, phần kia $\dfrac{2a}{3}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Newton: $x_{n+1}=x_n-f(x_n)/f\'(x_n)$, là nghiệm của tiếp tuyến.
- Gần nghiệm đơn, sai số bước sau tỉ lệ với bình phương sai số bước trước: số chữ số đúng gần gấp đôi mỗi bước.
- Newton có thể thất bại khi $f\'$ gần 0, khi xuất phát xa nghiệm, hoặc khi $f\'(r)$ không tồn tại; nghiệm bội chỉ hội tụ tuyến tính.
- Tốc độ liên quan: viết hệ thức đúng mọi lúc, đạo hàm theo $t$, rồi mới thay số.
- Tối ưu: Newton cho $f\'$ là $x_{n+1}=x_n-f\'(x_n)/f\'\'(x_n)$.
</div>
