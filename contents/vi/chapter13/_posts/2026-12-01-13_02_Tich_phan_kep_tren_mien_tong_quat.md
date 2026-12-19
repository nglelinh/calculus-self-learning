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

- mô tả miền phẳng tổng quát dưới dạng **miền loại I** ($y$ kẹp giữa hai đồ thị) hoặc **miền loại II** ($x$ kẹp giữa hai đồ thị);
- xác định chính xác cận tích phân từ hình vẽ miền $D$;
- đảo thứ tự lấy tích phân để giải những tích phân mà lớp trong không có nguyên hàm sơ cấp;
- tính diện tích miền phẳng và xác suất đồng thời của hai biến ngẫu nhiên.

</div>

## 1. Bài toán mở đầu: Tích phân "bất khả thi" nếu đi sai hướng

Hãy thử tính tích phân lặp sau:

$$I = \int_0^1 \int_x^1 \sin(y^2)\,dy\,dx.$$

Nếu bạn cố gắng tính thẳng lớp trong $\int_x^1 \sin(y^2)\,dy$, bạn lập tức bế tắc vì $\sin(y^2)$ **không có nguyên hàm sơ cấp**!

**Câu hỏi:** Chẳng lẽ tích phân này không tính được bằng tay? Điều gì xảy ra nếu ta vẽ miền lấy tích phân trên mặt phẳng $Oxy$ và đổi sang quét theo $x$ trước, theo $y$ sau?

## 2. Trực giác và Khám phá: Quét miền bằng tia dọc hoặc tia ngang

![Tích phân kép trên miền tổng quát loại I]({{ site.baseurl }}/img/chapter13/13_02_general_region_slicing.svg)
*Trên miền loại I, cận trong chạy từ đường dưới $y = g_1(x)$ đến đường trên $y = g_2(x)$, rồi $x$ quét từ $a$ đến $b$.*

Miền thực tế hiếm khi là hình chữ nhật: chúng có thể là tam giác, hình trăng khuyết giữa hai parabol, hay vùng $X < Y$ trong xác suất. Để đặt cận trên một miền $D$ bất kỳ, ta tưởng tượng dùng một tia laser quét qua $D$:
- **Miền loại I (quét tia dọc):** Cố định $x \in [a, b]$, kẻ đường thẳng đứng từ dưới lên: tia đi vào miền tại $y = g_1(x)$ và thoát khỏi miền tại $y = g_2(x)$.
- **Miền loại II (quét tia ngang):** Cố định $y \in [c, d]$, kẻ đường nằm ngang từ trái sang phải: tia đi vào tại $x = h_1(y)$ và thoát ra tại $x = h_2(y)$.

{% include interactive-frame.html path="interactives/chapter13/double-integral.html" title="Cận của tích phân kép và đổi thứ tự" description="Kéo đường cắt dọc hoặc ngang để đọc cận trong; hai thứ tự cho cùng kết quả." height="700px" %}

### Video ngắn: Tích phân kép trên miền tổng quát

{% include reel.html src="calc-1302-double-integral-general.mp4" caption="Quét miền loại I và loại II, vẽ hình miền D để đổi thứ tự lấy tích phân theo định lý Fubini giúp giải gọn tích phân e^(x²) trong hai dòng (video có lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-1302-swap-order-double.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Quy trình 3 bước đổi thứ tự tích phân kép để giải cứu ∫₀¹∫ₓ¹ e^(y²) dy dx thành (e − 1)/2, kèm mẹo nhận diện sin(y)/y, cos(x²) và √(1 + x³) (khoảng 3 phút 4 giây)." %}

## 3. Định nghĩa và Định lý Fubini cho miền tổng quát

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Miền **loại I**: $D=\lbrace a\le x\le b,\ g_1(x)\le y\le g_2(x)\rbrace$. Miền **loại II**: $D=\lbrace c\le y\le d,\ h_1(y)\le x\le h_2(y)\rbrace$. Với $f$ xác định trên $D$, ta mở rộng $\tilde f$ bằng $f$ trên $D$ và bằng $0$ bên ngoài $D$ trên một hình chữ nhật $R \supset D$, rồi đặt $\iint_D f\,dA = \iint_R \tilde f\,dA$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Fubini trên miền loại I & II).** Nếu $f$ liên tục trên miền loại I với $g_1, g_2$ liên tục thì

