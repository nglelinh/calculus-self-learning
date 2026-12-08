---
layout: post
title: "Các tiêu chuẩn hội tụ chuỗi số dương"
chapter: '07'
order: 3
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Tiêu chuẩn so sánh, so sánh giới hạn, tích phân, d'Alembert và Cauchy cho chuỗi số dương; chuỗi p và cách chọn tiêu chuẩn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- dùng tiêu chuẩn tích phân để chứng minh chuỗi $p$ hội tụ khi và chỉ khi $p>1$, và ước lượng phần dư;
- dùng tiêu chuẩn so sánh và so sánh giới hạn với chuỗi $p$ hoặc chuỗi hình học;
- dùng tiêu chuẩn d'Alembert (tỉ số) và Cauchy (căn) cho chuỗi có giai thừa hoặc lũy thừa bậc $n$;
- chọn tiêu chuẩn phù hợp cho từng dạng số hạng.

</div>

## Vì sao cần bài này

Rất ít chuỗi tính được tổng chính xác như chuỗi hình học. Thường ta chỉ cần biết chuỗi có hội tụ không, rồi tính gần đúng bằng máy. Với chuỗi số dương $a_n\ge0$, tổng riêng tăng, nên theo định lý dãy đơn điệu bị chặn (bài 07_01): **chuỗi số dương hội tụ khi và chỉ khi dãy tổng riêng bị chặn trên**. Mọi tiêu chuẩn trong bài đều dựa trên nhận xét này.

## Tiêu chuẩn tích phân

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn tích phân).** Cho $f$ liên tục, dương, giảm trên $[1,\infty)$ và $a_n=f(n)$. Khi đó $\sum a_n$ và $\int_1^\infty f(x)\,dx$ cùng hội tụ hoặc cùng phân kỳ. Khi hội tụ, phần dư $R_N=\sum_{n>N}a_n$ thoả

$$\int_{N+1}^\infty f(x)\,dx\le R_N\le\int_N^\infty f(x)\,dx .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $f$ giảm, trên $[n,n+1]$ ta có $f(n+1)\le f(x)\le f(n)$. Tích phân: $a_{n+1}\le\int_n^{n+1}f\le a_n$. Cộng từ $n=1$ đến $N-1$: $S_N-a_1\le\int_1^Nf\le S_{N-1}$. Nếu tích phân hội tụ, $S_N\le a_1+\int_1^\infty f$ bị chặn; nếu tích phân phân kỳ, $S_{N-1}\ge\int_1^Nf\to\infty$. Ước lượng phần dư làm tương tự trên $[N,\infty)$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả (Chuỗi $p$).** $\displaystyle\sum_{n=1}^\infty\frac1{n^p}$ hội tụ khi và chỉ khi $p>1$ (so với $\int_1^\infty x^{-p}\,dx$, bài 05_05).
</div>

Tiêu chuẩn tích phân cũng giải thích vì sao $\sum_{n\le N}\tfrac1n\approx\ln N$. Một kết quả nổi tiếng (Euler): $\sum\tfrac1{n^2}=\tfrac{\pi^2}6\approx1.645$; ta sẽ thấy lý do ở chương 8.

## So sánh

<div class="textbook-theorem" markdown="1">
**Định lý 2 (So sánh).** Nếu $0\le a_n\le b_n$ với mọi $n$ đủ lớn: $\sum b_n$ hội tụ thì $\sum a_n$ hội tụ; $\sum a_n$ phân kỳ thì $\sum b_n$ phân kỳ.

**Định lý 3 (So sánh giới hạn).** Nếu $a_n,b_n>0$ và $\dfrac{a_n}{b_n}\to L\in(0,\infty)$ thì hai chuỗi cùng hội tụ hoặc cùng phân kỳ.
</div>

