---
layout: post
title: "Hội tụ đều và chuỗi Fourier (giới thiệu)"
chapter: '08'
order: 5
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Hội tụ từng điểm và hội tụ đều của dãy hàm; tiêu chuẩn Weierstrass; giới hạn đều giữ tính liên tục và tích phân; chuỗi Fourier của sóng vuông và hiện tượng Gibbs."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phân biệt rõ hội tụ từng điểm và hội tụ đều của dãy hàm, chuỗi hàm;
- dùng tiêu chuẩn Weierstrass (tiêu chuẩn M) để chứng minh chuỗi hàm hội tụ đều;
- giải thích vì sao hội tụ đều bảo toàn tính liên tục và cho phép đổi chỗ giới hạn với tích phân;
- tính hệ số Fourier của các hàm tuần hoàn cơ bản (như sóng vuông) và giải thích hiện tượng Gibbs.

</div>

## 1. Bài toán mở đầu: Khi giới hạn và tích phân "phản bội" nhau

Ở bài 08_04, ta đã mạnh dạn đổi chỗ dấu tích phân $\int$ và tổng vô hạn $\sum$ để tính $\ln(1+x)$ và $\int e^{-x^2}\,dx$. Nhưng phép đổi chỗ giới hạn không phải lúc nào cũng an toàn!

Hãy xem một thí nghiệm gây bất ngờ với dãy hàm liên tục $f_n(x) = n x e^{-n x^2}$ trên đoạn $[0, 1]$:
- Với mọi $x \in [0, 1]$ cố định: tại $x = 0$ ta có $f_n(0) = 0$; tại $x > 0$, hàm mũ $e^{-nx^2}$ thắng $n$, nên $\lim_{n\to\infty} f_n(x) = 0$. Vậy dãy $f_n$ hội tụ tại mọi điểm về hàm hằng $f(x) \equiv 0$, có tích phân $\int_0^1 f(x)\,dx = 0$.
- Thế nhưng, tích phân của từng hàm $f_n$ lại là:

$$\int_0^1 n x e^{-n x^2}\,dx = \left[-\frac{1}{2}e^{-nx^2}\right]_0^1 = \frac{1 - e^{-n}}{2} \xrightarrow{n\to\infty} \frac{1}{2} \ne 0!$$

Tại sao $\lim \int f_n \ne \int \lim f_n$? Bởi vì đỉnh của $f_n$ cao tới $\sqrt{n/2}\,e^{-1/2} \to \infty$ và ngày càng nhọn, dồn hết diện tích $\frac{1}{2}$ vào một cái gai cực hẹp sát $x = 0$!

**Câu hỏi:**
1. Điều kiện nào ngăn chặn những "cái gai" chạy trốn như vậy, để giới hạn của hàm liên tục vẫn liên tục và tích phân được bảo toàn?
2. Nếu một hàm không còn là hàm giải tích êm đẹp nữa mà là một **tín hiệu tuần hoàn bị nhảy bậc** (như sóng vuông trong mạch điện tử), ta có thể biểu diễn nó bằng chuỗi các sóng $\sin, \cos$ không, và điều gì xảy ra ngay tại điểm nhảy?

## 2. Trực giác hình học: "Cái ống" bề rộng $2\varepsilon$

![Chuỗi Fourier của sóng vuông và hiện tượng Gibbs]({{ site.baseurl }}/img/chapter08/08_05_fourier_gibbs.svg)
*Tổng riêng Fourier xấp xỉ sóng vuông xuất hiện vọt lố $\approx 9\%$ (hiện tượng Gibbs) ngay sát điểm nhảy gián đoạn.*

