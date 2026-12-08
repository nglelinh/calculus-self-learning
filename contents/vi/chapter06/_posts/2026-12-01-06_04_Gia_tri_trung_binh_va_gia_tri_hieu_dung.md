---
layout: post
title: "Giá trị trung bình và giá trị hiệu dụng"
chapter: '06'
order: 4
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Giá trị trung bình của hàm trên một đoạn, định lý giá trị trung bình cho tích phân, và giá trị hiệu dụng (RMS) của dòng điện xoay chiều."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính giá trị trung bình của một hàm trên đoạn $[a,b]$;
- phát biểu và chứng minh định lý giá trị trung bình cho tích phân;
- tính giá trị hiệu dụng (RMS) và giải thích vì sao điện áp lưới 220 V có biên độ khoảng 311 V;
- nhận ra MSE, RMSE và kỳ vọng là các "giá trị trung bình" theo nghĩa của bài này.

</div>

## Vì sao cần bài này

Nhiệt độ trung bình của một ngày là bao nhiêu khi nhiệt độ thay đổi liên tục? Với $n$ số đo, trung bình là $\tfrac1n\sum y_i$. Nếu đo cách đều nhau trên $[a,b]$ với bước $\Delta x=\tfrac{b-a}n$, thì $\tfrac1n\sum f(x_i)=\tfrac1{b-a}\sum f(x_i)\Delta x$, một tổng Riemann chia cho độ dài đoạn. Cho $n\to\infty$ được định nghĩa dưới đây.

## Giá trị trung bình

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giá trị trung bình).** Giá trị trung bình của hàm khả tích $f$ trên $[a,b]$ là

$$\bar f=\frac1{b-a}\int_a^bf(x)\,dx .$$

</div>

Về hình học: hình chữ nhật đáy $[a,b]$, cao $\bar f$ có cùng diện tích (có dấu) với miền dưới đồ thị.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Giá trị trung bình cho tích phân).** Nếu $f$ liên tục trên $[a,b]$ thì có $c\in[a,b]$ với

$$f(c)=\frac1{b-a}\int_a^bf(x)\,dx .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo định lý Weierstrass, $f$ đạt giá trị nhỏ nhất $m$ và lớn nhất $M$ trên $[a,b]$. Tính chất chặn (bài 04_02) cho $m\le\bar f\le M$. Theo định lý giá trị trung gian (bài 01_06), $f$ nhận mọi giá trị giữa $m$ và $M$, nên có $c$ với $f(c)=\bar f$.
</div>

Giả thiết liên tục là cần: hàm bằng 0 trên $[0,1)$ và bằng 1 trên $[1,2]$ có trung bình $\tfrac12$ nhưng không nhận giá trị $\tfrac12$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Trung bình của $x^2$ trên $[0,3]$: $\tfrac13\int_0^3x^2\,dx=3$. Điểm $c$ với $c^2=3$ là $c=\sqrt3\approx1.73$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhiệt độ).** Nhiệt độ $T(t)=25+5\sin\dfrac{\pi t}{12}$ (°C), $t$ tính bằng giờ từ 6 giờ sáng. Trung bình cả ngày ($0\le t\le24$): phần sin có tích phân 0 trên một chu kỳ, nên $\bar T=25$ °C. Trung bình 12 giờ ban ngày:

$$\bar T=25+\frac1{12}\int_0^{12}5\sin\frac{\pi t}{12}\,dt=25+\frac1{12}\cdot\frac{120}\pi=25+\frac{10}\pi\approx28.2\ \text{°C}.$$

</div>

## Giá trị hiệu dụng

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Giá trị hiệu dụng, RMS).** Giá trị hiệu dụng (root mean square) của $f$ trên $[a,b]$ là

$$f_{\text{rms}}=\sqrt{\frac1{b-a}\int_a^bf(x)^2\,dx} .$$

</div>