$$\iint_Df\,dA=\int_a^b\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\,dx,$$

và tương tự cho miền loại II.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Áp dụng định lý Fubini (bài 13_01) cho $\tilde f$ trên $R=[a,b]\times[c,d]$: với $x$ cố định, $\tilde f(x,\cdot)$ bằng $f(x,\cdot)$ trên $[g_1(x),g_2(x)]$ và bằng $0$ bên ngoài, nên tích phân trong đúng bằng $\int_{g_1(x)}^{g_2(x)}f\,dy$. Hai đường biên $y=g_k(x)$ chỉ là các đường cong có diện tích $0$ nên không làm thay đổi tính khả tích của $\tilde f$.
</div>

## 4. Tính toán và Giải quyết bài toán mở đầu

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giữa hai parabol).** Tính $\iint_D(x+2y)\,dA$ với $D$ giới hạn bởi $y=2x^2$ và $y=1+x^2$.
Hai đường cắt nhau tại $x=\pm 1$, và $1+x^2\ge 2x^2$ trên $[-1,1]$:

$$\int_{-1}^1\int_{2x^2}^{1+x^2}(x+2y)\,dy\,dx=\int_{-1}^1\big(-3x^4-x^3+2x^2+x+1\big)dx=-\frac65+\frac43+2=\frac{32}{15}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đảo thứ tự giải bài toán mở đầu).** Xét $I = \int_0^1\int_x^1\sin(y^2)\,dy\,dx$.
Cận ban đầu mô tả miền tam giác: $0 \le x \le 1$ và $x \le y \le 1$, tức tập hợp $0 \le x \le y \le 1$. Viết lại theo **loại II** ($0 \le y \le 1$, $0 \le x \le y$):

$$\int_0^1\int_0^y\sin(y^2)\,dx\,dy=\int_0^1 y\sin(y^2)\,dy=\frac{1-\cos 1}{2}\approx 0.2298.$$

Nhờ đảo thứ tự, biến $y$ thừa số xuất hiện tự nhiên để lấy nguyên hàm $\sin(y^2)$!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Diện tích miền phẳng).** Diện tích miền $D$ chính là $\iint_D 1\,dA$. Miền giữa $y=x^2$ và $y=x$ có diện tích $\int_0^1(x-x^2)\,dx=\tfrac16$.
</div>


**Ví dụ 4 (Miền phải tách làm hai nếu quét sai hướng).** Tính $\iint_D x\,dA$, trong đó $D$ là miền phẳng bị chặn bởi đường thẳng $y = x - 1$ và parabol $y^2 = 2x + 6$.

- **Bước 1 — Tìm giao điểm.** Từ $y = x - 1$ suy ra $x = y + 1$. Thế vào $y^2 = 2x + 6$:
  $$y^2 = 2(y + 1) + 6 = 2y + 8 \implies y^2 - 2y - 8 = 0 \implies (y - 4)(y + 2) = 0.$$
  Hai giao điểm là $A(-1, -2)$ và $B(5, 4)$.
- **Bước 2 — Chọn tia quét thông minh.** Nếu quét **tia dọc** ($dy\,dx$), từ $x = -3$ đến $x = -1$ miền bị chặn giữa hai nhánh parabol $y = \pm\sqrt{2x+6}$, còn từ $x = -1$ đến $x = 5$ lại bị chặn giữa $y = x - 1$ và $y = \sqrt{2x+6}$ — phải tách thành **hai** tích phân! Ngược lại, nếu quét **tia ngang** ($dx\,dy$), với mọi $y \in [-2, 4]$ tia luôn đi vào parabol $x = \tfrac{1}{2}y^2 - 3$ và đi ra đường thẳng $x = y + 1$. Chỉ cần **một** tích phân duy nhất!
- **Bước 3 — Đặt cận và tính từng bước:**
  $$\iint_D x\,dA = \int_{-2}^{4} \int_{\frac{1}{2}y^2 - 3}^{y + 1} x\,dx\,dy = \int_{-2}^{4} \left[\frac{x^2}{2}\right]_{\frac{1}{2}y^2 - 3}^{y + 1} dy.$$
  Tính hiệu bình phương (rút $\tfrac{1}{2}$ ra ngoài):
  $$\begin{aligned}
  \frac{1}{2}\int_{-2}^{4}\left[(y+1)^2 - \left(\frac{1}{2}y^2 - 3\right)^2\right]dy
  &= \frac{1}{2}\int_{-2}^{4}\left(-\frac{1}{4}y^4 + 4y^2 + 2y - 8\right)dy \\
  &= \frac{1}{2}\left[-\frac{y^5}{20} + \frac{4y^3}{3} + y^2 - 8y\right]_{-2}^{4} = \frac{1}{2}\cdot\frac{36}{5} = \frac{18}{5}.
  \end{aligned}$$
  *(Mẹo kiểm tra nhanh: thử đặt $f = 1$ để tính diện tích $D$, ta được $\int_{-2}^4 (y + 4 - \tfrac{1}{2}y^2)\,dy = 18$. Vì phần parabol nhô sang trái tới $x = -3$, trung bình hoành độ $\bar{x} = \frac{18/5}{18} = 0{,}2$ nằm gọn trong $[-3, 5]$ — hoàn toàn hợp lý!)*

