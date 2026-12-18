---
layout: post
title: "Cực trị có điều kiện, nhân tử Lagrange"
chapter: '12'
order: 3
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Phương pháp nhân tử Lagrange với một ràng buộc, chứng minh bằng hàm ẩn và tiếp tuyến đường đồng mức; hộp có thể tích lớn nhất với diện tích cho trước; tối đa hoá thoả dụng với ràng buộc ngân sách."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích trực giác đường đồng mức tiếp xúc đứng sau điều kiện $\nabla f=\lambda\nabla g$;
- chứng minh định lý Lagrange từ định lý hàm ẩn và quy tắc chuỗi;
- giải hệ phương trình Lagrange $\nabla f=\lambda\nabla g$, $g=c$ cho hai và ba biến;
- nhận biết các điểm suy biến $\nabla g=0$ nơi phương pháp Lagrange có thể bỏ sót cực trị.

</div>

## 1. Bài toán mở đầu: Tối ưu khi bị trói trên một đường cong hay mặt cong

Trong thực tế, ta hiếm khi được tự do chọn $(x, y)$ tùy thích:
- Muốn làm chiếc hộp thể tích lớn nhất $V = xyz$ nhưng diện tích vật liệu chỉ cho phép $2(xy+yz+zx) = 24$.
- Muốn tối đa hóa mức thỏa dụng $U(x, y) = x^{1/2}y^{1/2}$ nhưng ngân sách giới hạn $2x + 3y = 60$.

Đôi khi ta có thể rút một biến từ ràng buộc rồi thế vào hàm mục tiêu, nhưng với những ràng buộc phức tạp như $x^3 + y^3 - 6xy = 0$ hay ràng buộc nhiều biến, việc thế trực tiếp là bất khả thi hoặc phá vỡ tính đối xứng đẹp đẽ của bài toán.

**Câu hỏi:** Tại điểm cực trị nằm trên đường ràng buộc $g(x, y) = c$, mối quan hệ hình học nào xảy ra giữa đường đồng mức của $f$ và đường ràng buộc $g = c$?

## 2. Trực giác hình học: Đường đồng mức vừa chạm đường ràng buộc

![Nhân tử Lagrange: tiếp xúc đường đồng mức và điều kiện song song gradient]({{ site.baseurl }}/img/chapter12/12_03_lagrange_tangent_contours.svg)
*Tại điểm cực trị có điều kiện, đường đồng mức của $f$ tiếp xúc với đường ràng buộc $g = k$, tương đương hai vector pháp tuyến song song: $\nabla f = \lambda \nabla g$.*

Hãy tưởng tượng bạn đi bộ dọc theo con đường ràng buộc $g(x, y) = c$ trên một bản đồ địa hình có các đường đồng mức $f(x, y) = k$:
- Nếu con đường $g=c$ **cắt ngang** một đường đồng mức $f=k$, thì đi tiếp một bước bạn sẽ sang đường đồng mức cao hơn hoặc thấp hơn — tức là bạn **chưa** ở cực trị!
- Tại điểm cao nhất (hoặc thấp nhất) dọc theo con đường, con đường $g=c$ không thể cắt ngang đường đồng mức $f=k$ được nữa; hai đường buộc phải **tiếp xúc** nhau.

Vì hai đường tiếp xúc nhau có chung đường tiếp tuyến, hai vector pháp tuyến của chúng — $\nabla f$ và $\nabla g$ (bài 11_02) — phải **cùng phương**: $\nabla f = \lambda \nabla g$.

{% include reel.html src="lagrange-tangent-contours.mp4" caption="Đường mức xy = c phồng dần cho tới khi vừa chạm elip x²/4 + y² = 1; tại điểm chạm ∇f song song ∇g; cực tiểu −1 với λ âm, ý nghĩa của λ khi nới ràng buộc (giá bóng), và bài toán hàng rào x + 2y = 2 (video không lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-1203-lagrange-parallel-gradients.mp4" caption="Nhân tử Lagrange và hai gradient cùng phương: đẩy các đường mức hypebol x·y = c đến khi vừa chạm tiếp xúc đường tròn x² + y² = 2, so sánh trực tiếp ∇f và ∇g tại điểm cắt xuyên với điểm tiếp xúc (1, 1) nơi ∇f = (1, 1) ∥ ∇g = (2, 2), 4 điểm ứng viên (±1, ±1) và kiểm chứng ý nghĩa giá bóng λ = 1/2 khi nới ràng buộc k từ 2 lên 2,2 (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

{% include interactive-frame.html path="interactives/chapter12/lagrange.html" title="Nhân tử Lagrange" description="Đi dọc ràng buộc; tại cực trị ∇f song song với ∇g." height="700px" %}

## 3. Định lý Lagrange và Chứng minh

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Nhân tử Lagrange).** Giả sử $f$, $g$ có các đạo hàm riêng liên tục, $f$ đạt cực trị địa phương trên tập ràng buộc $\lbrace g=c\rbrace$ tại $a$, và $\nabla g(a)\ne 0$. Khi đó tồn tại một số thực $\lambda$ (**nhân tử Lagrange**) sao cho

