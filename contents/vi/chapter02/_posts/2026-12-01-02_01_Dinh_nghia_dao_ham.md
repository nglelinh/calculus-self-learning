---
layout: post
title: "Định nghĩa đạo hàm"
chapter: '02'
order: 1
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Đạo hàm là giới hạn của tỉ số sai phân: hệ số góc tiếp tuyến và tốc độ biến thiên tức thời; tính đạo hàm bằng định nghĩa; khả vi kéo theo liên tục."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được *vì sao* vận tốc tức thời, hệ số góc tiếp tuyến và chi phí biên đều quy về cùng một giới hạn;
- tính được đạo hàm của $x^2$, $\dfrac{1}{x}$, $\sqrt{x}$ trực tiếp từ định nghĩa và viết phương trình tiếp tuyến;
- phân biệt đạo hàm trái, đạo hàm phải và giải thích được vì sao khả vi kéo theo liên tục nhưng chiều ngược lại sai;
- sử dụng sai phân tiến và sai phân trung tâm để xấp xỉ đạo hàm từ dữ liệu số.

</div>

## 1. Bài toán mở đầu: Tốc độ tức thời là gì?

Xét một bài toán chuyển động quen thuộc. Một chiếc ô tô khởi hành từ trạng thái đứng yên và chuyển động thẳng với quãng đường $s(t) = 1{,}5t^2$ (mét) sau $t$ giây. Tại đúng thời điểm $t = 2\text{ s}$, kim đồng hồ tốc độ trên bảng điều khiển chỉ bao nhiêu?

Ta dễ dàng tính được **vận tốc trung bình** trên một khoảng thời gian $[2, 2+h]$:

$$\bar{v}(h) = \frac{s(2+h) - s(2)}{h}.$$

Nhưng tại $h = 0$, biểu thức có dạng $\dfrac{0}{0}$ không xác định. Vấn đề đặt ra là làm thế nào xác định tốc độ tại một thời điểm $t = 2$ khi độ dài khoảng thời gian bằng $0$.

Đây không chỉ là bài toán của vật lý. Cùng một câu hỏi xuất hiện khắp nơi:
- **Hình học:** Làm sao xác định độ dốc của đường cong $y = f(x)$ tại đúng một điểm $(a, f(a))$ khi chỉ có một điểm thì chưa dựng được đường thẳng?
- **Kinh tế:** Khi nhà máy đang sản xuất $q$ sản phẩm, làm thêm *một phần vô cùng nhỏ* sản phẩm sẽ tốn thêm chi phí với tốc độ bao nhiêu?

Cả ba bài toán trên đều dẫn về một khái niệm trung tâm của giải tích: **đạo hàm**.

{% include living-textbook.html src="living_textbook_calc_derivative.mp4" caption="Định nghĩa đạo hàm: khi khoảng bước h tiến về 0, đường cát tuyến xoay mượt về tiếp tuyến và tỷ số sai phân hội tụ về độ dốc tức thời f′(a) (Living Math Textbook, thuyết minh tiếng Việt)." %}

## 2. Trực giác hình học: Từ cát tuyến đến tiếp tuyến

![Cát tuyến tiến về tiếp tuyến tại (1, 1)]({{ site.baseurl }}/img/chapter02/02_01_secant_to_tangent.svg)
*Khi $h \to 0$, các cát tuyến qua $P(1,1)$ và $Q$ trên parabol $y = x^2$ xoay dần về tiếp tuyến có hệ số góc $f'(1) = 2$.*

Để tìm độ dốc của đồ thị $y = f(x)$ tại điểm $P(a, f(a))$, ta không thể dùng một điểm duy nhất, nên ta mượn thêm một điểm lân cận $Q(a+h, f(a+h))$ với $h \ne 0$.

1. Đường thẳng đi qua hai điểm $P$ và $Q$ là một **cát tuyến**. Hệ số góc của nó chính là **tỷ số sai phân**:
   $$m_{\text{cát}} = \frac{f(a+h) - f(a)}{h}.$$
