---
layout: post
title: "Nguyên hàm và tích phân bất định"
chapter: '04'
order: 4
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Nguyên hàm, họ nguyên hàm trên một khoảng, bảng nguyên hàm cơ bản, bài toán giá trị ban đầu và các hàm không có nguyên hàm sơ cấp."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa nguyên hàm và chứng minh hai nguyên hàm trên một khoảng sai khác một hằng số;
- dùng bảng nguyên hàm cơ bản, tính tuyến tính và quy tắc $\int f(ax+b)\,dx$;
- kiểm tra kết quả bằng cách lấy đạo hàm;
- giải bài toán giá trị ban đầu: tìm vị trí từ gia tốc, doanh thu từ doanh thu biên.

</div>

## Vì sao cần bài này

Công thức Newton–Leibniz (bài 04_03) chuyển việc tính tích phân xác định thành việc tìm nguyên hàm. Bài này xây dựng "bảng tra" và các quy tắc đơn giản nhất. Các kỹ thuật mạnh hơn (đổi biến, từng phần) ở chương 5.

## Nguyên hàm

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nguyên hàm, tích phân bất định).** Hàm $F$ là một nguyên hàm của $f$ trên khoảng $I$ nếu $F\'(x)=f(x)$ với mọi $x\in I$. Tập tất cả nguyên hàm của $f$ trên $I$ ký hiệu là

$$\int f(x)\,dx=F(x)+C,$$

gọi là tích phân bất định của $f$; $C$ là hằng số tuỳ ý.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $F$ và $G$ đều là nguyên hàm của $f$ trên một khoảng $I$ thì $G=F+C$ với hằng số $C$ nào đó.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $(G-F)\'=f-f=0$ trên $I$. Với $x_1<x_2$ trong $I$, định lý Lagrange (bài 02_05) cho $(G-F)(x_2)-(G-F)(x_1)=0\cdot(x_2-x_1)=0$. Vậy $G-F$ là hằng số trên $I$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cần $I$ là một khoảng.** Trên $\mathbb R\setminus\lbrace0\rbrace$, hàm $F(x)=\ln\lvert x\rvert$ với $x>0$ và $F(x)=\ln\lvert x\rvert+5$ với $x<0$ vẫn có $F\'=1/x$, nhưng không có dạng $\ln\lvert x\rvert+C$ với một hằng số chung. Khi viết $\int\frac{dx}x=\ln\lvert x\rvert+C$, ta hiểu là trên từng khoảng $(0,\infty)$ hoặc $(-\infty,0)$.
</div>

## Bảng nguyên hàm cơ bản

Mỗi dòng kiểm tra được bằng cách lấy đạo hàm vế phải.

| $f(x)$ | $\int f(x)\,dx$ |
|---|---|
| $x^\alpha$ ($\alpha\ne-1$) | $\dfrac{x^{\alpha+1}}{\alpha+1}+C$ |
| $\dfrac1x$ | $\ln\lvert x\rvert+C$ |
| $e^x$ | $e^x+C$ |
| $a^x$ ($a>0$, $a\ne1$) | $\dfrac{a^x}{\ln a}+C$ |
| $\sin x$ | $-\cos x+C$ |
| $\cos x$ | $\sin x+C$ |
| $\dfrac1{\cos^2x}$ | $\tan x+C$ |
| $\dfrac1{\sin^2x}$ | $-\cot x+C$ |
| $\dfrac1{\sqrt{1-x^2}}$ | $\arcsin x+C$ |
| $\dfrac1{1+x^2}$ | $\arctan x+C$ |

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Quy tắc đơn giản).**

1. Tuyến tính: $\int\bigl(\alpha f+\beta g\bigr)\,dx=\alpha\int f\,dx+\beta\int g\,dx$.
2. Nếu $\int f(x)\,dx=F(x)+C$ và $a\ne0$ thì $\int f(ax+b)\,dx=\dfrac1aF(ax+b)+C$.
</div>

