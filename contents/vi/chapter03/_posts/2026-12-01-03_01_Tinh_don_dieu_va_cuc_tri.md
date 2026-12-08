---
layout: post
title: "Tính đơn điệu và cực trị"
chapter: '03'
order: 1
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Tìm khoảng tăng giảm bằng dấu của f', điểm tới hạn, dấu hiệu cực trị bậc nhất và bậc hai, giá trị lớn nhất và nhỏ nhất trên một đoạn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tìm khoảng tăng, khoảng giảm của hàm bằng dấu của $f\'$;
- tìm các điểm tới hạn và xác định cực đại, cực tiểu bằng dấu hiệu bậc nhất hoặc bậc hai;
- tìm giá trị lớn nhất, nhỏ nhất của hàm liên tục trên một đoạn;
- áp dụng cho nồng độ thuốc trong máu và lợi nhuận.

</div>

## Vì sao cần bài này

Sau khi uống một liều thuốc, nồng độ trong máu theo thời gian (giờ) được mô hình hoá bởi $C(t)=5te^{-0{,}5t}$ (mg/L). Nồng độ tăng rồi giảm. Bác sĩ cần biết lúc nào nồng độ cao nhất và cao nhất là bao nhiêu, để không vượt ngưỡng độc. Câu hỏi này được trả lời bằng dấu của đạo hàm.

## Đơn điệu

Hệ quả 1 bài 02_05 đã cho: trên một khoảng, $f\'>0$ thì $f$ tăng ngặt, $f\'<0$ thì $f$ giảm ngặt. Vậy muốn biết hàm tăng hay giảm ở đâu, chỉ cần xét dấu $f\'$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cực trị, điểm tới hạn).** $f$ đạt *cực đại địa phương* tại $c$ nếu $f(c)\ge f(x)$ với mọi $x$ gần $c$; *cực tiểu địa phương* nếu $f(c)\le f(x)$. Điểm trong $c$ của miền xác định là *điểm tới hạn* nếu $f\'(c)=0$ hoặc $f\'(c)$ không tồn tại.
</div>

Theo định lý Fermat (bài 02_05), cực trị địa phương tại điểm trong chỉ có thể xảy ra ở điểm tới hạn. Chiều ngược lại sai: $f(x)=x^3$ có $f\'(0)=0$ nhưng tăng trên cả $\mathbb{R}$, không có cực trị.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Dấu hiệu bậc nhất).** Cho $f$ liên tục tại điểm tới hạn $c$ và khả vi ở gần $c$ (có thể trừ $c$).

- Nếu $f\'$ đổi dấu từ $+$ sang $-$ khi qua $c$ thì $f$ đạt cực đại địa phương tại $c$.
- Nếu $f\'$ đổi dấu từ $-$ sang $+$ thì $f$ đạt cực tiểu địa phương.
- Nếu $f\'$ không đổi dấu thì $c$ không phải cực trị.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (trường hợp đầu).** Có $\delta>0$ để $f\'>0$ trên $(c-\delta,c)$ và $f\'<0$ trên $(c,c+\delta)$. Với $x\in(c-\delta,c)$, Lagrange cho $f(c)-f(x)=f\'(\xi)(c-x)>0$. Với $x\in(c,c+\delta)$, $f(x)-f(c)=f\'(\xi)(x-c)<0$. Vậy $f(x)<f(c)$ với mọi $x\ne c$ gần $c$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dấu hiệu bậc hai).** Nếu $f\'(c)=0$ và $f\'\'(c)$ tồn tại thì: $f\'\'(c)<0$ suy ra cực đại địa phương; $f\'\'(c)>0$ suy ra cực tiểu địa phương. Nếu $f\'\'(c)=0$ thì chưa kết luận được.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $f\'\'(c)<0$. Vì $f\'\'(c)=\lim_{h\to0}\dfrac{f\'(c+h)-f\'(c)}h=\lim_{h\to0}\dfrac{f\'(c+h)}h<0$, theo tính giữ dấu của giới hạn, $\dfrac{f\'(c+h)}h<0$ với $h$ nhỏ khác 0. Vậy $f\'(c+h)<0$ khi $h>0$ và $>0$ khi $h<0$: $f\'$ đổi dấu từ $+$ sang $-$. Áp dụng Định lý 1.
</div>

Các hàm $x^4$, $-x^4$, $x^3$ đều có $f\'(0)=f\'\'(0)=0$ nhưng lần lượt là cực tiểu, cực đại, không cực trị. Vì vậy khi $f\'\'(c)=0$ phải quay về dấu hiệu bậc nhất.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Xét $f(x)=x^3-3x^2-9x+5$.

$f\'(x)=3x^2-6x-9=3(x+1)(x-3)$. Bảng dấu:

| $x$ | $(-\infty,-1)$ | $-1$ | $(-1,3)$ | $3$ | $(3,\infty)$ |
|---|---|---|---|---|---|
| $f\'$ | $+$ | $0$ | $-$ | $0$ | $+$ |
| $f$ | tăng | cực đại $10$ | giảm | cực tiểu $-22$ | tăng |

Kiểm tra bằng dấu hiệu bậc hai: $f\'\'(x)=6x-6$, $f\'\'(-1)=-12<0$ (cực đại), $f\'\'(3)=12>0$ (cực tiểu).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $f(x)=\lvert x^2-1\rvert$ có điểm tới hạn tại $x=\pm1$ (không khả vi) và $x=0$ ($f\'(0)=0$). Hàm đạt cực tiểu bằng 0 tại $\pm1$ và cực đại địa phương bằng 1 tại $0$. Điểm không khả vi cũng phải được xét.
</div>

## Giá trị lớn nhất và nhỏ nhất trên một đoạn

Theo định lý Weierstrass, hàm liên tục trên $[a,b]$ có max và min. Chúng nằm ở điểm tới hạn trong $(a,b)$ hoặc ở hai đầu mút. Cách làm: tính $f$ tại tất cả các điểm đó rồi so sánh.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Max, min của $f(x)=x^3-3x^2-9x+5$ trên $[-2,4]$.

Điểm tới hạn trong đoạn: $-1$, $3$. Giá trị: $f(-2)=3$, $f(-1)=10$, $f(3)=-22$, $f(4)=-15$. Vậy max bằng $10$ tại $x=-1$, min bằng $-22$ tại $x=3$. Trên đoạn $[-2,0]$: so sánh $f(-2)=3$, $f(-1)=10$, $f(0)=5$, nên min bằng $3$ tại đầu mút $x=-2$. Đầu mút có thể là nơi đạt cực trị toàn cục.
</div>

## Video ngắn

{% include reel.html src="monotone-extrema-probe.mp4" caption="Tiếp tuyến tô màu theo dấu độ dốc: f′ > 0 hàm tăng, f′ < 0 hàm giảm; điểm tới hạn, kiểm tra đổi dấu, x³ và |x|, đoạn đóng [−2, 3] và quả bóng ném lên (video không lời, 3 phút 4 giây)." %}

## Ứng dụng

**Y học: nồng độ thuốc cực đại.** $C\'(t)=5e^{-0{,}5t}(1-0{,}5t)$, bằng 0 tại $t=2$; $C\'>0$ khi $t<2$ và $<0$ khi $t>2$. Nồng độ cao nhất sau 2 giờ, bằng $C(2)=10e^{-1}\approx3{,}68$ mg/L.

**Kinh tế: lợi nhuận tối đa.** Lợi nhuận $P(q)=-0{,}5q^2+80q-500$ (triệu đồng, $q$ nghìn sản phẩm) có $P\'(q)=-q+80$, đổi dấu từ $+$ sang $-$ tại $q=80$. Lợi nhuận lớn nhất $P(80)=2700$. Tại điểm này doanh thu biên bằng chi phí biên, đó là quy tắc "MR = MC" của kinh tế học.

## Bài tập

**Mức cơ bản.**

1. Tìm khoảng đơn điệu và cực trị của $f(x)=x^4-2x^2$.
2. Tìm max, min của $f(x)=x^2-4x+1$ trên $[0,5]$.

<details markdown="1">
<summary>Đáp án</summary>

1. $f\'=4x(x-1)(x+1)$. Giảm trên $(-\infty,-1)$ và $(0,1)$, tăng trên $(-1,0)$ và $(1,\infty)$. Cực tiểu $-1$ tại $\pm1$, cực đại $0$ tại $0$.
2. $f(0)=1$, $f(2)=-3$, $f(5)=6$. Max $6$, min $-3$.

</details>

**Mức vận dụng.**

