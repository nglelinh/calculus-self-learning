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

- dẫn phương trình chuẩn của đường thẳng bình phương tối thiểu từ $\nabla E=0$;
- viết bài toán dạng ma trận $A^\top A\beta=A^\top y$ và chứng minh nghiệm là cực tiểu toàn cục;
- giải thích nghiệm như phép chiếu vuông góc;
- hiểu hồi quy ridge thay đổi phương trình thế nào.

</div>

## Vì sao cần bài này

Có dữ liệu $(x_i,y_i)$ và muốn tìm đường thẳng $y=ax+b$ "khớp nhất". Ta chọn $a$, $b$ để tổng bình phương sai số nhỏ nhất. Đây là bài toán cực trị hai biến của bài 12_01, và là mô hình học máy đơn giản nhất.

## Phương trình chuẩn

Với $n$ điểm dữ liệu, sai số là

$$E(a,b)=\sum_{i=1}^n(y_i-ax_i-b)^2.$$

Đặt $\partial E/\partial a=\partial E/\partial b=0$:

$$-2\sum x_i(y_i-ax_i-b)=0,\qquad-2\sum(y_i-ax_i-b)=0,$$

tức là **phương trình chuẩn**

$$a\sum x_i^2+b\sum x_i=\sum x_iy_i,\qquad a\sum x_i+nb=\sum y_i.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Dữ liệu $(0,1)$, $(1,3)$, $(2,4)$, $(3,4)$: $n=4$, $\sum x=6$, $\sum y=12$, $\sum x^2=14$, $\sum xy=23$. Hệ $14a+6b=23$, $6a+4b=12$ cho $a=1$, $b=1.5$: đường $y=x+1.5$. Các phần dư $-0.5$, $0.5$, $0.5$, $-0.5$ có tổng bằng 0 và $E=1$.
</div>

## Dạng ma trận và cực tiểu toàn cục

Đặt $A$ là ma trận $n\times2$ có hàng $(x_i,1)$, $\beta=(a,b)^\top$. Khi đó $E(\beta)=\lVert y-A\beta\rVert^2$ và phương trình chuẩn là $A^\top A\beta=A^\top y$. Cùng dạng này dùng cho mọi mô hình tuyến tính theo tham số (nhiều biến, đa thức).

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu các cột của $A$ độc lập tuyến tính thì $A^\top A$ khả nghịch và $\beta^*=(A^\top A)^{-1}A^\top y$ là điểm cực tiểu toàn cục duy nhất của $E$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $v\ne0$, $v^\top A^\top Av=\lVert Av\rVert^2>0$ vì $Av\ne0$ (các cột độc lập), nên $A^\top A$ xác định dương, do đó khả nghịch. Gọi $\beta^*$ là nghiệm của phương trình chuẩn, $r=y-A\beta^*$; khi đó $A^\top r=0$. Với mọi $h$:

$$E(\beta^*+h)=\lVert r-Ah\rVert^2=\lVert r\rVert^2-2h^\top A^\top r+\lVert Ah\rVert^2=E(\beta^*)+\lVert Ah\rVert^2.$$

Vì $\lVert Ah\rVert^2>0$ khi $h\ne0$, $\beta^*$ là cực tiểu toàn cục duy nhất.
</div>

**Hình học.** $A^\top r=0$ nghĩa là phần dư vuông góc với mọi cột của $A$. Vậy $A\beta^*$ là **hình chiếu vuông góc** của $y$ lên không gian cột của $A$: điểm gần $y$ nhất trong không gian đó. Hai cách nhìn (giải tích: đạo hàm bằng 0; hình học: chiếu vuông góc) cho cùng một nghiệm.

