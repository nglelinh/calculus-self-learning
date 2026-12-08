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

- định nghĩa tích phân kép bằng tổng Riemann và hiểu nó là thể tích dưới mặt;
- tính tích phân kép bằng hai tích phân lặp (định lý Fubini) và chứng minh định lý cho hàm liên tục;
- chọn thứ tự lấy tích phân cho dễ tính.

</div>

## Vì sao cần bài này

Tích phân một biến cộng các giá trị dọc một đoạn. Nhiều đại lượng phân bố trên một vùng phẳng: khối lượng tấm kim loại có mật độ thay đổi, lượng mưa trên một tỉnh, xác suất của cặp biến ngẫu nhiên. Tích phân kép cộng chúng lại, và định lý Fubini đưa việc tính về hai tích phân một biến quen thuộc.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Cho $f$ bị chặn trên hình chữ nhật $R=[a,b]\times[c,d]$. Chia $R$ thành các ô $R_{ij}$ diện tích $\Delta A_{ij}$ và chọn điểm $(x_{ij}^*,y_{ij}^*)\in R_{ij}$. Nếu tổng Riemann

$$\sum_{i,j}f(x_{ij}^*,y_{ij}^*)\,\Delta A_{ij}$$

có giới hạn khi đường kính lớn nhất của các ô tiến tới 0, không phụ thuộc cách chọn điểm, giới hạn đó là **tích phân kép** $\iint_Rf\,dA$.
</div>

Nếu $f\ge0$, mỗi số hạng là thể tích một cột hộp nhỏ, nên $\iint_Rf\,dA$ là thể tích khối dưới mặt $z=f(x,y)$. Mọi hàm liên tục trên $R$ đều khả tích (chứng minh như một biến, dùng tính liên tục đều).

## Định lý Fubini

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Fubini).** Nếu $f$ liên tục trên $R=[a,b]\times[c,d]$ thì

$$\iint_Rf\,dA=\int_a^b\Big(\int_c^df(x,y)\,dy\Big)dx=\int_c^d\Big(\int_a^bf(x,y)\,dx\Big)dy.$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $F(x)=\int_c^df(x,y)\,dy$; $F$ liên tục vì $f$ liên tục đều. Cho $\varepsilon>0$. Do $f$ liên tục đều trên $R$, có $\delta>0$ sao cho $\lvert f(p)-f(q)\rvert<\varepsilon$ khi $\lVert p-q\rVert<\delta$. Lấy lưới chia $[a,b]$ bởi các $x_i$ và $[c,d]$ bởi các $y_j$ với các ô có đường kính nhỏ hơn $\delta$, chọn điểm $(x_i^*,y_j^*)$. Với mỗi $i$,

$$\Big\lvert\sum_jf(x_i^*,y_j^*)\Delta y_j-F(x_i^*)\Big\rvert=\Big\lvert\sum_j\int_{y_{j-1}}^{y_j}\big(f(x_i^*,y_j^*)-f(x_i^*,y)\big)dy\Big\rvert\le\varepsilon(d-c).$$

Nhân với $\Delta x_i$ rồi cộng: tổng Riemann kép khác $\sum_iF(x_i^*)\Delta x_i$ không quá $\varepsilon(d-c)(b-a)$. Khi lưới mịn dần, tổng Riemann kép tiến tới $\iint_Rf\,dA$ còn $\sum_iF(x_i^*)\Delta x_i$ tiến tới $\int_a^bF\,dx$. Vì $\varepsilon$ tuỳ ý, hai giới hạn bằng nhau. Thứ tự còn lại chứng minh tương tự.
</div>

{% include reel.html src="fubini-slicing.mp4" caption="Định lý Fubini bằng lát cắt: thể tích dưới z = x²y được xấp xỉ bằng các cột rồi cắt thành lát theo x hoặc theo y, cả hai cho cùng kết quả 4; ví dụ sin(x + y), giá trị trung bình, chọn thứ tự, miền tam giác, xác suất, nguyên lý Cavalieri và một phản ví dụ (video không lời, khoảng 3 phút 1 giây)." %}

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $\iint_{[0,2]\times[1,2]}x^2y\,dA=\int_0^2x^2dx\cdot\int_1^2y\,dy=\dfrac83\cdot\dfrac32=4.$ Khi $f(x,y)=g(x)h(y)$, tích phân kép tách thành tích hai tích phân.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $\displaystyle\iint_{[0,\pi/2]^2}\sin(x+y)\,dA=\int_0^{\pi/2}\big[-\cos(x+y)\big]_{y=0}^{\pi/2}dx=\int_0^{\pi/2}(\cos x+\sin x)\,dx=2.$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chọn thứ tự).** $\iint_{[0,1]^2}xe^{xy}\,dA$. Lấy theo $y$ trước: $\int_0^1\big[e^{xy}\big]_{y=0}^{1}dx=\int_0^1(e^x-1)\,dx=e-2$. Nếu lấy theo $x$ trước phải tích phân từng phần và gặp $\int(e^y/y)\,dy$ không có nguyên hàm sơ cấp, dù kết quả cuối vẫn như nhau.
</div>

