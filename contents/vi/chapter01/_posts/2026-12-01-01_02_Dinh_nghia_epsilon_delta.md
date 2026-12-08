---
layout: post
title: "Định nghĩa ε–δ của giới hạn"
chapter: '01'
order: 2
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Định nghĩa chính xác của giới hạn, cách chọn δ theo ε cho hàm bậc nhất và bậc hai, tính duy nhất của giới hạn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định nghĩa ε–δ của $\lim_{x\to a}f(x)=L$ và giải thích nó bằng hình ảnh dải ngang, dải dọc;
- chứng minh giới hạn của hàm bậc nhất, bậc hai và hàm hữu tỉ đơn giản bằng cách chọn δ theo ε;
- chứng minh giới hạn (nếu có) là duy nhất;
- chứng minh một giới hạn không tồn tại bằng phủ định định nghĩa.

</div>

## Vì sao cần bài này

Cảm biến nhiệt PT100 có điện trở $R(T)=100(1+0{,}00385\,T)$ ôm khi nhiệt độ là $T$ (°C). Một mạch đo cần $R$ lệch khỏi $R(25)$ không quá $0{,}1\,\Omega$. Hỏi phải giữ nhiệt độ trong khoảng nào quanh 25°C?

$$
\lvert R(T)-R(25)\rvert=0{,}385\,\lvert T-25\rvert<0{,}1\iff\lvert T-25\rvert<\frac{0{,}1}{0{,}385}\approx0{,}26 .
$$

Sai số đầu ra cho phép là $\varepsilon=0{,}1$, dung sai đầu vào tìm được là $\delta\approx0{,}26$. Định nghĩa giới hạn đòi hỏi làm được việc này với *mọi* $\varepsilon>0$, dù nhỏ đến đâu.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn).** Cho $f$ xác định trên một khoảng mở chứa $a$, có thể trừ điểm $a$. Ta nói $f$ có giới hạn $L$ khi $x$ tiến tới $a$, viết $\lim_{x\to a}f(x)=L$, nếu

$$\forall\varepsilon>0\ \ \exists\delta>0\ \ \forall x:\quad 0<\lvert x-a\rvert<\delta\ \Rightarrow\ \lvert f(x)-L\rvert<\varepsilon .$$

</div>

Hình ảnh: vẽ dải ngang $(L-\varepsilon,L+\varepsilon)$ quanh $L$. Phải tìm được một dải dọc $(a-\delta,a+\delta)$ quanh $a$ sao cho phần đồ thị nằm trong dải dọc (bỏ điểm $x=a$) nằm gọn trong dải ngang. Đối thủ chọn $\varepsilon$, ta đáp lại bằng $\delta$. Điều kiện $0<\lvert x-a\rvert$ loại điểm $x=a$, đúng với ý "không quan tâm $f(a)$".

## Chọn δ theo ε

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Chứng minh $\lim_{x\to3}(2x+1)=7$.

*Nháp.* $\lvert(2x+1)-7\rvert=2\lvert x-3\rvert$. Muốn nó nhỏ hơn $\varepsilon$ thì cần $\lvert x-3\rvert<\varepsilon/2$.

*Chứng minh.* Cho $\varepsilon>0$, chọn $\delta=\varepsilon/2$. Nếu $0<\lvert x-3\rvert<\delta$ thì $\lvert(2x+1)-7\rvert=2\lvert x-3\rvert<2\delta=\varepsilon$.

Với $\varepsilon=0{,}01$: $\delta=0{,}005$. Hàm bậc nhất $mx+b$ ($m\ne0$) luôn cho $\delta=\varepsilon/\lvert m\rvert$: hệ số góc càng lớn thì dải dọc càng phải hẹp.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Chứng minh $\lim_{x\to3}x^2=9$.

