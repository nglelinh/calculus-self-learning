---
layout: post
title: "Tích phân kép trên hình chữ nhật và định lý Fubini"
chapter: '13'
order: 1
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Tổng Riemann hai chiều, tích phân kép là thể tích dưới mặt, định lý Fubini cho hàm liên tục có chứng minh và phản ví dụ khi hàm không khả tích; giá trị trung bình và tổng điện tích."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích tích phân kép qua tổng Riemann hai chiều và ý nghĩa thể tích dưới mặt cong;
- phát biểu, chứng minh định lý Fubini cho hàm liên tục trên hình chữ nhật;
- chọn thứ tự lấy tích phân $dx\,dy$ hay $dy\,dx$ để tính toán đơn giản nhất;
- nhận biết khi nào định lý Fubini không áp dụng được.

</div>

## 1. Bài toán mở đầu: Tính lượng mưa trên cả một vùng chữ nhật

Tích phân một biến cộng các giá trị dọc theo một đoạn thẳng. Nhưng nhiều đại lượng thực tế phân bố trên một **mặt phẳng hai chiều**:
- Lượng mưa $p(x, y)$ (mm) thay đổi theo kinh độ và vĩ độ trên một cánh đồng hình chữ nhật $R = [a, b] \times [c, d]$.
- Khối lượng của một tấm kim loại mỏng có mật độ thay đổi $\rho(x, y)$.

**Câu hỏi:** Nếu chia hình chữ nhật $R$ thành hàng nghìn ô vuông nhỏ để cộng tổng lượng nước (tổng Riemann hai chiều), ta có công cụ nào để tính giới hạn đó bằng các tích phân một biến quen thuộc, và liệu việc cắt theo chiều dọc trước hay chiều ngang trước có cho cùng kết quả?

## 2. Trực giác hình học: Cắt lát ổ bánh mì theo hai hướng

![Định lý Fubini cắt lát thể tích trên hình chữ nhật]({{ site.baseurl }}/img/chapter13/13_01_double_integral_fubini.svg)
*Định lý Fubini: thể tích dưới mặt $z = f(x, y)$ tính bằng cách lấy diện tích lát cắt $A(x) = \int f(x, y)\,dy$ rồi tích phân theo $x$.*

Hãy hình dung một khối đặc nằm dưới mặt cong $z = f(x, y) \ge 0$ trên đáy hình chữ nhật $R = [a, b] \times [c, d]$. Để tính thể tích khối đó:
- **Cách 1 (Cắt lát vuông góc trục $Ox$):** Tại mỗi $x$ cố định, diện tích mặt cắt là $A(x) = \int_c^d f(x, y)\,dy$; sau đó cộng tất cả các lát từ $a$ đến $b$: $\int_a^b A(x)\,dx$.
- **Cách 2 (Cắt lát vuông góc trục $Oy$):** Tại mỗi $y$ cố định, diện tích mặt cắt là $B(y) = \int_a^b f(x, y)\,dx$; sau đó cộng tất cả các lát từ $c$ đến $d$: $\int_c^d B(y)\,dy$.

Cả hai cách đều đang đo thể tích của **cùng một khối vật thể**, nên kết quả phải bằng nhau!

{% include reel.html src="fubini-slicing.mp4" caption="Định lý Fubini bằng lát cắt: thể tích dưới z = x²y được xấp xỉ bằng các cột rồi cắt thành lát theo x hoặc theo y, cả hai cho cùng kết quả 4; ví dụ sin(x + y), giá trị trung bình, chọn thứ tự, miền tam giác, xác suất, nguyên lý Cavalieri và một phản ví dụ (video không lời, khoảng 3 phút 1 giây)." %}

{% include reel.html src="calc-1301-fubini-volume-slices.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Cắt lát thể tích dưới z = x²y theo hai thứ tự dy dx và dx dy cho cùng kết quả 16/3, định lý Fubini trên hình chữ nhật và mẹo tách biến nhanh khi f(x, y) = g(x)h(y) (khoảng 3 phút 4 giây)." %}

## 3. Định nghĩa và Định lý Fubini

<div class="textbook-definition" markdown="1">
**Định nghĩa (Tích phân kép).** Cho $f$ bị chặn trên hình chữ nhật $R=[a,b]\times[c,d]$. Chia $R$ thành các ô con $R_{ij}$ diện tích $\Delta A_{ij}$ và chọn điểm $(x_{ij}^*,y_{ij}^*)\in R_{ij}$. Nếu tổng Riemann hai chiều

$$\sum_{i,j}f(x_{ij}^*,y_{ij}^*)\,\Delta A_{ij}$$

