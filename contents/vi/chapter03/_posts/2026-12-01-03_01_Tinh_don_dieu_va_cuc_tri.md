---
layout: post
title: "Tính đơn điệu và cực trị"
chapter: '03'
order: 1
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Tìm khoảng tăng giảm bằng dấu của f', điểm tới hạn, dấu hiệu cực trị bậc nhất và bậc hai, giá trị lớn nhất và nhỏ nhất trên một đoạn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này bạn có thể:

- giải thích được *vì sao* dấu của đạo hàm $f'$ quyết định chiều tăng, giảm và vị trí các đỉnh, đáy của đồ thị;
- tìm đúng toàn bộ điểm tới hạn (bao gồm cả nơi $f'(c) = 0$ và nơi $f'(c)$ không tồn tại);
- áp dụng và so sánh được dấu hiệu cực trị bậc nhất và dấu hiệu cực trị bậc hai;
- tìm giá trị lớn nhất, nhỏ nhất của hàm liên tục trên một đoạn đóng $[a, b]$ và giải các bài toán thực tế về nồng độ thuốc, lợi nhuận, bất đẳng thức.

</div>

## 1. Bài toán mở đầu: Theo dõi nồng độ thuốc trong máu

Sau khi bệnh nhân uống một liều thuốc, nồng độ thuốc trong máu theo thời gian $t$ (giờ) được mô hình hóa bởi:

$$C(t) = 5t e^{-0{,}5t} \quad (\text{mg/L}), \qquad t \ge 0.$$

Phòng xét nghiệm đo nhanh nồng độ tại một số thời điểm rời rạc:

| Thời gian $t$ (giờ) | $0$ | $1$ | $2$ | $3$ | $4$ | $6$ |
|---|---|---|---|---|---|---|
| Nồng độ $C(t)$ (mg/L) | $0$ | $3{,}03$ | $3{,}68$ | $3{,}35$ | $2{,}71$ | $1{,}49$ |

**Câu hỏi:** Nhìn bảng số liệu, nồng độ tăng từ $t=0$ đến khoảng $t=2$, rồi giảm dần. Nhưng bác sĩ cần câu trả lời chính xác tuyệt đối để bảo đảm thuốc không vượt ngưỡng độc $4\text{ mg/L}$:
1. Nồng độ đạt đỉnh tại đúng $t = 2$ giờ hay tại một thời điểm lẻ như $t = 1{,}85$ hoặc $2{,}12$ giờ?
2. Sau đỉnh đó, liệu thuốc có tăng trở lại một lần nữa không?

Thay vì thử hàng trăm giá trị $t$ khác nhau, đạo hàm $C'(t)$ cho ta biết chính xác *khoảng nào hàm tăng*, *khoảng nào hàm giảm*, và *đỉnh cao nhất nằm ở đâu*.

## 2. Trực giác hình học: Độ dốc tiếp tuyến và đỉnh, đáy đồ thị

