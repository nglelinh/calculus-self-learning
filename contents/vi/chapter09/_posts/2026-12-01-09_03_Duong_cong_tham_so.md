---
layout: post
title: "Đường cong tham số"
chapter: '09'
order: 3
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Hàm vector và đường cong tham số trong mặt phẳng và không gian; vector tiếp tuyến, tiếp tuyến, độ dốc; độ dài cung và tham số hoá theo độ dài cung."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- mô tả đường cong phẳng và đường cong không gian bằng hàm vector $\mathbf{r}(t)$ và vẽ phác các đường quen thuộc;
- tính vector tiếp tuyến $\mathbf{r}'(t)$, viết phương trình tiếp tuyến, tính độ dốc $\dfrac{dy}{dx}$ và nhận diện điểm không trơn;
- chứng minh và tính độ dài cung $\int_a^b\lVert\mathbf{r}'(t)\rVert\,dt$;
- tham số hóa lại một đường cong theo độ dài cung để chuẩn hóa tốc độ về $1$.

</div>

## 1. Bài toán mở đầu: Tại sao đồ thị $y = f(x)$ không đủ?

Trong các chương trước, hầu hết đường cong đều có dạng $y = f(x)$: mỗi $x$ chỉ có tối đa một $y$. Nhưng thế giới thực không chịu bó buộc như vậy! Hãy thử mô tả ba chuyển động quen thuộc sau bằng $y = f(x)$:
1. **Đường tròn và elip:** ngay cả đường tròn đơn vị $x^2 + y^2 = 1$ cũng không phải đồ thị của một hàm số duy nhất.
2. **Đường đi của một điểm trên vành bánh xe đang lăn (cycloid):** điểm đó vừa tiến tới vừa lên xuống, lặp lại theo từng vòng quay.
3. **Đường xoắn lò xo hoặc quỹ đạo cánh tay robot trong không gian 3D:** đường cong uốn lượn tự do theo ba chiều $x, y, z$, thậm chí có thể tự cắt chính nó.

Giải pháp tự nhiên nhất là tách từng tọa độ thành hàm theo một biến chung $t$ (thường đóng vai trò **thời gian**): $x = x(t), y = y(t), z = z(t)$. Khi đó mỗi tọa độ là một hàm một biến thông thường, và toàn bộ công cụ đạo hàm, tích phân của các chương 2–6 dùng được ngay!

## 2. Trực giác hình học: Quỹ đạo, tiếp tuyến và điều kiện trơn

![Đường cong tham số cycloid và vector vận tốc r'(t)]({{ site.baseurl }}/img/chapter09/09_03_parametric_cycloid.svg)
*Đường cycloid $(t - \sin t, 1 - \cos t)$ cùng vector tiếp tuyến $\mathbf{r}'(t)$ chỉ hướng chuyển động tức thời.*

Hãy hình dung một chất điểm chuyển động trong không gian; tại thời điểm $t$, vị trí của nó là đầu mút của vector vị trí $\mathbf{r}(t) = (x(t), y(t), z(t))$. Khi $t$ thay đổi trên một khoảng $I$, đầu mút ấy vạch ra một **đường cong tham số**.

Để tìm hướng chuyển động tức thời tại $t$, ta xét dây cung $\mathbf{r}(t+h) - \mathbf{r}(t)$ nối vị trí lúc $t$ với vị trí lúc $t+h$. Chia cho khoảng thời gian $h$ được vận tốc trung bình; khi $h \to 0$, dây cung xoay dần về tiếp tuyến của đường cong và tỷ số tiến tới **vector tiếp tuyến** $\mathbf{r}'(t)$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm vector và đường cong trơn).** Một **hàm vector** là ánh xạ $\mathbf{r}(t) = (x(t), y(t), z(t))$ với $t \in I$. Tập các điểm $\mathbf{r}(t)$ là một **đường cong tham số**. Giới hạn, tính liên tục và đạo hàm được tính theo từng tọa độ:

$$\mathbf{r}'(t) = \lim_{h\to 0}\frac{\mathbf{r}(t+h)-\mathbf{r}(t)}{h} = \bigl(x'(t),\, y'(t),\, z'(t)\bigr).$$

