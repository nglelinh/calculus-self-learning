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

- nhận dạng chuỗi lũy thừa tâm $a$ và hiểu nó như một "đa thức bậc vô hạn";
- phát biểu và chứng minh cấu trúc khoảng hội tụ qua bổ đề Abel;
- tìm bán kính hội tụ $R$ bằng tiêu chuẩn tỉ số, tiêu chuẩn căn hoặc xét trực tiếp các số hạng;
- xét riêng hai đầu mút $x = a \pm R$ để kết luận chính xác miền hội tụ và giải thích vai trò của điểm kỳ dị phức.

</div>

## 1. Bài toán mở đầu: Vì sao một hàm trơn khắp nơi lại có "vùng cấm"?

Xét hàm số rất hiền lành:

$$f(x) = \frac{1}{1+x^2}.$$

Hàm này xác định, liên tục và có đạo hàm mọi cấp trên toàn bộ trục số thực $\mathbb{R}$. Áp dụng công thức tổng cấp số nhân lùi với công bội $-x^2$, ta viết được khai triển:

$$\frac{1}{1+x^2} = 1 - x^2 + x^4 - x^6 + x^8 - \cdots$$

Hãy thử thay số:
- Tại $x = 0.5$: $f(0.5) = \frac{1}{1.25} = 0.8$, còn các tổng riêng $1 - 0.25 + 0.0625 - \cdots$ hội tụ rất nhanh về đúng $0.8$.
- Tại $x = 2$: $f(2) = \frac{1}{5} = 0.2$, nhưng vế phải lại thành $1 - 4 + 16 - 64 + 256 - \cdots$, dao động và bùng nổ ra vô cùng!

**Câu hỏi:**
1. Nếu cho bậc của đa thức Taylor tiến ra vô cùng, ta thu được một chuỗi vô hạn các lũy thừa. Vậy chuỗi đó "sống" (hội tụ) ở những giá trị $x$ nào?
2. Tại sao đồ thị của $\frac{1}{1+x^2}$ trên trục thực $\mathbb{R}$ chẳng hề có tiệm cận đứng hay điểm gãy nào, vậy mà chuỗi lại đột ngột "chết" ngay tại $\lvert x\rvert = 1$?

## 2. Trực giác hình học: Cuộc đua giữa lũy thừa $(x-a)^n$ và hệ số $c_n$

![Đĩa hội tụ bán kính R = 1 của 1/(1+x^2)]({{ site.baseurl }}/img/chapter08/08_02_radius_of_convergence.svg)
*Dù $\frac{1}{1+x^2}$ trơn trên toàn $\mathbb{R}$, chuỗi Maclaurin chỉ hội tụ trên $(-1, 1)$ vì vướng hai cực phức tại $z = \pm i$.*

Trong bài 08_01, ta dừng lại ở đa thức Taylor bậc hữu hạn $n$. Khi cho $n \to \infty$, ta thu được một **"đa thức bậc vô hạn"** quanh tâm $a$:

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chuỗi lũy thừa và miền hội tụ).** **Chuỗi lũy thừa tâm $a$** là chuỗi hàm có dạng

$$\sum_{n=0}^\infty c_n(x-a)^n = c_0 + c_1(x-a) + c_2(x-a)^2 + \cdots$$

trong đó các hệ số $c_n$ là hằng số. Với mỗi giá trị $x$ cố định, ta nhận được một chuỗi số; tập hợp tất cả các $x$ làm chuỗi hội tụ gọi là **miền hội tụ** của chuỗi.
</div>

Trực giác của miền hội tụ là một **cuộc đua** khi $n \to \infty$:
- Nếu $\lvert x - a\rvert$ đủ nhỏ, nhân tử $(x-a)^n$ co lại theo cấp số nhân và có thể dập tắt sự tăng của $c_n$.
- Nếu $\lvert x - a\rvert$ quá lớn, $(x-a)^n$ phóng đại lên quá nhanh khiến số hạng tổng quát không thể tiến về $0$.
- Về mặt hình học, điều này gợi ý tập các $x$ hội tụ không thể là một tập lởm chởm rời rạc, mà phải là một **khoảng đối xứng quanh tâm $a$**.

Ví dụ quen thuộc nhất là chuỗi hình học $\sum_{n=0}^\infty x^n = \frac{1}{1-x}$ hội tụ đúng trên khoảng $(-1, 1)$ (bài 07_02).

