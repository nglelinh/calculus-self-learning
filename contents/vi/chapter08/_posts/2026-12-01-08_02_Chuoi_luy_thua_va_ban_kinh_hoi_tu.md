---
layout: post
title: "Chuỗi lũy thừa và bán kính hội tụ"
chapter: '08'
order: 2
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Chuỗi lũy thừa, bổ đề Abel, bán kính và khoảng hội tụ; cách xét hai đầu mút; vì sao 1/(1+x²) chỉ khai triển được khi |x|<1."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- nhận dạng chuỗi lũy thừa tâm $a$;
- chứng minh tập hội tụ của chuỗi lũy thừa là một khoảng (bổ đề Abel);
- tìm bán kính hội tụ bằng tiêu chuẩn tỉ số hoặc căn;
- xét riêng hai đầu mút để có khoảng hội tụ.

</div>

## Vì sao cần bài này

Bài 08_01 dùng đa thức Taylor bậc hữu hạn. Cho bậc tiến ra vô cùng, ta được một **chuỗi lũy thừa**, một "đa thức bậc vô hạn". Khác với đa thức, chuỗi lũy thừa có thể chỉ hội tụ với một số giá trị của $x$. Trước khi dùng một khai triển, ta phải biết nó đúng ở đâu.

## Chuỗi lũy thừa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** **Chuỗi lũy thừa tâm $a$** là chuỗi dạng

$$\sum_{n=0}^\infty c_n(x-a)^n=c_0+c_1(x-a)+c_2(x-a)^2+\cdots$$

với các hệ số $c_n$ là hằng số. Với mỗi $x$ ta được một chuỗi số; tập các $x$ làm chuỗi hội tụ là **miền hội tụ**.
</div>

Ví dụ quen thuộc: chuỗi hình học $\sum x^n=\tfrac1{1-x}$ hội tụ đúng khi $\vert x\vert <1$ (bài 07_02).

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Bổ đề Abel).** Nếu $\sum c_nx_0^n$ hội tụ với một $x_0\ne0$ thì $\sum c_nx^n$ hội tụ tuyệt đối với mọi $\vert x\vert <\vert x_0\vert $.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Chuỗi $\sum c_nx_0^n$ hội tụ nên $c_nx_0^n\to0$, do đó bị chặn: $\vert c_nx_0^n\vert \le M$. Với $\vert x\vert <\vert x_0\vert $, đặt $q=\tfrac{\vert x\vert }{\vert x_0\vert }<1$. Khi đó $\vert c_nx^n\vert =\vert c_nx_0^n\vert \,q^n\le Mq^n$. Chuỗi hình học $\sum Mq^n$ hội tụ; dùng tiêu chuẩn so sánh.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả (Bán kính hội tụ).** Với mỗi chuỗi lũy thừa $\sum c_n(x-a)^n$ có một số $R\in[0,\infty]$, gọi là **bán kính hội tụ**, sao cho chuỗi hội tụ tuyệt đối khi $\vert x-a\vert <R$ và phân kỳ khi $\vert x-a\vert >R$. Tại hai đầu mút $x=a\pm R$, chuỗi có thể hội tụ hoặc phân kỳ.
</div>

Thật vậy, đặt $R$ là cận trên đúng của các $\vert x-a\vert $ mà chuỗi hội tụ; bổ đề Abel cho hội tụ bên trong, còn bên ngoài thì phân kỳ theo định nghĩa của $R$.

## Tìm bán kính hội tụ

Áp dụng tiêu chuẩn tỉ số cho $\vert c_n(x-a)^n\vert $: tỉ số là $\left\lvert\tfrac{c_{n+1}}{c_n}\right\rvert\vert x-a\vert $. Vậy

$$\text{nếu }\left\lvert\frac{c_{n+1}}{c_n}\right\rvert\to L\text{ thì }R=\frac1L\qquad(R=\infty\text{ khi }L=0,\ R=0\text{ khi }L=\infty).$$

