---
layout: post
title: "Diện tích và tổng Riemann"
chapter: '04'
order: 1
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Xấp xỉ diện tích dưới đồ thị bằng các hình chữ nhật (tổng trái, phải, giữa) và quan sát tổng hội tụ khi số hình chữ nhật tăng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- chia đoạn $[a,b]$ và lập tổng Riemann trái, phải, giữa của một hàm;
- tính tổng Riemann bằng công thức tổng $\sum i$, $\sum i^2$ và lấy giới hạn khi $n\to\infty$;
- chặn diện tích của hàm đơn điệu giữa tổng trái và tổng phải, và chọn $n$ để đạt độ chính xác cho trước;
- tính xấp xỉ quãng đường từ bảng vận tốc và tổng chi phí từ chi phí biên.

</div>

## Vì sao cần bài này

Đồng hồ tốc độ của một ô tô được ghi lại mỗi 10 giây. Xe đi được bao xa trong 50 giây? Nếu vận tốc không đổi thì quãng đường là vận tốc nhân thời gian. Vận tốc thay đổi, nên ta chia thời gian thành các khoảng ngắn, coi vận tốc gần như không đổi trên mỗi khoảng, rồi cộng lại. Trên đồ thị vận tốc, mỗi tích "vận tốc × thời gian" là diện tích một hình chữ nhật. Quãng đường là diện tích dưới đồ thị.

Đạo hàm trả lời câu hỏi "thay đổi nhanh bao nhiêu". Tích phân trả lời câu hỏi ngược lại: "cộng dồn được bao nhiêu".

## Phân hoạch và tổng Riemann

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân hoạch, tổng Riemann).** Một phân hoạch của $[a,b]$ là dãy điểm $a=x_0<x_1<\dots<x_n=b$. Đặt $\Delta x_i=x_i-x_{i-1}$. Chọn điểm mẫu $\xi_i\in[x_{i-1},x_i]$. Tổng

$$S=\sum_{i=1}^n f(\xi_i)\,\Delta x_i$$

gọi là tổng Riemann của $f$ ứng với phân hoạch và các điểm mẫu đó.
</div>

Thường dùng phân hoạch đều: $\Delta x=\dfrac{b-a}n$, $x_i=a+i\Delta x$. Ba cách chọn điểm mẫu hay gặp:

- tổng trái $L_n$: $\xi_i=x_{i-1}$;
- tổng phải $R_n$: $\xi_i=x_i$;
- tổng giữa $M_n$: $\xi_i=\dfrac{x_{i-1}+x_i}2$.

Khi $f\ge0$, mỗi số hạng $f(\xi_i)\Delta x_i$ là diện tích một hình chữ nhật cao $f(\xi_i)$, rộng $\Delta x_i$. Nếu $f$ có chỗ âm, các số hạng đó mang dấu âm: tổng Riemann đo "diện tích có dấu".

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Xấp xỉ diện tích dưới $y=x^2$ trên $[0,1]$ với $n=4$.

$\Delta x=0.25$, các điểm chia $0,\ 0.25,\ 0.5,\ 0.75,\ 1$.

- $L_4=0.25\,(0^2+0.25^2+0.5^2+0.75^2)=\dfrac{0+1+4+9}{64}=0.21875$.
- $R_4=0.25\,(0.25^2+0.5^2+0.75^2+1^2)=\dfrac{1+4+9+16}{64}=0.46875$.
- $M_4=0.25\,(0.125^2+0.375^2+0.625^2+0.875^2)=\dfrac{1+9+25+49}{256}=0.328125$.

Tăng $n$:

| $n$ | $L_n$ | $R_n$ | $M_n$ |
|---|---|---|---|
| 4 | 0.21875 | 0.46875 | 0.328125 |
| 10 | 0.285 | 0.385 | 0.3325 |
| 100 | 0.32835 | 0.33835 | 0.333325 |

Cả ba cột tiến về $1/3$. Tổng giữa chính xác hơn hẳn với cùng $n$.
</div>

{% include interactive-frame.html path="interactives/chapter04/riemann-sum.html" title="Tổng Riemann" description="Chọn hàm, số đoạn n và kiểu điểm mẫu; so tổng với tích phân đúng." height="720px" %}

