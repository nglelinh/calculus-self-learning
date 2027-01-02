---
layout: post
title: "Định nghĩa ε–δ của giới hạn"
chapter: '01'
order: 2
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Định nghĩa chính xác của giới hạn, cách chọn δ theo ε cho hàm bậc nhất và bậc hai, tính duy nhất của giới hạn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích được *vì sao* trực giác "gần tuỳ ý" cần được hình thức hóa thành trò chơi sai số $\varepsilon$–$\delta$;
- phát biểu định nghĩa $\varepsilon$–$\delta$ của $\lim_{x\to a}f(x)=L$ và diễn giải bằng hình ảnh dải ngang, dải dọc;
- chứng minh giới hạn của hàm bậc nhất, bậc hai và hàm hữu tỷ đơn giản bằng cách chọn $\delta$ theo $\varepsilon$;
- chứng minh giới hạn (nếu có) là duy nhất bằng bất đẳng thức tam giác;
- chứng minh một giới hạn không tồn tại bằng phủ định định nghĩa $\varepsilon$–$\delta$.

</div>

## 1. Bài toán mở đầu: Từ dung sai kỹ thuật đến định nghĩa chính xác

Cảm biến nhiệt PT100 có điện trở $R(T)=100(1+0{,}00385\,T)$ ôm khi nhiệt độ là $T$ (°C). Một mạch đo yêu cầu điện trở $R(T)$ lệch khỏi giá trị chuẩn tại $25\,^\circ\text{C}$ không quá $0{,}1\,\Omega$. Hỏi phải kiểm soát nhiệt độ $T$ trong khoảng nào quanh $25\,^\circ\text{C}$?

Ta giải trực tiếp bất đẳng thức sai số:

$$
\lvert R(T)-R(25)\rvert=0{,}385\,\lvert T-25\rvert<0{,}1\iff\lvert T-25\rvert<\frac{0{,}1}{0{,}385}\approx0{,}26 .
$$

Ở đây:
- **Sai số đầu ra cho phép** là $\varepsilon = 0{,}1\,\Omega$;
- **Dung sai đầu vào tìm được** là $\delta \approx 0{,}26\,^\circ\text{C}$.

Nếu mạch đo đòi hỏi khắt khe hơn, chẳng hạn $\varepsilon = 0{,}001\,\Omega$, ta chỉ việc thu hẹp $\delta = \frac{0{,}001}{0{,}385} \approx 0{,}0026\,^\circ\text{C}$.

Ở bài 01_01, ta nói $\lim_{x\to a}f(x)=L$ nghĩa là "$f(x)$ gần $L$ tuỳ ý khi $x$ đủ gần $a$". Nhưng chữ *"gần tuỳ ý"* và *"đủ gần"* chưa đủ chặt chẽ để chứng minh toán học. Cauchy và Weierstrass ở thế kỷ XIX đã hình thức hóa hai cụm từ đó thành **quan hệ giữa hai đại lượng $\varepsilon$ và $\delta$**: với *mọi* ngưỡng sai số $\varepsilon > 0$ cho trước, luôn tồn tại một dung sai $\delta > 0$ tương ứng.

{% include living-textbook.html src="living_textbook_calc_eps_delta.mp4" caption="Định nghĩa giới hạn ε–δ: khi dải sai số ngang ε thu hẹp, cửa sổ ngang δ co lại tương ứng giữ đường cong gọn trong dải mục tiêu (Living Math Textbook, thuyết minh tiếng Việt)." %}

## 2. Trực giác hình học: Trò chơi dải ngang – dải dọc

{% include reel.html src="01_02_gioi_han_epsilon_delta.mp4" caption="Định nghĩa giới hạn ε–δ: với mọi dải ε quanh L, tồn tại một hành lang δ quanh a." %}

![Định nghĩa giới hạn bằng dải ngang epsilon và dải dọc delta]({{ site.baseurl }}/img/chapter01/01_02_epsilon_delta.svg)
*Dải dung sai ngang $(L-\varepsilon, L+\varepsilon)$ và dải dọc tương ứng $(a-\delta, a+\delta)$ trong định nghĩa $\varepsilon\text{--}\delta$.*

