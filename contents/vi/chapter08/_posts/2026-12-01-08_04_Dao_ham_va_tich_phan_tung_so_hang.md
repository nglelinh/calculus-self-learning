---
layout: post
title: "Đạo hàm và tích phân từng số hạng"
chapter: '08'
order: 4
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Đạo hàm và tích phân chuỗi lũy thừa từng số hạng bên trong khoảng hội tụ; chuỗi arctan và cách tính π; tích phân không có nguyên hàm sơ cấp; tính tổng chuỗi số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích vì sao chuỗi lũy thừa có thể đạo hàm và tích phân từng số hạng như một đa thức bên trong khoảng hội tụ;
- chứng minh bán kính hội tụ không đổi sau khi lấy đạo hàm hoặc tích phân;
- suy ra khai triển của $\ln(1+x)$, $\arctan x$, $\arcsin x$ từ chuỗi hình học và chuỗi nhị thức;
- tính gần đúng các tích phân không có nguyên hàm sơ cấp như $\int_0^1 e^{-x^2}\,dx$ và tính tổng các chuỗi số như $\sum \tfrac{n}{2^n}$, $\sum \tfrac{1}{n2^n}$.

</div>

## 1. Bài toán mở đầu: Làm sao tính $\int_0^1 e^{-x^2}\,dx$ và số $\pi$?

Trong xác suất – thống kê, mật độ phân phối chuẩn chứa hàm $e^{-x^2}$, và trong xử lý tín hiệu xuất hiện hàm $\dfrac{\sin x}{x}$. Ở bài 04_04, ta đã biết một sự thật phũ phàng: **cả hai hàm này đều không có nguyên hàm sơ cấp!**

Điều đó có nghĩa là công thức Newton–Leibniz truyền thống bó tay hoàn toàn. Tuy nhiên, nếu viết $e^{-x^2}$ thành chuỗi lũy thừa:

$$e^{-x^2} = 1 - x^2 + \frac{x^4}{2!} - \frac{x^6}{3!} + \cdots$$

thì từng số hạng chỉ là lũy thừa $x^{2n}$—thứ mà ta lấy tích phân dễ như trở bàn tay!

**Câu hỏi:**
1. Với tổng *hữu hạn*, tích phân của tổng bằng tổng các tích phân. Nhưng với tổng *vô hạn*, liệu ta có được phép đẩy dấu $\int$ và $\frac{d}{dx}$ vào bên trong dấu $\sum_{n=0}^\infty$ không?
2. Sau khi đạo hàm hoặc tích phân từng số hạng, bán kính hội tụ $R$ có bị thu hẹp lại không?

## 2. Trực giác: Chuỗi lũy thừa hành xử như đa thức khổng lồ bên trong $(a-R, a+R)$

![Tích phân từng số hạng cho chuỗi arctan x]({{ site.baseurl }}/img/chapter08/08_04_term_by_term_ops.svg)
*Tích phân từng số hạng chuỗi hình học $\frac{1}{1+t^2}$ cho khai triển $\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots$.*

Với một đa thức $P(x) = \sum_{n=0}^N c_n (x-a)^n$, ta mặc nhiên:
- Lấy đạo hàm từng số hạng: $P'(x) = \sum_{n=1}^N n c_n (x-a)^{n-1}$.
- Lấy tích phân từng số hạng: $\int_a^x P(t)\,dt = \sum_{n=0}^N \frac{c_n}{n+1}(x-a)^{n+1}$.

Khi $N = \infty$, điều nguy hiểm có thể xảy ra nếu các tổng riêng hội tụ không đủ "đồng đều" (ta sẽ thấy ví dụ phản bác ở bài 08_05). Nhưng **bên trong khoảng hội tụ mở $(a-R, a+R)$**, chuỗi lũy thừa hội tụ cực kỳ trơn tru và đều đặn: hệ số $n$ (khi đạo hàm) hay $\frac{1}{n+1}$ (khi tích phân) chỉ thay đổi theo lũy thừa bậc $1$ của $n$, quá yếu so với tốc độ co giãn theo cấp số nhân $q^n$ của $(x-a)^n$.

### Video ngắn: Đạo hàm và tích phân từng số hạng