Đường cong gọi là **trơn** trên $I$ nếu $\mathbf{r}'(t)$ liên tục và $\mathbf{r}'(t) \ne \mathbf{0}$ với mọi $t \in I$.
</div>

Một vài đường cong kinh điển: đường tròn $(\cos t, \sin t)$; elip $(a\cos t, b\sin t)$; đường xoắn ốc $(\cos t, \sin t, t)$; và **cycloid** $(t - \sin t,\, 1 - \cos t)$—quỹ đạo của một điểm trên vành bánh xe bán kính $1$ lăn không trượt trên đường thẳng.

**Tiếp tuyến và độ dốc phẳng:** Khi $\mathbf{r}'(t_0) \ne \mathbf{0}$, đường thẳng tiếp tuyến tại $t_0$ là $\mathbf{L}(s) = \mathbf{r}(t_0) + s\,\mathbf{r}'(t_0)$. Riêng với đường cong phẳng $(x(t), y(t))$, nếu $x'(t) \ne 0$, quy tắc dây chuyền cho độ dốc của tiếp tuyến theo hệ trục $Oxy$:

$$\frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{y'(t)}{x'(t)}.$$

*Vì sao cần điều kiện $\mathbf{r}'(t) \ne \mathbf{0}$ trong định nghĩa "trơn"?* Bởi nếu vận tốc bằng $\mathbf{0}$ tại một thời điểm $t_0$, chất điểm dừng hẳn lại rồi có thể đổi hướng đột ngột (thậm chí quay ngược $180^\circ$), tạo ra một **góc nhọn** hoặc **điểm lùi** trên hình vẽ dù $x(t), y(t)$ đều khả vi vô hạn!

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
- **Elip** $\mathbf{r}(t) = (2\cos t, \sin t)$ tại $t = \tfrac{\pi}{4}$: đi qua điểm $\left(\sqrt{2}, \tfrac{\sqrt{2}}{2}\right)$, độ dốc tiếp tuyến là $\dfrac{dy}{dx} = \dfrac{\cos t}{-2\sin t}\Big|_{t=\pi/4} = -\dfrac{1}{2}$.
- **Đường xoắn** $\mathbf{r}(t) = (\cos t, \sin t, t)$ tại $t = \tfrac{\pi}{2}$: đi qua $\left(0, 1, \tfrac{\pi}{2}\right)$, vector tiếp tuyến $\mathbf{r}'(t) = (-\sin t, \cos t, 1) = (-1, 0, 1)$. Tiếp tuyến là $\left(0, 1, \tfrac{\pi}{2}\right) + s(-1, 0, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Điểm không trơn).** Xét $\mathbf{r}(t) = (t^2, t^3)$. Dù $x(t) = t^2$ và $y(t) = t^3$ là các đa thức trơn tru, nhưng $\mathbf{r}'(t) = (2t, 3t^2)$ triệt tiêu tại $t = 0$. Khử $t$ cho đường $y^2 = x^3$ có một **điểm lùi** (mũi nhọn) tại gốc tọa độ: chất điểm đi theo nhánh dưới tới gốc, dừng lại ở $t=0$, rồi bật ngược ra theo nhánh trên.
</div>

### Video ngắn: Đường cong tham số và độ dài cung

{% include reel.html src="calc-0903-parametric-curves.mp4" caption="Quỹ đạo tham số tự cắt, vectơ tiếp tuyến và điểm gãy mũi nhọn khi r'(t) = 0, công thức độ dài cung và tham số hóa theo độ dài cung cho tốc độ đơn vị (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0903-arclength-tangent-cusp.mp4" caption="Chuyên sâu: Hàm vectơ r(t), vectơ tiếp tuyến và độ dốc dy/dx = y'/x', bẫy điểm mũi nhọn r'(t₀) = 0 trên đường cycloid, công thức độ dài cung và tham số tốc độ đơn vị s (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Bản chất toán học: Độ dài cung và Tham số hóa theo độ dài cung

Làm sao đo chiều dài một sợi dây cong $\mathbf{r}(t)$ khi $t$ chạy từ $a$ đến $b$? Ý tưởng vẫn là "chia nhỏ rồi lấy tổng" của tích phân xác định.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Độ dài cung).** Nếu $\mathbf{r}(t)$ trơn trên $[a, b]$ và đi qua đường cong đúng một lần khi $t$ tăng từ $a$ đến $b$, thì độ dài cung là