![Tính đơn điệu và cực trị của x^3 - 3x]({{ site.baseurl }}/img/chapter03/03_01_monotonicity_extrema.svg)
*Dấu của đạo hàm $f'(x)$ quyết định khoảng đồng biến ($f'>0$), nghịch biến ($f'<0$) và các điểm cực đại, cực tiểu của $f(x) = x^3 - 3x$.*

Trước khi phát biểu các định lý, hãy quan sát mối liên hệ trực quan giữa hình dáng đồ thị $y = f(x)$ và độ dốc $f'(x)$ của tiếp tuyến:

1. **Tiếp tuyến dốc lên hay dốc xuống:** Nếu $f'(x) > 0$ trên một khoảng, tiếp tuyến luôn nghiêng lên sang phải nên đồ thị đi lên ($f$ tăng). Ngược lại, $f'(x) < 0$ làm tiếp tuyến nghiêng xuống nên đồ thị đi xuống ($f$ giảm).
2. **Tại đỉnh đồi và đáy thung lũng:** Khi chuyển từ đi lên sang đi xuống (hoặc ngược lại), độ dốc tiếp tuyến phải chuyển từ dương sang âm. Điều này chỉ xảy ra theo hai cách:
   - Đồ thị trơn tru lượn qua đỉnh/đáy, tại đó tiếp tuyến nằm ngang: $f'(c) = 0$.
   - Đồ thị có góc nhọn hoặc mũi nhọn (như $f(x) = \lvert x\rvert$ tại $x=0$), tại đó $f'(c)$ không tồn tại.
3. **Cảnh báo trực giác — "bậc thềm":** Tiếp tuyến nằm ngang ($f'(c) = 0$) *chưa chắc* là cực trị! Chẳng hạn $f(x) = x^3$ có tiếp tuyến nằm ngang tại $x = 0$, nhưng bên trái tiếp tuyến dốc lên ($f' > 0$) và bên phải vẫn tiếp tục dốc lên ($f' > 0$). Do đó cần kiểm tra **sự đổi dấu** của $f'$ khi đi qua $c$.
4. **Hiệu ứng đầu mút trên đoạn $[a, b]$:** Nếu ta cắt đồ thị trên một đoạn đóng $[a, b]$, giá trị cao nhất hoặc thấp nhất có thể rơi vào hai đầu mút $a, b$ mà không cần tiếp tuyến nằm ngang tại đó.

## 3. Định nghĩa và Định lý chuẩn xác

Từ Hệ quả 1 bài 02_05 (suy ra từ định lý Lagrange), trên một khoảng: $f' > 0$ thì $f$ tăng ngặt, $f' < 0$ thì $f$ giảm ngặt. Vậy muốn biết hàm đơn điệu ở đâu, ta xét dấu $f'$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cực trị và điểm tới hạn).**
- Hàm $f$ đạt *cực đại địa phương* tại $c$ nếu $f(c) \ge f(x)$ với mọi $x$ đủ gần $c$; đạt *cực tiểu địa phương* nếu $f(c) \le f(x)$ với mọi $x$ đủ gần $c$.
- Điểm trong $c$ của miền xác định là *điểm tới hạn* (critical point) nếu $f'(c) = 0$ hoặc $f'(c)$ không tồn tại.
</div>

Theo định lý Fermat (bài 02_05), cực trị địa phương tại điểm trong chỉ có thể xảy ra ở điểm tới hạn. Để phân loại điểm tới hạn nào thực sự là cực trị, ta có hai dấu hiệu chuẩn.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Dấu hiệu bậc nhất).** Cho $f$ liên tục tại điểm tới hạn $c$ và khả vi ở lân cận $c$ (có thể trừ tại $c$).
- Nếu $f'$ đổi dấu từ $+$ sang $-$ khi qua $c$ thì $f$ đạt cực đại địa phương tại $c$.
- Nếu $f'$ đổi dấu từ $-$ sang $+$ thì $f$ đạt cực tiểu địa phương tại $c$.
- Nếu $f'$ không đổi dấu khi qua $c$ thì $c$ không phải cực trị.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dấu hiệu bậc hai).** Giả sử $f'(c) = 0$ và $f''(c)$ tồn tại.
- Nếu $f''(c) < 0$ thì $f$ đạt cực đại địa phương tại $c$.
- Nếu $f''(c) > 0$ thì $f$ đạt cực tiểu địa phương tại $c$.
- Nếu $f''(c) = 0$ thì dấu hiệu này **không kết luận được** (cần quay về dấu hiệu bậc nhất).
</div>

Khi cần tìm **giá trị lớn nhất và nhỏ nhất toàn cục** trên một đoạn đóng $[a, b]$, định lý Weierstrass (bài 01_06) bảo đảm hàm liên tục luôn đạt max và min trên $[a, b]$. Chúng chỉ có thể nằm tại điểm tới hạn trong $(a, b)$ hoặc tại hai đầu mút $a, b$:
1. Tìm tất cả điểm tới hạn $c \in (a, b)$.
2. Tính $f(c)$ tại các điểm tới hạn đó và $f(a), f(b)$ ở hai đầu mút.
3. Số lớn nhất là max toàn cục, số nhỏ nhất là min toàn cục trên $[a, b]$.

## 4. Bản chất toán học và chứng minh ("Tại sao lại thế?")

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1 (trường hợp đổi dấu $+$ sang $-$).** Vì $f'$ đổi dấu từ $+$ sang $-$ tại $c$, tồn tại $\delta > 0$ sao cho $f' > 0$ trên $(c-\delta, c)$ và $f' < 0$ trên $(c, c+\delta)$.
- Với mọi $x \in (c-\delta, c)$, định lý Lagrange cho $f(c) - f(x) = f'(\xi)(c - x) > 0$ (do $f'(\xi) > 0$ và $c - x > 0$), suy ra $f(x) < f(c)$.
- Với mọi $x \in (c, c+\delta)$, $f(x) - f(c) = f'(\xi)(x - c) < 0$ (do $f'(\xi) < 0$ và $x - c > 0$), suy ra $f(x) < f(c)$.

