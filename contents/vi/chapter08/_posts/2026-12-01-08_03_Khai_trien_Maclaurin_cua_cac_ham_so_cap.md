---
layout: post
title: "Khai triển Maclaurin của các hàm sơ cấp"
chapter: '08'
order: 3
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Chuỗi Taylor, khi nào chuỗi bằng hàm; khai triển của e^x, sin x, cos x, ln(1+x), (1+x)^α; công thức Euler và các ứng dụng tính toán."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết chuỗi Taylor và Maclaurin của một hàm, đồng thời giải thích khi nào chuỗi hội tụ về đúng hàm gốc;
- nhớ, chứng minh và vận dụng $5$ khai triển Maclaurin cơ bản của $e^x$, $\sin x$, $\cos x$, $\ln(1+x)$, $(1+x)^\alpha$;
- kết hợp các khai triển có sẵn bằng phép thay biến, cộng, trừ, nhân đa thức thay vì tính đạo hàm cấp cao;
- thiết lập công thức Euler $e^{ix} = \cos x + i\sin x$ và áp dụng khai triển vào tính toán thực tế.

</div>

## 1. Bài toán mở đầu: Máy tính bỏ túi tính $\sin(0.2)$ hay $\ln 2$ bằng cách nào?

Khi bạn bấm $\sin(0.2)$ hoặc $\ln 2$ trên máy tính bỏ túi, bộ vi xử lý không có "bộ nhớ tra bảng" chứa vô hạn giá trị của hàm lượng giác hay logarit; phần cứng chỉ biết cộng, trừ, nhân, chia.

Trong bài 08_01 và 08_02, ta đã biết cách dựng đa thức Taylor và xét miền hội tụ của chuỗi lũy thừa. Một câu hỏi tự nhiên nảy sinh:
1. Nếu kéo dài đa thức Taylor đến vô hạn, liệu chuỗi thu được có **luôn bằng** lại đúng hàm $f(x)$ ban đầu không?
2. Ta có nhất thiết phải tính $f^{(n)}(0)$ cho mọi hàm phức tạp như $e^{-x^2}$ hay $e^x \sin x$, hay chỉ cần thuộc một "bộ công cụ gốc" gồm vài hàm sơ cấp rồi lắp ghép lại?

Bài học này cung cấp bộ $5$ khai triển Maclaurin nền tảng mà mọi kỹ sư và nhà khoa học dữ liệu đều dùng thường xuyên.

## 2. Trực giác và định nghĩa: Chuỗi Taylor có luôn bằng $f(x)$?

![Khai triển Maclaurin của e^x]({{ site.baseurl }}/img/chapter08/08_03_maclaurin_exp_cos.svg)
*Các đa thức Maclaurin $T_1, T_2, T_3$ bám sát $e^x$ gần $0$ và hội tụ trên toàn bộ trục số thực.*

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chuỗi Taylor và chuỗi Maclaurin).** Nếu hàm $f$ có đạo hàm mọi cấp tại $a$, **chuỗi Taylor** của $f$ tại $a$ là

$$\sum_{n=0}^\infty \frac{f^{(n)}(a)}{n!}(x-a)^n = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \cdots$$

Khi $a = 0$, chuỗi này được gọi là **chuỗi Maclaurin**.
</div>

Trực giác ban đầu dễ khiến ta lầm tưởng: "Hàm càng trơn, có đạo hàm mọi cấp thì chuỗi Taylor tất nhiên phải bằng hàm đó." **Điều này không tự động đúng!**

Chuỗi Taylor hội tụ về đúng $f(x)$ khi và chỉ khi phần dư $R_n(x) = f(x) - T_n(x) \to 0$ khi $n \to \infty$. Xét phản ví dụ kinh điển của Cauchy:

$$f(x) = \begin{cases} e^{-1/x^2} & \text{nếu } x \ne 0, \\ 0 & \text{nếu } x = 0. \end{cases}$$

Hàm này cực kỳ phẳng tại $x = 0$: mọi đạo hàm tại $0$ đều bằng $0$ ($f^{(n)}(0) = 0$ với mọi $n$). Do đó chuỗi Maclaurin của nó là $0 + 0x + 0x^2 + \cdots \equiv 0$, hội tụ tại mọi $x$ nhưng chỉ bằng $f(x)$ tại duy nhất $x = 0$!