Lý do dùng bình phương: công suất toả nhiệt trên điện trở $R$ là $P=\tfrac{v^2}R$, tỉ lệ với bình phương điện áp. Điện áp xoay chiều có trung bình bằng 0 nhưng vẫn làm nóng bếp điện; giá trị hiệu dụng là điện áp một chiều cho cùng công suất trung bình.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Điện xoay chiều).** $v(t)=V_0\sin(\omega t)$, chu kỳ $T=\tfrac{2\pi}\omega$. Vì $\sin^2$ có trung bình $\tfrac12$ trên một chu kỳ (bài 05_04),

$$v_{\text{rms}}=\sqrt{\frac1T\int_0^TV_0^2\sin^2(\omega t)\,dt}=\frac{V_0}{\sqrt2}.$$

Lưới điện Việt Nam ghi 220 V là giá trị hiệu dụng; biên độ là $220\sqrt2\approx311$ V. Một bóng đèn sợi đốt 100 W dùng điện áp hiệu dụng 220 V có điện trở $R=\tfrac{220^2}{100}=484\ \Omega$.
</div>

## Ứng dụng

**Học máy: MSE, RMSE và kỳ vọng.** Sai số bình phương trung bình $\text{MSE}=\tfrac1n\sum(y_i-\hat y_i)^2$ là bản rời rạc của $\tfrac1{b-a}\int(f-\hat f)^2$, và RMSE là giá trị hiệu dụng của phần dư. Với biến ngẫu nhiên có mật độ $p$, $E[g(X)]=\int g(x)p(x)\,dx$ là "trung bình có trọng số"; phân phối đều trên $[a,b]$ ($p=\tfrac1{b-a}$) cho đúng định nghĩa 1.

**Kinh tế: tồn kho trung bình.** Kho nhận 600 sản phẩm đầu mỗi tháng (30 ngày), bán đều nên tồn kho $I(t)=600-20t$. Tồn kho trung bình là $\tfrac1{30}\int_0^{30}(600-20t)\,dt=300$ sản phẩm; chi phí lưu kho tính theo con số này.

**Vật lý: vận tốc trung bình.** Trung bình của vận tốc trên $[t_1,t_2]$ là $\tfrac{s(t_2)-s(t_1)}{t_2-t_1}$, đúng với định nghĩa vận tốc trung bình. Định lý 1 nói có thời điểm vận tốc tức thời bằng vận tốc trung bình (cùng kết luận với định lý Lagrange ở bài 02_05).

## Bài tập

**Cơ bản.**

1. Tính trung bình của $\sin x$ trên $[0,\pi]$.
2. Tính trung bình của $\tfrac1x$ trên $[1,e]$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\tfrac1\pi\cdot2=\tfrac2\pi\approx0.637$.
2. $\tfrac1{e-1}\approx0.582$.

</details>

**Trung bình.**

3. Tìm $c$ trong định lý 1 cho $f(x)=\sqrt x$ trên $[0,4]$.
4. Tính giá trị hiệu dụng của sóng răng cưa $f(t)=t$ trên $[0,1]$ và của sóng vuông nhận giá trị $\pm V$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\bar f=\tfrac14\cdot\tfrac23\cdot8=\tfrac43$, nên $\sqrt c=\tfrac43$, $c=\tfrac{16}9$.
4. $\sqrt{\int_0^1t^2\,dt}=\tfrac1{\sqrt3}\approx0.577$; sóng vuông có $f^2=V^2$ nên RMS bằng $V$.
{: start="3"}

</details>

**Nâng cao.**