Để phân biệt hai kiểu hội tụ của dãy hàm $f_n$ trên tập $I$, hãy hình dung đồ thị của hàm giới hạn $f$:
- **Hội tụ từng điểm:** Bạn đứng tại từng hoành độ $x$ riêng lẻ và đợi $f_n(x)$ tiến sát $f(x)$. Nhưng ở chỗ này $f_n$ đã sát, ở chỗ khác $f_n$ vẫn có thể vọt lên thành cái gai khổng lồ miễn là gai đó chạy đi chỗ khác khi $n$ tăng.
- **Hội tụ đều:** Bạn vẽ một **"cái ống"** bề rộng $2\varepsilon$ bao quanh toàn bộ đồ thị $y = f(x)$ (từ $f(x)-\varepsilon$ đến $f(x)+\varepsilon$). Kể từ một chỉ số $N$ nào đó trở đi, **toàn bộ đồ thị của $f_n$ cùng một lúc** phải chui gọn vào bên trong cái ống đó trên khắp tập $I$!

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hội tụ từng điểm và hội tụ đều).** Cho dãy hàm $\{f_n\}$ xác định trên tập $I$:
- $\{f_n\}$ **hội tụ từng điểm** về $f$ trên $I$ nếu với mỗi $x \in I$ cố định, $\lim_{n\to\infty} f_n(x) = f(x)$.
- $\{f_n\}$ **hội tụ đều** về $f$ trên $I$ nếu

$$\sup_{x \in I}\lvert f_n(x) - f(x)\rvert \xrightarrow{n\to\infty} 0,$$

tức là với mọi $\varepsilon > 0$, tồn tại $N$ (*không phụ thuộc $x$*) sao cho $\lvert f_n(x) - f(x)\rvert < \varepsilon$ với mọi $n \ge N$ và mọi $x \in I$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mất tính liên tục khi không hội tụ đều).** Xét $f_n(x) = x^n$ trên $[0, 1]$. Dãy hội tụ từng điểm về $f(x) = 0$ khi $x < 1$ và $f(1) = 1$. Dù mọi $f_n$ đều liên tục, hàm giới hạn $f$ bị đứt gãy tại $x = 1$. Nguyên nhân: trên $[0, 1)$, $\sup_{x\in[0,1)} \lvert x^n - 0\rvert = 1 \not\to 0$, nên không hội tụ đều. Ngược lại, trên đoạn thu hẹp $[0, 0.9]$, $\sup = 0.9^n \to 0$ nên $f_n \to 0$ đều.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tích phân không đổi chỗ được).** Với $f_n(x) = nxe^{-nx^2}$ trên $[0, 1]$ ở mục 1, $\sup_{[0,1]} \lvert f_n(x)\rvert = \sqrt{n/2}\,e^{-1/2} \to \infty$, nên sự hội tụ không đều và $\int_0^1 f_n\,dx \to \frac{1}{2} \ne 0$.
</div>

### Video ngắn: Hội tụ đều và chuỗi Fourier

{% include reel.html src="calc-0805-uniform-conv-fourier.mp4" caption="Phân biệt hội tụ điểm và hội tụ đều qua ống 2ε, tiêu chuẩn Weierstrass M-test, phân tích sóng vuông thành chuỗi Fourier và hiện tượng Gibbs tại điểm gián đoạn (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0805-gibbs-weierstrass-audit.mp4" caption="Chuyên sâu: Bẫy hội tụ từng điểm với xⁿ, chuẩn sup-norm của hội tụ đều, tiêu chuẩn Weierstrass M-test, điều kiện đổi giới hạn với đạo hàm và hiện tượng Gibbs ~8.95% ở sóng vuông (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Bản chất toán học: Các định lý bảo toàn và Tiêu chuẩn Weierstrass

Khi đồ thị $f_n$ đã nằm gọn trong "cái ống" bề rộng $2\varepsilon$ quanh $f$, mọi hiện tượng gai nhọn hay đứt gãy bị triệt tiêu hoàn toàn:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Bảo toàn liên tục và tích phân).** Nếu $f_n \to f$ đều trên $[a, b]$ và mọi $f_n$ đều liên tục, thì:
1. $f$ cũng liên tục trên $[a, b]$;
2. $\displaystyle\lim_{n\to\infty} \int_a^b f_n(x)\,dx = \int_a^b f(x)\,dx$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** *1. Liên tục (chiến lược $\varepsilon/3$):* Cho $\varepsilon > 0$. Nhờ hội tụ đều, chọn được $n$ cố định sao cho $\sup_{[a,b]}\lvert f_n - f\rvert < \tfrac{\varepsilon}{3}$. Vì $f_n$ liên tục tại $x_0$, có $\delta > 0$ để $\lvert f_n(x) - f_n(x_0)\rvert < \tfrac{\varepsilon}{3}$ khi $\lvert x - x_0\rvert < \delta$. Khi đó:

$$\lvert f(x) - f(x_0)\rvert \le \lvert f(x) - f_n(x)\rvert + \lvert f_n(x) - f_n(x_0)\rvert + \lvert f_n(x_0) - f(x_0)\rvert < \frac{\varepsilon}{3} + \frac{\varepsilon}{3} + \frac{\varepsilon}{3} = \varepsilon.$$

*2. Tích phân:* $\displaystyle\left\lvert \int_a^b f_n(x)\,dx - \int_a^b f(x)\,dx\right\rvert \le \int_a^b \lvert f_n(x) - f(x)\rvert\,dx \le (b-a)\sup_{x\in[a,b]}\lvert f_n(x) - f(x)\rvert \to 0$.
</div>

Để kiểm tra hội tụ đều cho một chuỗi hàm $\sum u_n(x)$ mà không cần biết trước tổng $f(x)$, Weierstrass đưa ra tiêu chuẩn thực hành cực mạnh: chặn từng số hạng bởi một chuỗi số hội tụ!

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tiêu chuẩn M của Weierstrass).** Nếu $\lvert u_n(x)\rvert \le M_n$ với mọi $x \in I$ và chuỗi hằng số $\sum_{n=1}^\infty M_n$ hội tụ, thì chuỗi hàm $\sum_{n=1}^\infty u_n(x)$ hội tụ đều (và tuyệt đối) trên $I$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tại mỗi $x \in I$, chuỗi hội tụ tuyệt đối theo tiêu chuẩn so sánh. Phần dư của chuỗi thỏa mãn:

$$\left\lvert \sum_{n > N} u_n(x)\right\rvert \le \sum_{n > N} M_n,$$

mà vế phải là một dãy số không phụ thuộc vào $x$ và tiến về $0$ khi $N \to \infty$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả cho chuỗi lũy thừa.** Nếu $\sum c_n x^n$ có bán kính hội tụ $R > 0$ và $0 < r < R$, thì trên đoạn $[-r, r]$ ta có $\lvert c_n x^n\rvert \le \lvert c_n\rvert r^n = M_n$ và $\sum M_n$ hội tụ (bài 08_02). Do đó, **chuỗi lũy thừa hội tụ đều trên mọi đoạn con $[-r, r]$ nằm bên trong khoảng hội tụ**. Đây chính là cơ sở chặt chẽ giúp mọi phép tích phân và đạo hàm từng số hạng ở bài 08_04 hoàn toàn hợp lệ!
</div>

## 4. Chuỗi Fourier: Biểu diễn hàm tuần hoàn bằng sóng $\sin$ và $\cos$

Không phải hàm nào cũng khai triển được thành chuỗi lũy thừa (ví dụ hàm tuần hoàn có góc nhọn hoặc nhảy bậc). Joseph Fourier phát hiện một ý tưởng cách mạng: **mọi hàm tuần hoàn chu kỳ $2\pi$ đều có thể phân tích thành tổng các sóng điều hòa $\cos nx$ và $\sin nx$**:

$$f(x) = \frac{a_0}{2} + \sum_{n=1}^\infty \big(a_n \cos nx + b_n \sin nx\big),$$

với các hệ số được tính bằng tích phân:

$$a_n = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\cos nx\,dx, \qquad b_n = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\sin nx\,dx.$$

**Tại sao công thức hệ số lại có dạng này?** Bí mật nằm ở **tính trực giao** của hệ hàm lượng giác trên $[-\pi, \pi]$:

$$\int_{-\pi}^{\pi} \sin mx \sin nx\,dx = \begin{cases} 0 & m \ne n, \\ \pi & m = n \ge 1, \end{cases} \qquad \int_{-\pi}^{\pi} \sin mx \cos nx\,dx = 0.$$