{% include reel.html src="calc-0804-termwise-diff-int.mp4" caption="Bảo toàn bán kính hội tụ khi lấy đạo hàm và tích phân từng số hạng, tạo chuỗi arctan x, tính tích phân e^(−x²), tính ngược tổng chuỗi số và công thức Machin tính pi (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0804-termwise-power-series.mp4" caption="Đạo hàm và tích phân từng số hạng chuỗi lũy thừa: bảo toàn bán kính R, quy luật đổi đầu mút ±R và sinh nhanh chuỗi ln(1+x), arctan(x) (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 3. Định nghĩa, Định lý chuẩn xác và Bản chất toán học

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Đạo hàm và tích phân từng số hạng).** Giả sử chuỗi lũy thừa $f(x) = \displaystyle\sum_{n=0}^\infty c_n(x-a)^n$ có bán kính hội tụ $R > 0$. Khi đó trên khoảng mở $(a-R, a+R)$:

1. $f$ khả vi và $\displaystyle f'(x) = \sum_{n=1}^\infty n c_n (x-a)^{n-1}$;
2. $\displaystyle\int_a^x f(t)\,dt = \sum_{n=0}^\infty \frac{c_n}{n+1}(x-a)^{n+1}$;

và cả hai chuỗi mới đều có **cùng bán kính hội tụ $R$**.
</div>

<div class="textbook-proof" markdown="1">
**Ý chứng minh.** *1. Bảo toàn bán kính hội tụ:* Lấy $x$ sao cho $0 < \lvert x-a\rvert < r < R$. Vì $\sum \lvert c_n\rvert r^n$ hội tụ (bổ đề Abel), ta có $\lvert c_n\rvert r^n \le M$. Khi đó với $q = \dfrac{\lvert x-a\rvert}{r} < 1$:

$$\lvert n c_n (x-a)^{n-1}\rvert \le \frac{M}{r} n q^{n-1}.$$

Chuỗi $\sum n q^{n-1}$ hội tụ theo tiêu chuẩn tỉ số, nên chuỗi đạo hàm hội tụ tại $x$. Ngược lại, $\lvert c_n(x-a)^n\rvert \le \lvert x-a\rvert \cdot \lvert n c_n(x-a)^{n-1}\rvert$ với $n \ge 1$, nên chuỗi đạo hàm không thể hội tụ ở nơi chuỗi gốc phân kỳ. Lập luận tương tự cho chuỗi tích phân, suy ra bán kính hội tụ vẫn là $R$.

*2. Hợp lệ của việc đổi chỗ giới hạn và tổng:* Chuỗi lũy thừa hội tụ đều trên mọi đoạn đóng $[a-r, a+r] \subset (a-R, a+R)$ (bài 08_05), cho phép tích phân từng số hạng. Phần đạo hàm suy ra bằng cách áp dụng định lý cơ bản của giải tích cho chuỗi đạo hàm.
</div>

**Hệ quả sâu sắc (Tính duy nhất của khai triển):** Áp dụng liên tiếp Định lý 1, ta thấy $f$ khả vi vô hạn lần trên $(a-R, a+R)$ và $f^{(n)}(a) = n!\,c_n$, tức $c_n = \dfrac{f^{(n)}(a)}{n!}$. Điều này chứng tỏ **mọi chuỗi lũy thừa đều là chuỗi Taylor của chính tổng của nó**, và **khai triển là duy nhất**: dù bạn tìm chuỗi bằng phép chia, đổi biến, đạo hàm hay tích phân, các hệ số thu được luôn giống hệt nhau!

*Lưu ý về hai đầu mút:* Bán kính hội tụ $R$ không đổi, nhưng hành vi tại hai đầu mút $x = a \pm R$ **có thể thay đổi**! Tích phân làm hệ số nhỏ đi (chia cho $n+1$) nên thường làm chuỗi dễ hội tụ hơn ở biên; ngược lại, đạo hàm nhân thêm $n$ nên dễ làm biên bị phân kỳ.

## 4. Khai triển mới và tính tích phân từ chuỗi hình học