2. Khi $Q$ dịch chuyển dọc theo đường cong tiến về $P$, tức là cho $h \to 0$.
3. Nếu cát tuyến quay dần và ổn định quanh một vị trí giới hạn duy nhất, đường thẳng giới hạn đó chính là **tiếp tuyến** của đồ thị tại $P$.

{% include interactive-frame.html path="interactives/chapter02/derivative-tangent.html" title="Cát tuyến, tiếp tuyến và đồ thị f′" description="Kéo h về 0 để cát tuyến thành tiếp tuyến; đồ thị dưới là f′." height="800px" %}

{% include reel.html src="secant-to-tangent.mp4" caption="Cát tuyến quay về tiếp tuyến khi h → 0, cùng lúc với đồng hồ tốc độ của một xe chạy s = 1.5t²; tính giới hạn bằng đại số ((6h + 1.5h²)/h = 6 + 1.5h → 6), xe phanh s = 12t − 1.5t² với tiếp tuyến nằm ngang khi dừng, góc nhọn s = 6 + 6|t − 2| không có đạo hàm, và bảng số cùng mẹo hiệu đối xứng (video không lời, khoảng 3 phút 11 giây)." %}

## 3. Khám phá quy luật qua bảng số liệu

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Quay lại chiếc xe có $s(t) = 1{,}5t^2$ tại $t = 2$ (với $s(2) = 6\text{ m}$). Ta tính vận tốc trung bình $\bar{v}(h) = \dfrac{s(2+h) - s(2)}{h}$ khi thu hẹp khoảng thời gian $h$ về $0$ từ cả hai phía:

| $h$ (s) | $-0{,}5$ | $-0{,}1$ | $-0{,}01$ | $0{,}01$ | $0{,}1$ | $0{,}5$ |
|---|---|---|---|---|---|---|
| $s(2+h)$ (m) | $3{,}375$ | $5{,}415$ | $5{,}94015$ | $6{,}06015$ | $6{,}615$ | $9{,}375$ |
| $\bar{v}(h)$ (m/s) | $5{,}25$ | $5{,}85$ | $5{,}985$ | $6{,}015$ | $6{,}15$ | $6{,}75$ |

Xét $3$ câu hỏi sau:
1. Khi $h$ tiến gần $0$ từ bên trái và bên phải, $\bar{v}(h)$ hội tụ về cùng một con số nào?
2. Nếu tính bằng đại số $\dfrac{1{,}5(2+h)^2 - 6}{h}$, vì sao ta khử được dạng $\dfrac{0}{0}$?
3. Nếu lấy trung bình cộng của hai phía $\dfrac{s(2+h) - s(2-h)}{2h}$ với $h = 0{,}5$, kết quả bằng bao nhiêu? Vì sao lại chính xác đến vậy?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Cả hai phía đều tiến về đúng **$6\text{ m/s}$** ($5{,}985 \to 6 \leftarrow 6{,}015$).
2. Vì $1{,}5(2+h)^2 - 6 = 6h + 1{,}5h^2$, khi chia cho $h \ne 0$ ta triệt tiêu được nhân tử $h$, còn lại $6 + 1{,}5h \xrightarrow{h\to 0} 6$.
3. $\dfrac{9{,}375 - 3{,}375}{1} = 6\text{ m/s}$, khớp chính xác ngay cả khi $h = 0{,}5$. Với hàm bậc hai, sai số bậc nhất của hai phía trái và phải tự triệt tiêu nhờ tính đối xứng.

</details>
</div>

## 4. Định nghĩa và định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đạo hàm).** Cho $f$ xác định trên một khoảng mở chứa $a$. Nếu giới hạn

$$f'(a) = \lim_{h\to 0}\frac{f(a+h) - f(a)}{h}$$