Vậy $f(x) \le f(c)$ với mọi $x \in (c-\delta, c+\delta)$, tức $c$ là cực đại địa phương. Trường hợp ngược lại chứng minh tương tự.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2.** Giả sử $f'(c) = 0$ và $f''(c) < 0$. Theo định nghĩa đạo hàm cấp hai:

$$f''(c) = \lim_{h \to 0} \frac{f'(c+h) - f'(c)}{h} = \lim_{h \to 0} \frac{f'(c+h)}{h} < 0.$$

Theo tính giữ dấu của giới hạn, với $h \ne 0$ đủ nhỏ ta có $\dfrac{f'(c+h)}{h} < 0$.
- Khi $h < 0$ (bên trái $c$): mẫu âm nên tử $f'(c+h) > 0$.
- Khi $h > 0$ (bên phải $c$): mẫu dương nên tử $f'(c+h) < 0$.

Như vậy $f'$ đổi dấu từ $+$ sang $-$ khi qua $c$. Áp dụng Định lý 1, $f$ đạt cực đại địa phương tại $c$.
</div>

**Điểm cần lưu ý:**
- **Bản chất hình học của $f''(c)$:** Đạo hàm cấp hai $f''(c)$ đo tốc độ thay đổi của độ dốc. Nếu $f'(c) = 0$ và $f''(c) < 0$, độ dốc đang bằng $0$ và *đang giảm* — nghĩa là trước $c$ độ dốc dương (đồ thị đi lên) và sau $c$ độ dốc âm (đồ thị đi xuống), tạo thành đỉnh lồi lên!
- **Tại sao $f''(c) = 0$ vô định?** Ba hàm $f(x) = x^4$, $g(x) = -x^4$, $h(x) = x^3$ đều có $f'(0) = f''(0) = 0$, nhưng tại $x = 0$ chúng lần lượt là cực tiểu, cực đại, và không phải cực trị.
- **Đừng bỏ sót điểm không khả vi:** Định lý 2 chỉ áp dụng được khi $f'(c) = 0$ và $f''(c)$ tồn tại. Tại các điểm góc nhọn như $x = 0$ của $\lvert x\rvert$ hay $x^{2/3}$, dấu hiệu bậc hai bất lực, chỉ có dấu hiệu bậc nhất phát hiện được cực trị.

## 5. Ví dụ minh họa và thí nghiệm khám phá

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Xét $f(x) = x^3 - 3x^2 - 9x + 5$.

Ta có $f'(x) = 3x^2 - 6x - 9 = 3(x+1)(x-3)$. Bảng xét dấu:

| $x$ | $(-\infty,-1)$ | $-1$ | $(-1,3)$ | $3$ | $(3,\infty)$ |
|---|---|---|---|---|---|
| $f'$ | $+$ | $0$ | $-$ | $0$ | $+$ |
| $f$ | tăng | cực đại $10$ | giảm | cực tiểu $-22$ | tăng |

Kiểm tra nhanh bằng dấu hiệu bậc hai: $f''(x) = 6x - 6$, cho $f''(-1) = -12 < 0$ (cực đại) và $f''(3) = 12 > 0$ (cực tiểu).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Điểm tới hạn không khả vi).** Xét $f(x) = \lvert x^2 - 1\rvert$.

Hàm xác định trên $\mathbb{R}$, có $f'(x) = 2x$ khi $\lvert x\rvert > 1$ và $f'(x) = -2x$ khi $\lvert x\rvert < 1$. Điểm tới hạn gồm $x = \pm 1$ (không khả vi) và $x = 0$ ($f'(0) = 0$). Xét dấu $f'$ cho thấy $f$ đạt cực tiểu bằng $0$ tại $x = \pm 1$ và cực đại địa phương bằng $1$ tại $x = 0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Max, min trên một đoạn).** Tìm max, min của $f(x) = x^3 - 3x^2 - 9x + 5$ trên $[-2, 4]$ và trên $[-2, 0]$.

- Trên $[-2, 4]$: Hai điểm tới hạn $-1, 3$ đều nằm trong $(-2, 4)$. Tính $f(-2) = 3$, $f(-1) = 10$, $f(3) = -22$, $f(4) = -15$. Vậy $\max = 10$ tại $x = -1$, $\min = -22$ tại $x = 3$.
- Trên $[-2, 0]$: Chỉ có điểm tới hạn $-1 \in (-2, 0)$. So sánh $f(-2) = 3$, $f(-1) = 10$, $f(0) = 5$: $\max = 10$ tại $x = -1$ và $\min = 3$ tại đầu mút $x = -2$. Đầu mút có thể là nơi đạt cực trị toàn cục!
</div>

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá.** Xét 6 hàm số quanh điểm $x = 0$:

| Hàm $f(x)$ | $f'(0)$ | $f''(0)$ | Dấu $f'$ trên $(-\delta, 0)$ | Dấu $f'$ trên $(0, \delta)$ | Kết luận tại $x = 0$ |
|---|---|---|---|---|---|
| $x^2$ | $0$ | $2$ | $-$ | $+$ | Cực tiểu |
| $x^4$ | $0$ | $0$ | $-$ | $+$ | Cực tiểu |
| $-x^4$ | $0$ | $0$ | $+$ | $-$ | Cực đại |
| $x^3$ | $0$ | $0$ | $+$ | $+$ | Không cực trị |
| $\lvert x\rvert$ | không tồn tại | không tồn tại | $-$ | $+$ | Cực tiểu |
| $x^{2/3}$ | không tồn tại | không tồn tại | $-$ | $+$ | Cực tiểu |

Hãy tự trả lời 3 câu hỏi sau từ bảng trên:
1. Tại sao ba hàm $x^4, -x^4, x^3$ có cùng $f'(0) = 0$ và $f''(0) = 0$ nhưng kết cục hoàn toàn khác nhau?
2. Trong bảng trên, những hàm nào mà dấu hiệu bậc hai (Định lý 2) *không* dùng được?
3. Liệu một hàm có thể đạt cực tiểu tại $x = 0$ mà $f$ không khả vi tại $0$, thậm chí không liên tục tại $0$ không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì $f''(0) = 0$ chỉ nói rằng độ cong bậc 2 triệt tiêu, còn hình dáng thực sự quanh $0$ phụ thuộc vào bậc cao hơn ($x^4$ là bậc chẵn hướng lên, $-x^4$ bậc chẵn hướng xuống, $x^3$ bậc lẻ đổi hướng cong).
2. Định lý 2 chỉ kết luận được cho $x^2$ ($f''(0)=2>0$). Cả 5 hàm còn lại đều rơi vào trường hợp $f''(0)=0$ hoặc $f'(0)$ không tồn tại, buộc phải dùng Định lý 1 (xét đổi dấu $f'$).
3. Có! Ví dụ $\lvert x\rvert$ không khả vi tại $0$ vẫn đạt cực tiểu; hoặc hàm gián đoạn $f(x) = x^2$ với $x \ne 0$ và $f(0) = -1$ vẫn đạt cực tiểu địa phương tại $0$ (tuy nhiên Định lý 1 đòi hỏi $f$ liên tục tại $c$).