$$L = \int_a^b \lVert\mathbf{r}'(t)\rVert\,dt = \int_a^b \sqrt{x'(t)^2 + y'(t)^2 + z'(t)^2}\,dt.$$
</div>

<div class="textbook-proof" markdown="1">
**Ý chứng minh.** Chia $[a, b]$ thành $n$ đoạn nhỏ bởi $a = t_0 < t_1 < \dots < t_n = b$ với $\Delta t_i = t_i - t_{i-1}$, và xấp xỉ đường cong bằng đường gấp khúc nối các điểm $\mathbf{r}(t_i)$. Độ dài đoạn gấp khúc thứ $i$ là

$$\lVert\mathbf{r}(t_i) - \mathbf{r}(t_{i-1})\rVert = \sqrt{\bigl(x(t_i)-x(t_{i-1})\bigr)^2 + \bigl(y(t_i)-y(t_{i-1})\bigr)^2 + \bigl(z(t_i)-z(t_{i-1})\bigr)^2}.$$

Áp dụng Định lý Giá trị Trung bình trên $[t_{i-1}, t_i]$ cho từng tọa độ: $x(t_i) - x(t_{i-1}) = x'(t_i^*)\Delta t_i$, tương tự với $y'(t_i^{**})\Delta t_i$ và $z'(t_i^{***})\Delta t_i$. Khi $\Delta t_i \to 0$, các điểm trung gian hội tụ về nhau và tổng độ dài đường gấp khúc tiến tới tổng Riemann của $\sqrt{x'(t)^2 + y'(t)^2 + z'(t)^2}$, tức $\int_a^b \lVert\mathbf{r}'(t)\rVert\,dt$. (Lưu ý công thức độ dài đồ thị $y = f(x)$ ở bài 06_02 chính là trường hợp riêng $\mathbf{r}(t) = (t, f(t), 0)$.)
</div>

**Tại sao cần điều kiện "đi qua đúng một lần"?** Tích phân $\int_a^b \lVert\mathbf{r}'(t)\rVert\,dt$ thực chất đo **tổng quãng đường chất điểm đã đi** (tích phân của tốc độ). Nếu chất điểm chạy vòng quanh đường tròn đơn vị $2$ lần ($t \in [0, 4\pi]$), tích phân cho $4\pi$ chứ không phải chu vi $2\pi$ của đường tròn!

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đường xoắn ốc).** Với $\mathbf{r}(t) = (\cos t, \sin t, t)$, ta có $\mathbf{r}'(t) = (-\sin t, \cos t, 1)$, nên tốc độ không đổi $\lVert\mathbf{r}'(t)\rVert = \sqrt{\sin^2 t + \cos^2 t + 1} = \sqrt{2}$. Độ dài một vòng ($0 \le t \le 2\pi$) là

$$L = \int_0^{2\pi}\sqrt{2}\,dt = 2\pi\sqrt{2} \approx 8.886.$$

*Trực giác:* nếu cắt dọc mặt trụ bán kính $1$ và trải phẳng ra, một vòng đường xoắn chính là đường chéo của hình chữ nhật có đáy là chu vi $2\pi$ và chiều cao $2\pi$, nên dài $\sqrt{(2\pi)^2 + (2\pi)^2} = 2\pi\sqrt{2}$!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Cycloid).** Với $\mathbf{r}(t) = (t - \sin t,\, 1 - \cos t)$, ta có $\mathbf{r}'(t) = (1 - \cos t, \sin t)$, suy ra

$$\lVert\mathbf{r}'(t)\rVert = \sqrt{(1-\cos t)^2 + \sin^2 t} = \sqrt{2 - 2\cos t} = \sqrt{4\sin^2\tfrac{t}{2}} = 2\left\lvert\sin\tfrac{t}{2}\right\rvert.$$

Một vòm cycloid ($0 \le t \le 2\pi$, nơi $\sin\tfrac{t}{2} \ge 0$) có độ dài $\int_0^{2\pi} 2\sin\tfrac{t}{2}\,dt = \Bigl[-4\cos\tfrac{t}{2}\Bigr]_0^{2\pi} = 8$—gấp đúng $4$ lần đường kính bánh xe!
</div>

