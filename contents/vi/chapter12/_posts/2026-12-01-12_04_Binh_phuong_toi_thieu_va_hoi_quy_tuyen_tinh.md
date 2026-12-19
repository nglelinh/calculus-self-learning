---
layout: post
title: "Bình phương tối thiểu và hồi quy tuyến tính"
chapter: '12'
order: 4
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Dẫn phương trình chuẩn của hồi quy tuyến tính từ đạo hàm riêng, chứng minh nghiệm là cực tiểu toàn cục, ý nghĩa hình học là phép chiếu vuông góc; hồi quy ridge trong học máy."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- thiết lập bài toán bình phương tối thiểu và dẫn ra phương trình chuẩn từ điều kiện $\nabla E=0$;
- viết hệ phương trình chuẩn dưới dạng ma trận $A^\top A\beta=A^\top y$ và chứng minh nghiệm là cực tiểu toàn cục duy nhất;
- kết nối nghiệm giải tích với phép chiếu vuông góc trong đại số tuyến tính;
- hiểu vai trò ổn định hóa nghiệm của hồi quy Ridge.

</div>

## 1. Bài toán mở đầu: Tìm đường thẳng "khớp nhất" qua đám mây điểm

Trong thí nghiệm vật lý hay phân tích dữ liệu, ta thu thập được $n$ cặp số đo $(x_1, y_1), \dots, (x_n, y_n)$ — ví dụ chiều dài lò xo theo lực kéo, hay giá nhà theo diện tích. Do có nhiễu đo, các điểm không nằm thẳng hàng tuyệt đối trên một đường thẳng $y = ax + b$.

Ta cần chọn $(a, b)$ sao cho đường thẳng đi "sát nhất" qua toàn bộ đám mây điểm. Thay vì lấy tổng trị tuyệt đối (không khả vi tại $0$), Gauss và Legendre chọn tối thiểu hóa **tổng bình phương phần dư**:

$$E(a,b)=\sum_{i=1}^n(y_i-ax_i-b)^2.$$

**Câu hỏi:** Đây chính là bài toán tìm cực tiểu không ràng buộc của hàm hai biến $E(a, b)$ (bài 12_01). Liệu điểm dừng $\nabla E = 0$ có giải được tường minh không, và làm sao chắc chắn nó là **cực tiểu toàn cục** duy nhất?

## 2. Trực giác hình học: Hai cách nhìn (Giải tích và Chiếu vuông góc)

![Hồi quy bình phương tối thiểu cực tiểu hóa tổng bình phương phần dư]({{ site.baseurl }}/img/chapter12/12_04_least_squares_regression.svg)
*Đường hồi quy $\hat{y} = ax + b$ chọn sao cho tổng bình phương các đoạn phần dư thẳng đứng $r_i$ đạt giá trị nhỏ nhất.*

- **Cách nhìn giải tích:** $E(a, b)$ là một đa thức bậc hai hướng lên (một mặt paraboloid elip trong $\mathbb{R}^3$). Điểm có mặt phẳng tiếp xúc nằm ngang $\nabla E = 0$ chính là điểm cực tiểu duy nhất của mặt này.
- **Cách nhìn đại số tuyến tính:** Đặt $y = (y_1, \dots, y_n)^\top$ và $A$ là ma trận $n \times 2$ có hàng thứ $i$ là $(x_i, 1)$, $\beta = (a, b)^\top$. Khi đó $E(\beta) = \lVert y - A\beta\rVert^2$ chính là bình phương khoảng cách từ vector $y \in \mathbb{R}^n$ tới không gian cột của $A$. Điểm gần $y$ nhất trong không gian cột chính là **hình chiếu vuông góc** của $y$, tức vector phần dư $r = y - A\beta^*$ phải vuông góc với mọi cột của $A$: $A^\top r = 0 \iff A^\top A\beta^* = A^\top y$.

{% include interactive-frame.html path="interactives/chapter12/least-squares.html" title="Khớp đường thẳng bằng bình phương tối thiểu" description="Kéo điểm dữ liệu, chỉnh a, b và so với nghiệm tối ưu; thử thêm ridge." height="720px" %}

### Video ngắn: Bình phương tối thiểu và hồi quy tuyến tính