## Tính giới hạn bằng công thức tổng

Cần hai công thức (chứng minh bằng quy nạp, bài 00_04):

$$\sum_{i=1}^n i=\frac{n(n+1)}2,\qquad \sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}6 .$$

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính chính xác diện tích dưới $y=x^2$ trên $[0,1]$.

Với $x_i=i/n$:

$$R_n=\sum_{i=1}^n\left(\frac in\right)^2\frac1n=\frac1{n^3}\cdot\frac{n(n+1)(2n+1)}6=\frac{(n+1)(2n+1)}{6n^2}\ \longrightarrow\ \frac26=\frac13 .$$

Tương tự $L_n=\dfrac{(n-1)(2n-1)}{6n^2}\to\dfrac13$. Diện tích bằng $\dfrac13$.
</div>

## Hàm đơn điệu: chặn trên và chặn dưới

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Giả sử $f$ tăng trên $[a,b]$ và $A$ là diện tích có dấu dưới đồ thị. Với phân hoạch đều $n$ đoạn,

$$L_n\le A\le R_n,\qquad R_n-L_n=\frac{\bigl(f(b)-f(a)\bigr)(b-a)}n .$$

Với $f$ giảm, đổi vai trò $L_n$ và $R_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Trên $[x_{i-1},x_i]$ ta có $f(x_{i-1})\le f(x)\le f(x_i)$, nên vùng dưới đồ thị trên đoạn này chứa hình chữ nhật cao $f(x_{i-1})$ và nằm trong hình chữ nhật cao $f(x_i)$. Cộng lại được $L_n\le A\le R_n$. Hiệu

$$R_n-L_n=\Delta x\sum_{i=1}^n\bigl(f(x_i)-f(x_{i-1})\bigr)=\Delta x\,\bigl(f(x_n)-f(x_0)\bigr)=\frac{b-a}n\bigl(f(b)-f(a)\bigr)$$

vì tổng là tổng lồng nhau (telescoping).
</div>

Hệ quả: với hàm đơn điệu, sai số của $L_n$ hay $R_n$ không quá $\dfrac{\lvert f(b)-f(a)\rvert(b-a)}n$, giảm như $1/n$.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Quãng đường từ bảng vận tốc).** Vận tốc ô tô (m/s):

| $t$ (s) | 0 | 10 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|
| $v$ (m/s) | 0 | 6 | 10 | 13 | 15 | 16 |

Với $\Delta t=10$: $L_5=10(0+6+10+13+15)=440$ m, $R_5=10(6+10+13+15+16)=600$ m. Xe tăng tốc suốt (giả sử $v$ tăng), nên theo định lý 1 quãng đường thật nằm giữa 440 m và 600 m. Trung bình hai tổng cho ước lượng 520 m (đây là quy tắc hình thang, bài 04_05).
</div>

## Video ngắn

{% include reel.html src="riemann-sums.mp4" caption="Tổng Riemann trái, phải, giữa của x² trên [0, 2] với n từ 4 tới 2048, hội tụ về 8/3; quy tắc hình thang và Simpson (hai sai số triệt tiêu), tính đúng giới hạn 8/3 bằng tổng bình phương, diện tích có dấu với f(x) = x² − 1, và điểm lấy mẫu bất kỳ vẫn bị kẹp giữa tổng trái và tổng phải (video không lời, khoảng 3 phút 8 giây)." %}

## Ứng dụng

**Vật lý.** Ví dụ 3: quãng đường là "diện tích" dưới đồ thị vận tốc. Tương tự, điện lượng là diện tích dưới đồ thị cường độ dòng điện, công là diện tích dưới đồ thị lực theo quãng đường.

**Kinh tế: tổng chi phí từ chi phí biên.** Chi phí biên của một xưởng là $C\'(q)=50-0.2q$ (nghìn đồng/sản phẩm) với $0\le q\le100$. Chi phí tăng thêm khi sản xuất từ 0 đến 100 sản phẩm xấp xỉ bằng tổng giữa với $n=4$, $\Delta q=25$: các điểm giữa $12.5,\ 37.5,\ 62.5,\ 87.5$ cho