hội tụ về một giới hạn duy nhất khi đường kính lớn nhất của các ô tiến tới $0$ (không phụ thuộc cách chọn điểm), giới hạn đó gọi là **tích phân kép** $\iint_R f\,dA$.
</div>

Mọi hàm liên tục trên hình chữ nhật đóng $R$ đều khả tích.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Fubini).** Nếu $f$ liên tục trên $R=[a,b]\times[c,d]$ thì tích phân kép bằng hai tích phân lặp:

$$\iint_Rf\,dA=\int_a^b\Big(\int_c^df(x,y)\,dy\Big)dx=\int_c^d\Big(\int_a^bf(x,y)\,dx\Big)dy.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $F(x)=\int_c^df(x,y)\,dy$; do $f$ liên tục đều trên tập đóng bị chặn $R$ nên $F$ liên tục. Cho $\varepsilon>0$, tồn tại $\delta>0$ để $\lvert f(p)-f(q)\rvert<\varepsilon$ khi $\lVert p-q\rVert<\delta$. Chia $[a,b]$ bởi các $x_i$ và $[c,d]$ bởi các $y_j$ sao cho mọi ô có đường kính $<\delta$, chọn điểm $(x_i^*,y_j^*)$. Với mỗi $i$:

$$\Big\lvert\sum_jf(x_i^*,y_j^*)\Delta y_j-F(x_i^*)\Big\rvert=\Big\lvert\sum_j\int_{y_{j-1}}^{y_j}\big(f(x_i^*,y_j^*)-f(x_i^*,y)\big)dy\Big\rvert\le\varepsilon(d-c).$$

Nhân với $\Delta x_i$ rồi cộng theo $i$: tổng Riemann kép sai khác $\sum_i F(x_i^*)\Delta x_i$ không quá $\varepsilon(d-c)(b-a)$. Cho lưới mịn dần, tổng Riemann kép tiến tới $\iint_R f\,dA$ còn $\sum_i F(x_i^*)\Delta x_i$ tiến tới $\int_a^b F(x)\,dx$. Vì $\varepsilon > 0$ tùy ý, hai tích phân bằng nhau. Thứ tự còn lại chứng minh tương tự.
</div>

## 4. Tính toán và Nghệ thuật chọn thứ tự

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hàm tách biến).** $\iint_{[0,2]\times[1,2]}x^2y\,dA=\Big(\int_0^2x^2dx\Big)\Big(\int_1^2y\,dy\Big)=\dfrac83\cdot\dfrac32=4$. Khi $f(x,y)=g(x)h(y)$ trên hình chữ nhật, tích phân kép tách thành tích hai tích phân một biến!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $\displaystyle\iint_{[0,\pi/2]^2}\sin(x+y)\,dA=\int_0^{\pi/2}\big[-\cos(x+y)\big]_{y=0}^{\pi/2}dx=\int_0^{\pi/2}(\cos x+\sin x)\,dx=2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chọn thứ tự cứu cả bài toán).** Tính $\iint_{[0,1]^2}xe^{xy}\,dA$.
- Lấy theo $y$ trước: $\int_0^1\big[e^{xy}\big]_{y=0}^{1}dx=\int_0^1(e^x-1)\,dx=e-2$ (chỉ $2$ dòng!).
- Nếu lấy theo $x$ trước: phải tích phân từng phần theo $x$, rồi sinh ra $\int \frac{e^y}{y}\,dy$ — hàm không có nguyên hàm sơ cấp!
</div>

## 5. Ứng dụng

**Giá trị trung bình của hàm trên miền phẳng.** Trung bình của $f$ trên $R$ là $\dfrac{1}{\text{diện tích } R}\iint_R f\,dA$. Nếu nhiệt độ trên tấm $[0,2]\times[1,2]$ là $x^2y$ độ thì nhiệt độ trung bình là $4/2 = 2$ độ.

**Vật lý (Tổng điện tích & Lượng mưa).** Với mật độ điện tích mặt $\sigma(x,y)$ trên tấm $R$, tổng điện tích là $\iint_R\sigma\,dA$; với lượng mưa $p(x,y)$ (mm) trên một vùng, tổng lượng nước là $\iint_R p\,dA$.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\iint_{[0,1]\times[0,2]}(x+y)\,dA$.
2. Tính $\iint_{[0,1]^2}xy^2\,dA$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\int_0^1(2x+2)\,dx=3$.
2. $\tfrac12\cdot\tfrac13=\tfrac16$.

</details>

**Tầng 2 – Hiểu bản chất (Computational & Conceptual).**