## 3. Bản chất toán học: Khi nào chuỗi bằng hàm & Năm khai triển gốc

Để chắc chắn $R_n(x) \to 0$, ta cần một điều kiện đủ kiểm soát được tốc độ tăng của mọi đạo hàm cấp cao:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Điều kiện đủ để chuỗi Taylor bằng hàm).** Nếu tồn tại hằng số $M$ sao cho $\lvert f^{(n)}(t)\rvert \le M$ với mọi $n \ge 0$ và mọi $t$ thuộc khoảng $I$ chứa $a$, thì chuỗi Taylor của $f$ hội tụ về đúng $f(x)$ với mọi $x \in I$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo Định lý 1 của bài 08_01 (phần dư Lagrange), với mọi $x \in I$:

$$\lvert R_n(x)\rvert \le \frac{M \lvert x-a\rvert^{n+1}}{(n+1)!}.$$

Với mọi số thực $r = \lvert x-a\rvert$, chuỗi $\sum \frac{r^n}{n!}$ hội tụ (tiêu chuẩn tỉ số, bài 07_03), nên số hạng tổng quát $\frac{r^{n+1}}{(n+1)!} \to 0$ khi $n \to \infty$. Do đó $R_n(x) \to 0$, tức chuỗi Taylor hội tụ về $f(x)$.
</div>

Áp dụng định lý này (và phép tích phân chuỗi ở bài 08_04), ta thu được **5 khai triển Maclaurin chuẩn mực**:

<div class="content-box insight-box textbook-block" markdown="1">
**Bảng 5 khai triển Maclaurin cơ bản.**

$$e^x = \sum_{n=0}^\infty \frac{x^n}{n!} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots \qquad (x \in \mathbb{R})$$

$$\sin x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{(2n+1)!} = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots \qquad (x \in \mathbb{R})$$

$$\cos x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n}}{(2n)!} = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots \qquad (x \in \mathbb{R})$$

$$\ln(1+x) = \sum_{n=1}^\infty \frac{(-1)^{n+1} x^n}{n} = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots \qquad (-1 < x \le 1)$$

$$(1+x)^\alpha = \sum_{n=0}^\infty \binom{\alpha}{n} x^n = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2!}x^2 + \cdots \qquad (\lvert x\rvert < 1)$$

với hệ số nhị thức tổng quát $\binom{\alpha}{n} = \dfrac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}$.
</div>

**Tại sao năm khai triển này đúng trên các miền trên?**
- Với $e^x$: trên mọi đoạn $[-r, r]$, mọi đạo hàm đều là $e^t \le e^r$, bị chặn đều nên Định lý 1 cho hội tụ về $e^x$ trên toàn $\mathbb{R}$.
- Với $\sin x$ và $\cos x$: mọi đạo hàm đều là $\pm\sin t$ hoặc $\pm\cos t$, luôn bị chặn bởi $M = 1$ trên toàn $\mathbb{R}$.
- Với $\ln(1+x)$: đạo hàm $f^{(n)}(0) = (-1)^{n+1}(n-1)!$ cho các hệ số; chứng minh hội tụ về đúng $\ln(1+x)$ trên $(-1, 1]$ dễ nhất là tích phân chuỗi hình học (bài 08_04).
- Với $(1+x)^\alpha$: $f^{(n)}(0) = \alpha(\alpha-1)\cdots(\alpha-n+1)$; tỉ số $\frac{\alpha-n}{n+1} \to -1$ nên $R = 1$ (khi $\alpha \notin \mathbb{N}$). Khi $\alpha \in \mathbb{N}$, chuỗi dừng lại ở bậc $\alpha$ và trở thành nhị thức Newton quen thuộc.

{% include interactive-frame.html path="interactives/chapter08/taylor-polynomial.html" title="Đa thức Maclaurin của các hàm sơ cấp" description="Để a = 0, tăng bậc n và so sánh sin x, eˣ với ln(1 + x), arctan x." height="720px" %}

## 4. Công thức Euler: Liên kết giữa hàm mũ và lượng giác

