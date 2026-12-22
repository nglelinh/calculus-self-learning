---
layout: post
title: "Quy tắc tính đạo hàm"
chapter: '02'
order: 2
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Quy tắc tổng, tích, thương và hàm hợp; đạo hàm của x^n, sin, cos, e^x; bảng đạo hàm các hàm sơ cấp; đạo hàm của sigmoid và lan truyền ngược."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được *vì sao* $(fg)'$ không bằng $f'g'$ và cơ chế nhân dây chuyền của quy tắc hàm hợp;
- chứng minh được quy tắc tích, quy tắc hàm hợp, cùng các đạo hàm $(\sin x)' = \cos x$ và $(e^x)' = e^x$;
- đạo hàm thành thạo mọi hàm sơ cấp bằng bảng đạo hàm và bốn quy tắc cơ bản;
- nhận ra quy tắc hàm hợp là nền tảng của thuật toán lan truyền ngược trong mạng nơ-ron.

</div>

## 1. Bài toán mở đầu: Tại sao không thể dùng mãi định nghĩa?

Ở bài trước, chỉ để tính đạo hàm của $\sqrt{x}$ hay $\dfrac{1}{x}$ từ định nghĩa $\lim_{h\to 0}\dfrac{f(x+h)-f(x)}{h}$, ta đã phải nhân liên hợp hoặc quy đồng khá vất vả. Xét bài toán tính đạo hàm của một hàm hợp phức tạp hơn, chẳng hạn hàm mật độ kết hợp dao động:

$$f(x) = e^{-x^2/2}\sin(3x),$$

hoặc hàm mất mát của một mạng nơ-ron gồm hàng triệu phép toán lồng nhau. Nếu mỗi lần đều lập tỷ số sai phân và khử $h$, việc tính toán sẽ bất khả thi.

Giải pháp của giải tích là chiến lược **"chia để trị"**:
1. Ghi nhớ đạo hàm của một nhóm nhỏ các **thành phần cơ bản** ($x^n$, $\sin x$, $\cos x$, $e^x$).
2. Xây dựng **bốn quy tắc ghép nối** (tổng, tích, thương, hàm hợp) để tự động suy ra đạo hàm của mọi hàm phức tạp tạo thành từ các hàm cơ bản đó.

Đó cũng chính là cách các thư viện vi phân tự động (như PyTorch hay JAX) vận hành.

{% include living-textbook.html src="living_textbook_calc_chain.mp4" caption="Sách giáo khoa sống: Quy tắc dây chuyền — phóng đại biến đổi vi phân qua hai bước." %}

## 2. Trực giác hình học và cơ chế bên trong các quy tắc

![Quy tắc dây chuyền như hai tầng khuếch đại tốc độ]({{ site.baseurl }}/img/chapter02/02_02_chain_rule_gears.svg)
*Quy tắc dây chuyền: thay đổi nhỏ $\Delta x$ được khuếch đại qua hai tầng liên tiếp với hệ số $g'(x)$ rồi $f'(u)$.*

Trước khi phát biểu công thức, xét cơ sở trực giác của hai quy tắc dễ gây nhầm lẫn nhất:

1. **Quy tắc tích — Diện tích hình chữ nhật nở ra:** Xét hình chữ nhật có hai cạnh thay đổi theo thời gian là $f(x)$ và $g(x)$, diện tích $S = f(x)g(x)$. Khi $x$ tăng một lượng nhỏ $dx$, cạnh $f$ tăng $df$ và cạnh $g$ tăng $dg$. Diện tích tăng thêm gồm ba mảnh:
   - một dải dọc có diện tích $g\,df$,
   - một dải ngang có diện tích $f\,dg$,
   - một ô vuông nhỏ ở góc có diện tích $df\,dg$ (vô cùng bé bậc hai, biến mất khi chia cho $dx$ và lấy giới hạn).
   Vì vậy tốc độ thay đổi diện tích không phải là $f'g'$, mà là $f'g + fg'$.