Thay vì tính đạo hàm cấp cao vất vả, ta chỉ cần tích phân chuỗi hình học $\dfrac{1}{1+t} = \sum_{n=0}^\infty (-1)^n t^n$ ($\lvert t\rvert < 1$).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khai triển $\ln(1+x)$).** Tích phân từng số hạng $\dfrac{1}{1+t} = \sum_{n=0}^\infty (-1)^n t^n$ từ $0$ đến $x$ ($\lvert x\rvert < 1$):

$$\ln(1+x) = \sum_{n=0}^\infty \frac{(-1)^n x^{n+1}}{n+1} = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots, \qquad \lvert x\rvert < 1.$$

Tại đầu mút $x = 1$, chuỗi số $1 - \frac{1}{2} + \frac{1}{3} - \cdots$ hội tụ theo Leibniz, và định lý Abel đảm bảo tổng vẫn bằng $\ln 2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($\arctan x$ và công thức tính $\pi$).** Tích phân $\dfrac{1}{1+t^2} = \sum_{n=0}^\infty (-1)^n t^{2n}$ từ $0$ đến $x$:

$$\arctan x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{2n+1} = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots, \qquad \lvert x\rvert \le 1.$$

Thay $x = 1$ cho chuỗi Leibniz $\dfrac{\pi}{4} = 1 - \frac{1}{3} + \frac{1}{5} - \cdots$, nhưng chuỗi này hội tụ quá chậm ($1000$ số hạng chỉ được $\pi \approx 3.1406$). Dùng công thức Machin $\dfrac{\pi}{4} = 4\arctan\tfrac{1}{5} - \arctan\tfrac{1}{239}$, chỉ cần $5$ số hạng cho $\arctan\tfrac{1}{5}$ và $2$ số hạng cho $\arctan\tfrac{1}{239}$ đã tính được $\pi$ với sai số $3 \times 10^{-8}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tích phân đường cong chuẩn).** Từ $e^{-x^2} = \sum_{n=0}^\infty \tfrac{(-1)^n x^{2n}}{n!}$ (hội tụ trên toàn $\mathbb{R}$):

$$\int_0^1 e^{-x^2}\,dx = \sum_{n=0}^\infty \frac{(-1)^n}{n!\,(2n+1)} = 1 - \frac{1}{3} + \frac{1}{10} - \frac{1}{42} + \frac{1}{216} - \frac{1}{1320} + \cdots$$

Sáu số hạng đầu cho $0.746729$; đây là chuỗi đan dấu nên sai số không quá số hạng kế tiếp $\tfrac{1}{6!\cdot 13} = 1.1 \times 10^{-4}$. Giá trị thật $0.746824$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tích phân $\frac{\sin x}{x}$).** $\displaystyle\int_0^1 \frac{\sin x}{x}\,dx = \sum_{n=0}^\infty \frac{(-1)^n}{(2n+1)!\,(2n+1)} = 1 - \frac{1}{18} + \frac{1}{600} - \frac{1}{35280} + \cdots \approx 0.946083$.
</div>

## 5. Thí nghiệm số và khám phá: Tính tổng chuỗi số ngược dòng

Ngoài việc tính tích phân, Định lý 1 còn giúp **tính tổng chính xác của những chuỗi số tưởng chừng vô phương** bằng cách xem chuỗi số là giá trị tại một điểm cụ thể của một chuỗi lũy thừa đã đạo hàm hoặc tích phân.

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét ba chuỗi số sau và tổng từng phần $S_N$ của chúng:
1. $A = \sum_{n=1}^\infty \dfrac{n}{2^n}$
2. $B = \sum_{n=1}^\infty \dfrac{1}{n\cdot 2^n}$
3. $C = \sum_{n=1}^\infty \dfrac{n^2}{2^n}$