### Video ngắn: Chuỗi lũy thừa và bán kính hội tụ

{% include reel.html src="calc-0802-power-series-radius.mp4" caption="Cuộc đua giữa hệ số và lũy thừa trên khoảng hội tụ, lý giải cực phức khiến 1/(1+x²) có bán kính bằng 1, công thức tìm R và kiểm tra hai đầu mút (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0801-power-series-radius.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): 3 kịch bản bán kính hội tụ R (0, hữu hạn, ∞), công thức tỉ số, lý do tiêu chuẩn tỉ số bất lực tại hai đầu mút và quy trình kiểm tra biên để chốt miền hội tụ [−1, 1) (khoảng 3 phút 4 giây)." %}

## 3. Bản chất toán học: Bổ đề Abel và bán kính hội tụ

Tính chất đặc biệt của chuỗi lũy thừa là: chỉ cần chuỗi hội tụ tại *một điểm* $x_0 \ne 0$, nó lập tức bị ép phải hội tụ tuyệt đối trên *toàn bộ* khoảng mở $(- \lvert x_0\rvert, \lvert x_0\rvert)$ gần tâm hơn.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Bổ đề Abel).** Nếu chuỗi $\sum_{n=0}^\infty c_n x_0^n$ hội tụ tại một điểm $x_0 \ne 0$, thì $\sum_{n=0}^\infty c_n x^n$ hội tụ tuyệt đối với mọi $x$ thỏa mãn $\lvert x\rvert < \lvert x_0\rvert$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì chuỗi số $\sum c_n x_0^n$ hội tụ, số hạng tổng quát phải dần về $0$: $c_n x_0^n \to 0$. Một dãy hội tụ thì bị chặn, nên tồn tại hằng số $M > 0$ sao cho $\lvert c_n x_0^n\rvert \le M$ với mọi $n$.

Với bất kỳ $x$ nào thỏa $\lvert x\rvert < \lvert x_0\rvert$, đặt $q = \dfrac{\lvert x\rvert}{\lvert x_0\rvert} < 1$. Khi đó:

$$\lvert c_n x^n\rvert = \lvert c_n x_0^n\rvert \cdot \left(\frac{\lvert x\rvert}{\lvert x_0\rvert}\right)^n \le M q^n.$$

Vì $0 \le q < 1$, chuỗi hình học $\sum M q^n$ hội tụ. Theo tiêu chuẩn so sánh (bài 07_03), chuỗi $\sum \lvert c_n x^n\rvert$ hội tụ, tức $\sum c_n x^n$ hội tụ tuyệt đối.
</div>

Từ bổ đề Abel (dịch tâm về $a$), đặt $R = \sup \{ \lvert x-a\rvert : \sum c_n(x-a)^n \text{ hội tụ} \} \in [0, \infty]$. Ta thu được cấu trúc hoàn chỉnh của miền hội tụ:

<div class="textbook-theorem" markdown="1">
**Hệ quả (Bán kính hội tụ).** Với mọi chuỗi lũy thừa $\sum_{n=0}^\infty c_n(x-a)^n$, tồn tại duy nhất một số $R \in [0, \infty]$ gọi là **bán kính hội tụ** sao cho:
- chuỗi **hội tụ tuyệt đối** với mọi $x$ thỏa $\lvert x - a\rvert < R$;
- chuỗi **phân kỳ** với mọi $x$ thỏa $\lvert x - a\rvert > R$.

Tại hai đầu mút $x = a - R$ và $x = a + R$, chuỗi có thể hội tụ hoặc phân kỳ và phải xét riêng.
</div>

**Điểm cần lưu ý:** Vì sao tại hai đầu mút $\lvert x - a\rvert = R$ lại không có quy tắc chung? Bởi vì tại biên, tỉ số lũy thừa $q = \frac{\lvert x-a\rvert}{R} = 1$ không còn co chuỗi lại theo cấp số nhân nữa! Sự sống còn của chuỗi tại $x = a \pm R$ hoàn toàn phụ thuộc vào tốc độ giảm chậm của $c_n$ (như $\frac{1}{n}$ hay $\frac{1}{n^2}$) và dấu đan xen, nên ta phải dùng các tiêu chuẩn chuỗi số ở Chương 7 để kiểm tra từng đầu mút.

## 4. Cách tìm bán kính hội tụ và miền hội tụ