*Nháp.* $\lvert x^2-9\rvert=\lvert x-3\rvert\,\lvert x+3\rvert$. Thừa số $\lvert x+3\rvert$ thay đổi theo $x$, nên ta chặn nó trước. Nếu $\lvert x-3\rvert<1$ thì $2<x<4$, nên $\lvert x+3\rvert<7$. Khi đó $\lvert x^2-9\rvert<7\lvert x-3\rvert$, chỉ cần $\lvert x-3\rvert<\varepsilon/7$.

*Chứng minh.* Cho $\varepsilon>0$, chọn $\delta=\min\left(1,\tfrac\varepsilon7\right)$. Nếu $0<\lvert x-3\rvert<\delta$ thì $\lvert x-3\rvert<1$ nên $\lvert x+3\rvert<7$, và

$$\lvert x^2-9\rvert=\lvert x-3\rvert\,\lvert x+3\rvert<\frac{\varepsilon}7\cdot7=\varepsilon .$$

Với $\varepsilon=0{,}01$: $\delta\approx0{,}00143$. Kiểm tra $x=3{,}0014$: $x^2=9{,}00840196$, sai lệch $0{,}0084<0{,}01$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Chứng minh $\lim_{x\to1}\dfrac{x^2-1}{x-1}=2$.

Với $x\ne1$, $\dfrac{x^2-1}{x-1}-2=(x+1)-2=x-1$. Cho $\varepsilon>0$, chọn $\delta=\varepsilon$. Nếu $0<\lvert x-1\rvert<\delta$ thì sai lệch bằng $\lvert x-1\rvert<\varepsilon$. Điều kiện $x\ne1$ (từ $0<\lvert x-1\rvert$) là thứ cho phép rút gọn. Đây cũng chính là chứng minh của Định lý 1 bài 01_01 trong trường hợp này.
</div>

## Tính duy nhất

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Giới hạn là duy nhất).** Nếu $\lim_{x\to a}f(x)=L$ và $\lim_{x\to a}f(x)=M$ thì $L=M$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $L\ne M$. Đặt $\varepsilon=\tfrac{\lvert L-M\rvert}2>0$. Có $\delta_1$ sao cho $0<\lvert x-a\rvert<\delta_1\Rightarrow\lvert f(x)-L\rvert<\varepsilon$, và $\delta_2$ sao cho $0<\lvert x-a\rvert<\delta_2\Rightarrow\lvert f(x)-M\rvert<\varepsilon$. Lấy $x$ với $0<\lvert x-a\rvert<\min(\delta_1,\delta_2)$. Theo bất đẳng thức tam giác,

$$\lvert L-M\rvert\le\lvert L-f(x)\rvert+\lvert f(x)-M\rvert<2\varepsilon=\lvert L-M\rvert,$$

mâu thuẫn.
</div>

## Chứng minh giới hạn không tồn tại

Phủ định Định nghĩa 1 (bài 00_04): $\lim_{x\to a}f(x)\ne L$ khi

$$\exists\varepsilon>0\ \ \forall\delta>0\ \ \exists x:\ 0<\lvert x-a\rvert<\delta\ \text{và}\ \lvert f(x)-L\rvert\ge\varepsilon .$$

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Hàm dấu $\operatorname{sgn}x$ ($1$ khi $x>0$, $-1$ khi $x<0$, $0$ khi $x=0$) không có giới hạn tại 0.

Giả sử giới hạn là $L$. Chọn $\varepsilon=1$. Với mọi $\delta>0$, hai điểm $x=\pm\tfrac\delta2$ đều thoả $0<\lvert x\rvert<\delta$, với giá trị $1$ và $-1$. Nếu cả hai cách $L$ dưới 1 thì $2=\lvert1-(-1)\rvert\le\lvert1-L\rvert+\lvert L+1\rvert<2$, vô lý. Vậy ít nhất một điểm có $\lvert f(x)-L\rvert\ge1$.
</div>

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta.html" title="Tìm δ cho một ε" description="Thu nhỏ ε và xem δ lớn nhất có thể chọn." height="760px" %}

