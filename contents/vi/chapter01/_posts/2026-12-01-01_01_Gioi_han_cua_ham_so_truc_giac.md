---
layout: post
title: "Giới hạn của hàm số: trực giác"
chapter: '01'
order: 1
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Ước lượng giới hạn bằng bảng số và đồ thị; giới hạn mô tả giá trị hàm gần a, không phải giá trị tại a."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- ước lượng $\lim_{x\to a}f(x)$ bằng bảng giá trị lấy từ hai phía của $a$;
- giải thích vì sao giới hạn tại $a$ không phụ thuộc giá trị $f(a)$, thậm chí khi $f(a)$ không xác định;
- nhận ra ba tình huống giới hạn không tồn tại: hai phía khác nhau, tiến ra vô cực, dao động;
- biết khi nào bảng số đánh lừa người tính.

</div>

## Vì sao cần bài này

Một viên bi rơi tự do đi được quãng đường $s(t)=4{,}9t^2$ mét sau $t$ giây. Vận tốc trung bình từ $t=2$ đến $t=2+h$ là

$$
\frac{s(2+h)-s(2)}{h}=\frac{4{,}9(4+4h+h^2)-19{,}6}{h}=19{,}6+4{,}9h .
$$

| $h$ | 0,1 | 0,01 | 0,001 |
|---|---|---|---|
| vận tốc trung bình (m/s) | 20,09 | 19,649 | 19,6049 |

Không thể đặt $h=0$ vì phép chia cho 0 vô nghĩa. Nhưng khi $h$ càng nhỏ, kết quả càng gần 19,6. Ta nói vận tốc *tức thời* tại $t=2$ là $19{,}6$ m/s, và viết $\lim_{h\to0}(19{,}6+4{,}9h)=19{,}6$. Toàn bộ đạo hàm ở chương 2 dựa trên ý này.

## Giới hạn: ý tưởng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn, dạng trực giác).** Cho $f$ xác định ở gần $a$ (có thể trừ chính điểm $a$). Ta viết

$$\lim_{x\to a}f(x)=L$$

nếu $f(x)$ gần $L$ tuỳ ý khi $x$ đủ gần $a$ và $x\ne a$.
</div>

"Gần tuỳ ý" và "đủ gần" sẽ được làm chính xác bằng ε và δ ở bài sau. Hai điểm cần nhớ ngay:

- chỉ xét $x\ne a$, nên giá trị $f(a)$ (nếu có) không ảnh hưởng đến giới hạn;
- $x$ được tiến tới $a$ từ cả hai phía.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Ước lượng $\lim_{x\to1}\dfrac{x^2-1}{x-1}$.

Hàm không xác định tại $x=1$. Bảng số:

| $x$ | 0,9 | 0,99 | 0,999 | 1,001 | 1,01 | 1,1 |
|---|---|---|---|---|---|---|
| $f(x)$ | 1,9 | 1,99 | 1,999 | 2,001 | 2,01 | 2,1 |

Giới hạn bằng 2. Lý do: với $x\ne1$, $\dfrac{x^2-1}{x-1}=\dfrac{(x-1)(x+1)}{x-1}=x+1$. Đồ thị là đường thẳng $y=x+1$ bị khoét một lỗ tại $(1,2)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Giới hạn chỉ phụ thuộc giá trị ở gần a).** Nếu $f(x)=g(x)$ với mọi $x\ne a$ trong một khoảng chứa $a$, và $\lim_{x\to a}g(x)=L$, thì $\lim_{x\to a}f(x)=L$.
</div>

Định lý này hiển nhiên theo Định nghĩa 1, vì định nghĩa chỉ nhìn các $x\ne a$. Bài 01_02 sẽ chứng minh nó bằng ε–δ. Đây là cơ sở của bước "rút gọn rồi thay số" ở Ví dụ 1.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Ước lượng $\lim_{x\to0}\dfrac{\sin x}{x}$ ($x$ tính bằng radian).

| $x$ | 0,1 | 0,01 | 0,001 |
|---|---|---|---|
| $\dfrac{\sin x}{x}$ | 0,998334 | 0,999983 | 0,9999998 |

