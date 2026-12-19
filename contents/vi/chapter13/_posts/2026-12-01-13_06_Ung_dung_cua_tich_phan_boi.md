---
layout: post
title: "Ứng dụng của tích phân bội"
chapter: '13'
order: 6
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Khối lượng, trọng tâm, mômen quán tính của tấm phẳng; mật độ đồng thời, xác suất và kỳ vọng nhiều biến; chứng minh tích phân Gauss bằng toạ độ cực và chuẩn hoá phân phối chuẩn hai chiều."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tính khối lượng, trọng tâm và mômen quán tính của tấm phẳng có mật độ thay đổi;
- tính xác suất và kỳ vọng từ hàm mật độ xác suất đồng thời $p(x, y)$;
- chứng minh công thức tích phân Gauss $\int_0^\infty e^{-x^2}dx=\tfrac{\sqrt\pi}{2}$ bằng kỹ thuật nâng lên hai chiều và tọa độ cực;
- hiểu cách chuẩn hóa phân phối chuẩn hai chiều.

</div>

## 1. Bài toán mở đầu: Tích phân "bất khả thi" lại giải được khi nâng lên 2D!

Ở bài 04_05 và 05_06, ta đã gặp tích phân nổi tiếng nhất của xác suất – thống kê:

$$I = \int_0^\infty e^{-x^2}\,dx.$$

Hàm $e^{-x^2}$ **không có nguyên hàm sơ cấp** — mọi kỹ thuật đổi biến hay từng phần một chiều đều bó tay! Vậy làm sao các nhà toán học tìm ra chính xác giá trị $\dfrac{\sqrt{\pi}}{2}$ mà không cần xấp xỉ số?

**Câu hỏi:** Điều gì xảy ra nếu ta bình phương $I$ lên thành tích hai tích phân một chiều, biến nó thành tích phân kép trên góc phần tư mặt phẳng $\mathbb{R}^2$, rồi xoay bằng tọa độ cực?

## 2. Ứng dụng Cơ học: Khối lượng, Trọng tâm và Mômen quán tính

![Tính tích phân Gauss bằng bình phương lên tọa độ cực]({{ site.baseurl }}/img/chapter13/13_06_multiple_integral_apps.svg)
*Bình phương tích phân Gauss 1D thành tích phân kép trên $\mathbb{R}^2$ rồi chuyển sang tọa độ cực $r\,dr\,d\theta$ cho ngay $I^2 = \pi \Rightarrow I = \sqrt{\pi}$.*

Tấm phẳng chiếm miền $D$ với mật độ khối lượng $\rho(x,y)$ có:

$$m=\iint_D\rho\,dA,\qquad\bar x=\frac1m\iint_D x\rho\,dA,\qquad\bar y=\frac1m\iint_D y\rho\,dA,\qquad I_0=\iint_D(x^2+y^2)\rho\,dA.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tấm tam giác không đồng chất).** Tấm tam giác có các đỉnh $(0,0)$, $(1,0)$, $(0,2)$ với mật độ $\rho=1+3x+y$. Miền $0\le x\le 1$, $0\le y\le 2-2x$:

$$m=\int_0^1\int_0^{2-2x}(1+3x+y)\,dy\,dx=\frac83,\qquad\bar x=\frac38,\qquad\bar y=\frac{11}{16}.$$

*(Kiểm chứng số bằng tổng Riemann trên lưới $2000\times 2000$ cho $2.6676$, $0.3750$, $0.6877$.)* Trọng tâm hình học của tam giác là $(\tfrac13,\tfrac23)$; mật độ tăng về phía $x, y$ lớn đã kéo trọng tâm lệch về $(\tfrac38, \tfrac{11}{16})$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nửa đĩa đồng chất).** Nửa đĩa $x^2+y^2\le R^2$, $y\ge 0$: do đối xứng trục $Oy$ nên $\bar x=0$, và