</details>
</div>

## Video ngắn

{% include reel.html src="monotone-extrema-probe.mp4" caption="Tiếp tuyến tô màu theo dấu độ dốc: f′ > 0 hàm tăng, f′ < 0 hàm giảm; điểm tới hạn, kiểm tra đổi dấu, x³ và |x|, đoạn đóng [−2, 3] và quả bóng ném lên (video không lời, 3 phút 4 giây)." %}

{% include reel.html src="calc-0301-critical-points-tests.mp4" caption="Đào sâu điểm tới hạn và kiểm tra cực trị: phân biệt f′ = 0 không phải cực trị (x³) với điểm không khả vi là cực trị (|x|), tiêu chuẩn đạo hàm cấp 2, trường hợp f″ = 0 và bẫy nối khoảng đơn điệu qua tiệm cận đứng (video có lời, 3 phút 4 giây)." %}

## 6. Ứng dụng

Các khái niệm đơn điệu và cực trị xuất hiện trực tiếp trong ba lĩnh vực nền tảng: tìm đỉnh sinh lý/vật lý, tối ưu kinh tế và chứng minh bất đẳng thức giải tích.

### Nhóm A – Y học và Khoa học tự nhiên

- **Y học (Nồng độ thuốc cực đại):** Quay lại bài toán mở đầu với $C(t) = 5t e^{-0{,}5t}$ ($t \ge 0$). Ta tính đạo hàm:
  $$C'(t) = 5e^{-0{,}5t}(1 - 0{,}5t).$$
  Vì $e^{-0{,}5t} > 0$ mọi $t$, $C'(t) = 0 \iff t = 2$. Khi $t \in [0, 2)$ thì $C'(t) > 0$ (nồng độ tăng liên tục), còn khi $t \in (2, \infty)$ thì $C'(t) < 0$ (nồng độ giảm liên tục về $0$). Do đó nồng độ thuốc đạt đỉnh duy nhất đúng sau $2$ giờ với giá trị:
  $$C(2) = 10e^{-1} \approx 3{,}68\text{ mg/L} < 4\text{ mg/L},$$
  an toàn dưới ngưỡng độc và chắc chắn không tăng trở lại.

