---
layout: post
title: "Quy tắc tính giới hạn, giới hạn một phía và ở vô cực"
chapter: '01'
order: 3
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Quy tắc tổng, tích, thương, định lý kẹp, giới hạn trái và phải, giới hạn khi x tiến ra vô cực và các đường tiệm cận."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích được *vì sao* các quy tắc đại số của giới hạn cho phép tính nhanh mà không cần quay lại chứng minh $\varepsilon$–$\delta$ mỗi lần;
- khử dạng $\tfrac{0}{0}$ và $\infty-\infty$ bằng phân tích nhân tử hoặc nhân lượng liên hợp;
- vận dụng định lý kẹp cho biểu thức có hàm bị chặn nhân với vô cùng bé;
- tính giới hạn một phía, giới hạn ở vô cực (chú ý dấu của căn bậc hai khi $x\to -\infty$) và xác định tiệm cận đứng, tiệm cận ngang.

</div>

## 1. Bài toán mở đầu: Vận tốc giới hạn của người nhảy dù

Một người nhảy dù có khối lượng $m = 70\text{ kg}$ rơi tự do trong không khí với lực cản tỷ lệ thuận với vận tốc (hệ số cản $k = 14\text{ kg/s}$, gia tốc trọng trường $g = 9{,}8\text{ m/s}^2$). Theo cơ học, vận tốc tại thời điểm $t$ giây là:

$$
v(t)=\frac{mg}{k}\left(1-e^{-kt/m}\right).
$$

**Câu hỏi:** Khi rơi đủ lâu ($t$ rất lớn), vận tốc người nhảy dù có tăng mãi không hay tiến tới một ngưỡng ổn định? Nếu phải dùng định nghĩa $\varepsilon$–$\delta$ (bài 01_02) từ đầu cho mọi biểu thức phức tạp như $\lim_{t\to\infty} v(t)$ hay $\lim_{x\to 2}\dfrac{x^3-8}{x^2-4}$, việc tính toán sẽ cực kỳ nặng nề.

Ta cần một bộ "quy tắc đại số" để tách biểu thức lớn thành các mảnh nhỏ đã biết giới hạn, đồng thời xử lý được ba tình huống mở rộng thường gặp:
- **Dạng vô định $\frac{0}{0}$ và $\infty-\infty$:** khi thay số trực tiếp không ra kết quả.
- **Hàm dao động hoặc không có giới hạn riêng lẻ:** như $x^2\sin\frac{1}{x}$ khi $x \to 0$.
- **Giới hạn một phía và giới hạn ở vô cực:** để mô tả điểm gãy, tiệm cận đứng và hành vi dài hạn ($t \to \infty$).

## 2. Trực giác hình học và ý chính

![Định lý kẹp cho x^2 sin(1/x)]({{ site.baseurl }}/img/chapter01/01_03_squeeze_theorem.svg)
*Đồ thị $f(x) = x^2\sin(1/x)$ bị kẹp giữa $-x^2$ và $x^2$, nên buộc phải hội tụ về $0$ khi $x \to 0$.*

1. **Đại số giới hạn:** Nếu khi $x \to a$, đại lượng $f(x)$ tiến sát $L$ và $g(x)$ tiến sát $M$, thì tổng $f(x)+g(x)$ đương nhiên tiến sát $L+M$, tích tiến sát $LM$, và thương tiến sát $L/M$ (miễn là mẫu không tiến về $0$).
2. **Trực giác "kẹp" (Squeeze):** Giả sử bạn luôn đi giữa hai người bạn $g(x)$ và $h(x)$ ($g(x) \le f(x) \le h(x)$). Nếu cả hai người bạn cùng bước qua một cánh cửa duy nhất có độ cao $L$, bạn không còn lựa chọn nào khác ngoài việc đi qua đúng độ cao $L$ — kể cả khi trên đường đi bạn liên tục nhảy nhót dao động qua lại giữa hai người bạn!
3. **Một phía và vô cực:** Khi đồ thị bị đứt gãy tại $x = a$, ta xét riêng nhánh trái ($x \to a^-$) và nhánh phải ($x \to a^+$). Khi $x \to \pm\infty$, đồ thị ép sát một đường nằm ngang $y = L$ gọi là **tiệm cận ngang**; khi $f(x) \to \pm\infty$ quanh $x = a$, đồ thị dựng đứng áp sát bức tường $x = a$ gọi là **tiệm cận đứng**.