$$\nabla f(a)=\lambda\nabla g(a).$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (hai biến).** Vì $\nabla g(a)\ne 0$, theo định lý hàm ẩn (bài 11_03), gần $a$ tập $g=c$ là đồ thị của một hàm khả vi, nên có thể tham số hóa bởi đường cong khả vi $r(t)$ với $r(0)=a$ và $r\'(0)\ne 0$. Hàm một biến $t\mapsto f(r(t))$ đạt cực trị địa phương tại $t=0$, nên theo quy tắc chuỗi: $\nabla f(a)\cdot r\'(0)=0$. Mặt khác, $g(r(t))=c$ với mọi $t$ cho $\nabla g(a)\cdot r\'(0)=0$. Trong mặt phẳng $\mathbb{R}^2$, hai vector cùng vuông góc với vector khác không $r\'(0)$ thì song song; do $\nabla g(a)\ne 0$, tồn tại $\lambda$ để $\nabla f(a)=\lambda\nabla g(a)$.

Trong không gian ba biến, lập luận tương tự cho mọi đường cong nằm trên mặt $g=c$ qua $a$: $\nabla f(a)$ vuông góc với mặt phẳng tiếp xúc, nên song song với pháp tuyến $\nabla g(a)$.
</div>

## 4. Tính toán các bài toán kinh điển

**Quy trình giải:** Lập hệ $\nabla f=\lambda\nabla g$, $g=c$ ($3$ phương trình, $3$ ẩn $x,y,\lambda$ trong $2$ biến). So sánh giá trị $f$ tại các nghiệm thu được (và kiểm tra riêng các điểm có $\nabla g=0$).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm cực trị của $f=x^2+2y^2$ trên đường tròn $x^2+y^2=1$.
Hệ: $2x=2\lambda x$, $4y=2\lambda y$, $x^2+y^2=1$.
- Nếu $x\ne 0 \implies \lambda=1 \implies y=0, x=\pm 1$, $f=1$.
- Nếu $x=0 \implies y=\pm 1$ ($\lambda=2$), $f=2$.
Lớn nhất $2$, nhỏ nhất $1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hộp thể tích lớn nhất).** Tối đa $V=xyz$ với diện tích $2(xy+yz+zx)=24$, $x,y,z>0$. Hệ:

$$yz=2\lambda(y+z),\quad xz=2\lambda(x+z),\quad xy=2\lambda(x+y).$$

Nhân phương trình đầu với $x$, phương trình hai với $y$ rồi trừ nhau: $2\lambda z(x-y)=0$. Vì $\lambda\ne 0$ (nếu không thì $yz=0$), ta có $x=y$; tương tự $y=z$. Từ ràng buộc $6x^2=24 \implies x=y=z=2$: hình lập phương cạnh $2$ cho $V_{\max}=8$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kinh tế: Thỏa dụng và Ngân sách).** Tối đa $U=x^{1/2}y^{1/2}$ với ngân sách $2x+3y=60$. Hệ $U_x=2\lambda, U_y=3\lambda$ cho:

$$\frac{U_x}{U_y} = \frac{y}{x} = \frac{2}{3},$$

tức **tỷ lệ thay thế biên** (bài 11_03) bằng **tỷ lệ giá**. Thay $y=2x/3$ vào ngân sách được $x=15, y=10$, $\lambda = U_x/2 \approx 0.204$. (Ý nghĩa kinh tế của $\lambda$ sẽ được giải thích ở bài 12_05.)
</div>

## 5. Cảnh giác: Khi phương pháp Lagrange thất bại

Điều kiện $\nabla g(a)\ne 0$ trong Định lý 1 **không thể bỏ qua**. Xét bài toán tối thiểu $f(x, y) = x$ trên đường cong có đỉnh nhọn $g(x, y) = y^2 - x^3 = 0$. Vì $x^3 = y^2 \ge 0$, giá trị nhỏ nhất của $x$ rõ ràng là $0$ tại gốc $(0, 0)$. Nhưng tại $(0, 0)$:

$$\nabla f(0,0) = (1, 0), \qquad \nabla g(0,0) = (-3x^2, 2y)\big|_{(0,0)} = (0, 0),$$