Chứng minh như với tích phân suy rộng (bài 05_05): tổng riêng của $\sum a_n$ bị chặn bởi tổng của $\sum b_n$. Mẹo: giữ lại số hạng "trội" ở tử và mẫu để đoán chuỗi so sánh.

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $\sum\dfrac1{n^2+1}$ hội tụ: $\dfrac1{n^2+1}<\dfrac1{n^2}$.
- $\sum\dfrac1{\sqrt n}$ phân kỳ: chuỗi $p$ với $p=\tfrac12$.
- $\sum\dfrac{2n+3}{n^3-n+5}$ hội tụ: so sánh giới hạn với $\dfrac{2n}{n^3}=\dfrac2{n^2}$, tỉ số dần về 1.
- $\sum\dfrac{\ln n}{n^2}$ hội tụ: với $n$ lớn, $\ln n\le\sqrt n$, nên số hạng $\le\dfrac1{n^{3/2}}$.
</div>

## Tiêu chuẩn d'Alembert và Cauchy

<div class="textbook-theorem" markdown="1">
**Định lý 4 (D'Alembert, tỉ số).** Cho $a_n>0$ và $\dfrac{a_{n+1}}{a_n}\to\rho$. Nếu $\rho<1$ chuỗi hội tụ; nếu $\rho>1$ chuỗi phân kỳ; nếu $\rho=1$ chưa kết luận được.

**Định lý 5 (Cauchy, căn).** Cho $a_n\ge0$ và $\sqrt[n]{a_n}\to\rho$. Kết luận như trên.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (định lý 4, trường hợp $\rho<1$).** Chọn $q$ với $\rho<q<1$. Có $N$ để $\dfrac{a_{n+1}}{a_n}<q$ với $n\ge N$, nên $a_{N+k}<a_Nq^k$. Chuỗi $\sum a_Nq^k$ là chuỗi hình học hội tụ; dùng so sánh. Nếu $\rho>1$ thì $a_n$ tăng từ một chỉ số nào đó, không dần về 0.
</div>

Với chuỗi $p$, $\tfrac{a_{n+1}}{a_n}=\left(\tfrac n{n+1}\right)^p\to1$ với mọi $p$: tiêu chuẩn tỉ số không phân biệt được $p>1$ và $p\le1$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.**

- $\sum\dfrac{2^n}{n!}$: $\dfrac{a_{n+1}}{a_n}=\dfrac2{n+1}\to0$, hội tụ (tổng bằng $e^2-1$, chương 8).
- $\sum\dfrac{n!}{n^n}$: $\dfrac{a_{n+1}}{a_n}=\left(\dfrac n{n+1}\right)^n\to\dfrac1e<1$, hội tụ.
- $\sum\left(\dfrac n{2n+1}\right)^n$: $\sqrt[n]{a_n}=\dfrac n{2n+1}\to\dfrac12$, hội tụ.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Chọn tiêu chuẩn.**

1. Số hạng không dần về 0? Phân kỳ ngay.
2. Phân thức của lũy thừa $n$ (có căn, có $\ln$)? So sánh hoặc so sánh giới hạn với chuỗi $p$.
3. Có $n!$, $a^n$, $n^n$? Tiêu chuẩn tỉ số.
4. Cả số hạng là lũy thừa bậc $n$? Tiêu chuẩn căn.
5. Số hạng là $f(n)$ với $f$ dễ lấy tích phân (như $\tfrac1{n\ln n}$)? Tiêu chuẩn tích phân.
</div>

{% include interactive-frame.html path="interactives/chapter07/series-tests.html" title="Các tiêu chuẩn hội tụ" description="Tổng riêng, tỉ số, căn bậc n và so sánh với 1/nᵖ." height="700px" %}

## Ứng dụng

**Học máy: điều kiện Robbins–Monro.** Gradient descent ngẫu nhiên hội tụ (dưới các giả thiết thích hợp) khi tốc độ học thoả $\sum\eta_n=\infty$ và $\sum\eta_n^2<\infty$. Lịch $\eta_n=\tfrac1n$ thoả cả hai (chuỗi điều hoà phân kỳ, $\sum\tfrac1{n^2}$ hội tụ). Lịch $\eta_n=\tfrac1{\sqrt n}$ không thoả điều kiện thứ hai; tốc độ học hằng số không thoả điều kiện thứ hai.

**Tính toán: ước lượng sai số.** Cần bao nhiêu số hạng để $\sum\tfrac1{n^3}$ có sai số dưới $10^{-3}$? Theo định lý 1, $R_N\le\int_N^\infty\tfrac{dx}{x^3}=\tfrac1{2N^2}<10^{-3}$ khi $N\ge23$.

**Tin học: kỳ vọng số bước.** Một thuật toán ngẫu nhiên dừng ở bước $k$ với xác suất $2^{-k}$. Số bước trung bình $\sum\tfrac k{2^k}$ hội tụ theo tiêu chuẩn tỉ số ($\rho=\tfrac12$), và bằng 2 (bài tập 6 bài 07_02).

## Bài tập

**Cơ bản.**

1. Xét hội tụ: $\sum\dfrac1{n^3+n}$, $\sum\dfrac1{2n-1}$.
2. Xét hội tụ: $\sum\dfrac{n^2}{3^n}$, $\sum\dfrac{(2n)!}{(n!)^2}$.

<details markdown="1">
<summary>Đáp án</summary>

1. Hội tụ (so với $\tfrac1{n^3}$); phân kỳ (so sánh giới hạn với $\tfrac1n$).
2. Tỉ số $\to\tfrac13$: hội tụ. Tỉ số $\dfrac{(2n+2)(2n+1)}{(n+1)^2}\to4$: phân kỳ.

</details>

**Trung bình.**

3. Xét hội tụ: $\sum_{n\ge2}\dfrac1{n\ln n}$ và $\sum_{n\ge2}\dfrac1{n(\ln n)^2}$.
4. Với $k$ cố định, chứng minh $\sum\dfrac{n^k}{e^n}$ hội tụ.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Tiêu chuẩn tích phân: $\int\tfrac{dx}{x\ln x}=\ln\ln x\to\infty$, phân kỳ; $\int\tfrac{dx}{x(\ln x)^2}=-\tfrac1{\ln x}$ hội tụ, nên chuỗi hội tụ.
4. Tỉ số $\left(\tfrac{n+1}n\right)^k\tfrac1e\to\tfrac1e<1$.
{: start="3"}

</details>

**Nâng cao.**

5. Dùng tiêu chuẩn tích phân để chứng minh $1.6\le\sum_{n=1}^\infty\tfrac1{n^2}\le1.7$ chỉ từ 3 số hạng đầu.
6. Chứng minh $\ln(N+1)\le\sum_{n=1}^N\tfrac1n\le1+\ln N$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $S_3=1+\tfrac14+\tfrac19\approx1.3611$. Phần dư $\int_4^\infty\tfrac{dx}{x^2}=\tfrac14\le R_3\le\int_3^\infty\tfrac{dx}{x^2}=\tfrac13$. Tổng nằm trong $[1.611,\ 1.695]$.
6. Từ chứng minh định lý 1 với $f=\tfrac1x$: $\int_1^{N+1}\tfrac{dx}x\le S_N\le1+\int_1^N\tfrac{dx}x$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Xét hội tụ bằng tiêu chuẩn so sánh giới hạn: $\displaystyle\sum_{n=1}^\infty \sin\frac{1}{n^2}$ và $\displaystyle\sum_{n=1}^\infty \frac{\sqrt{n+1}-\sqrt{n}}{n}$.
8. Xét hội tụ bằng tiêu chuẩn căn Cauchy: $\displaystyle\sum_{n=1}^\infty \left(\frac{n}{2n+1}\right)^n$ và $\displaystyle\sum_{n=1}^\infty \left(1+\frac{1}{n}\right)^{-n^2}$.
9. Xét sự hội tụ của chuỗi $\displaystyle\sum_{n=1}^\infty \frac{n!}{n^n}$ bằng tiêu chuẩn D'Alembert.
10. Tìm điều kiện của $p\in\mathbb{R}$ để chuỗi $\displaystyle\sum_{n=3}^\infty \frac{1}{n\ln n(\ln\ln n)^p}$ hội tụ.
11. Xét sự hội tụ của chuỗi $\displaystyle\sum_{n=1}^\infty \frac{1\cdot 3\cdot 5\cdots(2n-1)}{2\cdot 4\cdot 6\cdots(2n)}\cdot\frac{1}{2n+1}$.
12. Cho $\sum a_n$ ($a_n>0$) hội tụ. Chứng minh $\displaystyle\sum \frac{a_n}{1+a_n}$ và $\displaystyle\sum \frac{\sqrt{a_n}}{n}$ cũng hội tụ.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) $\sin(1/n^2)\sim 1/n^2$, hội tụ. (b) $\dfrac{\sqrt{n+1}-\sqrt{n}}{n}=\dfrac{1}{n(\sqrt{n+1}+\sqrt{n})}\sim \dfrac{1}{2n^{3/2}}$, hội tụ.
8. (a) $\sqrt[n]{a_n}=\dfrac{n}{2n+1}\to \dfrac{1}{2}<1$, hội tụ. (b) $\sqrt[n]{a_n}=\left(1+\dfrac{1}{n}\right)^{-n}\to e^{-1}<1$, hội tụ.
9. $\dfrac{a_{n+1}}{a_n}=\left(\dfrac{n}{n+1}\right)^n \to \dfrac{1}{e} < 1$, nên chuỗi hội tụ.
10. Dùng tiêu chuẩn tích phân với $u=\ln\ln x$: hội tụ khi và chỉ khi $p>1$.
11. $\dfrac{a_n}{a_{n+1}}=\dfrac{(2n+2)(2n+3)}{(2n+1)^2}$, nên $n\left(\dfrac{a_n}{a_{n+1}}-1\right)\to \dfrac{3}{2}>1$; theo tiêu chuẩn Raabe chuỗi hội tụ.
12. (a) $\dfrac{a_n}{1+a_n}\le a_n$, hội tụ. (b) $\dfrac{\sqrt{a_n}}{n}\le \dfrac{1}{2}\left(a_n+\dfrac{1}{n^2}\right)$, mà cả $\sum a_n$ và $\sum\dfrac{1}{n^2}$ đều hội tụ nên $\sum\dfrac{\sqrt{a_n}}{n}$ hội tụ.
{: start="7"}

