---
layout: post
title: "Xấp xỉ trong tính toán"
chapter: '08'
order: 6
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Máy tính tính exp và sin ra sao: thu gọn khoảng, đa thức, sơ đồ Horner; số dấu phẩy động, sai số làm tròn và sai số chặt cụt; triệt tiêu thảm hoạ và cách tránh."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích $3$ bước chính mà một thư viện số dùng để tính $e^x$, $\sin x$ chính xác đến $16$ chữ số;
- tối ưu hóa việc tính đa thức bằng sơ đồ Horner;
- phân biệt sai số chặt cụt (do cắt chuỗi Taylor) và sai số làm tròn (do số dấu phẩy động IEEE 754);
- tìm bước chia $h$ tối ưu cho đạo hàm số và nhận diện, khắc phục hiện tượng triệt tiêu thảm họa.

</div>

## 1. Bài toán mở đầu: Vì sao công thức toán học đúng lại cho kết quả sai trên máy tính?

Các bài học trước cho ta chuỗi Taylor hội tụ về đúng giá trị hàm số. Nhưng khi đưa lên máy tính thật, những công thức giải tích hoàn hảo đôi khi cho kết quả... thảm họa:
- Tính $e^{-20}$ bằng chuỗi $\sum_{n=0}^{100}\frac{(-20)^n}{n!}$ trong Python cho ra số sai gấp $3$ lần giá trị thật (thậm chí có lúc ra số âm!).
- Tính $1 - \cos(10^{-8})$ cho kết quả bằng đúng $0.0$, dù giá trị thật là $5 \times 10^{-17}$.
- Tính đạo hàm số $\frac{f(x+h) - f(x)}{h}$ với bước $h = 10^{-12}$ lại **kém chính xác hơn** gấp hàng trăm lần so với $h = 10^{-8}$.

**Câu hỏi:** Tại sao cùng một công thức toán học, máy tính lại tính sai? Hai nguồn sai số nào đang âm thầm đối đầu nhau bên trong bộ vi xử lý, và các thư viện như `math.exp` hay PyTorch đã làm gì để khắc phục?

## 2. Trực giác và định nghĩa: Số dấu phẩy động và hai nguồn sai số

![Tốc độ giảm sai số chặt cụt Taylor theo log10]({{ site.baseurl }}/img/chapter08/08_06_numerical_approx_error.svg)
*Sai số chặt cụt của khai triển Taylor $e^1$ giảm siêu nhanh theo bậc $n$ trên thang $\log_{10}$.*

Trên lý thuyết, tập số thực $\mathbb{R}$ là liên tục vô hạn. Nhưng máy tính chỉ dùng hữu hạn bit ($64$ bit cho `double` / `float64`, hoặc $16$ bit cho `float16`), nên tập các số máy biểu diễn được là **rời rạc và có khoảng trống**.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số dấu phẩy động và epsilon máy).** Một số thực dấu phẩy động chuẩn IEEE 754 (`double`) được lưu dưới dạng $\pm 1.b_1 b_2 \dots b_{52} \times 2^e$. Khoảng cách từ $1$ đến số `double` lớn hơn gần nhất gọi là **epsilon máy**:

$$\varepsilon = 2^{-52} \approx 2.22 \times 10^{-16}.$$

Mỗi phép toán cơ bản $+, -, \times, /$ trên máy đều làm tròn kết quả về số biểu diễn được gần nhất, gây ra **sai số làm tròn** tương đối tối đa $\frac{\varepsilon}{2}$ (khoảng $1.1 \times 10^{-16}$ đối với `double`, và $\varepsilon \approx 9.8 \times 10^{-4}$ đối với `float16`).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Những con số bị "nuốt mất").**
- Trong Python, `0.1 + 0.2` trả về `0.30000000000000004`, vì $0.1 = 1/10$ là số thập phân vô hạn tuần hoàn trong hệ nhị phân.
- Phép tính `1e16 + 1 - 1e16` cho kết quả `0.0`: ở độ lớn $10^{16}$, hai số `double` liên tiếp cách nhau $2$ đơn vị, nên số $1$ bị làm tròn về $0$ và bị "nuốt mất"! Với `float16` (hay dùng khi huấn luyện mạng nơ-ron), $1 + 0.0004$ cũng bị làm tròn thành $1$.
</div>