### Video ngắn: Quy tắc tính giới hạn, định lý kẹp và tiệm cận

{% include reel.html src="calc-0103-limit-laws-squeeze.mp4" caption="Khử dạng 0/0, định lý kẹp cho x² sin(1/x), tiệm cận ngang của người nhảy dù và bẫy √(x²) = |x| khi x → −∞." %}

{% include reel.html src="calc-0103-limit-laws-squeeze-asymptotes.mp4" caption="Chuyên sâu: Quy tắc tính giới hạn, khử dạng 0/0, nguyên lý kẹp và tiệm cận tại vô cực (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Các quy tắc cơ bản và Định lý kẹp

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Quy tắc tính giới hạn).** Giả sử $\lim_{x\to a}f(x)=L$ và $\lim_{x\to a}g(x)=M$ (cả hai giới hạn đều tồn tại hữu hạn). Khi đó

1. $\lim_{x\to a}\big(f(x)\pm g(x)\big)=L\pm M$;
2. $\lim_{x\to a}c\,f(x)=cL$;
3. $\lim_{x\to a}f(x)g(x)=LM$;
4. $\lim_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac{L}{M}$ nếu $M\ne0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (quy tắc tổng).** Cho $\varepsilon>0$. Có $\delta_1$ để $0<\lvert x-a\rvert<\delta_1\Rightarrow\lvert f(x)-L\rvert<\tfrac{\varepsilon}{2}$ và $\delta_2$ để $0<\lvert x-a\rvert<\delta_2\Rightarrow\lvert g(x)-M\rvert<\tfrac{\varepsilon}{2}$. Với $\delta=\min(\delta_1,\delta_2)$ và $0<\lvert x-a\rvert<\delta$:

$$\lvert(f+g)(x)-(L+M)\rvert\le\lvert f(x)-L\rvert+\lvert g(x)-M\rvert<\varepsilon .$$

Quy tắc tích và thương chứng minh tương tự, dùng thêm hằng đẳng thức $fg-LM=f(g-M)+M(f-L)$ và tính chất $f$ bị chặn gần $a$.
</div>

**Bản chất cần chú ý ("Tại sao lại thế?"):** Định lý 1 đòi hỏi *cả hai* giới hạn $\lim f(x)$ và $\lim g(x)$ đều phải tồn tại hữu hạn trước khi tách. Nếu quên điều kiện này, ta dễ mắc sai lầm: chẳng hạn với $f(x) = \frac{1}{x}$ và $g(x) = x$, $\lim_{x\to 0}\big(f(x)g(x)\big) = 1$, nhưng không thể tách thành $(\lim_{x\to 0}\frac{1}{x})(\lim_{x\to 0} x)$ vì $\lim_{x\to 0}\frac{1}{x}$ không tồn tại hữu hạn!

Hệ quả trực tiếp: với đa thức $p$, $\lim_{x\to a}p(x)=p(a)$; với hàm hữu tỉ $\tfrac{p}{q}$ và $q(a)\ne0$, giới hạn bằng $\tfrac{p(a)}{q(a)}$. Tức là ta có thể thay số trực tiếp; chỉ khi thay số ra dạng $\tfrac{0}{0}$ mới cần biến đổi đại số trước.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\lim_{x\to2}\dfrac{x^3-8}{x^2-4}$.

Thay $x=2$ được dạng $\tfrac{0}{0}$. Phân tích nhân tử: $x^3-8=(x-2)(x^2+2x+4)$, $x^2-4=(x-2)(x+2)$. Với $x\ne2$:

$$\frac{x^3-8}{x^2-4}=\frac{x^2+2x+4}{x+2}\ \xrightarrow{x\to2}\ \frac{12}{4}=3 .$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý kẹp).** Giả sử $g(x)\le f(x)\le h(x)$ với mọi $x\ne a$ gần $a$, và $\lim_{x\to a}g(x)=\lim_{x\to a}h(x)=L$. Khi đó $\lim_{x\to a}f(x)=L$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho $\varepsilon>0$. Chọn $\delta>0$ đủ nhỏ để với $0<\lvert x-a\rvert<\delta$ đồng thời có bất đẳng thức kẹp, $L-\varepsilon<g(x)$ và $h(x)<L+\varepsilon$. Khi đó $L-\varepsilon<g(x)\le f(x)\le h(x)<L+\varepsilon$, tức $\lvert f(x)-L\rvert<\varepsilon$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $\lim_{x\to0}x^2\sin\dfrac{1}{x}$.

Không dùng được quy tắc tích, vì $\sin\tfrac{1}{x}$ dao động và không có giới hạn khi $x \to 0$. Nhưng $-1\le\sin\tfrac{1}{x}\le1$, nên $-x^2\le x^2\sin\tfrac{1}{x}\le x^2$. Hai hàm chặn đều tiến tới $0$, nên giới hạn bằng $0$. Quy luật chung: **hàm bị chặn nhân với hàm tiến tới $0$ thì luôn tiến tới $0$**.
</div>

## 4. Giới hạn một phía, giới hạn ở vô cực và tiệm cận

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn phải, giới hạn trái).** $\lim_{x\to a^+}f(x)=L$ nếu với mọi $\varepsilon>0$ có $\delta>0$ để $a<x<a+\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$. Giới hạn trái $\lim_{x\to a^-}f(x)=L$ định nghĩa tương tự với $a-\delta<x<a$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** $\lim_{x\to a}f(x)=L$ khi và chỉ khi cả hai giới hạn một phía tồn tại và cùng bằng $L$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho $f(x)=x^2$ khi $x<1$ và $f(x)=3-2x$ khi $x\ge1$. Ta có $\lim_{x\to1^-}f(x)=1$ và $\lim_{x\to1^+}f(x)=1$, nên $\lim_{x\to1}f(x)=1$. Nếu đổi nhánh phải thành $3-x$ thì giới hạn phải bằng $2$, khác giới hạn trái, nên không có giới hạn tại $1$.
</div>

### Giới hạn ở vô cực và các đường tiệm cận

$\lim_{x\to+\infty}f(x)=L$ nghĩa là: với mọi $\varepsilon>0$ có $N$ để $x>N\Rightarrow\lvert f(x)-L\rvert<\varepsilon$. Khi đó đường $y=L$ là **tiệm cận ngang** (tương tự khi $x\to -\infty$). Nếu $f(x)\to\pm\infty$ khi $x\to a^+$ hoặc $x\to a^-$ thì đường $x=a$ là **tiệm cận đứng**.

Kỹ thuật với hàm hữu tỉ: chia tử và mẫu cho lũy thừa cao nhất của mẫu, dùng $\tfrac{1}{x^k}\to0$.

**Lưu ý quan trọng khi $x \to -\infty$:** Vì $\sqrt{x^2} = \lvert x\rvert$, nên khi $x > 0$ ta có $\sqrt{x^2} = x$, còn khi $x < 0$ ($x \to -\infty$) ta có $\sqrt{x^2} = -x$! Đây là nguồn sai dấu phổ biến nhất khi tìm tiệm cận ngang có chứa căn thức.

<div class="textbook-example" markdown="1">
**Ví dụ 4.**

- $\lim_{x\to\infty}\dfrac{3x^2-x}{2x^2+5}=\lim_{x\to\infty}\dfrac{3-1/x}{2+5/x^2}=\dfrac{3}{2}$.
- $f(x)=\dfrac{2x+1}{x-1}$ có tiệm cận ngang $y=2$ (vì $\tfrac{2+1/x}{1-1/x}\to2$) và tiệm cận đứng $x=1$: khi $x\to1^+$ tử $\to3$, mẫu $\to0^+$, nên $f\to+\infty$; khi $x\to1^-$, $f\to-\infty$.
- $\lim_{x\to+\infty}\left(\sqrt{x^2+x}-x\right)$ có dạng $\infty-\infty$. Nhân liên hợp:

$$\sqrt{x^2+x}-x=\frac{x}{\sqrt{x^2+x}+x}=\frac{1}{\sqrt{1+1/x}+1}\to\frac{1}{2} .$$

</div>

## 5. Khám phá quy luật qua bảng số liệu

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Cuộc đua giữa các bậc lũy thừa khi $x \to \infty$).** So sánh giá trị của ba hàm hữu tỉ sau khi $x$ tăng lớn dần:

| $x$ | $A(x) = \dfrac{3x^2 - x}{2x^2 + 5}$ | $B(x) = \dfrac{x^3 - x}{2x^2 + 5}$ | $C(x) = \dfrac{5x + 1}{2x^2 + 5}$ |
|---|---|---|---|
| $10$ | $1{,}4146$ | $4{,}8293$ | $0{,}2488$ |
| $100$ | $1{,}4986$ | $49{,}9825$ | $0{,}0250$ |
| $1000$ | $1{,}4999$ | $499{,}9983$ | $0{,}0025$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Quy luật về bậc tử và bậc mẫu quyết định giới hạn của $\dfrac{P(x)}{Q(x)}$ khi $x \to \infty$ như thế nào?
2. Nếu xét $D(x) = \dfrac{3x^2 - x}{2x^2 + 5}$ ở $x \to -\infty$, giới hạn có thay đổi không? Còn với $\dfrac{\sqrt{9x^4 + 1}}{2x^2 + 5}$ và $\dfrac{\sqrt{9x^2 + 1}}{2x + 5}$ khi $x \to -\infty$ thì sao?
3. Có thể khẳng định đồ thị hàm số *không bao giờ* cắt đường tiệm cận ngang của nó không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Nếu $\deg P < \deg Q$ (như $C(x)$): giới hạn bằng $0$. Nếu $\deg P = \deg Q$ (như $A(x)$): giới hạn bằng tỉ số hai hệ số bậc cao nhất ($3/2$). Nếu $\deg P > \deg Q$ (như $B(x)$): hàm tiến ra $\pm\infty$.
2. Với hàm hữu tỉ $A(x)$, cả $x \to +\infty$ và $x \to -\infty$ đều cho $3/2$. Với $\dfrac{\sqrt{9x^4+1}}{2x^2+5}$, chia cho $x^2 > 0$ vẫn cho $3/2$. Nhưng với $\dfrac{\sqrt{9x^2+1}}{2x+5}$ khi $x \to -\infty$: tử số có $\sqrt{x^2} = -x > 0$, nên chia cả tử và mẫu cho $x < 0$ cho $\dfrac{-\sqrt{9+1/x^2}}{2+5/x} \to -\dfrac{3}{2}$!
3. **Không!** Tiệm cận ngang chỉ mô tả hành vi khi $x \to \pm\infty$; ở vùng hữu hạn, đồ thị hoàn toàn có thể cắt tiệm cận ngang (thậm chí vô số lần, như $y = \dfrac{\sin x}{x}$ cắt trục hoành $y = 0$ tại mọi $x = k\pi$).

</details>
</div>

## 6. Ứng dụng

### Nhóm A – Vật lý: Vận tốc giới hạn
Quay lại bài toán nhảy dù ở mục 1: vì $e^{-kt/m}\to0$ khi $t\to\infty$, áp dụng quy tắc hiệu và hằng số ta có

$$\lim_{t\to\infty}v(t)=\frac{mg}{k}\left(1 - 0\right)=\frac{70\cdot9{,}8}{14}=49\text{ m/s}$$

(khoảng $176\text{ km/h}$). Đường $v=49$ là **tiệm cận ngang** của đồ thị vận tốc: lực cản không khí cân bằng dần với trọng lực nên vận tốc bão hoà chứ không tăng mãi.

