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

- giải thích vì sao chuỗi số dương hội tụ khi và chỉ khi tổng riêng bị chặn trên;
- dùng tiêu chuẩn tích phân để chứng minh chuỗi $p$ hội tụ khi và chỉ khi $p>1$, đồng thời chặn sai số phần dư $R_N$;
- dùng tiêu chuẩn so sánh và so sánh giới hạn với hai "thước đo chuẩn" là chuỗi $p$ và chuỗi hình học;
- dùng tiêu chuẩn d'Alembert (tỷ số) và Cauchy (căn) cho chuỗi chứa giai thừa hoặc lũy thừa bậc $n$, và hiểu rõ khi nào chúng bất phân ($\rho=1$);
- chọn tiêu chuẩn cho từng dạng số hạng và áp dụng vào điều kiện Robbins–Monro trong học máy.

</div>

## 1. Bài toán mở đầu: Biết hội tụ mà không cần tính tổng

Ở bài 07_02, ta tính được tổng chính xác của chuỗi hình học và chuỗi lồng nhau. Nhưng trong thực tế, **rất ít chuỗi có công thức tổng đóng gọn**. Chẳng hạn:
- Khi huấn luyện mô hình học máy bằng thuật toán **gradient descent ngẫu nhiên (SGD)**, các định lý hội tụ (điều kiện Robbins–Monro) đòi hỏi lịch trình tốc độ học $\eta_n > 0$ phải thỏa mãn đồng thời:

  $$\sum_{n=1}^\infty \eta_n = \infty \qquad \text{và} \qquad \sum_{n=1}^\infty \eta_n^2 < \infty.$$

  Nếu chọn $\eta_n = \dfrac{1}{n}$, hoặc $\eta_n = \dfrac{1}{\sqrt{n}}$, hoặc $\eta_n = \dfrac{1}{n\ln n}$, làm sao kiểm tra nhanh điều kiện trên mà không cần tính ra giá trị tổng?
- Hoặc khi cần tính gần đúng $\sum_{n=1}^\infty \dfrac{1}{n^3}$ với sai số nhỏ hơn $10^{-3}$, ta cần cộng bao nhiêu số hạng đầu tiên?

Với chuỗi số dương ($a_n \ge 0$), dãy tổng riêng $S_N = a_1 + \dots + a_N$ luôn **tăng**. Nhờ Định lý dãy đơn điệu bị chặn (bài 07_01), câu hỏi "chuỗi có hội tụ không?" rút gọn thành một câu hỏi duy nhất: **dãy tổng riêng $(S_N)$ có bị chặn trên hay không?** Mọi tiêu chuẩn trong bài đều là những cách khéo léo để trả lời câu hỏi đó.

{% include living-textbook.html src="living_textbook_calc_pseries.mp4" caption="Sách giáo khoa sống: Tiêu chuẩn tích phân và chuỗi p — kẹp tổng hình chữ nhật dưới đường cong f(x)." %}

## 2. Trực giác hình học: Ba cách kiểm tra "có trần chặn trên"

![Tiêu chuẩn tích phân cho chuỗi 1/n^2]({{ site.baseurl }}/img/chapter07/07_03_integral_comparison_test.svg)
*Mỗi hình chữ nhật $1/n^2$ nằm hoàn toàn dưới đường cong $1/x^2$ trên $[n-1, n]$, chứng minh $\sum 1/n^2$ hội tụ.*

Để kiểm tra dãy tổng riêng $S_N$ tăng có bị chặn trên hay không, ta xét ba cách tiếp cận hình học:

1. **So với diện tích dưới đường cong (Tiêu chuẩn tích phân):** Xem mỗi số hạng $a_n = f(n)$ là diện tích một hình chữ nhật rộng $1$, cao $f(n)$. Nếu $f(x)$ là hàm dương và giảm, các hình chữ nhật này kẹp sát lấy đồ thị $y = f(x)$ — nên tổng các bậc thang $\sum f(n)$ và diện tích liên tục $\int_1^\infty f(x)\,dx$ buộc phải **cùng hữu hạn hoặc cùng vô hạn**.
2. **Đo bằng thước chuẩn (Tiêu chuẩn so sánh):** Nếu chuỗi của bạn nhỏ hơn một chuỗi đã biết hội tụ (như $\sum \tfrac{1}{n^2}$ hay $\sum r^n$), tổng riêng của nó không thể vượt trần. Ở xa vô cùng, chỉ cần giữ lại số hạng "trội nhất" ở tử và mẫu là đủ đoán hành vi chuỗi.
3. **Kiểm tra độ co theo cấp số nhân (Tỷ số & Căn):** Nếu từ một lúc nào đó, số hạng sau chỉ bằng khoảng $\rho < 1$ lần số hạng trước ($a_{n+1} \approx \rho a_n$), thì phần đuôi chuỗi co lại nhanh như một chuỗi hình học công bội $\rho$, thì dãy tổng riêng bị chặn.

### Video ngắn: Tiêu chuẩn hội tụ chuỗi số dương

{% include reel.html src="calc-0703-positive-series-tests.mp4" caption="Tiêu chuẩn tích phân và chuỗi p, tiêu chuẩn so sánh trực tiếp và giới hạn, tiêu chuẩn tỷ số d'Alembert và căn Cauchy cùng sơ đồ chọn tiêu chuẩn nhanh (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0703-positive-series-strategy.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Bản đồ 5 giây chọn tiêu chuẩn hội tụ chuỗi số dương: lim a_n ≠ 0, Tỷ số cho n!, Căn cho (…)ⁿ, Giới hạn so sánh với chuỗi p, Tích phân cho ln n và cảnh báo L = 1 (khoảng 3 phút 4 giây)." %}

## 3. Khám phá quy luật: Thí nghiệm số với ba chuỗi tiêu biểu

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Quan sát tổng riêng $S_N$ và tỷ số liên tiếp $\dfrac{a_{n+1}}{a_n}$ của ba chuỗi số dương:
- Chuỗi 1: $\sum \dfrac{1}{n}$ (chuỗi điều hòa, $p=1$)
- Chuỗi 2: $\sum \dfrac{1}{n^2}$ (chuỗi $p=2$)
- Chuỗi 3: $\sum \dfrac{2^n}{n!}$

| $N$ | $S_N$ của $\sum \frac{1}{n}$ | $S_N$ của $\sum \frac{1}{n^2}$ | $S_N$ của $\sum \frac{2^n}{n!}$ | Tỷ số $\frac{a_{N+1}}{a_N}$ (Chuỗi 2) | Tỷ số $\frac{a_{N+1}}{a_N}$ (Chuỗi 3) |
|---|---|---|---|---|---|
| $1$ | $1.0000$ | $1.0000$ | $2.0000$ | $0.2500$ | $1.0000$ |
| $5$ | $2.2833$ | $1.4636$ | $6.2667$ | $0.6944$ | $0.3333$ |
| $10$ | $2.9290$ | $1.5498$ | $6.3889$ | $0.8264$ | $0.1818$ |
| $50$ | $4.4992$ | $1.6251$ | $6.3891$ | $0.9612$ | $0.0392$ |
| $100$ | $5.1874$ | $1.6350$ | $6.3891$ | $0.9803$ | $0.0198$ |