### Nhóm B – Kinh tế học

- **Lợi nhuận tối đa và quy tắc $MR = MC$:** Lợi nhuận $P(q) = -0{,}5q^2 + 80q - 500$ (triệu đồng, với $q$ tính bằng nghìn sản phẩm) có $P'(q) = -q + 80$, đổi dấu từ $+$ sang $-$ tại $q = 80$. Lợi nhuận đạt cực đại toàn cục $P(80) = 2700$ triệu đồng. Về bản chất, $P(q) = R(q) - C(q)$ (Doanh thu trừ Chi phí), nên $P'(q) = 0 \iff R'(q) = C'(q)$, tức doanh thu biên bằng chi phí biên ($MR = MC$).

### Nhóm C – Góc bài tập Demidovich: Chứng minh bất đẳng thức bằng đạo hàm

Một ứng dụng kinh điển trong Demidovich (Chương 3, §1, bài 857–860) là chứng minh $f(x) > g(x)$ trên $(a, b)$ bằng cách xét hiệu $h(x) = f(x) - g(x)$, chỉ ra $h(a) \ge 0$ và $h'(x) > 0$.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich (bài 857–858).** Chứng minh $x - \dfrac{x^3}{6} < \sin x < x$ với mọi $x > 0$.

- Xét $h_1(x) = x - \sin x$: $h_1(0) = 0$ và $h_1'(x) = 1 - \cos x \ge 0$ (chỉ bằng $0$ tại các điểm rời rạc), nên $h_1(x) > 0$ với $x > 0$, tức $\sin x < x$.
- Xét $h_2(x) = \sin x - x + \dfrac{x^3}{6}$: $h_2(0) = 0$, $h_2'(x) = \cos x - 1 + \dfrac{x^2}{2}$. Do $h_2'(0) = 0$ và $h_2''(x) = x - \sin x > 0$ (vừa chứng minh), suy ra $h_2'(x) > 0$ và $h_2(x) > 0$ với mọi $x > 0$.
</div>

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá & Mở rộng, tiếp nối bởi phần tuyển chọn Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Tìm khoảng đơn điệu và cực trị của $f(x) = x^4 - 2x^2$.
2. Tìm max, min của $f(x) = x^2 - 4x + 1$ trên $[0, 5]$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $f'(x) = 4x(x-1)(x+1)$. Giảm trên $(-\infty,-1)$ và $(0,1)$, tăng trên $(-1,0)$ và $(1,\infty)$. Cực tiểu $-1$ tại $\pm 1$, cực đại $0$ tại $0$.
2. $f(0) = 1$, $f(2) = -3$, $f(5) = 6$. Max $6$, min $-3$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm cực trị của $f(x) = x^{2/3}(x - 5)$.
4. Tìm cực trị của $f(x) = x \ln x$ trên $(0, \infty)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $f'(x) = \dfrac{5(x-2)}{3x^{1/3}}$. Điểm tới hạn $0$ (không khả vi) và $2$. Cực đại $0$ tại $x = 0$; cực tiểu $f(2) = -3\cdot 2^{2/3} \approx -4{,}76$.
4. $f'(x) = \ln x + 1 = 0$ tại $x = \tfrac{1}{e}$; cực tiểu $-\tfrac{1}{e}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $e^x > 1 + x + \dfrac{x^2}{2}$ với mọi $x > 0$ bằng cách xét đơn điệu.
6. Tìm $a$ để $f(x) = x^3 + ax^2 + 3x$ tăng trên toàn $\mathbb{R}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $g(x) = e^x - 1 - x - \tfrac{x^2}{2}$ có $g(0) = 0$, $g'(x) = e^x - 1 - x > 0$ khi $x > 0$ (bài 02_05).
6. Cần $f'(x) = 3x^2 + 2ax + 3 \ge 0$ với mọi $x$: $\Delta' = a^2 - 9 \le 0$, tức $\lvert a\rvert \le 3$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi phân loại điểm tới hạn $c$, khi nào nên ưu tiên dấu hiệu bậc hai ($f''$) và khi nào *bắt buộc* phải dùng dấu hiệu bậc nhất ($f'$ đổi dấu)?
8. *(Tư duy phản biện)* Xét phát biểu sau: *"Nếu $f$ đạt cực đại địa phương tại $a$ và cực tiểu địa phương tại $b$ trên cùng một miền xác định thì luôn có $f(a) > f(b)$."* Phát biểu này đúng hay sai? Hãy nêu một phản ví dụ cụ thể.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Dấu hiệu bậc hai nhanh gọn khi $f$ trơn, $f'(c) = 0$ và $f''$ dễ tính, khác $0$ tại $c$ (ví dụ đa thức, hàm mũ đơn giản). Bắt buộc dùng dấu hiệu bậc nhất khi $f''(c) = 0$, khi $f'(c)$ không tồn tại (hàm có trị tuyệt đối, căn bậc lẻ $x^{2/3}$), hoặc khi biểu thức $f''$ quá phức tạp.
8. **Sai.** Cực đại/cực tiểu *địa phương* chỉ so sánh trong lân cận nhỏ của từng điểm. Chẳng hạn $f(x) = x + \dfrac{1}{x}$ ($x \ne 0$) có cực đại địa phương tại $x = -1$ bằng $-2$, nhỏ hơn cực tiểu địa phương tại $x = 1$ bằng $2$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Nếu một hàm khả vi vô hạn lần thỏa mãn $f'(c) = f''(c) = \dots = f^{(n-1)}(c) = 0$ và $f^{(n)}(c) \ne 0$, hãy dự đoán quy luật cực trị dựa trên tính chẵn, lẻ của bậc $n$ và dấu của $f^{(n)}(c)$ (kiểm tra với $x^3, x^4, -x^4, x^5$).
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Bằng khai triển Taylor $f(c+h) - f(c) \approx \dfrac{f^{(n)}(c)}{n!} h^n$:
   - Nếu $n$ **lẻ**, $h^n$ đổi dấu quanh $0$ nên $c$ **không phải cực trị**.
   - Nếu $n$ **chẵn**, $h^n \ge 0$: nếu $f^{(n)}(c) > 0$ thì $c$ là **cực tiểu địa phương**; nếu $f^{(n)}(c) < 0$ thì $c$ là **cực đại địa phương**.
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

10. Tìm khoảng đơn điệu và cực trị của hàm số $f(x) = \dfrac{x}{x^2 + 1}$.
11. Tìm giá trị lớn nhất và nhỏ nhất của $f(x) = x - 2\sin x$ trên $[0, \pi]$.
12. Tìm cực trị của hàm số $f(x) = x^2 e^{-x}$.
13. Tìm tất cả giá trị $m$ để hàm số $f(x) = \dfrac{x^2 + mx + 1}{x + 1}$ có cả cực đại và cực tiểu.
14. Chứng minh bất đẳng thức $x - \dfrac{x^3}{6} < \sin x < x$ với mọi $x > 0$.
15. So sánh $e^\pi$ và $\pi^e$ bằng cách khảo sát tính đơn điệu của $f(x) = \dfrac{\ln x}{x}$ trên $(0, +\infty)$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

10. $f'(x) = \dfrac{1 - x^2}{(x^2 + 1)^2}$: giảm trên $(-\infty, -1)$ và $(1, +\infty)$, tăng trên $(-1, 1)$. Cực tiểu $-\tfrac{1}{2}$ tại $x = -1$; cực đại $\tfrac{1}{2}$ tại $x = 1$.
11. $f'(x) = 1 - 2\cos x = 0 \implies x = \tfrac{\pi}{3}$. So sánh $f(0) = 0$, $f(\tfrac{\pi}{3}) = \tfrac{\pi}{3} - \sqrt{3}$, $f(\pi) = \pi$: $\min = \tfrac{\pi}{3} - \sqrt{3}$, $\max = \pi$.
12. $f'(x) = x(2 - x)e^{-x}$: cực tiểu $0$ tại $x = 0$, cực đại $4e^{-2}$ tại $x = 2$.
13. $f'(x) = \dfrac{x^2 + 2x + m - 1}{(x + 1)^2}$ ($x \ne -1$). Tử số cần hai nghiệm phân biệt khác $-1$, tức $\Delta' = 2 - m > 0 \iff m < 2$ (khi đó giá trị tại $x = -1$ là $m - 2 \ne 0$ tự động thoả).
14. Xét $g_1(x) = x - \sin x$ ($g_1' = 1 - \cos x \ge 0$) suy ra $\sin x < x$. Xét $g_2(x) = \sin x - x + \tfrac{x^3}{6}$ có $g_2''(x) = x - \sin x > 0$, nên $g_2'(x) > g_2'(0) = 0$, suy ra $g_2(x) > 0$.
15. $f'(x) = \dfrac{1 - \ln x}{x^2}$ đổi dấu từ dương sang âm tại $x = e$, nên $f(x)$ đạt cực đại toàn cục duy nhất tại $e$. Vì $\pi \ne e$, $\tfrac{\ln\pi}{\pi} < \tfrac{\ln e}{e} \implies \pi^e < e^\pi$.
{: start="10"}

</details>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Dấu của $f'$ và đơn điệu:** $f' > 0$ trên khoảng $\implies$ hàm tăng; $f' < 0$ $\implies$ hàm giảm.
- **Điểm tới hạn:** Điểm trong $c$ có $f'(c) = 0$ hoặc $f'(c)$ không tồn tại; cực trị địa phương tại điểm trong chỉ nằm ở đây.
- **Phân loại cực trị:** Dấu hiệu bậc nhất xét đổi dấu $f'$ ($+\to-$ là cực đại, $-\to+$ là cực tiểu); dấu hiệu bậc hai kiểm tra $f''(c) < 0$ (cực đại) hay $> 0$ (cực tiểu), còn $f''(c) = 0$ chưa kết luận được.
- **Max, min trên đoạn $[a, b]$:** So sánh giá trị $f$ tại tất cả điểm tới hạn trong $(a, b)$ và hai đầu mút $a, b$.
</div>
