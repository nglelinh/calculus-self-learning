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

- tính giới hạn bằng các quy tắc tổng, tích, thương mà không cần quay lại ε–δ;
- khử dạng $\tfrac00$ bằng phân tích nhân tử hoặc nhân liên hợp;
- dùng định lý kẹp cho hàm bị chặn nhân với vô cùng bé;
- tính giới hạn một phía, giới hạn ở vô cực và tìm tiệm cận đứng, tiệm cận ngang.

</div>

## Vì sao cần bài này

Người nhảy dù rơi với vận tốc $v(t)=\dfrac{mg}{k}\left(1-e^{-kt/m}\right)$ khi có lực cản không khí tỉ lệ với vận tốc. Với $m=70$ kg, $g=9{,}8$ m/s², $k=14$ kg/s, vận tốc tiến tới bao nhiêu khi $t$ lớn? Ta cần $\lim_{t\to\infty}v(t)$. Viết chứng minh ε–δ cho mỗi giới hạn như vậy thì quá dài. Bài này cho các quy tắc để tính nhanh.

## Các quy tắc cơ bản

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Quy tắc tính giới hạn).** Giả sử $\lim_{x\to a}f(x)=L$ và $\lim_{x\to a}g(x)=M$. Khi đó

1. $\lim_{x\to a}\big(f(x)\pm g(x)\big)=L\pm M$;
2. $\lim_{x\to a}c\,f(x)=cL$;
3. $\lim_{x\to a}f(x)g(x)=LM$;
4. $\lim_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac LM$ nếu $M\ne0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (quy tắc tổng).** Cho $\varepsilon>0$. Có $\delta_1$ để $0<\lvert x-a\rvert<\delta_1\Rightarrow\lvert f(x)-L\rvert<\tfrac\varepsilon2$ và $\delta_2$ để $0<\lvert x-a\rvert<\delta_2\Rightarrow\lvert g(x)-M\rvert<\tfrac\varepsilon2$. Với $\delta=\min(\delta_1,\delta_2)$ và $0<\lvert x-a\rvert<\delta$:

$$\lvert(f+g)(x)-(L+M)\rvert\le\lvert f(x)-L\rvert+\lvert g(x)-M\rvert<\varepsilon .$$

Quy tắc tích và thương chứng minh tương tự, dùng thêm $fg-LM=f(g-M)+M(f-L)$ và việc $f$ bị chặn gần $a$.
</div>

Hệ quả: với đa thức $p$, $\lim_{x\to a}p(x)=p(a)$; với hàm hữu tỉ $\tfrac pq$ và $q(a)\ne0$, giới hạn bằng $\tfrac{p(a)}{q(a)}$. Tức là có thể thay số trực tiếp. Chỉ khi thay số ra dạng $\tfrac00$ mới cần biến đổi.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\lim_{x\to2}\dfrac{x^3-8}{x^2-4}$.

Thay $x=2$ được $\tfrac00$. Phân tích: $x^3-8=(x-2)(x^2+2x+4)$, $x^2-4=(x-2)(x+2)$. Với $x\ne2$:

$$\frac{x^3-8}{x^2-4}=\frac{x^2+2x+4}{x+2}\ \xrightarrow{x\to2}\ \frac{12}{4}=3 .$$

</div>

## Định lý kẹp

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý kẹp).** Giả sử $g(x)\le f(x)\le h(x)$ với mọi $x\ne a$ gần $a$, và $\lim_{x\to a}g(x)=\lim_{x\to a}h(x)=L$. Khi đó $\lim_{x\to a}f(x)=L$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho $\varepsilon>0$. Chọn $\delta>0$ đủ nhỏ để với $0<\lvert x-a\rvert<\delta$ đồng thời có bất đẳng thức kẹp, $L-\varepsilon<g(x)$ và $h(x)<L+\varepsilon$. Khi đó $L-\varepsilon<g(x)\le f(x)\le h(x)<L+\varepsilon$, tức $\lvert f(x)-L\rvert<\varepsilon$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $\lim_{x\to0}x^2\sin\dfrac1x$.

Không dùng được quy tắc tích, vì $\sin\tfrac1x$ không có giới hạn. Nhưng $-1\le\sin\tfrac1x\le1$, nên $-x^2\le x^2\sin\tfrac1x\le x^2$. Hai hàm chặn đều tiến tới 0, nên giới hạn bằng 0. Quy luật chung: hàm bị chặn nhân với hàm tiến tới 0 thì tiến tới 0.
</div>

## Giới hạn một phía

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn phải, giới hạn trái).** $\lim_{x\to a^+}f(x)=L$ nếu với mọi $\varepsilon>0$ có $\delta>0$ để $a<x<a+\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$. Giới hạn trái $\lim_{x\to a^-}$ định nghĩa tương tự với $a-\delta<x<a$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** $\lim_{x\to a}f(x)=L$ khi và chỉ khi cả hai giới hạn một phía tồn tại và cùng bằng $L$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho $f(x)=x^2$ khi $x<1$ và $f(x)=3-2x$ khi $x\ge1$. Ta có $\lim_{x\to1^-}f(x)=1$ và $\lim_{x\to1^+}f(x)=1$, nên $\lim_{x\to1}f(x)=1$. Nếu đổi nhánh phải thành $3-x$ thì giới hạn phải bằng 2, khác giới hạn trái, nên không có giới hạn tại 1.
</div>

