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

- giải thích trực giác hình học của họ nguyên hàm và vai trò của điều kiện "trên một khoảng";
- định nghĩa nguyên hàm và chứng minh hai nguyên hàm trên một khoảng sai khác nhau một hằng số;
- dùng bảng nguyên hàm cơ bản, tính tuyến tính và quy tắc $\int f(ax+b)\,dx$;
- kiểm tra kết quả bằng cách lấy đạo hàm;
- giải bài toán giá trị ban đầu: tìm vị trí từ gia tốc, doanh thu từ doanh thu biên.

</div>

## 1. Bài toán mở đầu: Khôi phục quỹ đạo từ gia tốc

Một quả bóng được ném thẳng đứng lên từ mặt đất với vận tốc ban đầu $20\text{ m/s}$, chịu gia tốc trọng trường $a(t) = -9.8\text{ m/s}^2$.

Công thức Newton–Leibniz ở bài 04_03 giúp ta tính hiệu giá trị $G(b) - G(a)$ nếu đã biết một nguyên hàm $G$. Nhưng ở đây, ta muốn biết **công thức độ cao $s(t)$ tại mọi thời điểm $t$** để tìm thời điểm bóng lên cao nhất.

Bài toán này đòi hỏi phải **đi ngược từ đạo hàm về hàm gốc**: từ gia tốc $a(t)$ tìm vận tốc $v(t)$, rồi từ vận tốc $v(t)$ tìm vị trí $s(t)$. Bài học này xây dựng nền tảng lý thuyết, "bảng tra" cơ bản và các quy tắc nền cho quá trình đó (các kỹ thuật đổi biến, từng phần mạnh hơn sẽ học ở Chương 5).

## 2. Trực giác hình học: Họ các đường cong song song

![Họ nguyên hàm F(x) = x^2 + C]({{ site.baseurl }}/img/chapter04/04_04_antiderivative_family.svg)
*Các nguyên hàm $x^2 + C$ chỉ khác nhau một hằng số dịch chuyển theo phương thẳng đứng và có cùng hệ số góc tiếp tuyến tại mọi $x$.*

Biết đạo hàm $F\'(x) = f(x)$ có nghĩa là tại mỗi hoành độ $x$, ta biết **độ dốc tiếp tuyến** của đồ thị $y = F(x)$.

Hãy tưởng tượng ta vẽ được một đường cong $y = F(x)$ khớp với mọi độ dốc đó. Nếu ta dịch chuyển toàn bộ đường cong này lên hoặc xuống theo phương thẳng đứng một đoạn $C$ bất kỳ để được $y = F(x) + C$, thì độ dốc tiếp tuyến tại mọi điểm $x$ **không hề thay đổi**.

Do đó, phép lấy nguyên hàm không trả về một đường cong đơn lẻ, mà trả về một **họ vô hạn các đường cong song song theo phương $Oy$** (sai khác nhau một hằng số $C$). Việc cho thêm một *điều kiện ban đầu* $(x_0, y_0)$ chính là chọn ra **duy nhất một đường cong** trong họ đó đi qua điểm $(x_0, y_0)$.


### Video ngắn: Nguyên hàm và họ đường cong song song

{% include reel.html src="calc-0404-antiderivative-family.mp4" caption="Nguyên hàm, họ đường cong song song, miền rời rạc và bài toán giá trị đầu." %}

{% include reel.html src="calc-0404-antiderivative-ivp.mp4" subtitle="calc-0404-antiderivative-ivp.vtt" caption="Ý nghĩa hình học của +C, bẫy miền rời rạc với 1/x, 5 công thức nguyên hàm lõi, 3 bước giải bài toán giá trị đầu (IVP) và mẹo đạo hàm ngược (video có lời thuyết minh, khoảng 3 phút 3 giây)." %}

## 3. Khám phá quy luật: Hằng số $C$ và cái bẫy miền không liên thông

Xét hai tình huống đối chiếu sau:

| Hàm gốc $f(x)$ | Miền xác định xét | Các nguyên hàm thử nghiệm | Nhận xét |
|---|---|---|---|
| $f(x) = 2x$ | Khoảng $\mathbb{R}$ | $F_1(x) = x^2$, $F_2(x) = x^2 + 3$, $F_3(x) = x^2 - 5$ | Đều có đạo hàm $2x$; hiệu hai hàm luôn là **một hằng số duy nhất** |
| $g(x) = \dfrac{1}{x}$ | $\mathbb{R}\setminus\{0\} = (-\infty, 0) \cup (0, \infty)$ | $G_1(x) = \ln\lvert x\rvert$; $G_2(x) = \begin{cases} \ln x & x>0 \\ \ln(-x) + 5 & x<0 \end{cases}$ | Đều có đạo hàm $\dfrac{1}{x}$ với mọi $x \ne 0$, nhưng $G_2(x) - G_1(x)$ không là hằng số chung! |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Làm thế nào để kiểm tra chắc chắn một công thức nguyên hàm $\int f(x)\,dx = F(x) + C$ là đúng hay sai?
2. Tại sao trong bảng nguyên hàm ta luôn phải cộng thêm $+ C$?
3. Vì sao ở hàm $g(x) = \dfrac{1}{x}$, hiệu $G_2(x) - G_1(x)$ có thể bằng $0$ ở bên phải số $0$ nhưng lại bằng $5$ ở bên trái số $0$?

<details markdown="1">
<summary>Gợi ý phân tích khám phá</summary>

1. Chỉ cần lấy đạo hàm của $F(x)$: nếu $F\'(x) = f(x)$ trên khoảng đang xét thì công thức đúng.
2. Vì đạo hàm của mọi hằng số bằng $0$, nên $F(x) + C$ luôn là nguyên hàm của $f(x)$ với mọi $C \in \mathbb{R}$.
3. Vì miền $\mathbb{R}\setminus\{0\}$ bị **đứt đôi** tại $x = 0$, không phải là một khoảng liên thông! Định lý Lagrange không bắc cầu qua được điểm đứt $x = 0$, nên mỗi nhánh có thể tự chọn một hằng số dịch chuyển riêng.

</details>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nguyên hàm, tích phân bất định).** Hàm $F$ là một nguyên hàm của $f$ trên khoảng $I$ nếu $F\'(x)=f(x)$ với mọi $x\in I$. Tập tất cả nguyên hàm của $f$ trên $I$ ký hiệu là

$$\int f(x)\,dx=F(x)+C,$$

gọi là tích phân bất định của $f$; $C$ là hằng số tuỳ ý.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính duy nhất sai khác hằng số trên một khoảng).** Nếu $F$ và $G$ đều là nguyên hàm của $f$ trên một khoảng $I$ thì $G=F+C$ với hằng số $C$ nào đó.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cần $I$ là một khoảng.** Trên $\mathbb R\setminus\lbrace0\rbrace$, hàm $F(x)=\ln\lvert x\rvert$ với $x>0$ và $F(x)=\ln\lvert x\rvert+5$ với $x<0$ vẫn có $F\'=1/x$, nhưng không có dạng $\ln\lvert x\rvert+C$ với một hằng số chung. Khi viết $\int\frac{dx}x=\ln\lvert x\rvert+C$, ta hiểu là trên từng khoảng $(0,\infty)$ hoặc $(-\infty,0)$.
</div>

### Bảng nguyên hàm cơ bản

Mỗi dòng dưới đây đều kiểm tra trực tiếp được bằng cách lấy đạo hàm vế phải.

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

## 5. Chứng minh và bản chất toán học: Tại sao lại thế?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Đặt $H = G - F$. Trên khoảng $I$, ta có $H\' = G\' - F\' = f - f = 0$. Với hai điểm bất kỳ $x_1 < x_2$ trong khoảng $I$, định lý giá trị trung bình Lagrange (bài 02_05) cho:

$$H(x_2) - H(x_1) = H\'(c)(x_2 - x_1) = 0 \cdot (x_2 - x_1) = 0.$$

Vậy $H(x_2) = H(x_1)$ với mọi $x_1, x_2 \in I$, tức $G - F$ là hằng số trên $I$.

**Chứng minh Định lý 2.** Quy tắc tuyến tính suy ra trực tiếp từ tính tuyến tính của đạo hàm. Quy tắc (2) kiểm tra bằng quy tắc chuỗi:

$$\bigl(\tfrac1aF(ax+b)\bigr)\'=\tfrac1aF\'(ax+b)\cdot a=f(ax+b).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Vận dụng bảng nguyên hàm và quy tắc đơn giản).**

- $\int\left(3x^2-\dfrac4x+e^x\right)dx=x^3-4\ln\lvert x\rvert+e^x+C$.
- $\int\dfrac{(x+1)^2}{\sqrt x}\,dx=\int\bigl(x^{3/2}+2x^{1/2}+x^{-1/2}\bigr)dx=\tfrac25x^{5/2}+\tfrac43x^{3/2}+2x^{1/2}+C$.
- $\int\tan^2x\,dx=\int\left(\dfrac1{\cos^2x}-1\right)dx=\tan x-x+C$.
- $\int\cos(3x+1)\,dx=\tfrac13\sin(3x+1)+C$ và $\int e^{-2x}\,dx=-\tfrac12e^{-2x}+C$.
</div>

### Bài toán giá trị ban đầu

Biết đạo hàm và một giá trị của hàm thì xác định được duy nhất một hàm trong họ: hằng số $C$ được chọn để khớp điều kiện.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tìm $f$ với $f\'(x)=6x-2$ và $f(1)=4$.

Lấy nguyên hàm: $f(x)=3x^2-2x+C$. Từ $f(1)=3-2+C=4$ được $C=3$. Vậy $f(x)=3x^2-2x+3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Giải bài toán mở đầu: Ném thẳng đứng).** Một quả bóng được ném lên từ mặt đất với vận tốc $20\text{ m/s}$; gia tốc $a(t)=-9.8\text{ m/s}^2$.

- $v(t)=\int a\,dt=-9.8t+C_1$; điều kiện $v(0)=20 \implies v(t)=20-9.8t$.
- $s(t)=\int v\,dt=20t-4.9t^2+C_2$; điều kiện $s(0)=0 \implies C_2=0$.

Bóng lên cao nhất khi $v(t)=0$, tức $t=\tfrac{20}{9.8}\approx2.04\text{ s}$, đạt độ cao cực đại $s=\tfrac{20^2}{2\cdot9.8}\approx20.4\text{ m}$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Không phải hàm nào cũng có nguyên hàm sơ cấp.** Các hàm $e^{-x^2}$, $\dfrac{\sin x}x$, $\sin(x^2)$, $\dfrac1{\ln x}$ đều liên tục nên chắc chắn *có* nguyên hàm (theo Định lý 1 bài 04_03), nhưng các nguyên hàm này không viết được bằng hữu hạn phép toán trên các hàm sơ cấp. Khi đó ta dùng tích phân gần đúng (bài 04_05) hoặc chuỗi lũy thừa (Chương 8).
</div>

## 6. Ứng dụng

Từ ý nghĩa "khôi phục hàm gốc từ tốc độ biến thiên", nguyên hàm xuất hiện khắp nơi trong khoa học dữ liệu, kinh tế và vật lý:

### Nhóm A – Vật lý (Bài toán động lực học ngược)

Như ở Ví dụ 3: từ gia tốc $\to$ vận tốc $\to$ vị trí, mỗi bước là một lần lấy nguyên hàm kết hợp với một điều kiện ban đầu ($v(0)$ và $s(0)$) để chốt lại đúng một quỹ đạo vật lý.

### Nhóm B – Kinh tế & Học máy

- **Kinh tế (Từ doanh thu biên đến hàm cầu):** Doanh thu biên của một sản phẩm là $R\'(q)=100-0.4q$ (nghìn đồng), với $R(0)=0$. Lấy nguyên hàm được doanh thu $R(q)=100q-0.2q^2$, từ đó suy ra giá bán tương ứng $p=\dfrac{R(q)}{q}=100-0.2q$: tích phân doanh thu biên cho lại đúng hàm cầu.
- **Học máy (Softplus là nguyên hàm của Sigmoid):** Hàm sigmoid $\sigma(x)=\dfrac{1}{1+e^{-x}}=\dfrac{e^x}{1+e^x}$ đóng vai trò quan trọng trong phân loại nhị phân. Vì $\bigl(\ln(1+e^x)\bigr)\'=\dfrac{e^x}{1+e^x}$, ta có:

  $$\int\sigma(x)\,dx=\ln(1+e^x)+C .$$

  Hàm $\ln(1+e^x)$ gọi là **softplus**, một hàm kích hoạt trơn (khả vi mọi nơi) xấp xỉ gần với hàm ReLU $\max(0, x)$.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int\left(5x^4-3\sqrt x+\dfrac2x\right)dx$.
