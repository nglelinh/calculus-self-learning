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

- giải thích các bước một thư viện số dùng để tính $e^x$, $\sin x$;
- tính đa thức bằng sơ đồ Horner;
- phân biệt sai số chặt cụt (do cắt chuỗi) và sai số làm tròn (do số dấu phẩy động);
- chọn bước $h$ hợp lý cho đạo hàm số, và nhận ra, tránh hiện tượng triệt tiêu thảm hoạ.

</div>

## Vì sao cần bài này

Các bài trước cho ta chuỗi hội tụ đến đúng giá trị. Nhưng máy tính chỉ cộng được hữu hạn số hạng, và mỗi phép tính lại làm tròn đến khoảng 16 chữ số. Hiểu hai nguồn sai số này giúp tránh những lỗi rất thật: một mô hình học máy ra `NaN`, một đạo hàm số sai hoàn toàn, một nghiệm phương trình bậc hai sai 25%.

## Máy tính tính $e^x$ như thế nào

Cắt chuỗi $\sum\tfrac{x^n}{n!}$ trực tiếp là không tốt khi $\vert x\vert $ lớn: cần nhiều số hạng, và các số hạng lớn gây sai số. Các thư viện làm ba bước.

1. **Thu gọn khoảng.** Viết $x=k\ln2+r$ với $k$ nguyên và $\vert r\vert \le\tfrac{\ln2}2\approx0.347$. Khi đó $e^x=2^k e^r$, và nhân với $2^k$ trong hệ nhị phân chỉ là cộng vào số mũ.
2. **Đa thức trên khoảng nhỏ.** Trên $\vert r\vert \le0.347$, đa thức Taylor bậc 11 có sai số không quá $\tfrac{e^{0.347}\,0.347^{12}}{12!}\approx9\times10^{-15}$, gần độ chính xác của máy. (Thư viện thực tế dùng đa thức "minimax" bậc thấp hơn một chút, sai số đều trên cả khoảng.)
3. **Sơ đồ Horner.** Tính $p(r)=c_0+c_1r+\cdots+c_nr^n$ dưới dạng $c_0+r(c_1+r(c_2+\cdots+r\,c_n))$: chỉ $n$ phép nhân và $n$ phép cộng.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $x=10$: $k=\operatorname{round}(10/\ln2)=14$, $r=10-14\ln2=0.29594$. Đa thức Taylor bậc 11 của $e^r$ nhân với $2^{14}=16384$ cho $22026.4657948067$, khớp $e^{10}$ đến 15 chữ số.
</div>

Với $\sin x$, thu gọn theo $\tfrac\pi2$: $x=k\tfrac\pi2+r$ với $\vert r\vert \le\tfrac\pi4$, rồi dùng $\pm\sin r$ hoặc $\pm\cos r$ tuỳ $k$ chia 4 dư mấy.

## Số dấu phẩy động và sai số làm tròn

Số `double` (IEEE 754) có dạng $\pm1.b_1b_2\dots b_{52}\times2^e$. Khoảng cách từ 1 đến số `double` kế tiếp là **epsilon máy** $\varepsilon=2^{-52}\approx2.2\times10^{-16}$. Mỗi phép tính cho kết quả đúng sau khi làm tròn, với sai số tương đối không quá $\tfrac\varepsilon2$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Trong Python, `0.1 + 0.2` cho `0.30000000000000004`, vì $0.1$ không biểu diễn chính xác được trong hệ nhị phân. Còn `1e16 + 1 - 1e16` cho `0.0`: ở độ lớn $10^{16}$ các số `double` cách nhau 2, nên số 1 bị "nuốt mất". Với `float16` (dùng khi huấn luyện mạng nơ-ron), $\varepsilon\approx9.8\times10^{-4}$, nên $1+0.0004$ làm tròn thành 1.
</div>

## Sai số chặt cụt và sai số làm tròn cùng lúc

Đạo hàm số $D(h)=\tfrac{f(x+h)-f(x)}h$ có hai sai số.

- **Chặt cụt:** theo Taylor, $D(h)-f\'(x)=\tfrac h2f\'\'(c)$, giảm khi $h$ nhỏ.
- **Làm tròn:** $f(x+h)$ và $f(x)$ mỗi số sai khoảng $\varepsilon\vert f(x)\vert $, chia cho $h$ nên sai cỡ $\tfrac{2\varepsilon\vert f(x)\vert }h$, tăng khi $h$ nhỏ.

Tổng $E(h)\approx\tfrac h2\vert f\'\'\vert +\tfrac{2\varepsilon\vert f\vert }h$ nhỏ nhất khi $h=2\sqrt{\varepsilon\vert f\vert /\vert f\'\'\vert }$, cỡ $\sqrt\varepsilon\approx10^{-8}$.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Với $f=e^x$ tại $x=1$, sai số của $D(h)$ so với $e$:

| $h$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ | $10^{-10}$ | $10^{-12}$ |
|---|---|---|---|---|---|
| sai số | $1.4\times10^{-4}$ | $1.4\times10^{-6}$ | $6.6\times10^{-9}$ | $1.5\times10^{-6}$ | $4.3\times10^{-4}$ |

Giảm $h$ dưới $10^{-8}$ làm kết quả **tệ hơn**.
</div>

## Triệt tiêu thảm hoạ

Trừ hai số gần bằng nhau làm mất các chữ số đúng ở đầu, chỉ còn lại phần "nhiễu" làm tròn. Khắc phục: biến đổi công thức trước khi tính, thường nhờ khai triển Taylor hoặc đẳng thức đại số.

<div class="textbook-example" markdown="1">
**Ví dụ 4.**