## Giới hạn ở vô cực và tiệm cận

$\lim_{x\to\infty}f(x)=L$ nghĩa là: với mọi $\varepsilon>0$ có $N$ để $x>N\Rightarrow\lvert f(x)-L\rvert<\varepsilon$. Khi đó đường $y=L$ là *tiệm cận ngang*. Nếu $f(x)\to\pm\infty$ khi $x\to a^+$ hoặc $x\to a^-$ thì đường $x=a$ là *tiệm cận đứng*.

Kỹ thuật với hàm hữu tỉ: chia tử và mẫu cho lũy thừa cao nhất của mẫu, dùng $\tfrac1{x^k}\to0$.

<div class="textbook-example" markdown="1">
**Ví dụ 4.**

- $\lim_{x\to\infty}\dfrac{3x^2-x}{2x^2+5}=\lim_{x\to\infty}\dfrac{3-1/x}{2+5/x^2}=\dfrac32$.
- $f(x)=\dfrac{2x+1}{x-1}$ có tiệm cận ngang $y=2$ (vì $\tfrac{2+1/x}{1-1/x}\to2$) và tiệm cận đứng $x=1$: khi $x\to1^+$ tử $\to3$, mẫu $\to0^+$, nên $f\to+\infty$; khi $x\to1^-$, $f\to-\infty$.
- $\lim_{x\to\infty}\left(\sqrt{x^2+x}-x\right)$ có dạng $\infty-\infty$. Nhân liên hợp:

$$\sqrt{x^2+x}-x=\frac{x}{\sqrt{x^2+x}+x}=\frac{1}{\sqrt{1+1/x}+1}\to\frac12 .$$

</div>

## Ứng dụng

**Vật lý: vận tốc giới hạn.** Vì $e^{-kt/m}\to0$ khi $t\to\infty$, ta có $\lim_{t\to\infty}v(t)=\dfrac{mg}{k}=\dfrac{70\cdot9{,}8}{14}=49$ m/s (khoảng 176 km/h). Đường $v=49$ là tiệm cận ngang của đồ thị vận tốc.

**Kinh tế: chi phí trung bình dài hạn.** Một xưởng có chi phí cố định 5000 (nghìn đồng) và chi phí biến đổi 20 mỗi sản phẩm. Chi phí trung bình $\bar C(q)=\dfrac{5000+20q}{q}=20+\dfrac{5000}q$. Khi $q\to\infty$, $\bar C\to20$: sản xuất càng nhiều, chi phí cố định chia cho mỗi sản phẩm càng nhỏ, nhưng không bao giờ thấp hơn chi phí biến đổi.

## Bài tập

**Mức cơ bản.**

1. Tính $\lim_{x\to-1}\dfrac{x^2+3x+2}{x+1}$.
2. Tính $\lim_{x\to\infty}\dfrac{5x^3-2}{x^3+4x}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\dfrac{(x+1)(x+2)}{x+1}=x+2\to1$.
2. $5$.

</details>

**Mức vận dụng.**

3. Tính $\lim_{x\to0}\dfrac{\sqrt{1+x}-\sqrt{1-x}}{x}$.
4. Tìm các tiệm cận của $f(x)=\dfrac{x^2}{x^2-4}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Nhân liên hợp: $\dfrac{2x}{x(\sqrt{1+x}+\sqrt{1-x})}\to\dfrac22=1$.
4. Tiệm cận ngang $y=1$; tiệm cận đứng $x=2$ và $x=-2$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Tính $\lim_{x\to\infty}\dfrac{\sin x}{x}$ và giải thích vì sao không mâu thuẫn với $\lim_{x\to0}\dfrac{\sin x}x=1$.
6. Chứng minh quy tắc tích trong Định lý 1. Gợi ý: chứng minh trước rằng $f$ bị chặn gần $a$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\left\lvert\tfrac{\sin x}x\right\rvert\le\tfrac1x\to0$, nên giới hạn bằng 0. Hai giới hạn ở hai nơi khác nhau ($x\to\infty$ và $x\to0$).
6. Với $\varepsilon=1$, gần $a$ có $\lvert f(x)\rvert<\lvert L\rvert+1$. Rồi $\lvert fg-LM\rvert\le\lvert f\rvert\,\lvert g-M\rvert+\lvert M\rvert\,\lvert f-L\rvert$.
{: start="5"}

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
- Giới hạn của tổng, tích, thương bằng tổng, tích, thương các giới hạn (mẫu khác 0). Với đa thức và hàm hữu tỉ, thay số trực tiếp nếu không ra $\tfrac00$.
- Dạng $\tfrac00$: phân tích nhân tử hoặc nhân liên hợp. Dạng $\infty-\infty$ với căn: nhân liên hợp.
- Định lý kẹp: hàm bị chặn nhân với hàm tiến tới 0 thì tiến tới 0.
- Giới hạn tồn tại khi và chỉ khi hai giới hạn một phía bằng nhau. Tiệm cận ngang: giới hạn ở vô cực; tiệm cận đứng: hàm tiến ra $\pm\infty$.
</div>