3. Tìm cực trị của $f(x)=x^{2/3}(x-5)$.
4. Tìm cực trị của $f(x)=x\ln x$ trên $(0,\infty)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $f\'=\dfrac{5(x-2)}{3x^{1/3}}$. Điểm tới hạn $0$ (không khả vi) và $2$. Cực đại $0$ tại $x=0$; cực tiểu $f(2)=-3\cdot2^{2/3}\approx-4{,}76$.
4. $f\'=\ln x+1=0$ tại $x=\tfrac1e$; cực tiểu $-\tfrac1e$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh $e^x>1+x+\dfrac{x^2}2$ với mọi $x>0$ bằng cách xét đơn điệu.
6. Tìm $a$ để $f(x)=x^3+ax^2+3x$ tăng trên toàn $\mathbb{R}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $g(x)=e^x-1-x-\tfrac{x^2}2$ có $g(0)=0$, $g\'(x)=e^x-1-x>0$ khi $x>0$ (bài 02_05).
6. Cần $f\'=3x^2+2ax+3\ge0$ với mọi $x$: $\Delta\'=a^2-9\le0$, tức $\lvert a\rvert\le3$.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm khoảng đơn điệu và cực trị của hàm số $f(x) = \dfrac{x}{x^2 + 1}$.
8. Tìm giá trị lớn nhất và nhỏ nhất của $f(x) = x - 2\sin x$ trên $[0, \pi]$.
9. Tìm cực trị của hàm số $f(x) = x^2 e^{-x}$.
10. Tìm tất cả giá trị $m$ để hàm số $f(x) = \dfrac{x^2 + mx + 1}{x + 1}$ có cả cực đại và cực tiểu.
11. Chứng minh bất đẳng thức $x - \dfrac{x^3}{6} < \sin x < x$ với mọi $x > 0$.
12. So sánh $e^\pi$ và $\pi^e$ bằng cách khảo sát tính đơn điệu của $f(x) = \dfrac{\ln x}{x}$ trên $(0, +\infty)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $f\'(x) = \dfrac{1 - x^2}{(x^2 + 1)^2}$: giảm trên $(-\infty, -1)$ và $(1, +\infty)$, tăng trên $(-1, 1)$. Cực tiểu $-\tfrac{1}{2}$ tại $x = -1$; cực đại $\tfrac{1}{2}$ tại $x = 1$.
8. $f\'(x) = 1 - 2\cos x = 0 \implies x = \tfrac{\pi}{3}$. So sánh $f(0) = 0$, $f(\tfrac{\pi}{3}) = \tfrac{\pi}{3} - \sqrt{3}$, $f(\pi) = \pi$: $\min = \tfrac{\pi}{3} - \sqrt{3}$, $\max = \pi$.
9. $f\'(x) = x(2 - x)e^{-x}$: cực tiểu $0$ tại $x = 0$, cực đại $4e^{-2}$ tại $x = 2$.
10. $f\'(x) = \dfrac{x^2 + 2x + m - 1}{(x + 1)^2}$ ($x \ne -1$). Tử số cần hai nghiệm phân biệt khác $-1$, tức $\Delta\' = 2 - m > 0 \iff m < 2$ (khi đó giá trị tại $x = -1$ là $m - 2 \ne 0$ tự động thoả).
11. Xét $g_1(x) = x - \sin x$ ($g_1\' = 1 - \cos x \ge 0$) suy ra $\sin x < x$. Xét $g_2(x) = \sin x - x + \tfrac{x^3}{6}$ có $g_2\'\'(x) = x - \sin x > 0$, nên $g_2\'(x) > g_2\'(0) = 0$, suy ra $g_2(x) > 0$.
12. $f\'(x) = \dfrac{1 - \ln x}{x^2}$ đổi dấu từ dương sang âm tại $x = e$, nên $f(x)$ đạt cực đại toàn cục duy nhất tại $e$. Vì $\pi \ne e$, $\tfrac{\ln\pi}{\pi} < \tfrac{\ln e}{e} \implies \pi^e < e^\pi$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Chứng minh bất đẳng thức bằng đạo hàm

Một ứng dụng kinh điển trong Demidovich (Chương 3, §1, bài 857–860) là chứng minh $f(x) > g(x)$ trên $(a, b)$ bằng cách xét hiệu $h(x) = f(x) - g(x)$, chỉ ra $h(a) \ge 0$ và $h'(x) > 0$.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich (bài 857–858).** Chứng minh $x - \dfrac{x^3}{6} < \sin x < x$ với mọi $x > 0$.

- Xét $h_1(x) = x - \sin x$: $h_1(0) = 0$ và $h_1'(x) = 1 - \cos x \ge 0$ (chỉ bằng $0$ tại các điểm rời rạc), nên $h_1(x) > 0$ với $x > 0$, tức $\sin x < x$.
- Xét $h_2(x) = \sin x - x + \dfrac{x^3}{6}$: $h_2(0) = 0$, $h_2'(x) = \cos x - 1 + \dfrac{x^2}{2}$. Do $h_2'(0) = 0$ và $h_2''(x) = x - \sin x > 0$ (vừa chứng minh), suy ra $h_2'(x) > 0$ và $h_2(x) > 0$ với mọi $x > 0$.
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dấu $f\'$ cho khoảng tăng, giảm. Cực trị địa phương tại điểm trong chỉ ở điểm tới hạn ($f\'=0$ hoặc không tồn tại).
- Dấu hiệu bậc nhất: $f\'$ đổi dấu $+\to-$ là cực đại, $-\to+$ là cực tiểu. Bậc hai: $f\'\'(c)<0$ cực đại, $>0$ cực tiểu, $=0$ chưa kết luận.
- Max, min trên đoạn: so sánh giá trị tại điểm tới hạn và hai đầu mút.
</div>