Định nghĩa $\varepsilon$–$\delta$ có thể xem như một trò chơi hai người trên đồ thị hàm $y = f(x)$:

1. **Người thách đấu chọn $\varepsilon > 0$:** Kẻ một **dải ngang** $(L - \varepsilon,\, L + \varepsilon)$ bao quanh đường thẳng $y = L$, yêu cầu phần đồ thị xét phải nằm gọn bên trong dải ngang này.
2. **Người chơi đáp trả bằng $\delta > 0$:** Kẻ một **dải dọc** $(a - \delta,\, a + \delta)$ quanh đường $x = a$ (loại trừ đúng đường $x = a$).
3. **Điều kiện đạt:** Toàn bộ phần đồ thị nằm trong dải dọc (trừ $x = a$) phải rơi hoàn toàn vào bên trong dải ngang. Nếu thực hiện được với *mọi* $\varepsilon > 0$ nhỏ tùy ý, giới hạn đúng bằng $L$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn).** Cho $f$ xác định trên một khoảng mở chứa $a$, có thể trừ điểm $a$. Ta nói $f$ có giới hạn $L$ khi $x$ tiến tới $a$, viết $\lim_{x\to a}f(x)=L$, nếu

$$\forall\varepsilon>0\ \ \exists\delta>0\ \ \forall x:\quad 0<\lvert x-a\rvert<\delta\ \Rightarrow\ \lvert f(x)-L\rvert<\varepsilon .$$

</div>

Điều kiện $0 < \lvert x - a\rvert$ loại bỏ đúng điểm $x = a$, khớp hoàn toàn với trực giác ở bài 01_01 rằng giá trị $f(a)$ không ảnh hưởng đến giới hạn.

## 3. Khám phá cách chọn $\delta$ theo $\varepsilon$

Với hàm bậc nhất, tìm $\delta$ chỉ cần chia cho hệ số góc. Nhưng với hàm phi tuyến như $f(x) = x^2$, độ dốc thay đổi theo vị trí — làm sao chọn $\delta$ cho an toàn?

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Săn tìm $\delta$ cho $\lim_{x\to 3} x^2 = 9$).** Ta cần $\lvert x^2 - 9\rvert = \lvert x - 3\rvert\,\lvert x + 3\rvert < \varepsilon$. Bảng dưới đây thử hai chiến lược chọn $\delta$ khi $\varepsilon$ thu nhỏ dần:

| $\varepsilon$ | Giá trị $\delta_{\max}$ thực tế (phía phải $x > 3$) | Công thức an toàn $\delta = \min\left(1, \dfrac{\varepsilon}{7}\right)$ | $\lvert x^2 - 9\rvert$ tại $x = 3 + \delta$ |
|---|---|---|---|
| $1{,}0$ | $\sqrt{10} - 3 \approx 0{,}1623$ | $0{,}1429$ | $0{,}8776 < 1{,}0$ |
| $0{,}1$ | $\sqrt{9{,}1} - 3 \approx 0{,}0166$ | $0{,}0143$ | $0{,}0860 < 0{,}1$ |
| $0{,}01$ | $\sqrt{9{,}01} - 3 \approx 0{,}001666$ | $0{,}001429$ | $0{,}00857 < 0{,}01$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Tại sao ở cột 3 ta lại lấy $\delta = \min\left(1, \dfrac{\varepsilon}{7}\right)$ mà không dùng thẳng $\dfrac{\varepsilon}{7}$? Nếu đề bài cho $\varepsilon = 14$, điều gì xảy ra nếu chọn $\delta = \dfrac{14}{7} = 2$?
2. Số $7$ ở mẫu đến từ đâu? Có thể thay số $1$ trong $\min(1, \dots)$ bằng $0{,}5$ được không, và khi đó mẫu số đổi thành bao nhiêu?
3. Nếu một người chọn $\delta$ nhỏ hơn một nửa giá trị ở cột 3, chứng minh có còn đúng không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Nếu $\varepsilon = 14$ mà chọn $\delta = 2$, thì tại $x = 4{,}9$ ($0 < \lvert x - 3\rvert < 2$), ta có $\lvert 4{,}9^2 - 9\rvert = 15{,}01 > 14$ (không thỏa mãn). Phép $\min(1, \dots)$ ép $\lvert x - 3\rvert < 1$ trước để khống chế $2 < x < 4$, nhờ đó $\lvert x + 3\rvert < 7$ luôn đúng.
2. Số $7$ là chặn trên của $\lvert x + 3\rvert$ khi $\lvert x - 3\rvert < 1$. Nếu giả sử trước $\lvert x - 3\rvert < 0{,}5$, thì $2{,}5 < x < 3{,}5 \implies \lvert x + 3\rvert < 6{,}5$, nên có thể chọn $\delta = \min\left(0{,}5,\, \dfrac{\varepsilon}{6{,}5}\right)$ — hoàn toàn hợp lệ.
3. Có. Trong phép chứng minh $\varepsilon$–$\delta$, nếu một $\delta$ thỏa mãn thì mọi $\delta' \in (0, \delta)$ (dải dọc hẹp hơn) đều thỏa mãn. Ta không cần tìm $\delta$ lớn nhất, chỉ cần tìm **một** $\delta > 0$ đủ nhỏ.

