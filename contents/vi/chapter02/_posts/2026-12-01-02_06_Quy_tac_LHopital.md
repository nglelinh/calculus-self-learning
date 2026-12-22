---
layout: post
title: "Quy tắc L'Hôpital và các dạng vô định"
chapter: '02'
order: 6
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Khử các dạng 0/0 và ∞/∞ bằng đạo hàm, đưa các dạng 0·∞, ∞ − ∞, 1^∞, 0^0, ∞^0 về hai dạng đó; so sánh tốc độ tăng của ln x, x^a và e^x; khi nào không được dùng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được trực giác *phóng to tuyến tính* đằng sau quy tắc L'Hôpital và chứng minh dạng $\tfrac{0}{0}$ bằng định lý Cauchy;
- khử thành thạo các dạng vô định $\tfrac{0}{0}$, $\tfrac{\infty}{\infty}$ và quy đổi các dạng $0\cdot\infty$, $\infty - \infty$, $1^\infty$, $0^0$, $\infty^0$ về hai dạng đó;
- so sánh được tốc độ tăng $\ln x \ll x^a \ll e^x$ khi $x \to \infty$ và ý nghĩa thực tế trong độ phức tạp thuật toán;
- nhận diện được ba sai lầm thường gặp khi dùng L'Hôpital (không phải dạng vô định, giới hạn $f'/g'$ không tồn tại, lập luận vòng).

</div>

## 1. Bài toán mở đầu: Thuyết tương đối có khớp với Newton không?

Theo thuyết tương đối hẹp của Einstein, động năng của một hạt khối lượng $m$ chuyển động với vận tốc $v$ là:

$$K(v) = mc^2\left(\frac{1}{\sqrt{1 - v^2/c^2}} - 1\right),$$

trong đó $c$ là tốc độ ánh sáng. Trong đời sống hàng ngày ($v \ll c$), cơ học cổ điển của Newton dùng công thức $K_{\text{Newton}} = \tfrac{1}{2}mv^2$.

Để kiểm tra xem lý thuyết mới của Einstein có thu về công thức của Newton khi $v$ nhỏ hay không, ta cần tính tỷ số $\lim_{v\to 0}\dfrac{K(v)}{\frac{1}{2}mv^2}$. Đặt $u = \dfrac{v^2}{c^2} \to 0$, giới hạn cần tính trở thành:

$$\lim_{u\to 0}\frac{(1 - u)^{-1/2} - 1}{u/2}.$$

Khi $u \to 0$, cả tử lẫn mẫu đều tiến về $0$: đây là **dạng vô định $\dfrac{0}{0}$**. Với những biểu thức chứa căn, hàm mũ hay logarit phức tạp hơn nữa, liệu có một công cụ tổng quát dùng **đạo hàm** để so sánh trực tiếp tốc độ tiến về $0$ (hoặc $\infty$) của tử và mẫu?

Đó chính là **Quy tắc L'Hôpital**.

{% include living-textbook.html src="living_textbook_calc_lhopital.mp4" caption="Sách giáo khoa sống: Quy tắc L'Hôpital — phóng to quanh giao điểm, tỉ lệ độ cao bằng tỉ lệ độ dốc tiếp tuyến." %}

## 2. Trực giác hình học: Phóng to quanh giao điểm

