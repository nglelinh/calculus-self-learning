---
layout: post
title: "Diện tích hình phẳng và thể tích vật thể"
chapter: '06'
order: 1
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Diện tích giữa hai đường cong, thể tích bằng lát cắt, phương pháp đĩa, vòng đệm và vỏ trụ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- thiết lập công thức diện tích giữa hai đường cong theo biến $x$ hoặc biến $y$ bằng tư duy phần tử nhỏ;
- tính thể tích vật thể tổng quát khi biết hàm diện tích thiết diện $A(x)$;
- tính thể tích vật thể tròn xoay bằng phương pháp đĩa, vòng đệm và vỏ trụ, đồng thời chọn phương pháp thuận tiện nhất;
- vận dụng tích phân hình học vào bồn chứa công nghiệp, hệ số bất bình đẳng Gini và khoảng cách phân phối trong học máy.

</div>

## 1. Bài toán mở đầu: Chiếc bồn chứa cong và tư duy "cắt hay cuộn?"

Một kỹ sư thiết kế bồn chứa nước bằng thép không gỉ có dạng paraboloid: lấy đường cong $y = x^2$ (đơn vị mét) quay quanh trục $y$ thẳng đứng, chiều cao tổng cộng $4\text{ m}$. Để làm thước đo mực nước gắn bên ngoài thành bồn, kỹ sư cần trả lời hai câu hỏi:

1. Toàn bộ bồn chứa được bao nhiêu mét khối nước?
2. Khi mực nước dâng tới nửa chiều cao ($h = 2\text{ m}$), bồn đã đầy $50\%$ dung tích hay ít hơn?

Với hình trụ hay hình hộp chữ nhật, ta có sẵn công thức nhân diện tích đáy với chiều cao. Nhưng thành bồn ở đây cong, bán kính thay đổi liên tục theo độ cao $y$. Ta không có một công thức sơ cấp có sẵn nào cho hình khối này.

Chiến lược giải quyết của giải tích tích phân gồm đúng ba bước:
1. **Chia nhỏ** miền hoặc vật thể thành vô số mảnh nguyên tố cực mỏng (dải chữ nhật, lát cắt phẳng, đĩa tròn, hoặc vỏ trụ).
2. **Xấp xỉ** diện tích hoặc thể tích của mỗi mảnh bằng một hình sơ cấp có công thức quen thuộc.
3. **Cộng lại và lấy giới hạn** khi độ dày tiến về $0$ — tổng Riemann biến thành một tích phân xác định.

Khi nắm vững tư duy "phần tử nhỏ" này, bạn không cần học thuộc máy móc công thức mà có thể tự dựng lại chúng cho mọi hình dạng mới.

## 2. Trực giác hình học: Từ dải hẹp đến lát cắt, đĩa và vỏ trụ

![Diện tích miền phẳng giữa y = x và y = x^2]({{ site.baseurl }}/img/chapter06/06_01_area_volume_solids.svg)
*Miền phẳng kẹp giữa $y = x$ và $y = x^2$ trên $[0, 1]$ có diện tích bằng $\int_0^1 (x - x^2)\,dx = \frac{1}{6}$.*

Trước khi viết các định nghĩa chính thức, hãy hình dung bốn bức tranh hình học chính:

1. **Diện tích phẳng (cắt theo dải dọc hoặc dải ngang):** Giữa hai đường $y = f(x)$ (trên) và $y = g(x)$ (dưới), một dải thẳng đứng rất hẹp tại $x$ gần như là một hình chữ nhật có chiều cao $f(x) - g(x)$ và bề rộng $dx$. Nếu hai đường cong dễ viết theo $y$ ($x = u(y)$ bên phải, $x = v(y)$ bên trái), ta xoay $90^\circ$ và cắt thành các dải nằm ngang có chiều dài $u(y) - v(y)$, bề rộng $dy$.
2. **Thể tích theo lát cắt (nguyên lý Cavalieri):** Cắt một ổ bánh mì thành hàng trăm lát mỏng vuông góc với trục $x$. Lát ở vị trí $x$ có mặt cắt diện tích $A(x)$ và độ dày $dx$, nên thể tích gần như một lăng trụ mỏng $A(x)\,dx$.
3. **Phương pháp đĩa và vòng đệm (lát cắt vuông góc trục quay):** Khi quay một dải hẹp *thẳng đứng* quanh trục $Ox$, nó quét thành một chiếc **đĩa** tròn đặc bán kính $f(x)$ (nếu sát trục) hoặc một chiếc **vòng đệm** (hình vành khuyên dày $dx$) có bán kính ngoài $f(x)$ và bán kính trong $g(x)$.
4. **Phương pháp vỏ trụ (lát cắt song song trục quay):** Nếu lấy chính dải hẹp thẳng đứng đó quay quanh trục $Oy$, nó không tạo ra đĩa mà quét thành một **vỏ trụ** mỏng (như một lớp vỏ hành tây) có bán kính $x$, chiều cao $f(x) - g(x)$ và độ dày $dx$. Hãy tưởng tượng dùng kéo cắt dọc vỏ trụ đó rồi trải phẳng ra: ta được một tấm hình hộp chữ nhật kích thước $2\pi x \times \bigl(f(x)-g(x)\bigr) \times dx$.

## 3. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Diện tích hình phẳng và Thể tích theo lát cắt).**

- Nếu $f, g$ liên tục và $f(x) \ge g(x)$ trên $[a, b]$, diện tích miền giới hạn bởi $y=f(x)$, $y=g(x)$, $x=a$, $x=b$ là:
  $$A = \int_a^b \bigl(f(x) - g(x)\bigr)\,dx.$$
  Tổng quát khi hai đường cắt nhau, $A = \int_a^b \lvert f(x) - g(x)\rvert\,dx$. Tương tự theo biến $y$ trên $[c, d]$ với $u(y) \ge v(y)$: $A = \int_c^d \bigl(u(y) - v(y)\bigr)\,dy$.
- Nếu vật thể nằm giữa $x=a$ và $x=b$ có diện tích thiết diện vuông góc với trục $Ox$ là hàm liên tục $A(x)$, thì thể tích của nó là:
  $$V = \int_a^b A(x)\,dx.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Thể tích vật thể tròn xoay: Đĩa, Vòng đệm, Vỏ trụ).** Cho $0 \le g(x) \le f(x)$ liên tục trên $[a, b]$.

- **Phương pháp đĩa** (quay miền dưới $y=f(x)$ quanh trục $Ox$):
  $$V = \pi \int_a^b f(x)^2\,dx.$$
- **Phương pháp vòng đệm** (quay miền giữa $y=g(x)$ và $y=f(x)$ quanh trục $Ox$):
  $$V = \pi \int_a^b \bigl(f(x)^2 - g(x)^2\bigr)\,dx.$$
- **Phương pháp vỏ trụ** (quay miền giữa $y=g(x)$ và $y=f(x)$, với $0 \le a < b$, quanh trục $Oy$):
  $$V = 2\pi \int_a^b x\bigl(f(x) - g(x)\bigr)\,dx.$$
</div>

## 4. Bản chất toán học: "Tại sao lại thế?"

### Tại sao vỏ trụ không mất phần sai số khi trải phẳng?

Một câu hỏi tự nhiên: khi cắt một vỏ trụ mỏng có bán kính trong $x$, bán kính ngoài $x + dx$ và chiều cao $h = f(x) - g(x)$ để trải phẳng, mặt ngoài ($2\pi(x+dx)$) rộng hơn mặt trong ($2\pi x$). Liệu công thức $2\pi x h\,dx$ có bỏ sót phần thể tích đáng kể nào không?

<div class="textbook-proof" markdown="1">
**Giải thích đại số.** Thể tích chính xác của vỏ trụ giữa bán kính $x$ và $x + \Delta x$ (chiều cao $h$) là hiệu hai hình trụ:

$$\Delta V = \pi (x + \Delta x)^2 h - \pi x^2 h = \pi\bigl(2x\,\Delta x + (\Delta x)^2\bigr)h = 2\pi x h\,\Delta x + \pi h (\Delta x)^2.$$

Khi chia đoạn $[a, b]$ thành $n$ phần đều nhau có $\Delta x = \dfrac{b-a}{n}$ rồi lấy tổng, phần dư cộng dồn là:

$$\sum_{i=1}^n \pi h_i (\Delta x)^2 = \Delta x \sum_{i=1}^n \pi h_i\,\Delta x \xrightarrow{n \to \infty} 0 \cdot \int_a^b \pi h(x)\,dx = 0.$$

Phần sai số $(\Delta x)^2$ nhỏ hơn bậc của $\Delta x$, nên triệt tiêu hoàn toàn khi qua giới hạn!
</div>

### Khi nào chọn Đĩa/Vòng đệm, khi nào chọn Vỏ trụ?

Điểm cần lưu ý là mối quan hệ giữa **dải cắt** và **trục quay**:
- **Dải cắt vuông góc trục quay $\implies$ Đĩa hoặc Vòng đệm.**
- **Dải cắt song song trục quay $\implies$ Vỏ trụ.**

Nếu quay quanh trục $Oy$ mà miền phẳng cho sẵn theo $y = f(x)$ (như $y = x - x^3$ trên $[0, 1]$), việc giải ngược $x$ theo $y$ để dùng vòng đệm đòi hỏi giải phương trình bậc ba — gần như bất khả thi. Trong khi đó, dải thẳng đứng theo $dx$ song song với trục $Oy$ cho phép dùng ngay **vỏ trụ** $2\pi \int_0^1 x(x-x^3)\,dx$ chỉ trong hai dòng!

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Diện tích hai đường cong).** Tính diện tích giới hạn bởi $y=x^2-2$ và $y=x$.

Giao điểm: $x^2-2=x \iff x=-1$ hoặc $x=2$. Trên $[-1,2]$, đường thẳng nằm trên parabol ($x \ge x^2-2$). Vậy:

$$A=\int_{-1}^2\bigl(x-x^2+2\bigr)\,dx=\Big[\tfrac{x^2}{2}-\tfrac{x^3}{3}+2x\Big]_{-1}^2=\tfrac{10}{3}-\left(-\tfrac{7}{6}\right)=\tfrac{9}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hình chóp – lát cắt tổng quát).** Hình chóp đáy vuông cạnh $a$, cao $h$. Ở độ sâu $y$ tính từ đỉnh, tam giác đồng dạng cho thiết diện là hình vuông cạnh $\tfrac{ay}{h}$, diện tích $A(y) = \tfrac{a^2y^2}{h^2}$. Vậy:

$$V=\int_0^h\frac{a^2y^2}{h^2}\,dy=\frac{a^2h}{3},$$

chứng minh công thức "một phần ba diện tích đáy nhân chiều cao" mà không cần cắt ghép hình học phức tạp.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hình cầu – phương pháp đĩa).** Quay nửa hình tròn $y=\sqrt{R^2-x^2}$ quanh trục $Ox$:

$$V=\pi\int_{-R}^R(R^2-x^2)\,dx=\pi\Big[R^2x-\tfrac{x^3}{3}\Big]_{-R}^R=\frac{4}{3}\pi R^3.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Hai phương pháp, cùng một miền).** Xét miền giữa $y=x$ và $y=x^2$, $0\le x\le 1$.

- **Quay quanh trục $Ox$ (vòng đệm):** $V=\pi\int_0^1(x^2-x^4)\,dx=\pi\left(\tfrac{1}{3}-\tfrac{1}{5}\right)=\tfrac{2\pi}{15}$.
- **Quay quanh trục $Oy$ (vỏ trụ):** $V=2\pi\int_0^1x(x-x^2)\,dx=2\pi\left(\tfrac{1}{3}-\tfrac{1}{4}\right)=\tfrac{\pi}{6}$.

Kiểm tra lần hai bằng vòng đệm theo $y$: với $y\in[0,1]$, bán kính ngoài là $\sqrt{y}$, bán kính trong là $y$, nên $V=\pi\int_0^1(y-y^2)\,dy=\tfrac{\pi}{6}$. Hoàn toàn khớp!
</div>

{% include interactive-frame.html path="interactives/chapter06/solid-of-revolution.html" title="Vật thể tròn xoay" description="Dựng vật thể bằng đĩa hoặc vỏ trụ, tăng số lát để tổng gần thể tích đúng." height="720px" %}

## Video ngắn