**Tham số hóa theo độ dài cung (chuẩn hóa tốc độ):** Một đường cong hình học có thể được vẽ với nhiều tốc độ khác nhau tùy cách chọn tham số $t$. Để tách riêng **hình dạng hình học** khỏi *tốc độ chạy*, ta đặt hàm độ dài cung tính từ $a$:

$$s(t) = \int_a^t \lVert\mathbf{r}'(u)\rVert\,du.$$

Vì $s'(t) = \lVert\mathbf{r}'(t)\rVert > 0$ (khi đường cong trơn), hàm $s(t)$ đồng biến và khả nghịch: ta có thể viết ngược $t = t(s)$ để biểu diễn đường cong theo biến mới $s$. Khi đó, theo quy tắc dây chuyền, $\left\lVert\dfrac{d\mathbf{r}}{ds}\right\rVert = \dfrac{\lVert\mathbf{r}'(t)\rVert}{s'(t)} = 1$: chất điểm đi với **tốc độ đơn vị** ($1$ đơn vị dài mỗi giây). Chẳng hạn với đường xoắn ở Ví dụ 3, $s = \sqrt{2}\,t \implies t = \dfrac{s}{\sqrt{2}}$, nên $\mathbf{r}(s) = \left(\cos\tfrac{s}{\sqrt{2}}, \sin\tfrac{s}{\sqrt{2}}, \tfrac{s}{\sqrt{2}}\right)$. Tham số $s$ này là điều quan trọng để định nghĩa độ cong ở bài 09_06.

## 4. Thí nghiệm hình học và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Cùng một đường cong, ba cách tham số hóa).** Xét nửa trên đường tròn đơn vị $x^2 + y^2 = 1$ ($y \ge 0$) đi từ $(1,0)$ đến $(-1,0)$ được mô tả theo ba cách khác nhau:

| Tham số hóa | Khoảng tham số | Vận tốc $\mathbf{r}'(t)$ | Tốc độ $\lVert\mathbf{r}'(t)\rVert$ | Độ dài $\int \lVert\mathbf{r}'(t)\rVert\,dt$ |
|---|---|---|---|---|
| $\mathbf{r}_1(t) = (\cos t, \sin t)$ | $t \in [0, \pi]$ | $(-\sin t, \cos t)$ | $1$ | $\pi$ |
| $\mathbf{r}_2(t) = (\cos 2t, \sin 2t)$ | $t \in [0, \tfrac{\pi}{2}]$ | $(-2\sin 2t, 2\cos 2t)$ | $2$ | $\pi$ |
| $\mathbf{r}_3(t) = (\cos t^2, \sin t^2)$ | $t \in [0, \sqrt{\pi}]$ | $(-2t\sin t^2, 2t\cos t^2)$ | $2t$ | $\pi$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau:
1. Tại sao cả ba tích phân đều cho cùng kết quả $\pi$, dù các biểu thức tốc độ hoàn toàn khác nhau?
2. Trong ba cách trên, cách nào chính là **tham số hóa theo độ dài cung**?
3. Ở $\mathbf{r}_3(t)$, điều gì xảy ra tại $t = 0$? Nửa đường tròn tại $(1,0)$ không hề bị nhọn, vậy vì sao $\mathbf{r}_3'(0) = \mathbf{0}$?
4. Nếu ta kéo dài khoảng tham số của $\mathbf{r}_1(t)$ thành $[0, 3\pi]$, công thức $\int_0^{3\pi}\lVert\mathbf{r}_1'(t)\rVert\,dt$ cho kết quả bao nhiêu, và nó có còn là độ dài nửa đường tròn không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì tốc độ thay đổi tỷ lệ nghịch với độ dài khoảng thời gian: đi nhanh gấp đôi ($\mathbf{r}_2$) thì chỉ mất nửa thời gian ($\tfrac{\pi}{2}$), nên quãng đường tích phân vẫn là $\pi$ (đây chính là phép đổi biến trong tích phân xác định).
2. $\mathbf{r}_1(t)$ vì tốc độ luôn bằng $1$, nên $s(t) = \int_0^t 1\,du = t$.
3. Tại $t = 0$, $\mathbf{r}_3'(0) = (0,0)$ chỉ vì chất điểm *khởi hành từ trạng thái đứng yên* (tốc độ bằng $0$ rồi tăng dần theo $2t$), chứ bản thân hình học của đường tròn vẫn trơn. Điều này nhắc ta rằng $\mathbf{r}'(t_0) = \mathbf{0}$ là điều kiện *cần* để có góc nhọn/điểm lùi, nhưng có thể tránh được bằng cách đổi tham số tốt hơn (như $\mathbf{r}_1$).
4. Tích phân cho $3\pi$ — đó là **tổng quãng đường đi được** sau $1.5$ vòng quay, vi phạm điều kiện "đi qua đúng một lần" của Định lý 1.