Câu hỏi phân tích từ bảng trên:
1. Chuỗi 2 ($\sum 1/n^2$) và Chuỗi 3 ($\sum 2^n/n!$) hội tụ, nhưng tốc độ "đứng yên" của tổng riêng khác nhau thế nào?
2. Tỷ số $\dfrac{a_{N+1}}{a_N}$ của Chuỗi 3 tiến về đâu? Còn của Chuỗi 2 tiến về đâu?
3. Với Chuỗi 1 ($\sum 1/n$), tỷ số $\dfrac{a_{N+1}}{a_N} = \dfrac{N}{N+1}$ cũng tiến về $1$ tương tự Chuỗi 2. Vậy chỉ nhìn giới hạn của tỷ số có phân biệt được hội tụ và phân kỳ cho họ $\sum 1/n^p$ không?
4. Trong bảng, Chuỗi 2 còn thiếu khoảng bao nhiêu so với giới hạn đúng $\pi^2/6 \approx 1.64493$ tại $N = 100$? Làm sao ước lượng phần dư đó?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Chuỗi 3 gần như đạt giới hạn ($e^2 - 1 \approx 6.389056$) ngay từ $N = 10$; trong khi Chuỗi 2 mới đạt $1.6350$ ở $N = 100$ (vẫn còn cách $\pi^2/6 \approx 1.6449$ khoảng $0.01$).
2. Chuỗi 3: $\dfrac{2}{N+1} \to 0$. Chuỗi 2: $\left(\dfrac{N}{N+1}\right)^2 \to 1$.
3. **Không.** Mọi chuỗi $p$ ($\sum 1/n^p$) đều có $\lim \dfrac{a_{n+1}}{a_n} = 1$, dù $p=1$ phân kỳ còn $p=2$ hội tụ. Tỷ số $\rho = 1$ là vùng "mù" của tiêu chuẩn d'Alembert.
4. Sai số tại $N=100$ là $R_{100} \approx 0.00995 \approx \dfrac{1}{100} = \int_{100}^\infty \dfrac{dx}{x^2}$. Tiêu chuẩn tích phân cho phép chặn phần dư.

</details>
</div>

## 4. Định nghĩa và các định lý chuẩn xác

### Tiêu chuẩn tích phân và chuỗi $p$

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn tích phân).** Cho $f$ liên tục, dương, giảm trên $[1,\infty)$ và $a_n=f(n)$. Khi đó $\sum_{n=1}^\infty a_n$ và $\int_1^\infty f(x)\,dx$ cùng hội tụ hoặc cùng phân kỳ. Khi hội tụ, phần dư $R_N=\sum_{n>N}a_n$ thỏa mãn:

$$\int_{N+1}^\infty f(x)\,dx\le R_N\le\int_N^\infty f(x)\,dx.$$

</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả (Chuỗi $p$).** $\displaystyle\sum_{n=1}^\infty\frac{1}{n^p}$ hội tụ khi và chỉ khi $p>1$ (so với $\int_1^\infty x^{-p}\,dx$, bài 05_05).
</div>

Tiêu chuẩn tích phân cũng giải thích vì sao $\sum_{n\le N}\tfrac{1}{n}\approx\ln N$. Một kết quả nổi tiếng của Euler cho biết $\sum_{n=1}^\infty\tfrac{1}{n^2}=\tfrac{\pi^2}{6}\approx 1.645$ (ta sẽ thấy cách chứng minh ở chương 8).

### Tiêu chuẩn so sánh

<div class="textbook-theorem" markdown="1">
**Định lý 2 (So sánh trực tiếp).** Giả sử $0\le a_n\le b_n$ với mọi $n$ đủ lớn: nếu $\sum b_n$ hội tụ thì $\sum a_n$ hội tụ; nếu $\sum a_n$ phân kỳ thì $\sum b_n$ phân kỳ.

**Định lý 3 (So sánh giới hạn).** Nếu $a_n,b_n>0$ và $\lim_{n\to\infty}\dfrac{a_n}{b_n} = L\in(0,\infty)$ thì hai chuỗi $\sum a_n$ và $\sum b_n$ cùng hội tụ hoặc cùng phân kỳ.
</div>

### Tiêu chuẩn d'Alembert và Cauchy