$$M_4=25\,(47.5+42.5+37.5+32.5)=4000\ \text{nghìn đồng}.$$

Với hàm bậc nhất, tổng giữa cho đúng giá trị thật (bài tập 5).

**Học máy.** Diện tích dưới đường cong ROC (AUC) đo chất lượng một bộ phân loại. Đường cong chỉ biết tại vài điểm, nên AUC được tính bằng một tổng kiểu Riemann (quy tắc hình thang, bài 04_05).

## Bài tập

**Cơ bản.**

1. Tính $L_4$, $R_4$ cho $f(x)=x^3$ trên $[0,2]$. Diện tích thật bằng 4; giá trị này có nằm giữa hai tổng không?
2. Tính $R_n$ cho $f(x)=x$ trên $[0,1]$ và lấy giới hạn.

<details markdown="1">
<summary>Đáp án</summary>

1. $\Delta x=0.5$. $L_4=0.5(0+0.125+1+3.375)=2.25$, $R_4=0.5(0.125+1+3.375+8)=6.25$. Có: $2.25\le4\le6.25$, vì $x^3$ tăng.
2. $R_n=\dfrac1{n^2}\cdot\dfrac{n(n+1)}2=\dfrac{n+1}{2n}\to\dfrac12$ (diện tích tam giác).

</details>

**Trung bình.**

3. Với $f(x)=x^2$ trên $[0,1]$, cần $n$ bao nhiêu để $R_n-L_n<0.01$?
4. Viết giới hạn $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac1n\sqrt{\frac in}$ dưới dạng diện tích dưới một đồ thị và đoán giá trị (sẽ tính được ở bài 04_03).
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $R_n-L_n=\dfrac{(1-0)(1-0)}n=\dfrac1n<0.01$ khi $n\ge101$.
4. Là $R_n$ của $f(x)=\sqrt x$ trên $[0,1]$. Giá trị $\tfrac23$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh với $f(x)=px+q$, tổng giữa $M_n$ bằng diện tích thật với mọi $n$.
6. Chứng minh $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac{n}{n^2+i^2}$ là diện tích dưới $y=\dfrac1{1+x^2}$ trên $[0,1]$. (Giá trị là $\pi/4$, bài 04_03.)
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Trên mỗi đoạn con, hình thang dưới đường thẳng có diện tích $\Delta x\cdot\dfrac{f(x_{i-1})+f(x_i)}2=\Delta x\,f(\text{điểm giữa})$ vì $f$ tuyến tính.
6. $\dfrac{n}{n^2+i^2}=\dfrac1n\cdot\dfrac1{1+(i/n)^2}$: đây là $R_n$ của $\dfrac1{1+x^2}$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính $\displaystyle\lim_{n\to\infty}\frac{1}{n^4}\sum_{i=1}^n i^3$ bằng cách đưa về tổng Riemann của $f(x)=x^3$ trên $[0,1]$.
8. Với $f(x)=e^x$ trên $[0,1]$ và phân hoạch đều $n$ đoạn, hãy viết công thức tường minh cho tổng phải $R_n$ (dùng tổng cấp số nhân) và tính $\displaystyle\lim_{n\to\infty} R_n$.
9. Biểu diễn giới hạn $\displaystyle\lim_{n\to\infty}\sum_{i=1}^{n-1}\frac{1}{\sqrt{n^2-i^2}}$ dưới dạng tích phân xác định trên $[0,1]$ và nêu ý nghĩa hình học.
10. Cho $f(x)=x^2$ trên $[0,1]$ với phân hoạch đều $n$ đoạn. Chứng minh $M_n < \dfrac{1}{3} < T_n$, trong đó $T_n=\dfrac{L_n+R_n}{2}$ là tổng hình thang, và tính hiệu $T_n - M_n$ theo $n$.
11. Tính $\displaystyle\lim_{n\to\infty}\frac{1}{n}\sum_{i=1}^n \sin\frac{i\pi}{n}$ bằng cách đưa về diện tích dưới đồ thị trên $[0,1]$.
12. Áp dụng tính đơn điệu của $f(x)=\dfrac{1}{1+x}$ trên $[0,1]$ để chứng minh bất đẳng thức:
$$\frac{1}{n+1}+\frac{1}{n+2}+\dots+\frac{1}{2n} < \ln 2 < \frac{1}{n}+\frac{1}{n+1}+\dots+\frac{1}{2n-1}.$$
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Viết $\dfrac{1}{n^4}\sum_{i=1}^n i^3 = \dfrac{1}{n}\sum_{i=1}^n \left(\dfrac{i}{n}\right)^3 = R_n$. Khi $n\to\infty$, giới hạn bằng $\int_0^1 x^3\,dx = \dfrac{1}{4}$. (Kiểm tra trực tiếp bằng $\sum_{i=1}^n i^3 = \dfrac{n^2(n+1)^2}{4}$ cũng cho $\dfrac{1}{4}$.)
8. $\Delta x=\dfrac{1}{n}$, $R_n=\dfrac{1}{n}\sum_{i=1}^n e^{i/n}=\dfrac{1}{n}\cdot\dfrac{e^{1/n}(e-1)}{e^{1/n}-1}$. Khi $n\to\infty$, $n(e^{1/n}-1)\to 1$ và $e^{1/n}\to 1$, nên $R_n\to e-1$.
9. Rút $\dfrac{1}{n}$ ra ngoài: $\dfrac{1}{n}\sum_{i=1}^{n-1}\dfrac{1}{\sqrt{1-(i/n)^2}}\to \int_0^1 \dfrac{dx}{\sqrt{1-x^2}}=\dfrac{\pi}{2}$ (diện tích góc phần tư hình tròn đơn vị nhân đôi, hoặc $\arcsin 1$).
10. Ta có $T_n=\dfrac{1}{3}+\dfrac{1}{6n^2}$ và $M_n=\dfrac{1}{n}\sum_{i=1}^n\left(\dfrac{i-1/2}{n}\right)^2=\dfrac{1}{3}-\dfrac{1}{12n^2}$. Do đó $M_n < \dfrac{1}{3} < T_n$ và $T_n-M_n=\dfrac{1}{4n^2}$.
11. Tổng đã cho là $R_n$ của $f(x)=\sin(\pi x)$ trên $[0,1]$, nên giới hạn bằng $\int_0^1 \sin(\pi x)\,dx = \dfrac{2}{\pi}$.
12. Vì $f(x)=\dfrac{1}{1+x}$ giảm trên $[0,1]$, ta có $R_n < \int_0^1 \dfrac{dx}{1+x} = \ln 2 < L_n$, với $R_n = \sum_{i=1}^n \dfrac{1}{n+i}$ và $L_n = \sum_{i=0}^{n-1} \dfrac{1}{n+i}$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Tính giới hạn dãy tổng qua tích phân xác định