![Trực giác quy tắc L'Hôpital khi phóng đại quanh giao điểm]({{ site.baseurl }}/img/chapter02/02_06_lhopital_zoom.svg)
*Gần nghiệm chung $a$ (nơi $f(a)=g(a)=0$), hai đường cong xấp xỉ hai đường thẳng $f'(a)(x-a)$ và $g'(a)(x-a)$.*

Giả sử $f(a) = g(a) = 0$ và cả hai hàm đều khả vi tại $a$ với $g'(a) \ne 0$. Khi nhìn đồ thị của $f$ và $g$ gần $x = a$, hai đường cong cùng cắt trục hoành tại $a$. Nếu ta **phóng to** thật sát vào điểm $a$, theo xấp xỉ tuyến tính (bài 02_04), mỗi đường cong đều trông như đường tiếp tuyến của nó:

$$f(x) \approx f'(a)(x - a), \qquad g(x) \approx g'(a)(x - a).$$

Khi lấy tỷ số hai hàm gần $a$, thừa số chung $(x - a)$ tự triệt tiêu:

$$\frac{f(x)}{g(x)} \approx \frac{f'(a)(x - a)}{g'(a)(x - a)} = \frac{f'(a)}{g'(a)}.$$

Nói cách khác, cuộc đua xem $f(x)$ hay $g(x)$ về $0$ (hoặc ra $\infty$) nhanh hơn thực chất được quyết định bởi **tỷ số tốc độ biến thiên** $f'(x) / g'(x)$.

{% include interactive-frame.html path="interactives/chapter02/lhopital-limit.html" title="f/g và f′/g′ gần a" description="Phóng to quanh a: f và g gần như hai đường thẳng." height="700px" %}


### Video ngắn: Quy tắc L'Hôpital và các dạng vô định

{% include reel.html src="calc-0206-lhopital-indeterminate.mp4" caption="Quy tắc L'Hôpital, thang tốc độ tăng trưởng và các dạng vô định." %}

{% include reel.html src="calc-0301-lhopital-limits.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Quy tắc L'Hôpital cho dạng 0/0 và ∞/∞, so sánh tốc độ ln x với x khi x → ∞, cách biến đổi các dạng vô định khác và hai cái bẫy phổ biến nhất cần tránh (khoảng 3 phút 4 giây)." %}

## 3. Khám phá quy luật qua bảng số liệu

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét ba hàm số cùng tiến ra $+\infty$ khi $x \to +\infty$: $y_1 = \ln x$, $y_2 = x^{0{,}5} = \sqrt{x}$, và $y_3 = e^{0{,}1 x}$. Bảng sau ghi lại giá trị của chúng khi $x$ tăng:

| $x$ | $\ln x$ | $\sqrt{x}$ | $e^{0{,}1 x}$ |
|---|---|---|---|
| $10$ | $2{,}30$ | $3{,}16$ | $2{,}72$ |
| $100$ | $4{,}61$ | $10{,}0$ | $22{,}026$ |
| $1\,000$ | $6{,}91$ | $31{,}62$ | $2{,}69 \times 10^{43}$ |

Xét $3$ câu hỏi sau:
1. Ở $x = 10$, $\sqrt{x}$ vẫn lớn hơn $e^{0{,}1 x}$, nhưng khi $x$ tăng lên $100$ và $1\,000$, thứ tự tốc độ tăng thay đổi thế nào?
2. Nếu tính $\lim_{x\to\infty}\dfrac{\ln x}{\sqrt{x}}$ bằng cách lấy đạo hàm tử và mẫu, kết quả bằng bao nhiêu?
3. Nếu chỉ xét $\lim_{x\to 0}\dfrac{x + 1}{x + 2}$, ta có thể lấy đạo hàm tử và mẫu thành $\dfrac{1}{1} = 1$ không? Vì sao?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Ban đầu ở $x$ nhỏ, $\sqrt{x}$ lớn hơn $e^{0{,}1x}$, nhưng hàm mũ bùng nổ theo cấp số nhân và bỏ xa lũy thừa lẫn logarit khi $x \ge 100$.
2. $\lim_{x\to\infty}\dfrac{1/x}{1/(2\sqrt{x})} = \lim_{x\to\infty}\dfrac{2}{\sqrt{x}} = 0$: mọi lũy thừa dương cuối cùng đều thắng $\ln x$.
3. **Không.** Giới hạn đúng là $\dfrac{1}{2}$. Vì $\dfrac{x+1}{x+2}$ **không phải dạng vô định** $\tfrac{0}{0}$ hay $\tfrac{\infty}{\infty}$ tại $x = 0$, nên tuyệt đối không được áp dụng L'Hôpital.

</details>
</div>

## 4. Định lý chuẩn xác và bảng quy đổi dạng vô định

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Quy tắc L'Hôpital).** Cho $f, g$ khả vi trên một khoảng quanh $a$ (có thể trừ $a$) với $g'(x) \ne 0$ ở đó. Giả sử $\lim_{x\to a}f(x) = \lim_{x\to a}g(x) = 0$, hoặc cả hai cùng tiến ra $\pm\infty$. Nếu $\lim_{x\to a}\dfrac{f'(x)}{g'(x)} = L$ (hữu hạn hoặc $\pm\infty$) thì:

$$\lim_{x\to a}\frac{f(x)}{g(x)} = L.$$

Kết quả vẫn đúng với giới hạn một phía ($x \to a^+$, $x \to a^-$) và khi $x \to \pm\infty$.
</div>

Năm dạng vô định khác đều đưa được về $\dfrac{0}{0}$ hoặc $\dfrac{\infty}{\infty}$ bằng phép biến đổi đại số hoặc lấy logarit:

| Dạng vô định | Cách biến đổi về $\tfrac{0}{0}$ hoặc $\tfrac{\infty}{\infty}$ |
|---|---|
| $0\cdot\infty$ | Viết $fg = \dfrac{f}{1/g}$ hoặc $\dfrac{g}{1/f}$ |
| $\infty - \infty$ | Quy đồng mẫu số hoặc nhân liên hợp |
| $1^\infty$, $0^0$, $\infty^0$ | Viết $f^g = e^{g\ln f}$, rồi tính giới hạn của $g\ln f$ (dạng $0\cdot\infty$) |

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1 (dạng $\tfrac{0}{0}$, $x \to a^+$, $L$ hữu hạn).** Đặt $f(a) = g(a) = 0$; khi đó $f, g$ liên tục trên $[a, x]$ với $x > a$ đủ gần $a$. Theo Định lý Cauchy (bài 02_05), tồn tại $c \in (a, x)$ sao cho:

$$\frac{f(x)}{g(x)} = \frac{f(x) - f(a)}{g(x) - g(a)} = \frac{f'(c)}{g'(c)}.$$

Khi $x \to a^+$ thì $c$ bị kẹp giữa $a$ và $x$ nên $c \to a^+$, do đó vế phải tiến tới $L$. Giới hạn bên trái $x \to a^-$ làm hoàn toàn tương tự.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Dạng $\tfrac{0}{0}$ — kiểm tra điều kiện sau mỗi bước).**

