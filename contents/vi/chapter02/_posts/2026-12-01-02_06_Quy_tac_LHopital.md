---
layout: post
title: "Quy tắc L'Hôpital và các dạng vô định"
chapter: '02'
order: 6
owner: Nguyen Le Linh
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Khử các dạng 0/0 và ∞/∞ bằng đạo hàm, đưa các dạng 0·∞, ∞ − ∞, 1^∞, 0^0, ∞^0 về hai dạng đó; so sánh tốc độ tăng của ln x, x^a và e^x; khi nào không được dùng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu quy tắc L'Hôpital và chứng minh dạng $\tfrac00$ bằng định lý Cauchy;
- khử các dạng $\tfrac00$, $\tfrac\infty\infty$, $0\cdot\infty$, $\infty-\infty$, $1^\infty$, $0^0$, $\infty^0$;
- so sánh tốc độ tăng $\ln x\ll x^a\ll e^x$;
- nhận ra khi quy tắc không áp dụng được hoặc dẫn đến lập luận vòng.

</div>

## Vì sao cần bài này

Động năng theo thuyết tương đối là $K=mc^2\left(\dfrac1{\sqrt{1-v^2/c^2}}-1\right)$. Khi vận tốc $v$ nhỏ so với tốc độ ánh sáng $c$, công thức này phải gần với $\tfrac12mv^2$ của Newton. Kiểm tra điều đó là tính một giới hạn dạng $\tfrac00$. Thay tương đương (bài 01_04) làm được, nhưng quy tắc L'Hôpital cho một cách làm máy móc hơn, áp dụng cho nhiều dạng hơn.

## Quy tắc L'Hôpital

<div class="textbook-theorem" markdown="1">
**Định lý 1 (L'Hôpital).** Cho $f,g$ khả vi trên một khoảng quanh $a$ (có thể trừ $a$), $g\'(x)\ne0$ ở đó. Giả sử $\lim_{x\to a}f(x)=\lim_{x\to a}g(x)=0$, hoặc cả hai cùng tiến ra $\pm\infty$. Nếu $\lim_{x\to a}\dfrac{f\'(x)}{g\'(x)}=L$ (hữu hạn hoặc $\pm\infty$) thì

$$\lim_{x\to a}\frac{f(x)}{g(x)}=L .$$

Kết quả vẫn đúng với giới hạn một phía và với $x\to\pm\infty$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (dạng $\tfrac00$, $x\to a^+$, $L$ hữu hạn).** Đặt $f(a)=g(a)=0$, khi đó $f,g$ liên tục trên $[a,x]$ với $x$ gần $a$. Theo định lý Cauchy (bài 02_05) có $c\in(a,x)$ với

$$\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{f'(c)}{g'(c)} .$$

Khi $x\to a^+$ thì $c\to a^+$, nên vế phải tiến tới $L$. Giới hạn trái làm tương tự.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Dạng $\tfrac00$).**

- $\lim_{x\to0}\dfrac{e^x-1-x}{x^2}=\lim_{x\to0}\dfrac{e^x-1}{2x}=\lim_{x\to0}\dfrac{e^x}{2}=\dfrac12$. Dùng quy tắc hai lần; mỗi lần phải kiểm tra lại vẫn là dạng $\tfrac00$.
- $\lim_{x\to0}\dfrac{x-\sin x}{x^3}=\lim\dfrac{1-\cos x}{3x^2}=\lim\dfrac{\sin x}{6x}=\dfrac16$. Khớp với bài tập 5 bài 01_04.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dạng $\tfrac\infty\infty$: so sánh tốc độ tăng).**

- $\lim_{x\to\infty}\dfrac{x^2}{e^x}=\lim\dfrac{2x}{e^x}=\lim\dfrac2{e^x}=0$. Tổng quát $\dfrac{x^n}{e^x}\to0$ với mọi $n$.
- $\lim_{x\to\infty}\dfrac{\ln x}{x^a}=\lim\dfrac{1/x}{ax^{a-1}}=\lim\dfrac1{ax^a}=0$ với mọi $a>0$.

Vậy khi $x\to\infty$: $\ln x\ll x^a\ll e^x$ (mọi lũy thừa dương thắng logarit, hàm mũ thắng mọi lũy thừa).
</div>

## Các dạng vô định khác

Đưa về $\tfrac00$ hoặc $\tfrac\infty\infty$:

| dạng | cách biến đổi |
|---|---|
| $0\cdot\infty$ | $fg=\dfrac{f}{1/g}$ hoặc $\dfrac{g}{1/f}$ |
| $\infty-\infty$ | quy đồng hoặc nhân liên hợp |
| $1^\infty$, $0^0$, $\infty^0$ | $f^g=e^{g\ln f}$, tính giới hạn của $g\ln f$ |

<div class="textbook-example" markdown="1">
**Ví dụ 3.**

- $0\cdot\infty$: $\lim_{x\to0^+}x\ln x=\lim\dfrac{\ln x}{1/x}=\lim\dfrac{1/x}{-1/x^2}=\lim(-x)=0$.
- $0^0$: $\lim_{x\to0^+}x^x=e^{\lim x\ln x}=e^0=1$. Với $x=0{,}01$: $0{,}01^{0{,}01}\approx0{,}955$.
- $\infty-\infty$: $\lim_{x\to0}\left(\dfrac1x-\dfrac1{\sin x}\right)=\lim\dfrac{\sin x-x}{x\sin x}=\lim\dfrac{\cos x-1}{\sin x+x\cos x}=\lim\dfrac{-\sin x}{2\cos x-x\sin x}=0$.
- $1^\infty$: $\lim_{x\to0}(1+2x)^{1/x}$. $\ln$ của biểu thức là $\dfrac{\ln(1+2x)}x\to\lim\dfrac{2/(1+2x)}1=2$, nên giới hạn bằng $e^2$.
</div>

