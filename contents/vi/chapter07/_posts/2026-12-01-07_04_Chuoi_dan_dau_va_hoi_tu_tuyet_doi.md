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

- giải thích trực giác "con lắc thu hẹp" của chuỗi đan dấu trên trục số;
- phát biểu, chứng minh tiêu chuẩn Leibniz và ước lượng ngay sai số cắt cụt $\lvert S - S_N\rvert \le b_{N+1}$;
- phân biệt rạch ròi hai cơ chế hội tụ: **hội tụ tuyệt đối** và **bán hội tụ** (hội tụ có điều kiện);
- chứng minh hội tụ tuyệt đối kéo theo hội tụ và áp dụng tiêu chuẩn tỷ số/căn cho chuỗi có dấu bất kỳ.

</div>

## 1. Bài toán mở đầu: Phép bù trừ dấu có cứu được chuỗi phân kỳ?

Ở bài 07_02, ta đã biết chuỗi điều hòa $1+\tfrac{1}{2}+\tfrac{1}{3}+\cdots$ phân kỳ ra vô cùng. Nhưng hãy tưởng tượng một bài toán vật lý thực tế: trên một đường thẳng dài vô tận có một hàng ion dương và âm xếp xen kẽ cách đều nhau khoảng $d$. Thế năng tĩnh điện tác dụng lên một ion gốc tỷ lệ với tổng:

$$1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \frac{1}{5} - \cdots$$

Các số hạng không còn cùng dấu dương nữa, mà **đan dấu** cộng rồi trừ liên tiếp. Nhiều khai triển hàm số quan trọng trong giải tích và tính toán số (như $e^{-1}$, $\sin x$, $\arctan x$) cũng có dạng đan dấu như vậy.

Hai câu hỏi chính đặt ra:
1. Liệu sự bù trừ giữa số hạng dương và âm có đủ giúp chuỗi điều hòa đan dấu hội tụ về một giá trị hữu hạn không?
2. Nếu một chuỗi chỉ hội tụ nhờ "cân bằng cộng–trừ" chứ không hội tụ khi lấy trị tuyệt đối, nó khác gì với chuỗi hội tụ tuyệt đối?

## 2. Trực giác hình học: Con lắc thu hẹp trên trục số

![Tổng riêng chuỗi điều hòa đan dấu hội tụ về ln 2]({{ site.baseurl }}/img/chapter07/07_04_alternating_series.svg)
*Các tổng riêng $S_n$ của chuỗi $1 - \frac{1}{2} + \frac{1}{3} - \cdots$ dao động kẹp chặt dần về $\ln 2 \approx 0{,}693$.*

Hãy hình dung bạn đứng tại gốc $0$ trên trục số thực và đi theo các bước của chuỗi đan dấu $b_1 - b_2 + b_3 - b_4 + \cdots$ (với $b_n > 0$ giảm dần về $0$):
- Bước 1: Tiến sang phải $b_1$ đến $S_1 = b_1$.
- Bước 2: Lùi sang trái $b_2 < b_1$, nên $S_2 = b_1 - b_2$ vẫn nằm bên phải $0$ ($0 < S_2 < S_1$).
- Bước 3: Tiến sang phải $b_3 < b_2$, nên $S_3$ nằm giữa $S_2$ và $S_1$ ($S_2 < S_3 < S_1$).
- Bước 4: Lùi sang trái $b_4 < b_3$, nên $S_4$ nằm giữa $S_2$ và $S_3$ ($S_2 < S_4 < S_3 < S_1$).

Mỗi lần bước, bạn đảo chiều và **không bao giờ vượt ra khỏi đoạn được tạo bởi hai điểm dừng trước đó**. Các đoạn lồng nhau $[S_2, S_1] \supset [S_2, S_3] \supset [S_4, S_3] \supset \cdots$ có độ dài $b_2, b_3, b_4, \dots \to 0$, nên chúng siết chặt lại quanh đúng **một điểm giới hạn $S$ duy nhất**! Hơn nữa, vì $S$ luôn bị kẹp giữa $S_N$ và $S_{N+1}$, khoảng cách từ điểm dừng hiện tại $S_N$ tới đích $S$ không bao giờ lớn hơn đúng một bước nhảy tiếp theo $b_{N+1}$.

