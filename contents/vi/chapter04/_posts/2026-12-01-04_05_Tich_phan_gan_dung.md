---
layout: post
title: "Tích phân gần đúng"
chapter: '04'
order: 5
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Quy tắc điểm giữa, hình thang và Simpson; công thức chặn sai số theo bước chia và cách chọn số đoạn chia để đạt độ chính xác cho trước."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính tích phân gần đúng bằng quy tắc điểm giữa, hình thang và Simpson;
- dùng công thức chặn sai số để chọn số đoạn chia $n$;
- giải thích vì sao sai số hình thang giảm như $h^2$ còn Simpson giảm như $h^4$;
- tính AUC của đường cong ROC và hệ số Gini từ dữ liệu rời rạc.

</div>

## Vì sao cần bài này

$\int_0^1e^{-x^2}\,dx$ xuất hiện trong xác suất (phân phối chuẩn) nhưng không có nguyên hàm sơ cấp (bài 04_04). Nhiều khi hàm chỉ được biết qua một bảng số đo. Trong cả hai trường hợp, ta cần các công thức tính gần đúng và biết sai số lớn đến đâu.

## Ba quy tắc

Chia $[a,b]$ thành $n$ đoạn đều, bước $h=\dfrac{b-a}n$, $x_i=a+ih$, $y_i=f(x_i)$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các quy tắc cầu phương).**

- Điểm giữa: $M_n=h\sum_{i=1}^nf\!\left(\dfrac{x_{i-1}+x_i}2\right)$.
- Hình thang: $T_n=h\left(\dfrac{y_0}2+y_1+y_2+\dots+y_{n-1}+\dfrac{y_n}2\right)=\dfrac{L_n+R_n}2$.
- Simpson ($n$ chẵn): $S_n=\dfrac h3\bigl(y_0+4y_1+2y_2+4y_3+\dots+2y_{n-2}+4y_{n-1}+y_n\bigr)$.
</div>

Quy tắc hình thang thay đồ thị trên mỗi đoạn bằng một đoạn thẳng. Simpson thay đồ thị trên mỗi cặp đoạn $[x_{2k},x_{2k+2}]$ bằng parabol đi qua ba điểm.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Simpson đúng với đa thức bậc ba).** Với mọi đa thức $p$ bậc không quá 3,

$$\int_{-h}^{h}p(x)\,dx=\frac h3\bigl(p(-h)+4p(0)+p(h)\bigr).$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cả hai vế tuyến tính theo $p$, nên chỉ cần kiểm tra $p=1,x,x^2,x^3$. Với $p=1$: hai vế đều bằng $2h$. Với $p=x$ và $p=x^3$ (hàm lẻ): hai vế đều bằng 0. Với $p=x^2$: vế trái $\tfrac{2h^3}3$, vế phải $\tfrac h3(h^2+0+h^2)=\tfrac{2h^3}3$.
</div>

Simpson được xây để đúng với parabol, nhưng nhờ đối xứng nó đúng cả với bậc ba. Đó là lý do sai số của nó nhỏ hơn hẳn.

## Chặn sai số

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Sai số).** Giả sử $\lvert f\'\'\rvert\le K_2$ và $\lvert f^{(4)}\rvert\le K_4$ trên $[a,b]$. Khi đó

$$\lvert E_T\rvert\le\frac{K_2(b-a)h^2}{12},\qquad\lvert E_M\rvert\le\frac{K_2(b-a)h^2}{24},\qquad\lvert E_S\rvert\le\frac{K_4(b-a)h^4}{180},$$

với $E$ là hiệu giữa giá trị đúng và giá trị xấp xỉ.
</div>

Chứng minh dùng khai triển Taylor (chương 8), ta nhận kết quả. Hệ quả thực hành: gấp đôi $n$ thì sai số hình thang, điểm giữa giảm khoảng 4 lần, sai số Simpson giảm khoảng 16 lần.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính gần đúng $\int_0^1e^{-x^2}\,dx$ với $n=4$, $h=0.25$.

| $x_i$ | 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|---|
| $y_i=e^{-x_i^2}$ | 1 | 0.93941 | 0.77880 | 0.56978 | 0.36788 |

- $T_4=0.25\,(0.5+0.93941+0.77880+0.56978+0.18394)\approx0.742983$.
- $S_4=\dfrac{0.25}3\bigl(1+4\cdot0.93941+2\cdot0.77880+4\cdot0.56978+0.36788\bigr)\approx0.746853$.

Giá trị đúng $0.746824$. So sánh sai số:

| $n$ | $T_n$ | $M_n$ | $S_n$ |
|---|---|---|---|
| 4 | $-3.8\cdot10^{-3}$ | $+1.9\cdot10^{-3}$ | $+3.1\cdot10^{-5}$ |
| 8 | $-9.6\cdot10^{-4}$ | $+4.8\cdot10^{-4}$ | $+2.0\cdot10^{-6}$ |

(Bảng ghi giá trị xấp xỉ trừ giá trị đúng.) Gấp đôi $n$: hình thang giảm 4 lần, Simpson giảm 16 lần. Sai số điểm giữa bằng khoảng một nửa sai số hình thang, ngược dấu.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chọn $n$).** Cần bao nhiêu đoạn để tính $\ln2=\int_1^2\dfrac{dx}x$ với sai số dưới $10^{-4}$?

$f\'\'=\dfrac2{x^3}\le2$ trên $[1,2]$. Hình thang: $\lvert E_T\rvert\le\dfrac{2\cdot1\cdot h^2}{12}=\dfrac1{6n^2}<10^{-4}$ khi $n^2>1667$, tức $n\ge41$.

$f^{(4)}=\dfrac{24}{x^5}\le24$. Simpson: $\lvert E_S\rvert\le\dfrac{24}{180n^4}=\dfrac2{15n^4}<10^{-4}$ khi $n^4>1334$, tức $n\ge7$; $n$ phải chẵn nên $n=8$.
</div>

{% include interactive-frame.html path="interactives/chapter04/numerical-integration.html" title="So sánh các công thức gần đúng" description="Trái, giữa, hình thang, Simpson và sai số theo n trên thang log–log." height="680px" %}

## Ứng dụng

**Học máy: AUC của đường cong ROC.** Một bộ phân loại cho các điểm (tỉ lệ dương tính giả, tỉ lệ dương tính thật): $(0,0)$, $(0.1,0.5)$, $(0.3,0.75)$, $(0.6,0.9)$, $(1,1)$. Các bước không đều, nên dùng hình thang trên từng đoạn:

$$\text{AUC}=0.1\cdot\tfrac{0+0.5}2+0.2\cdot\tfrac{0.5+0.75}2+0.3\cdot\tfrac{0.75+0.9}2+0.4\cdot\tfrac{0.9+1}2=0.7775 .$$

Bộ phân loại đoán ngẫu nhiên có AUC $0.5$, bộ phân loại hoàn hảo có AUC $1$. Đây cũng là cách `sklearn.metrics.auc` tính.

**Kinh tế: hệ số Gini.** Đường cong Lorenz $L(p)$ cho biết $p\%$ dân nghèo nhất nắm bao nhiêu phần thu nhập. Hệ số Gini là $G=1-2\int_0^1L(p)\,dp$. Với số liệu $L(0)=0$, $L(0.2)=0.05$, $L(0.4)=0.15$, $L(0.6)=0.30$, $L(0.8)=0.52$, $L(1)=1$, quy tắc hình thang với $h=0.2$ cho

$$\int_0^1L\approx0.2\left(\tfrac{0+1}2+0.05+0.15+0.30+0.52\right)=0.304,\qquad G\approx1-0.608=0.392 .$$

**Vật lý.** Với bảng vận tốc ở bài 04_01, quy tắc hình thang cho quãng đường $T_5=\dfrac{L_5+R_5}2=520$ m.

## Bài tập

**Cơ bản.**

1. Tính $T_4$ và $S_4$ cho $\int_0^2x^3\,dx$. So với giá trị đúng 4.
2. Tính $T_4$ và $S_4$ cho $\int_0^\pi\sin x\,dx$. So với giá trị đúng 2.

<details markdown="1">
<summary>Đáp án</summary>

1. $h=0.5$, $y=0,\ 0.125,\ 1,\ 3.375,\ 8$. $T_4=0.5(0+0.125+1+3.375+4)=4.25$. $S_4=\tfrac{0.5}3(0+0.5+2+13.5+8)=4$: đúng tuyệt đối, theo định lý 1.
2. $T_4\approx1.8961$, $S_4\approx2.0046$.

</details>

**Trung bình.**