$$\bar y=\frac{1}{\pi R^2/2}\int_0^\pi\int_0^R r\sin\theta\cdot r\,dr\,d\theta=\frac{2}{\pi R^2}\cdot\frac{R^3}{3}\cdot 2=\frac{4R}{3\pi}.$$
</div>

### Video ngắn: Ứng dụng của tích phân bội

{% include reel.html src="calc-1306-multiple-integral-apps.mp4" caption="Tính khối lượng, tọa độ trọng tâm, mômen quán tính trong cơ học và kỳ vọng của hàm mật độ đồng thời trong xác suất bằng tích phân bội (video có lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-1306-multiple-integral-prob-phys.mp4" subtitle="calc-1306-multiple-integral-prob-phys.vtt" caption="Bảng quy đổi vàng giữa Cơ học (khối lượng, trọng tâm, mô men quán tính) và Xác suất (mật độ đồng thời, kỳ vọng, phương sai) bằng tích phân bội (video có lời thuyết minh, khoảng 3 phút 3 giây)." %}

## 3. Ứng dụng Xác suất: Mật độ đồng thời và Kỳ vọng

Nếu cặp biến ngẫu nhiên $(X,Y)$ có hàm mật độ đồng thời $p(x,y)\ge 0$ ($\iint_{\mathbb{R}^2} p\,dA=1$) thì $P((X,Y)\in D)=\iint_D p\,dA$ và kỳ vọng $E[g(X,Y)]=\iint_{\mathbb{R}^2} g(x,y)p(x,y)\,dA$.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho $p(x,y)=4xy$ trên $[0,1]^2$ (bằng $0$ ngoài hình vuông).
- Kiểm tra chuẩn hóa: $\iint_{[0,1]^2} 4xy\,dA=4\cdot\tfrac12\cdot\tfrac12=1$.
- Kỳ vọng: $E[X]=\iint_{[0,1]^2} x\cdot 4xy\,dA=4\cdot\tfrac13\cdot\tfrac12=\tfrac23$.
- Xác suất: $P(X+Y\le 1)=\int_0^1\int_0^{1-x}4xy\,dy\,dx=\int_0^1 2x(1-x)^2\,dx=\tfrac16$.
</div>

## 4. Tích phân Gauss: Giải bài toán mở đầu

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tích phân Gauss).** $\displaystyle\int_0^\infty e^{-x^2}dx=\frac{\sqrt\pi}{2}$, suy ra $\displaystyle\int_{-\infty}^\infty e^{-x^2/2}dx=\sqrt{2\pi}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $I(R)=\int_0^R e^{-x^2}dx$; tích phân suy rộng hội tụ (bài 05_05), gọi giới hạn là $I$. Nhờ tính tách biến (bài 13_01),

$$I(R)^2 = \Big(\int_0^R e^{-x^2}dx\Big)\Big(\int_0^R e^{-y^2}dy\Big) = \iint_{S_R} e^{-(x^2+y^2)}dA,$$

với $S_R=[0,R]^2$. Gọi $Q_\rho$ là phần tư hình tròn bán kính $\rho$ trong góc phần tư thứ nhất. Vì $Q_R\subset S_R\subset Q_{R\sqrt 2}$ và hàm dưới dấu tích phân dương, ta kẹp được:

$$\iint_{Q_R}e^{-(x^2+y^2)}dA\le I(R)^2\le\iint_{Q_{R\sqrt 2}}e^{-(x^2+y^2)}dA.$$

Chuyển sang tọa độ cực: $\iint_{Q_\rho}e^{-(x^2+y^2)}dA=\int_0^{\pi/2}\int_0^\rho e^{-r^2}r\,dr\,d\theta=\tfrac\pi 4(1-e^{-\rho^2})$. Khi $R\to\infty$, cả hai đầu mút đều tiến về $\tfrac\pi 4$, nên $I^2=\tfrac\pi 4 \implies I=\tfrac{\sqrt\pi}{2}$.

Công thức thứ hai suy ra từ tính chẵn và phép đổi biến $x=\sqrt 2\,u$.
</div>