### Video ngắn: Chuỗi đan dấu và hội tụ tuyệt đối

{% include reel.html src="calc-0704-alternating-absolute-series.mp4" caption="Tiêu chuẩn Leibniz cho chuỗi đan dấu thu hẹp, phân biệt hội tụ tuyệt đối và bán hội tụ, nghịch lý sắp xếp lại Riemann và ước lượng phần dư chuỗi đan dấu (video có lời, khoảng 3 phút 3 giây)." %}

{% include reel.html src="calc-0704-alternating-leibniz-test.mp4" caption="Trực giác con lắc thu hẹp của tiêu chuẩn Leibniz, ước lượng sai số |R_N| ≤ b_{N+1} và 3 cái bẫy phổ biến khi xét chuỗi đan dấu (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 3. Khám phá quy luật: Thí nghiệm số với chuỗi điều hòa đan dấu

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét chuỗi điều hòa đan dấu $S = 1 - \dfrac{1}{2} + \dfrac{1}{3} - \dfrac{1}{4} + \cdots$ (biết trước tổng đúng là $S = \ln 2 \approx 0.693147$). Quan sát các tổng riêng $S_N$:

| $N$ | $1$ | $2$ | $3$ | $4$ | $5$ | $10$ | $100$ |
|---|---|---|---|---|---|---|---|
| $S_N$ | $1.00000$ | $0.50000$ | $0.83333$ | $0.58333$ | $0.78333$ | $0.64563$ | $0.68817$ |
| Sai số $S - S_N$ | $-0.30685$ | $+0.19315$ | $-0.14019$ | $+0.10981$ | $-0.09019$ | $+0.04751$ | $+0.00498$ |
| Số hạng kế $b_{N+1}$ | $0.50000$ | $0.33333$ | $0.25000$ | $0.20000$ | $0.16667$ | $0.09091$ | $0.00990$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Các tổng riêng lẻ ($S_1, S_3, S_5$) nằm bên nào của $\ln 2$? Các tổng riêng chẵn ($S_2, S_4, S_{10}, S_{100}$) nằm bên nào?
2. So sánh $\lvert S - S_N\rvert$ với số hạng kế tiếp $b_{N+1}$ ở từng cột: có khi nào sai số vượt quá $b_{N+1}$ không?
3. Dấu của $S - S_N$ liên hệ thế nào với dấu của số hạng đầu tiên bị bỏ đi $(-1)^N b_{N+1}$?
4. Tại $N = 100$, sai số vẫn còn cỡ $0.005$! Tại sao chuỗi này hội tụ chậm như vậy so với chuỗi $\sum \tfrac{(-1)^{n+1}}{n^4}$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Tổng riêng lẻ luôn lớn hơn $\ln 2$ và giảm dần; tổng riêng chẵn luôn nhỏ hơn $\ln 2$ và tăng dần.
2. $\lvert S - S_N\rvert$ luôn nhỏ hơn (thực tế vào khoảng một nửa) $b_{N+1}$ tại mọi $N$.
3. $S - S_N$ luôn **cùng dấu** với số hạng đầu tiên bị bỏ đi (khi $N$ chẵn thì bỏ đi $+b_{N+1} > 0$ nên $S - S_N > 0$; khi $N$ lẻ thì bỏ đi $-b_{N+1} < 0$ nên $S - S_N < 0$).
4. Vì $b_{N+1} = \dfrac{1}{N+1}$ giảm rất chậm (muốn sai số $< 10^{-4}$ cần tới $N \approx 10^4$ số hạng). Đây là đặc trưng phổ biến của các chuỗi *bán hội tụ*.

</details>
</div>

## 4. Định nghĩa và các định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chuỗi đan dấu).** Chuỗi **đan dấu** có dạng $\sum_{n\ge 1}(-1)^{n+1}b_n=b_1-b_2+b_3-\cdots$ (hoặc đổi dấu tất cả các số hạng) với $b_n>0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn Leibniz).** Nếu dãy $(b_n)$ dương, đơn điệu giảm ($b_{n+1}\le b_n$) và $\lim_{n\to\infty} b_n = 0$ thì chuỗi đan dấu $\sum_{n=1}^\infty (-1)^{n+1}b_n$ hội tụ đến một tổng $S$. Hơn nữa, với mọi $N$:

$$\lvert S-S_N\rvert \le b_{N+1},$$

đồng thời sai số $S-S_N$ cùng dấu với số hạng đầu tiên bị bỏ đi.
</div>

Khi chuỗi không nhất thiết đan dấu đều đặn (chẳng hạn $\sum \dfrac{\sin n}{n^2}$), ta có một công cụ tổng quát hơn dựa trên độ lớn của số hạng:

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hội tụ tuyệt đối và bán hội tụ).** Chuỗi $\sum a_n$ được gọi là **hội tụ tuyệt đối** nếu chuỗi các trị tuyệt đối $\sum \lvert a_n\rvert$ hội tụ. Chuỗi $\sum a_n$ hội tụ nhưng $\sum \lvert a_n\rvert$ phân kỳ được gọi là **bán hội tụ** (hay *hội tụ có điều kiện*).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hội tụ tuyệt đối kéo theo hội tụ).** Nếu $\sum \lvert a_n\rvert$ hội tụ thì $\sum a_n$ cũng hội tụ, và $\left\lvert \sum a_n\right\rvert \le \sum \lvert a_n\rvert$.
</div>

