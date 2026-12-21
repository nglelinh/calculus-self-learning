---
layout: post
title: "Định lý cơ bản của giải tích"
chapter: '04'
order: 3
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Hai phần của định lý cơ bản: đạo hàm của hàm diện tích bằng hàm dưới dấu tích phân, và công thức Newton–Leibniz tính tích phân bằng nguyên hàm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích trực giác vì sao đạo hàm của hàm diện tích tích lũy chính là hàm gốc;
- phát biểu và chứng minh hai phần của Định lý cơ bản của giải tích;
- tính tích phân xác định nhanh chóng bằng công thức Newton–Leibniz;
- đạo hàm các hàm tích phân có cận là hàm của $x$: $\dfrac{d}{dx}\int_{u(x)}^{v(x)}f(t)\,dt$;
- nhận diện sai lầm khi hàm không liên tục trên đoạn tích phân.

</div>

## 1. Bài toán mở đầu: Nút thắt của tổng Riemann

Ở bài 04_01, để tính chính xác $\int_0^1 x^2\,dx = \dfrac{1}{3}$, ta phải biết công thức $\sum_{i=1}^n i^2$ rồi lấy giới hạn. Nếu gặp một tích phân đơn giản khác như $\int_0^\pi \sin x\,dx$ hay $\int_0^1 \dfrac{dx}{1+x^2}$, việc lập tổng Riemann và tính giới hạn trực tiếp sẽ vô cùng vất vả, thậm chí bất khả thi bằng tay.

Xét bài toán tương ứng từ vật lý: nếu $v(t)$ là vận tốc và $s(t)$ là vị trí của vật chuyển động thẳng, ta biết $s'(t) = v(t)$. Khi đó, tổng quãng đường tích lũy trên $[a, b]$ vừa là diện tích dưới đồ thị $\int_a^b v(t)\,dt$, vừa đơn giản bằng hiệu vị trí $s(b) - s(a)$.

**Câu hỏi lớn:** Hai khái niệm tưởng như hoàn toàn xa lạ—*độ dốc tiếp tuyến* (đạo hàm) và *diện tích dưới đường cong* (tích phân)—có phải thực chất là **hai phép toán ngược nhau** cho mọi hàm liên tục?

{% include living-textbook.html src="living_textbook_calc_ftc.mp4" caption="Định lý cơ bản của giải tích: tốc độ tăng tức thời của hàm diện tích tích lũy F(x) chính bằng chiều cao f(x) của dải hình chữ nhật mỏng ở biên phải (Living Math Textbook, thuyết minh tiếng Việt)." %}

## 2. Trực giác hình học: Tốc độ lớn lên của hàm diện tích

![Định lý cơ bản của giải tích]({{ site.baseurl }}/img/chapter04/04_03_ftc_area_derivative.svg)
*Độ biến thiên diện tích $\Delta A \approx f(x)\,\Delta x$ giải thích vì sao đạo hàm của hàm tích lũy $A(x)$ chính là $f(x)$.*

Cho $f$ liên tục trên $[a, b]$. Thay vì giữ cố định cận trên $b$, ta biến cận trên thành một biến số $x \in [a, b]$ và định nghĩa **hàm diện tích tích lũy**:

$$F(x) = \int_a^x f(t)\,dt.$$

Khi $x$ tăng thêm một đoạn nhỏ $h$, diện tích $F(x)$ tăng thêm một dải hẹp nằm trên đoạn $[x, x+h]$. Vì $h$ rất nhỏ và $f$ liên tục, dải hẹp này gần như một **hình chữ nhật** có bề rộng $h$ và chiều cao $f(x)$:

$$F(x+h) - F(x) \approx f(x) \cdot h \implies \frac{F(x+h) - F(x)}{h} \approx f(x).$$

Khi $h \to 0$, xấp xỉ trở thành đẳng thức chính xác: **$F'(x) = f(x)$**. Nói cách khác, tốc độ tăng của diện tích tích lũy tại điểm $x$ đúng bằng chiều cao của đồ thị tại điểm đó.

## 3. Khám phá quy luật: Thí nghiệm với hàm diện tích và câu hỏi gợi mở

Xét hàm $f(t) = 2t$ trên $[0, x]$ ($x \ge 0$). Diện tích dưới đường thẳng $y = 2t$ từ $0$ đến $x$ là diện tích tam giác vuông có đáy $x$ và chiều cao $2x$, nên $F(x) = \int_0^x 2t\,dt = \dfrac{1}{2} \cdot x \cdot 2x = x^2$.