**Ví dụ 5 (Đảo thứ tự tích phân có chứa hàm $e^{x^2}$).** Tính $J = \int_0^1 \int_{2y}^{2} e^{x^2}\,dx\,dy$.

- **Bước 1 — Đọc miền $D$ từ cận.** Cận gốc nói: $0 \le y \le 1$ và $2y \le x \le 2$. Vẽ tam giác với ba đỉnh $(0,0)$, $(2,0)$, $(2,1)$ (cạnh xiên là $x = 2y$, tức $y = x/2$).
- **Bước 2 — Đổi sang quét tia dọc.** Khi $x$ chạy từ $0$ đến $2$, tia dọc đi vào tại đáy $y = 0$ và thoát ra tại cạnh xiên $y = x/2$.
- **Bước 3 — Tính tích phân mới:**
  $$J = \int_0^2 \int_0^{x/2} e^{x^2}\,dy\,dx = \int_0^2 \frac{x}{2}\,e^{x^2}\,dx.$$
  Đặt $u = x^2 \implies du = 2x\,dx \implies \frac{x}{2}\,dx = \frac{1}{4}\,du$. Khi $x = 0$ thì $u = 0$; khi $x = 2$ thì $u = 4$:
  $$J = \frac{1}{4}\int_0^4 e^u\,du = \frac{e^4 - 1}{4}.$$

### Cạm bẫy thường gặp khi làm bài
- **Cận ngoài chứa biến:** Tích phân kép xác định luôn cho ra **một con số**, vì vậy cận của dấu tích phân **ngoài cùng** bắt buộc phải là **hằng số**.
- **Đảo thứ tự mà quên đảo cận:** Không bao giờ được đổi $\int_0^1\int_x^1 f\,dy\,dx$ thành $\int_x^1\int_0^1 f\,dx\,dy$! Bắt buộc phải vẽ miền $D$ rồi đọc lại cận từ đầu.
- **Đặt nhầm "đường vào" và "đường ra":** Trên miền loại I, cận dưới là đường nằm **thấp hơn**; trên miền loại II, cận dưới là đường nằm **bên trái**. Nếu kết quả diện tích $\iint_D 1\,dA$ ra số âm thì gần như chắc chắn bạn đã viết ngược hai cận.

## 5. Ứng dụng: Xác suất của cặp biến ngẫu nhiên

Nếu $(X,Y)$ có hàm mật độ xác suất đồng thời $p(x,y) \ge 0$ ($\iint_{\mathbb{R}^2} p\,dA = 1$), thì xác suất rơi vào biến cố $D$ là $P\big((X,Y)\in D\big)=\iint_D p\,dA$:

- **$X, Y$ độc lập, phân bố đều trên $[0,1]$** ($p=1$ trên $[0,1]^2$): $P(Y\le X^2)=\int_0^1 x^2\,dx=\tfrac13$.
- **Thời gian chờ $X, Y$ độc lập, phân phối mũ** ($p=e^{-x-y}$ với $x,y\ge 0$):
  $$P(X<Y)=\int_0^\infty\int_x^\infty e^{-x-y}\,dy\,dx=\int_0^\infty e^{-2x}\,dx=\frac12,$$
  khớp hoàn toàn với trực giác đối xứng giữa $X$ và $Y$.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\iint_D xy\,dA$ với $D$ là tam giác $0\le y\le x\le 1$.