## 5. Chứng minh và bản chất toán học: Tại sao lại thế?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1 (Leibniz).** Xét dãy các tổng riêng chẵn $(S_{2m})$:

$$S_{2m+2}=S_{2m}+(b_{2m+1}-b_{2m+2})\ge S_{2m},$$

vì $b_n$ giảm nên $b_{2m+1}-b_{2m+2}\ge 0$. Vậy $(S_{2m})$ tăng. Mặt khác, nhóm theo cặp từ số hạng thứ $2$:

$$S_{2m}=b_1-(b_2-b_3)-\cdots-(b_{2m-2}-b_{2m-1})-b_{2m}\le b_1.$$

Theo Định lý dãy đơn điệu bị chặn (bài 07_01), $(S_{2m})$ hội tụ về một giới hạn $S$. Vì $S_{2m+1}=S_{2m}+b_{2m+1}$ và $b_{2m+1}\to 0$, dãy tổng riêng lẻ $(S_{2m+1})$ cũng hội tụ về $S$. Do cả hai dãy con chẵn và lẻ cùng tiến về $S$, toàn bộ dãy $(S_N)$ hội tụ về $S$.

Hơn nữa, vì $(S_{2m})$ tăng về $S$ và $(S_{2m+1})$ giảm về $S$, ta luôn có $S_{2m}\le S\le S_{2m+1}$ với mọi $m$: $S$ luôn bị kẹp giữa hai tổng riêng liên tiếp. Do đó $\lvert S-S_N\rvert \le\lvert S_{N+1}-S_N\rvert =b_{N+1}$, và dấu của $S-S_N$ trùng với dấu của $S_{N+1}-S_N = (-1)^N b_{N+1}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2 (Hội tụ tuyệt đối $\implies$ Hội tụ).** Với mọi $n$, ta có bất đẳng thức $0\le a_n+\lvert a_n\rvert \le 2\lvert a_n\rvert$. Vì $\sum \lvert a_n\rvert$ hội tụ, theo tiêu chuẩn so sánh chuỗi số dương, chuỗi $\sum(a_n+\lvert a_n\rvert)$ hội tụ. Viết lại:

$$a_n = \bigl(a_n + \lvert a_n\rvert\bigr) - \lvert a_n\rvert.$$

Là hiệu của hai chuỗi hội tụ, $\sum a_n$ chắc chắn hội tụ!
</div>