| $N$ | $S_N(A)$ | $S_N(B)$ | $S_N(C)$ |
|---|---|---|---|
| $3$ | $1.3750$ | $0.6667$ | $2.8750$ |
| $6$ | $1.8750$ | $0.6914$ | $5.0313$ |
| $10$ | $1.9883$ | $0.6931$ | $5.8809$ |
| $20$ | $2.0000$ | $0.6931$ | $5.9995$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Từ chuỗi hình học $\sum_{n=0}^\infty x^n = \dfrac{1}{1-x}$, làm thế nào tạo ra nhân tử $n$ trên tử số để tìm công thức đóng cho $A$?
2. Làm thế nào tạo ra nhân tử $n$ dưới mẫu số để tìm giá trị chính xác của $B$?
3. Khi biết $\sum_{n=1}^\infty n x^n = \dfrac{x}{(1-x)^2}$, cần nhân thêm $x$ và đạo hàm thêm một lần nữa thế nào để ra $C = 6$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Đạo hàm $\sum_{n=0}^\infty x^n = \frac{1}{1-x}$ được $\sum_{n=1}^\infty n x^{n-1} = \frac{1}{(1-x)^2}$, rồi nhân hai vế với $x$: $\sum_{n=1}^\infty n x^n = \frac{x}{(1-x)^2}$. Thay $x = \frac{1}{2}$ cho $A = \frac{1/2}{(1/2)^2} = 2$.
2. Thay $t = -\frac{1}{2}$ vào chuỗi $\ln(1+t)$ (thu được từ tích phân $\frac{1}{1+t}$) rồi đổi dấu: $B = -\ln(1 - \frac{1}{2}) = \ln 2 \approx 0.693147$.
3. Đạo hàm $\sum_{n=1}^\infty n x^n = \frac{x}{(1-x)^2}$ rồi lại nhân $x$: $\sum_{n=1}^\infty n^2 x^n = \frac{x(1+x)}{(1-x)^3}$. Tại $x = \frac{1}{2}$ cho $C = \frac{(1/2)(3/2)}{(1/2)^3} = 6$.

</details>
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5 (Tóm tắt kỹ thuật tính tổng).** Đạo hàm $\sum_{n\ge 0} x^n = \tfrac{1}{1-x}$ rồi nhân với $x$: $\sum_{n\ge 1} n x^n = \dfrac{x}{(1-x)^2}$. Với $x = \tfrac{1}{2}$: $\sum \tfrac{n}{2^n} = 2$.

Thay $x = -\tfrac{1}{2}$ vào $\ln(1+x)$ rồi đổi dấu: $\sum_{n\ge 1} \dfrac{1}{n 2^n} = -\ln\left(1 - \tfrac{1}{2}\right) = \ln 2$.
</div>

## 6. Ứng dụng

### Nhóm A – Thống kê: Hàm lỗi $\operatorname{erf}(x)$ và phân phối chuẩn

Xác suất để biến ngẫu nhiên chuẩn tắc $Z \sim \mathcal{N}(0, 1)$ nằm trong $[-z, z]$ được tính bằng $\operatorname{erf}(z/\sqrt{2})$, trong đó **hàm lỗi (error function)** định nghĩa là:

$$\operatorname{erf}(x) = \frac{2}{\sqrt{\pi}}\int_0^x e^{-t^2}\,dt = \frac{2}{\sqrt{\pi}}\sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{n!\,(2n+1)}.$$

Vì $\int e^{-t^2}\,dt$ không có nguyên hàm sơ cấp, mọi thư viện tính toán khoa học (như `scipy.special.erf`) đều dùng chuỗi lũy thừa này khi $\lvert x\rvert$ nhỏ và dùng khai triển tiệm cận khi $\lvert x\rvert$ lớn.

### Nhóm B – Xác suất: Kỳ vọng của phân phối hình học

Nếu mỗi phép thử độc lập thành công với xác suất $p \in (0, 1)$, số lần thử $N$ cho đến lần thành công đầu tiên có xác suất $P(N = n) = (1-p)^{n-1}p$. Kỳ vọng số lần thử là:

$$\mathbb{E}[N] = \sum_{n=1}^\infty n (1-p)^{n-1} p = p \cdot \frac{1}{\big(1 - (1-p)\big)^2} = \frac{1}{p},$$