Cả hai suy ra trực tiếp từ quy tắc đạo hàm: $\bigl(\tfrac1aF(ax+b)\bigr)\'=\tfrac1aF\'(ax+b)\cdot a=f(ax+b)$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $\int\left(3x^2-\dfrac4x+e^x\right)dx=x^3-4\ln\lvert x\rvert+e^x+C$.
- $\int\dfrac{(x+1)^2}{\sqrt x}\,dx=\int\bigl(x^{3/2}+2x^{1/2}+x^{-1/2}\bigr)dx=\tfrac25x^{5/2}+\tfrac43x^{3/2}+2x^{1/2}+C$.
- $\int\tan^2x\,dx=\int\left(\dfrac1{\cos^2x}-1\right)dx=\tan x-x+C$.
- $\int\cos(3x+1)\,dx=\tfrac13\sin(3x+1)+C$ và $\int e^{-2x}\,dx=-\tfrac12e^{-2x}+C$.
</div>

## Bài toán giá trị ban đầu

Biết đạo hàm và một giá trị của hàm thì xác định được hàm: hằng số $C$ được chọn để khớp điều kiện.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tìm $f$ với $f\'(x)=6x-2$ và $f(1)=4$.

$f(x)=3x^2-2x+C$. Từ $f(1)=3-2+C=4$ được $C=3$. Vậy $f(x)=3x^2-2x+3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ném thẳng đứng).** Một quả bóng được ném lên từ mặt đất với vận tốc 20 m/s; gia tốc $a(t)=-9.8$ m/s².

$v(t)=\int a\,dt=-9.8t+C_1$, $v(0)=20$ nên $v(t)=20-9.8t$. $s(t)=\int v\,dt=20t-4.9t^2+C_2$, $s(0)=0$ nên $C_2=0$.

Bóng lên cao nhất khi $v=0$, tức $t=\tfrac{20}{9.8}\approx2.04$ s, độ cao $s=\tfrac{20^2}{2\cdot9.8}\approx20.4$ m.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Không phải hàm nào cũng có nguyên hàm sơ cấp.** $e^{-x^2}$, $\dfrac{\sin x}x$, $\sin(x^2)$, $\dfrac1{\ln x}$ đều liên tục nên có nguyên hàm (định lý 1 bài 04_03), nhưng các nguyên hàm này không viết được bằng hữu hạn phép toán trên các hàm sơ cấp. Khi đó ta dùng tích phân gần đúng (bài 04_05) hoặc chuỗi (chương 8).
</div>

## Ứng dụng

**Kinh tế: từ doanh thu biên đến hàm cầu.** Doanh thu biên $R\'(q)=100-0.4q$ (nghìn đồng), $R(0)=0$. Khi đó $R(q)=100q-0.2q^2$, và giá bán tương ứng $p=R/q=100-0.2q$: tích phân doanh thu biên cho lại hàm cầu.

**Học máy: softplus là nguyên hàm của sigmoid.** Hàm sigmoid $\sigma(x)=\dfrac{1}{1+e^{-x}}=\dfrac{e^x}{1+e^x}$. Vì $\bigl(\ln(1+e^x)\bigr)\'=\dfrac{e^x}{1+e^x}$,

$$\int\sigma(x)\,dx=\ln(1+e^x)+C .$$

Hàm $\ln(1+e^x)$ gọi là softplus, một hàm kích hoạt trơn gần với ReLU $\max(0,x)$.

**Vật lý.** Ví dụ 3: gia tốc → vận tốc → vị trí, mỗi bước là một nguyên hàm với một điều kiện ban đầu.

## Bài tập

**Cơ bản.**

1. Tính $\int\left(5x^4-3\sqrt x+\dfrac2x\right)dx$.
2. Tính $\int(2\sin x+3\cos x)\,dx$ và $\int\dfrac{dx}{2x+5}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $x^5-2x^{3/2}+2\ln\lvert x\rvert+C$.
2. $-2\cos x+3\sin x+C$; $\tfrac12\ln\lvert2x+5\rvert+C$.

</details>

**Trung bình.**