Áp dụng tiêu chuẩn tỉ số hoặc tiêu chuẩn căn (bài 07_03) cho chuỗi trị tuyệt đối $\sum \lvert c_n (x-a)^n\rvert$, ta có công thức trực tiếp:

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Công thức tìm $R$).** Nếu tồn tại giới hạn

$$L = \lim_{n\to\infty}\left\lvert\frac{c_{n+1}}{c_n}\right\rvert \qquad \text{hoặc} \qquad L = \lim_{n\to\infty}\sqrt[n]{\lvert c_n\rvert},$$

thì bán kính hội tụ là $R = \dfrac{1}{L}$ (với quy ước $R = \infty$ nếu $L = 0$, và $R = 0$ nếu $L = \infty$). Tổng quát hơn, công thức Cauchy–Hadamard $R = \dfrac{1}{\limsup_{n\to\infty}\sqrt[n]{\lvert c_n\rvert}}$ luôn đúng với mọi chuỗi lũy thừa.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bốn dáng điệu của miền hội tụ).**
- $\sum \dfrac{x^n}{n!}$: $\left\lvert\dfrac{c_{n+1}}{c_n}\right\rvert = \dfrac{1}{n+1} \to 0 \implies R = \infty$, hội tụ trên toàn bộ $\mathbb{R}$.
- $\sum n!\,x^n$: tỉ số $n+1 \to \infty \implies R = 0$, chỉ hội tụ tại tâm $x = 0$.
- $\sum \dfrac{x^n}{n}$: $R = 1$. Tại $x = 1$: chuỗi điều hòa $\sum \tfrac{1}{n}$ phân kỳ. Tại $x = -1$: chuỗi đan dấu $\sum \tfrac{(-1)^n}{n}$ hội tụ (Leibniz). Miền hội tụ là $[-1, 1)$.
- $\sum \dfrac{x^n}{n^2}$: $R = 1$, hội tụ tuyệt đối tại cả $x = \pm 1$. Miền hội tụ là $[-1, 1]$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tâm $a \ne 0$).** Tìm miền hội tụ của $\displaystyle\sum_{n=1}^\infty \frac{(x-2)^n}{n\,3^n}$.

Tỉ số $\left\lvert\dfrac{c_{n+1}}{c_n}\right\rvert = \dfrac{n}{3(n+1)} \to \dfrac{1}{3}$, nên $R = 3$. Khoảng hội tụ mở là $(2-3, 2+3) = (-1, 5)$.
- Tại $x = 5$: chuỗi thành $\sum \tfrac{1}{n}$, phân kỳ.
- Tại $x = -1$: chuỗi thành $\sum \tfrac{(-1)^n}{n}$, hội tụ.

Vậy miền hội tụ là $[-1, 5)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chuỗi khuyết số hạng).** Tìm miền hội tụ của $\displaystyle\sum_{n=0}^\infty \frac{x^{2n}}{4^n}$.

Các hệ số bậc lẻ đều bằng $0$ nên không lập tỉ số $\frac{c_{n+1}}{c_n}$ trực tiếp được. Ta áp dụng tiêu chuẩn tỉ số (hoặc nhận dạng chuỗi hình học) cho *chính các số hạng*: $\dfrac{x^2}{4} < 1 \iff \lvert x\rvert < 2$, nên $R = 2$. Tại $x = \pm 2$, số hạng bằng $1 \not\to 0$ nên phân kỳ. Miền hội tụ là $(-2, 2)$.
</div>

## 5. Thí nghiệm số và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Quay lại bài toán mở đầu $f(x) = \dfrac{1}{1+x^2}$ và tổng riêng $S_N(x) = \displaystyle\sum_{n=0}^N (-1)^n x^{2n}$. Ta tính $S_N(x)$ tại ba điểm $x = 0.5$, $x = 1$, $x = 1.5$ khi tăng $N$:

| $N$ | $S_N(0.5)$ ($f(0.5)=0.8$) | $S_N(1)$ ($f(1)=0.5$) | $S_N(1.5)$ ($f(1.5)\approx 0.3077$) |
|---|---|---|---|
| $2$ | $0.812500$ | $1$ | $3.8125$ |
| $5$ | $0.799805$ | $0$ | $-45.97$ |
| $10$ | $0.800000$ | $1$ | $2271.2$ |
| $20$ | $0.800000$ | $0$ | $1.10\times 10^7$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Tại $x = 0.5$, vì sao sai số giảm rất nhanh khi $N$ tăng từ $2 \to 5 \to 10$?
2. Tại $x = 1$, $S_N(1)$ dao động $1, 0, 1, 0, \dots$ mà không nổ tung. Có thể nói chuỗi hội tụ tại $x = 1$ không?
3. Tại $x = 1.5$, $S_N(1.5)$ lớn nhanh cỡ nào theo $N$?
4. Nếu vẫn muốn khai triển $f(x) = \dfrac{1}{1+x^2}$ tại $x = 1.5$, ta phải đổi *tâm khai triển* $a$ sang đâu, và bán kính hội tụ mới sẽ là bao nhiêu?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì $\lvert x\rvert = 0.5 < 1$, sai số của tổng cấp số nhân lùi là $\frac{x^{2N+2}}{1+x^2} = 0.8 \cdot (0.25)^{N+1}$, giảm $4$ lần mỗi bước $N$.
2. Không! Chuỗi số $1 - 1 + 1 - 1 + \cdots$ phân kỳ vì số hạng tổng quát $(-1)^N$ không tiến về $0$.
3. Độ lớn của số hạng tăng theo cấp số nhân $(1.5)^{2N} = (2.25)^N$, nên $S_{20}(1.5)$ vượt ngưỡng $10^7$.
4. Chỉ cần chọn tâm $a = 2$ (hoặc $a = 1.5$) gần điểm cần tính. Vì khoảng cách từ tâm $a = 2$ đến hai điểm kỳ dị phức $\pm i$ là $\sqrt{2^2 + 1^2} = \sqrt{5} \approx 2.236$, bán kính hội tụ mới quanh $a = 2$ sẽ là $R = \sqrt{5}$, phủ trọn điểm $x = 1.5$!

</details>
</div>

{% include interactive-frame.html path="interactives/chapter08/radius-of-convergence.html" title="Bán kính và khoảng hội tụ" description="Tăng N: trong khoảng hội tụ các tổng riêng dồn lại, ngoài khoảng thì bùng nổ." height="720px" %}

## 6. Ứng dụng

Khái niệm bán kính hội tụ không chỉ là kỹ thuật tính giới hạn mà còn giải thích những hiện tượng sâu sắc trong giải tích số và xác suất.

### Nhóm A – Giải tích phức & Tính toán số: Bí ẩn của điểm kỳ dị

Vì sao $\dfrac{1}{1+x^2} = \sum (-1)^n x^{2n}$ lại dừng ngay ở $\lvert x\rvert = 1$ dù trên $\mathbb{R}$ hàm hoàn toàn trơn? Câu trả lời nằm trong **mặt phẳng phức $\mathbb{C}$**: mẫu số $1 + z^2 = 0$ tại $z = \pm i$. Khoảng cách từ tâm khai triển $0$ đến hai "điểm xấu" (kỳ dị) gần nhất $\pm i$ đúng bằng $1$!

Tổng quát, bán kính hội tụ $R$ của chuỗi Taylor bằng **khoảng cách từ tâm $a$ đến điểm kỳ dị gần nhất trong mặt phẳng phức**. Trong tính toán số, điều này giải thích vì sao đa thức Taylor của $\dfrac{1}{1+x^2}$ (và các hàm tương tự như hiện tượng Runge) bậc càng cao lại càng sai trầm trọng khi $\lvert x\rvert > 1$.

### Nhóm B – Xác suất: Hàm sinh xác suất

Với biến ngẫu nhiên rời rạc $X$ nhận giá trị $0, 1, 2, \dots$ với xác suất $p_n = P(X = n)$, ta định nghĩa **hàm sinh xác suất**:

$$G(s) = \sum_{n=0}^\infty p_n s^n.$$