## Video ngắn

{% include reel.html src="epsilon-delta-game.mp4" caption="Trò chơi ε–δ với x² tại 2: mỗi vòng ε nhỏ hơn, δ co theo; hàm nhảy thì không δ nào thắng; hàm có lỗ thủng (x² − 4)/(x − 2) vẫn có giới hạn 4, dao động bị kẹp 4 + 2(x − 2) sin(1/(x − 2)) với δ = ε/2, dao động không tắt 4 + sin(1/(x − 2)) không có giới hạn, và chứng minh bằng chữ với δ = min(1, ε/5) (video không lời, khoảng 3 phút 11 giây)." %}

## Ứng dụng

**Kỹ thuật đo lường.** Bài toán PT100 ở đầu bài chính là một bước của chứng minh $\lim_{T\to25}R(T)=R(25)$ với $\varepsilon=0{,}1$. Vì $R$ là hàm bậc nhất với hệ số góc $0{,}385$, ta luôn chọn được $\delta=\varepsilon/0{,}385$.

**Học máy: độ nhạy của mô hình.** Một mô hình $f$ có tính chất $\lvert f(x)-f(y)\rvert\le K\lvert x-y\rvert$ (hằng số Lipschitz $K$) thì với mọi $\varepsilon$ có thể chọn $\delta=\varepsilon/K$. Nghiên cứu về độ bền của mạng nơ-ron với nhiễu đầu vào dùng đúng ý này: nếu $K$ nhỏ, nhiễu nhỏ ở ảnh đầu vào không làm đầu ra thay đổi nhiều.

## Bài tập

**Mức cơ bản.**

1. Chứng minh $\lim_{x\to2}(5x-2)=8$. Với $\varepsilon=0{,}1$, $\delta$ bằng bao nhiêu?
2. Chứng minh $\lim_{x\to a}c=c$ với hằng số $c$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\lvert(5x-2)-8\rvert=5\lvert x-2\rvert$; chọn $\delta=\varepsilon/5$. Với $\varepsilon=0{,}1$: $\delta=0{,}02$.
2. $\lvert c-c\rvert=0<\varepsilon$ với mọi $x$; chọn $\delta$ tuỳ ý, ví dụ $\delta=1$.

</details>

**Mức vận dụng.**