Hệ quả đẹp: $\Gamma(\tfrac12)=\sqrt\pi$ (bài 05_06), và mật độ chuẩn hai chiều chuẩn tắc $p(x,y)=\tfrac{1}{2\pi}e^{-(x^2+y^2)/2}$ có tổng xác suất đúng bằng $\tfrac{1}{2\pi}\int_0^{2\pi}\int_0^\infty e^{-r^2/2}r\,dr\,d\theta=1$.

## 5. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tấm $[0,1]^2$ có mật độ $\rho(x,y)=x+y$. Tính khối lượng $m$ và hoành độ trọng tâm $\bar x$.
2. Tìm trọng tâm của phần tư đĩa đồng chất bán kính $R$ trong góc phần tư thứ nhất.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $m=1$, $\bar x=\tfrac13+\tfrac14=\tfrac7{12}$.
2. $\big(\tfrac{4R}{3\pi},\tfrac{4R}{3\pi}\big)$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Cho mật độ đồng thời $p=ce^{-x-2y}$ với $x,y\ge 0$. Tìm hằng số chuẩn hóa $c$ và xác suất $P(X>Y)$.
4. Tính mômen quán tính quanh tâm của đĩa đồng chất bán kính $R$, khối lượng $M$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\int_0^\infty e^{-x}dx\int_0^\infty e^{-2y}dy=\tfrac12 \implies c=2$. $P(X>Y)=\int_0^\infty e^{-x}(1-e^{-2x})\,dx=1-\tfrac13=\tfrac23$.
4. $\tfrac{M}{\pi R^2}\cdot 2\pi\int_0^R r^3 dr=\tfrac12 MR^2$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Với $(X,Y)$ có mật độ chuẩn hai chiều chuẩn tắc $p(x,y)=\tfrac{1}{2\pi}e^{-(x^2+y^2)/2}$, tính $E[X^2+Y^2]$ và $P(X^2+Y^2\le r^2)$.
6. Dùng Định lý 1 để tính $\int_{-\infty}^\infty x^2 e^{-x^2}dx$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Chuyển tọa độ cực: $E[R^2]=\int_0^\infty r^2 e^{-r^2/2}r\,dr=2$; $P(R\le r)=1-e^{-r^2/2}$.
6. Từng phần với $u=x$, $dv=xe^{-x^2}dx$: kết quả $\tfrac12\int_{-\infty}^\infty e^{-x^2}dx=\tfrac{\sqrt\pi}{2}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Trong Ví dụ 3, hai biến ngẫu nhiên $X, Y$ có hàm mật độ $p(x, y) = 4xy$ trên $[0, 1]^2$. Kiểm tra xem $X$ và $Y$ có độc lập với nhau không, và hãy so sánh với trường hợp $p(x, y) = 2$ trên tam giác $x, y \ge 0, x+y \le 1$ (bài 11 Demidovich bên dưới).
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Trên $[0, 1]^2$, $p(x,y) = (2x)(2y)$ tách thành tích $p_X(x)p_Y(y)$ trên miền hình chữ nhật $\implies X, Y$ **độc lập**. Trên tam giác $x+y \le 1$, dù $p(x,y)=2$ là hằng số, miền xác định không phải hình chữ nhật ($X$ lớn ép $Y$ phải nhỏ) $\implies$ **không độc lập**, $\operatorname{Cov}(X,Y) = -1/36 < 0$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong chứng minh Định lý 1, ta kẹp hình vuông $[0, R]^2$ giữa hai hình quạt bán kính $R$ và $R\sqrt{2}$. Điều gì xảy ra nếu ta thử chứng minh theo cách khác: đặt $y = xt$ trong $I^2 = \int_0^\infty\int_0^\infty e^{-(x^2+y^2)}dx\,dy$? Hãy thử tính thử tích phân theo $x$ trước rồi theo $t$!
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tìm khối lượng và trọng tâm $(\bar x,\bar y)$ của bản phẳng $0\le x\le 1$, $0\le y\le 1-x^2$ với mật độ $\rho(x,y)=y$.
10. Tính mômen quán tính $I_z$ quanh trục đối xứng của hình trụ đặc đồng chất bán kính $R$, chiều cao $h$, khối lượng $M$.
11. Tìm trọng tâm của nửa quả cầu đặc đồng chất $x^2+y^2+z^2\le R^2$, $z\ge 0$.
12. Tính mômen quán tính $I_z$ quanh một đường kính của quả cầu đặc đồng chất bán kính $R$, khối lượng $M$.
13. Cho $(X,Y)$ phân bố đều trên tam giác $x,y\ge 0$, $x+y\le 1$. Tính kỳ vọng $E[XY]$ và hiệp phương sai $\operatorname{Cov}(X,Y)$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $m=\dfrac{4}{15}$; $\bar x=\dfrac{5}{16}$; $\bar y=\dfrac{4}{7}$.
10. $\dfrac12 MR^2$.
11. $\bar x=\bar y=0, \bar z=\dfrac{3R}{8}$.
12. $\dfrac25 MR^2$.
13. $E[X]=E[Y]=\tfrac13$, $E[XY]=\dfrac{1}{12} \implies \operatorname{Cov}(X,Y)=-\dfrac{1}{36}$.
{: start="9"}