3. Tính $\iint_{[1,2]\times[0,1]}ye^{xy}\,dA$ (chọn thứ tự lấy tích phân hợp lý).
4. Tính thể tích khối dưới mặt $z=4-x^2-y^2$ trên hình vuông $[0,1]^2$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Lấy theo $x$ trước: $\int_0^1(e^{2y}-e^y)\,dy=\tfrac{e^2-1}2-(e-1)=\tfrac{(e-1)^2}2\approx 1.476$.
4. $4-\tfrac13-\tfrac13=\tfrac{10}3$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Với $f=\dfrac{x^2-y^2}{(x^2+y^2)^2}$ trên $[0,1]^2$, chứng minh hai tích phân lặp bằng $\pi/4$ và $-\pi/4$. Vì sao điều này không mâu thuẫn với định lý Fubini?
6. Chứng minh $\iint_{[a,b]\times[c,d]}g(x)h(y)\,dA=\int_a^bg\,dx\cdot\int_c^dh\,dy$ với $g$, $h$ liên tục.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\int_0^1f\,dy=\big[\tfrac{y}{x^2+y^2}\big]_0^1=\tfrac1{1+x^2}$, rồi $\int_0^1\tfrac{dx}{1+x^2}=\tfrac\pi4$; đổi vai trò $x,y$ được $-\tfrac\pi4$. Hàm không bị chặn gần $(0,0)$ (nên không liên tục trên $[0,1]^2$, và $\iint\lvert f\rvert\,dA = \infty$).
6. Theo Fubini, tích phân trong $\int_c^dg(x)h(y)\,dy=g(x)\int_c^dh(y)\,dy$, rồi đưa hằng số $\int_c^dh$ ra ngoài tích phân theo $x$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Khi đối mặt với một tích phân kép $\iint_{[a,b]\times[c,d]} f(x,y)\,dA$, dấu hiệu nào trên biểu thức $f(x,y)$ gợi ý bạn nên chọn tích phân theo $x$ trước hay $y$ trước? (Thử đối chiếu $\frac{x}{(x^2+y)^2}$ và $x e^{xy}$.)
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Ưu tiên biến nào xuất hiện đơn giản hơn (ví dụ chỉ ở bậc $1$ hoặc đứng làm thừa số vi phân cho hàm hợp của biến kia): với $x e^{xy}$, $x$ chỉ ở mũ nếu lấy theo $y$ trước ($d(xy)=x\,dy$); với $\frac{x}{(x^2+y)^2}$, $x\,dx = \frac{1}{2}d(x^2+y)$ nên lấy theo $x$ trước!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong bài tập 11 Demidovich bên dưới, ta tính một tích phân một biến *rất khó* $\int_0^1 \frac{x-1}{\ln x}\,dx$ bằng cách viết ngược nó thành một tích phân kép $\int_0^1\int_0^1 x^y\,dy\,dx$ rồi đảo thứ tự! Hãy giải thích cơ chế của mẹo "nâng chiều" (Feynman's trick / Fubini) này.
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tính $\iint_{[0,1]\times[1,2]}\dfrac{x}{(x^2+y)^2}\,dA$ bằng cách chọn thứ tự tích phân thuận tiện.
10. Tính $\iint_{[0,\pi/2]^2}\cos(x+y)\,dA$.
11. Tính $\iint_{[1,2]\times[1,3]}\dfrac{dA}{(x+y)^2}$.
12. Tính $\iint_{[0,1]^2}\dfrac{x^2}{1+y^2}\,dA$.
13. Bằng cách viết $\dfrac{x-1}{\ln x}=\int_0^1 x^y\,dy$ với $x\in(0,1)$ và áp dụng định lý Fubini, hãy tính $\int_0^1\dfrac{x-1}{\ln x}\,dx$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. Lấy theo $x$ trước: $\tfrac12\ln\tfrac43$.
10. $0$.
11. $\ln\tfrac65$.
12. $\tfrac13\cdot\tfrac\pi4=\tfrac\pi{12}$.
13. $\int_0^1\int_0^1 x^y\,dx\,dy=\int_0^1\tfrac{1}{y+1}\,dy=\ln 2$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tích phân kép:** giới hạn tổng Riemann hai chiều; với $f\ge 0$ là thể tích dưới mặt cong.
- **Định lý Fubini:** với $f$ liên tục trên hình chữ nhật, tích phân kép bằng hai tích phân lặp theo thứ tự bất kỳ.
- **Chiến lược:** chọn thứ tự giúp tích phân lớp trong dễ lấy nguyên hàm; nếu $f$ không khả tích tuyệt đối ($\iint\lvert f\rvert = \infty$), Fubini có thể sai.
</div>