{% include reel.html src="calc-1204-least-squares-regression.mp4" caption="Hai góc nhìn giải tích và chiếu vuông góc cho phương trình chuẩn XᵀXβ = Xᵀy, mở rộng khớp đường cong phi tuyến theo x và hồi quy Ridge chống quá khớp (video có lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-1204-least-squares-normal.mp4" caption="Tại sao bình phương phần dư r_i², tính chất đường hồi quy luôn đi qua tâm khối (x̄, ȳ), ví dụ 3 điểm thực chiến và tính lồi đảm bảo cực tiểu toàn cục (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 3. Phương trình chuẩn và Chứng minh cực tiểu toàn cục

Đặt $\dfrac{\partial E}{\partial a} = 0$ và $\dfrac{\partial E}{\partial b} = 0$:

$$-2\sum_{i=1}^n x_i(y_i-ax_i-b)=0,\qquad -2\sum_{i=1}^n(y_i-ax_i-b)=0,$$

thu được hệ **phương trình chuẩn**:

$$a\sum x_i^2+b\sum x_i=\sum x_iy_i,\qquad a\sum x_i+nb=\sum y_i.$$

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cực tiểu toàn cục của bình phương tối thiểu).** Nếu các cột của ma trận $A$ độc lập tuyến tính thì $A^\top A$ khả nghịch và $\beta^*=(A^\top A)^{-1}A^\top y$ là điểm **cực tiểu toàn cục duy nhất** của $E(\beta)=\lVert y-A\beta\rVert^2$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với mọi $v\ne 0$, $v^\top A^\top Av=\lVert Av\rVert^2>0$ vì $Av\ne 0$ (do các cột của $A$ độc lập tuyến tính), nên $A^\top A$ xác định dương và khả nghịch. Gọi $\beta^*$ là nghiệm của $A^\top A\beta^* = A^\top y$ và đặt $r=y-A\beta^*$; khi đó $A^\top r=0$. Với mọi độ lệch $h$:

$$E(\beta^*+h)=\lVert r-Ah\rVert^2=\lVert r\rVert^2-2h^\top A^\top r+\lVert Ah\rVert^2=E(\beta^*)+\lVert Ah\rVert^2.$$

Vì $\lVert Ah\rVert^2 > 0$ với mọi $h\ne 0$, $\beta^*$ là cực tiểu toàn cục duy nhất.
</div>

## 4. Tính toán và Mở rộng sang mô hình phi tuyến theo $x$

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đường thẳng).** Dữ liệu $(0,1)$, $(1,3)$, $(2,4)$, $(3,4)$: $n=4$, $\sum x=6$, $\sum y=12$, $\sum x^2=14$, $\sum xy=23$. Hệ $14a+6b=23$, $6a+4b=12$ cho $a=1$, $b=1.5$: đường $y=x+1.5$. Tổng phần dư $(-0.5) + 0.5 + 0.5 + (-0.5) = 0$ và $E=1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Qua gốc tọa độ).** Mô hình $y=ax$ (như định luật Hooke $F=kx$): $E(a)=\sum(y_i-ax_i)^2$, $E'(a)=0 \implies a=\dfrac{\sum x_iy_i}{\sum x_i^2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hồi quy đa thức).** Mô hình parabol $y=ax^2+b$ với dữ liệu $(0,1)$, $(1,2)$, $(2,5)$: hàng thứ $i$ của $A$ là $(x_i^2,1)$. Phương trình chuẩn $17a+5b=22$, $5a+3b=8$ cho $a=b=1$ ($y=x^2+1$, $E=0$). Mô hình "hồi quy tuyến tính" nghĩa là **tuyến tính theo tham số $(a, b)$**, không bắt buộc phải tuyến tính theo $x$.
</div>

## 5. Ứng dụng: Hồi quy Ridge trong Học máy

Khi có nhiều đặc trưng tương quan cao (các cột của $A$ gần phụ thuộc tuyến tính) hoặc dữ liệu nhiễu mạnh, ma trận $A^\top A$ suýt suy biến làm hệ số $(a, b)$ phình to bất thường. Để khắc phục, người ta thêm số hạng phạt độ lớn hệ số:

$$E_\lambda(\beta)=\lVert y-A\beta\rVert^2+\lambda a^2 \qquad (\lambda > 0).$$

Đạo hàm $\nabla E_\lambda = 0$ cho hệ:

$$\big(A^\top A+\lambda\operatorname{diag}(1,0)\big)\beta=A^\top y.$$