**Điểm cần lưu ý ("Hai thế giới hội tụ"):**
- **Hội tụ tuyệt đối** là sự hội tụ *bền vững*: độ lớn $\lvert a_n\rvert$ tự nó đã co đủ nhanh để tổng hữu hạn, bất chấp dấu của các số hạng có đổi loạn xạ thế nào. Nhờ thế, tiêu chuẩn tỷ số và căn (bài 07_03) áp dụng cho $\lvert a_n\rvert$ cho phép kết luận thẳng chuỗi hội tụ tuyệt đối khi $\rho < 1$ (và phân kỳ khi $\rho > 1$ vì $a_n \not\to 0$).
- **Bán hội tụ** là sự hội tụ *mong manh*: phần dương cộng riêng ra $+\infty$, phần âm cộng riêng ra $-\infty$ (ta sẽ thấy rõ điều này ở bài 07_05), nhưng nhờ thứ tự đan xen mà hai nửa vô hạn triệt tiêu nhau tạo ra một giới hạn hữu hạn! Chính vì thế, chỉ cần thay đổi thứ tự cộng ở chuỗi bán hội tụ, tổng có thể biến đổi thành bất kỳ số nào (Định lý Riemann, bài 07_05).

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($1/e$).** Ở chương 8 ta sẽ chứng minh $\dfrac{1}{e}=\sum_{n\ge 0}\dfrac{(-1)^n}{n!}=1-1+\tfrac{1}{2}-\tfrac{1}{6}+\tfrac{1}{24}-\tfrac{1}{120}+\cdots$. Cộng đến $n=5$:

$$S_5 = 1-1+0.5-0.16667+0.04167-0.00833=0.36667.$$

Theo Định lý 1, sai số không vượt quá số hạng kế tiếp $\tfrac{1}{6!}=\tfrac{1}{720}\approx 0.00139$. Thực tế $\tfrac{1}{e}\approx 0.367879$, sai số là $0.00121 < 0.00139$ và mang dấu dương (cùng dấu với $+\tfrac{1}{720}$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cần bao nhiêu số hạng?).** Để tính $\sum_{n\ge 1}\dfrac{(-1)^{n+1}}{n^4}$ với sai số dưới $10^{-4}$, ta chỉ cần giải $\tfrac{1}{(N+1)^4}<10^{-4}$, tức $N+1>10$, nghĩa là chỉ cần $N=10$ số hạng. Ngược lại, với chuỗi điều hòa đan dấu $1-\tfrac{1}{2}+\tfrac{1}{3}-\cdots$, cần tới $N\ge 10^4$ số hạng để đảm bảo cùng độ chính xác theo chặn Leibniz!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phân loại hội tụ tuyệt đối và bán hội tụ).**

- $\sum\dfrac{(-1)^n}{n^2}$ **hội tụ tuyệt đối** (vì $\sum \tfrac{1}{n^2}$ hội tụ, $p=2>1$).
- $\sum\dfrac{(-1)^{n+1}}{n}$ **bán hội tụ**: hội tụ theo Leibniz (tổng bằng $\ln 2$), nhưng chuỗi trị tuyệt đối là chuỗi điều hòa phân kỳ.
- $\sum\dfrac{\sin n}{n^2}$ (dấu thay đổi không đều đặn): $\left\lvert\dfrac{\sin n}{n^2}\right\rvert\le\dfrac{1}{n^2}$, nên **hội tụ tuyệt đối** (và do đó hội tụ).
- **Tổng quát họ $p$ đan dấu:** $\sum\dfrac{(-1)^n}{n^p}$ hội tụ tuyệt đối khi $p>1$, bán hội tụ khi $0<p\le 1$, và phân kỳ khi $p\le 0$ (số hạng không dần về $0$).
</div>

## 6. Ứng dụng

### Nhóm A – Vật lý chất rắn (Mạng tinh thể ion)