| Cận trên $x$ | $0$ | $1$ | $2$ | $3$ | Công thức tổng quát |
|---|---|---|---|---|---|
| Chiều cao $f(x) = 2x$ | $0$ | $2$ | $4$ | $6$ | $2x$ |
| Diện tích $F(x) = \int_0^x 2t\,dt$ | $0$ | $1$ | $4$ | $9$ | $x^2$ |
| Nếu đổi cận dưới: $F_1(x) = \int_1^x 2t\,dt$ | $-1$ | $0$ | $3$ | $8$ | $x^2 - 1$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Đạo hàm $F'(x)$ của hàm diện tích $F(x) = x^2$ liên hệ thế nào với hàm $f(x) = 2x$?
2. Khi đổi cận dưới từ $0$ sang $1$, $F_1(x)$ khác $F(x)$ ở điểm nào, và đạo hàm $F_1'(x)$ có thay đổi không?
3. Nếu ta có sẵn một hàm $G(x) = x^2 + 100$ (cũng có $G'(x) = 2x$), thì hiệu $G(3) - G(1)$ bằng bao nhiêu và so với $F_1(3) = \int_1^3 2t\,dt$ thì sao?

<details markdown="1">
<summary>Gợi ý phân tích khám phá</summary>

1. $F'(x) = (x^2)' = 2x = f(x)$: đạo hàm của hàm diện tích trả lại đúng hàm gốc dưới dấu tích phân.
2. $F_1(x) = x^2 - 1$ chỉ sai khác $F(x)$ một **hằng số** ($-1$). Vì đạo hàm của hằng số bằng $0$ nên $F_1'(x) = 2x = f(x)$ không đổi.
3. $G(3) - G(1) = (9 + 100) - (1 + 100) = 8$, bằng đúng $\int_1^3 2t\,dt = F_1(3)$. Hằng số $+100$ tự động bị triệt tiêu khi lấy hiệu $G(b) - G(a)$.

</details>

## 4. Định nghĩa và Định lý chuẩn xác

Newton và Leibniz đã hệ thống hóa phát hiện trên thành định lý quan trọng nhất của giải tích, gồm hai phần bổ sung cho nhau:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý cơ bản, phần 1).** Nếu $f$ liên tục trên $[a,b]$ thì $F(x)=\int_a^xf(t)\,dt$ khả vi trên $(a,b)$ (đạo hàm một phía tại hai đầu) và

$$F'(x)=f(x).$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý cơ bản, phần 2: công thức Newton–Leibniz).** Nếu $f$ liên tục trên $[a,b]$ và $G$ là một nguyên hàm của $f$, tức $G'=f$ trên $[a,b]$, thì

$$\int_a^bf(x)\,dx=G(b)-G(a)=\Big[G(x)\Big]_a^b .$$

</div>

## 5. Chứng minh và bản chất toán học: Tại sao lại thế?

### Tại sao $F'(x) = f(x)$?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Xét $h>0$ (trường hợp $h<0$ tương tự). Theo tính cộng khoảng,

$$\frac{F(x+h)-F(x)}h=\frac1h\int_x^{x+h}f(t)\,dt .$$

Gọi $m_h$, $M_h$ là giá trị nhỏ nhất và lớn nhất của $f$ trên $[x,x+h]$ (tồn tại theo định lý Weierstrass, bài 01_06). Tính chất chặn cho:

$$m_h\le\dfrac1h\int_x^{x+h}f(t)\,dt\le M_h.$$

Khi $h\to0^+$, do $f$ liên tục tại $x$, cả $m_h$ và $M_h$ đều dần về $f(x)$. Theo nguyên lý kẹp, thương sai phân dần về $f(x)$.
</div>

### Tại sao tổng vô hạn dải hẹp lại rút gọn thành phép trừ $G(b) - G(a)$?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2.** Theo Định lý 1, $F(x)=\int_a^xf(t)\,dt$ cũng thoả $F'=f$. Vậy $(F-G)'=F'-G'=0$ trên $[a,b]$, nên $F-G$ là hằng số $C$ (hệ quả của định lý giá trị trung bình Lagrange, bài 02_05).

Thay $x=a$: $C=F(a)-G(a)=0-G(a)=-G(a)$.

Thay $x=b$: $\int_a^bf(x)\,dx=F(b)=G(b)+C=G(b)-G(a)$.
</div>