2. **Quy tắc hàm hợp — Bánh răng truyền động:** Giả sử bánh răng $x$ quay làm bánh răng trung gian $u = g(x)$ quay nhanh gấp $2$ lần ($\frac{du}{dx} = 2$), và bánh răng $u$ lại làm bánh răng cuối $y = f(u)$ quay nhanh gấp $3$ lần ($\frac{dy}{du} = 3$). Khi đó $y$ quay nhanh gấp $3 \times 2 = 6$ lần so với $x$: tốc độ thay đổi **nhân** với nhau.
3. **Đạo hàm của $\sin t$ — Điểm quay trên đường tròn đơn vị:** Một điểm chuyển động tròn đều với tọa độ $(\cos t, \sin t)$ ở vận tốc góc $1\text{ rad/s}$. Vector vận tốc luôn tiếp xúc với đường tròn và có độ lớn $1$; hình chiếu đứng của nó đúng bằng $\cos t$, nên $(\sin t)' = \cos t$.

{% include reel.html src="why-sin-prime-is-cos.mp4" caption="Vì sao đạo hàm của sin là cos: vận tốc của điểm chuyển động tròn đều, phần dọc của vận tốc là cos t; vì sao sin t / t → 1 (và vì sao phải dùng radian), gia tốc cho (sin t)'' = −sin t, dịch pha π/2 với 4 lần đạo hàm quay về sin, và điểm chạy nhanh gấp đôi cho (sin 2t)' = 2 cos 2t (video không lời, khoảng 3 phút 11 giây)." %}

{% include reel.html src="calc-0202-product-chain-geometry.mp4" caption="Hình học của Quy tắc tích và Quy tắc chuỗi: hình chữ nhật u(x)·v(x) nở thêm hai dải v·Δu, u·Δv cùng góc nhỏ Δu·Δv biến mất khi chia Δx → 0 (kiểm chứng với x²·x³ tại x = 2 ra 80 thay vì 48), và cỗ máy phóng đại 2 tầng trên 3 trục số song song cho quy tắc chuỗi (×2 rồi ×3 bằng ×6) (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

## 3. Khám phá quy luật qua ví dụ số

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét hai hàm $f(x) = x^2$ và $g(x) = x^3$. Ta biết $f'(x) = 2x$ và $g'(x) = 3x^2$. Tại $x = 2$:
- $f(2) = 4$, $f'(2) = 4$.
- $g(2) = 8$, $g'(2) = 12$.

Bây giờ xét hàm tích $P(x) = f(x)g(x) = x^5$ và hàm hợp $C(x) = g(f(x)) = (x^2)^3 = x^6$. Hãy đối chiếu giá trị đạo hàm thật tại $x = 2$:

| Hàm cần xét | Công thức rút gọn | Đạo hàm thật tại $x = 2$ | Thử đoán ngây thơ |
|---|---|---|---|
| $P(x) = f(x)g(x)$ | $x^5$ | $5\cdot 2^4 = 80$ | $f'(2)g'(2) = 4\cdot 12 = 48$ (Sai) |
| $C(x) = g(f(x))$ | $x^6$ | $6\cdot 2^5 = 192$ | $g'(2) = 12$ hoặc $g'(f(2)) = 3\cdot 4^2 = 48$ (Sai) |

Xét $3$ câu hỏi sau:
1. Với $P(2)$, hãy tính thử $f'(2)g(2) + f(2)g'(2)$ và so sánh với $80$.
2. Với $C(2)$, hãy lấy $g'(f(2)) \cdot f'(2)$ và so sánh với $192$.
3. Vì sao $g'(f(2))$ chưa đủ mà phải nhân thêm $f'(2)$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. $f'(2)g(2) + f(2)g'(2) = 4\cdot 8 + 4\cdot 12 = 32 + 48 = 80$, trùng khớp với giá trị đạo hàm.
2. $g'(f(2))\cdot f'(2) = 48 \cdot 4 = 192$, trùng khớp với giá trị đạo hàm.
3. Vì $g'$ đo độ nhạy của $g$ theo biến $u = f(x)$, chưa tính đến việc bản thân $u$ cũng đang thay đổi với tốc độ $f'(x)$ khi $x$ nhúc nhích.

</details>
</div>

## 4. Định lý chuẩn xác và bảng đạo hàm cơ bản

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Quy tắc tổng, tích, thương).** Nếu $f, g$ khả vi tại $x$ thì:

1. **Tuyến tính:** $(f \pm g)' = f' \pm g'$ và $(cf)' = cf'$ ($c$ hằng số).
2. **Quy tắc tích:** $(fg)' = f'g + fg'$.
3. **Quy tắc thương:** $\left(\dfrac{f}{g}\right)' = \dfrac{f'g - fg'}{g^2}$ nếu $g(x) \ne 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Quy tắc hàm hợp / Chain rule).** Nếu $g$ khả vi tại $x$ và $f$ khả vi tại $g(x)$ thì hàm hợp $f \circ g$ khả vi tại $x$ và:

$$(f \circ g)'(x) = f'(g(x))\,g'(x).$$

Viết theo ký hiệu Leibniz với $y = f(u)$ và $u = g(x)$: $\dfrac{dy}{dx} = \dfrac{dy}{du}\cdot\dfrac{du}{dx}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Đạo hàm các hàm cơ bản).**

$$(\sin x)' = \cos x, \qquad (\cos x)' = -\sin x, \qquad (e^x)' = e^x, \qquad (x^n)' = nx^{n-1} \text{ ($n \in \mathbb{Z}^+$)}.$$
</div>

Bảng tổng hợp đạo hàm các hàm sơ cấp thường dùng (các hàm ngược và lũy thừa tổng quát sẽ chứng minh ở bài 02_03):

| $f(x)$ | $f'(x)$ | $f(x)$ | $f'(x)$ |
|---|---|---|---|
| $x^\alpha$ | $\alpha x^{\alpha-1}$ | $\ln x$ | $\dfrac{1}{x}$ |
| $e^x$ | $e^x$ | $a^x$ | $a^x\ln a$ |
| $\sin x$ | $\cos x$ | $\cos x$ | $-\sin x$ |
| $\tan x$ | $\dfrac{1}{\cos^2 x}$ | $\arctan x$ | $\dfrac{1}{1+x^2}$ |
| $\arcsin x$ | $\dfrac{1}{\sqrt{1-x^2}}$ | $\arccos x$ | $-\dfrac{1}{\sqrt{1-x^2}}$ |

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1 (Quy tắc tích).** Thêm bớt $f(x+h)g(x)$ vào tử số để tách riêng phần biến thiên của từng hàm:

$$\frac{f(x+h)g(x+h) - f(x)g(x)}{h} = f(x+h)\frac{g(x+h) - g(x)}{h} + g(x)\frac{f(x+h) - f(x)}{h}.$$

Khi $h \to 0$: do $f$ khả vi tại $x$ nên liên tục tại $x$ (Định lý 1 bài 02_01), suy ra $f(x+h) \to f(x)$; hai tỷ số sai phân tiến tới $g'(x)$ và $f'(x)$. Vậy giới hạn là $f(x)g'(x) + g(x)f'(x)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2 (Quy tắc hàm hợp).** Đặt $b = g(x)$ và định nghĩa hàm phụ:

$$\varphi(k) = \begin{cases} \dfrac{f(b+k) - f(b)}{k}, & k \ne 0, \\ f'(b), & k = 0. \end{cases}$$

Khi đó $\varphi$ liên tục tại $0$ và đẳng thức $f(b+k) - f(b) = \varphi(k)\,k$ đúng với *mọi* $k$, kể cả $k = 0$. Đặt $k = g(x+h) - g(x)$:

$$\frac{f(g(x+h)) - f(g(x))}{h} = \varphi(k)\cdot\frac{g(x+h) - g(x)}{h}.$$

Khi $h \to 0$ thì $k \to 0$ (vì $g$ liên tục), nên $\varphi(k) \to \varphi(0) = f'(b)$, còn thừa số sau tiến tới $g'(x)$.
</div>