Tương tự, nếu $\sqrt[n]{\vert c_n\vert }\to L$ thì $R=\tfrac1L$ (công thức Cauchy–Hadamard dùng $\limsup$ và luôn đúng).

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $\sum\dfrac{x^n}{n!}$: $\tfrac{c_{n+1}}{c_n}=\tfrac1{n+1}\to0$, $R=\infty$: hội tụ với mọi $x$.
- $\sum n!\,x^n$: tỉ số $n+1\to\infty$, $R=0$: chỉ hội tụ tại $x=0$.
- $\sum\dfrac{x^n}{n}$: $R=1$. Tại $x=1$: chuỗi điều hoà, phân kỳ. Tại $x=-1$: đan dấu, hội tụ. Miền hội tụ $[-1,1)$.
- $\sum\dfrac{x^n}{n^2}$: $R=1$, hội tụ tuyệt đối tại cả hai đầu mút. Miền hội tụ $[-1,1]$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tâm khác 0).** $\displaystyle\sum_{n\ge1}\frac{(x-2)^n}{n\,3^n}$. Tỉ số $\tfrac{n}{3(n+1)}\to\tfrac13$, nên $R=3$: hội tụ khi $-1<x<5$. Tại $x=5$: $\sum\tfrac1n$ phân kỳ. Tại $x=-1$: $\sum\tfrac{(-1)^n}n$ hội tụ. Miền hội tụ $[-1,5)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chỉ có lũy thừa chẵn).** $\sum\dfrac{x^{2n}}{4^n}$. Hệ số lẻ bằng 0 nên không dùng tỉ số $\tfrac{c_{n+1}}{c_n}$ được; ta áp dụng tiêu chuẩn tỉ số cho chính các số hạng: $\tfrac{x^2}4<1$ khi $\vert x\vert <2$. Đây là chuỗi hình học công bội $\tfrac{x^2}4$, tổng $\tfrac4{4-x^2}$; tại $x=\pm2$ số hạng bằng 1, phân kỳ. Miền hội tụ $(-2,2)$.
</div>

{% include interactive-frame.html path="interactives/chapter08/radius-of-convergence.html" title="Bán kính và khoảng hội tụ" description="Tăng N: trong khoảng hội tụ các tổng riêng dồn lại, ngoài khoảng thì bùng nổ." height="720px" %}

## Ứng dụng

**Vì sao $\tfrac1{1+x^2}$ chỉ khai triển được khi $\vert x\vert <1$.** Hàm $\tfrac1{1+x^2}=\sum(-1)^nx^{2n}$ trơn trên cả $\mathbb R$, vậy mà chuỗi chỉ hội tụ khi $\vert x\vert <1$. Lý do nằm trong số phức: $1+x^2=0$ tại $x=\pm i$, cách tâm 0 đúng 1 đơn vị. Bán kính hội tụ bằng khoảng cách từ tâm đến "điểm xấu" gần nhất trong mặt phẳng phức. Trong tính toán số, điều này giải thích vì sao đa thức Taylor của $\tfrac1{1+x^2}$ bậc càng cao lại càng sai khi $\vert x\vert >1$.

**Xác suất: hàm sinh.** Với biến ngẫu nhiên nhận giá trị $0,1,2,\dots$ với xác suất $p_n$, hàm sinh xác suất $G(s)=\sum p_ns^n$ có bán kính hội tụ ít nhất 1 vì $\sum p_n=1$. Ví dụ phân phối hình học $p_n=(1-p)p^n$ cho $G(s)=\tfrac{1-p}{1-ps}$, với $R=\tfrac1p>1$.

## Bài tập

**Cơ bản.**

1. Tìm miền hội tụ: $\sum\dfrac{x^n}{2^n}$, $\sum n x^n$.
2. Tìm miền hội tụ: $\sum\dfrac{(x+1)^n}{\sqrt n}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $(-2,2)$; $(-1,1)$ (tại $\pm1$ số hạng không dần về 0).
2. $R=1$, tâm $-1$. Tại $x=0$: $\sum\tfrac1{\sqrt n}$ phân kỳ; tại $x=-2$: đan dấu, hội tụ. Miền $[-2,0)$.

</details>

**Trung bình.**

3. Tìm bán kính hội tụ của $\sum\dfrac{(2n)!}{(n!)^2}x^n$ và $\sum\dfrac{n^n}{n!}x^n$.
4. Chứng minh rằng nếu $\sum c_nx^n$ có bán kính $R$ thì $\sum c_nx^{2n}$ có bán kính $\sqrt R$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Tỉ số $\tfrac{(2n+2)(2n+1)}{(n+1)^2}\to4$, $R=\tfrac14$. Tỉ số $\left(1+\tfrac1n\right)^n\to e$, $R=\tfrac1e$.
4. $\sum c_n(x^2)^n$ hội tụ khi $x^2<R$ và phân kỳ khi $x^2>R$.
{: start="3"}

</details>

**Nâng cao.**

