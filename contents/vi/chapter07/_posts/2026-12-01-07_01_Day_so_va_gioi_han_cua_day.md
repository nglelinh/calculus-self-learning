---
layout: post
title: "Dãy số và giới hạn của dãy"
chapter: '07'
order: 1
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Định nghĩa giới hạn của dãy, các quy tắc tính, định lý dãy đơn điệu bị chặn và dãy truy hồi."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu định nghĩa $\varepsilon$–$N$ của giới hạn dãy và dùng nó cho ví dụ đơn giản;
- tính giới hạn dãy bằng các quy tắc, nguyên lý kẹp và giới hạn của hàm tương ứng;
- dùng định lý dãy đơn điệu bị chặn để chứng minh một dãy truy hồi hội tụ và tìm giới hạn;
- phân tích sự hội tụ của gradient descent trên hàm bậc hai.

</div>

## Vì sao cần bài này

Phương pháp Newton (bài 03_05), gradient descent, lãi kép theo kỳ đều sinh ra các **dãy** số $a_1,a_2,a_3,\dots$ Câu hỏi luôn là: dãy có tiến tới một giá trị nào không, và nhanh đến đâu? Chuỗi số (các bài sau) cũng được định nghĩa qua dãy các tổng riêng.

## Giới hạn của dãy

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn của dãy).** Dãy $(a_n)$ có giới hạn $L$, viết $\lim_{n\to\infty}a_n=L$ hay $a_n\to L$, nếu với mọi $\varepsilon>0$ có số $N$ sao cho $\lvert a_n-L\rvert<\varepsilon$ với mọi $n>N$. Dãy có giới hạn hữu hạn gọi là **hội tụ**, ngược lại gọi là **phân kỳ**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $\dfrac{n+1}{2n-1}\to\dfrac12$. Ta có $\left\lvert\dfrac{n+1}{2n-1}-\dfrac12\right\rvert=\dfrac{3}{2(2n-1)}$. Muốn nhỏ hơn $\varepsilon$ chỉ cần $2n-1>\dfrac3{2\varepsilon}$, nên chọn $N=\dfrac3{4\varepsilon}+\dfrac12$.
</div>

Các quy tắc tính giới hạn tổng, hiệu, tích, thương và nguyên lý kẹp (bài 01_03, 01_04) đúng cho dãy với cùng chứng minh. Thêm một cầu nối hữu ích:

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $\lim_{x\to\infty}f(x)=L$ và $a_n=f(n)$ thì $a_n\to L$. Nếu $a_n\to L$ và $g$ liên tục tại $L$ thì $g(a_n)\to g(L)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Các giới hạn chuẩn).**

- $r^n\to0$ nếu $\lvert r\rvert<1$; $r^n\to\infty$ nếu $r>1$; $(-1)^n$ phân kỳ (dao động giữa $\pm1$).
- $\dfrac{\ln n}n\to0$: L'Hôpital cho $\lim_{x\to\infty}\frac{\ln x}x=\lim\frac{1/x}1=0$.
- $n^{1/n}=e^{\ln n/n}\to e^0=1$.
- $\left(1+\dfrac rn\right)^n\to e^r$: vì $n\ln(1+\tfrac rn)\to r$ (bài 01_04).
</div>

## Dãy đơn điệu bị chặn

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dãy đơn điệu bị chặn).** Dãy tăng và bị chặn trên thì hội tụ, và giới hạn bằng $\sup_na_n$. Tương tự, dãy giảm và bị chặn dưới thì hội tụ.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tập $\lbrace a_n\rbrace$ bị chặn trên nên có cận trên đúng $L=\sup a_n$ (tiên đề đầy đủ, bài 00_01). Cho $\varepsilon>0$. Vì $L-\varepsilon$ không là cận trên, có $N$ với $a_N>L-\varepsilon$. Dãy tăng nên với $n>N$: $L-\varepsilon<a_N\le a_n\le L$, tức $\lvert a_n-L\rvert<\varepsilon$.
</div>

Định lý cho biết dãy hội tụ mà không cần biết trước giới hạn. Với dãy truy hồi $a_{n+1}=g(a_n)$ và $g$ liên tục, nếu $a_n\to L$ thì $L=g(L)$: giới hạn là một điểm bất động.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $a_1=\sqrt2$, $a_{n+1}=\sqrt{2+a_n}$, tức $\sqrt2,\ \sqrt{2+\sqrt2},\ \sqrt{2+\sqrt{2+\sqrt2}},\dots$