### Nhóm B – Kinh tế: Chi phí trung bình dài hạn
Một xưởng sản xuất có chi phí cố định $5000$ (nghìn đồng) và chi phí biến đổi $20$ nghìn đồng mỗi sản phẩm. Chi phí trung bình trên mỗi sản phẩm khi sản xuất $q$ đơn vị là:

$$\bar C(q)=\frac{5000+20q}{q}=20+\frac{5000}{q}.$$

Khi quy mô sản xuất tăng lớn ($q\to\infty$), $\dfrac{5000}{q} \to 0$ nên $\bar C(q)\to20$: sản xuất càng nhiều, chi phí cố định phân bổ cho mỗi sản phẩm càng nhỏ, nhưng chi phí trung bình không bao giờ thấp hơn mức tiệm cận ngang $20$ (chi phí biến đổi).

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá & Mở rộng.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\lim_{x\to-1}\dfrac{x^2+3x+2}{x+1}$.
2. Tính $\lim_{x\to\infty}\dfrac{5x^3-2}{x^3+4x}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\dfrac{(x+1)(x+2)}{x+1}=x+2\to1$.
2. $5$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\lim_{x\to0}\dfrac{\sqrt{1+x}-\sqrt{1-x}}{x}$.
4. Tìm các tiệm cận của $f(x)=\dfrac{x^2}{x^2-4}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Nhân liên hợp: $\dfrac{2x}{x(\sqrt{1+x}+\sqrt{1-x})}\to\dfrac{2}{2}=1$.
4. Tiệm cận ngang $y=1$; tiệm cận đứng $x=2$ và $x=-2$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính $\lim_{x\to\infty}\dfrac{\sin x}{x}$ và giải thích vì sao không mâu thuẫn với $\lim_{x\to0}\dfrac{\sin x}{x}=1$.
6. Chứng minh quy tắc tích trong Định lý 1. Gợi ý: chứng minh trước rằng $f$ bị chặn gần $a$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\left\lvert\tfrac{\sin x}{x}\right\rvert\le\tfrac{1}{x}\to0$ (khi $x>0$), nên giới hạn bằng $0$. Hai giới hạn ở hai nơi khác nhau ($x\to\infty$ và $x\to0$).
6. Với $\varepsilon=1$, gần $a$ có $\lvert f(x)\rvert<\lvert L\rvert+1$. Rồi $\lvert fg-LM\rvert\le\lvert f\rvert\,\lvert g-M\rvert+\lvert M\rvert\,\lvert f-L\rvert$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một bạn tính $\lim_{x\to -\infty}\left(\sqrt{x^2 + x} + x\right)$ bằng cách chia ngay cho $x$ ở dạng $\sqrt{1 + 1/x} + 1 \to 2$. Sai lầm nằm ở đâu và kết quả đúng là bao nhiêu?
8. *(Phản biện quy tắc)* Cho $f(x) = \dfrac{1}{x}$ và $g(x) = -\dfrac{1}{x} + 5$. Ta có $\lim_{x\to 0}\big(f(x) + g(x)\big) = 5$, nhưng tại sao không thể viết $\lim_{x\to 0}(f+g) = \lim_{x\to 0}f + \lim_{x\to 0}g$?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Khi $x \to -\infty$, ta có $x < 0$ nên $\sqrt{x^2 + x} = -x\sqrt{1 + 1/x}$ (chứ không phải $+x\sqrt{1+1/x}$), và bản thân biểu thức ban đầu có dạng $(+\infty) + (-\infty)$! Phải nhân liên hợp: $\dfrac{x}{\sqrt{x^2 + x} - x} = \dfrac{x}{-x\sqrt{1 + 1/x} - x} = \dfrac{1}{-\sqrt{1+1/x} - 1} \to -\dfrac{1}{2}$.
8. Vì $\lim_{x\to 0} f(x)$ và $\lim_{x\to 0} g(x)$ đều không tồn tại hữu hạn, nên giả thiết của Định lý 1 không được thoả mãn.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Khám phá tiệm cận xiên)* Khi bậc tử lớn hơn bậc mẫu đúng $1$ bậc, ví dụ $f(x) = \dfrac{x^2 + 3x + 5}{x + 1}$, đồ thị không có tiệm cận ngang nhưng tiến sát một đường thẳng $y = ax + b$ khi $x \to \pm\infty$ (gọi là **tiệm cận xiên**). Hãy thực hiện phép chia đa thức để tìm đường thẳng $y = ax + b$ đó và chứng minh $\lim_{x\to\infty}\big(f(x) - (ax+b)\big) = 0$.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Chia đa thức: $f(x) = x + 2 + \dfrac{3}{x + 1}$. Vì $\lim_{x\to\pm\infty}\dfrac{3}{x+1} = 0$, đồ thị tiến sát đường thẳng $y = x + 2$ — đó là tiệm cận xiên.
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tính $\lim_{x\to +\infty}\left(\sqrt{x^2 + 3x} - x\right)$.
8. Tính $\lim_{x\to -\infty}\dfrac{2x + \sqrt{x^2 + 1}}{3x - 1}$.
9. Tính $\lim_{x\to 1}\left(\dfrac{1}{x - 1} - \dfrac{3}{x^3 - 1}\right)$.
10. Dùng định lý kẹp tính $\lim_{x\to +\infty}\dfrac{x + \cos x}{x - \sin x}$.
11. Tính hai giới hạn một phía $\lim_{x\to 2^+} e^{1/(x - 2)}$ và $\lim_{x\to 2^-} e^{1/(x - 2)}$.
12. Tìm tất cả các tiệm cận đứng và tiệm cận ngang của $f(x) = \dfrac{\sqrt{4x^2 + 1}}{x - 1}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Nhân liên hợp: $\dfrac{3x}{\sqrt{x^2 + 3x} + x} = \dfrac{3}{\sqrt{1 + 3/x} + 1} \to \dfrac{3}{2}$.
8. Với $x < 0$, $\sqrt{x^2 + 1} = -x\sqrt{1 + 1/x^2}$. Chia tử và mẫu cho $x$: $\dfrac{2 - \sqrt{1 + 1/x^2}}{3 - 1/x} \to \dfrac{2 - 1}{3} = \dfrac{1}{3}$.
9. Quy đồng: $\dfrac{x^2 + x - 2}{x^3 - 1} = \dfrac{(x - 1)(x + 2)}{(x - 1)(x^2 + x + 1)} \to \dfrac{3}{3} = 1$.
10. Với $x > 1$, $\dfrac{x - 1}{x + 1} \le \dfrac{x + \cos x}{x - \sin x} \le \dfrac{x + 1}{x - 1}$. Hai biên đều tiến tới $1$, nên giới hạn bằng $1$.
11. Khi $x \to 2^+$, $\tfrac{1}{x-2} \to +\infty \implies e^{1/(x-2)} \to +\infty$. Khi $x \to 2^-$, $\tfrac{1}{x-2} \to -\infty \implies e^{1/(x-2)} \to 0$.
12. Tiệm cận đứng $x = 1$. Khi $x \to +\infty$, $f(x) \to 2$; khi $x \to -\infty$, $f(x) \to -2$. Vậy có hai tiệm cận ngang $y = 2$ và $y = -2$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy tắc đại số:** Giới hạn của tổng, tích, thương bằng tổng, tích, thương các giới hạn *với điều kiện* các giới hạn thành phần tồn tại hữu hạn và mẫu khác $0$.
- **Khử dạng vô định:** Dạng $\tfrac{0}{0}$ dùng phân tích nhân tử hoặc nhân liên hợp; dạng $\infty-\infty$ chứa căn thức dùng nhân liên hợp.
- **Định lý kẹp:** Hàm bị chặn nhân với hàm tiến tới $0$ luôn tiến tới $0$.
- **Một phía và vô cực:** Giới hạn tồn tại khi và chỉ khi hai giới hạn một phía bằng nhau. Tiệm cận ngang xét $x \to \pm\infty$ (nhớ $\sqrt{x^2} = -x$ khi $x < 0$); tiệm cận đứng xét điểm làm hàm tiến ra $\pm\infty$.
</div>
