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

**Mục tiêu học tập.** Sau bài này bạn có thể:

- giải thích được trực giác tiếp tuyến của phương pháp Newton và thực hiện vài bước lặp giải $f(x) = 0$;
- chứng minh và giải thích vì sao Newton hội tụ bậc hai gần nghiệm đơn, đồng thời nhận diện các tình huống Newton thất bại;
- giải bài toán tốc độ liên quan bằng quy tắc chuỗi (viết hệ thức đúng mọi lúc, đạo hàm theo $t$, rồi mới thay số);
- áp dụng bước Newton để tìm cực tiểu hàm số trong tối ưu hóa và học máy.

</div>

## 1. Bài toán mở đầu: Giải phương trình không có công thức và bài toán cái thang trượt

Bài học này nối kết hai câu hỏi thực tế cùng dựa trên sức mạnh của đạo hàm:

1. **Làm sao máy tính giải phương trình không có công thức nghiệm?** Phương trình $x^3 - 2x - 5 = 0$ chắc chắn có nghiệm trong $(2, 3)$ (theo định lý giá trị trung gian, bài 01_06), nhưng không có công thức nghiệm đơn giản như bậc hai. Khi bạn bấm $\sqrt{2}$ hay `solve` trên máy tính, thuật toán nào chạy phía sau để cho ra $15$ chữ số thập phân chỉ trong vài mili-giây?
2. **Tốc độ các đại lượng ràng buộc liên hệ với nhau thế nào?** Một chiếc thang dài $5\text{ m}$ dựa vào tường. Chân thang bị kéo trượt ra xa tường với tốc độ *không đổi* $0{,}5\text{ m/s}$. Liệu đầu thang trên tường có trượt xuống với tốc độ không đổi không, hay trượt nhanh dần lên khi sắp chạm đất?

Cả hai bài toán đều quy về việc thay thế một quan hệ cong phức tạp bằng **xấp xỉ tuyến tính cục bộ** — chính là đường tiếp tuyến và quy tắc chuỗi.

## 2. Trực giác hình học: Tiếp tuyến thay đường cong & Ràng buộc chuyển động

![Phương pháp Newton hội tụ về căn bậc hai của 2]({{ site.baseurl }}/img/chapter03/03_05_newtons_method.svg)
*Phương pháp Newton xuất phát từ $x_0 = 2$ lần theo giao điểm của các tiếp tuyến trên $y = x^2 - 2$ để hội tụ nhanh về $\sqrt{2}$.*

- **Trực giác của phương pháp Newton:** Đường cong $y = f(x)$ khó giải trực tiếp, nhưng đường thẳng thì giải ngay được! Tại điểm đoán hiện tại $x_n$, ta thay đồ thị $f(x)$ bằng **đường tiếp tuyến** tại $(x_n, f(x_n))$, rồi tìm giao điểm của tiếp tuyến đó với trục hoành làm điểm đoán mới $x_{n+1}$. Càng gần nghiệm, đường cong càng giống tiếp tuyến, nên $x_{n+1}$ lao về nghiệm với tốc độ chóng mặt.
- **Trực giác của tốc độ liên quan:** Khi hai đại lượng $x(t)$ và $y(t)$ bị "buộc" vào nhau bởi một phương trình hình học $F(x, y) = 0$ (như $x^2 + y^2 = 25$), chúng không thể biến thiên độc lập. Đạo hàm hai vế theo thời gian $t$ sẽ biến ràng buộc về *vị trí* thành ràng buộc về *tốc độ* $\frac{dx}{dt}$ và $\frac{dy}{dt}$.

## 3. Định nghĩa, Định lý và Quy trình chuẩn xác

Tại $x_n$, phương trình tiếp tuyến của đồ thị $y = f(x)$ là $y = f(x_n) + f'(x_n)(x - x_n)$. Cho $y = 0$ và giải tìm $x$, ta nhận được công thức lặp.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Lặp Newton).** Cho $f$ khả vi và điểm xuất phát $x_0$. Dãy lặp Newton được xác định bởi:

$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}, \qquad n = 0, 1, 2, \dots$$

với điều kiện $f'(x_n) \ne 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hội tụ bậc hai).** Giả sử $f$ có đạo hàm cấp hai liên tục gần nghiệm $r$, với $f(r) = 0$ và $f'(r) \ne 0$ (nghiệm đơn). Khi đó với $x_n$ đủ gần $r$:

$$x_{n+1} - r = \frac{f''(\xi_n)}{2f'(x_n)}(x_n - r)^2,$$

với $\xi_n$ nằm giữa $x_n$ và $r$. Do đó tồn tại $\delta > 0$ và hằng số $M$ sao cho nếu $\lvert x_0 - r\rvert < \delta$ thì dãy hội tụ về $r$ và $\lvert x_{n+1} - r\rvert \le M\lvert x_n - r\rvert^2$.
</div>

**Quy trình 4 bước giải bài toán tốc độ liên quan:**
1. **Vẽ hình, đặt biến:** Đặt tên cho các đại lượng thay đổi theo thời gian $t$ và ghi rõ tốc độ nào đã biết, tốc độ nào cần tìm.
2. **Lập hệ thức tổng quát:** Viết phương trình liên hệ giữa các đại lượng **đúng tại mọi thời điểm $t$** (tuyệt đối chưa thay số ở bước này).
3. **Đạo hàm theo $t$:** Áp dụng quy tắc chuỗi / đạo hàm hàm ẩn hai vế theo $t$.
4. **Thay số tại thời điểm cần xét:** Bây giờ mới thay các giá trị tức thời để tìm tốc độ chưa biết.

## 4. Bản chất toán học và chứng minh ("Tại sao lại thế?")

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Khai triển Taylor bậc nhất có phần dư Lagrange (sẽ chứng minh đầy đủ ở Chương 4 & 8) cho $f(r)$ quanh $x_n$:

$$0 = f(r) = f(x_n) + f'(x_n)(r - x_n) + \frac{1}{2}f''(\xi_n)(r - x_n)^2.$$

Chia hai vế cho $f'(x_n) \ne 0$ và chuyển vế:

$$x_n - \frac{f(x_n)}{f'(x_n)} - r = \frac{f''(\xi_n)}{2f'(x_n)}(x_n - r)^2 \implies x_{n+1} - r = \frac{f''(\xi_n)}{2f'(x_n)}(x_n - r)^2.$$

Vì $f'(r) \ne 0$ và $f', f''$ liên tục, có $\delta > 0$ sao cho trên $[r-\delta, r+\delta]$ ta có $\lvert f'\rvert \ge m > 0$ và $\lvert f''\rvert \le K$. Đặt $M = \frac{K}{2m}$ và thu nhỏ $\delta$ để $M\delta < 1$. Nếu $\lvert x_n - r\rvert < \delta$ thì:

$$\lvert x_{n+1} - r\rvert \le M\lvert x_n - r\rvert^2 \le (M\delta)\lvert x_n - r\rvert < \delta.$$

Bằng quy nạp, sai số giảm ít nhất theo cấp số nhân công bội $M\delta < 1$, nên $x_n \to r$ với tốc độ bình phương sai số.
</div>

**Bản chất toán học cần nhớ:**
- **Hội tụ bậc hai nghĩa là gì?** Nếu sai số hiện tại cỡ $10^{-2}$, bước sau sai số bình phương lên còn cỡ $(10^{-2})^2 = 10^{-4}$, rồi $10^{-8}$, rồi $10^{-16}$ — **số chữ số đúng gần như gấp đôi sau mỗi bước!** Trong khi phương pháp chia đôi (bisection) chỉ thêm được khoảng $0{,}3$ chữ số mỗi bước.
- **Tại sao không được thay số trước khi đạo hàm trong tốc độ liên quan?** Nếu thay $x = 3$ vào $x^2 + y^2 = 25$ ngay từ đầu, phương trình bị đóng băng thành hằng số, đạo hàm ra $0 = 0$ làm mất sạch thông tin chuyển động $\frac{dx}{dt}$!

<div class="content-box warning-box textbook-block" markdown="1">
**Khi nào phương pháp Newton thất bại?**

- **$f'(x_n) = 0$ hoặc rất nhỏ:** Tiếp tuyến nằm ngang (hoặc gần nằm ngang), không cắt trục hoành hoặc bắn $x_{n+1}$ ra rất xa.
- **Xuất phát quá xa nghiệm:** Dãy có thể dao động kẹt vòng lặp (như $0 \to 1 \to 0$ với $x^3 - 2x + 2$) hoặc chạy sang nghiệm khác không mong muốn.
- **$f'(r)$ không tồn tại:** Với $f(x) = x^{1/3}$ tại $r = 0$, ta có $x_{n+1} = x_n - \dfrac{x_n^{1/3}}{\tfrac{1}{3}x_n^{-2/3}} = -2x_n$, dãy phân kỳ ra vô cực với mọi $x_0 \ne 0$.
- **Nghiệm bội ($f'(r) = 0$):** Vẫn có thể hội tụ nhưng mất tính bậc hai, chỉ còn hội tụ tuyến tính chậm chạp (xem bài tập 6).
</div>

## 5. Ví dụ minh họa và thí nghiệm khám phá

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính $\sqrt{2}$ — Phương pháp Babylon).** Đặt $f(x) = x^2 - 2$. Công thức Newton là:

$$x_{n+1} = x_n - \frac{x_n^2 - 2}{2x_n} = \frac{1}{2}\left(x_n + \frac{2}{x_n}\right).$$

Xuất phát từ $x_0 = 1$:

| $n$ | $x_n$ | Sai số $\lvert x_n - \sqrt{2}\rvert$ |
|---|---|---|
| $0$ | $1$ | $4{,}1 \cdot 10^{-1}$ |
| $1$ | $1{,}5$ | $8{,}6 \cdot 10^{-2}$ |
| $2$ | $1{,}416667$ | $2{,}5 \cdot 10^{-3}$ |
| $3$ | $1{,}4142157$ | $2{,}1 \cdot 10^{-6}$ |
| $4$ | $1{,}41421356237$ | $1{,}6 \cdot 10^{-12}$ |

Chỉ sau $4$ bước đã đúng $12$ chữ số thập phân! Đây chính là thuật toán Babylon cổ đại tính căn bậc hai bằng cách lấy trung bình cộng hai cạnh của hình chữ nhật có diện tích $2$.
</div>

{% include interactive-frame.html path="interactives/chapter03/newton-method.html" title="Phương pháp Newton" description="Kéo x₀, tăng số bước và xem sai số giảm." height="700px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giải phương trình bậc ba).** Giải $x^3 - 2x - 5 = 0$ với $x_0 = 2$. Ta có $f'(x) = 3x^2 - 2$:

- $x_1 = 2 - \dfrac{2^3 - 2(2) - 5}{3(2)^2 - 2} = 2 - \dfrac{-1}{10} = 2{,}1$,
- $x_2 = 2{,}1 - \dfrac{0{,}061}{11{,}23} \approx 2{,}094568$,
- $x_3 \approx 2{,}0945515$.

Nghiệm gần đúng $r \approx 2{,}0945515$ đạt độ chính xác $7$ chữ số sau chỉ $3$ bước lặp.
</div>

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá.** Hãy thử chạy trên mô phỏng Newton hoặc tự tính $3$ bước cho ba tình huống sau:
1. Với $f(x) = x^2 - 2$, để đạt sai số $< 10^{-12}$ từ $[1, 2]$, phương pháp **chia đôi** cần khoảng $40$ bước ($\frac{1}{2^{40}} \approx 9\cdot 10^{-13}$), trong khi Newton chỉ cần $4$ bước!
2. Với $f(x) = x^3 - 2x + 2$ xuất phát từ $x_0 = 0$: tính $x_1, x_2, x_3$.
3. Với $f(x) = x^2$ xuất phát từ $x_0 = 1$: tính $x_1, x_2, x_3$.

Hãy trả lời 2 câu hỏi sau:
- Ở tình huống 2, dãy lặp đi đâu? Tại sao?
- Ở tình huống 3, sai số giảm theo quy luật nào thay vì bình phương lên?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

- Tình huống 2: $x_1 = 0 - \frac{2}{-2} = 1$, $x_2 = 1 - \frac{1}{1} = 0$, $x_3 = 1 \dots$ Dãy bị **kẹt vĩnh viễn** trong chu kỳ $0 \to 1 \to 0$ và không bao giờ tiến về nghiệm thực $r \approx -1{,}769$!
- Tình huống 3: $x_{n+1} = x_n - \frac{x_n^2}{2x_n} = \frac{x_n}{2}$ ($1 \to 0{,}5 \to 0{,}25 \to 0{,}125$). Vì $r = 0$ là nghiệm kép ($f'(0) = 0$), sai số chỉ giảm một nửa mỗi bước (hội tụ tuyến tính), chậm hơn hẳn nghiệm đơn.

</details>
</div>

## Video ngắn

{% include reel.html src="newton-method.mp4" caption="Phương pháp Newton tìm √2 từ x₀ = 3: số chữ số đúng gần như gấp đôi mỗi bước, so với chia đôi; cách người Babylon tính √2 bằng trung bình hai cạnh hình chữ nhật, giải cos x = x đúng 7 chữ số thập phân sau ba bước, khi Newton kẹt vòng 0 → 1 → 0 với x³ − 2x + 2, và nghiệm kép f(x) = x² làm nó chậm như chia đôi (video không lời, khoảng 3 phút 11 giây)." %}

{% include reel.html src="calc-0305-newton-convergence.mp4" caption="Tốc độ hội tụ bậc hai của phương pháp Newton-Raphson, 3 bước tính √2, 3 cái bẫy thường gặp (f′ = 0, chu kỳ, nghiệm bội) và chiến lược kết hợp Chia đôi + Newton (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## Tốc độ liên quan

Nếu các đại lượng $x(t), y(t)$ liên hệ bởi một phương trình $F(x, y) = 0$ đúng với mọi $t$, đạo hàm hai vế theo $t$ (quy tắc chuỗi, đạo hàm hàm ẩn ở bài 02_03) cho hệ thức trực tiếp giữa $\dfrac{dx}{dt}$ và $\dfrac{dy}{dt}$.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Cái thang trượt).** Thang dài $5\text{ m}$ dựa vào tường. Chân thang trượt ra xa tường với tốc độ $0{,}5\text{ m/s}$. Khi chân thang cách tường $3\text{ m}$, đỉnh thang trượt xuống nhanh bao nhiêu?

Gọi $x$ là khoảng cách chân thang đến tường, $y$ là độ cao đỉnh thang. Hệ thức đúng mọi lúc: $x^2 + y^2 = 25$. Đạo hàm hai vế theo $t$:

$$2x\frac{dx}{dt} + 2y\frac{dy}{dt} = 0.$$

Tại thời điểm $x = 3\text{ m}$ thì $y = \sqrt{25 - 9} = 4\text{ m}$, thay $\dfrac{dx}{dt} = 0{,}5\text{ m/s}$:

$$\frac{dy}{dt} = -\frac{x}{y}\frac{dx}{dt} = -\frac{3}{4} \cdot 0{,}5 = -0{,}375\text{ m/s}.$$

Đỉnh thang đi xuống với tốc độ $0{,}375\text{ m/s}$. Chú ý khi $y \to 0$ thì $\lvert dy/dt\rvert \to \infty$: trong thực tế, đỉnh thang sẽ tách khỏi tường trước khi kịp đạt tốc độ vô hạn.
</div>

{% include interactive-frame.html path="interactives/chapter03/ladder-related-rates.html" title="Cái thang trượt" description="Bấm Chạy hoặc kéo chân thang; so dx/dt với dy/dt." height="700px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bể hình nón).** Bể hình nón ngược có bán kính đáy $2\text{ m}$ và cao $4\text{ m}$. Nước chảy vào với tốc độ $2\text{ m}^3\text{/phút}$. Khi mực nước cao $3\text{ m}$, mực nước dâng nhanh bao nhiêu?

Ở độ cao $h$, mặt nước là hình tròn bán kính $r = \frac{h}{2}$ (tam giác đồng dạng). Thể tích nước là:

$$V = \frac{1}{3}\pi r^2 h = \frac{\pi h^3}{12}.$$

Đạo hàm theo $t$: $\dfrac{dV}{dt} = \dfrac{\pi h^2}{4}\dfrac{dh}{dt}$. Thay $h = 3$ và $\dfrac{dV}{dt} = 2$:

$$\frac{dh}{dt} = \frac{4 \cdot 2}{9\pi} = \frac{8}{9\pi} \approx 0{,}283\text{ m/phút}.$$
</div>

## 6. Ứng dụng

Phương pháp Newton và đạo hàm theo thời gian là liên kết trực tiếp sang tối ưu hóa số và phân tích động lực kinh tế.

### Nhóm A – Học máy: Bước Newton trong tối ưu hóa

Tìm cực tiểu của hàm trơn $f(x)$ chính là tìm nghiệm của phương trình $f'(x) = 0$. Áp dụng phương pháp Newton cho hàm $f'$, ta thu được **phương pháp Newton–Raphson trong tối ưu**:

$$x_{n+1} = x_n - \frac{f'(x_n)}{f''(x_n)}.$$

Chẳng hạn với $f(x) = x - \ln x$ trên $(0, \infty)$: $f'(x) = 1 - \frac{1}{x}$, $f''(x) = \frac{1}{x^2}$, suy ra $x_{n+1} = 2x_n - x_n^2$ và $1 - x_{n+1} = (1 - x_n)^2$. Từ $x_0 = 0{,}5$, dãy tiến $0{,}75 \to 0{,}9375 \to 0{,}99609 \to \dots \to 1$, sai số bình phương lên mỗi bước.

So với thuật toán giảm gradient $x_{n+1} = x_n - \eta f'(x_n)$, bước Newton tự động chọn "tốc độ học" thích nghi $\eta = \dfrac{1}{f''(x_n)}$ dựa trên độ cong của hàm. Trong bài toán nhiều biến (chương 12), $f''$ được thay bằng **ma trận Hessian**.

### Nhóm B – Kinh tế học: Tốc độ biến động chi phí

Giả sử hàm chi phí sản xuất theo sản lượng $q$ là $C(q) = 0{,}01q^2 + 5q + 200$ (nghìn đồng), và nhà máy đang tăng sản lượng với tốc độ $\dfrac{dq}{dt} = 10$ đơn vị/tuần. Khi sản lượng đạt $q = 100$, tốc độ tăng chi phí hàng tuần là:

$$\frac{dC}{dt} = C'(q)\frac{dq}{dt} = (0{,}02 \cdot 100 + 5) \cdot 10 = 70\text{ nghìn đồng/tuần}.$$

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá & Mở rộng, tiếp nối bởi bộ bài tập tổng hợp Demidovich Chương 3.

**Tầng 1 – Tính toán (Computational).**

1. Viết công thức lặp Newton tính $\sqrt[3]{5}$ và tính $x_1, x_2$ từ $x_0 = 2$.
2. Bóng bay hình cầu được bơm với tốc độ $100\text{ cm}^3\text{/s}$. Bán kính tăng nhanh bao nhiêu khi $r = 5\text{ cm}$?

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $f(x) = x^3 - 5$: $x_{n+1} = x_n - \dfrac{x_n^3 - 5}{3x_n^2} = \dfrac{2x_n^3 + 5}{3x_n^2}$. $x_1 = \tfrac{21}{12} = 1{,}75$, $x_2 \approx 1{,}7109$ (giá trị đúng $1{,}70998$).
2. $V = \tfrac{4}{3}\pi r^3$, $\dfrac{dV}{dt} = 4\pi r^2\dfrac{dr}{dt}$, nên $\dfrac{dr}{dt} = \dfrac{100}{100\pi} = \dfrac{1}{\pi} \approx 0{,}318\text{ cm/s}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh lặp Newton cho $f(x) = \tfrac{1}{x} - a$ ($a > 0$) là $x_{n+1} = x_n(2 - ax_n)$: tính $1/a$ chỉ bằng phép nhân và trừ (thuật toán chia phần cứng trong CPU).
4. Một người cao $1{,}8\text{ m}$ đi ra xa cột đèn cao $6\text{ m}$ với tốc độ $1{,}2\text{ m/s}$. Bóng người dài ra nhanh bao nhiêu? Đầu bóng di chuyển nhanh bao nhiêu?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $f'(x) = -\tfrac{1}{x^2}$, $x_{n+1} = x_n + x_n^2\left(\tfrac{1}{x_n} - a\right) = 2x_n - ax_n^2$.
4. Gọi $x$ là khoảng cách đến cột, $s$ là chiều dài bóng. Tam giác đồng dạng: $\dfrac{s}{1{,}8} = \dfrac{x+s}{6}$, nên $s = \tfrac{3}{7}x$. $\dfrac{ds}{dt} = \tfrac{3}{7}\cdot 1{,}2 \approx 0{,}514\text{ m/s}$. Đầu bóng ở vị trí $x + s$, tốc độ $1{,}2 + 0{,}514 \approx 1{,}714\text{ m/s}$, không phụ thuộc $x$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Với $f(x) = \arctan x$, thử Newton từ $x_0 = 1$ và $x_0 = 1{,}5$. Hiện tượng gì xảy ra?
6. Áp dụng Newton cho $f(x) = x^2$ (nghiệm kép $r = 0$). Chứng minh $x_{n+1} = x_n/2$. Vì sao Định lý 1 không áp dụng được? Đề xuất một sửa đổi cho nghiệm bội $m$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $x_{n+1} = x_n - (1 + x_n^2)\arctan x_n$. Từ $x_0 = 1$: $x_1 \approx -0{,}571$, $x_2 \approx 0{,}117$, $x_3 \approx -0{,}001$, hội tụ về $0$. Từ $x_0 = 1{,}5$: $x_1 \approx -1{,}694$, $x_2 \approx 2{,}321$, dãy đổi dấu và $\lvert x_n\rvert$ tăng, phân kỳ. Ngưỡng chuyển là $x_0 \approx 1{,}39$.
6. $x_n - \dfrac{x_n^2}{2x_n} = \dfrac{x_n}{2}$: hội tụ tuyến tính. Định lý 1 cần $f'(r) \ne 0$. Với nghiệm bội $m$, dùng $x_{n+1} = x_n - m\dfrac{f(x_n)}{f'(x_n)}$ (với $f = x^2$, $m = 2$ cho nghiệm đúng sau một bước).
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* So sánh ưu và nhược điểm của **phương pháp Newton** và **phương pháp chia đôi (bisection)**: khi nào nên kết hợp cả hai trong phần mềm thực tế?
8. *(Tư duy phản biện)* Một bạn giải bài toán cái thang (Ví dụ 3) bằng cách thay ngay $x = 3$ vào $x^2 + y^2 = 25$ để được $9 + y^2 = 25 \implies y = 4$, rồi đạo hàm hai vế theo $t$ được $2y\frac{dy}{dt} = 0 \implies \frac{dy}{dt} = 0$. Lỗi sai nằm ở đâu và tại sao nó mâu thuẫn với vật lý?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Chia đôi chậm ($O(2^{-n})$) nhưng *luôn chắc chắn hội tụ* nếu $f(a)f(b) < 0$ và không cần tính đạo hàm $f'$. Newton siêu nhanh (hội tụ bậc hai) nhưng có thể phân kỳ nếu $x_0$ xa nghiệm hoặc $f' \approx 0$. Phần mềm giải phương trình thực tế (như `scipy.optimize.brentq` hay các bộ giải lai) thường dùng chia đôi vài bước để thu hẹp khoảng an toàn, rồi chuyển sang Newton/dây cung để chốt nghiệm nhanh.
8. Khi thay $x = 3$ trước khi đạo hàm, ta đã coi $x$ là hằng số ($\frac{dx}{dt} = 0$), tức giả sử chân thang đứng yên thì dĩ nhiên đỉnh thang cũng đứng yên! Quy tắc bắt buộc: chỉ thay giá trị tức thời **sau khi** đã đạo hàm.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Nếu không tính được công thức đạo hàm $f'(x_n)$ (hoặc tính quá tốn kém), ta có thể thay $f'(x_n)$ bằng hệ số góc cát tuyến $\dfrac{f(x_n) - f(x_{n-1})}{x_n - x_{n-1}}$ — đó là **phương pháp dây cung (secant method)**. Hãy viết công thức lặp dây cung và tìm hiểu xem bậc hội tụ của nó có còn bằng $2$ không (gợi ý: tỷ lệ vàng $\varphi \approx 1{,}618$!).
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Công thức: $x_{n+1} = x_n - f(x_n)\dfrac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}$. Phương pháp dây cung chỉ cần tính $1$ giá trị hàm mới mỗi bước (không cần $f'$) và đạt bậc hội tụ siêu tuyến tính $\varphi = \dfrac{1+\sqrt{5}}{2} \approx 1{,}618$.
{: start="9"}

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
10. Tối đa hóa $x(a-x)^2 \implies x = \dfrac{a}{3}$, phần kia $\dfrac{2a}{3}$.

</details>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phương pháp Newton:** $x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}$ lấy giao điểm của tiếp tuyến với trục hoành. Gần nghiệm đơn ($f'(r) \ne 0$), phương pháp **hội tụ bậc hai** (số chữ số đúng gần gấp đôi mỗi bước).
- **Giới hạn của Newton:** Thất bại khi $f'(x_n) \approx 0$, xuất phát quá xa nghiệm (kẹt vòng hoặc phân kỳ), hoặc $f'(r)$ không tồn tại; với nghiệm bội chỉ hội tụ tuyến tính.
- **Tốc độ liên quan:** Viết hệ thức hình học đúng tại mọi thời điểm $t$, đạo hàm hai vế theo $t$ bằng quy tắc chuỗi, **sau cùng mới thay số**.
- **Newton trong tối ưu:** Áp dụng cho $f'(x) = 0$ cho bước cập nhật $x_{n+1} = x_n - \dfrac{f'(x_n)}{f''(x_n)}$ với tốc độ học tự động $\eta = \dfrac{1}{f''(x_n)}$.
</div>
