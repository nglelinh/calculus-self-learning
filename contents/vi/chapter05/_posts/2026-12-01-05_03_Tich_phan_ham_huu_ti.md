---
layout: post
title: "Tích phân hàm hữu tỉ"
chapter: '05'
order: 3
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Chia đa thức, phân tích phân thức thành các phân thức đơn giản, và tích phân từng loại: nghiệm thực đơn, nghiệm bội, nhân tử bậc hai vô nghiệm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được bản chất của phân tích phân thức đơn giản như phép "quy đồng mẫu số đọc ngược";
- đưa phân thức hữu tỷ về dạng thực sự (bậc tử nhỏ hơn bậc mẫu) bằng phép chia đa thức;
- phân tích phân thức thành tổng các phân thức đơn giản (nghiệm đơn, nghiệm bội, bậc hai vô nghiệm) và tìm hệ số nhanh;
- tích phân mọi phân thức đơn giản và giải phương trình logistic.

</div>

## 1. Bài toán mở đầu: Tăng trưởng bị giới hạn

Khi một sản phẩm công nghệ mới ra mắt trong thị trường có tối đa $M$ khách hàng tiềm năng, tốc độ tăng trưởng số người dùng $P(t)$ tỷ lệ với cả số người đang dùng $P$ lẫn phần thị trường còn trống $(1 - P/M)$:

$$\frac{dP}{dt} = kP\left(1 - \frac{P}{M}\right).$$

**Câu hỏi:** Để tìm công thức $P(t)$, ta tách biến và cần tính tích phân:

$$\int \frac{M\,dP}{P(M-P)} = \int k\,dt.$$

Đổi biến $u = P(M-P)$ không khử được tử số vì $du = (M - 2P)\,dP$, còn tích phân từng phần chỉ làm phân thức phức tạp thêm. Làm sao tính được nguyên hàm của phân thức có mẫu là tích $P(M-P)$?

Tình huống này gặp rất thường xuyên trong phương trình vi phân, biến đổi Laplace của mạch điện, và cả sau khi đổi biến lượng giác/vô tỷ (bài 05_04). Điểm đặc biệt là **mọi hàm hữu tỷ $\dfrac{P(x)}{Q(x)}$ đều có nguyên hàm sơ cấp** nhờ một quy trình đại số cố định.

## 2. Trực giác đại số: Quy đồng mẫu số đọc ngược

![Tách phân thức hữu tỷ 1/(x^2 - 1)]({{ site.baseurl }}/img/chapter05/05_03_partial_fractions.svg)
*Tách $\frac{1}{x^2-1}$ thành tổng hai phân thức đơn giản $\frac{1/2}{x-1} - \frac{1/2}{x+1}$ tách riêng hai tiệm cận đứng $x = \pm 1$.*

Khi học đại số phổ thông, ta quen với phép **quy đồng mẫu số** — gộp nhiều phân thức đơn giản thành một phân thức cồng kềnh:

$$\frac{1}{P} + \frac{1}{M - P} = \frac{(M - P) + P}{P(M - P)} = \frac{M}{P(M - P)}.$$

Để tính tích phân, ta đi theo **chiều ngược lại**: phân rã phân thức có mẫu bậc cao thành tổng các phân thức đơn giản mà mỗi phân thức chỉ chứa *một* nhân tử ở mẫu:
- Nếu mẫu là $(x-a)$, nguyên hàm ra $\ln\lvert x-a\rvert$.
- Nếu mẫu là $(x-a)^k$ ($k \ge 2$), nguyên hàm ra lũy thừa $-\dfrac{1}{(k-1)(x-a)^{k-1}}$.
- Nếu mẫu là tam thức bậc hai vô nghiệm $x^2 + px + q$, tách tử theo đạo hàm của mẫu sẽ ra $\ln(x^2+px+q)$ và $\arctan$.

Nói cách khác, thay vì vật lộn với một đa thức mẫu bậc cao, ta **chia để trị** thành các mẫu bậc $1$ và bậc $2$.


### Video ngắn: Tích phân hàm hữu tỷ và phân tích nhân tử

{% include reel.html src="calc-0503-partial-fractions.mp4" caption="Phân tích phân thức hữu tỷ, mẹo che tay Heaviside và đường cong Logistic." %}