Hàm chẵn nên phía âm cho cùng giá trị. Giới hạn có vẻ là 1. Bảng số không phải chứng minh; bài 01_04 chứng minh điều này bằng định lý kẹp.
</div>

## Khi nào giới hạn không tồn tại

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Ba hàm sau không có giới hạn tại $0$.

1. $f(x)=\dfrac{\lvert x\rvert}{x}$: bằng $1$ khi $x>0$, bằng $-1$ khi $x<0$. Hai phía tiến tới hai số khác nhau.
2. $f(x)=\dfrac1{x^2}$: khi $x\to0$, $f(x)$ lớn vô hạn ($x=0{,}01$ cho $10\,000$). Ta viết $\lim_{x\to0}\tfrac1{x^2}=+\infty$, nhưng đó là cách nói "tăng không bị chặn", không phải một giới hạn hữu hạn.
3. $f(x)=\sin\dfrac{\pi}{x}$: tại $x=\tfrac1n$ hàm bằng $\sin(n\pi)=0$; tại $x=\tfrac2{4n+1}$ hàm bằng $\sin\left(\tfrac{(4n+1)\pi}2\right)=1$. Cả hai dãy điểm đều tiến tới 0, nhưng giá trị hàm cứ dao động giữa 0 và 1.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý: bảng số có thể đánh lừa.** Với $f(x)=\sin\tfrac\pi x$, nếu chỉ thử $x=0{,}1;\ 0{,}01;\ 0{,}001$ thì mọi giá trị đều bằng $0$, và ta sẽ đoán sai rằng giới hạn bằng 0. Bảng số chỉ là gợi ý. Kết luận phải dựa vào biến đổi đại số hoặc định nghĩa.
</div>

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter01/limit-table.html" title="Bảng giá trị tiến tới a" description="Chọn hàm, xem giá trị f(x) khi x tiến tới a từ hai phía." height="640px" %}

## Ứng dụng

**Vật lý: vận tốc tức thời.** Đã làm ở đầu bài: vận tốc tức thời là giới hạn của vận tốc trung bình khi khoảng thời gian co về 0.

**Tính toán khoa học: lỗi triệt tiêu khi trừ hai số gần nhau.** Ta biết (bài 01_04) $\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\tfrac12$. Nhưng với số thực dấu phẩy động 64 bit, tính trực tiếp tại $x=10^{-8}$ cho kết quả $0$: máy làm tròn $\cos(10^{-8})$ thành đúng $1$, nên tử số bằng 0. Viết lại $1-\cos x=2\sin^2\tfrac x2$ thì máy cho $0{,}5$. Bảng số trên máy tính chỉ đáng tin khi công thức không trừ hai số gần bằng nhau.

## Bài tập

**Mức cơ bản.**

1. Lập bảng với $x=\pm0{,}1;\ \pm0{,}01;\ \pm0{,}001$ để ước lượng $\lim_{x\to0}\dfrac{\sqrt{x+9}-3}{x}$.
2. Tính $\lim_{x\to3}\dfrac{x^2-9}{x-3}$ bằng cách rút gọn.

<details markdown="1">
<summary>Đáp án</summary>

1. Với $x=0{,}001$ được $0{,}166662$. Giới hạn là $\tfrac16\approx0{,}1667$. Nhân liên hợp: $\dfrac{\sqrt{x+9}-3}{x}=\dfrac{1}{\sqrt{x+9}+3}\to\dfrac16$.
2. $x+3\to6$.

</details>

**Mức vận dụng.**