## Khi nào không dùng được

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý.**

1. *Phải là dạng vô định.* $\lim_{x\to0}\dfrac{x+1}{x+2}=\dfrac12$, nhưng nếu đạo hàm tử và mẫu sẽ ra $1$, sai.
2. *Giới hạn của $f\'/g\'$ có thể không tồn tại trong khi giới hạn của $f/g$ vẫn tồn tại.* $\lim_{x\to\infty}\dfrac{x+\sin x}{x}=1$ (chia cho $x$), nhưng $\dfrac{1+\cos x}{1}$ dao động. Quy tắc chỉ là điều kiện đủ.
3. *Lập luận vòng.* Dùng L'Hôpital cho $\lim\dfrac{\sin x}x$ cần $(\sin x)\'=\cos x$, mà chứng minh của đẳng thức này (bài 02_02) lại dùng $\lim\dfrac{\sin x}x=1$. Với các giới hạn cơ bản, dùng chứng minh trực tiếp ở bài 01_04.
</div>

## Minh hoạ

<!-- TODO Minh hoạ (xây mới theo PLAN.md): interactives/chapter02/lhopital-limit.html, hai đồ thị f, g gần a và tỉ số f/g so với f'/g'. Chưa có trong interactive_math. -->

Minh hoạ so sánh tỉ số $f/g$ với $f\'/g\'$ gần điểm $a$ đang được xây.

## Ứng dụng

**Vật lý: tương đối tính về Newton.** Đặt $u=\tfrac{v^2}{c^2}$. Khi đó $\dfrac{K}{\tfrac12mv^2}=\dfrac{(1-u)^{-1/2}-1}{u/2}$. Khi $u\to0$, đây là dạng $\tfrac00$, và L'Hôpital cho $\dfrac{\tfrac12(1-u)^{-3/2}}{1/2}\to1$. Vậy $K\approx\tfrac12mv^2$ khi $v\ll c$. Với một vệ tinh bay $8$ km/s, $u\approx7\cdot10^{-10}$, hai công thức gần như trùng nhau.

**Khoa học máy tính: độ phức tạp thuật toán.** Từ Ví dụ 2: $\dfrac{n\log n}{n^2}=\dfrac{\log n}{n}\to0$, nên thuật toán sắp xếp $O(n\log n)$ cuối cùng luôn nhanh hơn $O(n^2)$. Nhưng "cuối cùng" có thể rất xa: $x^{0{,}1}$ chỉ vượt $\ln x$ khi $x>3{,}4\cdot10^{15}$; tại $x=10^6$ vẫn có $\ln x\approx13{,}8>x^{0{,}1}\approx3{,}98$. Giới hạn chỉ nói về hành vi khi $x$ rất lớn.

## Bài tập

**Mức cơ bản.**

1. Tính $\lim_{x\to0}\dfrac{\tan x-x}{x^3}$.
2. Tính $\lim_{x\to\infty}\dfrac{\ln(x^2+1)}{x}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\dfrac{1/\cos^2x-1}{3x^2}=\dfrac{\tan^2x}{3x^2}\to\dfrac13$.
2. $\dfrac{2x/(x^2+1)}{1}\to0$.

</details>

**Mức vận dụng.**

3. Tính $\lim_{x\to0^+}x^{\sin x}$.
4. Tính $\lim_{x\to1}\left(\dfrac{x}{x-1}-\dfrac1{\ln x}\right)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\sin x\ln x\sim x\ln x\to0$, nên giới hạn bằng $1$.
4. Quy đồng: $\dfrac{x\ln x-x+1}{(x-1)\ln x}$. L'Hôpital hai lần: $\dfrac{\ln x}{\ln x+1-1/x}\to\dfrac{1/x}{1/x+1/x^2}\to\dfrac12$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Tính $\lim_{x\to0}\left(\dfrac{\sin x}x\right)^{1/x^2}$.
6. Chứng minh quy tắc L'Hôpital cho $x\to\infty$ (dạng $\tfrac00$) bằng cách đặt $x=\tfrac1t$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\ln$ của biểu thức là $\dfrac{\ln(\sin x/x)}{x^2}$. Dùng $\ln(1+u)\sim u$ với $u=\tfrac{\sin x}x-1\sim-\tfrac{x^2}6$: được $-\tfrac16$, nên giới hạn bằng $e^{-1/6}\approx0{,}846$.
6. $F(t)=f(1/t)$, $G(t)=g(1/t)$, $t\to0^+$. $\dfrac{F\'(t)}{G\'(t)}=\dfrac{-f\'(1/t)/t^2}{-g\'(1/t)/t^2}=\dfrac{f\'(x)}{g\'(x)}$.
{: start="5"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dạng $\tfrac00$ hoặc $\tfrac\infty\infty$: $\lim\tfrac fg=\lim\tfrac{f\'}{g\'}$ nếu vế phải tồn tại. Chứng minh bằng định lý Cauchy.
- $0\cdot\infty$: chuyển thành thương. $\infty-\infty$: quy đồng. $1^\infty$, $0^0$, $\infty^0$: viết $f^g=e^{g\ln f}$.
- $\ln x\ll x^a\ll e^x$ khi $x\to\infty$.
- Kiểm tra dạng vô định trước mỗi lần dùng; quy tắc chỉ là điều kiện đủ; tránh lập luận vòng với giới hạn cơ bản.
</div>