<div class="textbook-theorem" markdown="1">
**Định lý 4 (D'Alembert – Tiêu chuẩn tỷ số).** Cho $a_n>0$ và $\lim_{n\to\infty}\dfrac{a_{n+1}}{a_n} = \rho$. Nếu $\rho<1$ chuỗi hội tụ; nếu $\rho>1$ chuỗi phân kỳ; nếu $\rho=1$ chưa kết luận được.

**Định lý 5 (Cauchy – Tiêu chuẩn căn).** Cho $a_n\ge 0$ và $\lim_{n\to\infty}\sqrt[n]{a_n} = \rho$. Kết luận hoàn toàn tương tự: $\rho<1$ hội tụ, $\rho>1$ phân kỳ, $\rho=1$ chưa kết luận được.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Quy tắc chọn tiêu chuẩn.**

1. Số hạng $a_n$ không dần về $0$? **Phân kỳ ngay** (Điều kiện cần, bài 07_02).
2. Phân thức của lũy thừa $n$ (có căn, có $\ln$)? **So sánh** hoặc **so sánh giới hạn** với chuỗi $p$ (giữ lại số hạng trội nhất ở tử và mẫu).
3. Có giai thừa $n!$, lũy thừa $a^n$, hoặc $n^n$? **Tiêu chuẩn tỷ số (d'Alembert)**.
4. Toàn bộ số hạng là lũy thừa bậc $n$, dạng $(u_n)^n$? **Tiêu chuẩn căn (Cauchy)**.
5. Số hạng là $f(n)$ với $f$ dương, giảm và dễ lấy tích phân (như $\tfrac{1}{n\ln n}$)? **Tiêu chuẩn tích phân**.
</div>

## 5. Chứng minh và bản chất toán học: Tại sao lại thế?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1 (Tiêu chuẩn tích phân).** Vì $f$ giảm trên $[n, n+1]$, ta luôn có $f(n+1)\le f(x)\le f(n)$. Lấy tích phân trên $[n, n+1]$ thu được:

$$a_{n+1}\le\int_n^{n+1}f(x)\,dx\le a_n.$$

Cộng bất đẳng thức này từ $n=1$ đến $N-1$ cho ta hai vế kẹp tổng riêng:

$$S_N-a_1\le\int_1^N f(x)\,dx\le S_{N-1}.$$

Nếu $\int_1^\infty f$ hội tụ thì $S_N\le a_1+\int_1^\infty f$ bị chặn trên nên $\sum a_n$ hội tụ. Nếu tích phân phân kỳ ra $\infty$ thì $S_{N-1}\ge\int_1^N f\to\infty$ nên chuỗi phân kỳ. Ước lượng phần dư $R_N = \sum_{n=N+1}^\infty a_n$ làm hoàn toàn tương tự bằng cách cộng trên $[N, \infty)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 4 (D'Alembert, trường hợp $\rho<1$ và $\rho>1$).**
- Khi $\rho<1$: chọn một số $q$ nằm giữa $\rho$ và $1$ ($\rho<q<1$). Theo định nghĩa giới hạn, tồn tại chỉ số $N$ để $\dfrac{a_{n+1}}{a_n}<q$ với mọi $n\ge N$. Nhân liên tiếp ta được $a_{N+k}<a_N q^k$ với mọi $k \ge 0$. Chuỗi $\sum_{k=0}^\infty a_N q^k$ là chuỗi hình học hội tụ (vì $0 < q < 1$), nên $\sum a_n$ hội tụ theo tiêu chuẩn so sánh.
- Khi $\rho>1$: từ một chỉ số $N$ trở đi $\dfrac{a_{n+1}}{a_n} > 1$, nên dãy $(a_n)$ tăng ngặt và $a_n > a_N > 0$, không thể dần về $0$. Chuỗi phân kỳ theo điều kiện cần.
</div>

**Điểm cần lưu ý ("Tại sao $\rho = 1$ lại bất phân?"):**
Cả tiêu chuẩn d'Alembert và Cauchy thực chất đều đang **so sánh ngầm chuỗi $\sum a_n$ với một chuỗi hình học $\sum q^n$**. Chúng cực kỳ mạnh khi số hạng giảm (hoặc tăng) ở cấp độ hàm mũ/giai thừa, nhưng lại quá "thô" đối với cấp độ đa thức $1/n^p$:

$$\frac{a_{n+1}}{a_n} = \left(\frac{n}{n+1}\right)^p \to 1 \quad \text{với mọi } p \in \mathbb{R}.$$

Vì vậy, khi gặp $\rho = 1$, ta phải chuyển sang tiêu chuẩn so sánh với chuỗi $p$, tiêu chuẩn tích phân, hoặc tiêu chuẩn tinh hơn (như tiêu chuẩn Raabe ở cuối bài).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Áp dụng so sánh và so sánh giới hạn).**

- $\sum\dfrac{1}{n^2+1}$ hội tụ: vì $\dfrac{1}{n^2+1}<\dfrac{1}{n^2}$ (chuỗi $p=2$).
- $\sum\dfrac{1}{\sqrt{n}}$ phân kỳ: chuỗi $p$ với $p=\tfrac{1}{2}\le 1$.
- $\sum\dfrac{2n+3}{n^3-n+5}$ hội tụ: giữ số hạng trội ở tử ($2n$) và mẫu ($n^3$), dùng so sánh giới hạn với $b_n = \dfrac{2n}{n^3}=\dfrac{2}{n^2}$, tỷ số $\dfrac{a_n}{b_n}\to 1\in(0,\infty)$.
- $\sum\dfrac{\ln n}{n^2}$ hội tụ: với $n$ đủ lớn, $\ln n\le\sqrt{n}$ (vì $\tfrac{\ln n}{\sqrt{n}}\to 0$), nên $\dfrac{\ln n}{n^2}\le\dfrac{1}{n^{3/2}}$ (chuỗi $p=\tfrac{3}{2}>1$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Áp dụng d'Alembert và Cauchy).**

- $\sum\dfrac{2^n}{n!}$: $\dfrac{a_{n+1}}{a_n}=\dfrac{2}{n+1}\to 0 < 1$, hội tụ (tổng bằng $e^2-1$, chương 8).
- $\sum\dfrac{n!}{n^n}$: $\dfrac{a_{n+1}}{a_n}=\dfrac{(n+1)!}{(n+1)^{n+1}}\cdot\dfrac{n^n}{n!}=\left(\dfrac{n}{n+1}\right)^n\to\dfrac{1}{e}<1$, hội tụ.
- $\sum\left(\dfrac{n}{2n+1}\right)^n$: $\sqrt[n]{a_n}=\dfrac{n}{2n+1}\to\dfrac{1}{2}<1$, hội tụ.
</div>

{% include interactive-frame.html path="interactives/chapter07/series-tests.html" title="Các tiêu chuẩn hội tụ" description="Tổng riêng, tỷ số, căn bậc n và so sánh với 1/nᵖ." height="700px" %}

## 6. Ứng dụng

### Nhóm A – Học máy và Thuật toán xác suất

- **Học máy: Điều kiện Robbins–Monro cho SGD.** Quay lại bài toán mở đầu: gradient descent ngẫu nhiên hội tụ (dưới các giả thiết thích hợp về hàm mất mát) khi lịch trình tốc độ học $(\eta_n)$ thỏa $\sum\eta_n=\infty$ (để thuật toán đi đủ xa tới cực tiểu) và $\sum\eta_n^2<\infty$ (để nhiễu ngẫu nhiên tắt dần).
  - Lịch $\eta_n=\tfrac{1}{n}$ thỏa cả hai: $\sum \tfrac{1}{n} = \infty$ (chuỗi điều hòa) và $\sum \tfrac{1}{n^2} < \infty$ (chuỗi $p=2$).
  - Lịch $\eta_n=\tfrac{1}{\sqrt{n}}$ không thỏa điều kiện thứ hai ($\sum \tfrac{1}{n} = \infty$).
  - Tốc độ học hằng số $\eta_n = c > 0$ cũng không thỏa điều kiện thứ hai (hạt sẽ dao động mãi quanh đáy chứ không dừng hẳn).
- **Tin học: Kỳ vọng số bước thuật toán.** Một thuật toán ngẫu nhiên dừng ở bước $k$ với xác suất $2^{-k}$. Số bước trung bình là $\sum_{k=1}^\infty \tfrac{k}{2^k}$, hội tụ theo tiêu chuẩn tỷ số ($\rho=\tfrac{1}{2}<1$), và có tổng đúng bằng $2$ (bài tập 6 bài 07_02).

### Nhóm B – Tính toán số (Kiểm soát sai số cắt cụt)

- **Ước lượng sai số khi tính tổng vô hạn:** Cần cộng tối thiểu bao nhiêu số hạng để $\sum_{n=1}^\infty \tfrac{1}{n^3}$ có sai số nhỏ hơn $10^{-3}$?
  Theo Định lý 1 với $f(x) = x^{-3}$:

  $$R_N \le \int_N^\infty \frac{dx}{x^3} = \left[-\frac{1}{2x^2}\right]_N^\infty = \frac{1}{2N^2}.$$

  Để $\dfrac{1}{2N^2} < 10^{-3} \iff N^2 > 500 \implies N \ge 23$. Chỉ cần cộng $23$ số hạng đầu, ta chắc chắn sai số dưới $10^{-3}$.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Xét hội tụ: $\sum\dfrac{1}{n^3+n}$, $\sum\dfrac{1}{2n-1}$.
2. Xét hội tụ: $\sum\dfrac{n^2}{3^n}$, $\sum\dfrac{(2n)!}{(n!)^2}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Hội tụ (so với $\tfrac{1}{n^3}$); phân kỳ (so sánh giới hạn với $\tfrac{1}{n}$).
2. Tỷ số $\to\tfrac{1}{3}<1$: hội tụ. Tỷ số $\dfrac{(2n+2)(2n+1)}{(n+1)^2}\to 4>1$: phân kỳ.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Xét hội tụ: $\sum_{n\ge 2}\dfrac{1}{n\ln n}$ và $\sum_{n\ge 2}\dfrac{1}{n(\ln n)^2}$.
4. Với $k$ cố định, chứng minh $\sum\dfrac{n^k}{e^n}$ hội tụ.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Tiêu chuẩn tích phân: $\int_2^\infty\tfrac{dx}{x\ln x}=\ln\ln x\big\vert _2^\infty=\infty$, phân kỳ; $\int_2^\infty\tfrac{dx}{x(\ln x)^2}=-\tfrac{1}{\ln x}\big\vert _2^\infty=\tfrac{1}{\ln 2}$ hội tụ, nên chuỗi hội tụ.
4. Tỷ số $\left(\tfrac{n+1}{n}\right)^k\tfrac{1}{e}\to\tfrac{1}{e}<1$, hội tụ theo d'Alembert.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Dùng tiêu chuẩn tích phân để chứng minh $1.6\le\sum_{n=1}^\infty\tfrac{1}{n^2}\le 1.7$ chỉ từ $3$ số hạng đầu.
6. Chứng minh $\ln(N+1)\le\sum_{n=1}^N\tfrac{1}{n}\le 1+\ln N$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $S_3=1+\tfrac{1}{4}+\tfrac{1}{9}\approx 1.3611$. Phần dư $\int_4^\infty\tfrac{dx}{x^2}=\tfrac{1}{4}\le R_3\le\int_3^\infty\tfrac{dx}{x^2}=\tfrac{1}{3}$. Tổng nằm trong $[1.611,\ 1.695]$.
6. Từ chứng minh Định lý 1 với $f=\tfrac{1}{x}$: $\int_1^{N+1}\tfrac{dx}{x}\le S_N\le 1+\int_1^N\tfrac{dx}{x}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Hãy nêu tiêu chuẩn phù hợp nhất (không cần tính hết) cho từng chuỗi: (a) $\sum \dfrac{n^3+1}{n^5+2n}$; (b) $\sum \dfrac{3^n n!}{n^n}$; (c) $\sum \left(\dfrac{2n+1}{3n+2}\right)^n$; (d) $\sum \dfrac{\arctan n}{n^2}$.
8. *(Tư duy phản biện)* Một bạn phát biểu: "Nếu $\dfrac{a_{n+1}}{a_n} < 1$ với mọi $n \ge 1$ thì chuỗi số dương $\sum a_n$ chắc chắn hội tụ." Khẳng định này đúng hay sai? Hãy giải thích rõ sự khác biệt giữa $\dfrac{a_{n+1}}{a_n} < 1$ và $\lim_{n\to\infty}\dfrac{a_{n+1}}{a_n} = \rho < 1$.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. (a) So sánh giới hạn với $1/n^2$ (hội tụ); (b) D'Alembert tỷ số ($\rho = 3/e > 1$, phân kỳ); (c) Cauchy căn ($\rho = 2/3 < 1$, hội tụ); (d) So sánh trực tiếp $\dfrac{\arctan n}{n^2} < \dfrac{\pi/2}{n^2}$ (hội tụ).
8. **Sai.** Chuỗi điều hòa $a_n = \dfrac{1}{n}$ có $\dfrac{a_{n+1}}{a_n} = \dfrac{n}{n+1} < 1$ với mọi $n$, nhưng vẫn phân kỳ. Điều kiện $\lim \dfrac{a_{n+1}}{a_n} = \rho < 1$ buộc tỷ số bị chặn tách khỏi $1$ (nhỏ hơn một số $q < 1$ cố định), còn chỉ nhỏ hơn $1$ thì tỷ số có thể tiến sát $1$ quá nhanh khiến chuỗi không co kịp.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Liệu có tồn tại một ranh giới sắc nét cuối cùng giữa hội tụ và phân kỳ không? Hãy thử dãy các chuỗi:
{: start="9"}

   $$\sum \frac{1}{n}, \quad \sum \frac{1}{n\ln n}, \quad \sum \frac{1}{n\ln n \ln(\ln n)}, \quad \sum \frac{1}{n\ln n \ln(\ln n)\ln(\ln\ln n)}, \dots$$

   Dùng tiêu chuẩn tích phân, chứng minh mọi chuỗi trong thang logarit trên đều **phân kỳ** (ngày càng chậm hơn), nhưng nếu nâng lũy thừa nhân tử cuối cùng lên $1 + \varepsilon$ ($\varepsilon > 0$ nhỏ tùy ý) thì lại **hội tụ**. Không có "chuỗi phân kỳ chậm nhất" hay "chuỗi hội tụ chậm nhất".
{: start="9"}

**Bài tập bổ sung (phong cách Demidovich).**

10. Xét hội tụ bằng tiêu chuẩn so sánh giới hạn: $\displaystyle\sum_{n=1}^\infty \sin\frac{1}{n^2}$ và $\displaystyle\sum_{n=1}^\infty \frac{\sqrt{n+1}-\sqrt{n}}{n}$.
11. Xét hội tụ bằng tiêu chuẩn căn Cauchy: $\displaystyle\sum_{n=1}^\infty \left(\frac{n}{2n+1}\right)^n$ và $\displaystyle\sum_{n=1}^\infty \left(1+\frac{1}{n}\right)^{-n^2}$.
12. Xét sự hội tụ của chuỗi $\displaystyle\sum_{n=1}^\infty \frac{n!}{n^n}$ bằng tiêu chuẩn D'Alembert.
13. Tìm điều kiện của $p\in\mathbb{R}$ để chuỗi $\displaystyle\sum_{n=3}^\infty \frac{1}{n\ln n(\ln\ln n)^p}$ hội tụ.
14. Xét sự hội tụ của chuỗi $\displaystyle\sum_{n=1}^\infty \frac{1\cdot 3\cdot 5\cdots(2n-1)}{2\cdot 4\cdot 6\cdots(2n)}\cdot\frac{1}{2n+1}$.
15. Cho $\sum a_n$ ($a_n>0$) hội tụ. Chứng minh $\displaystyle\sum \frac{a_n}{1+a_n}$ và $\displaystyle\sum \frac{\sqrt{a_n}}{n}$ cũng hội tụ.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

10. (a) $\sin(1/n^2)\sim 1/n^2$, hội tụ. (b) $\dfrac{\sqrt{n+1}-\sqrt{n}}{n}=\dfrac{1}{n(\sqrt{n+1}+\sqrt{n})}\sim \dfrac{1}{2n^{3/2}}$, hội tụ.
11. (a) $\sqrt[n]{a_n}=\dfrac{n}{2n+1}\to \dfrac{1}{2}<1$, hội tụ. (b) $\sqrt[n]{a_n}=\left(1+\dfrac{1}{n}\right)^{-n}\to e^{-1}<1$, hội tụ.
12. $\dfrac{a_{n+1}}{a_n}=\left(\dfrac{n}{n+1}\right)^n \to \dfrac{1}{e} < 1$, nên chuỗi hội tụ.
13. Dùng tiêu chuẩn tích phân với $u=\ln\ln x$: hội tụ khi và chỉ khi $p>1$.
14. $\dfrac{a_n}{a_{n+1}}=\dfrac{(2n+2)(2n+3)}{(2n+1)^2}$, nên $n\left(\dfrac{a_n}{a_{n+1}}-1\right)\to \dfrac{3}{2}>1$; theo tiêu chuẩn Raabe chuỗi hội tụ.
15. (a) $\dfrac{a_n}{1+a_n}\le a_n$, hội tụ. (b) $\dfrac{\sqrt{a_n}}{n}\le \dfrac{1}{2}\left(a_n+\dfrac{1}{n^2}\right)$, mà cả $\sum a_n$ và $\sum\dfrac{1}{n^2}$ đều hội tụ nên $\sum\dfrac{\sqrt{a_n}}{n}$ hội tụ.
{: start="10"}

</details>

## Góc bài tập Demidovich: Tiêu chuẩn Raabe khi D'Alembert cho kết quả $1$

Khi tiêu chuẩn tỷ số D'Alembert $\lim \dfrac{a_{n+1}}{a_n} = 1$ (bất phân), Demidovich (Chương 8, §1) dùng **tiêu chuẩn Raabe**: tính $R = \lim_{n\to\infty} n\left(\dfrac{a_n}{a_{n+1}} - 1\right)$. Nếu $R > 1$ thì chuỗi **hội tụ**; nếu $R < 1$ thì **phân kỳ**.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Xét sự hội tụ của $\sum_{n=1}^\infty \left(\dfrac{(2n-1)!!}{(2n)!!}\right)^2$.

Ta có $\dfrac{a_n}{a_{n+1}} = \left(\dfrac{2n+2}{2n+1}\right)^2 \to 1$ (D'Alembert không kết luận được). Áp dụng Raabe:

$$R = \lim_{n\to\infty} n\left(\frac{4n^2 + 8n + 4}{4n^2 + 4n + 1} - 1\right) = \lim_{n\to\infty} \frac{n(4n + 3)}{4n^2 + 4n + 1} = 1.$$

Thực chất $a_n \sim \dfrac{1}{\pi n}$ (theo công thức Wallis), nên chuỗi **phân kỳ** như $\sum \dfrac{1}{n}$.
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Nguyên tắc nền tảng:** Chuỗi số dương ($a_n\ge 0$) hội tụ khi và chỉ khi dãy tổng riêng bị chặn trên.
- **Tích phân & Chuỗi $p$:** $\sum f(n)$ và $\int_1^\infty f(x)\,dx$ cùng tính chất; chuỗi $\sum 1/n^p$ hội tụ $\iff p>1$; phần dư $R_N$ bị kẹp giữa $\int_{N+1}^\infty f$ và $\int_N^\infty f$.
- **So sánh & So sánh giới hạn:** Đối chiếu với chuỗi $p$ (phân thức, căn, $\ln$) hoặc chuỗi hình học.
- **Tỷ số (d'Alembert) & Căn (Cauchy):** Đánh giá tốc độ co theo cấp số nhân ($\rho<1$ hội tụ, $\rho>1$ phân kỳ); bất phân tại $\rho=1$ (như mọi chuỗi $p$).
</div>