{% include reel.html src="calc-0503-heaviside-cover-up.mp4" caption="Đào sâu mẹo che tay Heaviside: bước chia đa thức khi deg(tử) ≥ deg(mẫu), tìm nhanh hệ số nghiệm đơn trong vài giây, lưu ý nghiệm bội / tam thức vô nghiệm và cách kiểm chứng bằng thay giá trị x (video có lời, 3 phút 4 giây)." %}

## 3. Khám phá quy luật phân tích hệ số

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá.** Xét ba phân thức có bậc tử nhỏ hơn bậc mẫu (cùng $\deg Q = 3$ hoặc $2$):

| Loại mẫu số $Q(x)$ | Ví dụ phân thức | Dạng phân tích thử | Số ẩn hệ số |
|---|---|---|---|
| Nghiệm thực đơn | $\dfrac{x+5}{(x-1)(x+2)}$ | $\dfrac{A}{x-1} + \dfrac{B}{x+2}$ | $2$ ($A, B$) |
| Nghiệm thực bội | $\dfrac{x+3}{x(x-1)^2}$ | $\dfrac{A}{x} + \dfrac{B}{x-1} + \dfrac{C}{(x-1)^2}$ | $3$ ($A, B, C$) |
| Bậc hai vô nghiệm | $\dfrac{2x+3}{(x+1)(x^2+2x+5)}$ | $\dfrac{A}{x+1} + \dfrac{Bx+C}{x^2+2x+5}$ | $3$ ($A, B, C$) |

Hãy trả lời $3$ câu hỏi khám phá sau:
1. Ở dòng 2, tại sao với nhân tử $(x-1)^2$ ta không viết $\dfrac{A}{x} + \dfrac{C}{(x-1)^2}$ cho gọn, mà bắt buộc phải có thêm $\dfrac{B}{x-1}$? Thử kiểm tra với $\dfrac{x+3}{x(x-1)^2}$ xem nếu bỏ $\dfrac{B}{x-1}$ thì có tìm được $A, C$ không?
2. Ở dòng 3, tại sao tử số trên $x^2+2x+5$ phải là bậc nhất $Bx+C$ chứ không phải hằng số $B$?
3. Ở mọi dòng, **số ẩn hệ số** ở vế phải có mối liên hệ gì với **bậc của mẫu số $\deg Q$**?

<details markdown="1">
<summary>Gợi ý phân tích khám phá</summary>

1. Nếu bỏ $\frac{B}{x-1}$ và quy đồng $\frac{A}{x} + \frac{C}{(x-1)^2} = \frac{A(x-1)^2 + Cx}{x(x-1)^2}$, ta chỉ có $2$ ẩn $A, C$ để khớp với $3$ hệ số của một đa thức bậc $2$ ($0\cdot x^2 + 1\cdot x + 3$). Thay $x=0 \implies A=3$, $x=1 \implies C=4$, nhưng hệ số $x^2$ lại là $A = 3 \ne 0$: vô nghiệm! Phải có $\frac{B}{x-1}$ mới đủ $3$ bậc tự do ($B = -3$).
2. Vì $(x^2+2x+5)$ là nhân tử bậc $2$ bất khả quy trên $\mathbb{R}$; phần dư khi chia cho đa thức bậc $2$ có thể đạt tới bậc $1$, tức $Bx+C$ ($2$ bậc tự do).
3. **Số ẩn hệ số luôn bằng đúng $\deg Q$**! Khi quy đồng, bài toán tìm hệ số chính là giải một hệ $\deg Q$ phương trình tuyến tính với $\deg Q$ ẩn.

</details>
</div>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân thức thực sự và phép chia đa thức).** Phân thức hữu tỷ $\dfrac{P(x)}{Q(x)}$ gọi là **thực sự** nếu $\deg P < \deg Q$. Nếu $\deg P \ge \deg Q$, ta luôn chia được đa thức:

$$\frac{P(x)}{Q(x)} = S(x) + \frac{R(x)}{Q(x)}, \qquad \text{với } \deg R < \deg Q.$$

Đa thức thương $S(x)$ tích phân ngay lập tức theo quy tắc lũy thừa, chỉ còn lại phân thức thực sự $\dfrac{R(x)}{Q(x)}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân tích thành phân thức đơn giản).** Mọi đa thức thực $Q(x)$ đều phân tích được thành tích các nhân tử bậc nhất $(x-a)^k$ và các nhân tử bậc hai vô nghiệm $(x^2+px+q)^m$ ($p^2-4q<0$). Khi $\deg R<\deg Q$:

- Mỗi nhân tử $(x-a)^k$ của $Q$ đóng góp các số hạng:
  $$\frac{A_1}{x-a}+\frac{A_2}{(x-a)^2}+\dots+\frac{A_k}{(x-a)^k}.$$
- Mỗi nhân tử $(x^2+px+q)^m$ vô nghiệm đóng góp các số hạng:
  $$\frac{B_1x+C_1}{x^2+px+q}+\dots+\frac{B_mx+C_m}{(x^2+px+q)^m}.$$

Khi đó $\dfrac{R(x)}{Q(x)}$ bằng tổng tất cả các số hạng trên với bộ hằng số $A_i, B_j, C_j$ **duy nhất**.
</div>

## 5. Bản chất toán học và quy trình tính toán

**Tại sao phân tích luôn tồn tại duy nhất và luôn tích phân được?**
Về mặt đại số tuyến tính, không gian các đa thức $R(x)$ có bậc nhỏ hơn $n = \deg Q$ là một không gian vector $n$ chiều. Các tử số sau khi quy đồng của $n$ phân thức đơn giản tạo thành $n$ đa thức độc lập tuyến tính (do tính nguyên tố cùng nhau giữa các nhân tử khác nhau của $Q$), nên chúng lập thành một **cơ sở** cho không gian $n$ chiều đó. Vì vậy, mọi $R(x)$ bậc $< n$ đều biểu diễn được một cách **duy nhất**!

Về mặt giải tích, quy trình $4$ bước sau đảm bảo tích phân được mọi hàm hữu tỷ:
1. Nếu $\deg P\ge\deg Q$, chia đa thức: $\dfrac{P}{Q}=S(x)+\dfrac{R(x)}{Q(x)}$ với $\deg R<\deg Q$.
2. Phân tích mẫu $Q(x)$ thành tích các nhân tử bậc nhất và bậc hai vô nghiệm trên $\mathbb{R}$.
3. Viết $\dfrac{R}{Q}$ thành tổng các phân thức đơn giản (Định lý 1), quy đồng và tìm hệ số (bằng cách thay nghiệm của mẫu — *phương pháp che tay Heaviside* — rồi đồng nhất hệ số các lũy thừa của $x$).
4. Tích phân từng số hạng theo hai công thức nền tảng:
   - $\displaystyle\int\frac{dx}{x-a}=\ln\lvert x-a\rvert+C$, và $\displaystyle\int\frac{dx}{(x-a)^k}=-\frac{1}{(k-1)(x-a)^{k-1}}+C$ ($k\ge 2$).
   - Với mẫu bậc hai vô nghiệm, tách tử thành $(\text{hằng số}) \times (\text{đạo hàm của mẫu}) + \text{hằng số}$, rồi hoàn thành bình phương phần còn lại:
     $$\int\frac{dx}{(x+\alpha)^2+\beta^2}=\frac{1}{\beta}\arctan\frac{x+\alpha}{\beta}+C.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nghiệm đơn).** Tính $\displaystyle\int\frac{x+5}{x^2+x-2}\,dx$.

Mẫu $=(x-1)(x+2)$. Viết $\dfrac{x+5}{(x-1)(x+2)}=\dfrac{A}{x-1}+\dfrac{B}{x+2}$, tức $x+5=A(x+2)+B(x-1)$.
- Thay $x=1$: $6=3A \implies A=2$.
- Thay $x=-2$: $3=-3B \implies B=-1$.

Vậy:
$$\int\frac{x+5}{x^2+x-2}\,dx=2\ln\lvert x-1\rvert-\ln\lvert x+2\rvert+C .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nghiệm bội).** Tính $\displaystyle\int\frac{x^2+1}{x(x-1)^2}\,dx$.

Viết $\dfrac{x^2+1}{x(x-1)^2}=\dfrac{A}{x}+\dfrac{B}{x-1}+\dfrac{C}{(x-1)^2}$, suy ra $x^2+1=A(x-1)^2+Bx(x-1)+Cx$.
- Thay $x=0$: $1 = A$.
- Thay $x=1$: $2 = C$.
- Đồng nhất hệ số $x^2$: $1 = A+B \implies B = 0$.

Vậy:
$$\int\frac{x^2+1}{x(x-1)^2}\,dx=\ln\lvert x\rvert-\frac{2}{x-1}+C .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bậc hai vô nghiệm và chia đa thức).**

