---
layout: post
title: "Sắp xếp lại chuỗi và tích Cauchy"
chapter: '07'
order: 5
lang: vi
categories:
- chapter07
lesson_type: optional
excerpt: "Định lý Riemann về sắp xếp lại chuỗi bán hội tụ; chuỗi hội tụ tuyệt đối có thể sắp xếp tự do; tích Cauchy và định lý Mertens."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Bài đọc thêm này giúp bạn:

- thấy rằng sắp xếp lại số hạng có thể làm thay đổi tổng của chuỗi bán hội tụ;
- hiểu thuật toán trong định lý sắp xếp lại của Riemann;
- biết rằng chuỗi hội tụ tuyệt đối có tổng không phụ thuộc thứ tự;
- nhân hai chuỗi bằng tích Cauchy và biết khi nào tích hội tụ đúng.

</div>

## Vì sao cần bài này

Với tổng hữu hạn, phép cộng giao hoán: đổi thứ tự không đổi kết quả. Với chuỗi vô hạn điều này **có thể sai**. Đây không chỉ là chuyện lý thuyết: khi một chương trình cộng song song các số hạng theo thứ tự khác nhau, hoặc khi nhân hai chuỗi lũy thừa (chương 8), ta cần biết khi nào được phép sắp xếp lại.

## Một ví dụ gây ngạc nhiên

Ta biết $1-\tfrac12+\tfrac13-\tfrac14+\cdots=\ln2$. Sắp xếp lại: sau mỗi số hạng dương lấy hai số hạng âm.

$$\left(1-\tfrac12\right)-\tfrac14+\left(\tfrac13-\tfrac16\right)-\tfrac18+\left(\tfrac15-\tfrac1{10}\right)-\tfrac1{12}+\cdots$$

Mỗi cặp trong ngoặc là $\tfrac1{2k-1}-\tfrac1{2(2k-1)}=\tfrac1{2(2k-1)}$, nên chuỗi mới bằng

$$\tfrac12-\tfrac14+\tfrac16-\tfrac18+\cdots=\tfrac12\left(1-\tfrac12+\tfrac13-\cdots\right)=\tfrac12\ln2\approx0.3466 .$$

Cùng các số hạng, chỉ đổi thứ tự, tổng giảm một nửa. (Tính số với 200000 nhóm cho $0.346573$.)

## Định lý sắp xếp lại của Riemann

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Riemann).** Nếu $\sum a_n$ bán hội tụ thì với mọi số thực $L$ (kể cả $\pm\infty$) có một cách sắp xếp lại các số hạng để chuỗi mới có tổng $L$.
</div>

<div class="textbook-proof" markdown="1">
**Ý chứng minh.** Tách thành các số hạng dương $p_1,p_2,\dots$ và các số hạng âm $-q_1,-q_2,\dots$. Vì $\sum a_n$ hội tụ nhưng $\sum\vert a_n\vert =\infty$, cả $\sum p_k$ và $\sum q_k$ đều phân kỳ (nếu một chuỗi hội tụ thì chuỗi kia cũng hội tụ, khi đó $\sum\vert a_n\vert $ hội tụ), và $p_k,q_k\to0$.

Thuật toán tham lam: lấy các số hạng dương cho đến khi tổng vượt $L$; rồi lấy các số hạng âm cho đến khi tổng xuống dưới $L$; lặp lại. Vì mỗi chuỗi con phân kỳ nên luôn vượt qua được $L$; mỗi lần đổi chiều, tổng cách $L$ không quá số hạng cuối vừa lấy, mà số hạng này dần về 0. Vậy tổng riêng dần về $L$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đạt tổng 1.5).** Với $1-\tfrac12+\tfrac13-\cdots$ và $L=1.5$:

- $1+\tfrac13+\tfrac15=1.5333>1.5$; dừng.
- $-\tfrac12$: $1.0333<1.5$; dừng.
- $+\tfrac17+\tfrac19+\tfrac1{11}+\tfrac1{13}+\tfrac1{15}$: $1.5218>1.5$; dừng.
- $-\tfrac14$: $1.2718$; và cứ thế.

Các dao động quanh $1.5$ nhỏ dần vì các số hạng nhỏ dần.
</div>

{% include interactive-frame.html path="interactives/chapter07/rearrangement.html" title="Sắp xếp lại để được tổng L" description="Chọn L, thuật toán tham lam đưa tổng riêng về L." height="700px" %}

{% include reel.html src="riemann-rearrangement.mp4" caption="Sắp xếp lại chuỗi điều hoà đan dấu: tổng riêng nhảy qua lại quanh mục tiêu L; đổi L thì cùng các số hạng hội tụ đến số khác; mẫu p dương, q âm cho ln 2 + ½ ln(p/q), tổng riêng leo lên vô cùng, vì sao phần dương và phần âm đều phân kỳ, và chuỗi hội tụ tuyệt đối 1 − 1/4 + 1/9 − … không đổi tổng (video không lời, khoảng 3 phút 30 giây)." %}

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dirichlet).** Nếu $\sum a_n$ hội tụ tuyệt đối thì mọi cách sắp xếp lại đều hội tụ và có cùng tổng.
</div>