Một trong những phép màu đẹp nhất của toán học xuất hiện khi thay $x$ bằng $ix$ (với $i^2 = -1$) vào chuỗi Maclaurin của $e^x$ rồi tách các số hạng chẵn và lẻ:

$$e^{ix} = \left(1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots\right) + i\left(x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots\right) = \cos x + i\sin x.$$

Với $x = \pi$, ta thu được đồng nhất thức trứ danh $e^{i\pi} + 1 = 0$, kết nối năm hằng số cơ bản $e, i, \pi, 1, 0$. Công thức Euler là phần chính của kỹ thuật điện xoay chiều, xử lý tín hiệu số và chuỗi Fourier (bài 08_05).

## 5. Thí nghiệm số và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Tốc độ hội tụ khi tính $\ln 2$).** Muốn tính $\ln 2 \approx 0.69314718$, ta có hai cách dùng chuỗi Maclaurin:
- **Cách 1 (Trực tiếp):** Thay $x = 1$ vào $\ln(1+x) = 1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots$
- **Cách 2 (Biến đổi đối xứng):** Lấy $\ln(1+x) - \ln(1-x) = \ln\dfrac{1+x}{1-x} = 2\left(x + \dfrac{x^3}{3} + \dfrac{x^5}{5} + \cdots\right)$, rồi chọn $x = \dfrac{1}{3}$ để $\dfrac{1+1/3}{1-1/3} = 2$.

Bảng so sánh giá trị tổng $N$ số hạng đầu tiên:

| Số hạng $N$ | Cách 1: $x=1$ | Sai số Cách 1 | Cách 2: $x=1/3$ | Sai số Cách 2 |
|---|---|---|---|---|
| $1$ | $1.000000$ | $3.07\times 10^{-1}$ | $0.666667$ | $2.65\times 10^{-2}$ |
| $2$ | $0.500000$ | $1.93\times 10^{-1}$ | $0.691358$ | $1.79\times 10^{-3}$ |
| $4$ | $0.583333$ | $1.10\times 10^{-1}$ | $0.693135$ | $1.23\times 10^{-5}$ |
| $10$ | $0.645635$ | $4.75\times 10^{-2}$ | $0.69314718$ | $< 10^{-11}$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Để Cách 1 đạt sai số $< 10^{-5}$ (như $4$ số hạng của Cách 2), cần cộng khoảng bao nhiêu số hạng?
2. Tại sao chỉ bằng một phép đổi biến $\ln\frac{1+x}{1-x}$, tốc độ hội tụ lại tăng vọt từ chậm như rùa lên nhanh như tên lửa?
3. Nếu muốn tính $\ln 3$ bằng Cách 2, ta cần chọn $x$ bằng bao nhiêu?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì chuỗi Cách 1 đan dấu với số hạng $\frac{1}{n}$, sai số cỡ $\frac{1}{N+1}$. Muốn $< 10^{-5}$ cần khoảng **$100{,}000$ số hạng**!
2. Cách 1 đánh giá tại đúng rìa bán kính hội tụ $x = 1$, nơi lũy thừa $1^n = 1$ không hề co lại. Cách 2 chỉ chứa lũy thừa lẻ của $x = \frac{1}{3}$ sâu bên trong khoảng hội tụ, nên mỗi bước cộng thêm một nhân tử $x^2 = \frac{1}{9}$, sai số giảm gần $10$ lần mỗi số hạng!
3. Giải $\frac{1+x}{1-x} = 3 \implies 1 + x = 3 - 3x \implies x = \frac{1}{2}$ (nằm gọn trong $(-1, 1)$).

</details>
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính $\cos 0.2$).** $\cos 0.2 \approx 1 - \tfrac{0.04}{2} + \tfrac{0.0016}{24} = 0.9800667$. Chuỗi đan dấu với số hạng giảm, nên sai số không quá số hạng kế tiếp $\tfrac{0.2^6}{720} = 8.9 \times 10^{-8}$ (bài 07_04). Giá trị thật $0.98006658$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính $\ln 2$ nhanh).** Chuỗi $1 - \tfrac{1}{2} + \tfrac{1}{3} - \cdots$ hội tụ rất chậm: $10$ số hạng chỉ cho $0.6456$. Trừ hai khai triển:

$$\ln\frac{1+x}{1-x} = \ln(1+x) - \ln(1-x) = 2\left(x + \frac{x^3}{3} + \frac{x^5}{5} + \cdots\right).$$

Chọn $x = \tfrac{1}{3}$ để $\tfrac{1+x}{1-x} = 2$: bốn số hạng $2\left(\tfrac{1}{3} + \tfrac{1}{81} + \tfrac{1}{1215} + \tfrac{1}{15309}\right) = 0.693135$, sai số $1.2 \times 10^{-5}$ so với $\ln 2 = 0.693147$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kết hợp khai triển).** Thay biến: $e^{-x^2} = 1 - x^2 + \tfrac{x^4}{2} - \tfrac{x^6}{6} + \cdots$. Nhân hai chuỗi đến bậc $3$:

$$e^x\sin x = \left(1 + x + \tfrac{x^2}{2} + \tfrac{x^3}{6}\right)\left(x - \tfrac{x^3}{6}\right) + o(x^3) = x + x^2 + \tfrac{x^3}{3} + o(x^3).$$

</div>

## Video ngắn

{% include reel.html src="taylor-hugs-sine.mp4" caption="Các đa thức Maclaurin bậc 1, 3, 5, …, 17 lần lượt ôm lấy đồ thị sin, vùng khớp rộng dần; các đa thức tại x = π tiến về sin π = 0, hệ số lấy từ đạo hàm tại 0 chia n!, cận sai số |x|⁵/5! cho P₃, chuỗi cos chỉ có bậc chẵn (và đạo hàm chuỗi sin ra chuỗi cos), và vì sao chuỗi vẫn hội tụ tại x = 10 khi giai thừa thắng 10ⁿ (video không lời, khoảng 3 phút 8 giây)." %}

{% include reel.html src="euler-formula-series.mp4" caption="Công thức Euler bằng chuỗi: các số hạng của e^(ix) xếp thành đường gấp khúc trong mặt phẳng phức, phần thực cho cos, phần ảo cho sin, điểm cuối quay trên đường tròn đơn vị; nhân là cộng góc (ra công thức cộng lượng giác), xoắn ốc e^((a + i)t) và dao động tắt dần, căn bậc n của 1 và e^(iπ) + 1 = 0 (video không lời, khoảng 3 phút 3 giây)." %}

