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

- thấy vì sao phép cộng vô hạn không tự động giao hoán: sắp xếp lại số hạng có thể làm đổi tổng của chuỗi bán hội tụ;
- hiểu trực giác và thuật toán tham lam trong định lý sắp xếp lại của Riemann;
- chứng minh được chuỗi hội tụ tuyệt đối có tổng bất biến dưới mọi phép sắp xếp lại (Định lý Dirichlet);
- nhân hai chuỗi bằng tích Cauchy, biết điều kiện hội tụ (Định lý Mertens) và phản ví dụ khi thiếu hội tụ tuyệt đối.

</div>

## 1. Bài toán mở đầu: Phép cộng vô hạn có giao hoán không?

Với một tổng hữu hạn, ta luôn tin chắc $a + b = b + a$: đổi thứ tự cộng không bao giờ làm thay đổi kết quả. Nhưng hãy xét hai tình huống trong tính toán hiện đại và giải tích:
1. **Cộng song song trên GPU:** Khi hàng nghìn luồng tính toán cộng một chuỗi vô hạn (hoặc rất lớn) theo các thứ tự gom nhóm khác nhau, liệu kết quả có luôn hội tụ về cùng một giá trị không?
2. **Nhân hai chuỗi vô hạn:** Ta muốn nhân hai khai triển chuỗi $\left(\sum_{n=0}^\infty a_n\right)\left(\sum_{n=0}^\infty b_n\right)$ giống như nhân hai đa thức — tức là mở tung mọi tích $a_i b_j$ rồi sắp xếp lại theo đường chéo $i + j = n$. Liệu tổng mới có bằng tích hai tổng cũ $AB$ không?

Câu trả lời gây bất ngờ bậc nhất của giải tích thế kỷ 19 là: **tính chất giao hoán có thể sụp đổ hoàn toàn với chuỗi vô hạn**, trừ khi chuỗi hội tụ *tuyệt đối*!

## 2. Trực giác hình học: Hai chiếc kho vô tận

![Sắp xếp lại chuỗi bán hội tụ làm thay đổi tổng]({{ site.baseurl }}/img/chapter07/07_05_rearrangement_cauchy.svg)
*Chuỗi bán hội tụ khi đổi thứ tự cộng hai số dương trước một số âm cho tổng mới $\frac{3}{2}\ln 2$ khác hẳn $\ln 2$ ban đầu.*

Tại sao chỉ đổi thứ tự cộng lại có thể làm thay đổi tổng? Hãy hình dung một chuỗi bán hội tụ như $1 - \tfrac{1}{2} + \tfrac{1}{3} - \tfrac{1}{4} + \cdots$ dưới dạng **hai chiếc kho chứa số hạng**:
- **Kho dương** gồm $1, \tfrac{1}{3}, \tfrac{1}{5}, \tfrac{1}{7}, \dots$ (tổng bằng $+\infty$!).
- **Kho âm** gồm $-\tfrac{1}{2}, -\tfrac{1}{4}, -\tfrac{1}{6}, -\tfrac{1}{8}, \dots$ (tổng bằng $-\infty$!).

Cả hai kho đều chứa vô hạn năng lượng, nhưng từng viên gạch trong kho nhỏ dần về $0$. Nhờ vậy, bạn có thể đóng vai một "người điều khiển tham lam": muốn đưa tổng tới bất kỳ mục tiêu $L$ nào (ví dụ $L = 1.5$, $L = -100$, hay thậm chí $+\infty$), bạn chỉ cần bốc từ kho dương cho đến khi vừa vượt qua $L$, rồi quay sang bốc từ kho âm cho đến khi vừa tụt xuống dưới $L$, và lặp lại mãi!

Ngược lại, với chuỗi **hội tụ tuyệt đối** ($\sum \lvert a_n\rvert < \infty$), cả kho dương lẫn kho âm đều **hữu hạn**: sau chỉ số $N$, toàn bộ phần đuôi cộng dồn lại cũng không đủ sức dịch tổng đi quá $\varepsilon$, dù bạn xáo trộn thứ tự thế nào đi nữa!