<div class="textbook-proof" markdown="1">
**Ý chứng minh.** Cho $\varepsilon>0$, chọn $N$ để $\sum_{n>N}\vert a_n\vert <\varepsilon$. Một cách sắp xếp lại, sau đủ nhiều số hạng, đã chứa hết $a_1,\dots,a_N$. Hiệu giữa tổng riêng của chuỗi mới và $S_N$ chỉ gồm các số hạng có chỉ số lớn hơn $N$, nên có trị tuyệt đối nhỏ hơn $\varepsilon$.
</div>

## Tích Cauchy

Để nhân hai chuỗi, ta gom các tích $a_kb_{n-k}$ có cùng tổng chỉ số, giống như nhân hai đa thức.

<div class="textbook-definition" markdown="1">
**Định nghĩa.** **Tích Cauchy** của $\sum_{n\ge0}a_n$ và $\sum_{n\ge0}b_n$ là $\sum_{n\ge0}c_n$ với $c_n=\sum_{k=0}^na_kb_{n-k}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Mertens).** Nếu $\sum a_n=A$ hội tụ tuyệt đối và $\sum b_n=B$ hội tụ thì tích Cauchy hội tụ và có tổng $AB$. (Nếu cả hai hội tụ tuyệt đối thì tích Cauchy cũng hội tụ tuyệt đối.)
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $\vert x\vert <1$, bình phương $\sum x^n=\tfrac1{1-x}$: $c_n=\sum_{k=0}^nx^kx^{n-k}=(n+1)x^n$. Vậy

$$\sum_{n\ge0}(n+1)x^n=\frac1{(1-x)^2}.$$

Với $x=\tfrac12$: $\sum(n+1)2^{-n}=4$, phù hợp với $\sum k2^{-k}=2$ ở bài 07_03.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Lũy thừa của $e$).** Đặt $E(a)=\sum\tfrac{a^n}{n!}$ (chương 8 cho thấy $E(a)=e^a$). Chuỗi hội tụ tuyệt đối với mọi $a$, và theo công thức nhị thức

$$c_n=\sum_{k=0}^n\frac{a^k}{k!}\frac{b^{n-k}}{(n-k)!}=\frac{(a+b)^n}{n!},$$

nên $E(a)E(b)=E(a+b)$: quy tắc $e^ae^b=e^{a+b}$ suy ra từ tích Cauchy.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phản ví dụ).** Lấy $a_n=b_n=\tfrac{(-1)^n}{\sqrt{n+1}}$, hội tụ theo Leibniz nhưng không tuyệt đối. Khi đó $c_n=(-1)^n\sum_{k=0}^n\tfrac1{\sqrt{(k+1)(n-k+1)}}$. Theo bất đẳng thức AM-GM, $\sqrt{(k+1)(n-k+1)}\le\tfrac{n+2}2$, nên $\vert c_n\vert \ge\tfrac{2(n+1)}{n+2}\to2$. Số hạng không dần về 0: tích Cauchy phân kỳ.
</div>

## Ứng dụng

**Xác suất: tổng hai biến độc lập.** Nếu $X,Y$ độc lập, nhận giá trị nguyên không âm, thì $P(X+Y=n)=\sum_kP(X=k)P(Y=n-k)$: đó chính là tích Cauchy (phép tích chập). Với $X\sim\text{Poisson}(\lambda)$, $Y\sim\text{Poisson}(\mu)$, ví dụ 3 cho $X+Y\sim\text{Poisson}(\lambda+\mu)$.

**Tính toán: cộng song song.** Khi GPU cộng hàng triệu số theo thứ tự khác nhau, ngay cả với dữ liệu hữu hạn, kết quả dấu phẩy động có thể khác nhau chút ít. Với chuỗi bán hội tụ, hiện tượng này thành vấn đề thật sự; nên ưu tiên các biểu diễn hội tụ tuyệt đối.

## Bài tập

**Cơ bản.**

1. Tính tích Cauchy của $\sum x^n$ và $\sum(-1)^nx^n$ với $\vert x\vert <1$, và kiểm tra với $\tfrac1{1-x^2}$.
2. Theo thuật toán Riemann, viết 6 số hạng đầu của cách sắp xếp lại $1-\tfrac12+\tfrac13-\cdots$ có tổng $0$.

<details markdown="1">
<summary>Đáp án</summary>

1. $c_n=x^n\sum_{k=0}^n(-1)^k$, bằng $x^n$ khi $n$ chẵn và 0 khi $n$ lẻ: $\sum x^{2m}=\tfrac1{1-x^2}$.
2. $1$ (vượt 0); $-\tfrac12,-\tfrac14,-\tfrac16,-\tfrac18$ (tổng lần lượt $0.5,\ 0.25,\ 0.0833,\ -0.0417$, dừng khi xuống dưới 0); $+\tfrac13$ ($0.2917$). Sáu số hạng đầu: $1,-\tfrac12,-\tfrac14,-\tfrac16,-\tfrac18,\tfrac13$.