Khi nhân hai vế khai triển của $f(x)$ với $\sin nx$ rồi lấy tích phân trên $[-\pi, \pi]$, mọi số hạng khác $n$ đều triệt tiêu về $0$, chỉ còn lại duy nhất $\pi b_n$!

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chuỗi Fourier của sóng vuông).** Xét sóng vuông tuần hoàn chu kỳ $2\pi$: $f(x) = -1$ trên $(-\pi, 0)$ và $f(x) = 1$ trên $(0, \pi)$. Vì $f$ là hàm lẻ nên $a_n = 0$ với mọi $n \ge 0$, còn:

$$b_n = \frac{2}{\pi}\int_0^\pi \sin nx\,dx = \frac{2}{n\pi}(1 - \cos n\pi) = \begin{cases} \dfrac{4}{n\pi} & n \text{ lẻ}, \\ 0 & n \text{ chẵn}. \end{cases}$$

Vậy ta thu được chuỗi Fourier của sóng vuông:

$$f(x) = \frac{4}{\pi}\left(\sin x + \frac{\sin 3x}{3} + \frac{\sin 5x}{5} + \cdots\right).$$

Thay $x = \tfrac{\pi}{2}$ vào công thức trên: $1 = \tfrac{4}{\pi}\left(1 - \tfrac{1}{3} + \tfrac{1}{5} - \cdots\right)$, ta lại gặp chuỗi Leibniz $\tfrac{\pi}{4}$ từ bài 08_04!
</div>

## 5. Thí nghiệm số và khám phá: Hiện tượng Gibbs

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét tổng riêng Fourier $S_K(x) = \dfrac{4}{\pi}\displaystyle\sum_{k=0}^{K-1} \frac{\sin\big((2k+1)x\big)}{2k+1}$ của sóng vuông trên $(0, \pi)$ với $K$ số hạng lẻ. Bảng dưới đây ghi lại giá trị cực đại của $S_K(x)$ (xảy ra sát điểm nhảy $x = 0$) và sai số tại điểm giữa $x = \pi/2$:

| Số hài lẻ $K$ | Vị trí đỉnh đầu tiên $x_{\max}$ | Giá trị cực đại $S_K(x_{\max})$ | Độ vọt quá $1$ | Giá trị tại $x = \pi/2$ |
|---|---|---|---|---|
| $5$ | $0.314$ | $1.1856$ | $+18.6\%$ | $1.0635$ |
| $20$ | $0.079$ | $1.1795$ | $+17.95\%$ | $0.9841$ |
| $50$ | $0.031$ | $1.1790$ | $+17.90\%$ | $1.0064$ |
| $200$ | $0.008$ | $1.1790$ | $+17.90\%$ | $0.9984$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau từ bảng trên:
1. Tại sao chuỗi Fourier của sóng vuông **không thể** hội tụ đều trên $[-\pi, \pi]$?
2. Khi tăng $K$ từ $50$ lên $200$, độ vọt quá $1.1790$ (tương đương gần $9\%$ của bước nhảy tổng $2$) có biến mất không? Cái gì thay đổi khi $K$ tăng?
3. Với **sóng tam giác** (hàm liên tục, gấp khúc nhưng không nhảy bậc), hệ số Fourier giảm cỡ $\frac{1}{n^2}$ thay vì $\frac{1}{n}$. Khi đó chuỗi Fourier có hội tụ đều không, và hiện tượng vọt lố có còn xuất hiện không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Mỗi tổng riêng $S_K(x)$ là tổng hữu hạn các hàm $\sin$ nên liên tục. Nếu $S_K$ hội tụ đều trên một khoảng chứa điểm nhảy $x = 0$, theo Định lý 1 hàm giới hạn phải liên tục—mâu thuẫn với bước nhảy của sóng vuông!
2. Độ cao của đỉnh vọt **không hề biến mất**, luôn tiến về hằng số Gibbs $\approx 1.1790$ (tức vọt khoảng $8.95\%$ bước nhảy $2$). Khi $K$ tăng, vị trí đỉnh $x_{\max} \approx \frac{\pi}{2K}$ chỉ bị ép dồn sát lại gần $0$ (nhọn và hẹp dần).
3. Với sóng tam giác (như bài 12 phần Demidovich cho $\lvert x\rvert$), hệ số $O(1/n^2)$ giúp chuỗi hội tụ đều theo tiêu chuẩn Weierstrass ($\sum \frac{1}{n^2} < \infty$). Khi đã hội tụ đều, không còn hiện tượng Gibbs nữa!