**Điểm cần lưu ý:** Tại sao phải dựng hàm phụ $\varphi(k)$ thay vì viết ngay $\dfrac{f(g(x+h)) - f(g(x))}{g(x+h) - g(x)}\cdot\dfrac{g(x+h) - g(x)}{h}$? Vì ngay cả khi $h \ne 0$, hiệu $g(x+h) - g(x)$ vẫn có thể bằng $0$ (chẳng hạn $g$ là hàm hằng, hoặc hàm dao động cắt qua $g(x)$ vô hạn lần gần $x$). Hàm phụ $\varphi$ lấp kín lỗ hổng chia cho $0$ đó.

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 3.** Dùng công thức cộng lượng giác cho $\sin$:

$$\frac{\sin(x+h) - \sin x}{h} = \sin x\cdot\frac{\cos h - 1}{h} + \cos x\cdot\frac{\sin h}{h} \xrightarrow{h\to 0} \sin x\cdot 0 + \cos x\cdot 1 = \cos x.$$

Ở đây $\dfrac{\cos h - 1}{h} = -h\cdot\dfrac{1 - \cos h}{h^2} \to 0\cdot\tfrac{1}{2} = 0$ và $\dfrac{\sin h}{h} \to 1$ (bài 01_04). Tương tự cho $\cos x$. Với $e^x$: $\dfrac{e^{x+h} - e^x}{h} = e^x\dfrac{e^h - 1}{h} \to e^x\cdot 1 = e^x$. Với $x^n$: quy nạp bằng quy tắc tích, $(x^{n+1})' = (x\cdot x^n)' = x^n + x\cdot nx^{n-1} = (n+1)x^n$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Quy tắc tích và thương).**

- $(x^2\sin x)' = 2x\sin x + x^2\cos x$.
- $\left(\dfrac{x}{x^2+1}\right)' = \dfrac{(x^2+1) - x\cdot 2x}{(x^2+1)^2} = \dfrac{1 - x^2}{(x^2+1)^2}$. Đạo hàm bằng $0$ tại $x = \pm 1$, đó là nơi đồ thị đạt cực đại và cực tiểu (Chương 3).
- $(\tan x)' = \left(\dfrac{\sin x}{\cos x}\right)' = \dfrac{\cos^2 x + \sin^2 x}{\cos^2 x} = \dfrac{1}{\cos^2 x}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hàm hợp — Bóc từng lớp từ ngoài vào trong).**

- $\big((3x+1)^5\big)' = 5(3x+1)^4\cdot 3 = 15(3x+1)^4$.
- $\big(\sin(x^2)\big)' = \cos(x^2)\cdot 2x$.
- $\big(e^{-x^2/2}\sin 3x\big)' = -x\,e^{-x^2/2}\sin 3x + 3e^{-x^2/2}\cos 3x$.
- $\left(\sqrt{1 + \cos^2 x}\right)' = \dfrac{1}{2\sqrt{1 + \cos^2 x}}\cdot 2\cos x\cdot(-\sin x) = -\dfrac{\sin x\cos x}{\sqrt{1 + \cos^2 x}}$.
</div>

## 6. Ứng dụng

Từ các quy tắc tính đạo hàm, ta giải quyết trực tiếp bài toán động lực học trong vật lý và cơ chế học của mạng nơ-ron.

### Nhóm A – Vật lý: Dao động điều hòa

Một vật dao động theo phương trình $s(t) = 5\sin 2t$ (cm). Áp dụng quy tắc hàm hợp hai lần:
- Vận tốc: $v(t) = s'(t) = 10\cos 2t$ (cm/s).
- Gia tốc: $a(t) = v'(t) = -20\sin 2t = -4s(t)$ (cm/s²).

Gia tốc tỷ lệ với li độ và ngược dấu: đó chính là phương trình đặc trưng của **dao động điều hòa** $s'' = -\omega^2 s$ với tần số góc $\omega = 2\text{ rad/s}$.

### Nhóm B – Học máy: Đạo hàm của Sigmoid và Lan truyền ngược

Trong học máy, hàm kích hoạt logistic sigmoid $\sigma(x) = (1 + e^{-x})^{-1}$ chuyển một giá trị thực bất kỳ về khoảng $(0, 1)$. Dùng quy tắc hàm hợp:

$$\sigma'(x) = \frac{e^{-x}}{(1 + e^{-x})^2} = \frac{1}{1 + e^{-x}}\cdot\frac{e^{-x}}{1 + e^{-x}} = \sigma(x)\big(1 - \sigma(x)\big).$$

Tại $x = 0$: $\sigma(0) = \tfrac{1}{2}$ và $\sigma'(0) = \tfrac{1}{4}$. Một nơ-ron đơn giản $y = \sigma(wx + b)$ có đạo hàm theo trọng số là $\dfrac{\partial y}{\partial w} = \sigma'(wx + b)\cdot x$, đây chính là quy tắc hàm hợp. Một mạng nơ-ron sâu là hàm hợp của hàng chục lớp lồng nhau, và **lan truyền ngược (backpropagation)** chính là việc áp dụng quy tắc hàm hợp có hệ thống từ lớp đầu ra ngược về lớp đầu vào, lưu lại các tích trung gian để tránh tính lặp.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính đạo hàm của $x^3e^x$ và $\dfrac{x^2-1}{x^2+1}$.
2. Tính đạo hàm của $\cos(5x-2)$ và $(1-x^2)^{10}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $(3x^2+x^3)e^x$; $\dfrac{4x}{(x^2+1)^2}$.
2. $-5\sin(5x-2)$; $-20x(1-x^2)^9$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính đạo hàm của $e^{\sin x}\cos x$ và $\ln(x^2+1)$ (dùng $(\ln u)' = \dfrac{u'}{u}$).
4. Tìm điểm trên đồ thị $y = x^3 - 3x$ mà tiếp tuyến nằm ngang.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $e^{\sin x}(\cos^2 x - \sin x)$; $\dfrac{2x}{x^2+1}$.
4. $3x^2 - 3 = 0$, $x = \pm 1$: các điểm $(1, -2)$ và $(-1, 2)$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh quy tắc thương từ quy tắc tích và $(1/g)' = -g'/g^2$.
6. Cho $\tanh x = \dfrac{\sinh x}{\cosh x}$. Chứng minh $(\tanh x)' = 1 - \tanh^2 x$ và giải thích vì sao hàm kích hoạt $\tanh$ "bão hòa" (gradient gần $0$) khi $\lvert x\rvert$ lớn.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $(1/g)'$: hàm hợp của $u \mapsto 1/u$ với $g$. Rồi $\left(f\cdot\tfrac{1}{g}\right)' = \tfrac{f'}{g} - \tfrac{fg'}{g^2} = \dfrac{f'g - fg'}{g^2}$.
6. Dùng quy tắc thương với $(\sinh x)' = \cosh x$, $(\cosh x)' = \sinh x$ và $\cosh^2 x - \sinh^2 x = 1$. Khi $\lvert x\rvert$ lớn, $\tanh x \to \pm 1$ nên đạo hàm $1 - \tanh^2 x \to 0$ (hiện tượng triệt tiêu gradient).
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Để tính đạo hàm của $y = \dfrac{1}{(2x+1)^3}$, ta có thể dùng quy tắc thương hoặc viết thành $(2x+1)^{-3}$ rồi dùng quy tắc hàm hợp. Cách nào ngắn hơn, và vì sao việc nhận ra hàm hợp giúp giảm sai sót?
8. *(Tư duy phản biện)* Một bạn viết $\big(\sin(x^2)\big)' = \cos(2x)$. Chỉ ra chỗ sai trong lập luận này và giải thích sự khác biệt giữa $f'(g(x))$ và $f'(g'(x))$.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Viết thành $(2x+1)^{-3}$ rồi dùng hàm hợp ra ngay $-3(2x+1)^{-4}\cdot 2 = -\dfrac{6}{(2x+1)^4}$, tránh phải khai triển $(2x+1)^3$ và rút gọn mẫu bậc $6$ như quy tắc thương.
8. Bạn ấy đã thay $g'(x)$ vào *bên trong* $f'$ thay vì giữ nguyên $g(x)$ bên trong và *nhân* $g'(x)$ ra ngoài. Đúng phải là $\cos(x^2)\cdot 2x$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu cách **vi phân tự động chế độ xuôi (forward-mode AD)** dùng **số đối ngẫu (dual numbers)** $a + b\varepsilon$ với $\varepsilon^2 = 0$, giúp tính đồng thời $f(a)$ và $f'(a)$ chỉ trong một lần chạy biểu thức (ví dụ $(x + \varepsilon)^2 = x^2 + 2x\varepsilon$).
{: start="9"}