5. Cho ví dụ chuỗi lũy thừa có miền hội tụ lần lượt là $(-1,1)$, $(-1,1]$, $[-1,1]$.
6. Tìm bán kính hội tụ của khai triển $\tfrac1{x^2-4x+5}$ tại tâm $a=0$ mà không cần tính hệ số.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\sum x^n$; $\sum\tfrac{(-1)^nx^n}{n}$; $\sum\tfrac{x^n}{n^2}$.
6. Mẫu bằng 0 tại $x=2\pm i$, cách 0 một khoảng $\sqrt5$. Vậy $R=\sqrt5$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Tìm bán kính hội tụ và miền hội tụ của $\displaystyle\sum_{n=1}^{\infty} \frac{x^n}{n^2 \cdot 3^n}$.
8. Tìm miền hội tụ của $\displaystyle\sum_{n=1}^{\infty} \frac{(x - 2)^n}{\sqrt{n}}$.
9. Tìm bán kính hội tụ của $\displaystyle\sum_{n=1}^{\infty} \frac{n!}{n^n}\,x^n$.
10. Tìm bán kính hội tụ của hai chuỗi $\displaystyle\sum_{k=0}^{\infty} \frac{x^{2k}}{4^k}$ và $\displaystyle\sum_{n=1}^{\infty} \left(1 + \frac{1}{n}\right)^{n^2} x^n$.
11. Tìm miền hội tụ của $\displaystyle\sum_{n=1}^{\infty} \frac{(2x + 1)^n}{n \cdot 5^n}$.
12. Cho chuỗi $\displaystyle\sum_{n=0}^{\infty} a_n (x - 1)^n$ hội tụ tại $x = -3$ và phân kỳ tại $x = 6$. Xác định tính hội tụ của chuỗi tại $x = 4$, $x = -4$ và $x = 7$ (chắc chắn hội tụ, chắc chắn phân kỳ, hay chưa đủ dữ kiện?).
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $R = 3$; tại $x = \pm 3$ chuỗi thành $\sum \frac{(\pm 1)^n}{n^2}$, hội tụ tuyệt đối $\implies [-3, 3]$.
8. $R = 1$, tâm $a = 2$, khoảng $(1, 3)$. Tại $x = 3$ chuỗi $\sum \frac{1}{\sqrt{n}}$ phân kỳ; tại $x = 1$ chuỗi $\sum \frac{(-1)^n}{\sqrt{n}}$ hội tụ theo tiêu chuẩn Leibniz $\implies [1, 3)$.
9. $\frac{a_{n+1}}{a_n} = \left(\frac{n}{n+1}\right)^n = \frac{1}{(1+1/n)^n} \to \frac{1}{e}$, nên $R = e$.
10. Chuỗi 1: đặt $t = x^2$, hội tụ khi $\lvert t\rvert < 4 \iff \lvert x\rvert < 2$, nên $R = 2$. Chuỗi 2: $\sqrt[n]{\lvert a_n\rvert} = (1 + \frac{1}{n})^n \to e$, nên $R = \frac{1}{e}$.
11. Điều kiện $\lvert 2x+1\rvert < 5$ cho $-3 < x < 2$. Tại $x = -3$ thành $\sum \frac{(-1)^n}{n}$ (hội tụ); tại $x = 2$ thành $\sum \frac{1}{n}$ (phân kỳ) $\implies [-3, 2)$.
12. Tâm $a = 1$: hội tụ tại $-3$ suy ra $R \ge \lvert -3-1\rvert = 4$; phân kỳ tại $6$ suy ra $R \le \lvert 6-1\rvert = 5$. Tại $x = 4$ ($\lvert 4-1\rvert = 3 < 4 \le R$): chắc chắn hội tụ tuyệt đối. Tại $x = 7$ ($\lvert 7-1\rvert = 6 > 5 \ge R$): chắc chắn phân kỳ. Tại $x = -4$ ($\lvert -4-1\rvert = 5$): chưa đủ dữ kiện vì $R$ có thể bằng $4$ hoặc $5$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chuỗi lũy thừa $\sum c_n(x-a)^n$ hội tụ tuyệt đối khi $\vert x-a\vert <R$, phân kỳ khi $\vert x-a\vert >R$ (bổ đề Abel).
- $R=\tfrac1L$ với $L=\lim\left\lvert\tfrac{c_{n+1}}{c_n}\right\rvert$ hoặc $L=\lim\sqrt[n]{\vert c_n\vert }$.
- Hai đầu mút phải xét riêng bằng các tiêu chuẩn của chương 7.
- $R$ bằng khoảng cách từ tâm đến điểm kỳ dị gần nhất trong mặt phẳng phức.
</div>