## 3. Khám phá quy luật: Thí nghiệm "1 dương – 2 âm"

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Ta biết chuỗi điều hoà đan dấu gốc $S = 1 - \tfrac{1}{2} + \tfrac{1}{3} - \tfrac{1}{4} + \cdots = \ln 2 \approx 0.693147$. Bây giờ, không thêm bớt bất kỳ số hạng nào, ta chỉ **đổi thứ tự**: cứ lấy $1$ số hạng dương rồi lấy $2$ số hạng âm liên tiếp:

$$\left(1-\frac{1}{2}\right)-\frac{1}{4}+\left(\frac{1}{3}-\frac{1}{6}\right)-\frac{1}{8}+\left(\frac{1}{5}-\frac{1}{10}\right)-\frac{1}{12}+\cdots$$

Gọi $T_k$ là tổng sau $k$ nhóm (mỗi nhóm gồm $3$ số hạng: $1$ dương và $2$ âm):

| Số nhóm $k$ | $1$ | $2$ | $5$ | $10$ | $100$ | $200\,000$ |
|---|---|---|---|---|---|---|
| Tổng $T_k$ | $0.25000$ | $0.29167$ | $0.32826$ | $0.33725$ | $0.34574$ | $0.346573$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau từ thí nghiệm trên:
1. Rút gọn biểu thức trong ngoặc $\left(\dfrac{1}{2k-1} - \dfrac{1}{2(2k-1)}\right)$ rồi ghép với $-\dfrac{1}{4k}$: chuỗi mới thực chất bằng bao nhiêu lần chuỗi gốc?
2. Giá trị $0.346573$ bằng bao nhiêu phần của $\ln 2 \approx 0.693147$?
3. Liệu có số hạng nào của chuỗi gốc bị bỏ sót hay lặp lại trong cách xếp mới không?
4. Nếu thay bằng chuỗi hội tụ tuyệt đối $1 - \dfrac{1}{4} + \dfrac{1}{9} - \dfrac{1}{16} + \cdots$, trò xếp "1 dương – 2 âm" có làm đổi tổng được không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Mỗi cặp trong ngoặc cho $\dfrac{1}{2(2k-1)}$, nên chuỗi mới là:

   $$\frac{1}{2} - \frac{1}{4} + \frac{1}{6} - \frac{1}{8} + \cdots = \frac{1}{2}\left(1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots\right) = \frac{1}{2}\ln 2.$$

2. Đúng bằng **một nửa** tổng ban đầu ($\tfrac{1}{2}\ln 2 \approx 0.346574$).
3. Không hề bỏ sót hay lặp lại! Mọi số hạng dương $\tfrac{1}{2k-1}$ xuất hiện đúng một lần, mọi số hạng âm $-\tfrac{1}{2m}$ cũng xuất hiện đúng một lần (lần lượt ở vị trí chẵn thứ nhất và thứ hai của nhóm).
4. **Không!** Vì $1 + \tfrac{1}{4} + \tfrac{1}{9} + \cdots < \infty$, tổng sau khi xếp lại vẫn giữ nguyên tuyệt đối (Định lý Dirichlet).
{: start="2"}

</details>
</div>

## 4. Định nghĩa và các định lý chuẩn xác

### Sắp xếp lại chuỗi: Riemann và Dirichlet

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý sắp xếp lại của Riemann).** Nếu $\sum a_n$ **bán hội tụ** thì với mọi giá trị $L$ (kể cả mọi số thực hữu hạn lẫn $+\infty$ hay $-\infty$), tồn tại một cách sắp xếp lại các số hạng của chuỗi để chuỗi mới hội tụ (hoặc phân kỳ ra $\pm\infty$) đến đúng $L$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dirichlet).** Nếu $\sum a_n$ **hội tụ tuyệt đối** thì mọi cách sắp xếp lại các số hạng đều hội tụ tuyệt đối và cho **cùng một tổng**.
</div>