suy ra trực tiếp từ công thức đạo hàm chuỗi hình học $\sum_{n=1}^\infty n x^{n-1} = \frac{1}{(1-x)^2}$ với $x = 1-p$. Ví dụ, tung xúc xắc đến khi ra mặt $6$ ($p = 1/6$) thì trung bình cần $6$ lần tung.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá, kèm phần bài tập bổ sung theo phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Từ $\tfrac{1}{1-x} = \sum x^n$, khai triển $\tfrac{1}{(1-x)^2}$ và $\tfrac{1}{(1-x)^3}$.
2. Khai triển $\int_0^x \cos(t^2)\,dt$ (tích phân Fresnel) đến bậc $9$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\sum (n+1)x^n$; $\sum \tfrac{(n+1)(n+2)}{2}x^n$.
2. $x - \tfrac{x^5}{10} + \tfrac{x^9}{216} - \cdots$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\sum_{n\ge 1} \dfrac{n^2}{2^n}$.
4. Tính $\displaystyle\int_0^{0.5}\frac{dx}{1+x^4}$ với sai số dưới $10^{-4}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Đạo hàm $\sum n x^n = \tfrac{x}{(1-x)^2}$ rồi nhân $x$: $\sum n^2 x^n = \tfrac{x(1+x)}{(1-x)^3}$. Với $x = \tfrac{1}{2}$: $6$.
4. $\sum (-1)^n \tfrac{0.5^{4n+1}}{4n+1} = 0.5 - 0.00625 + 0.000217 - \cdots \approx 0.49397$; số hạng kế tiếp $\approx 9.4 \times 10^{-6}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tìm hàm $f$ có khai triển $\sum_{n\ge 0} \dfrac{x^{2n+1}}{2n+1}$ trên $(-1, 1)$.
6. Chứng minh $y = \sum \tfrac{x^n}{n!}$ thỏa $y' = y$, $y(0) = 1$, và suy ra $y = e^x$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đạo hàm cho $\sum x^{2n} = \tfrac{1}{1-x^2}$, nên $f(x) = \tfrac{1}{2}\ln\tfrac{1+x}{1-x} = \operatorname{artanh} x$.
6. Đạo hàm từng số hạng cho lại chính chuỗi. Đặt $g = y e^{-x}$: $g' = 0$, $g(0) = 1$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Để tính $\int_0^1 e^{-x^2}\,dx$ đến sai số $10^{-4}$, ta có hai phương pháp: (a) Quy tắc Simpson (bài 04_05) và (b) Tích phân từng số hạng chuỗi Maclaurin (Ví dụ 3). Phương pháp nào hiệu quả hơn khi cận trên là $x = 1$, và điều gì xảy ra nếu cận trên là $x = 10$?
8. *(Tư duy phản biện)* Chuỗi $f(x) = \sum_{n=1}^\infty \frac{x^n}{n^2}$ có miền hội tụ là $[-1, 1]$. Một bạn lấy đạo hàm từng số hạng được $f'(x) = \sum_{n=1}^\infty \frac{x^{n-1}}{n}$ rồi kết luận $f'(x)$ cũng hội tụ tại cả hai đầu mút $\pm 1$. Nhận xét này đúng hay sai?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Tại $x = 1$, chuỗi Maclaurin chỉ cần $6$ số hạng (rất nhanh, không cần chia lưới). Nhưng nếu cận trên là $x = 10$, các số hạng đầu của chuỗi $10^{2n}/n!$ phình to khổng lồ gây mất chính xác số học (bài 08_06); khi đó quy tắc Simpson hoặc cầu phương thích nghi ổn định hơn hẳn!
8. **Sai!** Định lý 1 chỉ bảo toàn **bán kính hội tụ** ($R = 1$) trên khoảng mở $(-1, 1)$, không bảo toàn tính hội tụ ở hai đầu mút. Chuỗi đạo hàm $\sum \frac{x^{n-1}}{n}$ phân kỳ tại $x = 1$ (chuỗi điều hòa) và chỉ còn hội tụ tại $x = -1$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Trong Vật lý và Kỹ thuật, nhiều phương trình vi phân như phương trình Bessel $x^2 y'' + x y' + (x^2 - \nu^2)y = 0$ không giải được bằng hàm sơ cấp. Hãy tìm hiểu **phương pháp chuỗi lũy thừa (phương pháp Frobenius)**: giả sử nghiệm có dạng $y = \sum c_n x^n$, lấy đạo hàm từng số hạng rồi đồng nhất hệ số để tìm nghiệm $J_0(x)$ (xuất hiện ở bài 15 bên dưới!).
{: start="9"}

**Bổ sung (phong cách Demidovich).**