- **Thế năng của tinh thể (Hằng số Madelung):** Quay lại bài toán mở đầu, trong một chuỗi 1 chiều các ion dương và âm xen kẽ cách nhau khoảng $d$, thế năng tương tác tĩnh điện của một ion tỷ lệ với:

  $$M_{1\text{D}} = 2\left(1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots\right) = 2\ln 2 \approx 1.3863.$$

  Đây là một chuỗi bán hội tụ. Khi mở rộng sang mạng tinh thể 3 chiều thực tế (như muối ăn NaCl), các tổng tương tự trở nên **cực kỳ nhạy cảm với thứ tự cộng** (cộng theo từng lớp lập phương hay từng hình cầu có thể cho kết quả khác nhau hoặc phân kỳ!). Vì thế, các nhà vật lý chất rắn phải phát triển kỹ thuật cộng đặc biệt gọi là **phép cộng Ewald** để tách chuỗi thành hai phần hội tụ tuyệt đối rất nhanh.

### Nhóm B – Tính toán số (Ước lượng sai số miễn phí)

- **Đánh giá độ chính xác của xấp xỉ Taylor:** Khi một hàm có khai triển đan dấu với độ lớn số hạng giảm dần về $0$, chẳng hạn $\sin x = x - \dfrac{x^3}{3!} + \dfrac{x^5}{5!} - \cdots$ với $\lvert x\rvert \le 1$, Định lý 1 cho ngay cận trên sai số mà không cần đạo hàm cấp cao:

  $$\lvert \sin x - x\rvert \le \frac{\lvert x\rvert^3}{6}.$$

  Với $x = 0.1\text{ rad}$, phép xấp xỉ góc nhỏ $\sin x \approx x$ có sai số đảm bảo nhỏ hơn $\tfrac{0.001}{6} \approx 1.67 \times 10^{-4}$.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**, kèm phần bài tập bổ sung theo phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Xét hội tụ tuyệt đối, bán hội tụ hay phân kỳ: $\sum\dfrac{(-1)^n}{\sqrt{n}}$, $\sum\dfrac{(-1)^n n}{n+1}$, $\sum\dfrac{(-1)^n}{2^n}$.
2. Tính gần đúng $\sum_{n\ge 1}\dfrac{(-1)^{n+1}}{n^3}$ với sai số dưới $0.01$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Bán hội tụ; phân kỳ (số hạng không dần về $0$); hội tụ tuyệt đối.
2. Cần $\tfrac{1}{(N+1)^3}<0.01$, tức $N=4$: $S_4 = 1-\tfrac{1}{8}+\tfrac{1}{27}-\tfrac{1}{64}\approx 0.896$ (giá trị thật $0.9015$, sai số thực tế $0.0055 < 0.01$).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh $\sum_{n\ge 2}\dfrac{(-1)^n}{\ln n}$ bán hội tụ.
4. Với giá trị nào của $x\in\mathbb{R}$ thì $\sum_{n=1}^\infty\dfrac{x^n}{n}$ hội tụ tuyệt đối, bán hội tụ, phân kỳ?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\tfrac{1}{\ln n}$ dương, giảm về $0$: hội tụ theo Leibniz. Nhưng $\tfrac{1}{\ln n}>\tfrac{1}{n}$ với mọi $n\ge 2$ nên chuỗi trị tuyệt đối phân kỳ.
4. Tỷ số $\left\lvert \dfrac{x^{n+1}/(n+1)}{x^n/n}\right\rvert \to \lvert x\rvert$: hội tụ tuyệt đối khi $\lvert x\rvert < 1$, phân kỳ khi $\lvert x\rvert > 1$. Tại $x=1$ là chuỗi điều hòa nên phân kỳ; tại $x=-1$ là chuỗi điều hòa đan dấu nên bán hội tụ.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Giải thích vì sao điều kiện "$b_n$ giảm" là cần thiết trong tiêu chuẩn Leibniz: xét chuỗi $\tfrac{1}{\sqrt{2}-1}-\tfrac{1}{\sqrt{2}+1}+\tfrac{1}{\sqrt{3}-1}-\tfrac{1}{\sqrt{3}+1}+\cdots$.
6. Chứng minh rằng nếu $\sum a_n$ hội tụ tuyệt đối thì $\sum a_n^2$ hội tụ. Điều ngược lại có đúng không?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Mỗi cặp hai số hạng liên tiếp gộp lại bằng $\dfrac{1}{\sqrt{n}-1}-\dfrac{1}{\sqrt{n}+1}=\dfrac{2}{n-1}$, nên tổng các cặp phân kỳ như chuỗi điều hòa, dù chuỗi đan dấu và $b_n\to 0$ (nhưng $b_n$ không đơn điệu giảm).
6. Vì $\sum\lvert a_n\rvert$ hội tụ nên $\lvert a_n\rvert\to 0$, suy ra $\lvert a_n\rvert<1$ khi $n$ đủ lớn, do đó $a_n^2\le\lvert a_n\rvert$, kéo theo $\sum a_n^2$ hội tụ theo so sánh. Chiều ngược lại **sai**: lấy $a_n=\tfrac{1}{n}$ (hoặc $\tfrac{(-1)^n}{n}$ vẫn đúng, còn $a_n=\tfrac{1}{n}$ có $\sum a_n^2$ hội tụ nhưng $\sum a_n$ phân kỳ).
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Xét hai chuỗi:
{: start="7"}

   $$A = \sum_{n=1}^\infty \frac{(-1)^n}{n + (-1)^n \sqrt{n}} \qquad \text{và} \qquad B = \sum_{n=2}^\infty \frac{(-1)^n}{\sqrt{n} + (-1)^n}.$$

   Tại sao không thể áp dụng trực tiếp tiêu chuẩn Leibniz cho $B$ một cách máy móc bằng cách đặt $b_n = \dfrac{1}{\sqrt{n}+(-1)^n}$? Hãy kiểm tra xem $B$ thực sự hội tụ hay phân kỳ!
