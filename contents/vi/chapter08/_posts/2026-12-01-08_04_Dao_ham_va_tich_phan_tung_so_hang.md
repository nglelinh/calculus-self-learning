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

- đạo hàm và tích phân chuỗi lũy thừa từng số hạng, biết bán kính hội tụ không đổi;
- suy ra khai triển của $\ln(1+x)$ và $\arctan x$ từ chuỗi hình học;
- tính gần đúng các tích phân không có nguyên hàm sơ cấp như $\int_0^1e^{-x^2}dx$;
- tính tổng các chuỗi số như $\sum\tfrac n{2^n}$, $\sum\tfrac1{n2^n}$.

</div>

## Vì sao cần bài này

Nguyên hàm của $e^{-x^2}$ (đường cong chuẩn trong thống kê) hay của $\tfrac{\sin x}x$ không viết được bằng hàm sơ cấp (bài 04_04). Nhưng khai triển của chúng thì có, và tích phân một chuỗi lũy thừa dễ như tích phân đa thức. Bài này cho phép làm điều đó một cách chặt chẽ.

## Định lý chính

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Giả sử $f(x)=\sum_{n=0}^\infty c_n(x-a)^n$ có bán kính hội tụ $R>0$. Khi đó trên $(a-R,a+R)$:

1. $f$ khả vi và $f\'(x)=\sum_{n=1}^\infty nc_n(x-a)^{n-1}$;
2. $\displaystyle\int_a^xf(t)\,dt=\sum_{n=0}^\infty\frac{c_n}{n+1}(x-a)^{n+1}$;

và cả hai chuỗi mới đều có bán kính hội tụ $R$.
</div>

<div class="textbook-proof" markdown="1">
**Ý chứng minh.** *Bán kính.* Lấy $0<\vert x-a\vert <r<R$. Vì $\sum\vert c_n\vert r^n$ hội tụ nên $\vert c_n\vert r^n\le M$. Khi đó $\vert nc_n(x-a)^{n-1}\vert \le\tfrac Mr\,n\,q^{n-1}$ với $q=\tfrac{\vert x-a\vert }r<1$, và $\sum nq^{n-1}$ hội tụ (tiêu chuẩn tỉ số). Ngược lại, $\vert c_n(x-a)^n\vert \le\vert x-a\vert \cdot\vert nc_n(x-a)^{n-1}\vert $ khi $n\ge1$, nên chuỗi đạo hàm không thể hội tụ ở nơi chuỗi gốc phân kỳ. Lập luận tương tự cho chuỗi tích phân.

*Đạo hàm đúng bằng chuỗi đạo hàm.* Cần đổi chỗ giới hạn và tổng vô hạn; điều này hợp lệ vì chuỗi lũy thừa hội tụ đều trên mọi đoạn $[a-r,a+r]$ với $r<R$ (bài 08_05). Từ đó tích phân từng số hạng là hợp lệ, và phần đạo hàm suy ra từ định lý cơ bản của giải tích áp dụng cho chuỗi đạo hàm.
</div>

Hệ quả: $f$ có đạo hàm mọi cấp và $c_n=\tfrac{f^{(n)}(a)}{n!}$. Vậy **mọi chuỗi lũy thừa là chuỗi Taylor của tổng của nó**, và khai triển là duy nhất: dù tìm bằng cách nào, hệ số cũng như nhau.

## Khai triển mới từ chuỗi hình học

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($\ln(1+x)$).** Với $\vert t\vert <1$, $\tfrac1{1+t}=\sum(-1)^nt^n$. Tích phân từ 0 đến $x$:

$$\ln(1+x)=\sum_{n=0}^\infty\frac{(-1)^nx^{n+1}}{n+1}=x-\frac{x^2}2+\frac{x^3}3-\cdots,\qquad|x|<1 .$$

Tại $x=1$ chuỗi hội tụ theo Leibniz, và định lý Abel (ta công nhận) cho biết tổng bằng giới hạn của hàm: $\ln2=1-\tfrac12+\tfrac13-\cdots$, đúng như bài 07_04.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($\arctan x$ và số $\pi$).** Tích phân $\tfrac1{1+t^2}=\sum(-1)^nt^{2n}$:

$$\arctan x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1}}{2n+1}=x-\frac{x^3}3+\frac{x^5}5-\cdots,\qquad|x|\le1 .$$