</details>
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hàm bậc nhất).** Chứng minh $\lim_{x\to3}(2x+1)=7$.

*Nháp.* $\lvert(2x+1)-7\rvert=2\lvert x-3\rvert$. Muốn nó nhỏ hơn $\varepsilon$ thì cần $\lvert x-3\rvert<\varepsilon/2$.

*Chứng minh.* Cho $\varepsilon>0$, chọn $\delta=\varepsilon/2$. Nếu $0<\lvert x-3\rvert<\delta$ thì $\lvert(2x+1)-7\rvert=2\lvert x-3\rvert<2\delta=\varepsilon$.

Với $\varepsilon=0{,}01$: $\delta=0{,}005$. Hàm bậc nhất $mx+b$ ($m\ne0$) luôn cho $\delta=\varepsilon/\lvert m\rvert$: hệ số góc càng lớn thì dải dọc càng phải hẹp.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hàm bậc hai).** Chứng minh $\lim_{x\to3}x^2=9$.

*Nháp.* $\lvert x^2-9\rvert=\lvert x-3\rvert\,\lvert x+3\rvert$. Thừa số $\lvert x+3\rvert$ thay đổi theo $x$, nên ta chặn nó trước. Nếu $\lvert x-3\rvert<1$ thì $2<x<4$, nên $\lvert x+3\rvert<7$. Khi đó $\lvert x^2-9\rvert<7\lvert x-3\rvert$, chỉ cần $\lvert x-3\rvert<\varepsilon/7$.

*Chứng minh.* Cho $\varepsilon>0$, chọn $\delta=\min\left(1,\tfrac{\varepsilon}{7}\right)$. Nếu $0<\lvert x-3\rvert<\delta$ thì $\lvert x-3\rvert<1$ nên $\lvert x+3\rvert<7$, và

$$\lvert x^2-9\rvert=\lvert x-3\rvert\,\lvert x+3\rvert<\frac{\varepsilon}{7}\cdot7=\varepsilon .$$

Với $\varepsilon=0{,}01$: $\delta\approx0{,}00143$. Kiểm tra $x=3{,}0014$: $x^2=9{,}00840196$, sai lệch $0{,}0084<0{,}01$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hàm có lỗ thủng).** Chứng minh $\lim_{x\to1}\dfrac{x^2-1}{x-1}=2$.

Với $x\ne1$, $\dfrac{x^2-1}{x-1}-2=(x+1)-2=x-1$. Cho $\varepsilon>0$, chọn $\delta=\varepsilon$. Nếu $0<\lvert x-1\rvert<\delta$ thì sai lệch bằng $\lvert x-1\rvert<\varepsilon$. Điều kiện $x\ne1$ (từ $0<\lvert x-1\rvert$) là thứ cho phép rút gọn. Đây cũng chính là chứng minh của Định lý 1 bài 01_01 trong trường hợp này.
</div>