Như vậy, mọi phép tính xấp xỉ số luôn chịu sự chi phối của hai thế lực trái ngược:
1. **Sai số chặt cụt (Truncation error):** Do ta cắt bỏ phần dư vô hạn của chuỗi Taylor hay bước chia $h$ hữu hạn.
2. **Sai số làm tròn (Round-off error):** Do máy tính làm tròn từng phép tính theo $\varepsilon$.

### Video ngắn: Xấp xỉ trong tính toán và sai số dấu phẩy động

{% include reel.html src="calc-0806-computational-approx.mp4" caption="Triệt tiêu thảm họa trong chuẩn IEEE 754, đường cong chữ U của sai số chặt cụt và làm tròn, sơ đồ Horner O(n), thu gọn miền tính hàm chuẩn và ứng dụng trong AI FP16 (video có lời, khoảng 3 phút 8 giây)." %}

{% include reel.html src="calc-0806-horner-cancellation-lab.mp4" caption="Chuyên sâu: Epsilon máy IEEE 754, khử triệt tiêu thảm họa 1 − cos x, bước h tối ưu trên đường cong chữ U, sơ đồ Horner O(n), thu gọn miền và ổn định số trong AI FP16 (video có lời, khoảng 3 phút 8 giây)." %}

## 3. Chiến lược tính $e^x$, $\sin x$ chuẩn công nghiệp & Sơ đồ Horner

Nếu cắt chuỗi $e^x = \sum \frac{x^n}{n!}$ trực tiếp tại $x = 20$ hoặc $x = -20$, các số hạng ở giữa phình to lên cỡ $\frac{20^{20}}{20!} \approx 4 \times 10^7$ rồi mới giảm. Khi cộng trừ các số khổng lồ này trong `double`, phần đuôi nhỏ bị mất sạch chữ số có nghĩa!

Các thư viện chuẩn (`libm`, `math.exp`) tính $e^x$ qua **3 bước**:

1. **Thu gọn khoảng (Range reduction):** Viết $x = k\ln 2 + r$ với $k$ nguyên và $\lvert r\rvert \le \frac{\ln 2}{2} \approx 0.347$. Khi đó $e^x = 2^k e^r$. Trong hệ nhị phân, nhân với $2^k$ chỉ là cộng $k$ vào số mũ $e$ mà **không mất bất kỳ bit chính xác nào**.
2. **Đa thức trên khoảng nhỏ:** Trên đoạn nhỏ $\lvert r\rvert \le 0.347$, đa thức Taylor bậc $11$ của $e^r$ có phần dư Lagrange không quá $\frac{e^{0.347}\,0.347^{12}}{12!} \approx 9 \times 10^{-15}$, gần chạm ngưỡng chính xác của `double`! *(Thực tế thư viện còn dùng đa thức "minimax" bậc thấp hơn một chút để rải đều sai số trên cả đoạn.)*
3. **Sơ đồ Horner:** Thay vì tính từng lũy thừa $r^2, r^3, \dots, r^n$ tốn $\frac{n(n+1)}{2}$ phép nhân, ta lồng ngoặc:

$$p(r) = c_0 + c_1 r + c_2 r^2 + \cdots + c_n r^n = c_0 + r\big(c_1 + r(c_2 + \cdots + r c_n)\big),$$