Tại $x=1$: $\tfrac\pi4=1-\tfrac13+\tfrac15-\cdots$ (chuỗi Leibniz), nhưng 1000 số hạng chỉ cho $\pi\approx3.1406$. Công thức Machin $\tfrac\pi4=4\arctan\tfrac15-\arctan\tfrac1{239}$ hội tụ nhanh hơn nhiều: 5 số hạng cho $\arctan\tfrac15$ và 2 số hạng cho $\arctan\tfrac1{239}$ đã cho $\pi$ với sai số $3\times10^{-8}$. Các chương trình tính hàng nghìn tỉ chữ số của $\pi$ dùng ý tưởng cùng loại.
</div>

## Tích phân không có nguyên hàm sơ cấp

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Từ $e^{-x^2}=\sum\tfrac{(-1)^nx^{2n}}{n!}$:

$$\int_0^1e^{-x^2}dx=\sum_{n=0}^\infty\frac{(-1)^n}{n!\,(2n+1)}=1-\frac13+\frac1{10}-\frac1{42}+\frac1{216}-\frac1{1320}+\cdots$$

Sáu số hạng cho $0.746729$; chuỗi đan dấu nên sai số không quá $\tfrac1{6!\cdot13}=1.1\times10^{-4}$. Giá trị thật $0.746824$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tích phân sin).** $\displaystyle\int_0^1\frac{\sin x}x\,dx=\sum_{n=0}^\infty\frac{(-1)^n}{(2n+1)!\,(2n+1)}=1-\frac1{18}+\frac1{600}-\frac1{35280}+\cdots\approx0.946083 .$
</div>

## Tính tổng chuỗi số

<div class="textbook-example" markdown="1">
**Ví dụ 5.** Đạo hàm $\sum_{n\ge0}x^n=\tfrac1{1-x}$ rồi nhân với $x$: $\sum_{n\ge1}nx^n=\dfrac x{(1-x)^2}$. Với $x=\tfrac12$: $\sum\tfrac n{2^n}=2$.

Thay $x=-\tfrac12$ vào $\ln(1+x)$ rồi đổi dấu: $\sum_{n\ge1}\dfrac1{n2^n}=-\ln\left(1-\tfrac12\right)=\ln2$.
</div>

## Ứng dụng

**Thống kê: hàm lỗi.** Xác suất để biến chuẩn tắc nằm trong $[-z,z]$ là $\operatorname{erf}(z/\sqrt2)$ với $\operatorname{erf}(x)=\tfrac2{\sqrt\pi}\int_0^xe^{-t^2}dt=\tfrac2{\sqrt\pi}\sum\tfrac{(-1)^nx^{2n+1}}{n!(2n+1)}$. Các thư viện số dùng chuỗi này khi $x$ nhỏ và khai triển tiệm cận khi $x$ lớn.

**Xác suất: kỳ vọng của phân phối hình học.** Nếu mỗi lần thử thành công với xác suất $p$, số lần thử đến khi thành công $N$ có $P(N=n)=(1-p)^{n-1}p$. Kỳ vọng $\sum n(1-p)^{n-1}p=p\cdot\tfrac1{(1-(1-p))^2}=\tfrac1p$, nhờ đạo hàm chuỗi hình học. Ví dụ tung xúc xắc đến khi ra mặt 6: trung bình 6 lần.

## Bài tập

**Cơ bản.**

1. Từ $\tfrac1{1-x}=\sum x^n$, khai triển $\tfrac1{(1-x)^2}$ và $\tfrac1{(1-x)^3}$.
2. Khai triển $\int_0^x\cos(t^2)\,dt$ (tích phân Fresnel) đến bậc 9.

<details markdown="1">
<summary>Đáp án</summary>

1. $\sum(n+1)x^n$; $\sum\tfrac{(n+1)(n+2)}2x^n$.
2. $x-\tfrac{x^5}{10}+\tfrac{x^9}{216}-\cdots$.

</details>

**Trung bình.**

3. Tính $\sum_{n\ge1}\dfrac{n^2}{2^n}$.
4. Tính $\displaystyle\int_0^{0.5}\frac{dx}{1+x^4}$ với sai số dưới $10^{-4}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Đạo hàm $\sum nx^n=\tfrac x{(1-x)^2}$ rồi nhân $x$: $\sum n^2x^n=\tfrac{x(1+x)}{(1-x)^3}$. Với $x=\tfrac12$: $6$.
4. $\sum(-1)^n\tfrac{0.5^{4n+1}}{4n+1}=0.5-0.00625+0.000217-\cdots\approx0.49397$; số hạng kế tiếp $\approx9.4\times10^{-6}$.
{: start="3"}

</details>

**Nâng cao.**