tồn tại (hữu hạn) thì ta nói $f$ *khả vi* tại $a$ và gọi $f'(a)$ là *đạo hàm* của $f$ tại $a$. Tỷ số $\dfrac{f(a+h) - f(a)}{h}$ gọi là *tỷ số sai phân*. Nếu giới hạn chỉ lấy khi $h \to 0^+$ (hoặc $h \to 0^-$) thì ta có *đạo hàm phải* $f'_+(a)$ (hoặc *đạo hàm trái* $f'_-(a)$).
</div>

Viết $x = a + h$ ta được dạng tương đương $f'(a) = \lim_{x\to a}\dfrac{f(x) - f(a)}{x - a}$. Các ký hiệu khác thường gặp là $\dfrac{df}{dx}(a)$ hoặc $\dfrac{dy}{dx}\Big\vert_{x=a}$.

- **Phương trình tiếp tuyến** của đồ thị $y = f(x)$ tại điểm $(a, f(a))$:
  $$y = f(a) + f'(a)(x - a).$$
- **Điều kiện tồn tại đạo hàm:** $f$ khả vi tại $a$ khi và chỉ khi cả $f'_+(a)$ và $f'_-(a)$ tồn tại hữu hạn và $f'_+(a) = f'_-(a)$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Khả vi kéo theo liên tục).** Nếu $f$ khả vi tại $a$ thì $f$ liên tục tại $a$.
</div>

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Với $h \ne 0$, viết:

$$f(a+h) - f(a) = \frac{f(a+h) - f(a)}{h}\cdot h.$$

Khi $h \to 0$, thừa số đầu tiến tới $f'(a)$ (hữu hạn) và thừa số sau tiến tới $0$. Theo quy tắc giới hạn của tích, $f(a+h) - f(a) \to f'(a)\cdot 0 = 0$, tức $\lim_{h\to 0}f(a+h) = f(a)$.
</div>

**Tại sao khả vi lại mạnh hơn liên tục?** Liên tục chỉ đòi hỏi đồ thị không bị đứt gãy ($\Delta y \to 0$ khi $h \to 0$). Khả vi đòi hỏi nhiều hơn: $\Delta y$ phải tiến về $0$ *nhanh ít nhất bằng bậc một theo $h$*, sao cho tỷ số $\Delta y / h$ ổn định về một hằng số. Nhìn bằng hình học, đồ thị khả vi không chỉ liền nét mà còn **trơn** — khi phóng đại cực lớn quanh $a$, đường cong duỗi thẳng thành một đường thẳng duy nhất.

Chiều ngược lại **sai**: một hàm liên tục có thể không khả vi tại điểm có "góc nhọn", điểm uốn đứng (tiếp tuyến thẳng đứng), hoặc dao động quá nhanh.

### Video ngắn: Phóng to vô hạn — Khi nào hàm liên tục nhưng không khả vi?