Vì $\sum_{n=0}^\infty p_n = 1$ (hội tụ tại $s = 1$), bổ đề Abel đảm bảo $G(s)$ có bán kính hội tụ $R \ge 1$ và luôn hội tụ tuyệt đối ít nhất trên $[-1, 1]$. Ví dụ, với phân phối hình học $p_n = (1-p)p^n$ ($0 < p < 1$), ta có $G(s) = \dfrac{1-p}{1-ps}$ với bán kính hội tụ $R = \dfrac{1}{p} > 1$, cho phép lấy đạo hàm tại $s = 1$ để tính ngay kỳ vọng và phương sai.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá, kèm phần bài tập bổ sung theo phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Tìm miền hội tụ: $\sum \dfrac{x^n}{2^n}$, $\sum n x^n$.
2. Tìm miền hội tụ: $\sum \dfrac{(x+1)^n}{\sqrt{n}}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $(-2, 2)$; $(-1, 1)$ (tại $\pm 1$ số hạng không dần về $0$).
2. $R = 1$, tâm $-1$. Tại $x = 0$: $\sum \tfrac{1}{\sqrt{n}}$ phân kỳ; tại $x = -2$: đan dấu, hội tụ. Miền $[-2, 0)$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm bán kính hội tụ của $\sum \dfrac{(2n)!}{(n!)^2}x^n$ và $\sum \dfrac{n^n}{n!}x^n$.
4. Chứng minh rằng nếu $\sum c_n x^n$ có bán kính $R$ thì $\sum c_n x^{2n}$ có bán kính $\sqrt{R}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Tỉ số $\tfrac{(2n+2)(2n+1)}{(n+1)^2} \to 4$, $R = \tfrac{1}{4}$. Tỉ số $\left(1 + \tfrac{1}{n}\right)^n \to e$, $R = \tfrac{1}{e}$.
4. $\sum c_n (x^2)^n$ hội tụ khi $x^2 < R$ và phân kỳ khi $x^2 > R$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Cho ví dụ chuỗi lũy thừa có miền hội tụ lần lượt là $(-1, 1)$, $(-1, 1]$, $[-1, 1]$.
6. Tìm bán kính hội tụ của khai triển $\tfrac{1}{x^2 - 4x + 5}$ tại tâm $a = 0$ mà không cần tính hệ số.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\sum x^n$; $\sum \tfrac{(-1)^n x^n}{n}$; $\sum \tfrac{x^n}{n^2}$.
6. Mẫu bằng $0$ tại $x = 2 \pm i$, cách $0$ một khoảng $\sqrt{2^2 + 1^2} = \sqrt{5}$. Vậy $R = \sqrt{5}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi nào công thức tỉ số $\lim \lvert c_{n+1}/c_n\rvert$ bị vô hiệu hóa và ta cần chuyển sang công thức căn $\limsup \sqrt[n]{\lvert c_n\rvert}$ hoặc xét trực tiếp số hạng?
8. *(Tư duy phản biện)* Một bạn nói: *"Nếu chuỗi $\sum a_n (x-2)^n$ phân kỳ tại $x = 5$, thì nó chắc chắn cũng phân kỳ tại $x = -1$ (vì cùng cách tâm $2$ một khoảng $3$)."* Lập luận này đúng hay sai? Giải thích.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Khi chuỗi khuyết nhiều số hạng (như $\sum x^{2n}/4^n$ có $c_{2k+1}=0$, không thể chia cho $c_n$), hoặc khi hệ số chứa lũy thừa bậc $n$ xen kẽ theo tính chẵn lẻ của $n$ (như $c_n = 2^n$ nếu $n$ chẵn, $3^n$ nếu $n$ lẻ), giới hạn $\lvert c_{n+1}/c_n\rvert$ không tồn tại nhưng $\limsup \sqrt[n]{\lvert c_n\rvert} = 3$ cho ngay $R = 1/3$.
8. **Sai!** Phân kỳ tại $x = 5$ chỉ suy ra bán kính hội tụ $R \le \lvert 5 - 2\rvert = 3$. Trường hợp $R = 3$ hoàn toàn có thể xảy ra: khi đó $x = 5$ và $x = -1$ là hai đầu mút, và chuỗi hoàn toàn có thể phân kỳ tại $5$ nhưng lại **hội tụ có điều kiện** tại $-1$ (ví dụ $\sum \frac{(x-2)^n}{n 3^n}$ ở Ví dụ 2!).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu **Định lý giới hạn Abel**: nếu $\sum_{n=0}^\infty c_n x^n$ có $R = 1$ và chuỗi số $\sum_{n=0}^\infty c_n$ hội tụ tại đầu mút $x = 1$ về giá trị $S$, thì $\lim_{x \to 1^-} \sum_{n=0}^\infty c_n x^n = S$. Định lý này đảm bảo rằng công thức $\ln(1+x) = x - \tfrac{x^2}{2} + \tfrac{x^3}{3} - \cdots$ vẫn cho kết quả đúng $\ln 2 = 1 - \tfrac{1}{2} + \tfrac{1}{3} - \cdots$ ngay tại đầu mút $x = 1$.
{: start="9"}