{% include interactive-frame.html path="interactives/chapter12/least-squares.html" title="Khớp đường thẳng bằng bình phương tối thiểu" description="Kéo điểm dữ liệu, chỉnh a, b và so với nghiệm tối ưu; thử thêm ridge." height="720px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Qua gốc toạ độ).** Mô hình $y=ax$ (ví dụ định luật Hooke $F=kx$): $E=\sum(y_i-ax_i)^2$, $E\'(a)=0$ cho $a=\dfrac{\sum x_iy_i}{\sum x_i^2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đa thức).** Mô hình $y=ax^2+b$ với dữ liệu $(0,1)$, $(1,2)$, $(2,5)$: hàng của $A$ là $(x_i^2,1)$. Phương trình chuẩn $17a+5b=22$, $5a+3b=8$ cho $a=b=1$; dữ liệu nằm đúng trên $y=x^2+1$ nên $E=0$. Mô hình "tuyến tính" là tuyến tính theo *tham số*, không nhất thiết theo $x$.
</div>

## Ứng dụng: hồi quy ridge (học máy)

Khi có nhiều đặc trưng hoặc dữ liệu nhiễu, người ta phạt hệ số lớn: $E_\lambda=\lVert y-A\beta\rVert^2+\lambda a^2$ (thường không phạt hệ số tự do $b$). Đạo hàm cho

$$\big(A^\top A+\lambda\operatorname{diag}(1,0)\big)\beta=A^\top y.$$

Với dữ liệu ví dụ 1 và $\lambda=1$: $15a+6b=23$, $6a+4b=12$, nên $a=5/6\approx0.833$, $b=1.75$. Độ dốc bị "co" về 0, đổi lại mô hình ít nhạy với nhiễu hơn. Ngoài ra, nếu sai số dữ liệu có phân phối chuẩn, bình phương tối thiểu chính là ước lượng hợp lý cực đại (khoá Xác suất).

## Bài tập

**Cơ bản.**

1. Tìm đường thẳng bình phương tối thiểu cho $(1,1)$, $(2,2)$, $(3,2)$.
2. Tìm $a$ tốt nhất cho mô hình $y=ax$ với $(1,2)$, $(2,3)$, $(3,7)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $14a+6b=11$, $6a+3b=5$: $a=1/2$, $b=2/3$.
2. $a=(2+6+21)/14=29/14$.

</details>

**Trung bình.**

3. Chứng minh: khi mô hình có hệ số tự do $b$, tổng các phần dư bằng 0 và đường thẳng đi qua điểm trung bình $(\bar x,\bar y)$.
4. Chứng minh Hessian của $E(a,b)$ là $2\begin{pmatrix}\sum x_i^2&\sum x_i\\\sum x_i&n\end{pmatrix}$ và nó xác định dương khi các $x_i$ không bằng nhau hết.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Phương trình $\partial E/\partial b=0$ là $\sum(y_i-ax_i-b)=0$; chia cho $n$: $\bar y=a\bar x+b$.
4. Lấy đạo hàm phương trình chuẩn. $D=4\big(n\sum x_i^2-(\sum x_i)^2\big)=4n\sum(x_i-\bar x)^2>0$ và phần tử đầu dương.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh $A^\top A+\lambda I$ khả nghịch với mọi $\lambda>0$, kể cả khi các cột của $A$ phụ thuộc tuyến tính.
6. Dữ liệu $(x_i,y_i)$ với $y_i>0$ được cho là theo $y=ce^{kx}$. Đưa việc tìm $c$, $k$ về bình phương tối thiểu tuyến tính. Cách làm này tối thiểu hoá đại lượng nào?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $v^\top(A^\top A+\lambda I)v=\lVert Av\rVert^2+\lambda\lVert v\rVert^2>0$ khi $v\ne0$.
6. $\ln y=\ln c+kx$: hồi quy $\ln y_i$ theo $x_i$. Nó tối thiểu sai số bình phương của $\ln y$, không phải của $y$; điểm có $y$ nhỏ được coi trọng tương đối hơn.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tìm parabol dạng $y=ax^2+b$ khớp nhất theo bình phương tối thiểu với bốn điểm $(-1,2)$, $(0,0)$, $(1,2)$, $(2,5)$.
8. Tìm mặt phẳng $z=ax+by+c$ khớp nhất theo bình phương tối thiểu với bốn điểm $(0,0,1)$, $(1,0,2)$, $(0,1,3)$, $(1,1,6)$.
9. Chứng minh: nếu dữ liệu đã quy tâm ($\bar x=\bar y=0$) thì hệ số góc hồi quy là $a=\dfrac{\sum x_i y_i}{\sum x_i^2}$ và tổng bình phương phần dư là $\sum y_i^2 - a^2\sum x_i^2$.
10. Với hồi quy Ridge $E_\lambda(w)=\lVert Aw-y\rVert^2+\lambda\lVert w\rVert^2$ ($\lambda>0$), hãy lập phương trình chuẩn $(A^\top A+\lambda I)w=A^\top y$ và chứng minh chuẩn $\lVert w_\lambda\rVert$ giảm khi $\lambda$ tăng.
11. Đưa mô hình $y=\dfrac ax+b$ về hồi quy tuyến tính qua biến phụ $u=1/x$ cho ba điểm $(1,5)$, $(2,3)$, $(4,2)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Đặt $u_i=x_i^2$: $(1,2),(0,0),(1,2),(4,5)$. Hệ chuẩn $18a+6b=24$, $6a+4b=9$ cho $a=7/6$, $b=1/2$.
8. Từ $\nabla E=0$ thu được $2a+c=8$, $2b+c=9$, $2a+2b+4c=12$; giải ra $a=2$, $b=3$, $c=1/2$.
9. Khi $\bar x=\bar y=0$, phương trình chuẩn thứ hai cho $b=0$ và phương trình thứ nhất cho $a=\tfrac{\sum x_i y_i}{\sum x_i^2}$. Khai triển $\sum(y_i-ax_i)^2=\sum y_i^2-2a\sum x_i y_i+a^2\sum x_i^2=\sum y_i^2-a^2\sum x_i^2$.
10. Đạo hàm $\nabla E_\lambda(w)=2(A^\top A+\lambda I)w-2A^\top y=0$. Nếu $0<\lambda_1<\lambda_2$ thì vì $w_{\lambda_k}$ tối thiểu $E_{\lambda_k}$, cộng hai bất đẳng thức $E_{\lambda_1}(w_{\lambda_1})\le E_{\lambda_1}(w_{\lambda_2})$ và $E_{\lambda_2}(w_{\lambda_2})\le E_{\lambda_2}(w_{\lambda_1})$ thu được $(\lambda_2-\lambda_1)(\lVert w_{\lambda_2}\rVert^2-\lVert w_{\lambda_1}\rVert^2)\le0$.
11. Với $(u_i,y_i)=(1,5),\,(\tfrac12,3),\,(\tfrac14,2)$: $\tfrac{21}{16}a+\tfrac74 b=7$, $\tfrac74 a+3b=10$, giải được $a=4$, $b=1$, tức $y=\tfrac4x+1$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đường bình phương tối thiểu: giải $\nabla E=0$, được phương trình chuẩn.
- Dạng ma trận $A^\top A\beta=A^\top y$; nghiệm là cực tiểu toàn cục vì $E(\beta^*+h)=E(\beta^*)+\lVert Ah\rVert^2$.
- Hình học: $A\beta^*$ là hình chiếu vuông góc của $y$ lên không gian cột.
- Ridge thêm $\lambda$ vào đường chéo, làm co hệ số và luôn khả nghịch.
</div>
