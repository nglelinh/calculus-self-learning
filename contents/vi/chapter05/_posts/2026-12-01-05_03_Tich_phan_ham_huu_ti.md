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

- đưa phân thức hữu tỉ về dạng thực sự (bậc tử nhỏ hơn bậc mẫu) bằng phép chia đa thức;
- phân tích phân thức thành tổng các phân thức đơn giản và tìm hệ số;
- tích phân các phân thức đơn giản, kể cả dạng có mẫu bậc hai vô nghiệm;
- giải phương trình logistic bằng phân thức đơn giản.

</div>

## Vì sao cần bài này

Phân thức hữu tỉ $\dfrac{P(x)}{Q(x)}$ xuất hiện khi giải phương trình vi phân tách biến (mô hình logistic), khi lấy biến đổi Laplace ngược, và sau nhiều phép đổi biến (bài 05_04). Mọi phân thức hữu tỉ đều tích phân được bằng hàm sơ cấp, với một quy trình cố định.

## Quy trình

1. Nếu $\deg P\ge\deg Q$, chia đa thức: $\dfrac PQ=S(x)+\dfrac{R(x)}{Q(x)}$ với $\deg R<\deg Q$.
2. Phân tích $Q$ thành tích các nhân tử bậc nhất $(x-a)^k$ và bậc hai vô nghiệm $(x^2+px+q)^m$ ($p^2-4q<0$).
3. Viết $\dfrac RQ$ thành tổng các phân thức đơn giản (định lý 1) và tìm hệ số.
4. Tích phân từng số hạng.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân tích thành phân thức đơn giản).** Cho $\deg R<\deg Q$. Mỗi nhân tử $(x-a)^k$ của $Q$ đóng góp các số hạng

$$\frac{A_1}{x-a}+\frac{A_2}{(x-a)^2}+\dots+\frac{A_k}{(x-a)^k},$$

mỗi nhân tử $(x^2+px+q)^m$ vô nghiệm đóng góp

$$\frac{B_1x+C_1}{x^2+px+q}+\dots+\frac{B_mx+C_m}{(x^2+px+q)^m},$$

và $\dfrac RQ$ bằng tổng tất cả các số hạng đó với các hằng số duy nhất.
</div>

Chứng minh dùng đại số tuyến tính trên không gian đa thức; ta nhận kết quả. Để tìm hệ số: quy đồng, rồi thay các giá trị $x$ thuận tiện (nghiệm của mẫu) hoặc đồng nhất hệ số.

**Các tích phân cơ bản.**

- $\int\dfrac{dx}{x-a}=\ln\lvert x-a\rvert+C$, $\int\dfrac{dx}{(x-a)^k}=-\dfrac{1}{(k-1)(x-a)^{k-1}}+C$ ($k\ge2$).
- Với mẫu bậc hai vô nghiệm, tách tử thành (hằng số) × đạo hàm của mẫu + hằng số, rồi hoàn thành bình phương: $\int\dfrac{dx}{(x+\alpha)^2+\beta^2}=\dfrac1\beta\arctan\dfrac{x+\alpha}\beta+C$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nghiệm đơn).** $\displaystyle\int\frac{x+5}{x^2+x-2}\,dx$. Mẫu $=(x-1)(x+2)$. Viết $\dfrac{x+5}{(x-1)(x+2)}=\dfrac A{x-1}+\dfrac B{x+2}$, tức $x+5=A(x+2)+B(x-1)$. Thay $x=1$: $6=3A$, $A=2$. Thay $x=-2$: $3=-3B$, $B=-1$. Vậy

$$\int\frac{x+5}{x^2+x-2}\,dx=2\ln\lvert x-1\rvert-\ln\lvert x+2\rvert+C .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nghiệm bội).** $\displaystyle\int\frac{x^2+1}{x(x-1)^2}\,dx$. Viết $\dfrac Ax+\dfrac B{x-1}+\dfrac C{(x-1)^2}$: $x^2+1=A(x-1)^2+Bx(x-1)+Cx$. $x=0$: $A=1$. $x=1$: $C=2$. Hệ số $x^2$: $1=A+B$, $B=0$. Vậy

$$\int\frac{x^2+1}{x(x-1)^2}\,dx=\ln\lvert x\rvert-\frac2{x-1}+C .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bậc hai vô nghiệm và chia đa thức).**

- $\displaystyle\int\frac{dx}{x^2+2x+5}=\int\frac{dx}{(x+1)^2+4}=\frac12\arctan\frac{x+1}2+C$.
- $\displaystyle\int\frac{x^3}{x^2+1}\,dx$: chia được $x-\dfrac x{x^2+1}$, nên tích phân bằng $\dfrac{x^2}2-\dfrac12\ln(x^2+1)+C$.
</div>