chỉ tốn đúng $n$ phép nhân và $n$ phép cộng, đồng thời ổn định số học hơn.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $e^{10}$: chọn $k = \operatorname{round}(10/\ln 2) = 14$, được $r = 10 - 14\ln 2 \approx 0.29594$. Tính đa thức bậc $11$ của $e^r$ bằng sơ đồ Horner rồi nhân $2^{14} = 16384$ cho $22026.4657948067$, khớp giá trị thật đến $15$ chữ số.

Tương tự với $\sin x$: thu gọn theo $\tfrac{\pi}{2}$ dưới dạng $x = k\tfrac{\pi}{2} + r$ với $\lvert r\rvert \le \tfrac{\pi}{4}$, rồi chuyển về $\pm\sin r$ hoặc $\pm\cos r$ tùy $k \bmod 4$.
</div>

## 4. Bản chất toán học: Cuộc đối đầu giữa sai số chặt cụt và sai số làm tròn

Xét bài toán tính đạo hàm số bằng sai phân tiến $D(h) = \dfrac{f(x+h) - f(x)}{h}$. Tại sao cho $h$ càng nhỏ lại càng sai?

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cân bằng sai số đạo hàm số).** Nếu $\lvert f''\rvert \le M_2$ và máy tính có epsilon máy $\varepsilon$, tổng chặn trên sai số của $D(h)$ là

$$E(h) \approx \underbrace{\frac{h}{2}\lvert f''(x)\rvert}_{\text{chặt cụt}} + \underbrace{\frac{2\varepsilon\lvert f(x)\rvert}{h}}_{\text{làm tròn}}.$$

Sai số đạt cực tiểu khi $h_{\text{opt}} = 2\sqrt{\dfrac{\varepsilon \lvert f(x)\rvert}{\lvert f''(x)\rvert}} \sim \sqrt{\varepsilon} \approx 10^{-8}$ (với `double`), và giá trị sai số nhỏ nhất chỉ đạt cỡ $\sqrt{\varepsilon} \approx 10^{-8}$.
</div>

<div class="textbook-proof" markdown="1">
**Giải thích.** Theo công thức Taylor (bài 08_01), $f(x+h) = f(x) + f'(x)h + \frac{h^2}{2}f''(c)$, suy ra sai số chặt cụt là $\lvert D(h) - f'(x)\rvert = \frac{h}{2}\lvert f''(c)\rvert$, tỷ lệ thuận với $h$.

Ngược lại, khi tính trên máy, $f(x+h)$ và $f(x)$ mỗi số mang sai số làm tròn cỡ $\varepsilon\lvert f(x)\rvert$. Trừ nhau rồi chia cho $h$ làm sai số làm tròn bị khuếch đại lên cỡ $\frac{2\varepsilon\lvert f(x)\rvert}{h}$, tỷ lệ nghịch với $h$.

Tổng hai đại lượng $A h + \frac{B}{h}$ (theo bất đẳng thức AM-GM) nhỏ nhất khi $A h = \frac{B}{h}$, tức $h = \sqrt{B/A} \sim \sqrt{\varepsilon}$.
</div>