</details>
</div>

{% include interactive-frame.html path="interactives/chapter09/parametric-curve.html" title="Đường cong tham số" description="Cho t chạy: vectơ tiếp tuyến, độ dài cung và đường tròn mật tiếp." height="720px" %}

## 5. Ứng dụng

Đường cong tham số là ngôn ngữ tiêu chuẩn để điều khiển chuyển động trong kỹ thuật cơ khí và thiết kế đường nét trong đồ họa số.

### Nhóm A – Kỹ thuật Robot: Cánh tay hai khớp

- **Quỹ đạo đầu tay và không gian làm việc:** Một cánh tay robot phẳng gồm hai khâu có độ dài $L_1, L_2$ và hai góc khớp $\theta_1(t), \theta_2(t)$ thay đổi theo thời gian. Vị trí đầu gắp là một đường cong tham số:
  $$\mathbf{p}(t) = \Bigl(L_1\cos\theta_1 + L_2\cos(\theta_1+\theta_2),\ L_1\sin\theta_1 + L_2\sin(\theta_1+\theta_2)\Bigr).$$
  Đạo hàm $\mathbf{p}'(t)$ (tính qua quy tắc dây chuyền theo $\theta_1'(t), \theta_2'(t)$) cho biết vận tốc đầu gắp, từ đó suy ra mô-tơ ở hai khớp cần quay nhanh đến đâu để đầu gắp bám sát đường hàn hay đường cắt định sẵn. Hơn nữa, theo định lý cosin, $\lVert\mathbf{p}\rVert^2 = L_1^2 + L_2^2 + 2L_1L_2\cos\theta_2$, nên vùng với tới của cánh tay là hình vành khăn $\lvert L_1 - L_2\rvert \le \lVert\mathbf{p}\rVert \le L_1 + L_2$.

### Nhóm B – Đồ họa máy tính: Đường cong Bézier

- **Thiết kế phông chữ và đồ họa vector:** Các phần mềm như Illustrator, Figma hay trình dựng phông chữ TrueType/OpenType dùng **đường cong Bézier bậc ba** nối hai đầu mút $\mathbf{P}_0, \mathbf{P}_3$ nhờ hai điểm điều khiển $\mathbf{P}_1, \mathbf{P}_2$:
  $$\mathbf{B}(t) = (1-t)^3\mathbf{P}_0 + 3(1-t)^2 t\,\mathbf{P}_1 + 3(1-t)t^2\mathbf{P}_2 + t^3\mathbf{P}_3, \qquad t \in [0, 1].$$
  Lấy đạo hàm tại $t = 0$ và $t = 1$, ta được $\mathbf{B}'(0) = 3(\mathbf{P}_1 - \mathbf{P}_0)$ và $\mathbf{B}'(1) = 3(\mathbf{P}_3 - \mathbf{P}_2)$. Điều này giải thích trực tiếp thao tác quen thuộc khi vẽ vector: **"tay nắm"** $\mathbf{P}_1$ bạn kéo ra khỏi điểm neo $\mathbf{P}_0$ chính là vector chỉ hướng tiếp tuyến ban đầu, và kéo tay nắm càng dài thì đường cong càng "bám" theo hướng đó lâu hơn trước khi uốn về $\mathbf{P}_3$!