- Bị chặn trên bởi 2: $a_1<2$, và nếu $a_n<2$ thì $a_{n+1}<\sqrt4=2$.
- Tăng: $a_{n+1}^2-a_n^2=2+a_n-a_n^2=(2-a_n)(1+a_n)>0$.

Theo định lý 2, $a_n\to L$ với $L=\sqrt{2+L}$, tức $L^2-L-2=0$, $L=2$ (loại $L=-1$). Bằng số: $a_7\approx1.99985$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Phải chứng minh hội tụ trước.** Với $a_{n+1}=2a_n$, $a_1=1$, phương trình $L=2L$ cho $L=0$, nhưng dãy $1,2,4,8,\dots$ tiến ra vô cùng. Phương trình điểm bất động chỉ cho giới hạn **nếu** giới hạn tồn tại.
</div>

## Ứng dụng

**Kinh tế: lãi kép.** Gửi 100 triệu đồng, lãi suất 8%/năm, ghép lãi $n$ lần mỗi năm: sau một năm được $100\left(1+\tfrac{0.08}n\right)^n$ triệu. Ghép hằng tháng ($n=12$): $108.30$ triệu. Khi $n\to\infty$ (ghép liên tục): $100e^{0.08}\approx108.33$ triệu. Chênh lệch chỉ khoảng 29 nghìn đồng.

**Học máy: khi nào gradient descent hội tụ.** Với $f(x)=\tfrac a2x^2$ ($a>0$), bước $x_{n+1}=x_n-\eta f\'(x_n)=(1-\eta a)x_n$, nên $x_n=(1-\eta a)^nx_0$. Dãy hội tụ về cực tiểu 0 khi và chỉ khi $\lvert1-\eta a\rvert<1$, tức $0<\eta<\tfrac2a$. Tốc độ học lớn hơn $\tfrac2a$ làm dãy dao động và phân kỳ. Đây là lý do "tốc độ học quá lớn" làm hàm mất mát tăng vọt.

**Vật lý: quả bóng nảy.** Bóng thả từ 2 m, mỗi lần nảy lên bằng 80% độ cao trước: $h_n=2\cdot0.8^n\to0$. Tổng quãng đường là một chuỗi hình học (bài 07_02).

## Bài tập

**Cơ bản.**

1. Tính $\lim\dfrac{3n^2+1}{n^2-n}$ và $\lim\dfrac{(-1)^n}n$.
2. Tính $\lim\dfrac n{2^n}$ và $\lim\left(1+\dfrac2n\right)^n$.

<details markdown="1">
<summary>Đáp án</summary>