## 5. Thí nghiệm số và khám phá: Đạo hàm số và Triệt tiêu thảm họa

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Tính gần đúng đạo hàm của $f(x) = e^x$ tại $x = 1$ (giá trị thật $f'(1) = e \approx 2.718281828459$) bằng $D(h) = \dfrac{e^{1+h} - e^1}{h}$ trên máy `double` ($\varepsilon \approx 2.2 \times 10^{-16}$):

| Bước chia $h$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ | $10^{-10}$ | $10^{-12}$ |
|---|---|---|---|---|---|
| Sai số $\lvert D(h) - e\rvert$ | $1.4\times 10^{-4}$ | $1.4\times 10^{-6}$ | $6.6\times 10^{-9}$ | $1.5\times 10^{-6}$ | $4.3\times 10^{-4}$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau từ bảng trên:
1. Từ $h = 10^{-4}$ sang $10^{-6}$, sai số giảm $100$ lần—nguồn sai số nào đang thống trị?
2. Từ $h = 10^{-8}$ sang $10^{-10}$ và $10^{-12}$, sai số tăng ngược lại $100$ lần mỗi bước—chuyện gì đã xảy ra ở tử số $e^{1+h} - e^1$?
3. Nếu dùng **sai phân trung tâm** $D_c(h) = \dfrac{f(x+h) - f(x-h)}{2h}$ có sai số chặt cụt $O(h^2)$, bước $h$ tối ưu sẽ thay đổi thế nào?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Sai số chặt cụt $\frac{h}{2}e \approx 1.36 h$ đang thống trị: $h$ giảm $100$ lần thì sai số giảm đúng $100$ lần.
2. Khi $h \le 10^{-10}$, $e^{1+h}$ và $e^1$ trùng nhau đến $10$ chữ số đầu! Khi trừ hai số gần bằng nhau, các chữ số đúng triệt tiêu nhau hết, chỉ còn lại "rác" làm tròn, rồi chia cho $h = 10^{-12}$ phóng đại rác lên $10^{12}$ lần!
3. Cân bằng $h^2$ với $\frac{\varepsilon}{h}$ cho $h_{\text{opt}} \sim \varepsilon^{1/3} \approx 6 \times 10^{-6}$, và sai số tối ưu đạt được cỡ $\varepsilon^{2/3} \approx 4 \times 10^{-11}$ (chính xác hơn $100$ lần so với sai phân tiến!).

</details>
</div>

Hiện tượng ở $h = 10^{-12}$ là một ví dụ điển hình của **triệt tiêu thảm họa (catastrophic cancellation)**: trừ hai số gần bằng nhau làm bay mất các chữ số có nghĩa ở đầu, chỉ giữ lại nhiễu làm tròn. Cách khắc phục là **biến đổi biểu thức đại số hoặc dùng khai triển Taylor** trước khi đưa vào máy tính.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bốn ca triệt tiêu thảm họa kinh điển và cách cứu).**
- **$1 - \cos x$ khi $x = 10^{-8}$:** Máy tính làm tròn $\cos(10^{-8})$ thành $1$, cho kết quả $0$. Đổi sang $2\sin^2\tfrac{x}{2}$ (hoặc $\tfrac{x^2}{2}$ theo Taylor) cho đúng $5 \times 10^{-17}$.
- **$\ln(1+x)$ và $e^x - 1$ khi $x = 10^{-10}$:** Tính trực tiếp bị mất $10$ chữ số nghĩa. Các thư viện số cung cấp hàm chuyên biệt `log1p(x)` và `expm1(x)` dùng khai triển Taylor khi $\lvert x\rvert$ nhỏ.
- **Nghiệm nhỏ của $x^2 - 10^8 x + 1 = 0$:** Công thức $\tfrac{b - \sqrt{b^2 - 4}}{2}$ cho $7.45 \times 10^{-9}$, sai $25\%$! Nhân liên hợp viết lại thành $\tfrac{2}{b + \sqrt{b^2 - 4}}$ (chỉ toàn phép cộng!) cho đúng $10^{-8}$.
- **$e^{-20}$ bằng chuỗi $\sum \tfrac{(-20)^n}{n!}$:** Các số hạng vọt lên $\pm 4 \times 10^7$ rồi triệt tiêu nhau, ra $7.2 \times 10^{-10}$ (sai gấp $3$ lần). Tính $\tfrac{1}{e^{20}}$ (chuỗi toàn số dương, không trừ nhau) cho đúng $2.061 \times 10^{-9}$.
</div>

## 6. Ứng dụng

### Nhóm A – Học máy: Thủ thuật `log-sum-exp` và ổn định `cross-entropy`

Hàm softmax và hàm mất mát cross-entropy trong mạng nơ-ron đòi hỏi tính $\log \sum_{i} e^{x_i}$. Nếu một logit $x_i = 1000$, máy tính lập tức tính $e^{1000} = \infty$ (**tràn số** / `overflow`), kéo theo kết quả `NaN`!