8. *(Tư duy tốc độ)* Muốn tính $\sum_{n=1}^\infty \dfrac{(-1)^{n+1}}{n}$ và $\sum_{n=1}^\infty \dfrac{(-1)^{n+1}}{n^4}$ đến sai số $10^{-4}$, lượng công việc chênh lệch bao nhiêu lần? Tại sao cả hai cùng hội tụ theo Leibniz nhưng tốc độ lại một trời một vực?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Với $B$, dãy $b_n = \dfrac{1}{\sqrt{n}+(-1)^n}$ không đơn điệu giảm! Viết lại $\dfrac{(-1)^n}{\sqrt{n}+(-1)^n} = \dfrac{(-1)^n}{\sqrt{n}} - \dfrac{1}{n + (-1)^n\sqrt{n}}$. Chuỗi đầu $\sum \dfrac{(-1)^n}{\sqrt{n}}$ hội tụ theo Leibniz, nhưng chuỗi sau tương đương $\sum \dfrac{1}{n}$ nên **phân kỳ**; vậy $B$ **phân kỳ**!
8. Chuỗi thứ hai chỉ cần $N = 10$ số hạng, chuỗi thứ nhất cần $N = 10^4$ số hạng (chênh nhau $1000$ lần!). Nguyên nhân là chặn sai số Leibniz tỷ lệ trực tiếp với $b_{N+1}$: một bên co theo $N^{-4}$, một bên chỉ co theo $N^{-1}$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tiêu chuẩn Leibniz chỉ áp dụng cho dấu $(-1)^{n+1}$ luân phiên đều đặn. Nếu dấu dao động theo $\sin n$ hay $\cos(nx)$ thì sao? Hãy tìm hiểu **Tiêu chuẩn Dirichlet** (nếu tổng riêng $\sum_{k=1}^n a_k$ bị chặn và dãy $b_n \ge 0$ đơn điệu giảm về $0$ thì $\sum a_n b_n$ hội tụ) — tiêu chuẩn Leibniz thực chất là trường hợp riêng với $a_n = (-1)^{n+1}$! (Xem thêm bài 15 bên dưới với chuỗi $\sum \dfrac{\sin n}{n}$.)
{: start="9"}

**Bài tập bổ sung (phong cách Demidovich).**