1. $3$; $0$ (kẹp giữa $\pm\tfrac1n$).
2. $0$ (L'Hôpital cho $x/2^x$); $e^2$.

</details>

**Trung bình.**

3. Cho $a_1=0$, $a_{n+1}=\sqrt{6+a_n}$. Chứng minh dãy hội tụ và tìm giới hạn.
4. Chứng minh bằng định nghĩa: $\dfrac1{n^2}\to0$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Quy nạp: $0\le a_n<3$ và dãy tăng vì $6+a_n-a_n^2=(3-a_n)(2+a_n)>0$. Giới hạn thoả $L^2=6+L$, $L=3$.
4. Với $\varepsilon>0$ chọn $N=1/\sqrt\varepsilon$; khi $n>N$ thì $\tfrac1{n^2}<\varepsilon$.
{: start="3"}

</details>

**Nâng cao.**

5. Dãy Fibonacci $F_1=F_2=1$, $F_{n+2}=F_{n+1}+F_n$. Giả sử $r_n=F_{n+1}/F_n$ hội tụ, chứng minh giới hạn là $\varphi=\tfrac{1+\sqrt5}2$.
6. Cho $a_1=1$, $a_{n+1}=\dfrac{a_n}2+\dfrac1{a_n}$ (Newton cho $x^2=2$). Chứng minh $a_n\ge\sqrt2$ với $n\ge2$, dãy giảm từ $n=2$, và $a_n\to\sqrt2$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $r_{n+1}=1+\tfrac1{r_n}$, nên $L=1+\tfrac1L$, $L^2-L-1=0$, $L>0$.
6. Bất đẳng thức AM–GM: $\tfrac{a}2+\tfrac1a\ge2\sqrt{\tfrac12}=\sqrt2$. Khi $a_n\ge\sqrt2$: $a_{n+1}-a_n=\tfrac{2-a_n^2}{2a_n}\le0$. Dãy giảm, bị chặn dưới, giới hạn thoả $L=\tfrac L2+\tfrac1L$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính $\displaystyle\lim_{n\to\infty}\left(\sqrt{n^2+3n+1}-\sqrt{n^2-n+2}\right)$ và $\displaystyle\lim_{n\to\infty}\sqrt[n]{3^n+5^n}$.
8. Tính $\displaystyle\lim_{n\to\infty}\left(\frac{n+3}{n-1}\right)^{2n+1}$.
9. Dùng định lý kẹp tính $\displaystyle\lim_{n\to\infty}\left(\frac{1}{\sqrt{n^2+1}}+\frac{1}{\sqrt{n^2+2}}+\dots+\frac{1}{\sqrt{n^2+n}}\right)$.
10. Cho $y_n = \left(1+\dfrac{1}{n}\right)^n$. Bằng khai triển nhị thức Newton, chứng minh $(y_n)$ tăng và bị chặn trên bởi $3$.
11. Cho $a_1 > 0$ và $a_{n+1} = \dfrac{a_n}{1+a_n}$ với mọi $n\ge 1$. Chứng minh $a_n\to 0$ (gợi ý: xét $b_n=\dfrac{1}{a_n}$).
12. (Định lý Stolz–Cesàro cho trung bình cộng) Giả sử $\displaystyle\lim_{n\to\infty} a_n = L$. Chứng minh $\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\dots+a_n}{n} = L$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) Nhân lượng liên hợp: $\dfrac{4n-1}{\sqrt{n^2+3n+1}+\sqrt{n^2-n+2}}\to \dfrac{4}{2}=2$. (b) Kẹp: $5\le \sqrt[n]{3^n+5^n}\le 5\sqrt[n]{2}\to 5$.
8. Viết $\left(1+\dfrac{4}{n-1}\right)^{2n+1} = \left[\left(1+\dfrac{4}{n-1}\right)^{(n-1)/4}\right]^{\frac{4(2n+1)}{n-1}} \to e^8$.
9. Ta có $\dfrac{n}{\sqrt{n^2+n}} \le S_n \le \dfrac{n}{\sqrt{n^2+1}}$. Hai biên đều tiến về $1$, nên $S_n\to 1$.
10. $y_n = 1+1+\sum_{k=2}^n \dfrac{1}{k!}\left(1-\dfrac{1}{n}\right)\cdots\left(1-\dfrac{k-1}{n}\right)$. Khi $n$ tăng, số số hạng tăng và mỗi thừa số tăng, nên $(y_n)$ tăng; hơn nữa $y_n \le 2+\sum_{k=2}^n \dfrac{1}{2^{k-1}} < 3$.
11. $b_{n+1}=\dfrac{1}{a_n}+1=b_n+1$, suy ra $b_n=\dfrac{1}{a_1}+n-1$, nên $a_n=\dfrac{1}{\frac{1}{a_1}+n-1}\to 0$.
12. Với mọi $\varepsilon>0$, chọn $N$ sao cho $\lvert a_k-L\rvert<\varepsilon/2$ với $k>N$. Khi đó $\left\lvert\dfrac{1}{n}\sum_{k=1}^n a_k - L\right\rvert \le \dfrac{1}{n}\sum_{k=1}^N\lvert a_k-L\rvert + \dfrac{\varepsilon}{2} < \varepsilon$ với $n$ đủ lớn.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $a_n\to L$: với mọi $\varepsilon>0$, từ một chỉ số nào đó trở đi $\lvert a_n-L\rvert<\varepsilon$.
- Quy tắc tính và nguyên lý kẹp như với hàm; $f(x)\to L$ khi $x\to\infty$ kéo theo $f(n)\to L$.
- Giới hạn chuẩn: $r^n\to0$ ($\lvert r\rvert<1$), $\ln n/n\to0$, $n^{1/n}\to1$, $(1+r/n)^n\to e^r$.
- Dãy đơn điệu bị chặn thì hội tụ. Với dãy truy hồi: chứng minh hội tụ trước, rồi giải $L=g(L)$.
- Gradient descent trên $\tfrac a2x^2$ hội tụ khi và chỉ khi $0<\eta<2/a$.
</div>