**Bổ sung (phong cách Demidovich).**

10. Tìm bán kính hội tụ và miền hội tụ của $\displaystyle\sum_{n=1}^{\infty} \frac{x^n}{n^2 \cdot 3^n}$.
11. Tìm miền hội tụ của $\displaystyle\sum_{n=1}^{\infty} \frac{(x - 2)^n}{\sqrt{n}}$.
12. Tìm bán kính hội tụ của $\displaystyle\sum_{n=1}^{\infty} \frac{n!}{n^n}\,x^n$.
13. Tìm bán kính hội tụ của hai chuỗi $\displaystyle\sum_{k=0}^{\infty} \frac{x^{2k}}{4^k}$ và $\displaystyle\sum_{n=1}^{\infty} \left(1 + \frac{1}{n}\right)^{n^2} x^n$.
14. Tìm miền hội tụ của $\displaystyle\sum_{n=1}^{\infty} \frac{(2x + 1)^n}{n \cdot 5^n}$.
15. Cho chuỗi $\displaystyle\sum_{n=0}^{\infty} a_n (x - 1)^n$ hội tụ tại $x = -3$ và phân kỳ tại $x = 6$. Xác định tính hội tụ của chuỗi tại $x = 4$, $x = -4$ và $x = 7$ (chắc chắn hội tụ, chắc chắn phân kỳ, hay chưa đủ dữ kiện?).
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. $R = 3$; tại $x = \pm 3$ chuỗi thành $\sum \frac{(\pm 1)^n}{n^2}$, hội tụ tuyệt đối $\implies [-3, 3]$.
11. $R = 1$, tâm $a = 2$, khoảng $(1, 3)$. Tại $x = 3$ chuỗi $\sum \frac{1}{\sqrt{n}}$ phân kỳ; tại $x = 1$ chuỗi $\sum \frac{(-1)^n}{\sqrt{n}}$ hội tụ theo tiêu chuẩn Leibniz $\implies [1, 3)$.
12. $\frac{a_{n+1}}{a_n} = \left(\frac{n}{n+1}\right)^n = \frac{1}{(1+1/n)^n} \to \frac{1}{e}$, nên $R = e$.
13. Chuỗi 1: đặt $t = x^2$, hội tụ khi $\lvert t\rvert < 4 \iff \lvert x\rvert < 2$, nên $R = 2$. Chuỗi 2: $\sqrt[n]{\lvert a_n\rvert} = (1 + \frac{1}{n})^n \to e$, nên $R = \frac{1}{e}$.
14. Điều kiện $\lvert 2x+1\rvert < 5$ cho $-3 < x < 2$. Tại $x = -3$ thành $\sum \frac{(-1)^n}{n}$ (hội tụ); tại $x = 2$ thành $\sum \frac{1}{n}$ (phân kỳ) $\implies [-3, 2)$.
15. Tâm $a = 1$: hội tụ tại $-3$ suy ra $R \ge \lvert -3-1\rvert = 4$; phân kỳ tại $6$ suy ra $R \le \lvert 6-1\rvert = 5$. Tại $x = 4$ ($\lvert 4-1\rvert = 3 < 4 \le R$): chắc chắn hội tụ tuyệt đối. Tại $x = 7$ ($\lvert 7-1\rvert = 6 > 5 \ge R$): chắc chắn phân kỳ. Tại $x = -4$ ($\lvert -4-1\rvert = 5$): chưa đủ dữ kiện vì $R$ có thể bằng $4$ hoặc $5$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bổ đề Abel & Bán kính hội tụ:** Mọi chuỗi lũy thừa $\sum c_n(x-a)^n$ có bán kính hội tụ $R \in [0, \infty]$: hội tụ tuyệt đối khi $\lvert x-a\rvert < R$, phân kỳ khi $\lvert x-a\rvert > R$.
- **Tìm $R$ và xét biên:** $R = \tfrac{1}{L}$ với $L = \lim\left\lvert\tfrac{c_{n+1}}{c_n}\right\rvert$ hoặc $L = \lim\sqrt[n]{\lvert c_n\rvert}$ (tổng quát dùng $\limsup$). Hai đầu mút $x = a \pm R$ phải xét riêng bằng các tiêu chuẩn Chương 7.
- **Ý nghĩa hình học phức:** $R$ bằng khoảng cách từ tâm $a$ đến điểm kỳ dị gần nhất của hàm trong mặt phẳng phức.
</div>