{% include reel.html src="solids-of-revolution.mp4" caption="Vật thể tròn xoay của y = √x trên [0, 4]: cắt thành đĩa hay cuộn thành vỏ trụ đều ra 8π; thể tích quả cầu 32π/3 bằng đĩa, vì sao hình nón bằng 1/3 hình trụ, vòng đệm giữa y = √x và y = x/2, định lý Pappus (diện tích × quãng đường trọng tâm), và hình xuyến 0.6π² bằng Pappus (video không lời, khoảng 3 phút 3 giây)." %}

{% include reel.html src="calc-0601-volume-toon.mp4" caption="Thể tích bằng tích phân, dạng hoạt hình 3D: ước lượng bằng một hình trụ (gấp đôi thể tích thật), cắt khối nước thành đĩa (4, 8, 16, 64 lát cho 10π, 9π, 8,5π, 8,125π, tiến về 8π), vòng đệm khi quay miền giữa y = x và y = x² quanh Ox (2π/15), vỏ trụ trải phẳng khi quay quanh Oy (π/6), nguyên lý Cavalieri và thể tích kim tự tháp a²h/3 (có lời đọc tiếng Việt, khoảng 4 phút 40 giây)." %}

{% include reel.html src="calc-0601-volume-disk-shell.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): So sánh trực quan phương pháp Đĩa/Vành khăn và Vỏ trụ trên cùng một khối tròn xoay y = x − x² quanh trục Oy, quy tắc chọn lát cắt nhanh và lưu ý khi dịch trục quay (khoảng 3 phút 4 giây)." %}

## 5. Khám phá quy luật: Tốc độ đầy của các loại bồn chứa

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét ba bồn chứa có cùng chiều cao $H$:
- **Bồn 1 (Hình trụ):** bán kính không đổi $R$ ($V(h) = \pi R^2 h$).
- **Bồn 2 (Paraboloid):** quay $y = x^2$ quanh $Oy$, tức bán kính ở độ cao $y$ là $\sqrt{y}$ ($V(h) = \pi\int_0^h y\,dy = \tfrac{\pi}{2}h^2$).
- **Bồn 3 (Hình nón ngược đỉnh dưới):** bán kính ở độ cao $y$ tỷ lệ thuận với $y$, tức $r(y) = ky$ ($V(h) = \pi\int_0^h k^2 y^2\,dy = \tfrac{\pi k^2}{3}h^3$).

Ta lập bảng tỷ lệ phần trăm dung tích $\dfrac{V(h)}{V(H)}$ theo tỷ lệ chiều cao mực nước $\dfrac{h}{H}$:

| Tỷ lệ chiều cao $h/H$ | Bồn trụ ($h/H$) | Bồn paraboloid $(h/H)^2$ | Bồn nón ngược $(h/H)^3$ |
|---|---|---|---|
| $0.25$ ($1/4$ chiều cao) | $25.0\%$ | $6.25\%$ | $1.56\%$ |
| $0.50$ ($1/2$ chiều cao) | $50.0\%$ | $25.0\%$ | $12.5\%$ |
| $0.75$ ($3/4$ chiều cao) | $75.0\%$ | $56.25\%$ | $42.19\%$ |
| $1.00$ (đầy bồn) | $100\%$ | $100\%$ | $100\%$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Tại sao ở nửa chiều cao ($h/H = 0.5$), bồn paraboloid chỉ chứa $25\%$ nước còn bồn nón chỉ chứa $12.5\%$?
2. Nếu bơm nước vào bồn nón ngược với lưu lượng không đổi (lít/phút), mực nước dâng nhanh nhất lúc mới bắt đầu bơm hay lúc gần đầy?
3. Với bồn paraboloid $y = x^2$ cao $4\text{ m}$ ở bài toán mở đầu, vạch $50\%$ dung tích phải đặt ở độ cao bao nhiêu mét?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì phần dưới của paraboloid và nón ngược bị thu hẹp lại rất nhiều so với phần miệng phía trên; thể tích tập trung chủ yếu ở nửa trên.
2. Lúc mới bắt đầu bơm ($h$ nhỏ), thiết diện $A(h)$ rất nhỏ nên mực nước dâng lên cực nhanh; khi gần đầy, thiết diện loe rộng nên mực nước dâng chậm lại.
3. Cần $(h/4)^2 = 0.5 \implies h = 4/\sqrt{2} = 2\sqrt{2} \approx 2.83\text{ m}$, cao hơn hẳn mức $2\text{ m}$!