- $\displaystyle\int\frac{dx}{x^2+2x+5}=\int\frac{dx}{(x+1)^2+4}=\frac{1}{2}\arctan\frac{x+1}{2}+C$.
- $\displaystyle\int\frac{x^3}{x^2+1}\,dx$: bậc tử ($3$) $\ge$ bậc mẫu ($2$) nên phải chia đa thức trước, được $x-\dfrac{x}{x^2+1}$. Suy ra tích phân bằng $\dfrac{x^2}{2}-\dfrac{1}{2}\ln(x^2+1)+C$.
</div>

{% include interactive-frame.html path="interactives/chapter05/partial-fractions.html" title="Phân tích thành phân thức đơn giản" description="Đổi tử số và các nghiệm của mẫu, xem từng bước tìm hệ số." height="760px" %}

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.** (1) Quên chia đa thức khi $\deg P \ge \deg Q$: công thức Định lý 1 **sai hoàn toàn** nếu $\deg P \ge \deg Q$. (2) Thiếu các số hạng bậc thấp hơn của nghiệm bội: với $(x-a)^3$, phải viết đủ $\frac{A_1}{x-a} + \frac{A_2}{(x-a)^2} + \frac{A_3}{(x-a)^3}$. (3) Quên nhân tử $2$ hoặc $\frac{1}{\beta}$ khi tích phân $\frac{dx}{(x+\alpha)^2+\beta^2}$.
</div>

## 6. Ứng dụng

Kỹ thuật phân tích phân thức đơn giản là liên kết trực tiếp từ giải tích tích phân sang mô hình hóa tăng trưởng và xử lý tín hiệu.

### Nhóm A – Sinh học, Kinh tế và Học máy

**Mô hình logistic và hàm sigmoid.** Quay lại bài toán mở đầu $\dfrac{dP}{dt}=kP\left(1-\dfrac{P}{M}\right)$. Tách biến:

$$\int\frac{M\,dP}{P(M-P)}=\int k\,dt.$$

Phân tích thành phân thức đơn giản $\dfrac{M}{P(M-P)}=\dfrac{1}{P}+\dfrac{1}{M-P}$ cho ta:

$$\ln\frac{P}{M-P}=kt+c \implies P(t)=\frac{M}{1+Ae^{-kt}},\qquad A=\frac{M-P(0)}{P(0)} .$$

Trong **học máy**, khi đặt $M=1$, $A=1$, $k=1$, nghiệm trên chính là **hàm kích hoạt sigmoid** $\sigma(t)=\dfrac{1}{1+e^{-t}}$ dùng trong hồi quy logistic và mạng nơ-ron. Đạo hàm $\sigma'=\sigma(1-\sigma)$ chính là phương trình logistic ban đầu.

### Nhóm B – Kỹ thuật và Điều khiển

**Biến đổi Laplace ngược.** Trong phân tích mạch điện RLC và hệ thống điều khiển tự động, đáp ứng của hệ trong miền tần số $s$ thường là một phân thức hữu tỷ, ví dụ $Y(s)=\dfrac{1}{(s+1)(s+2)}$. Phân tích phân thức cho:

$$Y(s) = \frac{1}{s+1}-\frac{1}{s+2}.$$