## Ứng dụng

**Giá trị trung bình.** Trung bình của $f$ trên $R$ là $\dfrac1{\text{diện tích }R}\iint_Rf\,dA$. Nếu nhiệt độ trên tấm $[0,2]\times[1,2]$ là $x^2y$ độ thì nhiệt độ trung bình là $4/2=2$ độ.

**Vật lý.** Với mật độ điện tích mặt $\sigma(x,y)$ trên tấm $R$, tổng điện tích là $\iint_R\sigma\,dA$; với lượng mưa $p(x,y)$ (mm) trên một vùng, tổng lượng nước là $\iint p\,dA$.

## Bài tập

**Cơ bản.**

1. $\iint_{[0,1]\times[0,2]}(x+y)\,dA$.
2. $\iint_{[0,1]^2}xy^2\,dA$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\int_0^1(2x+2)\,dx=3$.
2. $\tfrac12\cdot\tfrac13=\tfrac16$.

</details>

**Trung bình.**

3. $\iint_{[1,2]\times[0,1]}ye^{xy}\,dA$ (chọn thứ tự hợp lý).
4. Tính thể tích khối dưới $z=4-x^2-y^2$ trên $[0,1]^2$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Lấy theo $x$ trước: $\int_0^1(e^{2y}-e^y)\,dy=\tfrac{e^2-1}2-(e-1)=\tfrac{(e-1)^2}2\approx1.476$.
4. $4-\tfrac13-\tfrac13=\tfrac{10}3$.
{: start="3"}

</details>

**Nâng cao.**

5. Với $f=\dfrac{x^2-y^2}{(x^2+y^2)^2}$ trên $[0,1]^2$, chứng minh hai tích phân lặp bằng $\pi/4$ và $-\pi/4$. Vì sao không mâu thuẫn với định lý Fubini?
6. Chứng minh $\iint_{[a,b]\times[c,d]}g(x)h(y)\,dA=\int_a^bg\,dx\cdot\int_c^dh\,dy$ với $g$, $h$ liên tục.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\int_0^1f\,dy=\big[\tfrac{y}{x^2+y^2}\big]_0^1=\tfrac1{1+x^2}$, rồi $\int_0^1\tfrac{dx}{1+x^2}=\tfrac\pi4$; đổi vai trò $x$, $y$ được $-\tfrac\pi4$. Hàm không bị chặn gần gốc, nên không liên tục trên $R$, và $\iint\lvert f\rvert\,dA=\infty$.
6. Theo Fubini, tích phân trong $\int_c^dg(x)h(y)\,dy=g(x)\int_c^dh$, rồi đưa hằng số ra ngoài.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tính $\iint_{[0,1]\times[1,2]}\dfrac{x}{(x^2+y)^2}\,dA$ bằng cách chọn thứ tự tích phân thuận tiện.
8. Tính $\iint_{[0,\pi/2]^2}\cos(x+y)\,dA$.
9. Tính $\iint_{[1,2]\times[1,3]}\dfrac{dA}{(x+y)^2}$.
10. Tính $\iint_{[0,1]^2}\dfrac{x^2}{1+y^2}\,dA$.
11. Bằng cách viết $\dfrac{x-1}{\ln x}=\int_0^1 x^y\,dy$ với $x\in(0,1)$ và áp dụng định lý Fubini, hãy tính $\int_0^1\dfrac{x-1}{\ln x}\,dx$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Lấy theo $x$ trước: $\int_1^2\big[-\tfrac1{2(x^2+y)}\big]_0^1\,dy=\tfrac12\int_1^2\big(\tfrac1y-\tfrac1{y+1}\big)\,dy=\tfrac12\ln\tfrac43$.
8. $\int_0^{\pi/2}\big[\sin(x+y)\big]_0^{\pi/2}\,dx=\int_0^{\pi/2}(\cos x-\sin x)\,dx=0$.
9. $\int_1^2\big(\tfrac1{x+1}-\tfrac1{x+3}\big)\,dx=\ln\tfrac32-\ln\tfrac54=\ln\tfrac65$.
10. Tách biến: $\big(\int_0^1 x^2\,dx\big)\big(\int_0^1\tfrac{dy}{1+y^2}\big)=\tfrac13\cdot\tfrac\pi4=\tfrac\pi{12}$.
11. Vì $x^y>0$, theo Fubini $\int_0^1\int_0^1 x^y\,dy\,dx=\int_0^1\int_0^1 x^y\,dx\,dy=\int_0^1\tfrac{1}{y+1}\,dy=\ln2$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tích phân kép là giới hạn tổng Riemann; với $f\ge0$ là thể tích dưới mặt.
- Fubini: với $f$ liên tục, tích phân kép bằng tích phân lặp theo thứ tự bất kỳ.
- Chọn thứ tự để tích phân trong dễ tính; hàm tách biến cho tích hai tích phân.
- Phản ví dụ cho thấy cần giả thiết (liên tục, hay $\iint\lvert f\rvert<\infty$).
</div>
