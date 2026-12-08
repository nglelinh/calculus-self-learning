---
layout: post
title: "Tích phân xác định và tính chất"
chapter: '04'
order: 2
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Định nghĩa tích phân xác định là giới hạn của tổng Riemann, các lớp hàm khả tích, và các tính chất tuyến tính, cộng khoảng, so sánh, đối xứng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu định nghĩa tích phân xác định qua tổng Riemann;
- biết hàm liên tục và hàm đơn điệu trên đoạn là khả tích, và có hàm bị chặn không khả tích;
- dùng tính tuyến tính, cộng khoảng, so sánh và đối xứng để tính hoặc ước lượng tích phân;
- phân biệt độ dời và quãng đường đi được.

</div>

## Vì sao cần bài này

Ở bài 04_01, tổng Riemann của $x^2$ trên $[0,1]$ tiến về $1/3$ với cả ba kiểu điểm mẫu. Ta muốn một định nghĩa không phụ thuộc vào cách chia và cách chọn điểm mẫu, và các quy tắc tính toán để không phải lấy giới hạn của tổng mỗi lần.

## Định nghĩa

Với phân hoạch $P$, gọi $\lVert P\rVert=\max_i\Delta x_i$ là độ mịn (bước lớn nhất) của $P$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích phân xác định).** Hàm $f$ xác định trên $[a,b]$ gọi là khả tích (Riemann) nếu có số $I$ sao cho: với mọi $\varepsilon>0$ có $\delta>0$ để mọi tổng Riemann với $\lVert P\rVert<\delta$, bất kể chọn điểm mẫu thế nào, đều thoả $\left\lvert\sum f(\xi_i)\Delta x_i-I\right\rvert<\varepsilon$. Khi đó

$$\int_a^b f(x)\,dx=I=\lim_{\lVert P\rVert\to0}\sum_{i=1}^n f(\xi_i)\,\Delta x_i .$$

</div>

Ký hiệu $\int$ là chữ S kéo dài (sum), $dx$ nhắc đến $\Delta x$. Biến $x$ là biến câm: $\int_a^bf(x)\,dx=\int_a^bf(t)\,dt$.

Quy ước: $\int_a^af=0$ và $\int_b^af=-\int_a^bf$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hàm khả tích).** Trên đoạn $[a,b]$:

1. hàm liên tục thì khả tích;
2. hàm đơn điệu thì khả tích;
3. hàm bị chặn, chỉ có hữu hạn điểm gián đoạn thì khả tích, và giá trị tại hữu hạn điểm không ảnh hưởng đến tích phân.

Hàm khả tích thì bị chặn.
</div>

Chứng minh phần 1 dùng tính liên tục đều (bài 01_06) và để trong phần đọc thêm. Phần 2 với phân hoạch đều được suy ra từ định lý 1 bài 04_01: mọi tổng Riemann nằm giữa $L_n$ và $R_n$, hai tổng này cách nhau $\lvert f(b)-f(a)\rvert(b-a)/n\to0$.

<div class="content-box warning-box textbook-block" markdown="1">
**Hàm bị chặn nhưng không khả tích.** Hàm Dirichlet $D(x)=1$ nếu $x$ hữu tỉ, $D(x)=0$ nếu $x$ vô tỉ. Trên $[0,1]$, mọi đoạn con đều chứa cả số hữu tỉ lẫn vô tỉ. Chọn mọi $\xi_i$ hữu tỉ thì tổng Riemann bằng 1; chọn mọi $\xi_i$ vô tỉ thì bằng 0. Không có giới hạn chung, nên $D$ không khả tích Riemann.
</div>

## Tính chất

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính chất của tích phân).** Cho $f,g$ khả tích trên các đoạn liên quan, $c$ là hằng số.

1. Tuyến tính: $\int_a^b(f+g)=\int_a^bf+\int_a^bg$ và $\int_a^bcf=c\int_a^bf$.
2. Cộng khoảng: $\int_a^bf=\int_a^cf+\int_c^bf$ với mọi $a,b,c$ (khi các tích phân tồn tại).
3. So sánh: nếu $f\le g$ trên $[a,b]$ ($a<b$) thì $\int_a^bf\le\int_a^bg$.
4. Chặn: nếu $m\le f\le M$ trên $[a,b]$ thì $m(b-a)\le\int_a^bf\le M(b-a)$.
5. $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (1, 3, 4).** Với cùng phân hoạch và điểm mẫu, $\sum(f+g)(\xi_i)\Delta x_i=\sum f(\xi_i)\Delta x_i+\sum g(\xi_i)\Delta x_i$ và $\sum cf(\xi_i)\Delta x_i=c\sum f(\xi_i)\Delta x_i$. Cho $\lVert P\rVert\to0$ được (1). Nếu $f\le g$ thì mọi tổng Riemann của $f$ không lớn hơn tổng tương ứng của $g$; qua giới hạn giữ nguyên dấu $\le$, được (3). Áp dụng (3) cho $m\le f\le M$ và dùng $\int_a^bm\,dx=m(b-a)$ được (4).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Đối xứng).** Cho $f$ khả tích trên $[-a,a]$.