- $\lim_{x\to 0}\dfrac{e^x - 1 - x}{x^2} = \lim_{x\to 0}\dfrac{e^x - 1}{2x} = \lim_{x\to 0}\dfrac{e^x}{2} = \dfrac{1}{2}$. Dùng quy tắc hai lần; trước mỗi lần đều kiểm tra lại vẫn là dạng $\tfrac{0}{0}$.
- $\lim_{x\to 0}\dfrac{x - \sin x}{x^3} = \lim_{x\to 0}\dfrac{1 - \cos x}{3x^2} = \lim_{x\to 0}\dfrac{\sin x}{6x} = \dfrac{1}{6}$. Khớp với bài tập 5 bài 01_04.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dạng $\tfrac{\infty}{\infty}$: Thang bậc tốc độ tăng).**

- $\lim_{x\to\infty}\dfrac{x^2}{e^x} = \lim_{x\to\infty}\dfrac{2x}{e^x} = \lim_{x\to\infty}\dfrac{2}{e^x} = 0$. Tổng quát, $\dfrac{x^n}{e^x} \to 0$ với mọi $n$.
- $\lim_{x\to\infty}\dfrac{\ln x}{x^a} = \lim_{x\to\infty}\dfrac{1/x}{ax^{a-1}} = \lim_{x\to\infty}\dfrac{1}{ax^a} = 0$ với mọi $a > 0$.

Vậy khi $x \to \infty$, ta có thang bậc tốc độ tăng: $\ln x \ll x^a \ll e^x$ (mọi lũy thừa dương thắng logarit, và hàm mũ thắng mọi lũy thừa).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Các dạng vô định khác).**

