---
layout: post
title: "Tích phân kép trên miền tổng quát"
chapter: '13'
order: 2
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Miền loại I và loại II, xác định cận từ hình vẽ, đảo thứ tự lấy tích phân để tính được tích phân không có nguyên hàm sơ cấp; diện tích và xác suất của cặp biến ngẫu nhiên."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- mô tả miền phẳng dạng loại I ($y$ giữa hai đồ thị) hoặc loại II ($x$ giữa hai đồ thị);
- xác định cận từ hình vẽ và tính tích phân lặp;
- đảo thứ tự lấy tích phân;
- tính xác suất của cặp biến ngẫu nhiên.

</div>

## Vì sao cần bài này

Miền thực tế hiếm khi là hình chữ nhật: tấm hình tam giác, vùng giữa hai đường cong, sự kiện $X<Y$. Ta cần cách đặt cận, và đôi khi đổi thứ tự lấy tích phân biến một tích phân không tính được thành dễ dàng.

## Miền loại I và loại II

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Miền **loại I**: $D=\lbrace a\le x\le b,\ g_1(x)\le y\le g_2(x)\rbrace$. Miền **loại II**: $D=\lbrace c\le y\le d,\ h_1(y)\le x\le h_2(y)\rbrace$. Với $f$ xác định trên $D$, đặt $\iint_Df\,dA=\iint_R\tilde f\,dA$, với $R\supset D$ là hình chữ nhật và $\tilde f$ bằng $f$ trên $D$, bằng 0 ngoài $D$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f$ liên tục trên miền loại I với $g_1$, $g_2$ liên tục thì

$$\iint_Df\,dA=\int_a^b\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\,dx,$$

và tương tự cho miền loại II.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Áp dụng Fubini cho $\tilde f$ trên $R=[a,b]\times[c,d]$: với $x$ cố định, $\tilde f(x,\cdot)$ bằng $f(x,\cdot)$ trên $[g_1(x),g_2(x)]$ và bằng 0 ngoài đó, nên tích phân trong là $\int_{g_1(x)}^{g_2(x)}f\,dy$. Hàm $\tilde f$ chỉ gián đoạn trên hai đồ thị $y=g_k(x)$, là các tập có diện tích 0; định lý Fubini vẫn đúng trong trường hợp này (chứng minh trong giáo trình giải tích thực).
</div>

**Cách đặt cận (loại I).** Vẽ miền. Cố định một $x$, kẻ đường thẳng đứng xuyên miền: nó vào miền tại $y=g_1(x)$ và ra tại $y=g_2(x)$. Rồi cho $x$ chạy từ giá trị nhỏ nhất tới lớn nhất trên miền.

{% include interactive-frame.html path="interactives/chapter13/double-integral.html" title="Cận của tích phân kép và đổi thứ tự" description="Kéo đường cắt dọc hoặc ngang để đọc cận trong; hai thứ tự cho cùng kết quả." height="700px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $\iint_D(x+2y)\,dA$, $D$ là miền giữa $y=2x^2$ và $y=1+x^2$. Hai đường cắt nhau tại $x=\pm1$, và $1+x^2\ge2x^2$ trên $[-1,1]$:

$$\int_{-1}^1\int_{2x^2}^{1+x^2}(x+2y)\,dy\,dx=\int_{-1}^1\big(-3x^4-x^3+2x^2+x+1\big)dx=-\frac65+\frac43+2=\frac{32}{15}.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đảo thứ tự).** $\int_0^1\int_x^1\sin(y^2)\,dy\,dx$: $\sin(y^2)$ không có nguyên hàm sơ cấp. Miền là tam giác $0\le x\le y\le1$; viết lại loại II:

$$\int_0^1\int_0^y\sin(y^2)\,dx\,dy=\int_0^1y\sin(y^2)\,dy=\frac{1-\cos1}2\approx0.2298.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Diện tích).** Diện tích miền $D$ là $\iint_D1\,dA$. Miền giữa $y=x^2$ và $y=x$: $\int_0^1(x-x^2)\,dx=\tfrac16$.
</div>

## Ứng dụng: xác suất của cặp biến ngẫu nhiên

Nếu $(X,Y)$ có mật độ đồng thời $p(x,y)$ thì $P\big((X,Y)\in D\big)=\iint_Dp\,dA$.