5. Tìm hàm $f$ có khai triển $\sum_{n\ge0}\dfrac{x^{2n+1}}{2n+1}$ trên $(-1,1)$.
6. Chứng minh $y=\sum\tfrac{x^n}{n!}$ thoả $y\'=y$, $y(0)=1$, và suy ra $y=e^x$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Đạo hàm cho $\sum x^{2n}=\tfrac1{1-x^2}$, nên $f(x)=\tfrac12\ln\tfrac{1+x}{1-x}=\operatorname{artanh}x$.
6. Đạo hàm từng số hạng cho lại chính chuỗi. Đặt $g=ye^{-x}$: $g\'=0$, $g(0)=1$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Từ khai triển $\dfrac{1}{\sqrt{1 - t^2}} = \displaystyle\sum_{k=0}^{\infty} \frac{(2k)!}{4^k (k!)^2}\,t^{2k}$ ($\lvert t\rvert < 1$), tìm chuỗi Maclaurin của $\arcsin x$.
8. Tính tổng chuỗi $\displaystyle\sum_{n=1}^{\infty} n^2 x^n$ với $\lvert x\rvert < 1$ bằng cách lấy đạo hàm từng số hạng.
9. Tính tổng hai chuỗi số $\displaystyle\sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n \cdot 2^n}$ và $\displaystyle\sum_{n=0}^{\infty} \frac{1}{(2n+1)\,3^{2n+1}}$.
10. Tính $\displaystyle\int_0^{1/2} \frac{\ln(1+x)}{x}\,dx$ chính xác đến $10^{-3}$ bằng cách tích phân từng số hạng.
11. Viết chuỗi lũy thừa của $\displaystyle\int_0^x \frac{\sin t}{t}\,dt$ và ước lượng $\displaystyle\int_0^1 \frac{\sin t}{t}\,dt$ bằng $3$ số hạng đầu.
12. Chứng minh hàm Bessel bậc $0$ là $J_0(x) = \displaystyle\sum_{k=0}^{\infty} \frac{(-1)^k}{(k!)^2}\left(\frac{x}{2}\right)^{2k}$ thoả mãn phương trình $x^2 y'' + x y' + x^2 y = 0$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Tích phân từng số hạng từ $0$ đến $x$: $\arcsin x = \sum_{k=0}^\infty \frac{(2k)!}{4^k (k!)^2 (2k+1)} x^{2k+1} = x + \frac{x^3}{6} + \frac{3x^5}{40} + \cdots$
8. Từ $\sum_{n=1}^\infty n x^n = \frac{x}{(1-x)^2}$, lấy đạo hàm rồi nhân $x$: $\sum_{n=1}^\infty n^2 x^n = \frac{x(1+x)}{(1-x)^3}$.
9. Chuỗi 1 là giá trị của $\ln(1+x)$ tại $x = \frac{1}{2}$, bằng $\ln\frac{3}{2}$. Chuỗi 2 là $\frac{1}{2}\ln\frac{1+x}{1-x}$ tại $x = \frac{1}{3}$, bằng $\frac{1}{2}\ln 2$.
10. $\int_0^{1/2} \frac{\ln(1+x)}{x}\,dx = \sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^2 2^n}$. Vì số hạng thứ $6$ là $\frac{1}{36 \cdot 64} \approx 4.3 \times 10^{-4} < 10^{-3}$, tổng $5$ số hạng đầu cho $\approx 0.4487$.
11. $\sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{(2k+1)(2k+1)!}$; với $x=1$, $3$ số hạng đầu cho $1 - \frac{1}{18} + \frac{1}{600} \approx 0.9461$.
12. Đạo hàm từng số hạng: $x^2 J_0'' + x J_0' = \sum_{k=1}^\infty \frac{(-1)^k (2k)^2}{(k!)^2 2^{2k}} x^{2k} = \sum_{k=1}^\infty \frac{(-1)^k}{((k-1)!)^2 2^{2k-2}} x^{2k} = -x^2 J_0(x)$ (đổi chỉ số $m = k - 1$).
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Bên trong khoảng hội tụ, chuỗi lũy thừa được đạo hàm và tích phân từng số hạng; bán kính không đổi.
- Mọi chuỗi lũy thừa là chuỗi Taylor của tổng của nó; khai triển là duy nhất.
- Từ chuỗi hình học: $\ln(1+x)$, $\arctan x$, $\sum nx^n=\tfrac x{(1-x)^2}$.
- Tích phân chuỗi cho giá trị của $\int e^{-x^2}$, $\int\tfrac{\sin x}x$ và hàm lỗi.
</div>