5. Tính giá trị hiệu dụng của $f(t)=1+2\sin t$ trên $[0,2\pi]$. Vì sao không bằng $1+\tfrac2{\sqrt2}$?
6. Chứng minh $\lvert\bar f\rvert\le f_{\text{rms}}$ (gợi ý: $\int(f-\bar f)^2\ge0$). Khi nào dấu bằng xảy ra (với $f$ liên tục)?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $f^2=1+4\sin t+4\sin^2t$, trung bình $1+0+2=3$, RMS $\sqrt3\approx1.732$. Giá trị hiệu dụng không cộng tuyến tính: thành phần một chiều và xoay chiều cộng theo bình phương, $\sqrt{1^2+(\sqrt2)^2}$.
6. Khai triển $\tfrac1{b-a}\int(f-\bar f)^2=f_{\text{rms}}^2-\bar f^2\ge0$. Dấu bằng khi $f$ là hằng số (bài tập 6 bài 04_02). Đây là "phương sai = trung bình bình phương − bình phương trung bình".
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính giá trị trung bình của $f(x)=x e^{-x^2}$ trên $[0,2]$ và viết phương trình xác định điểm $c\in(0,2)$ trong định lý giá trị trung bình cho tích phân.
8. Tính giá trị trung bình và giá trị hiệu dụng (RMS) của $f(x)=\cos^2 x$ trên $[0,\pi]$.
9. Một điện áp chỉnh lưu toàn phần có dạng $v(t)=V_0\lvert\sin(\omega t)\rvert$. Tính giá trị trung bình và giá trị hiệu dụng trên $[0, \pi/\omega]$.
10. Cho $f(t)=A\sin(\omega t)+B\cos(2\omega t)$ trên một chu kỳ $[0, 2\pi/\omega]$. Chứng minh $f_{\text{rms}}=\sqrt{\dfrac{A^2+B^2}{2}}$.
11. Tính giá trị trung bình của khoảng cách từ một điểm chọn đều trên $[0,L]$ đến một đầu mút và đến trung điểm của đoạn.
12. Cho $f$ liên tục trên $[a,b]$ với $m=\min_{[a,b]} f$, $M=\max_{[a,b]} f$. Chứng minh bất đẳng thức phương sai $(f_{\text{rms}})^2 - (\bar{f})^2 \le \dfrac{(M-m)^2}{4}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $\bar{f}=\dfrac{1}{2}\int_0^2 x e^{-x^2}\,dx = \dfrac{1-e^{-4}}{4}$. Điểm $c\in(0,2)$ thoả $c e^{-c^2}=\dfrac{1-e^{-4}}{4}$.
8. $\bar{f}=\dfrac{1}{\pi}\int_0^\pi\cos^2 x\,dx = \dfrac{1}{2}$; $f_{\text{rms}}=\sqrt{\dfrac{1}{\pi}\int_0^\pi\cos^4 x\,dx} = \sqrt{\dfrac{3}{8}}=\dfrac{\sqrt{6}}{4}$.
9. $V_{\text{avg}}=\dfrac{\omega}{\pi}\int_0^{\pi/\omega} V_0\sin(\omega t)\,dt = \dfrac{2V_0}{\pi}$; $V_{\text{rms}}=\sqrt{\dfrac{\omega}{\pi}\int_0^{\pi/\omega} V_0^2\sin^2(\omega t)\,dt}=\dfrac{V_0}{\sqrt{2}}$.
10. Vì $\int_0^{2\pi/\omega}\sin(\omega t)\cos(2\omega t)\,dt=0$, giá trị bình phương trung bình bằng $\dfrac{A^2}{2}+\dfrac{B^2}{2}$, suy ra $f_{\text{rms}}=\sqrt{\dfrac{A^2+B^2}{2}}$.
11. Đến đầu mút: $\dfrac{1}{L}\int_0^L x\,dx = \dfrac{L}{2}$. Đến trung điểm: $\dfrac{1}{L}\int_0^L \left\lvert x-\dfrac{L}{2}\right\rvert dx = \dfrac{L}{4}$.
12. Từ $(M-f(x))(f(x)-m)\ge 0$, lấy trung bình trên $[a,b]$ thu được $(f_{\text{rms}})^2 - (\bar{f})^2 \le (M-\bar{f})(\bar{f}-m) \le \dfrac{(M-m)^2}{4}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Giá trị trung bình: $\bar f=\tfrac1{b-a}\int_a^bf$.
- Hàm liên tục đạt giá trị trung bình tại ít nhất một điểm $c$.
- Giá trị hiệu dụng: $f_{\text{rms}}=\sqrt{\tfrac1{b-a}\int f^2}$; với sóng sin, $V_0/\sqrt2$. Lưới 220 V có biên độ khoảng 311 V.
- $f_{\text{rms}}^2-\bar f^2\ge0$ là phương sai; MSE và RMSE là các trung bình loại này.
</div>