- $X$, $Y$ độc lập, đều trên $[0,1]$ ($p=1$ trên hình vuông): $P(Y\le X^2)=\int_0^1x^2\,dx=\tfrac13$.
- Thời gian chờ hai sự kiện $X$, $Y$ độc lập, phân phối mũ, $p=e^{-x-y}$ với $x,y\ge0$: $P(X<Y)=\int_0^\infty\int_x^\infty e^{-x-y}\,dy\,dx=\int_0^\infty e^{-2x}\,dx=\tfrac12$, như tính đối xứng dự đoán.

## Bài tập

**Cơ bản.**

1. $\iint_Dxy\,dA$ với $D$ là tam giác $0\le y\le x\le1$.
2. Diện tích miền giữa $y=x^2$ và $y=2x$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\int_0^1x\cdot\tfrac{x^2}2\,dx=\tfrac18$.
2. $\int_0^2(2x-x^2)\,dx=\tfrac43$.

</details>

**Trung bình.**

3. Tính $\int_0^1\int_{\sqrt y}^1e^{x^3}\,dx\,dy$ bằng cách đảo thứ tự.
4. Tính $\int_0^2\int_{y/2}^1e^{x^2}\,dx\,dy$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Miền $0\le y\le x^2$, $0\le x\le1$: $\int_0^1x^2e^{x^3}\,dx=\tfrac{e-1}3$.
4. Miền $0\le y\le2x$, $0\le x\le1$: $\int_0^12xe^{x^2}\,dx=e-1$.
{: start="3"}

</details>

**Nâng cao.**

5. Tính thể tích tứ diện $x,y,z\ge0$, $x+y+z\le1$ bằng tích phân kép của $1-x-y$.
6. $X$, $Y$ độc lập, đều trên $[0,1]$. Tính $P(X+Y\le1)$ và $P(XY\le\tfrac12)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\int_0^1\int_0^{1-x}(1-x-y)\,dy\,dx=\int_0^1\tfrac{(1-x)^2}2\,dx=\tfrac16$.
6. $\tfrac12$. $P(XY>\tfrac12)=\int_{1/2}^1\big(1-\tfrac1{2x}\big)dx=\tfrac12-\tfrac{\ln2}2$, nên $P(XY\le\tfrac12)=\tfrac12+\tfrac{\ln2}2\approx0.847$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tính $\iint_D(x+2y)\,dA$ với $D$ giới hạn bởi parabol $y=x^2$ và đường thẳng $y=x+2$.
8. Đổi thứ tự lấy tích phân của $\int_0^1\int_{x^2}^{2-x}f(x,y)\,dy\,dx$.
9. Tính $\int_0^1\int_y^1\dfrac{\sin x}{x}\,dx\,dy$ bằng cách đổi thứ tự lấy tích phân.
10. Tính $\iint_D\dfrac xy\,dA$ với $D$ giới hạn bởi $y=x$, $y=2x$, $x=1$, $x=2$.
11. Tính $\iint_D(x^2+y^2)\,dA$ với $D$ là miền giới hạn bởi hai parabol $y=x^2$ và $x=y^2$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Giao điểm $x=-1,2$: $\int_{-1}^2\int_{x^2}^{x+2}(x+2y)\,dy\,dx=\int_{-1}^2\big(x(x+2-x^2)+(x+2)^2-x^4\big)\,dx=\dfrac{333}{20}$.
8. Chia $y$ thành hai khoảng: $\int_0^1\int_0^{\sqrt y}f(x,y)\,dx\,dy+\int_1^2\int_0^{2-y}f(x,y)\,dx\,dy$.
9. Miền $0\le y\le x\le1$: $\int_0^1\int_0^x\tfrac{\sin x}{x}\,dy\,dx=\int_0^1\sin x\,dx=1-\cos1$.
10. $\int_1^2\int_x^{2x}\tfrac xy\,dy\,dx=\int_1^2 x\ln2\,dx=\tfrac32\ln2$.
11. Miền $0\le x\le1$, $x^2\le y\le\sqrt x$: $\int_0^1\big(x^2(\sqrt x-x^2)+\tfrac{x^{3/2}-x^6}{3}\big)\,dx=\dfrac{6}{35}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Miền loại I: $y$ chạy giữa hai đồ thị theo $x$; loại II ngược lại.
- Đặt cận bằng cách kẻ đường cắt xuyên miền.
- Đảo thứ tự có thể biến tích phân không tính được thành dễ.
- Xác suất của $(X,Y)$ là tích phân kép của mật độ đồng thời.
</div>