</details>
</div>

{% include interactive-frame.html path="interactives/chapter08/fourier-partial-sums.html" title="Tổng riêng Fourier và hiện tượng Gibbs" description="Tăng số hài; so sóng vuông (hội tụ không đều) với sóng tam giác (hội tụ đều)." height="720px" %}

## 6. Ứng dụng

Từ kỹ thuật âm thanh cổ điển đến kiến trúc AI hiện đại, ý tưởng phân rã tín hiệu thành các tần số $\sin, \cos$ xuất hiện ở khắp nơi.

### Nhóm A – Âm thanh và xử lý tín hiệu

Một nốt nhạc phát ra từ nhạc cụ là tổng của tần số cơ bản $f$ và các họa âm $2f, 3f, \dots$; chính các hệ số Fourier $(a_n, b_n)$ quyết định **âm sắc** phân biệt tiếng đàn piano với tiếng sáo hay kèn clarinet. Sóng vuông chỉ chứa các họa âm lẻ với biên độ suy giảm chậm $\tfrac{1}{n}$, tạo nên âm thanh "rè" đặc trưng của nhạc cụ điện tử 8-bit và kèn clarinet. Một **bộ lọc thông thấp (low-pass filter)** thực chất chỉ là cắt bỏ các số hạng $n$ lớn trong chuỗi Fourier.

### Nhóm B – Học máy: Mã hóa vị trí (Positional Encoding) trong Transformer

Mô hình ngôn ngữ lớn (Transformer) xử lý các từ song song nên tự thân không biết thứ tự từ trong câu. Để dạy mô hình khái niệm vị trí, kiến trúc Transformer gốc mã hóa vị trí $p$ của mỗi từ thành một vector gồm các cặp sóng ở nhiều thang tần số $\omega_k$ khác nhau:

$$\big(\sin(\omega_k p),\, \cos(\omega_k p)\big)_k.$$