## 4. Bản chất toán học: Tính duy nhất và chứng minh giới hạn không tồn tại

Một câu hỏi đặt ra là liệu một hàm số có thể tiến tới hai giới hạn khác nhau $L \ne M$ khi $x \to a$ hay không. Định nghĩa $\varepsilon$–$\delta$ cho phép chứng minh tính duy nhất này bằng một phép chọn $\varepsilon$ thích hợp.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Giới hạn là duy nhất).** Nếu $\lim_{x\to a}f(x)=L$ và $\lim_{x\to a}f(x)=M$ thì $L=M$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $L\ne M$. Đặt $\varepsilon=\tfrac{\lvert L-M\rvert}{2}>0$ (nửa khoảng cách giữa hai số). Có $\delta_1$ sao cho $0<\lvert x-a\rvert<\delta_1\Rightarrow\lvert f(x)-L\rvert<\varepsilon$, và $\delta_2$ sao cho $0<\lvert x-a\rvert<\delta_2\Rightarrow\lvert f(x)-M\rvert<\varepsilon$. Lấy $x$ với $0<\lvert x-a\rvert<\min(\delta_1,\delta_2)$. Theo bất đẳng thức tam giác,

$$\lvert L-M\rvert\le\lvert L-f(x)\rvert+\lvert f(x)-M\rvert<2\varepsilon=\lvert L-M\rvert,$$

mâu thuẫn. Vậy bắt buộc $L = M$.
</div>

**Điểm cần lưu ý:** Ở đây hai dải ngang $(L-\varepsilon, L+\varepsilon)$ và $(M-\varepsilon, M+\varepsilon)$ hoàn toàn rời nhau vì $\varepsilon = \frac{\lvert L-M\rvert}{2}$. Một điểm $f(x)$ không thể nằm đồng thời trong cả hai dải rời nhau. Chính thứ tự $\forall\varepsilon\ \exists\delta$ đảm bảo điều này: nếu đảo ngược thành $\exists\delta\ \forall\varepsilon$ thì định nghĩa sẽ trở nên vô nghĩa (chỉ còn đúng với hàm hằng).

### Phủ định định nghĩa: Khi nào giới hạn không tồn tại?

Phủ định Định nghĩa 1 (bài 00_04): $\lim_{x\to a}f(x)\ne L$ khi

$$\exists\varepsilon>0\ \ \forall\delta>0\ \ \exists x:\ 0<\lvert x-a\rvert<\delta\ \text{và}\ \lvert f(x)-L\rvert\ge\varepsilon .$$

Nói cách khác, để chứng minh không có giới hạn nào tồn tại, ta chỉ cần chỉ ra **một ngưỡng $\varepsilon$ cố định** sao cho dù đối thủ thu dải dọc $\delta$ nhỏ đến mấy, trong dải đó vẫn luôn có điểm đẩy $f(x)$ ra ngoài dải ngang.

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Hàm dấu $\operatorname{sgn}x$ ($1$ khi $x>0$, $-1$ khi $x<0$, $0$ khi $x=0$) không có giới hạn tại $0$.

Giả sử giới hạn là $L$. Chọn $\varepsilon=1$. Với mọi $\delta>0$, hai điểm $x=\pm\tfrac{\delta}{2}$ đều thoả $0<\lvert x\rvert<\delta$, với giá trị $1$ và $-1$. Nếu cả hai cách $L$ dưới $1$ thì $2=\lvert 1-(-1)\rvert\le\lvert 1-L\rvert+\lvert L+1\rvert<2$, vô lý. Vậy ít nhất một điểm có $\lvert f(x)-L\rvert\ge1$.
</div>

## 5. Minh hoạ tương tác và video trực quan

Hãy dùng công cụ tương tác và video dưới đây để quan sát cơ chế co dãn của $\delta$ khi $\varepsilon$ thu nhỏ dần, cũng như khi nào trò chơi $\varepsilon$–$\delta$ thất bại:

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta.html" title="Tìm δ cho một ε" description="Thu nhỏ ε và xem δ lớn nhất có thể chọn." height="760px" %}