{% include interactive-frame.html path="interactives/chapter05/partial-fractions.html" title="Phân tích thành phân thức đơn giản" description="Đổi tử số và các nghiệm của mẫu, xem từng bước tìm hệ số." height="760px" %}

## Ứng dụng

**Sinh học, kinh tế: mô hình logistic.** Số lượng $P(t)$ (dân số, số người dùng một sản phẩm) tăng theo $\dfrac{dP}{dt}=kP\left(1-\dfrac PM\right)$ với sức chứa $M$. Tách biến: $\displaystyle\int\frac{M\,dP}{P(M-P)}=\int k\,dt$. Phân tích $\dfrac M{P(M-P)}=\dfrac1P+\dfrac1{M-P}$, được $\ln\dfrac P{M-P}=kt+c$, tức

$$P(t)=\frac{M}{1+Ae^{-kt}},\qquad A=\frac{M-P(0)}{P(0)} .$$

**Học máy.** Với $M=1$, $A=1$, $k=1$, đó chính là hàm sigmoid $\sigma(t)=\dfrac1{1+e^{-t}}$ dùng trong hồi quy logistic. Đạo hàm $\sigma\'=\sigma(1-\sigma)$ chính là phương trình logistic.

**Kỹ thuật: biến đổi Laplace ngược.** Trong mạch điện và hệ điều khiển, nghiệm thường có dạng $Y(s)=\dfrac{1}{(s+1)(s+2)}=\dfrac1{s+1}-\dfrac1{s+2}$; mỗi số hạng $\dfrac1{s+a}$ ứng với $e^{-at}$, nên $y(t)=e^{-t}-e^{-2t}$ (khoá Phương trình vi phân).

## Bài tập

**Cơ bản.**

1. Tính $\int\dfrac{dx}{x(x+1)}$.
2. Tính $\displaystyle\int_2^3\frac{dx}{x^2-1}$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\dfrac1x-\dfrac1{x+1}$: $\ln\left\lvert\dfrac x{x+1}\right\rvert+C$.
2. $\dfrac12\Big[\ln\dfrac{x-1}{x+1}\Big]_2^3=\dfrac12\left(\ln\dfrac12-\ln\dfrac13\right)=\dfrac12\ln\dfrac32\approx0.2027$.

</details>

**Trung bình.**

3. Tính $\int\dfrac{2x+3}{x^2+2x+2}\,dx$.
4. Tính $\int\dfrac{dx}{x^3+x}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $2x+3=(2x+2)+1$: $\ln(x^2+2x+2)+\arctan(x+1)+C$.
4. $\dfrac1{x(x^2+1)}=\dfrac1x-\dfrac x{x^2+1}$: $\ln\lvert x\rvert-\tfrac12\ln(x^2+1)+C$.
{: start="3"}

</details>

**Nâng cao.**

5. Tính $\int\dfrac{dx}{x^4-1}$.
6. Trong mô hình logistic với $M=1000$, $P(0)=100$, $P(5)=500$, tìm $k$ và thời điểm $P=900$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $x^4-1=(x-1)(x+1)(x^2+1)$ và $\dfrac1{x^4-1}=\dfrac14\cdot\dfrac1{x-1}-\dfrac14\cdot\dfrac1{x+1}-\dfrac12\cdot\dfrac1{x^2+1}$. Đáp số $\dfrac14\ln\left\lvert\dfrac{x-1}{x+1}\right\rvert-\dfrac12\arctan x+C$.
6. $A=9$. $P(5)=500$ cho $9e^{-5k}=1$, $k=\tfrac{\ln9}5\approx0.439$. $P=900$ khi $9e^{-kt}=\tfrac19$, tức $t=\tfrac{\ln81}k=10$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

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
- Chia đa thức trước nếu bậc tử không nhỏ hơn bậc mẫu.
- Nghiệm đơn $a$: số hạng $\tfrac A{x-a}$; nghiệm bội $k$: $\tfrac{A_1}{x-a}+\dots+\tfrac{A_k}{(x-a)^k}$; bậc hai vô nghiệm: $\tfrac{Bx+C}{x^2+px+q}$.
- Tìm hệ số bằng cách thay nghiệm của mẫu, rồi đồng nhất các hệ số còn lại.
- Tích phân cho các hàm $\ln$, phân thức và $\arctan$.
- Phương trình logistic giải được bằng phân thức đơn giản; nghiệm là hàm sigmoid.
</div>
