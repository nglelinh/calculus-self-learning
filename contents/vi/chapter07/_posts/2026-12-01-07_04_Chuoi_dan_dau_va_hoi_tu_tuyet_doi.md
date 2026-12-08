---
layout: post
title: "Chuỗi đan dấu, hội tụ tuyệt đối và bán hội tụ"
chapter: '07'
order: 4
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Tiêu chuẩn Leibniz với chứng minh và ước lượng sai số; hội tụ tuyệt đối kéo theo hội tụ; chuỗi bán hội tụ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu và chứng minh tiêu chuẩn Leibniz cho chuỗi đan dấu;
- ước lượng sai số khi cắt chuỗi đan dấu;
- phân biệt hội tụ tuyệt đối và bán hội tụ (hội tụ có điều kiện);
- chứng minh hội tụ tuyệt đối kéo theo hội tụ.

</div>

## Vì sao cần bài này

Chuỗi điều hoà $1+\tfrac12+\tfrac13+\cdots$ phân kỳ. Nhưng nếu đổi dấu xen kẽ, $1-\tfrac12+\tfrac13-\tfrac14+\cdots$, các số hạng bù trừ nhau và tổng riêng dao động quanh một giá trị cố định, $\ln2\approx0.6931$. Nhiều khai triển quan trọng (như $e^{-1}$, $\sin x$, $\arctan x$) là chuỗi đan dấu, và với chúng ta có một ước lượng sai số rất đơn giản.

## Tiêu chuẩn Leibniz

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Chuỗi **đan dấu** có dạng $\sum_{n\ge1}(-1)^{n+1}b_n=b_1-b_2+b_3-\cdots$ với $b_n>0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Leibniz).** Nếu $b_n$ giảm và $b_n\to0$ thì chuỗi $\sum(-1)^{n+1}b_n$ hội tụ đến một tổng $S$, và với mọi $N$:

$$|S-S_N|\le b_{N+1},$$

đồng thời $S-S_N$ cùng dấu với số hạng đầu tiên bị bỏ đi.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét các tổng riêng chẵn: $S_{2m+2}=S_{2m}+(b_{2m+1}-b_{2m+2})\ge S_{2m}$, nên $(S_{2m})$ tăng. Mặt khác $S_{2m}=b_1-(b_2-b_3)-\cdots-(b_{2m-2}-b_{2m-1})-b_{2m}\le b_1$. Theo định lý dãy đơn điệu bị chặn, $S_{2m}\to S$. Vì $S_{2m+1}=S_{2m}+b_{2m+1}$ và $b_{2m+1}\to0$, cũng có $S_{2m+1}\to S$. Vậy $S_N\to S$.

Tương tự, các tổng riêng lẻ giảm, nên $S_{2m}\le S\le S_{2m+1}$ với mọi $m$: $S$ luôn nằm giữa hai tổng riêng liên tiếp. Do đó $\vert S-S_N\vert \le\vert S_{N+1}-S_N\vert =b_{N+1}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($1/e$).** Ở chương 8 ta sẽ thấy $\dfrac1e=\sum_{n\ge0}\dfrac{(-1)^n}{n!}=1-1+\tfrac12-\tfrac16+\tfrac1{24}-\tfrac1{120}+\cdots$. Tổng đến $n=5$:

$$S=1-1+0.5-0.16667+0.04167-0.00833=0.36667 .$$

Sai số không quá số hạng kế tiếp, $\tfrac1{720}\approx0.00139$. Thực tế $\tfrac1e=0.367879$, sai số $0.00121$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cần bao nhiêu số hạng).** Để tính $\sum_{n\ge1}\dfrac{(-1)^{n+1}}{n^4}$ với sai số dưới $10^{-4}$, cần $\tfrac1{(N+1)^4}<10^{-4}$, tức $N+1>10$, nghĩa là $N=10$ số hạng. Với chuỗi $1-\tfrac12+\tfrac13-\cdots$ thì cần $N\ge10^4$ số hạng cho cùng độ chính xác: chuỗi bán hội tụ thường hội tụ rất chậm.
</div>

## Hội tụ tuyệt đối và bán hội tụ

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Chuỗi $\sum a_n$ **hội tụ tuyệt đối** nếu $\sum\vert a_n\vert $ hội tụ. Chuỗi hội tụ nhưng không hội tụ tuyệt đối gọi là **bán hội tụ** (hội tụ có điều kiện).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Hội tụ tuyệt đối kéo theo hội tụ.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta có $0\le a_n+\vert a_n\vert \le2\vert a_n\vert $. Theo tiêu chuẩn so sánh, $\sum(a_n+\vert a_n\vert )$ hội tụ. Vậy $\sum a_n=\sum(a_n+\vert a_n\vert )-\sum\vert a_n\vert $ là hiệu của hai chuỗi hội tụ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.**