Mỗi phân thức đơn giản $\dfrac{1}{s+a}$ ứng ngược lại với hàm mũ tắt dần $e^{-at}$ theo thời gian, nên tín hiệu ra là $y(t)=e^{-t}-e^{-2t}$ (sẽ học kỹ trong khóa Phương trình vi phân).

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int\dfrac{dx}{x(x+1)}$.
2. Tính $\displaystyle\int_2^3\frac{dx}{x^2-1}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\dfrac{1}{x}-\dfrac{1}{x+1}$: $\ln\left\lvert\dfrac{x}{x+1}\right\rvert+C$.
2. $\dfrac{1}{2}\Big[\ln\dfrac{x-1}{x+1}\Big]_2^3=\dfrac{1}{2}\left(\ln\dfrac{1}{2}-\ln\dfrac{1}{3}\right)=\dfrac{1}{2}\ln\dfrac{3}{2}\approx 0.2027$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\int\dfrac{2x+3}{x^2+2x+2}\,dx$.
4. Tính $\int\dfrac{dx}{x^3+x}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Tách $2x+3=(2x+2)+1$: $\ln(x^2+2x+2)+\arctan(x+1)+C$.
4. $\dfrac{1}{x(x^2+1)}=\dfrac{1}{x}-\dfrac{x}{x^2+1}$: $\ln\lvert x\rvert-\tfrac{1}{2}\ln(x^2+1)+C$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính $\int\dfrac{dx}{x^4-1}$.
6. Trong mô hình logistic với sức chứa $M=1000$, $P(0)=100$, $P(5)=500$, tìm $k$ và thời điểm $P=900$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $x^4-1=(x-1)(x+1)(x^2+1)$ và $\dfrac{1}{x^4-1}=\dfrac{1}{4}\cdot\dfrac{1}{x-1}-\dfrac{1}{4}\cdot\dfrac{1}{x+1}-\dfrac{1}{2}\cdot\dfrac{1}{x^2+1}$. Đáp số $\dfrac{1}{4}\ln\left\lvert\dfrac{x-1}{x+1}\right\rvert-\dfrac{1}{2}\arctan x+C$.
6. $A=\dfrac{1000-100}{100}=9$. $P(5)=500$ cho $9e^{-5k}=1$, $k=\tfrac{\ln 9}{5}\approx 0.439$. $P=900$ khi $9e^{-kt}=\tfrac{1}{9}$, tức $t=\tfrac{\ln 81}{k}=10$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi tính $\displaystyle\int \frac{2x}{x^2+1}\,dx$ và $\displaystyle\int \frac{x}{x^4+1}\,dx$, có nên áp dụng quy trình phân tích phân thức đơn giản ngay từ đầu không? Hay có cách nhanh hơn?
8. *(Tư duy phản biện)* Một bạn phân tích $\dfrac{x^2}{x^2-1} = \dfrac{A}{x-1} + \dfrac{B}{x+1}$, rồi thay $x=1$ và $x=-1$ thu được $A = \frac{1}{2}$, $B = -\frac{1}{2}$, dẫn tới nguyên hàm $\frac{1}{2}\ln\lvert\frac{x-1}{x+1}\rvert + C$. Đáp án này sai ở đâu và tại sao?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Không cần phân tích mẫu phức tạp! Với $\int\frac{2x}{x^2+1}\,dx$, đặt $u = x^2+1$ ra ngay $\ln(x^2+1)+C$. Với $\int\frac{x}{x^4+1}\,dx$, đặt $u = x^2$ ($du = 2x\,dx$) ra ngay $\frac{1}{2}\arctan(x^2)+C$, nhanh hơn nhiều so với tách $x^4+1$ thành hai tam thức bậc hai!
8. Sai vì $\deg(x^2) = 2 = \deg(x^2-1)$: chưa chia đa thức! Thực ra $\dfrac{x^2}{x^2-1} = 1 + \dfrac{1}{x^2-1} = 1 + \dfrac{1}{2(x-1)} - \dfrac{1}{2(x+1)}$, nên kết quả đúng phải có thêm số hạng $x$: $x + \dfrac{1}{2}\ln\left\lvert\dfrac{x-1}{x+1}\right\rvert + C$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Công thức Heaviside tổng quát)* Nếu $Q(x)$ chỉ có các nghiệm thực đơn và $Q(a) = 0$ (với $Q'(a) \ne 0$), hãy chứng minh hệ số $A$ của số hạng $\dfrac{A}{x-a}$ trong phân tích $\dfrac{R(x)}{Q(x)}$ luôn bằng đúng $\dfrac{R(a)}{Q'(a)}$.
10. *(Liên kết số phức)* Vì sao trên trường số phức $\mathbb{C}$, **không tồn tại** nhân tử bậc hai vô nghiệm, và mọi phân thức đơn giản chỉ có dạng $\dfrac{A}{(x-z_0)^k}$? Nếu dùng số phức để tách $\dfrac{1}{x^2+1} = \dfrac{1}{2i}\left(\dfrac{1}{x-i} - \dfrac{1}{x+i}\right)$, biểu thức $\ln\dfrac{x-i}{x+i}$ liên hệ thế nào với $\arctan x$?
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Viết $Q(x) = (x-a)Q_1(x)$ với $Q_1(a) \ne 0$. Đạo hàm tại $a$: $Q'(a) = Q_1(a)$. Mặt khác, theo phương pháp che tay, $A = \lim_{x\to a}(x-a)\dfrac{R(x)}{Q(x)} = \dfrac{R(a)}{Q_1(a)} = \dfrac{R(a)}{Q'(a)}$.
10. Theo Định lý cơ bản của Đại số, mọi đa thức đều phân tích hết thành nhân tử bậc nhất trên $\mathbb{C}$. Công thức Euler cho thấy $\frac{1}{2i}\ln\frac{x-i}{x+i}$ chính là biểu diễn phức của $\arctan x$ (sai khác hằng số $-\frac{\pi}{2}$).
{: start="9"}