- **$0\cdot\infty$:** $\lim_{x\to 0^+} x\ln x = \lim_{x\to 0^+}\dfrac{\ln x}{1/x} = \lim_{x\to 0^+}\dfrac{1/x}{-1/x^2} = \lim_{x\to 0^+}(-x) = 0$.
- **$0^0$:** $\lim_{x\to 0^+} x^x = e^{\lim_{x\to 0^+} x\ln x} = e^0 = 1$. Kiểm tra số với $x = 0{,}01$: $0{,}01^{0{,}01} \approx 0{,}955$.
- **$\infty - \infty$:** $\lim_{x\to 0}\left(\dfrac{1}{x} - \dfrac{1}{\sin x}\right) = \lim_{x\to 0}\dfrac{\sin x - x}{x\sin x} = \lim_{x\to 0}\dfrac{\cos x - 1}{\sin x + x\cos x} = \lim_{x\to 0}\dfrac{-\sin x}{2\cos x - x\sin x} = 0$.
- **$1^\infty$:** $\lim_{x\to 0}(1 + 2x)^{1/x}$. Lấy $\ln$ của biểu thức: $\dfrac{\ln(1+2x)}{x} \to \lim_{x\to 0}\dfrac{2/(1+2x)}{1} = 2$, nên giới hạn bằng $e^2$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý — Khi nào KHÔNG dùng được L'Hôpital?**

1. **Phải là dạng vô định ($\tfrac{0}{0}$ hoặc $\tfrac{\infty}{\infty}$):** $\lim_{x\to 0}\dfrac{x+1}{x+2} = \dfrac{1}{2}$, nhưng nếu đạo hàm tử và mẫu sẽ ra $1$, sai hoàn toàn.
2. **Giới hạn của $f'/g'$ có thể không tồn tại trong khi giới hạn của $f/g$ vẫn tồn tại:** $\lim_{x\to\infty}\dfrac{x + \sin x}{x} = 1$ (chia cả tử và mẫu cho $x$), nhưng $\dfrac{1 + \cos x}{1}$ dao động mãi. Quy tắc L'Hôpital chỉ là **điều kiện đủ**, không phải điều kiện cần.
3. **Lập luận vòng:** Dùng L'Hôpital cho $\lim_{x\to 0}\dfrac{\sin x}{x}$ đòi hỏi biết $(\sin x)' = \cos x$, mà chứng minh đẳng thức này ở bài 02_02 lại phải dùng $\lim_{h\to 0}\dfrac{\sin h}{h} = 1$. Với các giới hạn cơ bản, phải dùng chứng minh trực tiếp ở bài 01_04.
</div>

## 6. Ứng dụng

### Nhóm A – Vật lý: Giới hạn cổ điển của thuyết tương đối

Quay lại bài toán mở đầu với $u = \dfrac{v^2}{c^2} \to 0$. Tỷ số giữa động năng tương đối tính và động năng Newton là:

$$\lim_{u\to 0}\frac{K}{\tfrac{1}{2}mv^2} = \lim_{u\to 0}\frac{(1 - u)^{-1/2} - 1}{u/2}.$$

Đây là dạng $\tfrac{0}{0}$. Áp dụng quy tắc L'Hôpital theo biến $u$:

$$\lim_{u\to 0}\frac{\tfrac{1}{2}(1 - u)^{-3/2}}{1/2} = 1.$$

Vậy $K \approx \tfrac{1}{2}mv^2$ khi $v \ll c$. Với một vệ tinh bay ở tốc độ $8\text{ km/s}$, $u \approx 7\cdot 10^{-10}$, hai công thức trùng nhau đến $9$ chữ số thập phân.

### Nhóm B – Khoa học máy tính: Độ phức tạp thuật toán