{% include reel.html src="epsilon-delta-game.mp4" caption="Ý nghĩa thực sự của định nghĩa ε–δ: dù bóp nhỏ vùng sai số ε (vàng) quanh L đi bao nhiêu nữa, ta luôn tìm được một khoảng lân cận δ (đỏ) đủ gần điểm a để toàn bộ giá trị f(x) trong khoảng đó đều chui gọn vào vùng ε — minh họa trực quan trên lưới tọa độ chia mịn kèm hiệu ứng phóng to/thu nhỏ mượt mà (×1 → ×4 → ×16), vai trò của điều kiện 0 < |x − a| và phản ví dụ hàm bước nhảy (3 phút 32 giây, có thuyết minh tiếng Việt)." %}

{% include reel.html src="calc-0102-eps-delta-uniqueness.mp4" caption="Chuyên sâu: Lân cận thủng, mẹo chọn delta theo min, viết chứng minh chuẩn và tính duy nhất giới hạn (video có lời, khoảng 3 phút 3 giây)." %}

## 6. Ứng dụng

### Nhóm A – Kỹ thuật đo lường và hiệu chuẩn cảm biến
Bài toán cảm biến PT100 ở mục mở đầu chính là một bước kiểm chứng $\lim_{T\to25}R(T)=R(25)$ với $\varepsilon=0{,}1$. Vì $R(T)$ là hàm bậc nhất với độ nhạy (hệ số góc) $0{,}385\,\Omega/^\circ\text{C}$, mọi yêu cầu sai số $\varepsilon$ của mạch đo đều quy đổi ngay thành dung sai điều khiển nhiệt độ $\delta=\varepsilon/0{,}385$. Trong thiết kế phần cứng, tỷ số $\varepsilon/\delta$ chính là hệ số khuếch đại sai số của cảm biến.