## 6. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá, kèm phần bài tập bổ sung phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Tìm tiếp tuyến của $(t^2,t^3)$ tại $t=1$.
2. Tìm vector tiếp tuyến đơn vị của $(e^t\cos t,e^t\sin t)$ tại $t=0$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Điểm $(1,1)$, $\mathbf{r}'=(2,3)$: $(1,1)+s(2,3)$, độ dốc $\tfrac32$.
2. $\mathbf{r}'=e^t(\cos t-\sin t,\sin t+\cos t)=(1,1)$ tại $0$; vector đơn vị $\tfrac1{\sqrt2}(1,1)$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính độ dài của $(t,t^{3/2})$, $0\le t\le4$.
4. Tính độ dài của $(e^t\cos t,e^t\sin t)$, $0\le t\le1$ (đường xoắn ốc logarit).
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\int_0^4\sqrt{1+\tfrac94t}\,dt=\tfrac8{27}\left(10^{3/2}-1\right)\approx9.073$.
4. $\lVert\mathbf{r}'\rVert=\sqrt2\,e^t$, độ dài $\sqrt2(e-1)\approx2.430$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính độ dài của đường astroid $(\cos^3t,\sin^3t)$, $0\le t\le2\pi$.
6. Chứng minh rằng nếu $\lVert\mathbf{r}(t)\rVert$ không đổi thì $\mathbf{r}'(t)\perp\mathbf{r}(t)$. Giải thích bằng hình học.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\lVert\mathbf{r}'\rVert=3\lvert\cos t\sin t\rvert$; trên $[0,\tfrac\pi2]$ tích phân bằng $\tfrac32$, nhân $4$: độ dài $6$.
6. Đạo hàm $\mathbf{r}\cdot\mathbf{r}=c$: $2\,\mathbf{r}\cdot\mathbf{r}'=0$. Đường cong nằm trên mặt cầu, nên tiếp tuyến vuông góc với bán kính.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một học sinh tính độ dài đường tròn $\mathbf{r}(t) = (\cos 2t, \sin 2t)$ trên $[0, 2\pi]$ bằng $\int_0^{2\pi}\lVert\mathbf{r}'(t)\rVert\,dt = \int_0^{2\pi} 2\,dt = 4\pi$, rồi kết luận chu vi đường tròn đơn vị bằng $4\pi$. Sai lầm nằm ở đâu?
8. *(Tư duy lựa chọn)* Khi cần vẽ đường cong trên màn hình máy tính bằng cách chia đều tham số $t_k = k/N$ rồi nối các điểm $\mathbf{r}(t_k)$ bằng đoạn thẳng, tại sao tham số hóa theo độ dài cung $\mathbf{r}(s)$ lại cho chất lượng hình ảnh đều đẹp hơn nhiều so với tham số hóa tùy ý?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Với $t \in [0, 2\pi]$, góc $2t$ chạy từ $0$ đến $4\pi$, tức là điểm $\mathbf{r}(t)$ quay đúng **hai vòng** quanh đường tròn! Định lý 1 yêu cầu đường cong chỉ được đi qua đúng một lần ($t \in [0, \pi]$).
8. Vì $\lVert d\mathbf{r}/ds\rVert = 1$, các bước chia đều $\Delta s$ tạo ra các điểm cách đều nhau dọc theo chiều dài đường cong; ngược lại, nếu tốc độ $\lVert\mathbf{r}'(t)\rVert$ biến thiên mạnh, các điểm vẽ sẽ dồn cục ở chỗ chậm và thưa thớt (gãy khúc) ở chỗ nhanh.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Hầu hết đường cong tham số quen thuộc (như đường elip $\mathbf{r}(t) = (a\cos t, b\sin t)$ với $a \ne b$) không thể tính được độ dài cung bằng hàm sơ cấp! Hãy tìm hiểu về **tích phân elliptic loại hai** $E(k) = \int_0^{\pi/2}\sqrt{1 - k^2\sin^2\theta}\,d\theta$ và thử áp dụng quy tắc Simpson (bài 04_05) với $n = 4$ để ước lượng chu vi elip có $a = 2, b = 1$.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Với $x = 2\cos t, y = \sin t$, $\lVert\mathbf{r}'(t)\rVert = \sqrt{4\sin^2 t + \cos^2 t} = \sqrt{1 + 3\sin^2 t}$. Chu vi là $4\int_0^{\pi/2}\sqrt{1 + 3\sin^2 t}\,dt \approx 9.6884$. Với $n=4$ trên $[0, \pi/2]$, Simpson đã cho kết quả sai lệch dưới $0.1\%$.
{: start="9"}

</details>

**Bổ sung (phong cách Demidovich).**