Từ thang bậc tăng trưởng ở Ví dụ 2: $\dfrac{n\log n}{n^2} = \dfrac{\log n}{n} \to 0$, nên thuật toán sắp xếp $O(n\log n)$ (như Merge Sort) **cuối cùng** luôn nhanh hơn $O(n^2)$ (như Bubble Sort). Tuy nhiên chữ *"cuối cùng"* có thể rất xa: $x^{0{,}1}$ chỉ vượt $\ln x$ khi $x > 3{,}4\cdot 10^{15}$; tại $x = 10^6$ vẫn có $\ln x \approx 13{,}8 > x^{0{,}1} \approx 3{,}98$. Giới hạn chỉ nói về hành vi tiệm cận khi kích thước dữ liệu rất lớn.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\lim_{x\to 0}\dfrac{\tan x - x}{x^3}$.
2. Tính $\lim_{x\to\infty}\dfrac{\ln(x^2 + 1)}{x}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\dfrac{1/\cos^2 x - 1}{3x^2} = \dfrac{\tan^2 x}{3x^2} \to \dfrac{1}{3}$.
2. $\dfrac{2x/(x^2 + 1)}{1} \to 0$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\lim_{x\to 0^+} x^{\sin x}$.
4. Tính $\lim_{x\to 1}\left(\dfrac{x}{x - 1} - \dfrac{1}{\ln x}\right)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\sin x\ln x \sim x\ln x \to 0$, nên giới hạn bằng $e^0 = 1$.
4. Quy đồng: $\dfrac{x\ln x - x + 1}{(x - 1)\ln x}$. L'Hôpital hai lần: $\dfrac{\ln x}{\ln x + 1 - 1/x} \to \dfrac{1/x}{1/x + 1/x^2} \to \dfrac{1}{2}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính $\lim_{x\to 0}\left(\dfrac{\sin x}{x}\right)^{1/x^2}$.
6. Chứng minh quy tắc L'Hôpital cho $x \to \infty$ (dạng $\tfrac{0}{0}$) bằng cách đặt $x = \dfrac{1}{t}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\ln$ của biểu thức là $\dfrac{\ln(\sin x/x)}{x^2}$. Dùng $\ln(1 + u) \sim u$ với $u = \dfrac{\sin x}{x} - 1 \sim -\dfrac{x^2}{6}$: được $-\dfrac{1}{6}$, nên giới hạn bằng $e^{-1/6} \approx 0{,}846$.
6. Đặt $F(t) = f(1/t)$, $G(t) = g(1/t)$ với $t \to 0^+$. Khi đó $\dfrac{F'(t)}{G'(t)} = \dfrac{-f'(1/t)/t^2}{-g'(1/t)/t^2} = \dfrac{f'(x)}{g'(x)}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một bạn tính $\lim_{x\to\infty}\dfrac{x - \sin x}{x + \sin x}$ bằng L'Hôpital ra $\lim_{x\to\infty}\dfrac{1 - \cos x}{1 + \cos x}$ rồi kết luận *"giới hạn không tồn tại vì $\cos x$ dao động"*. Bạn ấy sai ở đâu, và giới hạn thật bằng bao nhiêu?
8. *(Tư duy lựa chọn)* Để tính $\lim_{x\to 0}\dfrac{x - \sin x}{x^3}$, ta có thể dùng L'Hôpital 2–3 lần hoặc dùng xấp xỉ $\sin x \approx x - \dfrac{x^3}{6}$ (khai triển Taylor ở Chương 8). Phương pháp nào nhanh hơn khi gặp $\lim_{x\to 0}\dfrac{\sin(x^2) - x^2\cos x}{x^6}$?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Sai vì L'Hôpital chỉ là **điều kiện đủ**: khi $\lim f'/g'$ không tồn tại thì không thể kết luận $\lim f/g$ không tồn tại. Chia cả tử và mẫu cho $x$: $\dfrac{1 - \tfrac{\sin x}{x}}{1 + \tfrac{\sin x}{x}} \xrightarrow{x\to\infty} \dfrac{1 - 0}{1 + 0} = 1$.
8. Với mẫu bậc cao như $x^6$, L'Hôpital phải đạo hàm tới $6$ lần (rất dễ nhầm dấu); trong khi khai triển Taylor (Chương 8) chỉ cần thay $\sin(x^2) = x^2 - \tfrac{x^6}{6} + \dots$ và $x^2\cos x = x^2(1 - \tfrac{x^2}{2} + \tfrac{x^4}{24} - \dots)$ để thu được kết quả trực tiếp.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu xem **quy tắc Stolz–Cesàro** đóng vai trò tương tự như quy tắc L'Hôpital cho **dãy số** rời rạc $\lim_{n\to\infty}\dfrac{a_n}{b_n} = \lim_{n\to\infty}\dfrac{a_{n+1} - a_n}{b_{n+1} - b_n}$ như thế nào (rất hữu ích khi tính giới hạn tổng dãy ở Chương 7).
{: start="9"}