10. Xét hội tụ tuyệt đối, bán hội tụ hay phân kỳ: $\displaystyle\sum_{n=1}^\infty (-1)^n \frac{n}{n^2+1}$ và $\displaystyle\sum_{n=1}^\infty \frac{\cos(n\alpha)}{n^2}$ ($\alpha\in\mathbb{R}$).
11. Với giá trị nào của $p>0$ thì chuỗi $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^p}$ hội tụ tuyệt đối, bán hội tụ?
12. Cần lấy ít nhất bao nhiêu số hạng đầu của $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n!}$ để sai số xấp xỉ tổng nhỏ hơn $10^{-4}$?
13. Xét sự hội tụ (tuyệt đối hay bán hội tụ) của chuỗi $\displaystyle\sum_{n=2}^\infty \frac{(-1)^n}{n + (-1)^n}$.
14. Chứng minh nếu $\sum a_n$ hội tụ tuyệt đối và $(b_n)$ là dãy bị chặn thì $\sum a_n b_n$ hội tụ tuyệt đối.
15. (Tiêu chuẩn Dirichlet) Chứng minh chuỗi $\displaystyle\sum_{n=1}^\infty \frac{\sin n}{n}$ hội tụ (gợi ý: chứng minh tổng riêng $S_n=\sum_{k=1}^n \sin k$ bị chặn rồi dùng phép biến đổi Abel).
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

10. (a) Bán hội tụ: $b_n=\dfrac{n}{n^2+1}$ giảm về $0$ nên hội tụ theo Leibniz, nhưng $\sum \dfrac{n}{n^2+1}$ phân kỳ. (b) Hội tụ tuyệt đối vì $\left\lvert\dfrac{\cos(n\alpha)}{n^2}\right\rvert\le \dfrac{1}{n^2}$.
11. Hội tụ tuyệt đối khi $p>1$; bán hội tụ khi $0<p\le 1$.
12. Sai số $\lvert R_N\rvert \le \dfrac{1}{(N+1)!}<10^{-4} \iff (N+1)!>10000$. Vì $7!=5040$, $8!=40320$, cần $N\ge 7$.
13. Viết $\dfrac{(-1)^n}{n+(-1)^n} = \dfrac{(-1)^n}{n} - \dfrac{1}{n(n+(-1)^n)}$; hiệu của hai chuỗi hội tụ nên chuỗi hội tụ, và vì trị tuyệt đối tương đương $\dfrac{1}{n}$ nên chuỗi bán hội tụ.
14. Với $\lvert b_n\rvert \le M$, ta có $\lvert a_n b_n\rvert \le M\lvert a_n\rvert$, nên hội tụ tuyệt đối theo tiêu chuẩn so sánh.
15. $S_n=\sum_{k=1}^n \sin k = \dfrac{\cos(1/2)-\cos(n+1/2)}{2\sin(1/2)}$ bị chặn. Biến đổi Abel: $\sum_{n=1}^N \dfrac{\sin n}{n} = \dfrac{S_N}{N} + \sum_{n=1}^{N-1} S_n\left(\dfrac{1}{n}-\dfrac{1}{n+1}\right)$, vế phải hội tụ tuyệt đối khi $N\to\infty$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tiêu chuẩn Leibniz:** Nếu $b_n>0$ đơn điệu giảm về $0$ thì chuỗi đan dấu $\sum(-1)^{n+1}b_n$ hội tụ về $S$, tổng bị kẹp giữa hai tổng riêng liên tiếp, nên sai số $\lvert S-S_N\rvert \le b_{N+1}$ (và cùng dấu với số hạng đầu tiên bị bỏ đi).
- **Hội tụ tuyệt đối ($\sum\lvert a_n\rvert<\infty$):** Kéo theo hội tụ thường, bền vững với mọi phép đổi dấu hay sắp xếp lại; kiểm tra được bằng tiêu chuẩn tỷ số hoặc căn trên $\lvert a_n\rvert$.
- **Bán hội tụ ($\sum a_n$ hội tụ nhưng $\sum\lvert a_n\rvert=\infty$):** Ví dụ kinh điển $\sum\tfrac{(-1)^{n+1}}{n}=\ln 2$; thường hội tụ chậm và nhạy cảm với thứ tự cộng.
</div>