</details>

### Bài tập bổ sung (phong cách Demidovich)

7. Tính $\displaystyle\int \frac{x^3+1}{x^2-3x+2}\,dx$.
8. Tính $\displaystyle\int \frac{dx}{x(x+1)^2}$.
9. Tính $\displaystyle\int \frac{dx}{x^3+1}$.
10. Tính $\displaystyle\int \frac{dx}{x^4+1}$ (gợi ý: phân tích $x^4+1 = (x^2-\sqrt{2}x+1)(x^2+\sqrt{2}x+1)$).
11. Tính $\displaystyle\int \frac{x^2\,dx}{(x^2+1)^2}$.
12. Tính $\displaystyle\int \frac{dx}{(x^2+2x+2)^2}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Chia đa thức rồi phân tích: $x+3-\dfrac{2}{x-1}+\dfrac{9}{x-2}$, suy ra $\dfrac{x^2}{2}+3x-2\ln\lvert x-1\rvert+9\ln\lvert x-2\rvert+C$.
8. $\dfrac{1}{x(x+1)^2}=\dfrac{1}{x}-\dfrac{1}{x+1}-\dfrac{1}{(x+1)^2}$, nguyên hàm là $\ln\left\lvert\dfrac{x}{x+1}\right\rvert + \dfrac{1}{x+1} + C$.
9. $\dfrac{1}{x^3+1}=\dfrac{1}{3}\left(\dfrac{1}{x+1}-\dfrac{x-2}{x^2-x+1}\right)$, nguyên hàm là $\dfrac{1}{3}\ln\lvert x+1\rvert - \dfrac{1}{6}\ln(x^2-x+1) + \dfrac{1}{\sqrt{3}}\arctan\dfrac{2x-1}{\sqrt{3}} + C$.
10. $\dfrac{1}{x^4+1}=\dfrac{1}{2\sqrt{2}}\left(\dfrac{x+\sqrt{2}}{x^2+\sqrt{2}x+1}-\dfrac{x-\sqrt{2}}{x^2-\sqrt{2}x+1}\right)$, suy ra $\dfrac{1}{4\sqrt{2}}\ln\dfrac{x^2+\sqrt{2}x+1}{x^2-\sqrt{2}x+1} + \dfrac{1}{2\sqrt{2}}\big(\arctan(\sqrt{2}x+1)+\arctan(\sqrt{2}x-1)\big)+C$.
11. Viết $\dfrac{x^2}{(x^2+1)^2}=\dfrac{1}{x^2+1}-\dfrac{1}{(x^2+1)^2}$, thu được $\dfrac{1}{2}\arctan x - \dfrac{x}{2(x^2+1)} + C$.
12. Đặt $u=x+1$: $\int\dfrac{du}{(u^2+1)^2}=\dfrac{x+1}{2(x^2+2x+2)}+\dfrac{1}{2}\arctan(x+1)+C$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bước 1 (Chia đa thức):** Luôn kiểm tra $\deg P < \deg Q$ trước khi phân tích; nếu không, chia lấy thương và phần dư.
- **Bước 2 (Phân tích theo mẫu):** Nghiệm đơn $a$ góp $\tfrac{A}{x-a}$; nghiệm bội $k$ góp đủ $\tfrac{A_1}{x-a}+\dots+\tfrac{A_k}{(x-a)^k}$; bậc hai vô nghiệm góp $\tfrac{Bx+C}{x^2+px+q}$.
- **Bước 3 (Tìm hệ số & Tích phân):** Thay nghiệm của mẫu rồi đồng nhất hệ số; kết quả luôn là tổ hợp của đa thức, $\ln$, phân thức và $\arctan$.
- **Ứng dụng chính:** Giải phương trình logistic (cho ra hàm sigmoid trong học máy) và biến đổi Laplace ngược.
</div>