- $\sum\dfrac{(-1)^n}{n^2}$ hội tụ tuyệt đối.
- $\sum\dfrac{(-1)^{n+1}}n$ bán hội tụ: hội tụ theo Leibniz (tổng $\ln2$), nhưng chuỗi trị tuyệt đối là chuỗi điều hoà.
- $\sum\dfrac{\sin n}{n^2}$ (không đan dấu đều đặn): $\left\lvert\dfrac{\sin n}{n^2}\right\rvert\le\dfrac1{n^2}$, nên hội tụ tuyệt đối.
- Tổng quát, $\sum\dfrac{(-1)^n}{n^p}$ hội tụ tuyệt đối khi $p>1$, bán hội tụ khi $0<p\le1$, phân kỳ khi $p\le0$.
</div>

Tiêu chuẩn tỉ số và căn (bài 07_03) áp dụng cho $\vert a_n\vert $: nếu $\rho<1$ chuỗi hội tụ tuyệt đối, nếu $\rho>1$ số hạng không dần về 0 nên chuỗi phân kỳ.

Sự khác biệt giữa hai loại hội tụ rất sâu sắc: bài 07_05 cho thấy chỉ chuỗi hội tụ tuyệt đối mới cho phép sắp xếp lại số hạng mà không đổi tổng.

## Ứng dụng

**Vật lý: thế năng của tinh thể (hằng số Madelung).** Trong một chuỗi ion dương và âm xen kẽ cách nhau $d$, thế năng của một ion tỉ lệ với $2\left(1-\tfrac12+\tfrac13-\cdots\right)=2\ln2\approx1.386$. Đây là chuỗi bán hội tụ; trong tinh thể ba chiều (như NaCl), các tổng tương tự nhạy cảm với cách cộng, và các nhà vật lý phải dùng phương pháp cộng đặc biệt (Ewald).

**Tính toán số: ước lượng sai số miễn phí.** Khi một hàm có khai triển đan dấu với số hạng giảm, như $\sin x=x-\tfrac{x^3}6+\cdots$ với $\vert x\vert \le1$, định lý 1 cho ngay sai số: $\vert \sin x-x\vert \le\tfrac{\vert x\vert ^3}6$. Với $x=0.1$, sai số dưới $1.7\times10^{-4}$.

## Bài tập

**Cơ bản.**

1. Xét hội tụ tuyệt đối, bán hội tụ hay phân kỳ: $\sum\dfrac{(-1)^n}{\sqrt n}$, $\sum\dfrac{(-1)^n n}{n+1}$, $\sum\dfrac{(-1)^n}{2^n}$.
2. Tính $\sum_{n\ge1}\dfrac{(-1)^{n+1}}{n^3}$ với sai số dưới $0.01$.

<details markdown="1">
<summary>Đáp án</summary>

1. Bán hội tụ; phân kỳ (số hạng không dần về 0); hội tụ tuyệt đối.
2. Cần $\tfrac1{(N+1)^3}<0.01$, tức $N=4$: $1-\tfrac18+\tfrac1{27}-\tfrac1{64}\approx0.896$ (giá trị thật $0.9015$).

</details>

**Trung bình.**

3. Chứng minh $\sum_{n\ge2}\dfrac{(-1)^n}{\ln n}$ bán hội tụ.
4. Với giá trị nào của $x$ thì $\sum\dfrac{x^n}n$ hội tụ tuyệt đối, bán hội tụ?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\tfrac1{\ln n}$ giảm về 0: hội tụ theo Leibniz. $\tfrac1{\ln n}>\tfrac1n$ nên chuỗi trị tuyệt đối phân kỳ.
4. Tỉ số $\to\vert x\vert $: hội tụ tuyệt đối khi $\vert x\vert <1$, phân kỳ khi $\vert x\vert >1$. Tại $x=1$ phân kỳ (điều hoà); tại $x=-1$ bán hội tụ.
{: start="3"}

</details>

**Nâng cao.**