Tương tự như chuỗi Fourier, các tần số thấp nắm bắt vị trí thô ở đầu/cuối đoạn văn, còn các tần số cao phân biệt vị trí chi tiết giữa các từ đứng cạnh nhau.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá, kèm phần bài tập bổ sung theo phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Dãy $f_n(x) = \tfrac{x}{n}$ có hội tụ đều trên $[0, 1]$ không? Trên $\mathbb{R}$?
2. Chứng minh $\sum \dfrac{\sin nx}{n^2}$ hội tụ đều trên $\mathbb{R}$ và tổng là hàm liên tục.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Trên $[0, 1]$: $\sup = \tfrac{1}{n} \to 0$, đều. Trên $\mathbb{R}$: $\sup = \infty$, không đều (dù hội tụ từng điểm về $0$).
2. Tiêu chuẩn Weierstrass với $M_n = \tfrac{1}{n^2}$; Định lý 1.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm chuỗi Fourier của $f(x) = x$ trên $(-\pi, \pi)$.
4. Dùng kết quả câu 3 tại $x = \tfrac{\pi}{2}$ để kiểm tra lại chuỗi Leibniz.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $f$ lẻ, $b_n = \tfrac{2}{\pi}\int_0^\pi x\sin nx\,dx = \tfrac{2(-1)^{n+1}}{n}$. Vậy $x = 2\left(\sin x - \tfrac{\sin 2x}{2} + \tfrac{\sin 3x}{3} - \cdots\right)$.
4. $\sin\tfrac{n\pi}{2}$ bằng $1, 0, -1, 0, \dots$: $\tfrac{\pi}{2} = 2\left(1 - \tfrac{1}{3} + \tfrac{1}{5} - \cdots\right)$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Đẳng thức Parseval cho $\tfrac{1}{\pi}\int_{-\pi}^{\pi} f^2 = \tfrac{a_0^2}{2} + \sum (a_n^2 + b_n^2)$. Áp dụng cho sóng vuông để tính $\sum \tfrac{1}{(2k+1)^2}$, rồi suy ra $\sum \tfrac{1}{n^2} = \tfrac{\pi^2}{6}$.
6. Chứng minh $\int_{-\pi}^{\pi}\sin mx\sin nx\,dx = 0$ khi $m \ne n$ là số nguyên dương.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Vế trái bằng $2$. Vế phải $\tfrac{16}{\pi^2}\sum \tfrac{1}{(2k+1)^2}$, nên $\sum \tfrac{1}{(2k+1)^2} = \tfrac{\pi^2}{8}$. Với $S = \sum \tfrac{1}{n^2}$: $S = \tfrac{\pi^2}{8} + \tfrac{S}{4}$, nên $S = \tfrac{\pi^2}{6}$.
6. $\sin mx\sin nx = \tfrac{1}{2}\big(\cos(m-n)x - \cos(m+n)x\big)$, và $\int_{-\pi}^{\pi}\cos kx\,dx = 0$ khi $k \ne 0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* So sánh chuỗi **Taylor** và chuỗi **Fourier**: loại chuỗi nào chỉ đòi hỏi hàm tuần hoàn/đoạn hữu hạn (kể cả có điểm gãy hoặc nhảy bậc), và loại chuỗi nào đòi hỏi hàm phải cực kỳ trơn (khả vi vô hạn lần) quanh một điểm?
8. *(Tư duy phản biện)* Một bạn thấy dãy $f_n(x)$ liên tục trên $[0, 1]$ và hội tụ từng điểm về một hàm $f(x)$ **liên tục** trên $[0, 1]$, liền kết luận: *"Vậy $f_n$ chắc chắn phải hội tụ đều về $f$!"* Kết luận này đúng hay sai? Hãy gợi ý một phản ví dụ từ chính bài học này.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. **Taylor** khai triển cục bộ quanh một điểm, đòi hỏi đạo hàm mọi cấp tại tâm; **Fourier** khai triển toàn cục trên một chu kỳ $[-\pi, \pi]$, chỉ cần hàm khả tích (hoặc trơn từng khúc) là đủ để tái tạo tín hiệu có góc nhọn hay nhảy bậc.
8. **Sai!** Hàm giới hạn liên tục là điều kiện *cần*, không phải điều kiện *đủ* cho hội tụ đều. Ví dụ $f_n(x) = n x e^{-nx^2}$ (hoặc $f_n(x) = \frac{nx}{1+n^2x^2}$ ở bài 10 bên dưới) đều liên tục trên $[0, 1]$ và hội tụ từng điểm về hàm liên tục $f(x) \equiv 0$, nhưng vẫn **không** hội tụ đều vì đỉnh nhọn không biến mất!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Trong xử lý tín hiệu hiện đại (như nén ảnh JPEG hay MP3), ta dùng phiên bản rời rạc gọi là **Biến đổi Fourier Rời rạc (DFT)** và thuật toán **Biến đổi Fourier Nhanh (FFT)** giảm độ phức tạp từ $O(N^2)$ xuống $O(N \log N)$. Tìm hiểu vì sao khi nén ảnh có cạnh sắc nét (như chữ đen trên nền trắng) bằng JPEG ở mức nén cao, xung quanh chữ thường xuất hiện các quầng nhiễu gợn sóng—đó chính là hiện tượng Gibbs trong không gian 2D!
{: start="9"}

**Bổ sung (phong cách Demidovich).**