**Bản chất toán học:** Thay vì phải cộng vô hạn mảnh nhỏ ở *bên trong* đoạn $[a, b]$, công thức Newton–Leibniz chỉ cần biết giá trị của nguyên hàm $G$ tại **hai đầu biên** $a$ và $b$. Mọi biến thiên trung gian đều đã được tích lũy vào $G$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính tích phân nhanh bằng Newton–Leibniz).** Dùng các nguyên hàm quen thuộc (bài 04_04 sẽ lập bảng đầy đủ):

- $\int_0^1x^2\,dx=\Big[\tfrac{x^3}3\Big]_0^1=\tfrac13$, khớp hoàn toàn với bài 04_01.
- $\int_0^\pi\sin x\,dx=\Big[-\cos x\Big]_0^\pi=1-(-1)=2$.
- $\int_0^1\sqrt x\,dx=\Big[\tfrac23x^{3/2}\Big]_0^1=\tfrac23$.
- $\int_0^1\dfrac{dx}{1+x^2}=\Big[\arctan x\Big]_0^1=\dfrac\pi4$. Kết hợp với bài tập 6 bài 04_01: $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac n{n^2+i^2}=\frac\pi4$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cận là hàm của $x$ — Quy tắc Leibniz).** Tính $\dfrac{d}{dx}\displaystyle\int_0^{x^2}\sin(t^2)\,dt$.

Đặt $F(u)=\int_0^u\sin(t^2)\,dt$, khi đó biểu thức cần tính là $F(x^2)$. Dù $\sin(t^2)$ không có nguyên hàm sơ cấp, ta vẫn biết $F'(u) = \sin(u^2)$ theo Định lý 1. Áp dụng quy tắc chuỗi:

$$\dfrac{d}{dx}F(x^2)=F'(x^2)\cdot2x=2x\sin(x^4).$$

Tổng quát, với $f$ liên tục và $u,v$ khả vi:

$$\frac{d}{dx}\int_{u(x)}^{v(x)}f(t)\,dt=f\bigl(v(x)\bigr)v'(x)-f\bigl(u(x)\bigr)u'(x).$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Ví dụ 3 (Không liên tục thì không được dùng Newton–Leibniz).** Tính "ngây thơ":

$$\int_{-1}^1\dfrac{dx}{x^2}=\Big[-\dfrac1x\Big]_{-1}^1=-1-1=-2.$$

Kết quả âm cho một hàm luôn dương là **vô lý**. Lý do: $\dfrac{1}{x^2}$ không bị chặn gần $x = 0$, không khả tích Riemann trên $[-1,1]$, và Định lý 2 đòi hỏi $f$ phải **liên tục trên cả đoạn**. Đây là tích phân suy rộng phân kỳ (bài 05_05).
</div>

## Video ngắn