5. Giải thích vì sao điều kiện "$b_n$ giảm" là cần trong tiêu chuẩn Leibniz: xét chuỗi $\tfrac1{\sqrt2-1}-\tfrac1{\sqrt2+1}+\tfrac1{\sqrt3-1}-\tfrac1{\sqrt3+1}+\cdots$.
6. Chứng minh rằng nếu $\sum a_n$ hội tụ tuyệt đối thì $\sum a_n^2$ hội tụ. Điều ngược lại có đúng không?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Mỗi cặp bằng $\dfrac1{\sqrt n-1}-\dfrac1{\sqrt n+1}=\dfrac2{n-1}$, tổng các cặp phân kỳ như chuỗi điều hoà, dù $b_n\to0$.
6. $\vert a_n\vert \to0$ nên $\vert a_n\vert <1$ khi $n$ lớn, do đó $a_n^2\le\vert a_n\vert $. Ngược lại sai: $a_n=\tfrac1n$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Xét hội tụ tuyệt đối, bán hội tụ hay phân kỳ: $\displaystyle\sum_{n=1}^\infty (-1)^n \frac{n}{n^2+1}$ và $\displaystyle\sum_{n=1}^\infty \frac{\cos(n\alpha)}{n^2}$ ($\alpha\in\mathbb{R}$).
8. Với giá trị nào của $p>0$ thì chuỗi $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^p}$ hội tụ tuyệt đối, bán hội tụ?
9. Cần lấy ít nhất bao nhiêu số hạng đầu của $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n!}$ để sai số xấp xỉ tổng nhỏ hơn $10^{-4}$?
10. Xét sự hội tụ (tuyệt đối hay bán hội tụ) của chuỗi $\displaystyle\sum_{n=2}^\infty \frac{(-1)^n}{n + (-1)^n}$.
11. Chứng minh nếu $\sum a_n$ hội tụ tuyệt đối và $(b_n)$ là dãy bị chặn thì $\sum a_n b_n$ hội tụ tuyệt đối.
12. (Tiêu chuẩn Dirichlet) Chứng minh chuỗi $\displaystyle\sum_{n=1}^\infty \frac{\sin n}{n}$ hội tụ (gợi ý: chứng minh tổng riêng $S_n=\sum_{k=1}^n \sin k$ bị chặn rồi dùng phép biến đổi Abel).
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) Bán hội tụ: $b_n=\dfrac{n}{n^2+1}$ giảm về $0$ nên hội tụ theo Leibniz, nhưng $\sum \dfrac{n}{n^2+1}$ phân kỳ. (b) Hội tụ tuyệt đối vì $\left\lvert\dfrac{\cos(n\alpha)}{n^2}\right\rvert\le \dfrac{1}{n^2}$.
8. Hội tụ tuyệt đối khi $p>1$; bán hội tụ khi $0<p\le 1$.
9. Sai số $\lvert R_N\rvert \le \dfrac{1}{(N+1)!}<10^{-4} \iff (N+1)!>10000$. Vì $7!=5040$, $8!=40320$, cần $N\ge 7$.
10. Viết $\dfrac{(-1)^n}{n+(-1)^n} = \dfrac{(-1)^n}{n} - \dfrac{1}{n(n+(-1)^n)}$; hiệu của hai chuỗi hội tụ nên chuỗi hội tụ, và vì trị tuyệt đối tương đương $\dfrac{1}{n}$ nên chuỗi bán hội tụ.
11. Với $\lvert b_n\rvert \le M$, ta có $\lvert a_n b_n\rvert \le M\lvert a_n\rvert$, nên hội tụ tuyệt đối theo tiêu chuẩn so sánh.
12. $S_n=\sum_{k=1}^n \sin k = \dfrac{\cos(1/2)-\cos(n+1/2)}{2\sin(1/2)}$ bị chặn. Biến đổi Abel: $\sum_{n=1}^N \dfrac{\sin n}{n} = \dfrac{S_N}{N} + \sum_{n=1}^{N-1} S_n\left(\dfrac{1}{n}-\dfrac{1}{n+1}\right)$, vế phải hội tụ tuyệt đối khi $N\to\infty$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Leibniz: $b_n$ giảm về 0 thì $\sum(-1)^{n+1}b_n$ hội tụ, và $\vert S-S_N\vert \le b_{N+1}$.
- Hội tụ tuyệt đối ($\sum\vert a_n\vert <\infty$) kéo theo hội tụ.
- Bán hội tụ: hội tụ nhưng $\sum\vert a_n\vert =\infty$, ví dụ $\sum\tfrac{(-1)^{n+1}}n=\ln2$; thường hội tụ chậm.
- Tỉ số và căn áp dụng cho $\vert a_n\vert $ cho kết luận hội tụ tuyệt đối.
</div>