2. Tính $\int(2\sin x+3\cos x)\,dx$ và $\int\dfrac{dx}{2x+5}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $x^5-2x^{3/2}+2\ln\lvert x\rvert+C$.
2. $-2\cos x+3\sin x+C$; $\tfrac12\ln\lvert2x+5\rvert+C$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\int\dfrac{dx}{x^2(1+x^2)}$ (gợi ý: $\dfrac1{x^2(1+x^2)}=\dfrac1{x^2}-\dfrac1{1+x^2}$).
4. Tính $\int\sin^2x\,dx$ bằng công thức hạ bậc.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $-\dfrac1x-\arctan x+C$.
4. $\sin^2x=\dfrac{1-\cos2x}2$, nên $\int\sin^2x\,dx=\dfrac x2-\dfrac{\sin2x}4+C$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tìm $f$ biết $f\'\'(x)=12x$, $f\'(0)=-2$, $f(0)=1$.
6. Tìm $F$ xác định trên $\mathbb R\setminus\lbrace0\rbrace$ với $F\'(x)=\dfrac1x$, $F(1)=0$ và $F(-1)=5$. Vì sao điều này không mâu thuẫn với Định lý 1?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $f\'(x)=6x^2-2$, $f(x)=2x^3-2x+1$.
6. $F(x)=\ln x$ với $x>0$ và $F(x)=\ln(-x)+5$ với $x<0$. Định lý 1 chỉ áp dụng trên một khoảng; miền này gồm hai khoảng rời nhau, mỗi khoảng có hằng số riêng.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một bạn viết $\int \dfrac{dx}{x} = \ln x + C$ (quên dấu giá trị tuyệt đối) rồi dùng kết quả này để tìm nguyên hàm trên khoảng $(-\infty, 0)$. Lỗi sai ở đâu và công thức đúng trên $(-\infty, 0)$ là gì?
8. *(Tư duy kiểm chứng)* Ba bạn cùng tính $\int \sin x\cos x\,dx$ theo ba cách khác nhau và ra ba đáp án: bạn A ra $\dfrac{1}{2}\sin^2 x + C$, bạn B ra $-\dfrac{1}{2}\cos^2 x + C$, bạn C ra $-\dfrac{1}{4}\cos 2x + C$. Ai đúng, ai sai? Giải thích.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Trên $(-\infty, 0)$, $x < 0$ nên $\ln x$ không xác định! Khi viết $\ln\lvert x\rvert + C$, với $x < 0$ ta có $\lvert x\rvert = -x$, và $(\ln(-x))\' = \dfrac{-1}{-x} = \dfrac{1}{x}$.
8. **Cả ba bạn đều đúng!** Vì đạo hàm của cả ba hàm đều bằng $\sin x\cos x$. Chúng chỉ sai khác nhau một hằng số: $\dfrac{1}{2}\sin^2 x - \left(-\dfrac{1}{2}\cos^2 x\right) = \dfrac{1}{2}$, và $-\dfrac{1}{4}\cos 2x = \dfrac{1}{2}\sin^2 x - \dfrac{1}{4}$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Trong giải tích có một sự bất đối xứng thú vị: đạo hàm của *mọi* hàm sơ cấp luôn là một hàm sơ cấp (làm theo thuật toán cơ học), nhưng nguyên hàm của một hàm sơ cấp rất thường **không** phải hàm sơ cấp (như $e^{-x^2}$, $\dfrac{\sin x}{x}$). Hãy tìm hiểu về **Định lý Liouville (trong đại số vi phân)** để biết vì sao toán học chứng minh được rằng $e^{-x^2}$ không bao giờ có nguyên hàm sơ cấp!
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Định lý Liouville (1835) phát biểu rằng nếu $f(x)e^{g(x)}$ có nguyên hàm sơ cấp (với $f, g$ là hàm hữu tỉ, $g$ khác hằng) thì tồn tại hàm hữu tỉ $R(x)$ sao cho $R\'(x) + R(x)g\'(x) = f(x)$. Với $e^{-x^2}$, phương trình $R\'(x) - 2xR(x) = 1$ vô nghiệm trong tập hàm hữu tỉ (so sánh bậc hoặc cực điểm ở vô cùng sẽ dẫn đến mâu thuẫn).
{: start="9"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

10. Tính $\displaystyle\int \frac{(1+\sqrt{x})^3}{\sqrt{x}}\,dx$ ($x>0$).
11. Tính $\displaystyle\int \frac{dx}{\sin^2 x\cos^2 x}$.
12. Tính $\displaystyle\int \frac{x^4}{1+x^2}\,dx$.
13. Tính $\displaystyle\int \frac{e^{3x}+1}{e^x+1}\,dx$.
14. Tính $\displaystyle\int \cos^4 x\,dx$ bằng công thức hạ bậc.
15. Tìm đường cong $y=f(x)$ đi qua điểm $(1,2)$ biết hệ số góc tiếp tuyến tại mọi điểm có $x>0$ bằng $3\sqrt{x}-\dfrac{2}{x^2}$.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

10. Khai triển tử: $\int\big(x^{-1/2}+3+3x^{1/2}+x\big)\,dx = 2\sqrt{x}+3x+2x^{3/2}+\dfrac{x^2}{2}+C = \dfrac{1}{2}(1+\sqrt{x})^4+C_1$.
11. Dùng $1=\sin^2 x+\cos^2 x$: $\int\left(\dfrac{1}{\cos^2 x}+\dfrac{1}{\sin^2 x}\right)dx = \tan x - \cot x + C = -2\cot 2x + C$.
12. Chia đa thức: $\dfrac{x^4}{1+x^2}=x^2-1+\dfrac{1}{1+x^2}$, suy ra nguyên hàm là $\dfrac{x^3}{3}-x+\arctan x+C$.
13. Phân tích $e^{3x}+1=(e^x+1)(e^{2x}-e^x+1)$, nên tích phân bằng $\int(e^{2x}-e^x+1)\,dx=\dfrac{1}{2}e^{2x}-e^x+x+C$.
14. $\cos^4 x = \left(\dfrac{1+\cos 2x}{2}\right)^2 = \dfrac{3}{8}+\dfrac{1}{2}\cos 2x+\dfrac{1}{8}\cos 4x$, suy ra $\dfrac{3}{8}x+\dfrac{1}{4}\sin 2x+\dfrac{1}{32}\sin 4x+C$.
15. $f(x)=\int\left(3x^{1/2}-2x^{-2}\right)dx=2x^{3/2}+\dfrac{2}{x}+C$. Từ $f(1)=2$ suy ra $C=-2$, vậy $f(x)=2x^{3/2}+\dfrac{2}{x}-2$.
{: start="10"}

</details>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bản chất hình học:** $F$ là nguyên hàm của $f$ trên khoảng $I$ nếu $F\' = f$; họ nguyên hàm $F(x) + C$ là một họ đường cong song song theo phương $Oy$.
- **Vai trò của "một khoảng":** Mọi nguyên hàm trên *cùng một khoảng* chỉ sai khác một hằng số $C$. Nếu miền bị ngắt quãng (như $\mathbb{R}\setminus\{0\}$), mỗi nhánh có hằng số riêng.
- **Công cụ nền tảng:** Nắm vững bảng nguyên hàm cơ bản, quy tắc tuyến tính, quy tắc $\int f(ax+b)\,dx = \frac{1}{a}F(ax+b)+C$, và luôn kiểm tra ngược lại bằng cách lấy đạo hàm.
- **Bài toán giá trị ban đầu & giới hạn sơ cấp:** Dùng điều kiện ban đầu để xác định $C$; ghi nhớ rằng nhiều hàm liên tục (như $e^{-x^2}$) có nguyên hàm nhưng không biểu diễn được bằng hàm sơ cấp.
</div>