không có $\lambda$ nào thỏa $(1,0)=\lambda(0,0)$! Vì vậy, luôn phải **kiểm tra riêng các điểm $\nabla g=0$** nằm trên ràng buộc.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm cực trị của $x+y$ trên đường tròn $x^2+y^2=2$.
2. Tìm giá trị nhỏ nhất của $x^2+y^2$ trên đường thẳng $x+2y=5$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $1=2\lambda x=2\lambda y \implies x=y=\pm 1$: lớn nhất $2$, nhỏ nhất $-2$.
2. $(x,y)=\lambda(1,2)/2 \implies y=2x \implies x=1, y=2$, giá trị nhỏ nhất $5$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm điểm trên mặt phẳng $x+2y+2z=9$ gần gốc tọa độ nhất bằng nhân tử Lagrange.
4. Tìm giá trị lớn nhất của $xy$ trên elip $\dfrac{x^2}{8}+\dfrac{y^2}{2}=1$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $(x,y,z)$ tỷ lệ với $(1,2,2)$: điểm $(1,2,2)$, khoảng cách $3$.
4. $y=\lambda x/4, x=\lambda y \implies \lambda=\pm 2$; với $x=2y$ được $y^2=1$, GTLN $xy=2$ tại $\pm(2,1)$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Dùng Lagrange chứng minh bất đẳng thức AM-GM cho ba số dương: $xyz\le\big(\tfrac{x+y+z}{3}\big)^3$.
6. Giải thích bằng hình vẽ các đường đồng mức vì sao trong Ví dụ 1, điểm $(\pm 1,0)$ cho giá trị nhỏ nhất của $x^2+2y^2$ trên $x^2+y^2=1$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Tối đa $xyz$ với $x+y+z=S$ ($x,y,z\ge 0$): $yz=xz=xy=\lambda \implies x=y=z=S/3$. Trên biên tam giác đóng thì $xyz=0$, nên đó là GTLN.
6. Đường đồng mức $x^2+2y^2=k$ là họ elip dẹt theo trục $Oy$. Elip nhỏ nhất còn chạm đường tròn đơn vị ứng với $k=1$ (tiếp xúc ngoài tại $(\pm 1,0)$); elip lớn nhất còn chạm ứng với $k=2$ (tiếp xúc trong tại $(0,\pm 1)$).
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Giải hệ $\nabla f = \lambda \nabla g$, $g = c$ chỉ cho các điểm **ứng viên** (tương tự $\nabla f = 0$). Nếu tập ràng buộc $g(x, y) = c$ **không bị chặn** (như đường hyperbol $xy = 1$ với $f(x, y) = x^2 + y^2$, hoặc ngược lại $f(x, y) = x + y$), điều gì xảy ra nếu ta không kiểm tra thêm hành vi ở vô cực?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Trên $xy = 1$, $f = x + y$ có hai điểm dừng Lagrange $(1, 1)$ ($f=2$) và $(-1, -1)$ ($f=-2$), nhưng $f$ không có GTLN hay GTNN toàn cục vì khi $x \to +\infty$, $f \to +\infty$, và khi $x \to -\infty$, $f \to -\infty$. Cả hai điểm chỉ là cực trị *địa phương* trên từng nhánh!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy thử tự giải bài toán tìm khoảng cách ngắn nhất từ điểm $(0, 0)$ đến đường cong $y^2 - (x - 1)^3 = 0$ bằng cả quan sát hình học lẫn phương pháp Lagrange. Điểm tối ưu có nằm tại nơi $\nabla g = 0$ không?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tìm cực trị của $f(x,y)=x^2+2xy+3y^2$ với điều kiện $x-y=1$.
10. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y,z)=x-2y+2z$ trên mặt cầu $x^2+y^2+z^2=9$.
11. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y)=x^4+y^4$ trên đường tròn $x^2+y^2=1$.
12. Dùng nhân tử Lagrange tìm kích thước hình trụ đóng (có hai đáy) thể tích $V$ cố định sao cho diện tích toàn phần nhỏ nhất.
13. Dùng nhân tử Lagrange tìm giá trị lớn nhất của $f(x,y,z)=x^a y^b z^c$ ($a,b,c>0$) với $x+y+z=S$ ($x,y,z>0$), từ đó suy ra bất đẳng thức AM-GM có trọng số.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $x=-2y \implies (2/3,-1/3)$, $f_{\min}=1/3$.
10. $(x,y,z)=\pm(1,-2,2)$: GTLN $9$, GTNN $-9$.
11. $(0,\pm 1),(\pm 1,0)$ cho $f=1$ (GTLN); $(\pm\tfrac1{\sqrt 2},\pm\tfrac1{\sqrt 2})$ cho $f_{\min}=\tfrac12$.
12. $h=2r$ (chiều cao bằng đường kính đáy).
13. $x=\tfrac{aS}{a+b+c}, y=\tfrac{bS}{a+b+c}, z=\tfrac{cS}{a+b+c}$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Điều kiện Lagrange:** tại cực trị có điều kiện $g=c$ (với $\nabla g\ne 0$), $\nabla f=\lambda\nabla g$.
- **Hình học:** đường đồng mức của $f$ tiếp xúc với đường/mặt ràng buộc tại điểm cực trị.
- **Lưu ý thực hành:** luôn kiểm tra riêng các điểm suy biến $\nabla g=0$ và kiểm tra tính đóng/bị chặn của tập ràng buộc.
</div>