</details>
</div>

## 6. Ứng dụng

Từ kỹ thuật thiết kế công nghiệp đến kinh tế học và học máy, tích phân diện tích và thể tích xuất hiện dưới hai cách nhìn bổ trợ nhau:

### Nhóm A – Kỹ thuật và Thiết kế vật lý

**Thể tích bồn chứa (giải bài toán mở đầu).** Bồn hình paraboloid tạo bởi quay $y=x^2$ (mét) quanh trục $Oy$, cao $4\text{ m}$. Thiết diện ngang ở độ cao $y$ là hình tròn bán kính $x = \sqrt{y}$, diện tích $A(y) = \pi y$, nên:

$$V = \pi \int_0^4 y\,dy = \Big[\tfrac{\pi y^2}{2}\Big]_0^4 = 8\pi \approx 25.13\text{ m}^3.$$

Khi mực nước cao $h$, thể tích là $\tfrac{\pi}{2}h^2$: ở nửa chiều cao ($h=2\text{ m}$), bồn chứa $2\pi\text{ m}^3$, đúng bằng $1/4$ dung tích toàn bồn.

### Nhóm B – Kinh tế học và Học máy

- **Kinh tế học (Hệ số Gini):** Đường cong Lorenz $L(p)$ biểu diễn tỷ lệ thu nhập của $p$ phần trăm dân số nghèo nhất, nằm dưới đường bình đẳng tuyệt đối $y = p$. Diện tích miền kẹp giữa hai đường là $A = \int_0^1 \bigl(p - L(p)\bigr)\,dp$. Hệ số bất bình đẳng Gini được định nghĩa bằng $G = 2A = 1 - 2\int_0^1 L(p)\,dp$ (đã tính gần đúng ở bài 04_05).
- **Học máy (Khoảng cách biến phân toàn phần):** Để đo mức độ khác biệt giữa hai phân phối xác suất $p(x)$ (dữ liệu huấn luyện) và $q(x)$ (dữ liệu thực tế), người ta dùng một nửa diện tích nằm giữa hai đường cong mật độ:
  $$\text{TV}(p, q) = \frac{1}{2}\int_{-\infty}^{\infty} \lvert p(x) - q(x)\rvert\,dx.$$
  Giá trị bằng $0$ khi hai phân phối trùng nhau, và bằng $1$ khi chúng hoàn toàn tách rời.

## 7. Bài tập và mở rộng

Hệ thống bài tập dưới đây được sắp xếp theo **5 tầng năng lực toán học**, kèm theo các bài tập tổng hợp rèn luyện kỹ năng.

**Tầng 1 – Tính toán (Computational).**

1. Tính diện tích giới hạn bởi $y=x^2$ và $y=2x$.
2. Quay miền dưới $y=\sqrt{x}$, $0\le x\le 4$, quanh trục $Ox$. Tính thể tích.
3. Tính diện tích miền giữa $y=\sin x$ và $y=\cos x$ với $\tfrac{\pi}{4}\le x\le\tfrac{5\pi}{4}$.
4. Quay miền dưới $y=x^2$, $0\le x\le 2$, quanh trục $Oy$. Tính thể tích bằng vỏ trụ.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Giao điểm $x=0,2$: $\int_0^2(2x-x^2)\,dx=4-\tfrac{8}{3}=\tfrac{4}{3}$.
2. $\pi\int_0^4 x\,dx=8\pi$.
3. $\int_{\pi/4}^{5\pi/4}(\sin x-\cos x)\,dx=\Big[-\cos x-\sin x\Big]_{\pi/4}^{5\pi/4}=2\sqrt{2}$.
4. $2\pi\int_0^2 x\cdot x^2\,dx=8\pi$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