{% include reel.html src="calc-0201-non-differentiable-zoom.mp4" caption="Phóng to liên tục đến ×100 trên lưới mịn: hàm khả vi y = x² duỗi phẳng thành tiếp tuyến y = 2x − 1, còn bốn trường hợp liên tục nhưng không khả vi — điểm gãy góc y = |x|, điểm nhọn y = |x|^(2/3), tiếp tuyến thẳng đứng y = x^(1/3), và dao động vô hạn x·sin(1/x) — đều không duỗi thành một đường thẳng nghiêng duy nhất (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính đạo hàm bằng định nghĩa).** Tính đạo hàm của $f(x) = x^2$ tại điểm $x$ bất kỳ.

$$\frac{(x+h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h \xrightarrow{h\to 0} 2x.$$

Vậy $(x^2)' = 2x$. Tiếp tuyến tại $(3, 9)$ có hệ số góc $6$: $y = 9 + 6(x - 3) = 6x - 9$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kỹ thuật khử mẫu $h$).**

- Với $f(x) = \dfrac{1}{x}$ ($x \ne 0$): quy đồng tử số,
  $$\frac{\frac{1}{x+h} - \frac{1}{x}}{h} = \frac{-h}{h\,x(x+h)} = \frac{-1}{x(x+h)} \xrightarrow{h\to 0} -\frac{1}{x^2}.$$
- Với $f(x) = \sqrt{x}$ ($x > 0$): nhân liên hợp,
  $$\frac{\sqrt{x+h} - \sqrt{x}}{h} = \frac{1}{\sqrt{x+h} + \sqrt{x}} \xrightarrow{h\to 0} \frac{1}{2\sqrt{x}}.$$

Cả ba kết quả $x^2$, $x^{-1}$, $x^{1/2}$ đều khớp với công thức $(x^n)' = nx^{n-1}$ sẽ chứng minh ở bài sau.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Liên tục nhưng không khả vi).** Xét $f(x) = \lvert x\rvert$ tại $x = 0$. Hàm liên tục tại $0$, nhưng tỷ số sai phân $\dfrac{\lvert h\rvert}{h}$ bằng $1$ khi $h > 0$ và $-1$ khi $h < 0$. Do đó $f'_+(0) = 1 \ne f'_-(0) = -1$. Đồ thị có một góc nhọn tại gốc tọa độ, không có tiếp tuyến duy nhất.
</div>

## 6. Ứng dụng

Tùy vào việc ta có *công thức hàm số* hay chỉ có *dữ liệu số rời rạc*, đạo hàm được dùng theo hai hướng bổ trợ nhau.

### Nhóm A – Tốc độ biến thiên biên trong kinh tế và khoa học

- **Kinh tế (Chi phí biên):** Chi phí sản xuất $q$ sản phẩm là $C(q) = 0{,}01q^2 + 5q + 100$ (nghìn đồng). Chi phí biên là $C'(q) = 0{,}02q + 5$. Tại mức sản lượng $q = 100$, $C'(100) = 7$. Chi phí thật để làm thêm sản phẩm thứ $101$ là $C(101) - C(100) = 7{,}01$ nghìn đồng. Đạo hàm cho một xấp xỉ rất sát tốc độ tăng chi phí mà không cần tính hiệu hai giá trị.
- **Vật lý (Vận tốc và gia tốc tức thời):** Nếu $s(t)$ là vị trí theo thời gian thì $s'(t)$ là vận tốc tức thời; tại đỉnh quỹ đạo hoặc điểm dừng, $s'(t) = 0$ (tiếp tuyến nằm ngang).

### Nhóm B – Đạo hàm số trong tính toán khoa học và học máy

- **Học máy (Gradient checking):** Khi không có công thức giải tích hoặc cần kiểm tra lại mã lan truyền ngược, người ta xấp xỉ $f'(a)$ bằng sai phân hữu hạn. Với $f(x) = e^x$, $a = 0$, $h = 0{,}1$ (giá trị đúng $f'(0) = 1$):
  - **Sai phân tiến:** $\dfrac{f(h) - f(0)}{h} \approx 1{,}05171$, sai số khoảng $0{,}05$ (cỡ $h$).
  - **Sai phân trung tâm:** $\dfrac{f(h) - f(-h)}{2h} \approx 1{,}001668$, sai số khoảng $0{,}0017$ (cỡ $h^2$, nhỏ hơn $30$ lần).
  Các thư viện học sâu dùng sai phân trung tâm để kiểm chứng gradient tính bằng lan truyền ngược.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Dùng định nghĩa tính đạo hàm của $f(x) = 3x^2 - x$.
2. Viết phương trình tiếp tuyến của $y = x^3$ tại $x = 1$ (dùng $(x^3)' = 3x^2$).

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\dfrac{3(x+h)^2 - (x+h) - 3x^2 + x}{h} = 6x + 3h - 1 \to 6x - 1$.
2. $y = 1 + 3(x - 1) = 3x - 2$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Dùng định nghĩa tính đạo hàm của $f(x) = \dfrac{1}{x+2}$.
4. Hàm $f(x) = x\lvert x\rvert$ có khả vi tại $0$ không?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $-\dfrac{1}{(x+2)^2}$.
4. Có: $\dfrac{h\lvert h\rvert}{h} = \lvert h\rvert \to 0$, nên $f'(0) = 0$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Cho $f(x) = x^2\sin\tfrac{1}{x}$ khi $x \ne 0$, $f(0) = 0$. Chứng minh $f'(0) = 0$, nhưng $f'$ không liên tục tại $0$.
6. Chứng minh: nếu $f$ khả vi tại $a$ thì $\lim_{h\to 0}\dfrac{f(a+h) - f(a-h)}{2h} = f'(a)$. Điều ngược lại có đúng không?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\dfrac{f(h)}{h} = h\sin\tfrac{1}{h} \to 0$ (nguyên lý kẹp). Với $x \ne 0$: $f'(x) = 2x\sin\tfrac{1}{x} - \cos\tfrac{1}{x}$, số hạng $\cos\tfrac{1}{x}$ không có giới hạn khi $x \to 0$.
6. Tách thành trung bình cộng của $\dfrac{f(a+h) - f(a)}{h}$ và $\dfrac{f(a-h) - f(a)}{-h}$. Chiều ngược lại sai: $f(x) = \lvert x\rvert$ tại $0$ cho giới hạn đối xứng bằng $0$ nhưng không khả vi.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một bạn khẳng định: *"Hàm số $f(x) = \sqrt[3]{x}$ liên tục tại $x = 0$ nhưng không có đạo hàm tại $x = 0$, giống như $\lvert x\rvert$ vậy"*. Nhận xét sự khác nhau về hình học tại $x = 0$ giữa đồ thị $y = \sqrt[3]{x}$ và $y = \lvert x\rvert$.
8. *(Tư duy lựa chọn)* Khi tính đạo hàm số bằng máy tính, vì sao sai phân trung tâm $\dfrac{f(a+h)-f(a-h)}{2h}$ chính xác hơn sai phân tiến $\dfrac{f(a+h)-f(a)}{h}$, nhưng ta lại không thể chọn $h$ nhỏ tùy ý (ví dụ $h = 10^{-16}$) trong số thực dấu phẩy động?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Tại $x = 0$, $y = \lvert x\rvert$ có hai tiếp tuyến một phía với hệ số góc $-1$ và $+1$ (góc nhọn). Ngược lại, với $y = \sqrt[3]{x}$, tỷ số sai phân $\dfrac{h^{1/3}}{h} = h^{-2/3} \to +\infty$ từ cả hai phía: đồ thị có **tiếp tuyến thẳng đứng** (hệ số góc vô hạn) chứ không phải góc nhọn.
8. Về toán học, sai số cắt cụt của sai phân trung tâm là $O(h^2)$ thay vì $O(h)$. Nhưng trên máy tính, nếu $h$ quá nhỏ (cỡ $10^{-16}$), hiệu $f(a+h) - f(a-h)$ bị **triệt tiêu chữ số có nghĩa (catastrophic cancellation)** do sai số làm tròn dấu phẩy động, làm kết quả sai lệch nặng. Thực tế thường chọn $h \approx 10^{-5}$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu khái niệm **đạo hàm dưới (subderivative)** dùng cho hàm lồi không khả vi như $f(x) = \lvert x\rvert$ trong tối ưu hóa (ví dụ hồi quy Lasso), nơi tại góc nhọn $x = 0$ ta thay một hệ số góc duy nhất bằng cả một đoạn $[-1, 1]$ các hệ số góc hợp lệ.
{: start="9"}

**Mức tổng hợp (phong cách Demidovich).**

7. Dùng định nghĩa đạo hàm tính $f'(x)$ của $f(x) = \sqrt{2x + 1}$ với $x > -\dfrac{1}{2}$.
8. Xét tính liên tục và khả vi tại $x = 0$ của $f(x) = \lvert x\rvert(x - 1)$.
9. Tìm $a, b$ để hàm $f(x) = \begin{cases} x^2 + 1, & x \le 1 \\ ax + b, & x > 1 \end{cases}$ khả vi tại $x = 1$.
10. Tìm góc giữa hai đường cong $y = x^2$ và $y = x^3$ tại các giao điểm của chúng.
11. Cho $f(x) = \lvert x\rvert^3$. Chứng minh $f$ khả vi trên toàn $\mathbb{R}$, tìm $f'(x)$ và tính $f''(0)$.
12. Chứng minh từ định nghĩa: nếu $f$ là hàm chẵn khả vi trên $\mathbb{R}$ thì $f'$ là hàm lẻ; nếu $f$ là hàm lẻ khả vi trên $\mathbb{R}$ thì $f'$ là hàm chẵn.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\dfrac{\sqrt{2(x+h)+1} - \sqrt{2x+1}}{h} = \dfrac{2}{\sqrt{2(x+h)+1} + \sqrt{2x+1}} \to \dfrac{1}{\sqrt{2x+1}}$.
8. Hàm liên tục tại $0$ vì $f(0) = 0$. Tuy nhiên $f'_+(0) = \lim_{h\to 0^+}(h - 1) = -1$ và $f'_-(0) = \lim_{h\to 0^-}(1 - h) = 1$, nên $f$ không khả vi tại $0$.
9. Liên tục tại $1$: $a + b = 2$. Đạo hàm hai phía bằng nhau: $f'_-(1) = 2 = a = f'_+(1)$, suy ra $a = 2, b = 0$.
10. Giao điểm $(0, 0)$ và $(1, 1)$. Tại $(0, 0)$ hai tiếp tuyến đều có hệ số góc $0$ nên góc bằng $0$. Tại $(1, 1)$ các hệ số góc là $2$ và $3$, nên $\tan\theta = \left\lvert\dfrac{3 - 2}{1 + 6}\right\rvert = \dfrac{1}{7}$, góc $\theta = \arctan\dfrac{1}{7}$.
11. $f'(x) = 3x^2$ khi $x > 0$, $-3x^2$ khi $x < 0$, và $f'(0) = \lim_{h\to 0}\tfrac{\lvert h\rvert^3}{h} = 0$, tức $f'(x) = 3x\lvert x\rvert$. Tiếp tục $f''(0) = \lim_{h\to 0}\tfrac{3h\lvert h\rvert}{h} = 0$.
12. Nếu $f(-x) = f(x)$ thì $f'(-x) = \lim_{h\to 0}\dfrac{f(-x+h)-f(-x)}{h} = \lim_{h\to 0}\dfrac{f(x-h)-f(x)}{h} = -f'(x)$. Tương tự cho hàm lẻ.
{: start="7"}

</details>

## Góc bài tập Demidovich: Góc giữa hai đường cong

Theo Demidovich (Chương 2, §4, bài 621–623), **góc giữa hai đường cong** $y = f(x)$ và $y = g(x)$ tại giao điểm $(x_0, y_0)$ là góc giữa hai tiếp tuyến của chúng, xác định bởi:
$$\tan\theta = \left\lvert\frac{f'(x_0) - g'(x_0)}{1 + f'(x_0)g'(x_0)}\right\rvert.$$

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich (bài 622).** Tìm góc cắt nhau tại gốc tọa độ giữa $y = \sin x$ và $y = \sin 2x$.

Tại $x_0 = 0$: $k_1 = (\sin x)'\big|_{0} = 1$ và $k_2 = (\sin 2x)'\big|_{0} = 2$. Do đó:
$$\tan\theta = \left\lvert\frac{2 - 1}{1 + 2\cdot 1}\right\rvert = \frac{1}{3} \implies \theta = \arctan\frac{1}{3} \approx 18{,}43^\circ.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bản chất đạo hàm:** $f'(a) = \lim_{h\to 0}\dfrac{f(a+h)-f(a)}{h}$ là giới hạn của tỷ số sai phân — vừa là hệ số góc tiếp tuyến, vừa là tốc độ biến thiên tức thời.
- **Tiếp tuyến tại $(a, f(a))$:** $y = f(a) + f'(a)(x - a)$.
- **Liên hệ khả vi – liên tục:** Khả vi tại $a \implies$ liên tục tại $a$; chiều ngược lại sai (ví dụ $\lvert x\rvert$ tại $0$ có góc nhọn, $\sqrt[3]{x}$ tại $0$ có tiếp tuyến đứng).
- **Tính toán thực tế:** Sai phân trung tâm $\dfrac{f(a+h)-f(a-h)}{2h}$ chính xác hơn hẳn sai phân tiến nhờ triệt tiêu sai số bậc nhất.
</div>