- Nếu $f$ lẻ thì $\int_{-a}^af=0$.
- Nếu $f$ chẵn thì $\int_{-a}^af=2\int_0^af$.
</div>

Lý do: với phân hoạch đối xứng qua 0 và điểm mẫu đối xứng, các số hạng của tổng Riemann ở hai bên triệt tiêu nhau (hàm lẻ) hoặc bằng nhau (hàm chẵn).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính bằng hình học).**

- $\int_0^2(2x+1)\,dx$ là diện tích hình thang có hai đáy $f(0)=1$, $f(2)=5$, cao 2: bằng $\dfrac{1+5}2\cdot2=6$.
- $\int_{-2}^2\sqrt{4-x^2}\,dx$ là diện tích nửa hình tròn bán kính 2: bằng $2\pi$.
- $\int_{-1}^1x^3\,dx=0$ vì $x^3$ lẻ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng tính tuyến tính).** Biết $\int_0^1x^2\,dx=\tfrac13$ và $\int_0^1x\,dx=\tfrac12$ (bài 04_01). Khi đó

$$\int_0^1(3x^2-2x+5)\,dx=3\cdot\tfrac13-2\cdot\tfrac12+5\cdot1=5 .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ước lượng).** Trên $[0,1]$, $e^{-1}\le e^{-x^2}\le1$, nên

$$0.367\approx e^{-1}\le\int_0^1e^{-x^2}\,dx\le1 .$$

Tích phân này không tính được bằng hàm sơ cấp; giá trị gần đúng $0.7468$ (bài 04_05).
</div>

## Ứng dụng

**Vật lý: độ dời và quãng đường.** Vật chuyển động thẳng với vận tốc $v(t)=t-2$ (m/s), $0\le t\le4$. Độ dời là $\int_0^4v\,dt$: hai tam giác diện tích $2$ (dưới trục, $0\le t\le2$) và $2$ (trên trục), nên độ dời bằng $-2+2=0$: vật quay về chỗ cũ. Quãng đường đi được là $\int_0^4\lvert v\rvert\,dt=4$ m.

**Học máy và xác suất: hàm mật độ.** Một biến ngẫu nhiên liên tục $X$ có hàm mật độ $p(x)\ge0$ với $\int_{-\infty}^{\infty}p=1$, và $P(a\le X\le b)=\int_a^bp(x)\,dx$. Ví dụ $X$ phân phối đều trên $[0,10]$ có $p=0.1$ trên $[0,10]$, nên $P(2\le X\le5)=0.1\cdot3=0.3$. Tính cộng khoảng ứng với cộng xác suất của các khoảng rời nhau.

**Kinh tế.** Tổng doanh thu từ thời điểm $t=a$ đến $t=b$ khi biết tốc độ doanh thu $r(t)$ (đồng/ngày) là $\int_a^br(t)\,dt$; tính cộng khoảng cho phép cộng doanh thu theo từng quý.

## Bài tập

**Cơ bản.**

1. Tính $\int_0^3\lvert x-1\rvert\,dx$ bằng hình học.
2. Biết $\int_0^2f=3$ và $\int_0^5f=7$. Tính $\int_2^5f$ và $\int_5^22f$.

<details markdown="1">
<summary>Đáp án</summary>

1. Hai tam giác: diện tích $\tfrac12\cdot1\cdot1+\tfrac12\cdot2\cdot2=2.5$.
2. $\int_2^5f=7-3=4$; $\int_5^22f=-2\cdot4=-8$.

</details>

**Trung bình.**