{% include reel.html src="calc-0803-taylor-local-match.mp4" caption="Đa thức Taylor và Maclaurin: khớp dần các đạo hàm tại 0 để biến sin x thành chuỗi lũy thừa lẻ đan dấu, tăng bậc P₁ → P₃ → P₅ → P₇ → P₉ ôm sát sóng sin, tính tay sin(0,5) ≈ 0,47943 khớp 5 chữ số, chuỗi cos x và eˣ, cảnh báo bán kính hội tụ |x| < 1 của 1/(1 − x) và lý do n! thắng xⁿ trên toàn bộ ℝ (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

## 6. Ứng dụng

Nhờ bảng $5$ khai triển cơ bản, ta có thể giải quyết nhanh các bài toán xấp xỉ trong vật lý hiện đại và giải thích cơ chế hoạt động của mạng nơ-ron.

### Nhóm A – Vật lý: Động năng tương đối tính

Theo thuyết tương đối hẹp, động năng của vật khối lượng $m$ chuyển động với vận tốc $v$ là $E_k = mc^2(\gamma - 1)$, với hệ số Lorentz $\gamma = (1 - v^2/c^2)^{-1/2}$. Áp dụng khai triển nhị thức $(1+u)^\alpha$ với $\alpha = -\tfrac{1}{2}$ và $u = -v^2/c^2$:

$$\gamma = 1 + \frac{1}{2}\frac{v^2}{c^2} + \frac{3}{8}\frac{v^4}{c^4} + \cdots \quad\Rightarrow\quad mc^2(\gamma - 1) = \frac{1}{2}mv^2 + \frac{3}{8}m\frac{v^4}{c^2} + \cdots$$

Số hạng đầu tiên chính là động năng cổ điển của Newton! Ở tốc độ thường ngày ($v \ll c$), các số hạng sau nhỏ không đáng kể; khi $v = 0.1c$, giá trị đúng $\gamma - 1 = 0.0050378$, còn hai số hạng đầu đã cho $0.0050375$.

### Nhóm B – Học máy: Hàm kích hoạt gần gốc tọa độ

Trong mạng nơ-ron sâu, hai hàm kích hoạt kinh điển có khai triển Maclaurin quanh $0$ là:

$$\tanh x = x - \frac{x^3}{3} + \cdots, \qquad \sigma(x) = \frac{1}{1+e^{-x}} = \frac{1}{2} + \frac{x}{4} - \frac{x^3}{48} + \cdots$$

Khi $x$ nhỏ, cả hai hàm đều gần như **tuyến tính** (chỉ lệch bởi $O(x^3)$). Điều này giải thích một lỗi khởi tạo trọng số kinh điển: nếu khởi tạo trọng số quá nhỏ, tín hiệu đi qua mọi lớp đều rơi vào vùng tuyến tính của $\tanh$ hoặc $\sigma$, khiến mạng nhiều lớp sụp đổ thành tương đương với một phép biến đổi tuyến tính duy nhất và mất khả năng học đặc trưng phi tuyến!

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá, kèm phần bài tập bổ sung theo phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Viết khai triển Maclaurin của $x\cos x$ và $\dfrac{1}{1+x}$.
2. Viết $4$ số hạng đầu của $\sqrt{1+x}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $x - \tfrac{x^3}{2} + \tfrac{x^5}{24} - \cdots$; $1 - x + x^2 - x^3 + \cdots$ ($\lvert x\rvert < 1$).
2. $1 + \tfrac{x}{2} - \tfrac{x^2}{8} + \tfrac{x^3}{16}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\displaystyle\lim_{x\to 0}\frac{x-\ln(1+x)}{x^2}$ và $\displaystyle\lim_{x\to 0}\frac{\sin x-x\cos x}{x^3}$.
4. Tính $e^{-0.5}$ với sai số dưới $10^{-3}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\tfrac{1}{2}$; $-\tfrac{1}{6} + \tfrac{1}{2} = \tfrac{1}{3}$.
4. Chuỗi đan dấu: $1 - 0.5 + 0.125 - 0.020833 + 0.002604 = 0.60677$, số hạng kế tiếp $0.00026$. Giá trị thật $0.60653$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh mọi đạo hàm của $f(x) = e^{-1/x^2}$ ($f(0) = 0$) tại $0$ bằng $0$.
6. Dùng công thức Euler để suy ra $\cos(a+b)$ và $\sin(a+b)$ từ $e^{i(a+b)} = e^{ia}e^{ib}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Với $x \ne 0$, quy nạp: $f^{(n)}(x) = P_n(1/x)e^{-1/x^2}$ với $P_n$ là đa thức. Với $t = 1/x$, $t^k e^{-t^2} \to 0$. Tại $0$ dùng định nghĩa đạo hàm và cùng giới hạn.
6. Nhân $(\cos a + i\sin a)(\cos b + i\sin b)$ và so sánh phần thực, phần ảo.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Để tìm khai triển Maclaurin đến bậc $4$ của $f(x) = \dfrac{e^x}{1+x}$, nên tính trực tiếp các đạo hàm $f'(0), f''(0), f'''(0), f^{(4)}(0)$ hay nhân hai chuỗi $e^x$ và $\dfrac{1}{1+x}$? Vì sao?
8. *(Tư duy phản biện)* Một bạn thay $x = 2$ vào chuỗi Maclaurin của $\ln(1+x)$ để viết $\ln 3 = 2 - \frac{4}{2} + \frac{8}{3} - \frac{16}{4} + \cdots$. Sai lầm nằm ở đâu, và bạn sẽ sửa thế nào để tính $\ln 3$ bằng chuỗi hội tụ?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Nên **nhân hai chuỗi** $(1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24})(1 - x + x^2 - x^3 + x^4)$, nhanh hơn rất nhiều và ít sai sót hơn so với áp dụng quy tắc thương để lấy đạo hàm đến cấp $4$.
8. Miền hội tụ của $\ln(1+x)$ là $(-1, 1]$, nên tại $x = 2$ chuỗi phân kỳ! Để tính $\ln 3$, có thể viết $\ln 3 = -\ln\frac{1}{3} = -\ln(1 - \frac{2}{3})$ (với $x = -\frac{2}{3} \in (-1, 1]$) hoặc dùng $\ln\frac{1+x}{1-x}$ tại $x = \frac{1}{2}$ như Thí nghiệm 1.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu **hàm giải tích thực (real analytic function)**: tại sao mọi hàm phức khả vi một lần (hàm chỉnh hình) lại tự động có chuỗi Taylor hội tụ về chính nó, trong khi ở biến thực lại tồn tại những hàm khả vi vô hạn lần như $e^{-1/x^2}$ nhưng không bằng chuỗi Taylor của mình?
{: start="9"}