2. Tính diện tích miền giới hạn bởi $y=x^2$ và $y=2x$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\int_0^1 x\cdot\tfrac{x^2}2\,dx=\tfrac18$.
2. $\int_0^2(2x-x^2)\,dx=\tfrac43$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\int_0^1\int_{\sqrt y}^1 e^{x^3}\,dx\,dy$ bằng cách vẽ miền và đảo thứ tự lấy tích phân.
4. Tính $\int_0^2\int_{y/2}^1 e^{x^2}\,dx\,dy$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Miền $0\le y\le x^2$, $0\le x\le 1$: $\int_0^1 x^2 e^{x^3}\,dx=\tfrac{e-1}3$.
4. Miền $0\le y\le 2x$, $0\le x\le 1$: $\int_0^1 2x e^{x^2}\,dx=e-1$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính thể tích tứ diện $x,y,z\ge 0$, $x+y+z\le 1$ bằng tích phân kép của hàm $1-x-y$.
6. $X, Y$ độc lập, phân bố đều trên $[0,1]$. Tính $P(X+Y\le 1)$ và $P(XY\le \tfrac12)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\int_0^1\int_0^{1-x}(1-x-y)\,dy\,dx=\int_0^1\tfrac{(1-x)^2}2\,dx=\tfrac16$.
6. $\tfrac12$. $P(XY>\tfrac12)=\int_{1/2}^1\big(1-\tfrac1{2x}\big)dx=\tfrac12-\tfrac{\ln 2}2 \implies P(XY\le\tfrac12)=\tfrac12+\tfrac{\ln 2}2\approx 0.847$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Cho miền $D$ giới hạn bởi $y = x^2$ và $y = 2 - x^2$. Viết $D$ theo loại I chỉ cần **một** tích phân lặp, nhưng viết theo loại II lại phải tách thành **hai** tích phân. Hãy vẽ miền $D$ để giải thích vì sao!
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Giao điểm tại $(-1, 1)$ và $(1, 1)$. Quét dọc (loại I) luôn đi vào ở $y = x^2$ và ra ở $y = 2 - x^2$ trên cả $[-1, 1]$. Quét ngang (loại II) đổi công thức biên tại $y = 1$: với $y \in [0, 1]$ bị chặn bởi $\pm\sqrt{y}$, còn với $y \in [1, 2]$ bị chặn bởi $\pm\sqrt{2-y}$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy thử kiểm tra điều gì xảy ra khi đổi thứ tự tích phân có cận biến thiên trên một miền không lồi (ví dụ hình vành khuyên hoặc hình chữ L): tại sao việc vẽ hình luôn là bước bắt buộc thay vì đổi cận cơ học?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tính $\iint_D(x+2y)\,dA$ với $D$ giới hạn bởi parabol $y=x^2$ và đường thẳng $y=x+2$.
10. Đổi thứ tự lấy tích phân của $\int_0^1\int_{x^2}^{2-x}f(x,y)\,dy\,dx$.
11. Tính $\int_0^1\int_y^1\dfrac{\sin x}{x}\,dx\,dy$ bằng cách đổi thứ tự lấy tích phân.
12. Tính $\iint_D\dfrac xy\,dA$ với $D$ giới hạn bởi $y=x$, $y=2x$, $x=1$, $x=2$.
13. Tính $\iint_D(x^2+y^2)\,dA$ với $D$ là miền giới hạn bởi hai parabol $y=x^2$ và $x=y^2$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $\dfrac{333}{20}$.
10. $\int_0^1\int_0^{\sqrt y}f(x,y)\,dx\,dy+\int_1^2\int_0^{2-y}f(x,y)\,dx\,dy$.
11. $1-\cos 1$.
12. $\tfrac32\ln 2$.
13. $\dfrac{6}{35}$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Miền loại I / loại II:** quét tia dọc (cận $y$ theo $x$) hoặc tia ngang (cận $x$ theo $y$).
- **Quy tắc đặt cận:** luôn vẽ miền $D$ để thấy đường vào và đường ra của tia quét.
- **Đảo thứ tự:** vũ khí chính để tính các tích phân không có nguyên hàm sơ cấp ở lớp trong.
- **Ứng dụng:** diện tích phẳng và xác suất của cặp biến ngẫu nhiên $(X, Y)$.
</div>