3. Cần $n$ bao nhiêu để quy tắc hình thang tính $\int_0^1e^{-x^2}\,dx$ với sai số dưới $10^{-6}$? (Dùng $\lvert f\'\'\rvert=\lvert(4x^2-2)e^{-x^2}\rvert\le2$ trên $[0,1]$.)
4. Chứng minh $T_n=\dfrac{L_n+R_n}2$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\dfrac{2h^2}{12}=\dfrac1{6n^2}<10^{-6}$ khi $n\ge409$.
4. $L_n=h(y_0+\dots+y_{n-1})$, $R_n=h(y_1+\dots+y_n)$. Trung bình cộng cho $h\bigl(\tfrac{y_0}2+y_1+\dots+y_{n-1}+\tfrac{y_n}2\bigr)$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh nếu $f$ lồi trên $[a,b]$ thì $T_n\ge\int_a^bf$ (hình thang ước lượng thừa).
6. Chứng minh $S_{2n}=\dfrac{T_n+2M_n}3$ và kiểm tra bằng số với $\int_0^1e^{-x^2}\,dx$, $n=4$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Hàm lồi nằm dưới dây cung (bài 03_02), nên trên mỗi đoạn diện tích dưới đồ thị không vượt diện tích hình thang.
6. Trên đoạn $[x_{i-1},x_i]$ với điểm giữa $m_i$, bước của $S_{2n}$ là $h/2$: $\tfrac{h}{6}\bigl(y_{i-1}+4f(m_i)+y_i\bigr)=\tfrac13\cdot\tfrac h2(y_{i-1}+y_i)+\tfrac23\cdot hf(m_i)$. Cộng lại. Bằng số: $\tfrac{0.742984+2\cdot0.748747}3\approx0.746826=S_8$.
{: start="5"}

</details>

## Bài tập tổng hợp Demidovich (Chương 4)

Tuyển chọn $10$ bài tập Tích phân xác định cơ bản và Tổng Riemann từ Demidovich (Chương 5, §1–§6):

1. Tính $\lim_{n\to\infty}\dfrac{1^2 + 2^2 + \dots + n^2}{n^3}$ bằng tổng tích phân.
2. Tính $\lim_{n\to\infty}\dfrac{1}{n}\sum_{k=1}^n \sin\dfrac{k\pi}{n}$.
3. Tính đạo hàm $F'(x)$ với $F(x) = \int_0^{x^2} e^{-t^2}\,dt$.
4. Tính $\lim_{x\to 0}\dfrac{\int_0^x \sin(t^2)\,dt}{x^3}$.
5. Tính $\int_0^{\pi/2}\dfrac{\sin x}{\sin x + \cos x}\,dx$.
6. Tính $\int_{-a}^a x^3 \cos^2 x\,dx$.
7. Tính $\int_0^1 \lvert 2x - 1\rvert\,dx$.
8. Tìm giá trị trung bình của $f(x) = \sin^2 x$ trên $[0, \pi]$.
9. Dùng định lý giá trị trung bình ước lượng $\int_0^1 \dfrac{dx}{1 + x^4}$.
10. Tính $\int_1^e \dfrac{\ln x}{x}\,dx$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 4)</summary>

1. $\int_0^1 x^2\,dx = \dfrac{1}{3}$.
2. $\int_0^1 \sin(\pi x)\,dx = \dfrac{2}{\pi}$.
3. $2x e^{-x^4}$.
4. Dùng L'Hôpital: $\lim_{x\to 0}\dfrac{\sin(x^2)}{3x^2} = \dfrac{1}{3}$.
5. Đổi biến $x = \tfrac{\pi}{2} - t \implies I = \tfrac{1}{2}\int_0^{\pi/2} 1\,dx = \dfrac{\pi}{4}$.
6. Hàm lẻ trên miền đối xứng $\implies 0$.
7. $\int_0^{1/2}(1-2x)\,dx + \int_{1/2}^1(2x-1)\,dx = \dfrac{1}{2}$.
8. $\dfrac{1}{\pi}\int_0^\pi \sin^2 x\,dx = \dfrac{1}{2}$.
9. Do $\tfrac{1}{2} \le \tfrac{1}{1+x^4} \le 1$ trên $[0, 1]$, tích phân nằm trong $\left[\tfrac{1}{2}, 1\right]$.
10. $\left[\tfrac{1}{2}(\ln x)^2\right]_1^e = \dfrac{1}{2}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hình thang: $T_n=h\bigl(\tfrac{y_0}2+y_1+\dots+\tfrac{y_n}2\bigr)$; điểm giữa: $M_n$; Simpson ($n$ chẵn): hệ số $1,4,2,4,\dots,4,1$ nhân $h/3$.
- Sai số: $T$ và $M$ cỡ $h^2$ (cần chặn $f\'\'$), Simpson cỡ $h^4$ (cần chặn $f^{(4)}$) và đúng với đa thức bậc ba.
- Gấp đôi $n$: sai số $T$, $M$ giảm 4 lần, sai số Simpson giảm 16 lần.
- Dữ liệu rời rạc, bước không đều (ROC, Lorenz): dùng hình thang trên từng đoạn.
</div>