**Bổ sung (phong cách Demidovich).**

10. Tìm khai triển Maclaurin của $\cosh x = \dfrac{e^x + e^{-x}}{2}$ và $\sinh x = \dfrac{e^x - e^{-x}}{2}$, kèm bán kính hội tụ.
11. Khai triển $f(x) = \dfrac{1}{\sqrt{1 - x^2}}$ thành chuỗi Maclaurin đến số hạng $x^6$ bằng chuỗi nhị thức.
12. Khai triển $f(x) = \ln\dfrac{1 + x}{1 - x}$ thành chuỗi Maclaurin và nêu miền hội tụ.
13. Khai triển $f(x) = \dfrac{x}{1 - 3x + 2x^2}$ thành chuỗi lũy thừa quanh $x = 0$ (nêu số hạng tổng quát và $4$ số hạng đầu).
14. Khai triển $f(x) = e^x \cos x$ đến số hạng $x^4$ bằng cách nhân hai chuỗi hoặc dùng công thức Euler.
15. Tính $f^{(10)}(0)$ với $f(x) = x^2 e^{-x^2}$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. $\cosh x = \sum_{k=0}^\infty \frac{x^{2k}}{(2k)!}$, $\sinh x = \sum_{k=0}^\infty \frac{x^{2k+1}}{(2k+1)!}$, đều có $R = \infty$.
11. Dùng $(1+u)^{-1/2} = 1 - \frac{1}{2}u + \frac{3}{8}u^2 - \frac{5}{16}u^3 + \cdots$ với $u = -x^2$: $1 + \frac{1}{2}x^2 + \frac{3}{8}x^4 + \frac{5}{16}x^6 + \cdots$ ($R = 1$).
12. $\ln(1+x) - \ln(1-x) = 2\sum_{k=0}^\infty \frac{x^{2k+1}}{2k+1}$, hội tụ trên $(-1, 1)$.
13. Tách $\frac{x}{(1-x)(1-2x)} = \frac{1}{1-2x} - \frac{1}{1-x} = \sum_{n=1}^\infty (2^n - 1)x^n = x + 3x^2 + 7x^3 + 15x^4 + \cdots$ ($R = \frac{1}{2}$).
14. $e^x \cos x = \operatorname{Re}\big(e^{(1+i)x}\big) = 1 + x - \frac{x^3}{3} - \frac{x^4}{6} + \cdots$
15. $x^2 e^{-x^2} = \sum_{k=0}^\infty \frac{(-1)^k}{k!} x^{2k+2}$. Hệ số của $x^{10}$ ứng với $k = 4$ là $\frac{1}{4!} = \frac{1}{24}$, suy ra $f^{(10)}(0) = \frac{10!}{24} = 151200$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Chuỗi bằng hàm:** Chuỗi Taylor hội tụ về $f(x)$ khi phần dư $R_n(x) \to 0$; điều này được đảm bảo nếu mọi đạo hàm bị chặn đều trên khoảng đang xét.
- **5 khai triển gốc:** $e^x$, $\sin x$, $\cos x$ hội tụ trên $\mathbb{R}$; $\ln(1+x)$ trên $(-1, 1]$; $(1+x)^\alpha$ khi $\lvert x\rvert < 1$.
- **Chiến lược thực hành:** Thay biến, cộng, trừ, nhân các khai triển chuẩn thay vì lấy đạo hàm cấp cao; chọn điểm đánh giá sâu trong khoảng hội tụ để chuỗi hội tụ nhanh.
- **Công thức Euler:** $e^{ix} = \cos x + i\sin x$ hợp nhất hàm mũ và lượng giác.
</div>