### Tích Cauchy của hai chuỗi

Để nhân hai chuỗi $\sum_{n\ge 0} a_n$ và $\sum_{n\ge 0} b_n$, ta gom các tích $a_k b_{n-k}$ có cùng tổng chỉ số $n$, giống hệt quy tắc nhân hai đa thức:

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích Cauchy).** **Tích Cauchy** của hai chuỗi $\sum_{n\ge 0}a_n$ và $\sum_{n\ge 0}b_n$ là chuỗi $\sum_{n\ge 0}c_n$ với số hạng tổng quát:

$$c_n = \sum_{k=0}^n a_k b_{n-k} = a_0 b_n + a_1 b_{n-1} + \dots + a_n b_0.$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Mertens).** Nếu $\sum_{n=0}^\infty a_n = A$ **hội tụ tuyệt đối** và $\sum_{n=0}^\infty b_n = B$ hội tụ (có thể chỉ bán hội tụ) thì tích Cauchy $\sum_{n=0}^\infty c_n$ hội tụ và có tổng bằng $AB$. (Nếu cả hai cùng hội tụ tuyệt đối thì tích Cauchy cũng hội tụ tuyệt đối.)
</div>

## 5. Chứng minh và bản chất toán học: Tại sao lại thế?

<div class="textbook-proof" markdown="1">
**Ý chứng minh Định lý 1 (Riemann).** Tách các số hạng của chuỗi thành dãy số dương $p_1, p_2, \dots$ và dãy số âm $-q_1, -q_2, \dots$ (với $p_k, q_k > 0$). Vì $\sum a_n$ hội tụ nhưng $\sum\lvert a_n\rvert =\infty$, cả hai chuỗi $\sum p_k$ và $\sum q_k$ đều phải **phân kỳ** ra $+\infty$ (bởi nếu một trong hai hội tụ, từ hiệu hữu hạn của hai phần suy ra phần kia cũng hội tụ, kéo theo $\sum\lvert a_n\rvert$ hội tụ — mâu thuẫn!), đồng thời $p_k, q_k \to 0$.

Áp dụng thuật toán tham lam cho mục tiêu hữu hạn $L$:
1. Cộng lần lượt các số $p_k$ cho đến khi tổng lần đầu vượt quá $L$; dừng.
2. Cộng tiếp các số $-q_k$ cho đến khi tổng lần đầu tụt xuống dưới $L$; dừng.
3. Lặp lại hai bước trên mãi mãi.

Vì $\sum p_k = \infty$ và $\sum q_k = \infty$ nên quá trình không bao giờ bị kẹt. Mỗi lần đổi chiều, tổng riêng cách $L$ không quá độ lớn số hạng cuối cùng vừa lấy; mà $p_k, q_k \to 0$, nên tổng riêng hội tụ đúng về $L$!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đạt tổng $L = 1.5$ từ chuỗi điều hoà đan dấu).** Áp dụng thuật toán trên cho $1-\tfrac{1}{2}+\tfrac{1}{3}-\cdots$ với mục tiêu $L=1.5$:

- Lấy dương: $1+\tfrac{1}{3}+\tfrac{1}{5}=1.5333>1.5$; dừng.
- Lấy âm: $-\tfrac{1}{2}$ cho $1.0333<1.5$; dừng.
- Lấy dương: $+\tfrac{1}{7}+\tfrac{1}{9}+\tfrac{1}{11}+\tfrac{1}{13}+\tfrac{1}{15}$ cho $1.5218>1.5$; dừng.
- Lấy âm: $-\tfrac{1}{4}$ cho $1.2718<1.5$; và cứ thế tiếp tục.

Các dao động quanh $1.5$ ngày càng nhỏ dần về $0$.
</div>

{% include interactive-frame.html path="interactives/chapter07/rearrangement.html" title="Sắp xếp lại để được tổng L" description="Chọn L, thuật toán tham lam đưa tổng riêng về L." height="700px" %}