3. Chứng minh $\dfrac12\le\int_1^2\dfrac{dx}x\le1$.
4. Tính $\int_{-\pi}^{\pi}x^2\sin x\,dx$ và $\int_{-1}^1(x^5+3)\,dx$ không cần tính nguyên hàm.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Trên $[1,2]$, $\tfrac12\le\tfrac1x\le1$; dùng tính chất chặn với $b-a=1$. (Giá trị đúng $\ln2\approx0.693$.)
4. $x^2\sin x$ lẻ nên tích phân bằng 0. $\int_{-1}^1x^5=0$, $\int_{-1}^13=6$, tổng bằng 6.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$ (giả sử $f$ và $\lvert f\rvert$ khả tích).
6. Cho $f$ liên tục, $f\ge0$ trên $[a,b]$ và $\int_a^bf=0$. Chứng minh $f\equiv0$ trên $[a,b]$. Kết luận còn đúng nếu bỏ giả thiết liên tục không?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $-\lvert f\rvert\le f\le\lvert f\rvert$, dùng so sánh.
6. Nếu $f(c)>0$ thì do liên tục có đoạn $[c-\delta,c+\delta]\cap[a,b]$ (độ dài $\ell>0$) trên đó $f\ge f(c)/2$; cộng khoảng và so sánh cho $\int_a^bf\ge\ell f(c)/2>0$. Bỏ liên tục thì sai: hàm bằng 1 tại một điểm và 0 ở nơi khác có tích phân 0.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính $\displaystyle\int_{-2}^{2} \left(x^3\cos x + \sqrt{4-x^2}\right)\,dx$ dựa vào tính chất chẵn lẻ và ý nghĩa hình học.
8. Chứng minh bất đẳng thức: $\dfrac{1}{2} \le \displaystyle\int_0^1 \frac{dx}{\sqrt{4-x^2+x^4}} \le \frac{2}{\sqrt{15}}$.
9. Không tính tích phân, hãy so sánh $I_1=\displaystyle\int_0^1 e^{-x^2}\,dx$ và $I_2=\displaystyle\int_0^1 e^{-x^3}\,dx$.
10. Cho $f, g$ liên tục trên $[a,b]$. Chứng minh bất đẳng thức Cauchy–Schwarz:
$$\left(\int_a^b f(x)g(x)\,dx\right)^2 \le \left(\int_a^b f(x)^2\,dx\right)\left(\int_a^b g(x)^2\,dx\right)$$
bằng cách xét $P(t)=\displaystyle\int_a^b \big(f(x)+t\,g(x)\big)^2\,dx \ge 0$ với mọi $t\in\mathbb{R}$.
11. Chứng minh $\displaystyle\lim_{n\to\infty}\int_0^1 \frac{x^n}{1+x}\,dx = 0$ bằng tính chất so sánh tích phân.
12. Cho $f$ liên tục trên $\mathbb{R}$ thoả mãn $f(x)+f(1-x)=1$ với mọi $x$. Tính $\displaystyle\int_0^1 f(x)\,dx$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Hàm $x^3\cos x$ lẻ trên $[-2,2]$ nên tích phân bằng $0$; $\int_{-2}^2\sqrt{4-x^2}\,dx$ là diện tích nửa hình tròn bán kính $2$, bằng $2\pi$.
8. Trên $[0,1]$, $0\le x^2(1-x^2)\le \dfrac{1}{4}$, suy ra $\dfrac{15}{4}\le 4-x^2+x^4\le 4$. Lấy nghịch đảo căn bậc hai rồi tích phân trên $[0,1]$ được $\dfrac{1}{2}\le I\le \dfrac{2}{\sqrt{15}}$.
9. Trên $(0,1)$, $x^2 > x^3$ nên $e^{-x^2} < e^{-x^3}$, do đó $I_1 < I_2$.
10. Khai triển $P(t)=At^2+2Bt+C\ge 0$ với $A=\int_a^b g^2\,dx$, $B=\int_a^b fg\,dx$, $C=\int_a^b f^2\,dx$. Nếu $A=0$ thì $g\equiv 0$ nên $B=0$; nếu $A>0$ thì biệt thức $\Delta'=B^2-AC\le 0$.
11. Trên $[0,1]$, $0\le \dfrac{x^n}{1+x}\le x^n$, suy ra $0\le \int_0^1 \dfrac{x^n}{1+x}\,dx \le \int_0^1 x^n\,dx = \dfrac{1}{n+1}\to 0$.
12. Đặt $I=\int_0^1 f(x)\,dx = \int_0^1 f(1-x)\,dx$. Cộng lại: $2I=\int_0^1 [f(x)+f(1-x)]\,dx = 1$, nên $I=\dfrac{1}{2}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\int_a^bf=\lim_{\lVert P\rVert\to0}\sum f(\xi_i)\Delta x_i$, giới hạn không phụ thuộc cách chọn điểm mẫu.
- Hàm liên tục, hàm đơn điệu, hàm bị chặn có hữu hạn điểm gián đoạn đều khả tích. Hàm Dirichlet không khả tích.
- Tính chất: tuyến tính, cộng khoảng, so sánh, chặn $m(b-a)\le\int\le M(b-a)$, $\lvert\int f\rvert\le\int\lvert f\rvert$.
- Hàm lẻ trên $[-a,a]$ có tích phân 0; hàm chẵn có tích phân gấp đôi trên $[0,a]$.
- Tích phân của vận tốc là độ dời; tích phân của tốc độ $\lvert v\rvert$ là quãng đường.
</div>