</details>

## Góc bài tập Demidovich: Tiêu chuẩn Raabe khi D'Alembert cho kết quả $1$

Khi tiêu chuẩn tỉ số D'Alembert $\lim \dfrac{a_{n+1}}{a_n} = 1$ (bất phân), Demidovich (Chương 8, §1) dùng **tiêu chuẩn Raabe**: tính $R = \lim_{n\to\infty} n\left(\dfrac{a_n}{a_{n+1}} - 1\right)$. Nếu $R > 1$ thì chuỗi **hội tụ**; nếu $R < 1$ thì **phân kỳ**.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Xét sự hội tụ của $\sum_{n=1}^\infty \left(\dfrac{(2n-1)!!}{(2n)!!}\right)^2$.

Ta có $\dfrac{a_n}{a_{n+1}} = \left(\dfrac{2n+2}{2n+1}\right)^2 \to 1$ (D'Alembert không kết luận được). Áp dụng Raabe:
$$R = \lim_{n\to\infty} n\left(\frac{4n^2 + 8n + 4}{4n^2 + 4n + 1} - 1\right) = \lim_{n\to\infty} \frac{n(4n + 3)}{4n^2 + 4n + 1} = 1.$$
Thực chất $a_n \sim \dfrac{1}{\pi n}$ (theo công thức Wallis), nên chuỗi **phân kỳ** như $\sum \dfrac{1}{n}$.
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chuỗi số dương hội tụ khi và chỉ khi tổng riêng bị chặn.
- Tiêu chuẩn tích phân: $\sum f(n)$ và $\int_1^\infty f$ cùng tính chất; chuỗi $p$ hội tụ khi và chỉ khi $p>1$; phần dư nằm giữa hai tích phân.
- So sánh, so sánh giới hạn: đối chiếu với chuỗi $p$ hoặc chuỗi hình học.
- Tỉ số, căn: $\rho<1$ hội tụ, $\rho>1$ phân kỳ, $\rho=1$ chưa kết luận; hợp với giai thừa và lũy thừa bậc $n$.
</div>