10. Từ khai triển $\dfrac{1}{\sqrt{1 - t^2}} = \displaystyle\sum_{k=0}^{\infty} \frac{(2k)!}{4^k (k!)^2}\,t^{2k}$ ($\lvert t\rvert < 1$), tìm chuỗi Maclaurin của $\arcsin x$.
11. Tính tổng chuỗi $\displaystyle\sum_{n=1}^{\infty} n^2 x^n$ với $\lvert x\rvert < 1$ bằng cách lấy đạo hàm từng số hạng.
12. Tính tổng hai chuỗi số $\displaystyle\sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n \cdot 2^n}$ và $\displaystyle\sum_{n=0}^{\infty} \frac{1}{(2n+1)\,3^{2n+1}}$.
13. Tính $\displaystyle\int_0^{1/2} \frac{\ln(1+x)}{x}\,dx$ chính xác đến $10^{-3}$ bằng cách tích phân từng số hạng.
14. Viết chuỗi lũy thừa của $\displaystyle\int_0^x \frac{\sin t}{t}\,dt$ và ước lượng $\displaystyle\int_0^1 \frac{\sin t}{t}\,dt$ bằng $3$ số hạng đầu.
15. Chứng minh hàm Bessel bậc $0$ là $J_0(x) = \displaystyle\sum_{k=0}^{\infty} \frac{(-1)^k}{(k!)^2}\left(\frac{x}{2}\right)^{2k}$ thỏa mãn phương trình $x^2 y'' + x y' + x^2 y = 0$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. Tích phân từng số hạng từ $0$ đến $x$: $\arcsin x = \sum_{k=0}^\infty \frac{(2k)!}{4^k (k!)^2 (2k+1)} x^{2k+1} = x + \frac{x^3}{6} + \frac{3x^5}{40} + \cdots$
11. Từ $\sum_{n=1}^\infty n x^n = \frac{x}{(1-x)^2}$, lấy đạo hàm rồi nhân $x$: $\sum_{n=1}^\infty n^2 x^n = \frac{x(1+x)}{(1-x)^3}$.
12. Chuỗi 1 là giá trị của $\ln(1+x)$ tại $x = \frac{1}{2}$, bằng $\ln\frac{3}{2}$. Chuỗi 2 là $\frac{1}{2}\ln\frac{1+x}{1-x}$ tại $x = \frac{1}{3}$, bằng $\frac{1}{2}\ln 2$.
13. $\int_0^{1/2} \frac{\ln(1+x)}{x}\,dx = \sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^2 2^n}$. Vì số hạng thứ $6$ là $\frac{1}{36 \cdot 64} \approx 4.3 \times 10^{-4} < 10^{-3}$, tổng $5$ số hạng đầu cho $\approx 0.4487$.
14. $\sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{(2k+1)(2k+1)!}$; với $x = 1$, $3$ số hạng đầu cho $1 - \frac{1}{18} + \frac{1}{600} \approx 0.9461$.
15. Đạo hàm từng số hạng: $x^2 J_0'' + x J_0' = \sum_{k=1}^\infty \frac{(-1)^k (2k)^2}{(k!)^2 2^{2k}} x^{2k} = \sum_{k=1}^\infty \frac{(-1)^k}{((k-1)!)^2 2^{2k-2}} x^{2k} = -x^2 J_0(x)$ (đổi chỉ số $m = k - 1$).
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định lý chính:** Bên trong khoảng hội tụ $(a-R, a+R)$, chuỗi lũy thừa được đạo hàm và tích phân từng số hạng như đa thức; bán kính hội tụ $R$ giữ nguyên (nhưng hai đầu mút có thể đổi).
- **Tính duy nhất:** Mọi chuỗi lũy thừa đều là chuỗi Taylor của tổng của nó.
- **Công cụ sinh khai triển & tổng chuỗi:** Từ chuỗi hình học $\frac{1}{1-x}$, tích phân cho $\ln(1+x)$, $\arctan x$; đạo hàm cho $\sum n x^n = \frac{x}{(1-x)^2}$.
- **Ứng dụng:** Tính $\pi$, tính $\int e^{-x^2}\,dx$, $\int \frac{\sin x}{x}\,dx$, hàm lỗi $\operatorname{erf}(x)$ và kỳ vọng phân phối hình học.
</div>