</details>

**Trung bình.**

3. Chứng minh rằng sắp xếp lại một chuỗi số dương hội tụ không đổi tổng.
4. Bình phương chuỗi $\sum\tfrac{x^n}{n!}$ và kiểm tra kết quả bằng $\sum\tfrac{(2x)^n}{n!}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Chuỗi số dương hội tụ thì hội tụ tuyệt đối; áp dụng định lý 2.
4. $c_n=\tfrac{x^n}{n!}\sum_k\binom nk=\tfrac{(2x)^n}{n!}$.
{: start="3"}

</details>

**Nâng cao.**

5. Sắp xếp lại $1-\tfrac12+\tfrac13-\cdots$ thành hai số hạng dương rồi một số hạng âm: $1+\tfrac13-\tfrac12+\tfrac15+\tfrac17-\tfrac14+\cdots$. Dùng $\sum_{k\le n}\tfrac1k=\ln n+\gamma+o(1)$ để chứng minh tổng bằng $\tfrac32\ln2$.
6. Trong chứng minh định lý 1, giải thích vì sao $\sum p_k$ và $\sum q_k$ đều phân kỳ.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Sau $n$ khối, tổng là $\sum_{k\le 2n}\tfrac1{2k-1}-\sum_{k\le n}\tfrac1{2k}=\left(H_{4n}-\tfrac12H_{2n}\right)-\tfrac12H_n\to\ln4-\tfrac12\ln2=\tfrac32\ln2$.
6. $\sum_{n\le N}a_n=P_N-Q_N$ và $\sum_{n\le N}\vert a_n\vert =P_N+Q_N$. Nếu một trong hai hội tụ thì từ hiệu hội tụ suy ra chuỗi kia hội tụ, mâu thuẫn với $\sum\vert a_n\vert =\infty$.
{: start="5"}

</details>

## Bài tập tổng hợp Demidovich (Chương 7)

Tuyển chọn $10$ bài tập Dãy số và Chuỗi số từ Demidovich (Chương 8, §1):

1. Tính $\lim_{n\to\infty}\left(\sqrt{n^2 + n} - n\right)$.
2. Tính $\lim_{n\to\infty}\dfrac{1 + 2 + \dots + n}{n^2}$.
3. Tính tổng chuỗi rút gọn $\sum_{n=1}^\infty \dfrac{1}{n(n+1)(n+2)}$.
4. Xét sự hội tụ của $\sum_{n=1}^\infty \dfrac{n!}{n^n}$.
5. Xét sự hội tụ của $\sum_{n=1}^\infty \left(\dfrac{n}{2n+1}\right)^n$.
6. Xét sự hội tụ của $\sum_{n=2}^\infty \dfrac{1}{n\ln n}$.
7. Xét sự hội tụ của $\sum_{n=1}^\infty \dfrac{\sin n}{n^2}$.
8. Phân biệt hội tụ tuyệt đối hay bán hội tụ: $\sum_{n=1}^\infty \dfrac{(-1)^{n-1}}{\sqrt{n}}$.
9. Phân biệt hội tụ tuyệt đối hay bán hội tụ: $\sum_{n=1}^\infty \dfrac{(-1)^{n-1}}{n^2}$.
10. Tìm điều kiện của $p$ để $\sum_{n=2}^\infty \dfrac{1}{n(\ln n)^p}$ hội tụ.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 7)</summary>

1. $\dfrac{1}{2}$.
2. $\dfrac{1}{2}$.
3. $\dfrac{1}{4}$.
4. D'Alembert: $\dfrac{a_{n+1}}{a_n} = \left(\dfrac{n}{n+1}\right)^n \to \dfrac{1}{e} < 1$: hội tụ.
5. Cauchy căn bậc $n$: $\dfrac{n}{2n+1} \to \dfrac{1}{2} < 1$: hội tụ.
6. Tiêu chuẩn tích phân $\int_2^\infty \dfrac{dx}{x\ln x} = \infty$: phân kỳ.
7. $\left\lvert\dfrac{\sin n}{n^2}\right\rvert \le \dfrac{1}{n^2}$: hội tụ tuyệt đối.
8. Bán hội tụ (Leibniz hội tụ, nhưng $\sum n^{-1/2}$ phân kỳ).
9. Hội tụ tuyệt đối.
10. Hội tụ khi $p > 1$, phân kỳ khi $p \le 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chuỗi bán hội tụ có thể sắp xếp lại để có tổng bất kỳ (Riemann).
- Chuỗi hội tụ tuyệt đối có tổng không phụ thuộc thứ tự (Dirichlet).
- Tích Cauchy $c_n=\sum a_kb_{n-k}$ hội tụ đến $AB$ khi ít nhất một chuỗi hội tụ tuyệt đối (Mertens); ví dụ $e^ae^b=e^{a+b}$.
- Không có hội tụ tuyệt đối, tích Cauchy có thể phân kỳ.
</div>