3. Tính $\int\dfrac{dx}{x^2(1+x^2)}$ (gợi ý: $\dfrac1{x^2(1+x^2)}=\dfrac1{x^2}-\dfrac1{1+x^2}$).
4. Tính $\int\sin^2x\,dx$ bằng công thức hạ bậc.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $-\dfrac1x-\arctan x+C$.
4. $\sin^2x=\dfrac{1-\cos2x}2$, nên $\int\sin^2x\,dx=\dfrac x2-\dfrac{\sin2x}4+C$.
{: start="3"}

</details>

**Nâng cao.**

5. Tìm $f$ biết $f\'\'(x)=12x$, $f\'(0)=-2$, $f(0)=1$.
6. Tìm $F$ xác định trên $\mathbb R\setminus\lbrace0\rbrace$ với $F\'(x)=\dfrac1x$, $F(1)=0$ và $F(-1)=5$. Vì sao điều này không mâu thuẫn với định lý 1?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $f\'(x)=6x^2-2$, $f(x)=2x^3-2x+1$.
6. $F(x)=\ln x$ với $x>0$ và $F(x)=\ln(-x)+5$ với $x<0$. Định lý 1 chỉ áp dụng trên một khoảng; miền này gồm hai khoảng rời nhau, mỗi khoảng có hằng số riêng.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Tính $\displaystyle\int \frac{(1+\sqrt{x})^3}{\sqrt{x}}\,dx$ ($x>0$).
8. Tính $\displaystyle\int \frac{dx}{\sin^2 x\cos^2 x}$.
9. Tính $\displaystyle\int \frac{x^4}{1+x^2}\,dx$.
10. Tính $\displaystyle\int \frac{e^{3x}+1}{e^x+1}\,dx$.
11. Tính $\displaystyle\int \cos^4 x\,dx$ bằng công thức hạ bậc.
12. Tìm đường cong $y=f(x)$ đi qua điểm $(1,2)$ biết hệ số góc tiếp tuyến tại mọi điểm có $x>0$ bằng $3\sqrt{x}-\dfrac{2}{x^2}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Khai triển tử: $\int\big(x^{-1/2}+3+3x^{1/2}+x\big)\,dx = 2\sqrt{x}+3x+2x^{3/2}+\dfrac{x^2}{2}+C = \dfrac{1}{2}(1+\sqrt{x})^4+C_1$.
8. Dùng $1=\sin^2 x+\cos^2 x$: $\int\left(\dfrac{1}{\cos^2 x}+\dfrac{1}{\sin^2 x}\right)dx = \tan x - \cot x + C = -2\cot 2x + C$.
9. Chia đa thức: $\dfrac{x^4}{1+x^2}=x^2-1+\dfrac{1}{1+x^2}$, suy ra nguyên hàm là $\dfrac{x^3}{3}-x+\arctan x+C$.
10. Phân tích $e^{3x}+1=(e^x+1)(e^{2x}-e^x+1)$, nên tích phân bằng $\int(e^{2x}-e^x+1)\,dx=\dfrac{1}{2}e^{2x}-e^x+x+C$.
11. $\cos^4 x = \left(\dfrac{1+\cos 2x}{2}\right)^2 = \dfrac{3}{8}+\dfrac{1}{2}\cos 2x+\dfrac{1}{8}\cos 4x$, suy ra $\dfrac{3}{8}x+\dfrac{1}{4}\sin 2x+\dfrac{1}{32}\sin 4x+C$.
12. $f(x)=\int\left(3x^{1/2}-2x^{-2}\right)dx=2x^{3/2}+\dfrac{2}{x}+C$. Từ $f(1)=2$ suy ra $C=-2$, vậy $f(x)=2x^{3/2}+\dfrac{2}{x}-2$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $F$ là nguyên hàm của $f$ nếu $F\'=f$; trên một khoảng, mọi nguyên hàm có dạng $F+C$.
- Học thuộc bảng nguyên hàm cơ bản và luôn kiểm tra bằng đạo hàm.
- $\int f(ax+b)\,dx=\tfrac1aF(ax+b)+C$.
- Bài toán giá trị ban đầu: lấy nguyên hàm, rồi dùng điều kiện ban đầu để tìm $C$.
- Có hàm liên tục không có nguyên hàm sơ cấp, chẳng hạn $e^{-x^2}$.
</div>