## Bài tập tổng hợp Demidovich (Chương 2)

Tuyển chọn $10$ bài tập Phép tính Vi phân từ Demidovich (Chương 2, §1–§9):

1. Tính đạo hàm $y = \ln\left(x + \sqrt{x^2 + a^2}\right)$.
2. Tính đạo hàm logarit của $y = x^{\sin x}$ ($x > 0$).
3. Tính $y'_x$ của hàm ẩn $x^3 + y^3 - 3axy = 0$ (lá Descartes).
4. Tính $y'_x$ và $y''_{xx}$ của đường cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$.
5. Tìm góc cắt nhau tại gốc tọa độ của hai đường $y = \tan x$ và $y = 2x$.
6. Dùng công thức Leibniz tính $(x^2 e^{2x})^{(n)}$.
7. Tính gần đúng $\sqrt[3]{1{,}03}$ bằng vi phân cấp một.
8. Kiểm chứng định lý Rolle cho $f(x) = (x - 1)(x - 2)(x - 3)$ trên $[1, 3]$.
9. Dùng quy tắc L'Hôpital tính $\lim_{x\to 0}\dfrac{e^x - e^{-x} - 2x}{x - \sin x}$.
10. Dùng quy tắc L'Hôpital tính $\lim_{x\to 0^+} x^x$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 2)</summary>

1. $y' = \dfrac{1}{\sqrt{x^2 + a^2}}$.
2. $\ln y = \sin x\ln x \implies y' = x^{\sin x}\left(\cos x\ln x + \dfrac{\sin x}{x}\right)$.
3. $3x^2 + 3y^2 y' - 3a(y + xy') = 0 \implies y' = \dfrac{ay - x^2}{y^2 - ax}$.
4. $y'_x = \dfrac{\sin t}{1 - \cos t} = \cot\dfrac{t}{2}$; $y''_{xx} = -\dfrac{1}{4a\sin^4(t/2)}$.
5. $k_1 = 1, k_2 = 2 \implies \tan\theta = \left\lvert\dfrac{2-1}{1+2}\right\rvert = \dfrac{1}{3}$.
6. $2^n e^{2x}\left(x^2 + nx + \dfrac{n(n-1)}{4}\right)$.
7. $1 + \tfrac{0{,}03}{3} = 1{,}01$.
8. $f'(x) = 3x^2 - 12x + 11 = 0 \implies x = 2 \pm \tfrac{\sqrt{3}}{3} \in (1, 3)$.
9. L'Hôpital 3 lần: $\lim_{x\to 0}\dfrac{e^x + e^{-x}}{\cos x} = 2$.
10. $\lim_{x\to 0^+} x\ln x = \lim_{x\to 0^+}\dfrac{\ln x}{1/x} = 0 \implies x^x \to e^0 = 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bản chất L'Hôpital:** Ở dạng $\tfrac{0}{0}$ hoặc $\tfrac{\infty}{\infty}$, tỷ số $\dfrac{f}{g}$ gần $a$ được quyết định bởi tỷ số tốc độ biến thiên $\dfrac{f'}{g'}$ (chứng minh qua định lý Cauchy).
- **Quy đổi các dạng khác:** $0\cdot\infty \to$ thương; $\infty - \infty \to$ quy đồng/liên hợp; $1^\infty, 0^0, \infty^0 \to e^{g\ln f}$.
- **Thang bậc tốc độ tăng ($x \to \infty$):** $\ln x \ll x^a \ll e^x$ ($a > 0$).
- **Ba nguyên tắc an toàn:** Luôn kiểm tra dạng vô định trước mỗi lần đạo hàm; nhớ rằng L'Hôpital chỉ là điều kiện đủ; không dùng để chứng minh các giới hạn cơ bản tạo nên bảng đạo hàm.
</div>
