---
layout: post
title: "Đạo hàm của hàm ngược, hàm ẩn, hàm cho bởi tham số"
chapter: '02'
order: 3
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Công thức đạo hàm hàm ngược, đạo hàm của ln, arcsin, arctan; đạo hàm hàm ẩn; đường cong tham số; đạo hàm logarit và độ co giãn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được trực giác hình học *đối xứng qua $y = x$* của công thức đạo hàm hàm ngược $(f^{-1})'(y) = \dfrac{1}{f'(x)}$;
- suy ra đạo hàm của $\ln x$, $\arcsin x$, $\arctan x$, $a^x$, $x^\alpha$ từ hàm ngược;
- tính được $y'$ khi $y$ cho ẩn bởi phương trình $F(x, y) = 0$ hoặc cho bởi tham số $x = x(t)$, $y = y(t)$;
- sử dụng đạo hàm logarit cho các hàm dạng $u(x)^{v(x)}$ và tính độ co giãn của cầu trong kinh tế.

</div>

## 1. Bài toán mở đầu: Khi $y$ không đứng một mình ở vế trái

Cho đến bài trước, mọi quy tắc tính đạo hàm đều giả định ta có công thức tường minh $y = f(x)$. Nhưng trong thực tế, phần lớn đường cong và mô hình tự nhiên lại không viết gọn được như vậy:

1. **Đường tròn và đường cong ẩn:** Phương trình $x^2 + y^2 = 25$ (hoặc lá Descartes $x^3 + y^3 = 6xy$) không biểu diễn một hàm số duy nhất $y = f(x)$, nhưng tại điểm $(3, 4)$ trên đường tròn rõ ràng vẫn có tiếp tuyến.
2. **Chuyển động tham số:** Quỹ đạo của quả bóng ném xiên được mô tả tự nhiên theo thời gian $t$: $x = x(t)$, $y = y(t)$. Làm sao biết độ dốc của quỹ đạo $\dfrac{dy}{dx}$ mà không cần khử $t$?
3. **Hàm ngược và hàm mũ tổng quát:** Các hàm $\ln x$, $\arcsin x$, $\arctan x$ được định nghĩa bằng cách *đảo ngược* $e^y$, $\sin y$, $\tan y$; còn $y = x^x$ thì biến $x$ nằm ở cả cơ số lẫn số mũ.

Làm thế nào tính $\dfrac{dy}{dx}$ trong cả ba tình huống này? Câu trả lời hóa ra đều dựa trên **một ý tưởng duy nhất**: xem $y$ (hoặc $t$) là một hàm ẩn chứa trong phương trình, rồi dùng **quy tắc hàm hợp**.

## 2. Trực giác hình học trước công thức

![Đạo hàm hàm ngược qua đối xứng y = x]({{ site.baseurl }}/img/chapter02/02_03_inverse_implicit.svg)
*Đồ thị $f^{-1}$ là ảnh đối xứng của $f$ qua $y = x$, nên hệ số góc tiếp tuyến tại $(y_0, x_0)$ bằng nghịch đảo $1/f'(x_0)$.*

Hãy nhìn bức tranh hình học của cả ba trường hợp:

1. **Hàm ngược — Lật qua đường chéo $y = x$:** Đồ thị của $f^{-1}$ là ảnh đối xứng của đồ thị $f$ qua đường thẳng $y = x$. Khi lật qua $y = x$, hoành độ và tung độ đổi chỗ cho nhau ($\Delta x \leftrightarrow \Delta y$). Vì thế độ dốc của tiếp tuyến mới là $\dfrac{\Delta x}{\Delta y} = \dfrac{1}{\Delta y / \Delta x}$ — tức **nghịch đảo** độ dốc cũ! Tiếp tuyến càng dốc đứng ở $f$ thì càng thoải ở $f^{-1}$, và tiếp tuyến nằm ngang ở $f$ ($f'(x) = 0$) biến thành tiếp tuyến thẳng đứng ở $f^{-1}$.
2. **Hàm ẩn — Khóa chặt trên đường đồng mức:** Phương trình $F(x, y) = 0$ ràng buộc điểm $(x, y)$ phải nằm trên một đường cong cố định. Nếu $x$ nhúc nhích một chút, $y$ buộc phải dịch theo đúng tỷ lệ $\dfrac{dy}{dx}$ để giữ $F(x, y)$ không đổi bằng $0$.
3. **Đường cong tham số — Tỷ số hai vận tốc:** Một hạt chạy theo tọa độ $(x(t), y(t))$ có vận tốc ngang $x'(t)$ và vận tốc đứng $y'(t)$. Độ dốc của quỹ đạo chính là $\dfrac{\text{tốc độ đi lên}}{\text{tốc độ sang ngang}} = \dfrac{y'(t)}{x'(t)}$.


### Video ngắn: Hàm ngược, hàm ẩn, hàm tham số và đạo hàm logarit

{% include reel.html src="calc-0203-inverse-implicit-parametric.mp4" caption="Hàm ngược, hàm ẩn, hàm tham số và đạo hàm logarit." %}

{% include reel.html src="calc-0203-implicit-parametric-deriv.mp4" caption="Đạo hàm hàm ẩn, hàm tham số, cái bẫy đạo hàm cấp 2 d²y/dx² và kỹ thuật đạo hàm logarit (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 3. Khám phá quy luật qua ví dụ số

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét hàm $y = f(x) = x^3 + x$ trên $\mathbb{R}$. Không dễ giải $x$ theo $y$ bằng căn thức gọn, nhưng ta biết $f(1) = 2$. Bảng giá trị quanh $x = 1$ cho ta:

| $x$ | $0{,}9$ | $0{,}99$ | $1$ | $1{,}01$ | $1{,}1$ |
|---|---|---|---|---|---|
| $y = f(x)$ | $1{,}629$ | $1{,}960299$ | $2$ | $2{,}040301$ | $2{,}431$ |
| $\dfrac{\Delta y}{\Delta x}$ quanh $x=1$ | $3{,}71$ | $3{,}9701$ | — | $4{,}0301$ | $4{,}31$ |
| $\dfrac{\Delta x}{\Delta y}$ quanh $y=2$ | $0{,}2695$ | $0{,}2519$ | — | $0{,}2481$ | $0{,}2320$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Tại $x = 1$, $f'(1) = 3(1)^2 + 1 = 4$. Tỷ số $\dfrac{\Delta x}{\Delta y}$ tiến về giá trị nào khi $y \to 2$?
2. Ta có cần tìm công thức tường minh của $f^{-1}(y)$ để tính $(f^{-1})'(2)$ không?
3. Nếu tại điểm nào đó $f'(x_0) = 0$ (ví dụ $g(x) = x^3$ tại $x_0 = 0$), điều gì xảy ra với $(g^{-1})'(0)$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. $\dfrac{\Delta x}{\Delta y}$ tiến về $\dfrac{1}{4} = 0{,}25$ (trung bình của $0{,}2519$ và $0{,}2481$ là $0{,}2500$).
2. **Không!** Chỉ cần biết $f(1) = 2$ và $f'(1) = 4$, ta có ngay $(f^{-1})'(2) = \dfrac{1}{f'(1)} = \dfrac{1}{4}$.
3. Với $g(x) = x^3$, $g'(0) = 0$. Khi lật qua $y = x$, tiếp tuyến nằm ngang ở $g$ trở thành tiếp tuyến thẳng đứng của $g^{-1}(y) = \sqrt[3]{y}$ tại $y = 0$, nên $(g^{-1})'(0)$ không tồn tại (hữu hạn).

</details>
</div>

## 4. Định lý và công thức chuẩn xác

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Đạo hàm hàm ngược).** Cho $f$ liên tục, đơn điệu ngặt trên một khoảng, khả vi tại $x$ với $f'(x) \ne 0$. Khi đó hàm ngược $f^{-1}$ khả vi tại $y = f(x)$ và:

$$(f^{-1})'(y) = \frac{1}{f'(x)} = \frac{1}{f'(f^{-1}(y))}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Đạo hàm hàm tham số).** Cho đường cong $x = x(t)$, $y = y(t)$ với $x, y$ khả vi theo $t$, $x'$ liên tục gần $t$ và $x'(t) \ne 0$. Khi đó:

$$\frac{dy}{dx} = \frac{y'(t)}{x'(t)}.$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đạo hàm hàm ẩn và đạo hàm logarit).**
- **Hàm ẩn:** Khi $y = y(x)$ được xác định từ phương trình $F(x, y) = 0$, ta lấy đạo hàm hai vế theo $x$ (dùng quy tắc hàm hợp cho mọi biểu thức chứa $y$) rồi giải ra $y'$.
- **Đạo hàm logarit:** Với hàm dạng $y = u(x)^{v(x)}$ ($u > 0$) hoặc tích/thương nhiều thừa số, ta lấy $\ln$ hai vế: $\ln y = v\ln u$, rồi đạo hàm theo $x$:
  $$\frac{y'}{y} = v'\ln u + v\frac{u'}{u}.$$
</div>

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Đặt $g = f^{-1}$; $g$ liên tục trên khoảng ảnh (hàm ngược của hàm liên tục đơn điệu ngặt). Với $k \ne 0$, đặt $h = g(y+k) - g(y)$; vì $g$ đơn ánh nên $h \ne 0$, và $h \to 0$ khi $k \to 0$. Ta có $f(x+h) = y+k$, nên:

$$\frac{g(y+k) - g(y)}{k} = \frac{h}{f(x+h) - f(x)} = \frac{1}{\dfrac{f(x+h) - f(x)}{h}} \xrightarrow{k\to 0} \frac{1}{f'(x)}.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2.** Vì $x'(t) \ne 0$ và $x'$ liên tục gần $t$, hàm $x(t)$ đơn điệu ngặt gần $t$, nên có hàm ngược $t = t(x)$. Khi đó $y = y(t(x))$, và theo quy tắc hàm hợp cùng Định lý 1:

$$\frac{dy}{dx} = y'(t)\cdot\frac{dt}{dx} = y'(t)\cdot\frac{1}{x'(t)}.$$
</div>

**Tại sao bốn kỹ thuật này thực chất là một?** Nếu ta viết $f(f^{-1}(y)) = y$ và đạo hàm hai vế theo $y$ bằng quy tắc hàm hợp, ta có $f'(f^{-1}(y))\cdot(f^{-1})'(y) = 1$, lập tức ra Định lý 1. Tương tự, đạo hàm hàm ẩn và đạo hàm logarit đều chỉ là đạo hàm hai vế một đẳng thức theo $x$ bằng quy tắc hàm hợp.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hoàn thiện bảng đạo hàm cơ bản từ hàm ngược).**

- $y = \ln x$ là hàm ngược của $x = e^y$. Vậy $(\ln x)' = \dfrac{1}{e^y} = \dfrac{1}{x}$.
- $y = \arcsin x \iff x = \sin y$ với $y \in \left(-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right)$. Vậy $(\arcsin x)' = \dfrac{1}{\cos y} = \dfrac{1}{\sqrt{1-x^2}}$ (lấy dấu dương vì $\cos y > 0$).
- $y = \arctan x \iff x = \tan y$. Vậy $(\arctan x)' = \cos^2 y = \dfrac{1}{1+\tan^2 y} = \dfrac{1}{1+x^2}$.
- Với $a^x = e^{x\ln a}$: $(a^x)' = a^x\ln a$. Với $x^\alpha = e^{\alpha\ln x}$ ($x > 0$): $(x^\alpha)' = x^\alpha\cdot\dfrac{\alpha}{x} = \alpha x^{\alpha-1}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tiếp tuyến đường tròn $x^2 + y^2 = 25$ tại $(3, 4)$).**

Đạo hàm hai vế theo $x$: $2x + 2y\,y' = 0 \implies y' = -\dfrac{x}{y}$. Tại $(3, 4)$: $y' = -\tfrac{3}{4}$, tiếp tuyến là $y = 4 - \tfrac{3}{4}(x - 3)$. Kiểm tra hình học: bán kính từ gốc $(0, 0)$ đến $(3, 4)$ có hệ số góc $\tfrac{4}{3}$, vuông góc với tiếp tuyến vì $\tfrac{4}{3}\cdot\left(-\tfrac{3}{4}\right) = -1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Lá Descartes $x^3 + y^3 = 6xy$ tại $(3, 3)$).**

Đạo hàm hai vế theo $x$: $3x^2 + 3y^2 y' = 6y + 6xy'$. Gom $y'$: $y'(3y^2 - 6x) = 6y - 3x^2 \implies y' = \dfrac{2y - x^2}{y^2 - 2x}$. Tại $(3, 3)$: $y' = \dfrac{6 - 9}{9 - 6} = -1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Đường cycloid tham số).**

Đường cycloid $x = t - \sin t$, $y = 1 - \cos t$ là quỹ đạo một điểm trên vành bánh xe bán kính $1$. Ta có $\dfrac{dy}{dx} = \dfrac{\sin t}{1 - \cos t}$. Tại $t = \tfrac{\pi}{2}$: $\dfrac{dy}{dx} = 1$. Khi $t \to 0^+$, $\dfrac{\sin t}{1 - \cos t} \sim \dfrac{t}{t^2/2} \to +\infty$: tiếp tuyến thẳng đứng tại điểm vành bánh xe chạm đất.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5 (Đạo hàm logarit của $y = x^x$, $x > 0$).**

Lấy $\ln$ hai vế: $\ln y = x\ln x$. Đạo hàm hai vế: $\dfrac{y'}{y} = \ln x + 1 \implies y' = x^x(\ln x + 1)$. Đạo hàm bằng $0$ tại $x = \tfrac{1}{e}$, nơi $x^x$ đạt giá trị nhỏ nhất $e^{-1/e} \approx 0{,}692$.
</div>

## 6. Ứng dụng

Các kỹ thuật đạo hàm trong bài này là công cụ chuẩn trong kinh tế học định lượng và cơ học quỹ đạo.

### Nhóm A – Kinh tế học: Độ co giãn của cầu

**Độ co giãn (elasticity)** của cầu theo giá được định nghĩa là tỷ lệ phần trăm thay đổi lượng cầu $Q$ khi giá $p$ tăng $1\%$:

$$E = \frac{dQ / Q}{dp / p} = \frac{d\ln Q}{d\ln p}.$$

Với hàm cầu $Q = 1000\,p^{-1{,}5}$, lấy logarit tự nhiên hai vế ta có $\ln Q = \ln 1000 - 1{,}5\ln p$, nên lập tức đọc được $E = -1{,}5$. Giá tăng $1\%$ thì lượng cầu giảm khoảng $1{,}5\%$, kéo theo doanh thu $pQ$ giảm. Đạo hàm logarit cho kết quả ngay mà không cần tính $Q'$ rồi chia lại cho $Q/p$.

### Nhóm B – Vật lý: Hướng bay của vật ném xiên

Một vật được ném xiên với vận tốc đầu $v_0$ và góc ném $\theta$ có phương trình tham số theo thời gian $t$:

$$x(t) = v_0\cos\theta\,t, \qquad y(t) = v_0\sin\theta\,t - \frac{1}{2}gt^2.$$

Hệ số góc của quỹ đạo tại thời điểm $t$ là $\dfrac{dy}{dx} = \dfrac{y'(t)}{x'(t)} = \dfrac{v_0\sin\theta - gt}{v_0\cos\theta}$, bằng $0$ tại $t = \dfrac{v_0\sin\theta}{g}$ — đúng tại đỉnh quỹ đạo. Với $v_0 = 20\text{ m/s}$, $\theta = 30^\circ$, $g = 9{,}8\text{ m/s}^2$, vật đạt đỉnh sau $t = \dfrac{20\cdot 0{,}5}{9{,}8} \approx 1{,}02\text{ s}$.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**, kèm các bài tập tổng hợp phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Tính đạo hàm của $\arctan(2x)$ và $\ln(\cos x)$.
2. Tìm $y'$ nếu $xy + y^2 = 6$, tính tại $(1, 2)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\dfrac{2}{1+4x^2}$; $-\tan x$.
2. $y + xy' + 2yy' = 0 \implies y' = -\dfrac{y}{x+2y}$. Tại $(1, 2)$: $-\tfrac{2}{5}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Đường cong $x = \cos^3 t$, $y = \sin^3 t$. Tính $\dfrac{dy}{dx}$.
4. Tính đạo hàm của $y = (\sin x)^x$ trên $(0, \pi)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\dfrac{3\sin^2 t\cos t}{-3\cos^2 t\sin t} = -\tan t$.
4. $y' = (\sin x)^x(\ln\sin x + x\cot x)$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $(\arccos x)' = -\dfrac{1}{\sqrt{1-x^2}}$ bằng hai cách: dùng Định lý 1, và từ hằng đẳng thức $\arcsin x + \arccos x = \dfrac{\pi}{2}$.
6. Cho $f(x) = x^3 + x$. Tính $(f^{-1})'(2)$ mà không tìm công thức của $f^{-1}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $y = \arccos x \iff x = \cos y$, $y \in (0, \pi)$, $\sin y > 0$: $(\arccos x)' = -\tfrac{1}{\sin y} = -\tfrac{1}{\sqrt{1-x^2}}$. Cách hai: đạo hàm hai vế $\arcsin x + \arccos x = \tfrac{\pi}{2}$.
6. $f(1) = 2$, $f'(1) = 4$, nên $(f^{-1})'(2) = \tfrac{1}{4}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Để tính đạo hàm của $y = x^x$ ($x > 0$), một bạn áp dụng quy tắc hàm lũy thừa $(x^n)' = nx^{n-1}$ để viết $y' = x\cdot x^{x-1} = x^x$, còn bạn khác áp dụng quy tắc hàm mũ $(a^x)' = a^x\ln a$ để viết $y' = x^x\ln x$. Vì sao cả hai đều sai, và đáp án đúng liên hệ thế nào với hai biểu thức sai đó?
8. *(Tư duy phản biện)* Khi giải bài toán đạo hàm hàm ẩn $x^2 + y^2 = 25$, tại sao công thức $y' = -\dfrac{x}{y}$ lại phụ thuộc vào cả $x$ lẫn $y$, và khi nào công thức này không xác định trên đường tròn?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Cả hai đều sai vì biến $x$ xuất hiện ở **cả cơ số và số mũ**; quy tắc lũy thừa chỉ đúng khi số mũ cố định, còn quy tắc mũ chỉ đúng khi cơ số cố định. Đáp án đúng $y' = x^x + x^x\ln x$ chính là **tổng** của hai đóng góp đó (tổng quát từ quy tắc hàm hợp nhiều biến).
8. Vì với mỗi $x \in (-5, 5)$ có **hai** điểm trên đường tròn (nhánh trên $y > 0$ và nhánh dưới $y < 0$) với hai độ dốc đối nhau. Công thức không xác định khi $y = 0$ (tại $(\pm 5, 0)$), nơi tiếp tuyến của đường tròn thẳng đứng.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Trong Giải tích nhiều biến (Chương 11), **Định lý Hàm ẩn** khẳng định rằng nếu $F(x_0, y_0) = 0$ và đạo hàm riêng $\dfrac{\partial F}{\partial y}(x_0, y_0) \ne 0$, thì quanh $(x_0, y_0)$ phương trình $F(x, y) = 0$ xác định duy nhất một hàm khả vi $y(x)$ với $\dfrac{dy}{dx} = -\dfrac{\partial F / \partial x}{\partial F / \partial y}$. Hãy thử kiểm tra công thức này trên đường tròn $F(x, y) = x^2 + y^2 - 25 = 0$!
{: start="9"}

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm $y'$ theo $x, y$ từ phương trình hàm ẩn $x^3 + y^3 - 3axy = 0$ (lá Descartes, $a$ hằng số).
8. Cho đường cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$ ($a > 0$, $t \in (0, 2\pi)$). Tính $\dfrac{dy}{dx}$ và viết phương trình tiếp tuyến tại $t = \dfrac{\pi}{2}$.
9. Dùng đạo hàm logarit tính đạo hàm của $y = x^{x^x}$ ($x > 0$).
10. Dùng đạo hàm logarit tính đạo hàm của $y = \dfrac{(x - 1)^2\sqrt[3]{x + 2}}{(x^2 + 1)^4}$ ($x > 1$).
11. Cho $f(x) = x + e^x$. Chứng minh $f$ khả nghịch trên $\mathbb{R}$, rồi tính $(f^{-1})'(1)$ và $(f^{-1})''(1)$.
12. Tính $\dfrac{dy}{dx}$ và $\dfrac{d^2y}{dx^2}$ của hàm tham số $x = t^2 + 1$, $y = t^3 - t$ tại $t = 1$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Đạo hàm hai vế theo $x$: $3x^2 + 3y^2 y' - 3a(y + xy') = 0 \implies y' = \dfrac{ay - x^2}{y^2 - ax}$.
8. $\dfrac{dy}{dx} = \dfrac{\sin t}{1 - \cos t} = \cot\dfrac{t}{2}$. Tại $t = \tfrac{\pi}{2}$: điểm $\big(a(\tfrac{\pi}{2} - 1),\, a\big)$, hệ số góc $1$, tiếp tuyến $y = x + a\left(2 - \tfrac{\pi}{2}\right)$.
9. $\ln y = x^x\ln x$. Vì $(x^x)' = x^x(\ln x + 1)$, ta có $\dfrac{y'}{y} = x^x(\ln x + 1)\ln x + x^{x-1}$, nên $y' = x^{x^x} x^x\left(\ln^2 x + \ln x + \dfrac{1}{x}\right)$.
10. $\ln y = 2\ln(x-1) + \tfrac{1}{3}\ln(x+2) - 4\ln(x^2+1)$, suy ra $y' = y\left(\dfrac{2}{x-1} + \dfrac{1}{3(x+2)} - \dfrac{8x}{x^2+1}\right)$.
11. $f'(x) = 1 + e^x > 0$ nên $f$ tăng ngặt, $f(0) = 1$. Do đó $(f^{-1})'(1) = \tfrac{1}{f'(0)} = \tfrac{1}{2}$. Đạo hàm $f'(f^{-1}(y))(f^{-1})'(y) = 1$ cho $(f^{-1})''(1) = -\dfrac{f''(0)}{(f'(0))^3} = -\dfrac{1}{8}$.
12. $y'_x = \dfrac{3t^2 - 1}{2t}$, tại $t=1$ bằng $1$. $\dfrac{d^2y}{dx^2} = \dfrac{(y'_x)'_t}{x'_t} = \dfrac{3t^2 + 1}{4t^3}$, tại $t=1$ bằng $1$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hàm ngược:** $(f^{-1})'(y) = \dfrac{1}{f'(x)}$ (trực giác: đối xứng qua $y = x$ làm nghịch đảo hệ số góc). Từ đó suy ra $(\ln x)' = \tfrac{1}{x}$, $(\arcsin x)' = \tfrac{1}{\sqrt{1-x^2}}$, $(\arctan x)' = \tfrac{1}{1+x^2}$.
- **Hàm ẩn:** Đạo hàm hai vế $F(x, y) = 0$ theo $x$, coi $y = y(x)$ dùng quy tắc hàm hợp, rồi giải $y'$.
- **Tham số:** $\dfrac{dy}{dx} = \dfrac{y'(t)}{x'(t)}$ (tỷ số vận tốc đứng và vận tốc ngang).
- **Đạo hàm logarit:** Lấy $\ln$ hai vế trước khi đạo hàm để xử lý hàm dạng $u(x)^{v(x)}$, tích/thương phức tạp và tính độ co giãn $E = \dfrac{d\ln Q}{d\ln p}$.
</div>