### Nhóm B – Học máy: Độ nhạy Lipschitz và độ bền mô hình
Một mô hình $f$ có tính chất $\lvert f(x)-f(y)\rvert\le K\lvert x-y\rvert$ (với hằng số Lipschitz $K > 0$) thì với mọi ngưỡng sai số đầu ra $\varepsilon$ ta luôn chọn được $\delta=\varepsilon/K$. Nghiên cứu về độ bền của mạng nơ-ron trước nhiễu đối kháng (adversarial robustness) dùng đúng ý tưởng này: nếu giữ hằng số Lipschitz $K$ của mạng đủ nhỏ, nhiễu nhỏ ($\delta$) ở ảnh đầu vào không thể làm xác suất dự đoán đầu ra nhảy vọt quá $\varepsilon$.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Chứng minh $\lim_{x\to2}(5x-2)=8$. Với $\varepsilon=0{,}1$, $\delta$ bằng bao nhiêu?
2. Chứng minh $\lim_{x\to a}c=c$ với hằng số $c$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\lvert(5x-2)-8\rvert=5\lvert x-2\rvert$; chọn $\delta=\varepsilon/5$. Với $\varepsilon=0{,}1$: $\delta=0{,}02$.
2. $\lvert c-c\rvert=0<\varepsilon$ với mọi $x$; chọn $\delta$ tuỳ ý, ví dụ $\delta=1$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh $\lim_{x\to2}\dfrac{1}{x}=\dfrac{1}{2}$.
4. Chứng minh $\lim_{x\to-1}(x^2+x)=0$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\left\lvert\tfrac{1}{x}-\tfrac{1}{2}\right\rvert=\dfrac{\lvert x-2\rvert}{2\lvert x\rvert}$. Nếu $\lvert x-2\rvert<1$ thì $x>1$, nên biểu thức $<\tfrac{1}{2}\lvert x-2\rvert$. Chọn $\delta=\min(1,2\varepsilon)$.
4. $\lvert x^2+x\rvert=\lvert x+1\rvert\,\lvert x\rvert$. Nếu $\lvert x+1\rvert<1$ thì $\lvert x\rvert<2$. Chọn $\delta=\min(1,\varepsilon/2)$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $\lim_{x\to4}\sqrt x=2$.
6. Chứng minh: nếu $\lim_{x\to a}f(x)=L>0$ thì có $\delta>0$ sao cho $f(x)>\tfrac{L}{2}$ với mọi $0<\lvert x-a\rvert<\delta$ (giữ dấu).
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\lvert\sqrt x-2\rvert=\dfrac{\lvert x-4\rvert}{\sqrt x+2}\le\dfrac{\lvert x-4\rvert}{2}$. Chọn $\delta=\min(4,2\varepsilon)$ để $x>0$.
6. Dùng định nghĩa với $\varepsilon=\tfrac{L}{2}$: $f(x)>L-\tfrac{L}{2}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Khi chứng minh $\lim_{x\to 2}\dfrac{1}{x} = \dfrac{1}{2}$ (bài 3), tại sao ta có thể giả sử trước $\lvert x - 2\rvert < 1$ nhưng **không thể** giả sử $\lvert x - 2\rvert < 3$?
8. *(So sánh vai trò lượng từ)* Xét phát biểu bị đảo ngược thứ tự lượng từ: *"$\exists\delta > 0\ \forall\varepsilon > 0\ \forall x: 0 < \lvert x - a\rvert < \delta \Rightarrow \lvert f(x) - L\rvert < \varepsilon$"*. Hàm $f$ phải thoả mãn điều kiện gì rất đặc biệt mới đạt được phát biểu này?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Nếu giả sử $\lvert x - 2\rvert < 3$ thì $x$ nằm trong $(-1, 5)$, chứa cả $x = 0$ — nơi $\dfrac{1}{x}$ không xác định và không bị chặn. Khoảng chặn phụ $\lvert x - a\rvert < r$ phải đủ nhỏ để tránh xa mọi điểm kỳ dị (như $x = 0$).
8. Với một $\delta > 0$ cố định, bất đẳng thức $\lvert f(x) - L\rvert < \varepsilon$ phải đúng với *mọi* $\varepsilon > 0$, suy ra $\lvert f(x) - L\rvert = 0$, tức là $f(x) \equiv L$ (hàm hằng) trên $(a-\delta, a+\delta)\setminus\lbrace a\rbrace$. Phát biểu đảo ngược quá chặt nên không mô tả khái niệm giới hạn.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Khám phá)* Tổng quát hóa Ví dụ 1: nếu $f$ thoả mãn điều kiện Lipschitz $\lvert f(x) - f(a)\rvert \le K\lvert x - a\rvert$ với mọi $x$ gần $a$ (trong đó $K > 0$ là hằng số), hãy chứng minh $\lim_{x\to a} f(x) = f(a)$ chỉ trong một dòng chọn $\delta$. Ngược lại, hàm $f(x) = \sqrt{x}$ tại $a = 0$ (xét phía phải $x \ge 0$) có thoả điều kiện Lipschitz không, và $\delta$ theo $\varepsilon$ là gì?
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Với mọi $\varepsilon > 0$, chọn $\delta = \varepsilon/K$: khi $\lvert x - a\rvert < \delta$ thì $\lvert f(x) - f(a)\rvert \le K\lvert x - a\rvert < K\delta = \varepsilon$. Với $f(x) = \sqrt{x}$ tại $0^+$: tỷ số $\frac{\sqrt{x}-0}{x-0} = \frac{1}{\sqrt{x}} \to +\infty$, nên **không** có hằng số Lipschitz $K$ hữu hạn; tuy nhiên vẫn có giới hạn phải bằng $0$ bằng cách chọn $\delta = \varepsilon^2$.
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Dùng định nghĩa $\varepsilon$–$\delta$ chứng minh $\lim_{x\to 3}(x^2 - 4x + 5) = 2$.
8. Dùng định nghĩa $\varepsilon$–$\delta$ chứng minh $\lim_{x\to 1}\dfrac{x}{x + 1} = \dfrac{1}{2}$.
9. Tìm một giá trị $\delta > 0$ cụ thể ứng với $\varepsilon = 0{,}01$ cho giới hạn $\lim_{x\to 2} x^3 = 8$.
10. Dùng định nghĩa $\varepsilon$–$\delta$ chứng minh $\lim_{x\to 0} x\sin\dfrac{1}{x} = 0$.
11. Cho $f(x) = 1$ nếu $x > 0$ và $f(x) = 0$ nếu $x \le 0$. Chứng minh trực tiếp bằng định nghĩa $\varepsilon$–$\delta$ rằng $\lim_{x\to 0} f(x)$ không tồn tại.
12. Chứng minh tính bị chặn địa phương: nếu $\lim_{x\to a} f(x) = L$ hữu hạn thì tồn tại $\delta > 0$ và $M > 0$ sao cho $\lvert f(x)\rvert \le M$ với mọi $0 < \lvert x - a\rvert < \delta$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\lvert (x^2 - 4x + 5) - 2\rvert = \lvert x - 3\rvert\,\lvert x - 1\rvert$. Nếu $\lvert x - 3\rvert < 1$ thì $2 < x < 4$ nên $\lvert x - 1\rvert < 3$. Chọn $\delta = \min(1, \varepsilon/3)$.
8. $\left\lvert\dfrac{x}{x+1} - \dfrac{1}{2}\right\rvert = \dfrac{\lvert x - 1\rvert}{2\lvert x + 1\rvert}$. Nếu $\lvert x - 1\rvert < 1$ thì $x > 0$ nên $\lvert x + 1\rvert > 1$. Chọn $\delta = \min(1, 2\varepsilon)$.
9. $\lvert x^3 - 8\rvert = \lvert x - 2\rvert\,\lvert x^2 + 2x + 4\rvert$. Khi $\lvert x - 2\rvert < 1$ thì $1 < x < 3$ nên $x^2 + 2x + 4 < 19$. Chọn $\delta = \dfrac{0{,}01}{19} = \dfrac{1}{1900} \approx 5{,}26\cdot 10^{-4}$.
10. $\left\lvert x\sin\dfrac{1}{x} - 0\right\rvert \le \lvert x\rvert$. Với mọi $\varepsilon > 0$, chọn $\delta = \varepsilon$.
11. Giả sử giới hạn bằng $L$. Chọn $\varepsilon = \tfrac{1}{2}$. Với mọi $\delta > 0$, lấy $x_1 = \tfrac{\delta}{2} > 0$ ($f(x_1) = 1$) và $x_2 = -\tfrac{\delta}{2} < 0$ ($f(x_2) = 0$). Ta có $1 = \lvert 1 - 0\rvert \le \lvert 1 - L\rvert + \lvert L - 0\rvert$, nên ít nhất một trong hai hiệu $\ge \tfrac{1}{2}$, mâu thuẫn.
12. Áp dụng định nghĩa với $\varepsilon = 1$: tồn tại $\delta > 0$ để $\lvert f(x) - L\rvert < 1$ khi $0 < \lvert x - a\rvert < \delta$. Theo bất đẳng thức tam giác, $\lvert f(x)\rvert < \lvert L\rvert + 1 = M$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định nghĩa $\varepsilon$–$\delta$:** Với mọi sai số đầu ra $\varepsilon > 0$ tồn tại dung sai đầu vào $\delta > 0$ sao cho $0<\lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$ (dải dọc ép đồ thị lọt vào dải ngang).
- **Kỹ thuật tìm $\delta$:** Tách $\lvert f(x)-L\rvert=\lvert x-a\rvert\cdot(\text{thừa số})$, đặt điều kiện phụ $\lvert x-a\rvert<r$ (thường $r = 1$, tránh mọi điểm kỳ dị) để chặn thừa số bởi hằng số $C$, rồi lấy $\delta=\min\left(r, \frac{\varepsilon}{C}\right)$.
- **Tính duy nhất & Phủ định:** Giới hạn là duy nhất nhờ bất đẳng thức tam giác. Để chứng minh không tồn tại giới hạn, chỉ ra một $\varepsilon > 0$ cố định làm mọi $\delta > 0$ thất bại.
</div>