Trong Demidovich (Chương 5, §2, bài 1520+), khi gặp giới hạn có dạng tổng $n$ số hạng, ta rút $\dfrac{1}{n}$ ra ngoài để đưa về tổng Riemann trên $[0, 1]$:
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n f\!\left(\frac{k}{n}\right) = \int_0^1 f(x)\,dx.$$

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Tính $\lim_{n\to\infty}\left(\dfrac{1}{n+1} + \dfrac{1}{n+2} + \dots + \dfrac{1}{2n}\right)$.

Chia tử và mẫu mỗi số hạng cho $n$:
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n \frac{1}{1 + \tfrac{k}{n}} = \int_0^1 \frac{dx}{1 + x} = \Big[\ln(1+x)\Big]_0^1 = \ln 2.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tổng Riemann $\sum f(\xi_i)\Delta x_i$ xấp xỉ diện tích có dấu dưới đồ thị.
- Tổng trái, phải, giữa ứng với ba cách chọn điểm mẫu; tổng giữa thường chính xác hơn.
- Với phân hoạch đều, công thức $\sum i$, $\sum i^2$ cho phép tính $R_n$ và lấy giới hạn.
- Hàm đơn điệu: diện tích nằm giữa $L_n$ và $R_n$, hai tổng cách nhau $\lvert f(b)-f(a)\rvert(b-a)/n$.
- Quãng đường, điện lượng, tổng chi phí đều là "diện tích" dưới đồ thị tốc độ thay đổi.
</div>