Bằng một phép biến đổi đơn giản đặt $m = \max_i x_i$:

$$\log \sum_i e^{x_i} = m + \log \sum_i e^{x_i - m}.$$

Lúc này mọi số mũ $x_i - m \le 0$, nên $0 < e^{x_i - m} \le 1$, hoàn toàn không thể tràn số, và luôn có ít nhất một số hạng bằng $e^0 = 1$ nên tổng $\ge 1$ (không thể bị làm tròn về $0$). Đây là lý do mọi framework (PyTorch, JAX, TensorFlow) đều dùng `logsumexp` và `log1p` bên dưới.

### Nhóm B – Kỹ thuật: Huấn luyện AI với độ chính xác thấp (`float16` / `bfloat16`)

Huấn luyện mô hình lớn bằng `float16` giúp tăng tốc gấp đôi và giảm một nửa bộ nhớ GPU. Nhưng như ta thấy ở Ví dụ 1, `float16` có $\varepsilon \approx 9.8 \times 10^{-4}$: nếu bước cập nhật gradient $\eta \nabla L$ nhỏ hơn $10^{-3}$ lần trọng số $w$, phép cộng $w - \eta \nabla L$ sẽ **nuốt mất toàn bộ cập nhật** và mô hình ngừng học!

Giải pháp chuẩn công nghiệp (Mixed Precision Training) gồm hai mẹo:
1. Giữ một bản sao trọng số chính ở `float32` để tích lũy các cập nhật nhỏ.
2. Nhân hàm mất mát với một hệ số lớn (**loss scaling**) trước khi lan truyền ngược để đẩy gradient vào vùng biểu diễn tốt của `float16`, rồi chia lại trước khi cập nhật.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá.

**Tầng 1 – Tính toán (Computational).**