{% include reel.html src="riemann-rearrangement.mp4" caption="Sắp xếp lại chuỗi điều hoà đan dấu: tổng riêng nhảy qua lại quanh mục tiêu L; đổi L thì cùng các số hạng hội tụ đến số khác; mẫu p dương, q âm cho ln 2 + ½ ln(p/q), tổng riêng leo lên vô cùng, vì sao phần dương và phần âm đều phân kỳ, và chuỗi hội tụ tuyệt đối 1 − 1/4 + 1/9 − … không đổi tổng (video không lời, khoảng 3 phút 30 giây)." %}

{% include reel.html src="calc-0705-cauchy-product-rearrange.mp4" subtitle="calc-0705-cauchy-product-rearrange.vtt" caption="Nghịch lý sắp xếp lại chuỗi Riemann, ví dụ chuỗi đan dấu giảm nửa tổng và định lý Mertens cho tích Cauchy (video có lời thuyết minh, khoảng 3 phút)." %}

<div class="textbook-proof" markdown="1">
**Ý chứng minh Định lý 2 (Dirichlet).** Gọi $\sum_{n=1}^\infty a_n = S$ (hội tụ tuyệt đối) và $(a_{\sigma(n)})$ là một hoán vị bất kỳ. Cho $\varepsilon>0$, chọn $N$ đủ lớn sao cho phần đuôi $\sum_{n>N}\lvert a_n\rvert < \varepsilon$. Vì $\sigma$ là song ánh, sau một chỉ số $M$ đủ lớn, tổng riêng $\tilde{S}_M$ của chuỗi mới đã chứa trọn vẹn tất cả các số hạng $a_1, \dots, a_N$. Khi đó hiệu $\tilde{S}_M - S_N$ chỉ gồm các số hạng có chỉ số gốc $> N$, nên:

$$\lvert \tilde{S}_M - S_N\rvert \le \sum_{n>N}\lvert a_n\rvert < \varepsilon.$$

Mà $S_N$ cũng gần $S$ tùy ý khi $N$ lớn, nên $\tilde{S}_M \to S$.
</div>

**Bản chất của Tích Cauchy và vai trò của hội tụ tuyệt đối:**
Vì sao Định lý Mertens vẫn cần ít nhất *một* chuỗi hội tụ tuyệt đối? Khi viết bảng vô hạn các tích $a_i b_j$, phép nhân thông thường $\left(\sum_{i=0}^N a_i\right)\left(\sum_{j=0}^N b_j\right)$ cộng theo **hình vuông** $[0, N]\times[0, N]$, còn tích Cauchy $\sum_{n=0}^N c_n$ cộng theo **tam giác** $i+j \le N$. Chuyển từ hình vuông sang tam giác chính là một phép *sắp xếp lại / gom nhóm* các số hạng $a_i b_j$ — nếu thiếu hội tụ tuyệt đối, phần chênh lệch giữa hình vuông và tam giác có thể không tiến về $0$ (xem Ví dụ 4 bên dưới)!

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bình phương chuỗi hình học).** Với $\lvert x\rvert < 1$, bình phương chuỗi $\sum_{n\ge 0} x^n = \dfrac{1}{1-x}$ (hội tụ tuyệt đối). Tích Cauchy có $c_n=\sum_{k=0}^n x^k x^{n-k}=(n+1)x^n$, nên theo Định lý Mertens:

$$\sum_{n=0}^\infty (n+1)x^n = \frac{1}{(1-x)^2}.$$

Thay $x=\tfrac{1}{2}$ ta có $\sum_{n=0}^\infty (n+1)2^{-n}=4$, hoàn toàn khớp với $\sum_{k=1}^\infty k 2^{-k}=2$ ở bài 07_02 (do $\sum_{n=0}^\infty 2^{-n} = 2$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Quy tắc lũy thừa $e^a e^b = e^{a+b}$).** Đặt $E(a)=\sum_{n=0}^\infty \tfrac{a^n}{n!}$ (ở chương 8 ta sẽ chứng minh $E(a)=e^a$). Chuỗi này hội tụ tuyệt đối với mọi $a\in\mathbb{R}$ theo tiêu chuẩn tỉ số. Theo công thức nhị thức Newton, hệ số tích Cauchy của $E(a)$ và $E(b)$ là:

$$c_n = \sum_{k=0}^n \frac{a^k}{k!}\frac{b^{n-k}}{(n-k)!} = \frac{1}{n!}\sum_{k=0}^n \binom{n}{k} a^k b^{n-k} = \frac{(a+b)^n}{n!}.$$

Do đó $E(a)E(b)=E(a+b)$: quy tắc đại số $e^a e^b = e^{a+b}$ được chứng minh trực tiếp từ tích Cauchy!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phản ví dụ khi thiếu hội tụ tuyệt đối).** Lấy hai chuỗi giống nhau $a_n=b_n=\dfrac{(-1)^n}{\sqrt{n+1}}$ ($n\ge 0$). Cả hai đều hội tụ theo tiêu chuẩn Leibniz, nhưng chỉ **bán hội tụ**. Hệ số tích Cauchy là:

$$c_n = (-1)^n \sum_{k=0}^n \frac{1}{\sqrt{(k+1)(n-k+1)}}.$$

Theo bất đẳng thức AM–GM, $\sqrt{(k+1)(n-k+1)}\le \dfrac{(k+1)+(n-k+1)}{2}=\dfrac{n+2}{2}$, nên mỗi số hạng trong tổng $\ge \dfrac{2}{n+2}$. Vì có $n+1$ số hạng nên:

$$\lvert c_n\rvert \ge \frac{2(n+1)}{n+2} \to 2 \ne 0.$$

Số hạng tổng quát không dần về $0$: tích Cauchy **phân kỳ** mặc dù cả hai chuỗi thành phần đều hội tụ!
</div>

## 6. Ứng dụng

### Nhóm A – Xác suất và Thống kê (Tích chập rời rạc)

- **Tổng hai biến ngẫu nhiên độc lập:** Nếu $X, Y$ là hai biến ngẫu nhiên độc lập nhận giá trị nguyên không âm, xác suất để tổng $X+Y$ nhận giá trị $n$ là:

  $$P(X+Y=n) = \sum_{k=0}^n P(X=k)\,P(Y=n-k).$$

  Đó chính xác là hệ số tích Cauchy (phép **tích chập** – convolution) của hai chuỗi xác suất $\sum P(X=k)$ và $\sum P(Y=m)$ (cả hai đều hội tụ tuyệt đối vì số hạng không âm và tổng bằng $1$). Chẳng hạn với $X\sim\text{Poisson}(\lambda)$ và $Y\sim\text{Poisson}(\mu)$, phép tính giống hệt Ví dụ 3 cho thấy $X+Y\sim\text{Poisson}(\lambda+\mu)$.

### Nhóm B – Khoa học tính toán (Cộng song song)

- **Ổn định số trên GPU và tính toán phân tán:** Khi GPU hoặc hệ thống tính toán phân tán cộng hàng triệu số theo thứ tự cây nhị phân thay đổi ngẫu nhiên theo luồng thực thi, ngay cả với tổng hữu hạn cũng có thể xuất hiện sai khác nhỏ do làm tròn dấu phẩy động. Với mô hình xấp xỉ vô hạn mà chuỗi chỉ bán hội tụ, việc thay đổi thứ tự cộng có thể phá hủy hoàn toàn kết quả; vì vậy trong thực hành tính toán số, các kỹ sư luôn tìm cách biến đổi bài toán (như phép cộng Ewald hay nhóm số hạng) về các chuỗi **hội tụ tuyệt đối** trước khi cộng song song.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**, tiếp nối bởi tuyển tập **Bài tập tổng hợp Demidovich (Chương 7)**.

**Tầng 1 – Tính toán (Computational).**