- $1-\cos x$ với $x=10^{-8}$: máy cho $0$, vì $\cos x$ làm tròn thành 1. Dùng $2\sin^2\tfrac x2$ (hoặc $\tfrac{x^2}2$ theo Taylor) cho đúng $5\times10^{-17}$.
- $\ln(1+x)$ và $e^x-1$ với $x=10^{-10}$: công thức trực tiếp sai ở chữ số thứ 8. Các hàm `log1p` và `expm1` dùng khai triển Taylor cho $x$ nhỏ và cho kết quả đúng.
- Nghiệm nhỏ của $x^2-10^8x+1=0$: công thức $\tfrac{b-\sqrt{b^2-4}}2$ cho $7.45\times10^{-9}$, sai 25%. Viết lại $\tfrac{2}{b+\sqrt{b^2-4}}$ cho đúng $10^{-8}$.
- $e^{-20}$ bằng chuỗi $\sum\tfrac{(-20)^n}{n!}$: các số hạng lên đến khoảng $4\times10^7$ rồi triệt tiêu nhau, kết quả $7.2\times10^{-10}$, sai gấp 3 lần. Tính $\tfrac1{e^{20}}$ (chuỗi toàn số dương) cho đúng $2.061\times10^{-9}$.
</div>

## Ứng dụng

**Học máy: thủ thuật log-sum-exp.** Hàm softmax cần $\log\sum_ie^{x_i}$. Với $x_i=1000$, $e^{1000}$ tràn số thành vô cùng. Đặt $m=\max x_i$ và dùng $\log\sum e^{x_i}=m+\log\sum e^{x_i-m}$: mọi số mũ $\le0$, không tràn. Tương tự, hàm mất mát cross-entropy trong các thư viện được tính bằng `log1p`, `logsumexp` thay vì công thức thẳng.

**Kỹ thuật: huấn luyện với độ chính xác thấp.** Huấn luyện bằng `float16`/`bfloat16` nhanh hơn và tốn ít bộ nhớ, nhưng $\varepsilon$ lớn làm các cập nhật nhỏ bị nuốt mất (ví dụ 2). Vì thế người ta giữ bản sao trọng số ở `float32` và nhân hệ số cho hàm mất mát (loss scaling).

## Bài tập

**Cơ bản.**

1. Viết $p(x)=2x^3-3x^2+4x-5$ theo sơ đồ Horner và tính $p(2)$.
2. Với $x=10^{-5}$, vì sao $\sqrt{1+x}-1$ kém chính xác? Viết lại công thức.

<details markdown="1">
<summary>Đáp án</summary>

1. $-5+x(4+x(-3+2x))$; $p(2)=-5+2(4+2\cdot1)=7$.
2. Trừ hai số gần bằng 1. Viết $\tfrac{x}{\sqrt{1+x}+1}\approx\tfrac x2$.

</details>

**Trung bình.**

3. Với đạo hàm trung tâm $\tfrac{f(x+h)-f(x-h)}{2h}$, sai số chặt cụt là $\tfrac{h^2}6f\'\'\'(c)$. Tìm $h$ tối ưu cỡ bao nhiêu.
4. Để tính $\sin x$ với $\vert x\vert \le\tfrac\pi4$ chính xác đến $10^{-16}$ bằng đa thức Taylor, cần bậc bao nhiêu?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Cân bằng $h^2$ với $\tfrac\varepsilon h$: $h\sim\varepsilon^{1/3}\approx6\times10^{-6}$, sai số cỡ $\varepsilon^{2/3}\approx4\times10^{-11}$.
4. Cần $\tfrac{(\pi/4)^{n+1}}{(n+1)!}<10^{-16}$. Vì $T_{15}=T_{16}$ (chỉ có lũy thừa lẻ), sai số của $T_{15}$ không quá $\tfrac{(\pi/4)^{17}}{17!}\approx4.6\times10^{-17}$. Đa thức bậc 15 là đủ.
{: start="3"}

</details>

**Nâng cao.**

5. Vì sao `math.exp(-20)` của Python cho kết quả đúng trong khi chuỗi trực tiếp thì sai? Giải thích bằng các bước của mục "Máy tính tính $e^x$".
6. Phương sai mẫu tính theo $\tfrac1n\sum x_i^2-\bar x^2$ cho $0$ thay vì $\tfrac23$ khi dữ liệu là $10^9+1,\ 10^9+2,\ 10^9+3$ (với dữ liệu khác có thể ra số âm). Giải thích, và đề xuất cách tính ổn định.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Thu gọn khoảng: $-20=-29\ln2+r$ với $\vert r\vert $ nhỏ, chuỗi của $e^r$ không có triệt tiêu, rồi nhân $2^{-29}$ chính xác.
6. Hai số cỡ $10^{18}$ gần bằng nhau bị trừ, mất hết chữ số đúng. Trừ trung bình trước: $\tfrac1n\sum(x_i-\bar x)^2$, hoặc dùng thuật toán Welford.
{: start="5"}

</details>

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
- Thư viện tính $e^x$, $\sin x$ bằng thu gọn khoảng, đa thức trên khoảng nhỏ và sơ đồ Horner.
- `double` có $\varepsilon=2^{-52}\approx2.2\times10^{-16}$; mỗi phép tính sai tương đối tối đa $\tfrac\varepsilon2$.
- Sai số chặt cụt giảm khi $h$ nhỏ, sai số làm tròn tăng; đạo hàm số tốt nhất khi $h\sim\sqrt\varepsilon$.
- Tránh trừ hai số gần bằng nhau: biến đổi công thức, dùng `log1p`, `expm1`, log-sum-exp.
</div>