10. Xét dãy hàm $f_n(x) = \dfrac{nx}{1 + n^2 x^2}$ trên $[0, 1]$. Dãy có hội tụ từng điểm về $0$ không? Có hội tụ đều trên $[0, 1]$ không?
11. Dùng tiêu chuẩn Weierstrass chứng minh chuỗi $\displaystyle\sum_{n=1}^{\infty} \frac{\cos(nx)}{n^2 + 1}$ hội tụ đều trên $\mathbb{R}$, suy ra tổng chuỗi là hàm liên tục trên $\mathbb{R}$.
12. Khai triển hàm $f(x) = \lvert x\rvert$ trên $[-\pi, \pi]$ (tuần hoàn chu kỳ $2\pi$) thành chuỗi Fourier.
13. Từ chuỗi Fourier của $f(x) = \lvert x\rvert$ ở bài 12, chọn $x = 0$ để tính tổng $\displaystyle\sum_{k=1}^{\infty} \frac{1}{(2k - 1)^2}$.
14. Cho hàm tuần hoàn chu kỳ $2\pi$ xác định trên $[-\pi, \pi)$ bởi $f(x) = 0$ nếu $-\pi \le x < 0$ và $f(x) = \pi - x$ nếu $0 \le x < \pi$. Theo định lý Dirichlet, chuỗi Fourier của $f$ hội tụ về giá trị nào tại $x = 0$ và $x = \pi$?
15. Áp dụng đồng nhất thức Parseval $\dfrac{a_0^2}{2} + \displaystyle\sum_{n=1}^{\infty}(a_n^2 + b_n^2) = \frac{1}{\pi}\int_{-\pi}^{\pi} [f(x)]^2\,dx$ cho hàm $f(x) = x$ trên $(-\pi, \pi)$ (có $a_n = 0$, $b_n = \dfrac{2(-1)^{n+1}}{n}$) để suy ra $\displaystyle\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. Hội tụ từng điểm về $0$ với mọi $x \in [0, 1]$. Không hội tụ đều vì tại $x_n = \frac{1}{n}$, $f_n(x_n) = \frac{1}{2} \not\to 0$.
11. Ta có $\left\lvert \frac{\cos(nx)}{n^2 + 1}\right\rvert \le \frac{1}{n^2 + 1} < \frac{1}{n^2}$ với mọi $x \in \mathbb{R}$, mà $\sum \frac{1}{n^2}$ hội tụ nên chuỗi hội tụ đều theo tiêu chuẩn M của Weierstrass.
12. Hàm chẵn nên $b_n = 0$; $a_0 = \pi$, $a_n = \frac{2}{\pi}\int_0^\pi x\cos(nx)\,dx = \frac{2((-1)^n - 1)}{\pi n^2}$. Vậy $\lvert x\rvert = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=1}^\infty \frac{\cos((2k-1)x)}{(2k-1)^2}$.
13. Tại $x = 0$ hàm liên tục nên $0 = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=1}^\infty \frac{1}{(2k-1)^2} \implies \sum_{k=1}^\infty \frac{1}{(2k-1)^2} = \frac{\pi^2}{8}$.
14. Tại $x = 0$: $\frac{f(0^-) + f(0^+)}{2} = \frac{0 + \pi}{2} = \frac{\pi}{2}$. Tại $x = \pi$: $\frac{f(\pi^-) + f(-\pi^+)}{2} = \frac{0 + 0}{2} = 0$.
15. Vế trái là $\sum_{n=1}^\infty \frac{4}{n^2}$; vế phải là $\frac{1}{\pi}\int_{-\pi}^\pi x^2\,dx = \frac{2\pi^2}{3}$. Chia hai vế cho $4$ được $\sum_{n=1}^\infty \frac{1}{n^2} = \frac{\pi^2}{6}$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hội tụ đều:** $\sup_{x\in I}\lvert f_n(x) - f(x)\rvert \to 0$ ("cả đồ thị nằm trong ống $2\varepsilon$"), mạnh hơn hội tụ từng điểm.
- **Định lý bảo toàn:** Giới hạn đều của hàm liên tục là hàm liên tục, và cho phép đổi chỗ $\lim$ với $\int_a^b$.
- **Tiêu chuẩn Weierstrass:** $\lvert u_n(x)\rvert \le M_n$ với $\sum M_n < \infty$ đảm bảo hội tụ đều; chuỗi lũy thừa hội tụ đều trên mọi $[-r, r]$ với $r < R$.
- **Chuỗi Fourier & Hiện tượng Gibbs:** Sóng vuông $= \tfrac{4}{\pi}\sum_{n\text{ lẻ}}\tfrac{\sin nx}{n}$; tại điểm nhảy, tổng riêng không hội tụ đều và vọt lố $\approx 9\%$ bước nhảy (hiện tượng Gibbs).
</div>