5. Không tính tích phân, hãy giải thích vì sao quay miền dưới $y = f(x)$ trên $[a, b]$ quanh đường thẳng $y = -1$ (thay vì $y = 0$) cho thể tích $\pi\int_a^b \bigl(f(x)+1\bigr)^2\,dx$ chứ không phải $\pi\int_a^b \bigl(f(x)^2 + 1\bigr)\,dx$.
6. Cho miền phẳng giới hạn bởi $y = \ln x$, $y = 0$, $y = 1$ và $x = 0$. Nên thiết lập tích phân tính diện tích theo biến $x$ hay biến $y$? Vì sao?
{: start="5"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

5. Khoảng cách từ điểm $(x, f(x))$ đến trục quay $y = -1$ là bán kính $R(x) = f(x) - (-1) = f(x) + 1$. Diện tích đĩa là $\pi R(x)^2 = \pi(f(x)+1)^2$.
6. Nên tích phân theo biến $y$: $\int_0^1 e^y\,dy = e - 1$, chỉ cần một tích phân sơ cấp thay vì phải chia miền tại $x = 1$ và tích phân từng phần $\ln x$.

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

7. *(Bài tập nâng cao)* Hình xuyến: quay hình tròn $(x-R)^2+y^2\le r^2$ ($0<r<R$) quanh trục $Oy$. Chứng minh $V=2\pi^2 Rr^2$.
8. *(Bài tập nâng cao)* Vật thể có đáy là hình tròn $x^2+y^2\le 1$, mọi thiết diện vuông góc với trục $Ox$ là hình vuông. Tính thể tích.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

7. Vỏ trụ: $V=2\pi\int_{R-r}^{R+r}x\cdot 2\sqrt{r^2-(x-R)^2}\,dx$. Đặt $u=x-R$: phần $\int_{-r}^r u\sqrt{r^2-u^2}\,du=0$ (hàm lẻ), phần còn lại $2\pi R\cdot 2\cdot\tfrac{\pi r^2}{2} = 2\pi^2 Rr^2$.
8. Cạnh hình vuông $2\sqrt{1-x^2}$: $V=\int_{-1}^1 4(1-x^2)\,dx=\tfrac{16}{3}$.
{: start="7"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

9. *(Tư duy phản biện)* Một sinh viên tính thể tích khi quay miền giữa $y = x$ và $y = x^2$ ($0\le x\le 1$) quanh trục $Ox$ bằng công thức $V = \pi\int_0^1 (x - x^2)^2\,dx$. Kết quả này sai ở đâu về mặt hình học, và lớn hơn hay nhỏ hơn đáp án đúng $\tfrac{2\pi}{15}$?
10. *(Tư duy lựa chọn)* Quay miền dưới $y = \sin x$ ($0 \le x \le \pi$) quanh trục $Oy$. Hãy so sánh việc thiết lập tích phân bằng phương pháp vỏ trụ và phương pháp vòng đệm.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

9. Công thức $\pi\int_0^1(x-x^2)^2\,dx = \tfrac{\pi}{30}$ là thể tích khi quay miền sát trục $Ox$ với bán kính $(x - x^2)$, hoàn toàn không phải vòng đệm (bán kính ngoài $x$, trong $x^2$). Sai lầm là lấy bình phương của hiệu thay vì hiệu hai bình phương: $(R-r)^2 < R^2 - r^2$ khi $0 < r < R$, nên kết quả nhỏ hơn nhiều so với đáp án đúng $\tfrac{2\pi}{15}$.
10. **Vỏ trụ** chỉ cần một tích phân đơn giản: $V = 2\pi\int_0^\pi x\sin x\,dx = 2\pi^2$ (tích phân từng phần một lần). **Vòng đệm** theo $y$ phải dùng hàm ngược: $V = \pi\int_0^1 \bigl((\pi - \arcsin y)^2 - (\arcsin y)^2\bigr)\,dy$, rất cồng kềnh.

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

11. *(Nguyên lý Cavalieri & Vật thể Steinmetz)* Hai hình trụ tròn bán kính $R$ cắt nhau vuông góc (trục nằm trên $Ox$ và $Oy$). Hãy dùng phương pháp lát cắt nằm ngang (vuông góc với $Oz$) để chứng minh phần giao chung của hai hình trụ có thể tích $V = \tfrac{16}{3}R^3$ (một giá trị hữu tỷ đẹp không chứa $\pi$!).
{: start="11"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

11. Ở độ cao $z \in [-R, R]$, lát cắt của mỗi hình trụ là một dải rộng $2\sqrt{R^2-z^2}$; giao của hai dải vuông góc là một hình vuông cạnh $2\sqrt{R^2-z^2}$, diện tích $A(z) = 4(R^2-z^2)$. Tích phân $\int_{-R}^R 4(R^2-z^2)\,dz = \tfrac{16}{3}R^3$ (chính là dạng tổng quát của bài tập 8!).

</details>

**Bài tập bổ sung (phong cách Demidovich).**

12. Tính diện tích hình phẳng giới hạn bởi parabol $y=x^2-2x$ và đường thẳng $y=x$.
13. Tính diện tích hình phẳng giới hạn bởi hai đường $x=y^2$ và $x=2-y^2$.
14. Tính diện tích miền giới hạn bởi một nhịp đường cycloid $x=a(t-\sin t)$, $y=a(1-\cos t)$ ($0\le t\le 2\pi$) và trục $Ox$.
15. Quay miền giới hạn bởi $y=e^{-x}$, $y=0$, $x=0$, $x=1$ quanh trục $Oy$ và quanh trục $Ox$. Tính hai thể tích tương ứng.
16. Tính thể tích chỏm cầu chiều cao $h$ cắt từ hình cầu bán kính $R$ ($0<h\le R$).
17. Một vật thể có đáy là elip $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$; mọi thiết diện vuông góc với trục $Ox$ là tam giác đều. Tính thể tích vật thể.
{: start="12"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

12. Giao điểm tại $x=0$ và $x=3$. $S=\int_0^3 \big(x-(x^2-2x)\big)\,dx = \int_0^3 (3x-x^2)\,dx = \dfrac{9}{2}$.
13. Giao điểm tại $y=\pm 1$. $S=\int_{-1}^1 (2-2y^2)\,dy = \dfrac{8}{3}$.
14. $S=\int_0^{2\pi} y(t)x'(t)\,dt = a^2\int_0^{2\pi}(1-\cos t)^2\,dt = 3\pi a^2$.
15. Quanh $Oy$ (vỏ trụ): $V_y=2\pi\int_0^1 x e^{-x}\,dx = 2\pi\left(1-\dfrac{2}{e}\right)$. Quanh $Ox$ (đĩa): $V_x=\pi\int_0^1 e^{-2x}\,dx = \dfrac{\pi}{2}\left(1-\dfrac{1}{e^2}\right)$.
16. $V=\pi\int_{R-h}^R (R^2-x^2)\,dx = \dfrac{\pi h^2(3R-h)}{3}$.
17. Cạnh tam giác đều tại $x$ là $s=2b\sqrt{1-x^2/a^2}$, diện tích thiết diện $A(x)=\dfrac{\sqrt{3}}{4}s^2 = \sqrt{3}b^2\left(1-\dfrac{x^2}{a^2}\right)$. Tích phân trên $[-a,a]$ cho $V=\dfrac{4\sqrt{3}}{3}ab^2$.
{: start="12"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tư duy phần tử nhỏ:** Mọi công thức diện tích và thể tích đều xuất phát từ việc xấp xỉ một lát mỏng (hình chữ nhật, thiết diện $A(x)$, đĩa, vòng đệm, vỏ trụ) rồi tích phân hóa tổng Riemann.
- **Diện tích phẳng:** $A = \int_a^b \lvert f(x) - g(x)\rvert\,dx$ hoặc tích phân theo $y$ khi biên phải–trái đơn giản hơn.
- **Thể tích vật thể:** Thiết diện tổng quát $V = \int_a^b A(x)\,dx$; quay quanh trục cắt lát vuông góc dùng **đĩa / vòng đệm** $\pi\int(f^2 - g^2)\,dx$; quay quanh trục song song lát cắt dùng **vỏ trụ** $2\pi\int x(f-g)\,dx$.
- **Mẹo kiểm tra nhanh:** Luôn kiểm tra đơn vị (diện tích bậc $2$, thể tích bậc $3$) và đối chiếu bằng phương pháp thứ hai khi có thể.
</div>