{% include reel.html src="fundamental-theorem.mp4" caption="Định lý cơ bản của giải tích: đồ thị vận tốc, diện tích tích luỹ được vẽ thành đồ thị quãng đường, độ dốc của đồ thị này bằng chiều cao đồ thị vận tốc; độ dời và quãng đường thật ∫|v|, tính ∫₀² x² dx bằng nguyên hàm thay cho tổng Riemann, hằng số C và giá trị trung bình của hàm (video không lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0403-ftc-area-rate.mp4" caption="Định lý cơ bản của giải tích: biến ranh giới phải x trượt dọc trục hoành để dựng hàm diện tích A(x), cắt dải hẹp rộng h và so sánh trực tiếp ΔA/h với f(x) khi h → 0 (suy ra A'(x) = f(x)), mối liên hệ vận tốc–quãng đường, dẫn ra công thức ∫ₐᵇ f(x) dx = F(b) − F(a) và kiểm chứng nhanh ∫₀² x² dx = 8/3 (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

## 6. Ứng dụng

Định lý cơ bản liên kết chặt chẽ bài toán "tìm tổng tích lũy" và bài toán "tìm tốc độ thay đổi":

### Nhóm A – Vật lý & Kinh tế (Từ tốc độ biên về tổng tích lũy)

- **Vật lý (Rơi tự do):** Vận tốc rơi tự do $v(t)=9.8t$ (m/s). Quãng đường rơi trong $3$ giây đầu:
  $$\int_0^39.8t\,dt=\Big[4.9t^2\Big]_0^3=44.1\text{ m}.$$
- **Kinh tế (Chi phí biên):** Với chi phí biên $C'(q)=50-0.2q$, chi phí tăng thêm khi sản xuất từ $0$ lên $100$ sản phẩm là:
  $$C(100)-C(0)=\int_0^{100}(50-0.2q)\,dq=\Big[50q-0.1q^2\Big]_0^{100}=4000\text{ nghìn đồng},$$
  khớp chính xác với kết quả tổng giữa ở bài 04_01.

### Nhóm B – Học máy & Xác suất (Hàm phân phối tích lũy)

Nếu biến ngẫu nhiên liên tục $X$ có hàm mật độ $p(t)$, thì **hàm phân phối tích lũy (CDF)** $F(x)=P(X\le x)=\int_{-\infty}^xp(t)\,dt$ có đạo hàm $F'(x)=p(x)$ (theo Định lý 1).

Ví dụ: phân phối mũ (mô hình thời gian chờ) có $p(t)=\lambda e^{-\lambda t}$ với $t\ge0$, nên xác suất sự kiện xảy ra trong khoảng $[0, x]$ là:

$$P(X\le x)=\int_0^x\lambda e^{-\lambda t}\,dt=\Big[-e^{-\lambda t}\Big]_0^x=1-e^{-\lambda x}.$$

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int_1^4\left(2x-\dfrac1{\sqrt x}\right)dx$ và $\int_0^{\pi/2}\cos x\,dx$.
2. Tính $\dfrac{d}{dx}\displaystyle\int_1^x\sqrt{1+t^3}\,dt$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\Big[x^2-2\sqrt x\Big]_1^4=(16-4)-(1-2)=13$; $\Big[\sin x\Big]_0^{\pi/2}=1$.
2. $\sqrt{1+x^3}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\dfrac{d}{dx}\displaystyle\int_x^{x^3}e^{t^2}\,dt$.
4. Tìm hàm liên tục $f$ thoả $\int_0^xf(t)\,dt=x^2+\sin x$ với mọi $x$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $3x^2e^{x^6}-e^{x^2}$.
4. Đạo hàm hai vế: $f(x)=2x+\cos x$. (Kiểm tra tại $x=0$: hai vế đều bằng $0$.)
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính $\displaystyle\lim_{x\to0}\frac1x\int_0^x\cos(t^2)\,dt$.
6. Tính $\displaystyle\lim_{x\to0}\frac{\int_0^x\sin(t^2)\,dt}{x^3}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đây là thương sai phân của $F(x)=\int_0^x\cos(t^2)\,dt$ tại $0$, nên giới hạn là $F'(0)=\cos0=1$.
6. Dạng $0/0$; dùng quy tắc L'Hôpital và Định lý 1: $\displaystyle\lim_{x\to 0}\frac{\sin(x^2)}{3x^2}=\frac13$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một sinh viên áp dụng công thức Newton–Leibniz để tính $\int_{-2}^2 \dfrac{dx}{x} = \big[\ln\lvert x\rvert\big]_{-2}^2 = \ln 2 - \ln 2 = 0$, và lập luận rằng kết quả này đúng vì $\dfrac{1}{x}$ là hàm lẻ trên $[-2, 2]$. Lập luận này có hợp lệ theo Định lý cơ bản không? Chỉ ra lỗi sai.
8. *(Tư duy kết nối)* Hàm $e^{-t^2}$ không có nguyên hàm dưới dạng công thức sơ cấp, vậy tại sao Định lý cơ bản phần 1 vẫn khẳng định hàm $F(x) = \int_0^x e^{-t^2}\,dt$ là một nguyên hàm hợp lệ của $e^{-x^2}$?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. **Không hợp lệ.** Hàm $f(x) = \dfrac{1}{x}$ không bị chặn và không liên tục tại $x = 0 \in [-2, 2]$, nên tích phân Riemann không tồn tại và Định lý 2 không áp dụng được. (Đây là tích phân suy rộng phân kỳ, không bằng $0$.)
8. Vì $e^{-t^2}$ liên tục trên $\mathbb{R}$, Định lý 1 đảm bảo tích phân $F(x) = \int_0^x e^{-t^2}\,dt$ tồn tại và có $F'(x) = e^{-x^2}$ tại mọi $x$. Tức là nguyên hàm **luôn tồn tại** về mặt giải tích, chỉ là ta không viết được nó bằng tổ hợp hữu hạn các hàm sơ cấp (bài 04_04).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* **Định lý giá trị trung bình cho tích phân** phát biểu: nếu $f$ liên tục trên $[a, b]$, thì tồn tại $c \in (a, b)$ sao cho $\int_a^b f(x)\,dx = f(c)(b - a)$. Hãy chứng minh định lý này chỉ trong $2$ dòng bằng cách áp dụng **định lý Lagrange** (bài 02_05) cho hàm diện tích $F(x) = \int_a^x f(t)\,dt$.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Theo Định lý 1, $F(x) = \int_a^x f(t)\,dt$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$ với $F'(x) = f(x)$. Áp dụng định lý Lagrange cho $F$ trên $[a, b]$: tồn tại $c \in (a, b)$ sao cho $F(b) - F(a) = F'(c)(b - a)$, tức là $\int_a^b f(t)\,dt = f(c)(b - a)$.
{: start="9"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

10. Tính $\dfrac{d}{dx}\displaystyle\int_{\sin x}^{\cos x} \frac{dt}{1+t^4}$.
11. Tìm các điểm cực trị địa phương của hàm $F(x)=\displaystyle\int_0^x (t^2-3t+2)e^{-t}\,dt$.
12. Tính $\displaystyle\lim_{x\to 0} \frac{\int_0^x t\sin(t^2)\,dt}{x^4}$.
13. Tìm hàm khả vi $f(x)$ thoả mãn $f(x) = 2 + \displaystyle\int_0^x \frac{f(t)}{1+t^2}\,dt$ với mọi $x\in\mathbb{R}$.
14. Tính $\displaystyle\int_{-1}^2 \lvert x^2-1\rvert\,dx$.
15. Cho $f$ liên tục trên $\mathbb{R}$ và $g(x)=\displaystyle\int_0^x f(t)(x-t)\,dt$. Chứng minh $g'(x)=\displaystyle\int_0^x f(t)\,dt$ và $g''(x)=f(x)$.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

10. Áp dụng quy tắc Leibniz: $-\dfrac{\sin x}{1+\cos^4 x} - \dfrac{\cos x}{1+\sin^4 x}$.
11. $F'(x)=(x-1)(x-2)e^{-x}$. Đạo hàm đổi dấu từ $+$ sang $-$ tại $x=1$ (cực đại địa phương) và từ $-$ sang $+$ tại $x=2$ (cực tiểu địa phương).
12. Áp dụng quy tắc L'Hôpital (dạng $0/0$): $\lim_{x\to 0}\dfrac{x\sin(x^2)}{4x^3}=\lim_{x\to 0}\dfrac{\sin(x^2)}{4x^2}=\dfrac{1}{4}$.
13. Ta có $f(0)=2$ và $f'(x)=\dfrac{f(x)}{1+x^2}$. Do đó $\dfrac{d}{dx}\big(f(x)e^{-\arctan x}\big)=0$, suy ra $f(x)=2e^{\arctan x}$.
14. Tách đoạn tại $x=1$: $\int_{-1}^1(1-x^2)\,dx + \int_1^2(x^2-1)\,dx = \dfrac{4}{3}+\dfrac{4}{3}=\dfrac{8}{3}$.
15. Viết $g(x)=x\int_0^x f(t)\,dt - \int_0^x tf(t)\,dt$. Đạo hàm cho $g'(x)=\int_0^x f(t)\,dt + xf(x) - xf(x) = \int_0^x f(t)\,dt$, suy ra $g''(x)=f(x)$.
{: start="10"}

</details>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phần 1 (Tồn tại nguyên hàm):** Với $f$ liên tục, $\dfrac{d}{dx}\int_a^x f(t)\,dt = f(x)$. Tích phân với cận trên thay đổi chính là một nguyên hàm của $f$.
- **Phần 2 (Newton–Leibniz):** Nếu $f$ liên tục trên $[a, b]$ và $G' = f$, thì $\int_a^b f(x)\,dx = G(b) - G(a)$: biến bài toán tính giới hạn tổng thành một phép trừ tại hai đầu biên.
- **Đạo hàm tích phân có cận biến thiên:** $\dfrac{d}{dx}\int_{u(x)}^{v(x)}f(t)\,dt = f\bigl(v(x)\bigr)v'(x) - f\bigl(u(x)\bigr)u'(x)$.
- **Điều kiện an toàn:** Newton–Leibniz đòi hỏi $f$ phải liên tục trên toàn đoạn $[a, b]$; bỏ qua điểm gián đoạn vô cực sẽ cho kết quả sai hoàn toàn.
</div>