1. Tính tích Cauchy của $\sum_{n\ge 0} x^n$ và $\sum_{n\ge 0}(-1)^n x^n$ với $\lvert x\rvert < 1$, và kiểm tra kết quả khớp với $\dfrac{1}{1-x^2}$.
2. Theo thuật toán Riemann, viết $6$ số hạng đầu tiên của cách sắp xếp lại $1-\tfrac{1}{2}+\tfrac{1}{3}-\cdots$ để tiến tới tổng $L = 0$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $c_n=x^n\sum_{k=0}^n(-1)^k$, bằng $x^n$ khi $n$ chẵn và $0$ khi $n$ lẻ: $\sum_{m\ge 0} x^{2m}=\dfrac{1}{1-x^2}$.
2. $1$ (vượt $0$); $-\tfrac{1}{2}, -\tfrac{1}{4}, -\tfrac{1}{6}, -\tfrac{1}{8}$ (tổng lần lượt $0.5,\ 0.25,\ 0.0833,\ -0.0417$, dừng khi vừa xuống dưới $0$); $+\tfrac{1}{3}$ ($0.2917$). Sáu số hạng đầu: $1,\ -\tfrac{1}{2},\ -\tfrac{1}{4},\ -\tfrac{1}{6},\ -\tfrac{1}{8},\ \tfrac{1}{3}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh rằng sắp xếp lại một chuỗi số dương hội tụ không làm đổi tổng.
4. Bình phương chuỗi $\sum_{n\ge 0}\dfrac{x^n}{n!}$ bằng tích Cauchy và kiểm tra kết quả bằng $\sum_{n\ge 0}\dfrac{(2x)^n}{n!}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Chuỗi số dương hội tụ thì tự động hội tụ tuyệt đối ($\lvert a_n\rvert = a_n$); áp dụng trực tiếp Định lý 2 (Dirichlet).
4. $c_n=\dfrac{x^n}{n!}\sum_{k=0}^n\binom{n}{k}=\dfrac{x^n 2^n}{n!}=\dfrac{(2x)^n}{n!}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Sắp xếp lại $1-\tfrac{1}{2}+\tfrac{1}{3}-\cdots$ theo quy luật "hai số hạng dương rồi một số hạng âm": $1+\tfrac{1}{3}-\tfrac{1}{2}+\tfrac{1}{5}+\tfrac{1}{7}-\tfrac{1}{4}+\cdots$. Dùng xấp xỉ điều hoà $H_n = \sum_{k\le n}\tfrac{1}{k}=\ln n+\gamma+o(1)$ để chứng minh tổng mới bằng $\tfrac{3}{2}\ln 2$.
6. Trong chứng minh Định lý 1 (Riemann), hãy giải thích chặt chẽ vì sao cả $\sum p_k$ và $\sum q_k$ đều phải phân kỳ.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Sau $n$ khối, tổng riêng là $\sum_{k=1}^{2n}\tfrac{1}{2k-1}-\sum_{k=1}^n\tfrac{1}{2k}=\left(H_{4n}-\tfrac{1}{2}H_{2n}\right)-\tfrac{1}{2}H_n$. Thay $H_m = \ln m + \gamma + o(1)$, các hằng số $\gamma$ triệt tiêu hết: $\ln(4n) - \tfrac{1}{2}\ln(2n) - \tfrac{1}{2}\ln n + o(1) = \ln 4 - \tfrac{1}{2}\ln 2 = \tfrac{3}{2}\ln 2$.
6. Gọi $P_N, Q_N$ là tổng phần dương và độ lớn phần âm trong $N$ số hạng đầu: $\sum_{n\le N}a_n=P_N-Q_N$ và $\sum_{n\le N}\lvert a_n\rvert =P_N+Q_N$. Nếu một trong hai chuỗi $\sum p_k$ hoặc $\sum q_k$ hội tụ thì từ hiệu $P_N - Q_N$ hội tụ suy ra chuỗi còn lại cũng hội tụ, kéo theo $\sum\lvert a_n\rvert$ hội tụ — mâu thuẫn với giả thiết bán hội tụ.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy đối chiếu)* So sánh $3$ tình huống khi lấy tích Cauchy của hai chuỗi hội tụ $\sum a_n = A$ và $\sum b_n = B$: (i) cả hai cùng bán hội tụ; (ii) một hội tụ tuyệt đối, một bán hội tụ; (iii) cả hai cùng hội tụ tuyệt đối. Kết quả về sự hội tụ và giá trị tổng của tích Cauchy ở mỗi tình huống khác nhau ra sao?
8. *(Tư duy phản biện)* Với chuỗi điều hoà đan dấu $1 - \tfrac{1}{2} + \tfrac{1}{3} - \tfrac{1}{4} + \cdots$, giả sử ta chỉ **đổi chỗ từng cặp cạnh nhau** (tức là $-\tfrac{1}{2} + 1 - \tfrac{1}{4} + \tfrac{1}{3} - \cdots$). Tổng của chuỗi có bị thay đổi không? Vì sao? (Gợi ý: so sánh tổng riêng thứ $2m$ trước và sau khi đổi chỗ.)
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. (i) Tích Cauchy có thể phân kỳ (Ví dụ 4); (ii) Theo Định lý Mertens, tích Cauchy chắc chắn hội tụ về $AB$ (nhưng có thể chỉ bán hội tụ); (iii) Tích Cauchy hội tụ tuyệt đối về $AB$.
8. **Không đổi!** Với mọi $m$, tổng riêng chẵn $S_{2m}$ của hai chuỗi hoàn toàn bằng nhau (chỉ đổi thứ tự trong từng cặp hữu hạn $2$ số), còn tổng riêng lẻ chỉ lệch thêm $a_{2m+1}$ hoặc $a_{2m+2} \to 0$. Muốn làm đổi tổng chuỗi bán hội tụ, phép hoán vị phải đẩy các số hạng đi xa *không bị chặn*.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Trong Thí nghiệm 1 ("1 dương – 2 âm") ta thu được $\tfrac{1}{2}\ln 2 = \ln 2 + \tfrac{1}{2}\ln\tfrac{1}{2}$, còn ở Bài 5 ("2 dương – 1 âm") ta thu được $\tfrac{3}{2}\ln 2 = \ln 2 + \tfrac{1}{2}\ln 2$. Hãy thử tổng quát hóa: nếu lấy **$p$ số hạng dương rồi $q$ số hạng âm** liên tiếp từ chuỗi điều hoà đan dấu, hãy chứng minh tổng mới luôn bằng $\ln 2 + \dfrac{1}{2}\ln\dfrac{p}{q}$! Ngoài ra, hãy tìm hiểu **Định lý Abel cho tích Cauchy**: ngay cả khi cả hai chuỗi $\sum a_n = A$ và $\sum b_n = B$ đều bán hội tụ, *nếu* tích Cauchy $\sum c_n$ may mắn hội tụ thì tổng của nó vẫn bắt buộc bằng $AB$.
{: start="9"}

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
- **Bản chất của sắp xếp lại:** Chuỗi bán hội tụ có cả phần dương và phần âm phân kỳ ra $\pm\infty$, nên có thể sắp xếp lại để đạt mọi tổng $L$ (Định lý Riemann). Ngược lại, chuỗi hội tụ tuyệt đối có tổng bất biến dưới mọi hoán vị (Định lý Dirichlet).
- **Tích Cauchy ($c_n=\sum_{k=0}^n a_k b_{n-k}$):** Định lý Mertens đảm bảo tích Cauchy hội tụ về $AB$ khi ít nhất một trong hai chuỗi hội tụ tuyệt đối (cho phép chứng minh $e^a e^b = e^{a+b}$ và tích chập xác suất).
- **Cảnh báo:** Nếu cả hai chuỗi chỉ bán hội tụ, tích Cauchy có thể phân kỳ hoàn toàn. Trong tính toán song song, luôn ưu tiên biểu diễn hội tụ tuyệt đối.
</div>