**Mức tổng hợp (phong cách Demidovich).**

7. Tính đạo hàm và rút gọn: $y = \dfrac{\sin x - x\cos x}{\cos x + x\sin x}$.
8. Tính đạo hàm của $y = \ln\left(x + \sqrt{x^2 + a^2}\right)$ ($a \ne 0$).
9. Tính đạo hàm và rút gọn: $y = \ln\left(\tan\dfrac{x}{2}\right)$ với $x \in (0, \pi)$.
10. Tìm các điểm trên đồ thị $y = \dfrac{x - 1}{x + 1}$ mà tiếp tuyến song song với đường thẳng $x - 2y + 5 = 0$.
11. Tính đạo hàm và rút gọn: $y = \arctan(\tanh x)$.
12. Cho $f(x) = (x - 1)(x - 2)\cdots(x - n)$. Tính $f'(1)$ và $f'(n)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Tử đạo hàm ra $x\sin x$, mẫu đạo hàm ra $x\cos x$. Suy ra $y' = \dfrac{x\sin x(\cos x + x\sin x) - x\cos x(\sin x - x\cos x)}{(\cos x + x\sin x)^2} = \dfrac{x^2}{(\cos x + x\sin x)^2}$.
8. $y' = \dfrac{1 + \tfrac{x}{\sqrt{x^2 + a^2}}}{x + \sqrt{x^2 + a^2}} = \dfrac{1}{\sqrt{x^2 + a^2}}$.
9. $y' = \dfrac{1}{\tan(x/2)} \cdot \dfrac{1}{2\cos^2(x/2)} = \dfrac{1}{2\sin(x/2)\cos(x/2)} = \dfrac{1}{\sin x}$.
10. Hệ số góc đường thẳng là $\tfrac{1}{2}$. Giải $\dfrac{2}{(x+1)^2} = \dfrac{1}{2}$ được $x = 1$ hoặc $x = -3$: hai điểm $(1, 0)$ và $(-3, 2)$.
11. $y' = \dfrac{1}{1 + \tanh^2 x} \cdot \dfrac{1}{\cosh^2 x} = \dfrac{1}{\cosh^2 x + \sinh^2 x} = \dfrac{1}{\cosh 2x}$.
12. Dùng quy tắc tích tổng quát: các số hạng chứa $(x-1)$ đều triệt tiêu tại $x = 1$, nên $f'(1) = (1-2)(1-3)\cdots(1-n) = (-1)^{n-1}(n-1)!$. Tương tự $f'(n) = (n-1)!$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bốn quy tắc ghép nối:** $(fg)' = f'g + fg'$, $\left(\dfrac{f}{g}\right)' = \dfrac{f'g - fg'}{g^2}$, và quy tắc hàm hợp $(f\circ g)' = f'(g)\,g'$.
- **Đạo hàm của các hàm cơ bản:** $(\sin x)' = \cos x$ và $(e^x)' = e^x$ đến trực tiếp từ các giới hạn cơ bản $\tfrac{\sin h}{h} \to 1$ và $\tfrac{e^h - 1}{h} \to 1$.
- **Chiến lược bóc lớp:** Đạo hàm hàm phức tạp bằng cách tách từ lớp ngoài vào lớp trong, dùng bảng đạo hàm cho từng lớp rồi nhân lại.
- **Ứng dụng học máy:** $\sigma' = \sigma(1 - \sigma)$; thuật toán lan truyền ngược chính là quy tắc hàm hợp áp dụng có hệ thống.
</div>