1. Viết $p(x) = 2x^3 - 3x^2 + 4x - 5$ theo sơ đồ Horner và tính $p(2)$.
2. Với $x = 10^{-5}$, vì sao $\sqrt{1+x} - 1$ kém chính xác? Viết lại công thức.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $-5 + x(4 + x(-3 + 2x))$; $p(2) = -5 + 2(4 + 2 \cdot 1) = 7$.
2. Trừ hai số gần bằng $1$. Viết $\tfrac{x}{\sqrt{1+x} + 1} \approx \tfrac{x}{2}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Với đạo hàm trung tâm $\tfrac{f(x+h) - f(x-h)}{2h}$, sai số chặt cụt là $\tfrac{h^2}{6}f'''(c)$. Tìm $h$ tối ưu cỡ bao nhiêu.
4. Để tính $\sin x$ với $\lvert x\rvert \le \tfrac{\pi}{4}$ chính xác đến $10^{-16}$ bằng đa thức Taylor, cần bậc bao nhiêu?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Cân bằng $h^2$ với $\tfrac{\varepsilon}{h}$: $h \sim \varepsilon^{1/3} \approx 6 \times 10^{-6}$, sai số cỡ $\varepsilon^{2/3} \approx 4 \times 10^{-11}$.
4. Cần $\tfrac{(\pi/4)^{n+1}}{(n+1)!} < 10^{-16}$. Vì $T_{15} = T_{16}$ (chỉ có lũy thừa lẻ), sai số của $T_{15}$ không quá $\tfrac{(\pi/4)^{17}}{17!} \approx 4.6 \times 10^{-17}$. Đa thức bậc $15$ là đủ.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Vì sao `math.exp(-20)` của Python cho kết quả đúng trong khi chuỗi trực tiếp thì sai? Giải thích bằng các bước của mục 3.
6. Phương sai mẫu tính theo $\tfrac{1}{n}\sum x_i^2 - \bar{x}^2$ cho $0$ thay vì $\tfrac{2}{3}$ khi dữ liệu là $10^9 + 1,\ 10^9 + 2,\ 10^9 + 3$ (với dữ liệu khác có thể ra số âm). Giải thích, và đề xuất cách tính ổn định.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Thu gọn khoảng: $-20 = -29\ln 2 + r$ với $\lvert r\rvert$ nhỏ, chuỗi của $e^r$ không có triệt tiêu, rồi nhân $2^{-29}$ chính xác.
6. Hai số cỡ $10^{18}$ gần bằng nhau bị trừ, mất hết chữ số đúng. Trừ trung bình trước: $\tfrac{1}{n}\sum (x_i - \bar{x})^2$, hoặc dùng thuật toán Welford.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi viết hàm tính $\ln(1 + x)$ cho một thư viện số, tại sao người ta chia làm hai nhánh: $\lvert x\rvert < 10^{-4}$ (dùng đa thức Taylor) và $\lvert x\rvert \ge 10^{-4}$ (dùng `math.log(1 + x)` hoặc thu gọn khoảng)?
8. *(Tư duy phản biện)* Một bạn đề xuất giải pháp tính đạo hàm số cực kỳ chính xác: *"Thay vì dùng sai phân hữu hạn bị triệt tiêu thảm họa, cứ chọn $h = 10^{-15}$ nhưng tính trên `float128` là hết sai!"* Ý tưởng này đúng phần nào, và có nhược điểm thực tế gì khi tính gradient cho mạng nơ-ron hàng tỉ tham số? (Gợi ý: so sánh với **Automatic Differentiation**.)
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Khi $\lvert x\rvert < 10^{-4}$, phép cộng `1 + x` trong `double` làm mất đi các chữ số cuối của $x$ (ví dụ $x = 10^{-12}$ chỉ còn lại $4$ chữ số nghĩa sau khi cộng với $1$). Đa thức Taylor $x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$ tính trực tiếp trên $x$ mà không bao giờ cộng $x$ với $1$!
8. Dùng `float128` đúng là đẩy được $\varepsilon$ xuống nhỏ hơn, nhưng phần cứng GPU hiện đại không hỗ trợ `float128` nhanh (chậm gấp hàng chục lần) và vẫn phải đánh giá hàm $2$ lần cho mỗi tham số ($O(N)$ lần chạy mô hình cho $N$ tham số). Trong thực tế, AI dùng **Automatic Differentiation (lan truyền ngược)** tính đạo hàm chính xác đến tận epsilon máy chỉ trong đúng $1$ lượt xuôi + $1$ lượt ngược!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Trong bài ta có nhắc đến **đa thức minimax (Remez)** dùng trong thư viện toán thay cho đa thức Taylor. Hãy tìm hiểu sự khác nhau giữa đa thức Taylor (sai số cực nhỏ tại tâm $0$, phình to ở hai đầu $[-r, r]$) và đa thức minimax (sai số dao động đều nhau trên toàn đoạn $[-r, r]$), giúp giảm bậc đa thức cần tính xuống thêm $2$–$3$ bậc mà vẫn đạt chuẩn `double`!
{: start="9"}

## Bài tập tổng hợp Demidovich (Chương 8)

Tuyển chọn $10$ bài tập Chuỗi lũy thừa, Taylor và Chuỗi Fourier từ Demidovich (Chương 8, §2–§4):

1. Tìm miền hội tụ của chuỗi lũy thừa $\sum_{n=1}^\infty \dfrac{x^n}{n \cdot 2^n}$.
2. Tìm miền hội tụ của $\sum_{n=0}^\infty \dfrac{(x - 3)^n}{n!}$.
3. Khai triển Maclaurin của $f(x) = \ln(1 + 2x)$ đến số hạng $x^4$ và nêu bán kính hội tụ.
4. Khai triển $f(x) = \dfrac{1}{1 - x - 2x^2}$ thành chuỗi lũy thừa quanh $x = 0$.
5. Dùng khai triển Taylor tính giới hạn $\lim_{x\to 0}\dfrac{\cos x - e^{-x^2/2}}{x^4}$.
6. Tính tổng chuỗi $\sum_{n=1}^\infty n x^{n-1}$ trên $(-1, 1)$ bằng cách lấy đạo hàm từng số hạng.
7. Tính tổng $\sum_{n=1}^\infty \dfrac{1}{n\cdot 2^n}$ bằng cách lấy tích phân $\sum_{n=0}^\infty t^n$ trên $[0, 1/2]$.
8. Tính gần đúng $\int_0^1 e^{-x^2}\,dx$ bằng $3$ số hạng đầu của chuỗi Maclaurin.
9. Khai triển hàm $f(x) = x$ trên $(-\pi, \pi)$ thành chuỗi Fourier.
10. Dùng chuỗi Fourier của $f(x) = x^2$ trên $[-\pi, \pi]$ để suy ra $\sum_{n=1}^\infty \dfrac{1}{n^2} = \dfrac{\pi^2}{6}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 8)</summary>

1. Bán kính $R = 2$; tại $x = -2$ hội tụ, $x = 2$ phân kỳ $\implies [-2, 2)$.
2. $R = \infty$: hội tụ trên toàn bộ $\mathbb{R}$.
3. $2x - 2x^2 + \tfrac{8}{3}x^3 - 4x^4 + o(x^4)$, $R = \tfrac{1}{2}$.
4. Tách $\tfrac{1}{3}\left(\tfrac{2}{1-2x} + \tfrac{1}{1+x}\right) = \sum_{n=0}^\infty \dfrac{2^{n+1} + (-1)^n}{3}x^n$ ($\lvert x\rvert < \tfrac{1}{2}$).
5. $\cos x = 1 - \tfrac{x^2}{2} + \tfrac{x^4}{24} + o(x^4)$, $e^{-x^2/2} = 1 - \tfrac{x^2}{2} + \tfrac{x^4}{8} + o(x^4) \implies \tfrac{1}{24} - \tfrac{1}{8} = -\dfrac{1}{12}$.
6. $\dfrac{d}{dx}\left(\dfrac{1}{1-x}\right) = \dfrac{1}{(1-x)^2}$.
7. $\int_0^{1/2}\dfrac{dt}{1-t} = \ln 2$.
8. $\int_0^1 \left(1 - x^2 + \tfrac{x^4}{2}\right)\,dx = 1 - \tfrac{1}{3} + \tfrac{1}{10} = \dfrac{23}{30} \approx 0{,}767$.
9. $2\sum_{n=1}^\infty \dfrac{(-1)^{n-1}}{n}\sin(nx)$.
10. $x^2 = \tfrac{\pi^2}{3} + 4\sum_{n=1}^\infty \dfrac{(-1)^n}{n^2}\cos(nx)$; thay $x = \pi$ thu được $\sum \tfrac{1}{n^2} = \dfrac{\pi^2}{6}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tính hàm sơ cấp trên máy:** Thu gọn khoảng (về đoạn nhỏ quanh $0$), xấp xỉ bằng đa thức (Taylor/minimax) và đánh giá bằng sơ đồ Horner ($n$ phép nhân + $n$ phép cộng).
- **Dấu phẩy động:** `double` có epsilon máy $\varepsilon = 2^{-52} \approx 2.2 \times 10^{-16}$; mỗi phép toán có sai số làm tròn tương đối tối đa $\tfrac{\varepsilon}{2}$.
- **Đánh đổi sai số:** Sai số chặt cụt giảm khi $h$ nhỏ, sai số làm tròn tăng; đạo hàm số tiến tối ưu nhất khi $h \sim \sqrt{\varepsilon} \approx 10^{-8}$.
- **Chống triệt tiêu thảm họa:** Không trừ hai số gần bằng nhau—biến đổi biểu thức (nhân liên hợp, `log1p`, `expm1`, `logsumexp`, đổi $e^{-20} = 1/e^{20}$).
</div>