3. Ước lượng $\lim_{x\to0}\dfrac{2^x-1}{x}$ bằng bảng số, và so sánh với $\ln2$.
4. Cho $f(x)=x^2$ khi $x\ne2$ và $f(2)=10$. Tính $\lim_{x\to2}f(x)$ và $f(2)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $x=0{,}001$ cho $0{,}69339$; giới hạn là $\ln2\approx0{,}69315$.
4. Giới hạn bằng 4, còn $f(2)=10$. Giới hạn không quan tâm giá trị tại điểm.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng tỏ $\lim_{x\to0}\cos\dfrac1x$ không tồn tại bằng cách chọn hai dãy $x_n\to0$ cho hai giá trị khác nhau.
6. Bảng số với $x=10^{-1},\dots,10^{-6}$ cho $\dfrac{1-\cos x}{x^2}$ gần $0{,}5$. Vì sao với $x=10^{-9}$ máy tính lại cho $0$? Đề xuất cách tính ổn định.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $x_n=\tfrac1{2n\pi}$ cho $\cos=1$; $x_n=\tfrac1{(2n+1)\pi}$ cho $\cos=-1$.
6. $\cos(10^{-9})=1-5\cdot10^{-19}$, nhỏ hơn độ chính xác khoảng $10^{-16}$ của số 64 bit, nên bị làm tròn thành 1. Dùng $\dfrac{2\sin^2(x/2)}{x^2}$.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tính $\lim_{x\to 2}\dfrac{x^3 - 8}{x^2 - 4}$.
8. Tính $\lim_{x\to 0}\dfrac{\sqrt[3]{1 + x} - 1}{x}$ bằng cách nhân lượng liên hợp bậc ba.
9. Xét $f(x) = \dfrac{\lvert x - 3\rvert}{x - 3}$. Tính các giới hạn một phía khi $x \to 3^+$ và $x \to 3^-$, từ đó kết luận về $\lim_{x\to 3} f(x)$.
10. Cho $f(x) = \sin\dfrac{\pi}{x}$. Tìm hai dãy $x_n \to 0$ và $y_n \to 0$ sao cho $f(x_n) \to 0$ còn $f(y_n) \to 1$, suy ra $\lim_{x\to 0}\sin\dfrac{\pi}{x}$ không tồn tại.
11. Với $n \in \mathbb{N}^*$, tính $\lim_{x\to 1}\dfrac{x^n - 1}{x - 1}$ bằng phép phân tích đa thức.
12. Trong tính toán số, tại sao $g(x) = \sqrt{x^2 + 1} - x$ dễ mất chữ số có nghĩa khi $x = 10^9$? Viết lại $g(x)$ ở dạng ổn định và ước lượng $g(10^9)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Rút gọn $(x - 2)$: $\lim_{x\to 2}\dfrac{x^2 + 2x + 4}{x + 2} = \dfrac{12}{4} = 3$.
8. Dùng $a - b = \dfrac{a^3 - b^3}{a^2 + ab + b^2}$: $\dfrac{1}{\sqrt[3]{(1+x)^2} + \sqrt[3]{1+x} + 1} \to \dfrac{1}{3}$.
9. Khi $x \to 3^+$ thì $f(x) = 1 \to 1$; khi $x \to 3^-$ thì $f(x) = -1 \to -1$. Hai giới hạn một phía khác nhau nên $\lim_{x\to 3} f(x)$ không tồn tại.
10. Chọn $x_n = \dfrac{1}{n} \to 0$ cho $\sin(n\pi) = 0$; chọn $y_n = \dfrac{2}{4n + 1} \to 0$ cho $\sin\left(2n\pi + \tfrac{\pi}{2}\right) = 1$.
11. Phân tích $x^n - 1 = (x - 1)(x^{n-1} + x^{n-2} + \dots + 1)$, rút gọn $(x-1)$ và cho $x \to 1$ được $n$.
12. Khi $x = 10^9$, $\sqrt{x^2 + 1}$ gần như bằng $x$ trong dấu phẩy động 64 bit nên phép trừ triệt tiêu chữ số có nghĩa. Nhân liên hợp: $g(x) = \dfrac{1}{\sqrt{x^2 + 1} + x}$, cho $g(10^9) \approx 5\cdot 10^{-10}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\lim_{x\to a}f(x)=L$: $f(x)$ gần $L$ khi $x$ gần $a$, $x\ne a$. Giá trị $f(a)$ không quan trọng.
- Rút gọn đại số rồi thay số là cách tính giới hạn hợp lệ (Định lý 1).
- Giới hạn không tồn tại khi hai phía khác nhau, khi hàm tăng không bị chặn, hoặc khi hàm dao động.
- Bảng số chỉ là gợi ý và có thể sai vì dao động hoặc lỗi làm tròn.
</div>