</details>

## Bài tập tổng hợp Demidovich (Chương 13)

Tuyển chọn $10$ bài tập Tích phân bội hai & bội ba từ Demidovich (Chương 7, §1–§4):

1. Tính $\int_0^1 \int_0^2 (x + y)\,dy\,dx$.
2. Đổi thứ tự lấy tích phân của $\int_0^1 dx \int_x^{\sqrt{x}} f(x, y)\,dy$.
3. Tính $\iint_D xy\,dx\,dy$ với $D$ giới hạn bởi $y = x^2$ và $y = x$.
4. Chuyển sang tọa độ cực tính $\iint_{x^2+y^2 \le R^2} e^{-(x^2+y^2)}\,dx\,dy$.
5. Dùng tích phân kép tính diện tích hình elip $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} \le 1$ bằng phép đổi biến $x = ar\cos\varphi, y = br\sin\varphi$.
6. Tính thể tích miền nằm dưới mặt $z = 4 - x^2 - y^2$ và phía trên $z = 0$.
7. Tính $\iiint_V z\,dx\,dy\,dz$ với $V$ là tứ diện $x, y, z \ge 0$, $x + y + z \le 1$.
8. Chuyển sang tọa độ trụ tính thể tích phần hình cầu $x^2 + y^2 + z^2 \le R^2$ nằm trong hình trụ $x^2 + y^2 \le R x$.
9. Chuyển sang tọa độ cầu tính $\iiint_{x^2+y^2+z^2 \le a^2} \sqrt{x^2+y^2+z^2}\,dx\,dy\,dz$.
10. Tính mômen quán tính $I_O = \iint_{x^2+y^2 \le R^2} (x^2 + y^2)\,dx\,dy$ của đĩa tròn đồng chất (mật độ $1$).

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 13)</summary>

1. $3$.
2. $\int_0^1 dy \int_{y^2}^y f(x, y)\,dx$.
3. $\dfrac{1}{24}$.
4. $\pi(1 - e^{-R^2})$.
5. $\pi a b$.
6. $8\pi$.
7. $\dfrac{1}{24}$.
8. $\tfrac{2}{3}R^3(\pi - \tfrac{4}{3})$.
9. $\pi a^4$.
10. $\dfrac{\pi R^4}{2}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Cơ học:** khối lượng $\iint\rho$, trọng tâm $\tfrac1m\iint x\rho$, mômen quán tính $\iint r^2\rho$.
- **Xác suất:** xác suất và kỳ vọng là tích phân của mật độ đồng thời $p(x,y)$.
- **Tích phân Gauss:** bình phương lên rồi chuyển sang tọa độ cực để thu được $\int_0^\infty e^{-x^2}dx=\tfrac{\sqrt\pi}{2}$.
</div>