10. Viết phương trình đường thẳng tiếp tuyến của đường xoắn ốc $\mathbf{r}(t) = (2\cos t,\, 2\sin t,\, 3t)$ tại điểm ứng với $t = \dfrac{\pi}{2}$.
11. Tính độ dài cung của đường cong $\mathbf{r}(t) = \left(t^2,\, \dfrac{4}{3}t^{3/2},\, t\right)$ trên đoạn $0 \le t \le 2$.
12. Tính độ dài một nhịp của đường cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$ với $0 \le t \le 2\pi$ ($a > 0$).
13. Tham số hóa đường xoắn ốc $\mathbf{r}(t) = (a\cos t,\, a\sin t,\, bt)$ ($a, b > 0$) theo độ dài cung $s$ tính từ $t = 0$.
14. Tính độ cong $\kappa(0)$ của đường cong $\mathbf{r}(t) = (e^t\cos t,\, e^t\sin t,\, e^t)$ tại $t = 0$.
15. Chứng minh rằng nếu $\lVert\mathbf{r}(t)\rVert = c$ (hằng số) với mọi $t$, thì vector vị trí $\mathbf{r}(t)$ luôn vuông góc với vector tiếp tuyến $\mathbf{r}'(t)$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. $\mathbf{r}(\pi/2) = \left(0, 2, \frac{3\pi}{2}\right)$ và $\mathbf{r}'(\pi/2) = (-2, 0, 3) \implies \mathbf{L}(u) = \left(0, 2, \frac{3\pi}{2}\right) + u(-2, 0, 3)$.
11. $\lVert\mathbf{r}'(t)\rVert = \sqrt{4t^2 + 4t + 1} = 2t + 1 \implies L = \int_0^2 (2t + 1)\,dt = 6$.
12. $\sqrt{(x')^2 + (y')^2} = a\sqrt{2 - 2\cos t} = 2a\sin\frac{t}{2}$ trên $[0, 2\pi]$, nên $L = \int_0^{2\pi} 2a\sin\frac{t}{2}\,dt = 8a$.
13. $s(t) = \int_0^t \sqrt{a^2 + b^2}\,du = t\sqrt{a^2 + b^2} \implies \mathbf{r}(s) = \left(a\cos\frac{s}{\sqrt{a^2+b^2}},\, a\sin\frac{s}{\sqrt{a^2+b^2}},\, \frac{bs}{\sqrt{a^2+b^2}}\right)$.
14. $\mathbf{r}'(0) = (1, 1, 1)$, $\mathbf{r}''(0) = (0, 2, 1) \implies \mathbf{r}'(0)\times\mathbf{r}''(0) = (-1, -1, 2)$. Do đó $\kappa(0) = \frac{\lVert\mathbf{r}'(0)\times\mathbf{r}''(0)\rVert}{\lVert\mathbf{r}'(0)\rVert^3} = \frac{\sqrt{6}}{3\sqrt{3}} = \frac{\sqrt{2}}{3}$.
15. Đạo hàm hai vế của $\mathbf{r}(t)\cdot\mathbf{r}(t) = c^2$ thu được $2\mathbf{r}(t)\cdot\mathbf{r}'(t) = 0 \implies \mathbf{r}(t) \perp \mathbf{r}'(t)$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hàm vector $\mathbf{r}(t) = (x(t), y(t), z(t))$:** biểu diễn đường cong theo một tham số $t$; đạo hàm từng tọa độ cho vector tiếp tuyến (vận tốc) $\mathbf{r}'(t)$.
- **Độ trơn và tiếp tuyến:** đường cong trơn khi $\mathbf{r}'(t)$ liên tục và $\ne \mathbf{0}$; tiếp tuyến là $\mathbf{r}(t_0) + s\,\mathbf{r}'(t_0)$, độ dốc phẳng là $\frac{y'(t)}{x'(t)}$.
- **Độ dài cung:** $L = \int_a^b \lVert\mathbf{r}'(t)\rVert\,dt$ (khi đi qua đường cong đúng một lần); tham số hóa theo $s(t) = \int_a^t \lVert\mathbf{r}'(u)\rVert\,du$ chuẩn hóa tốc độ thành $\lVert d\mathbf{r}/ds\rVert = 1$.
- **Ứng dụng:** quỹ đạo cánh tay robot, đường cong Bézier trong đồ họa vector và thiết kế phông chữ.
</div>
