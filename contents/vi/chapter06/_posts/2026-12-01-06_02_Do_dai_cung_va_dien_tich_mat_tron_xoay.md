---
layout: post
title: "Độ dài cung và diện tích mặt tròn xoay"
chapter: '06'
order: 2
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Độ dài đường cong là giới hạn độ dài đường gấp khúc; công thức cho đồ thị và đường tham số; diện tích mặt tròn xoay."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- suy ra công thức độ dài cung $\int_a^b\sqrt{1+f'(x)^2}\,dx$ từ giới hạn của đường gấp khúc;
- tính độ dài của đồ thị hàm số và của đường cong tham số (gắn với ý nghĩa tích phân của tốc độ);
- thiết lập và tính diện tích mặt tròn xoay $2\pi\int_a^b f(x)\sqrt{1+f'(x)^2}\,dx$;
- nhận biết các tích phân độ dài cung không có nguyên hàm sơ cấp (như chu vi elip) và áp dụng tích phân số.

</div>

## 1. Bài toán mở đầu: Đo chiều dài một sợi dây cong

Một kỹ sư điện cần đặt mua dây cáp treo giữa hai cột điện cách nhau $20\text{ m}$. Do trọng lượng bản thân, sợi dây võng xuống tạo thành một đường cong $y = f(x)$ gọi là đường dây xích (*catenary*). Tương tự, một cầu thủ đá quả bóng bay theo quỹ đạo parabol $y = x - \tfrac{x^2}{20}$ đạt tầm xa $20\text{ m}$ — thực tế quả bóng đã bay quãng đường dài hơn $20\text{ m}$ bao nhiêu?

Với đoạn thẳng nối $(x_1, y_1)$ và $(x_2, y_2)$, định lý Pythagoras cho ngay độ dài $\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$. Nhưng một đường cong uốn lượn liên tục thì không thể dùng thước thẳng đo một lần. Ta phải cắt nó thành nhiều đoạn cực nhỏ, coi mỗi đoạn như một đoạn thẳng, cộng lại rồi cho số đoạn tiến ra vô cùng.

## 2. Trực giác hình học và "Cái bẫy bậc thang"

![Xấp xỉ độ dài cung bằng đường gấp khúc]({{ site.baseurl }}/img/chapter06/06_02_arc_length_polyline.svg)
*Đường gấp khúc nội tiếp chia cung $y = \sin x$ thành các đoạn nhỏ $\Delta s_i = \sqrt{(\Delta x_i)^2 + (\Delta y_i)^2}$.*

Chia đoạn $[a, b]$ thành $n$ phần bởi $x_0 < x_1 < \dots < x_n$. Trên mỗi đoạn nhỏ $[x_{i-1}, x_i]$, ta nối hai điểm $(x_{i-1}, f(x_{i-1}))$ và $(x_i, f(x_i))$ bằng một đoạn thẳng. Đoạn thẳng đó là cạnh huyền của tam giác vuông có hai cạnh góc vuông $\Delta x_i$ và $\Delta y_i$:

$$\Delta s_i = \sqrt{\Delta x_i^2 + \Delta y_i^2}.$$

**Cảnh báo trực giác ("Cái bẫy bậc thang"):** Tại sao ta phải nối hai đầu mút bằng đoạn thẳng nghiêng mà không đi theo đường gấp khúc ngang–dọc (như bậc thang)? Hãy thử với đường chéo hình vuông đơn vị từ $(0,0)$ đến $(1,1)$:
- Đường chéo có độ dài $\sqrt{2} \approx 1.414$.
- Đường bậc thang $n$ bậc đi ngang $1/n$ rồi lên $1/n$ luôn có tổng chiều dài bằng $n\bigl(\tfrac{1}{n}+\tfrac{1}{n}\bigr) = 2$, **cho dù $n = 10^9$**!

Đường bậc thang hội tụ về đường chéo về mặt *vị trí*, nhưng độ dài của nó không hội tụ về $\sqrt{2}$ vì hướng đi của nó không bám theo tiếp tuyến của đường cong. Để đo đúng độ dài cung, đường gấp khúc bắt buộc phải có **độ dốc tiến về đạo hàm $f'(x)$**.

**Trực giác diện tích mặt tròn xoay:** Tương tự, khi quay đoạn thẳng nghiêng dài $ds = \sqrt{1+f'(x)^2}\,dx$ quanh trục $Ox$, nó không quét ra một hình trụ ngang mà tạo thành một **dải nón cụt** mỏng có bán kính trung bình $f(x)$ và đường sinh $ds$, nên diện tích mặt xung quanh là $2\pi f(x)\,ds$.

## 3. Khám phá quy luật: Đường gấp khúc hội tụ thế nào?

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Độ dài cung parabol $y = x^2$ trên $[0, 1]$).** Chia $[0, 1]$ thành $n$ đoạn đều nhau. Ta so sánh tổng độ dài đường gấp khúc nội tiếp $L_n = \sum_{i=1}^n \sqrt{\Delta x^2 + \Delta y_i^2}$ với tổng độ dài đường bậc thang ngang–dọc $B_n = \sum_{i=1}^n (\Delta x + \Delta y_i)$:

| Số đoạn $n$ | Bước $\Delta x$ | Đường gấp khúc $L_n$ | Sai số $\lvert L - L_n\rvert$ | Đường bậc thang $B_n$ |
|---|---|---|---|---|
| $1$ | $1.0000$ | $1.41421$ | $6.47\cdot 10^{-2}$ | $2.00000$ |
| $2$ | $0.5000$ | $1.46043$ | $1.85\cdot 10^{-2}$ | $2.00000$ |
| $4$ | $0.2500$ | $1.47415$ | $4.79\cdot 10^{-3}$ | $2.00000$ |
| $8$ | $0.1250$ | $1.47773$ | $1.21\cdot 10^{-3}$ | $2.00000$ |
| $16$ | $0.0625$ | $1.47864$ | $3.03\cdot 10^{-4}$ | $2.00000$ |

*(Giá trị đúng: $L \approx 1.478943$.)*

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Khi tăng gấp đôi số đoạn $n$, sai số $\lvert L - L_n\rvert$ giảm xấp xỉ bao nhiêu lần?
2. Tại sao $L_n$ luôn nhỏ hơn giá trị đúng $L$?
3. Vì sao $B_n$ luôn giữ nguyên bằng $2$ dù $n$ tăng lên?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Sai số giảm gần đúng $4$ lần mỗi khi nhân đôi $n$ (tốc độ hội tụ $O(n^{-2})$).
2. Vì đoạn thẳng luôn là đường ngắn nhất nối hai điểm trên đường cong, nên đường gấp khúc nội tiếp luôn ngắn hơn cung thật.
3. Với hàm đồng biến trên $[0, 1]$, tổng các bước ngang luôn bằng $1 - 0 = 1$ và tổng các bước dọc luôn bằng $f(1) - f(0) = 1$, nên $B_n = 1 + 1 = 2$ bất biến.

</details>
</div>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vi phân cung).** Với đường cong trơn $y = f(x)$, phần tử độ dài cung (vi phân cung) được định nghĩa bởi:

$$ds = \sqrt{dx^2 + dy^2} = \sqrt{1 + f'(x)^2}\,dx.$$

Với đường cong tham số $x = x(t)$, $y = y(t)$, vi phân cung là:

$$ds = \sqrt{x'(t)^2 + y'(t)^2}\,dt.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Độ dài cung).** Nếu $f$ có đạo hàm liên tục trên $[a, b]$, độ dài đồ thị của $f$ là:

$$L = \int_a^b \sqrt{1 + f'(x)^2}\,dx.$$

Nếu đường cong tham số $x = x(t)$, $y = y(t)$ ($t \in [\alpha, \beta]$) có đạo hàm liên tục và không đi lặp lại đoạn nào (đơn):

$$L = \int_\alpha^\beta \sqrt{x'(t)^2 + y'(t)^2}\,dt.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Diện tích mặt tròn xoay).** Với $f \ge 0$ có đạo hàm liên tục trên $[a, b]$, mặt tròn xoay tạo bởi quay đồ thị $y = f(x)$ quanh trục $Ox$ có diện tích:

$$S = 2\pi \int_a^b f(x)\sqrt{1 + f'(x)^2}\,dx = 2\pi \int_a^b f(x)\,ds.$$
</div>

## 5. Chứng minh và bản chất toán học: "Tại sao lại thế?"

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Trên mỗi đoạn $[x_{i-1}, x_i]$, theo Định lý giá trị trung bình Lagrange, tồn tại $\xi_i \in (x_{i-1}, x_i)$ sao cho $\Delta y_i = f(x_i) - f(x_{i-1}) = f'(\xi_i)\,\Delta x_i$. Khi đó:

$$\Delta s_i = \sqrt{\Delta x_i^2 + \Delta y_i^2} = \sqrt{1 + \left(\frac{\Delta y_i}{\Delta x_i}\right)^2}\,\Delta x_i = \sqrt{1 + f'(\xi_i)^2}\,\Delta x_i.$$

Tổng độ dài đường gấp khúc là $\sum_{i=1}^n \sqrt{1 + f'(\xi_i)^2}\,\Delta x_i$ — chính là một tổng Riemann của hàm liên tục $\sqrt{1 + f'(x)^2}$. Khi $\max \Delta x_i \to 0$, tổng này hội tụ về $\int_a^b \sqrt{1 + f'(x)^2}\,dx$.
</div>

**Hai điểm cần lưu ý:**
1. **Ý nghĩa vật lý của công thức tham số:** Vector vận tốc tại thời điểm $t$ là $\bigl(x'(t), y'(t)\bigr)$, nên $\sqrt{x'(t)^2 + y'(t)^2}$ chính là **tốc độ tức thời** $v(t)$. Do đó $L = \int_\alpha^\beta v(t)\,dt$: *độ dài cung chính là quãng đường đi được khi tích phân tốc độ theo thời gian*.
2. **Tại sao diện tích mặt tròn xoay không dùng $2\pi f(x)\,dx$?** Nếu thay $ds$ bằng $dx$, ta đang xấp xỉ dải mặt cong bằng một hình trụ nằm ngang thay vì hình nón cụt nghiêng. Dù $dx \to 0$, tỷ số $\dfrac{ds}{dx} = \sqrt{1 + f'(x)^2}$ không tiến về $1$ (trừ khi $f'(x)=0$). Bỏ mất nhân tử $\sqrt{1+f'(x)^2}$ sẽ làm sai lệch diện tích hoàn toàn — ví dụ với hình nón tạo bởi $y = x$ trên $[0, 1]$, thiếu $\sqrt{2}$ sẽ làm diện tích mặt xung quanh bị hụt mất gần $30\%$!

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính độ dài của $y=x^{3/2}$, $0\le x\le 4$. Ta có $f'(x)=\tfrac{3}{2}x^{1/2}$, nên:

$$L=\int_0^4\sqrt{1+\tfrac{9}{4}x}\,dx=\frac{8}{27}\Big[\left(1+\tfrac{9}{4}x\right)^{3/2}\Big]_0^4=\frac{8}{27}\left(10\sqrt{10}-1\right)\approx 9.073.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dây xích).** Dây treo tự do có dạng $y=\cosh x=\tfrac{e^x+e^{-x}}{2}$. Nhờ đồng nhất thức $1+\sinh^2x=\cosh^2x$, độ dài trên $[-1,1]$ là:

$$L=\int_{-1}^1\cosh x\,dx=2\sinh 1\approx 2.350.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Cycloid).** Một điểm trên vành bánh xe bán kính $r$ lăn không trượt trên mặt đường vẽ ra $x=r(t-\sin t)$, $y=r(1-\cos t)$. Một vòm ứng với $t\in[0,2\pi]$:

$$x'(t)^2+y'(t)^2=r^2\bigl((1-\cos t)^2+\sin^2t\bigr)=2r^2(1-\cos t)=4r^2\sin^2\tfrac{t}{2},$$

nên $L=\int_0^{2\pi}2r\sin\tfrac{t}{2}\,dt=8r$. Một vòm cycloid dài đúng bằng $8$ lần bán kính bánh xe.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Độ dài cung thường không tính được bằng hàm sơ cấp.** Với $y=x^2$ trên $[0,1]$ vẫn tính được (thế $2x=\sinh u$): $L=\tfrac{1}{4}\bigl(2\sqrt{5}+\ln(2+\sqrt{5})\bigr)\approx 1.479$. Nhưng chu vi elip $x=2\cos t$, $y=\sin t$ là $\int_0^{2\pi}\sqrt{4\sin^2t+\cos^2t}\,dt$, một "tích phân elliptic" không có nguyên hàm sơ cấp; quy tắc Simpson cho giá trị $\approx 9.688$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Mặt cầu và đới cầu Archimedes).** Với nửa đường tròn $f(x)=\sqrt{R^2-x^2}$, ta có $f'(x)=-\dfrac{x}{\sqrt{R^2-x^2}}$, nên:

$$f(x)\sqrt{1+f'(x)^2} = \sqrt{R^2-x^2}\cdot\frac{R}{\sqrt{R^2-x^2}} = R.$$

Vậy $S=2\pi\int_{-R}^R R\,dx=4\pi R^2$. Hơn nữa, đới cầu giữa hai mặt phẳng song song cách nhau $h$ có diện tích $2\pi Rh$, hoàn toàn không phụ thuộc vào vị trí cắt gần cực hay gần xích đạo (định lý nổi tiếng của Archimedes).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5 (Sừng Gabriel).** Quay $y=\tfrac{1}{x}$, $x\ge 1$, quanh trục $Ox$. Thể tích bằng $\pi\int_1^\infty\tfrac{dx}{x^2}=\pi$ (hữu hạn). Nhưng diện tích mặt là:

$$S = 2\pi\int_1^\infty\frac{1}{x}\sqrt{1+\frac{1}{x^4}}\,dx \ge 2\pi\int_1^\infty\frac{dx}{x} = \infty.$$

Nghịch lý thú vị: một chiếc sừng chứa được đúng $\pi$ lít sơn, nhưng diện tích thành trong vô hạn nên không thể dùng chổi sơn hết mặt trong!
</div>

## Video ngắn

{% include reel.html src="arc-length-polyline.mp4" caption="Độ dài cung bằng đường gấp khúc: bánh xe lăn vẽ cycloid, đường gấp khúc 4, 16, 64 đoạn dần khít đường cong, tam giác vuông nhỏ cho Δs = √(Δx² + Δy²); cái bẫy bậc thang (độ dài luôn 2, không về √2), y = x² trên [0, 1] với L ≈ 1,4789, đa giác nội tiếp của Archimedes tiến về 2π, độ dài cycloid bằng diện tích dưới đường tốc độ, và đường Koch dài vô hạn (video không lời, khoảng 3 phút 9 giây)." %}

{% include reel.html src="calc-0602-arclength-surface-area.mp4" caption="Vi phân độ dài cung ds trong 3 dạng biểu diễn, tại sao diện tích mặt tròn xoay bắt buộc dùng S = ∫ 2πr ds thay vì dx và ví dụ tính diện tích mặt y = √x (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 6. Ứng dụng

### Nhóm A – Vật lý và Kỹ thuật

- **Quãng đường bay ném xiên (giải bài toán mở đầu):** Quả bóng bay theo $y=x-\tfrac{x^2}{20}$ (m) từ $x=0$ đến $x=20$. Đặt $u=1-\tfrac{x}{10}$:
  $$L=\int_0^{20}\sqrt{1+\left(1-\tfrac{x}{10}\right)^2}\,dx=20\int_0^1\sqrt{1+u^2}\,du=10\bigl(\sqrt{2}+\ln(1+\sqrt{2})\bigr)\approx 22.96\ \text{m},$$
  dài hơn tầm xa $20\text{ m}$ khoảng $15\%$.
- **Dây điện và cầu treo:** Dây treo giữa hai cột có dạng dây xích $y=a\cosh\tfrac{x}{a}$. Độ dài dây giữa $x=-d$ và $x=d$ là $2a\sinh\tfrac{d}{a}$; từ độ võng cho phép, kỹ sư tính được chính xác chiều dài dây cần đặt hàng.

### Nhóm B – Học máy và Tối ưu hóa

- **Độ dài quỹ đạo tối ưu (Optimization Path Length):** Trong quá trình huấn luyện mô hình học máy bằng phương pháp hạ gradient, bộ tham số $\theta(t)$ di chuyển trong không gian nhiều chiều. Tổng độ dài đường đi $\int_0^T \lVert \theta'(t)\rVert\,dt$ (phiên bản nhiều chiều của công thức tham số) được dùng để đánh giá độ ổn định của thuật toán tối ưu: hai thuật toán có thể hội tụ về cùng một điểm cực tiểu, nhưng thuật toán nào bị dao động zíc-zắc sẽ có độ dài đường đi lớn hơn nhiều.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính độ dài đoạn $y=2x+1$, $0\le x\le 3$, bằng tích phân và kiểm tra bằng Pythagoras.
2. Tính chu vi đường tròn bán kính $r$ bằng $x=r\cos t$, $y=r\sin t$.
3. Tính độ dài của $y=\tfrac{x^2}{4}-\tfrac{\ln x}{2}$, $1\le x\le e$.
4. Tính độ dài toàn bộ đường astroid $x=\cos^3t$, $y=\sin^3t$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\int_0^3\sqrt{5}\,dx=3\sqrt{5}$; đoạn nối $(0,1)$ và $(3,7)$ dài $\sqrt{9+36}=3\sqrt{5}$.
2. $\int_0^{2\pi}r\,dt=2\pi r$.
3. $1+f'(x)^2=\left(\tfrac{x}{2}+\tfrac{1}{2x}\right)^2$, nên $L=\int_1^e\left(\tfrac{x}{2}+\tfrac{1}{2x}\right)dx=\dfrac{e^2+1}{4}\approx 2.097$.
4. $\sqrt{x'(t)^2+y'(t)^2}=3\lvert\sin t\cos t\rvert$; bốn phần bằng nhau: $4\int_0^{\pi/2}3\sin t\cos t\,dt=6$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

5. Một chất điểm chuyển động theo phương trình tham số $x = \cos(2t)$, $y = \sin(2t)$ với $t \in [0, 2\pi]$. Nếu áp dụng máy móc công thức $\int_0^{2\pi} \sqrt{x'(t)^2 + y'(t)^2}\,dt$, ta thu được $4\pi$, gấp đôi chu vi đường tròn đơn vị! Vì sao kết quả lại là $4\pi$ và Định lý 1 đã nhấn mạnh điều kiện gì để tránh lỗi này?
{: start="5"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

5. Với $t \in [0, 2\pi]$, góc $2t$ chạy từ $0$ đến $4\pi$, tức chất điểm đi hết đường tròn **hai vòng**. Tích phân tốc độ cho *tổng quãng đường đi được* ($4\pi$), còn muốn đo *độ dài hình học của đường cong* ($2\pi$), Định lý 1 yêu cầu đường cong không được đi lặp lại một đoạn hai lần (chỉ lấy $t \in [0, \pi]$).

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

6. *(Bài tập nâng cao)* Tính diện tích mặt tạo bởi quay $y=\sqrt{x}$, $0\le x\le 2$, quanh trục $Ox$.
7. *(Bài tập nâng cao)* Chứng minh khẳng định của Archimedes trong ví dụ 4: đới cầu giữa $x=c$ và $x=c+h$ ($-R\le c<c+h\le R$) có diện tích $2\pi Rh$.
{: start="6"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

6. $f\sqrt{1+f'^2}=\sqrt{x+\tfrac{1}{4}}$: $S=2\pi\cdot\tfrac{2}{3}\Big[(x+\tfrac{1}{4})^{3/2}\Big]_0^2=\tfrac{4\pi}{3}\left(\tfrac{27}{8}-\tfrac{1}{8}\right)=\tfrac{13\pi}{3}\approx 13.61$.
7. Như ví dụ 4, hàm dưới dấu tích phân là hằng số $R$: $2\pi\int_c^{c+h}R\,dx=2\pi Rh$.
{: start="6"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

8. *(Tư duy phản biện)* Trong Ví dụ 5 (Sừng Gabriel), thể tích hữu hạn $\pi$ nhưng diện tích mặt lại vô hạn. Một bạn nói: *"Nếu đổ đầy sơn vào trong sừng là $\pi$ lít, chẳng phải mặt trong của sừng đã bị sơn ướt hết rồi sao? Tại sao toán học lại bảo diện tích mặt trong vô hạn?"* Hãy giải thích nghịch lý này dưới góc độ độ dày lớp sơn.
{: start="8"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

8. Khi sơn bằng chổi, lớp sơn phải có độ dày tối thiểu $\delta > 0$ (ví dụ cỡ kích thước một phân tử sơn). Nếu diện tích mặt là vô hạn thì lượng sơn để phủ dày $\delta$ là $\delta \cdot \infty = \infty$. Khi đổ đầy sơn vào lòng sừng, ở vùng $x$ rất lớn bán kính sừng $1/x$ nhỏ hơn cả độ dày $\delta$ (nhỏ hơn một nguyên tử), nên thực chất không có lớp sơn dày $\delta$ nào phủ được vào phần đuôi vô tận đó.

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm: Đường cong Fractal và chiều dài vô hạn)* Bông tuyết Koch được tạo bằng cách bắt đầu từ một tam giác đều cạnh $1$, rồi ở mỗi bước chia mỗi cạnh thành $3$ phần bằng nhau và dựng thêm một tam giác đều nhỏ ở giữa (tức mỗi cạnh biến thành $4$ cạnh dài bằng $1/3$ ban đầu). Hãy tính chu vi $P_n$ sau $n$ bước và nhận xét giới hạn khi $n \to \infty$ (trong khi diện tích bông tuyết vẫn hữu hạn!).
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Sau mỗi bước, chiều dài tăng thêm $4/3$ lần, nên $P_n = 3\left(\tfrac{4}{3}\right)^n \to \infty$. Dù chu vi vô hạn, toàn bộ bông tuyết nằm gọn trong đường tròn ngoại tiếp tam giác ban đầu nên diện tích hữu hạn (chính xác bằng $\tfrac{8}{5}$ diện tích tam giác ban đầu).

</details>

**Bài tập bổ sung (phong cách Demidovich).**

10. Tính độ dài cung đường cong dây xích $y=a\cosh\dfrac{x}{a}$ trên $[-a,a]$ ($a>0$).
11. Tính độ dài cung đường cong $y=\ln(\cos x)$ với $0\le x\le \dfrac{\pi}{3}$.
12. Tính độ dài toàn bộ đường hình tim (cardioid) $r=a(1+\cos\theta)$ ($a>0$).
13. Tính diện tích mặt tròn xoay tạo bởi quay cung $y=x^3$ ($0\le x\le 1$) quanh trục $Ox$.
14. Tính diện tích mặt tròn xoay tạo bởi quay đường astroid $x=a\cos^3 t$, $y=a\sin^3 t$ ($0\le t\le \pi$) quanh trục $Ox$.
15. (Kèn Gabriel) Quay đường $y=\dfrac{1}{x}$ ($x\ge 1$) quanh trục $Ox$. Chứng minh thể tích hữu hạn nhưng diện tích mặt xung quanh vô hạn.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

10. $y'=\sinh\dfrac{x}{a}$, $\sqrt{1+(y')^2}=\cosh\dfrac{x}{a}$. $L=\int_{-a}^a\cosh\dfrac{x}{a}\,dx = 2a\sinh 1 = a\left(e-\dfrac{1}{e}\right)$.
11. $y'=-\tan x$, $\sqrt{1+(y')^2}=\sec x$. $L=\int_0^{\pi/3}\sec x\,dx = \ln(2+\sqrt{3})$.
12. $L=2\int_0^\pi\sqrt{r^2+(r')^2}\,d\theta = 2a\int_0^\pi\sqrt{2+2\cos\theta}\,d\theta = 4a\int_0^\pi\cos\dfrac{\theta}{2}\,d\theta = 8a$.
13. $S=2\pi\int_0^1 x^3\sqrt{1+9x^4}\,dx = \dfrac{\pi}{27}(10\sqrt{10}-1)$.
14. Trên $[0,\pi/2]$, $ds=3a\sin t\cos t\,dt$. Theo tính đối xứng: $S=4\pi\int_0^{\pi/2}(a\sin^3 t)(3a\sin t\cos t)\,dt = \dfrac{12\pi a^2}{5}$.
15. $V=\pi\int_1^\infty\dfrac{dx}{x^2}=\pi < \infty$, nhưng $S=2\pi\int_1^\infty\dfrac{1}{x}\sqrt{1+\dfrac{1}{x^4}}\,dx \ge 2\pi\int_1^\infty\dfrac{dx}{x}=\infty$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Độ dài cung:** $L=\int_a^b\sqrt{1+f'(x)^2}\,dx$; đường tham số đơn: $L=\int_\alpha^\beta\sqrt{x'(t)^2+y'(t)^2}\,dt$ (tích phân của tốc độ theo thời gian).
- **Tránh bẫy trực giác:** Đường gấp khúc phải bám theo hướng tiếp tuyến (không dùng bậc thang ngang–dọc).
- **Diện tích mặt tròn xoay quanh trục $Ox$:** $S=2\pi\int_a^b f(x)\sqrt{1+f'(x)^2}\,dx$ (lớp nón cụt $2\pi f\,ds$, không dùng $dx$).
- **Thực tế tính toán:** Dây xích $\cosh x$ và cycloid cho tích phân đẹp; nhiều cung như elip dẫn đến tích phân không sơ cấp và cần cầu phương số (Simpson).
</div>