Với dữ liệu Ví dụ 1 và $\lambda=1$: $15a+6b=23$, $6a+4b=12 \implies a=5/6\approx 0.833$, $b=1.75$. Độ dốc bị "co" nhẹ về $0$, đổi lại mô hình ổn định và ít nhạy với nhiễu hơn.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm đường thẳng bình phương tối thiểu cho $(1,1)$, $(2,2)$, $(3,2)$.
2. Tìm $a$ tốt nhất cho mô hình $y=ax$ với $(1,2)$, $(2,3)$, $(3,7)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $14a+6b=11$, $6a+3b=5 \implies a=1/2$, $b=2/3$.
2. $a=(2+6+21)/14=29/14$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh: khi mô hình có hệ số tự do $b$, tổng các phần dư luôn bằng $0$ và đường thẳng hồi quy luôn đi qua điểm trung bình $(\bar x,\bar y)$.
4. Chứng minh Hessian của $E(a,b)$ là $2\begin{pmatrix}\sum x_i^2&\sum x_i\\\sum x_i&n\end{pmatrix}$ và nó xác định dương khi các $x_i$ không đồng thời bằng nhau.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Phương trình $\partial E/\partial b=0$ là $-2\sum(y_i-ax_i-b)=0 \implies \sum r_i = 0$; chia cho $n$ được $\bar y=a\bar x+b$.
4. $\det H = 4\big(n\sum x_i^2-(\sum x_i)^2\big)=4n\sum(x_i-\bar x)^2>0$ và $E_{aa}=2\sum x_i^2>0$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $A^\top A+\lambda I$ luôn khả nghịch với mọi $\lambda>0$, kể cả khi các cột của $A$ phụ thuộc tuyến tính.
6. Dữ liệu $(x_i,y_i)$ ($y_i>0$) được mô hình hóa theo hàm mũ $y=ce^{kx}$. Hãy đưa việc tìm $c, k$ về bình phương tối thiểu tuyến tính. Cách làm này thực chất đang tối thiểu hóa đại lượng nào?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $v^\top(A^\top A+\lambda I)v=\lVert Av\rVert^2+\lambda\lVert v\rVert^2>0$ với mọi $v\ne 0$.
6. Lấy logarit: $\ln y=\ln c+kx$. Cách này tối thiểu $\sum(\ln y_i - \ln c - kx_i)^2$ (sai số tương đối), chứ không phải $\sum(y_i - ce^{kx_i})^2$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. So sánh giữa tối thiểu hóa tổng bình phương sai số $E_2 = \sum (y_i - ax_i - b)^2$ và tổng trị tuyệt đối sai số $E_1 = \sum \lvert y_i - ax_i - b\rvert$: phương pháp nào nhạy cảm hơn với một điểm nhiễu ngoại lai (outlier) nằm rất xa, và tại sao?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. $E_2$ nhạy cảm hơn rất nhiều vì sai số được **bình phương** lên (sai số gấp $10$ lần kéo theo bình phương sai số gấp $100$ lần), kéo đường hồi quy lệch mạnh về phía outlier. Tuy nhiên $E_2$ khả vi trơn và có nghiệm đóng tường minh, còn $E_1$ không khả vi tại $0$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong hồi quy Ridge $E_\lambda(\beta) = \lVert y - A\beta\rVert^2 + \lambda \lVert\beta\rVert^2$, khi tăng $\lambda$ từ $0$ lên $+\infty$, nghiệm $\beta_\lambda^*$ di chuyển về đâu, và chuẩn $\lVert\beta_\lambda^*\rVert$ thay đổi như thế nào?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tìm parabol dạng $y=ax^2+b$ khớp nhất theo bình phương tối thiểu với bốn điểm $(-1,2)$, $(0,0)$, $(1,2)$, $(2,5)$.
10. Tìm mặt phẳng $z=ax+by+c$ khớp nhất theo bình phương tối thiểu với bốn điểm $(0,0,1)$, $(1,0,2)$, $(0,1,3)$, $(1,1,6)$.
11. Chứng minh: nếu dữ liệu đã quy tâm ($\bar x=\bar y=0$) thì hệ số góc hồi quy là $a=\dfrac{\sum x_i y_i}{\sum x_i^2}$ và tổng bình phương phần dư là $\sum y_i^2 - a^2\sum x_i^2$.
12. Với hồi quy Ridge $E_\lambda(w)=\lVert Aw-y\rVert^2+\lambda\lVert w\rVert^2$ ($\lambda>0$), hãy lập phương trình chuẩn $(A^\top A+\lambda I)w=A^\top y$ và chứng minh chuẩn $\lVert w_\lambda\rVert$ giảm khi $\lambda$ tăng.
13. Đưa mô hình $y=\dfrac ax+b$ về hồi quy tuyến tính qua biến phụ $u=1/x$ cho ba điểm $(1,5)$, $(2,3)$, $(4,2)$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $a=7/6$, $b=1/2$.
10. $a=2$, $b=3$, $c=1/2$.
11. Khi $\bar x=\bar y=0$, $b=0$ và $a=\tfrac{\sum x_i y_i}{\sum x_i^2}$; khai triển $\sum(y_i-ax_i)^2=\sum y_i^2-a^2\sum x_i^2$.
12. Cộng $E_{\lambda_1}(w_{\lambda_1})\le E_{\lambda_1}(w_{\lambda_2})$ và $E_{\lambda_2}(w_{\lambda_2})\le E_{\lambda_2}(w_{\lambda_1})$ thu được $(\lambda_2-\lambda_1)(\lVert w_{\lambda_2}\rVert^2-\lVert w_{\lambda_1}\rVert^2)\le 0$.
13. $y=\tfrac 4x+1$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phương trình chuẩn:** đặt $\nabla E=0$ thu được $A^\top A\beta=A^\top y$.
- **Cực tiểu toàn cục:** $E(\beta^*+h)=E(\beta^*)+\lVert Ah\rVert^2$ chứng minh $\beta^*$ là cực tiểu toàn cục duy nhất khi các cột của $A$ độc lập.
- **Hình học:** $A\beta^*$ là hình chiếu vuông góc của $y$ lên không gian cột của $A$.
- **Ridge:** thêm $\lambda I$ giúp ma trận luôn khả nghịch và giảm độ nhạy với nhiễu.
</div>