3. Chứng minh $\lim_{x\to2}\dfrac1x=\dfrac12$.
4. Chứng minh $\lim_{x\to-1}(x^2+x)=0$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\left\lvert\tfrac1x-\tfrac12\right\rvert=\dfrac{\lvert x-2\rvert}{2\lvert x\rvert}$. Nếu $\lvert x-2\rvert<1$ thì $x>1$, nên biểu thức $<\tfrac12\lvert x-2\rvert$. Chọn $\delta=\min(1,2\varepsilon)$.
4. $\lvert x^2+x\rvert=\lvert x+1\rvert\,\lvert x\rvert$. Nếu $\lvert x+1\rvert<1$ thì $\lvert x\rvert<2$. Chọn $\delta=\min(1,\varepsilon/2)$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh $\lim_{x\to4}\sqrt x=2$.
6. Chứng minh: nếu $\lim_{x\to a}f(x)=L>0$ thì có $\delta>0$ sao cho $f(x)>\tfrac L2$ với mọi $0<\lvert x-a\rvert<\delta$ (giữ dấu).
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\lvert\sqrt x-2\rvert=\dfrac{\lvert x-4\rvert}{\sqrt x+2}\le\dfrac{\lvert x-4\rvert}2$. Chọn $\delta=\min(4,2\varepsilon)$ để $x>0$.
6. Dùng định nghĩa với $\varepsilon=\tfrac L2$: $f(x)>L-\tfrac L2$.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Dùng định nghĩa $\varepsilon$–$\delta$ chứng minh $\lim_{x\to 3}(x^2 - 4x + 5) = 2$.
8. Dùng định nghĩa $\varepsilon$–$\delta$ chứng minh $\lim_{x\to 1}\dfrac{x}{x + 1} = \dfrac{1}{2}$.
9. Tìm một giá trị $\delta > 0$ cụ thể ứng với $\varepsilon = 0{,}01$ cho giới hạn $\lim_{x\to 2} x^3 = 8$.
10. Dùng định nghĩa $\varepsilon$–$\delta$ chứng minh $\lim_{x\to 0} x\sin\dfrac{1}{x} = 0$.
11. Cho $f(x) = 1$ nếu $x > 0$ và $f(x) = 0$ nếu $x \le 0$. Chứng minh trực tiếp bằng định nghĩa $\varepsilon$–$\delta$ rằng $\lim_{x\to 0} f(x)$ không tồn tại.
12. Chứng minh tính bị chặn địa phương: nếu $\lim_{x\to a} f(x) = L$ hữu hạn thì tồn tại $\delta > 0$ và $M > 0$ sao cho $\lvert f(x)\rvert \le M$ với mọi $0 < \lvert x - a\rvert < \delta$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\lvert (x^2 - 4x + 5) - 2\rvert = \lvert x - 3\rvert\,\lvert x - 1\rvert$. Nếu $\lvert x - 3\rvert < 1$ thì $2 < x < 4$ nên $\lvert x - 1\rvert < 3$. Chọn $\delta = \min(1, \varepsilon/3)$.
8. $\left\lvert\dfrac{x}{x+1} - \dfrac{1}{2}\right\rvert = \dfrac{\lvert x - 1\rvert}{2\lvert x + 1\rvert}$. Nếu $\lvert x - 1\rvert < 1$ thì $x > 0$ nên $\lvert x + 1\rvert > 1$. Chọn $\delta = \min(1, 2\varepsilon)$.
9. $\lvert x^3 - 8\rvert = \lvert x - 2\rvert\,\lvert x^2 + 2x + 4\rvert$. Khi $\lvert x - 2\rvert < 1$ thì $1 < x < 3$ nên $x^2 + 2x + 4 < 19$. Chọn $\delta = \dfrac{0{,}01}{19} = \dfrac{1}{1900} \approx 5{,}26\cdot 10^{-4}$.
10. $\left\lvert x\sin\dfrac{1}{x} - 0\right\rvert \le \lvert x\rvert$. Với mọi $\varepsilon > 0$, chọn $\delta = \varepsilon$.
11. Giả sử giới hạn bằng $L$. Chọn $\varepsilon = \tfrac{1}{2}$. Với mọi $\delta > 0$, lấy $x_1 = \tfrac{\delta}{2} > 0$ ($f(x_1) = 1$) và $x_2 = -\tfrac{\delta}{2} < 0$ ($f(x_2) = 0$). Ta có $1 = \lvert 1 - 0\rvert \le \lvert 1 - L\rvert + \lvert L - 0\rvert$, nên ít nhất một trong hai hiệu $\ge \tfrac{1}{2}$, mâu thuẫn.
12. Áp dụng định nghĩa với $\varepsilon = 1$: tồn tại $\delta > 0$ để $\lvert f(x) - L\rvert < 1$ khi $0 < \lvert x - a\rvert < \delta$. Theo bất đẳng thức tam giác, $\lvert f(x)\rvert < \lvert L\rvert + 1 = M$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\lim_{x\to a}f(x)=L$: với mọi $\varepsilon>0$ có $\delta>0$ để $0<\lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$.
- Cách tìm δ: tách $\lvert f(x)-L\rvert=\lvert x-a\rvert\cdot(\text{thừa số})$, chặn thừa số bằng cách giả sử trước $\lvert x-a\rvert<1$, rồi lấy $\delta=\min(1,\dots)$.
- Giới hạn là duy nhất. Muốn chứng minh không tồn tại, dùng phủ định: một $\varepsilon$ mà mọi $\delta$ đều thất bại.
</div>
