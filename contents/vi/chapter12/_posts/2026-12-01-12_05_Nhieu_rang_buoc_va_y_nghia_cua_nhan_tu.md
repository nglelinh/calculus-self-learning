---
layout: post
title: "Nhiều ràng buộc và ý nghĩa của nhân tử"
chapter: '12'
order: 5
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Điều kiện Lagrange với hai ràng buộc, chứng minh định lý bao: nhân tử là tốc độ thay đổi của giá trị tối ưu theo ràng buộc; giá bóng trong kinh tế, lực liên kết trong cơ học, giới thiệu KKT."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích điều kiện Lagrange $\nabla f=\lambda\nabla g+\mu\nabla h$ khi có hai ràng buộc;
- phát biểu và chứng minh **định lý bao** $M\'(c)=\lambda(c)$ giải thích bản chất của nhân tử $\lambda$;
- diễn giải $\lambda$ là **giá bóng** trong kinh tế và **lực liên kết** trong cơ học;
- nhận biết sự chuyển tiếp từ ràng buộc đẳng thức sang bất đẳng thức (điều kiện KKT).

</div>

## 1. Bài toán mở đầu: $\lambda$ không chỉ là một ẩn phụ vô nghĩa!

Ở bài 12_03, ta đưa vào ẩn phụ $\lambda$ chỉ để giải hệ $\nabla f = \lambda \nabla g$, rồi vứt bỏ $\lambda$ ngay khi tìm xong $(x, y)$. Nhưng hãy dừng lại và hỏi một câu thực tế:

Giả sử bạn quản lý một nhà máy đang tối đa hóa lợi nhuận $M(B)$ dưới ràng buộc ngân sách $B$. Nhân tử Lagrange tìm được là $\lambda = 0.204$. Nếu sếp hỏi: *"Nếu tôi cấp thêm $1$ triệu đồng ngân sách, lợi nhuận tối đa sẽ tăng thêm khoảng bao nhiêu?"* — bạn có phải giải lại toàn bộ bài toán tối ưu từ đầu không?

**Câu hỏi:** Bản thân con số $\lambda$ đang mã hóa thông tin gì về độ nhạy của giá trị tối ưu khi nới lỏng ràng buộc? Và nếu có nhiều hơn một ràng buộc cùng lúc (ví dụ vừa giới hạn ngân sách, vừa giới hạn nhân công), điều kiện Lagrange thay đổi ra sao?

## 2. Trực giác và Mở rộng cho hai ràng buộc

![Điều kiện Lagrange với nhiều ràng buộc]({{ site.baseurl }}/img/chapter12/12_05_multiple_constraints.svg)
*Với hai ràng buộc $g_1 = 0, g_2 = 0$, tại điểm tối ưu vector $\nabla f$ phải nằm trong không gian sinh bởi $\nabla g_1$ và $\nabla g_2$: $\nabla f = \lambda_1\nabla g_1 + \lambda_2\nabla g_2$.*

Trong $\mathbb{R}^3$, một ràng buộc $g(x,y,z) = c_1$ xác định một **mặt**; hai ràng buộc $g = c_1$ và $h = c_2$ giao nhau tạo thành một **đường cong** $r(t)$. Tại điểm cực trị trên đường cong đó, vector tiếp tuyến $T = r'(0)$ phải vuông góc đồng thời với $\nabla f$, $\nabla g$ và $\nabla h$. Mà trong $\mathbb{R}^3$, tập mọi vector vuông góc với $T$ tạo thành một mặt phẳng do $\nabla g$ và $\nabla h$ sinh ra (nếu chúng không cùng phương), nên $\nabla f$ phải là tổ hợp tuyến tính của $\nabla g$ và $\nabla h$:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hai ràng buộc).** Giả sử $f, g, h$ có đạo hàm riêng liên tục trong $\mathbb{R}^3$, $f$ đạt cực trị địa phương trên tập $\lbrace g=c_1,\ h=c_2\rbrace$ tại $a$, và $\nabla g(a), \nabla h(a)$ không cùng phương. Khi đó tồn tại $\lambda, \mu$ sao cho

$$\nabla f(a)=\lambda\nabla g(a)+\mu\nabla h(a).$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Khi $\nabla g(a), \nabla h(a)$ không cùng phương, định lý hàm ẩn cho hệ (bài 11_03) bảo đảm gần $a$ tập ràng buộc là đường cong khả vi $r(t)$, $r(0)=a$, $T=r\'(0)\ne 0$. Như bài 12_03, $\nabla f(a)\cdot T=0$ và $\nabla g(a)\cdot T=\nabla h(a)\cdot T=0$. Trong $\mathbb R^3$, không gian trực giao với $T$ có số chiều $2$, được sinh bởi hai vector độc lập $\nabla g(a)$ và $\nabla h(a)$, suy ra $\nabla f(a)=\lambda\nabla g(a)+\mu\nabla h(a)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm GTLN, GTNN của $f=x+2y+3z$ trên giao tuyến elip của mặt phẳng $x-y+z=1$ và mặt trụ $x^2+y^2=1$.
Hệ $(1,2,3)=\lambda(1,-1,1)+\mu(2x,2y,0)$. Thành phần $z$: $\lambda=3$. Suy ra $2\mu x=-2$, $2\mu y=5 \implies x=-1/\mu$, $y=5/(2\mu)$. Thay vào $x^2+y^2=1$ được $\mu=\pm\sqrt{29}/2$. Do $z=1-x+y$, ta có $f=3-2x+5y=3\pm\sqrt{29}$. Lớn nhất $3+\sqrt{29}\approx 8.385$, nhỏ nhất $3-\sqrt{29}$.
</div>

### Video ngắn: Nhiều ràng buộc và ý nghĩa nhân tử Lagrange

{% include reel.html src="calc-1205-multi-constraints-lagrange.mp4" caption="Mở rộng Lagrange cho nhiều ràng buộc, định lý Bao giải mã nhân tử lambda là giá bóng của ràng buộc, điều kiện KKT cho bất đẳng thức và ứng dụng trong cơ học, kinh tế, SVM (video có lời, khoảng 3 phút 8 giây)." %}

{% include reel.html src="calc-1205-shadow-price-kkt.mp4" caption="Chuyên sâu: Định lý Bao và ý nghĩa giá bóng của nhân tử Lagrange, mở rộng sang bất đẳng thức KKT, độ lệch bù và nghiệm thưa SVM (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Bản chất của nhân tử: Định lý bao

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý bao – Envelope Theorem).** Gọi $x^*(c)$ là điểm tối ưu của $f$ trên ràng buộc $g=c$ với nhân tử $\lambda(c)$, và đặt $M(c)=f(x^*(c))$ là giá trị tối ưu. Nếu $x^*(c)$ khả vi theo $c$ thì

$$M'(c)=\lambda(c).$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo quy tắc chuỗi và điều kiện Lagrange $\nabla f(x^*)=\lambda\nabla g(x^*)$:

$$M'(c)=\nabla f(x^*(c))\cdot\frac{dx^*}{dc}=\lambda(c)\,\nabla g(x^*(c))\cdot\frac{dx^*}{dc}.$$

Mặt khác, $g(x^*(c))=c$ đúng với mọi $c$; lấy đạo hàm hai vế theo $c$ cho $\nabla g(x^*(c))\cdot\dfrac{dx^*}{dc}=1$. Vậy $M\'(c)=\lambda(c)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kiểm chứng trực tiếp Định lý bao).** Trong Ví dụ 3 bài 12_03, tối đa $U=\sqrt{xy}$ với ngân sách $2x+3y=B$. Giải ra $x=B/4, y=B/6$, nên giá trị tối ưu là $M(B)=B/\sqrt{24}$. Đạo hàm cho $M\'(B)=1/\sqrt{24}\approx 0.204$ — **trùng khớp tuyệt đối** với $\lambda \approx 0.204$ đã tìm được!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Tối đa $xy$ với $x+y=c$: $y=\lambda, x=\lambda \implies x=y=c/2$, $\lambda=c/2$. Giá trị tối ưu $M(c)=c^2/4$ có $M\'(c)=c/2=\lambda$.
</div>

## 4. Ứng dụng: Kinh tế, Cơ học và Tối ưu KKT

**Kinh tế (Giá bóng – Shadow price).** Trong tối đa hóa lợi nhuận với các ràng buộc nguồn lực (giờ máy, nguyên liệu, ngân sách), nhân tử $\lambda$ của mỗi ràng buộc chính là **giá trị biên** của nguồn lực đó: số tiền tối đa doanh nghiệp sẵn sàng trả thêm để nới thêm $1$ đơn vị nguồn lực.

**Cơ học (Lực liên kết).** Một chất điểm chuyển động không ma sát dọc theo dây dẫn $g(x)=c$ tuân theo phương trình $m\ddot x=-\nabla V+\lambda\nabla g$; số hạng $\lambda\nabla g$ chính là **phản lực pháp tuyến** của dây giữ hạt không văng khỏi ràng buộc.

**Tối ưu hóa (Giới thiệu điều kiện KKT).** Khi tối đa hóa $f$ dưới ràng buộc *bất đẳng thức* $g \le c$, có $2$ khả năng:
1. Điểm tối ưu nằm bên trong ($g < c$, ràng buộc không chặt): khi đó $\nabla f = 0$ (tương ứng $\lambda = 0$).
2. Điểm tối ưu nằm trên biên ($g = c$, ràng buộc chặt): khi đó $\nabla f = \lambda \nabla g$ với $\lambda \ge 0$ (vì nới rộng $c$ không thể làm giá trị tối đa giảm xuống).

Đây là tư tưởng trung tâm của điều kiện **Karush–Kuhn–Tucker (KKT)** trong tối ưu lồi hiện đại.

## 5. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm giá trị nhỏ nhất của $x^2+y^2+z^2$ với hai ràng buộc $x+y=2$, $y+z=2$.
2. Tối thiểu $x^2+y^2$ với $x+y=c$. Kiểm tra trực tiếp $M\'(c)=\lambda$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $2x=\lambda$, $2y=\lambda+\mu$, $2z=\mu \implies y=x+z$; giải được $x=z=2/3, y=4/3$, GTNN $8/3$.
2. $x=y=c/2, \lambda=c, M(c)=c^2/2, M\'(c)=c=\lambda$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm điểm gần gốc tọa độ nhất trên giao tuyến của $x+y+z=1$ và $x-y=0$.
4. Ở Ví dụ 1, nếu nới ràng buộc $x-y+z=1$ thành $x-y+z=1+\varepsilon$ ($\varepsilon$ nhỏ), giá trị lớn nhất của $f$ thay đổi xấp xỉ bao nhiêu?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\nabla f=(2x,2y,2z)=\lambda(1,1,1)+\mu(1,-1,0)$; $x=y$ buộc $\mu=0 \implies x=y=z=1/3$, khoảng cách bình phương $1/3$.
4. Nhân tử của mặt phẳng là $\lambda=3$, nên giá trị lớn nhất tăng xấp xỉ $3\varepsilon$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Mở rộng Định lý 2 cho bài toán hai ràng buộc $g=c_1, h=c_2$: chứng minh $\partial M/\partial c_1=\lambda$, $\partial M/\partial c_2=\mu$.
6. Tối đa $f=x+y$ với $x^2+y^2\le r^2$ ($r>0$). Kiểm tra $\lambda\ge 0$ và $\lambda=dM/d(r^2)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Tương tự chứng minh Định lý 2: lấy đạo hàm $g(x^*(c_1,c_2))=c_1$ và $h(x^*(c_1,c_2))=c_2$ theo $c_1$ được $\nabla g\cdot\partial x^*/\partial c_1=1$ và $\nabla h\cdot\partial x^*/\partial c_1=0$.
6. Ràng buộc chặt, $x=y=r/\sqrt 2, M=r\sqrt 2$; $\lambda=\tfrac{1}{r\sqrt 2}>0$. Đặt $s=r^2$: $M=\sqrt{2s} \implies dM/ds=\tfrac{1}{\sqrt{2s}}=\lambda$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Trong bài toán KKT tối đa hóa $f$ với $g(x) \le c$, dấu của $\lambda$ bắt buộc phải không âm ($\lambda \ge 0$). Nếu chuyển sang bài toán **tối thiểu hóa** $f$ với $g(x) \le c$, dấu của $\lambda$ trong $\nabla f = \lambda \nabla g$ (hay $\nabla f + \lambda \nabla g = 0$) thay đổi thế nào về mặt ý nghĩa "nới lỏng ràng buộc"?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Khi tối thiểu hóa $f$ với $g \le c$, nới rộng $c$ chỉ có thể làm giá trị nhỏ nhất $M(c)$ **giảm hoặc giữ nguyên** ($M\'(c) \le 0$), nên trong $\nabla f = \lambda \nabla g$ ta có $\lambda \le 0$ (tức $\nabla f = -\mu \nabla g$ với $\mu \ge 0$).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy thử phân tích điều gì xảy ra với tập ràng buộc ở bài tập 11 Demidovich bên dưới ($g = y = 0$ và $h = y - x^2 = 0$): hai đường cong tiếp xúc nhau tại $(0, 0)$ nên $\nabla g$ và $\nabla h$ cùng phương, phá vỡ điều kiện độc lập tuyến tính của Định lý 1!
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tìm giá trị nhỏ nhất của $f(x,y,z)=x^2+y^2+z^2$ với hai ràng buộc $x+y+z=3$ và $x-y+2z=2$.
10. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y,z)=x+y+z$ trên giao tuyến của hình trụ $x^2+y^2=2$ và mặt phẳng $x+z=1$.
11. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y,z)=x+2y+3z$ trên đường tròn giao tuyến của mặt cầu $x^2+y^2+z^2=14$ và mặt phẳng $x+y+z=0$.
12. Tối thiểu $f(x,y)=(x-3)^2+(y-4)^2$ với điều kiện $x^2+y^2\le c^2$ ($c>0$). Tìm giá trị nhỏ nhất $M(c)$ và nhân tử $\lambda(c)$, rồi kiểm tra hệ thức $\lambda=-\dfrac{dM}{d(c^2)}$.
13. Cho ví dụ cụ thể với hai ràng buộc $g(x,y)=0$, $h(x,y)=0$ tại một điểm cực trị có điều kiện mà $\nabla g$ và $\nabla h$ phụ thuộc tuyến tính nên quy tắc $\nabla f=\lambda\nabla g+\mu\nabla h$ không thỏa mãn.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $x=y=z=1$ ($\lambda=2,\mu=0$), GTNN $3$.
10. $x=0, y=\pm\sqrt 2, z=1$; GTLN $1+\sqrt 2$, GTNN $1-\sqrt 2$.
11. $(\mp\sqrt 7, 0, \pm\sqrt 7)$, cực đại $2\sqrt 7$, cực tiểu $-2\sqrt 7$.
12. Khi $c\ge 5$: $M(c)=0, \lambda=0$. Khi $0<c<5$: $M(c)=(5-c)^2$, $\lambda=\tfrac{5-c}{c}=-\tfrac{dM}{d(c^2)}$.
13. Tối thiểu $f(x,y)=x$ với $g(x,y)=y=0$ và $h(x,y)=y-x^2=0$ tại $(0,0)$.
{: start="9"}

</details>

## Bài tập tổng hợp Demidovich (Chương 12)

Tuyển chọn $10$ bài tập Cực trị tự do và Cực trị có điều kiện Lagrange từ Demidovich (Chương 6, §11):

1. Tìm điểm dừng và cực trị của $z = x^2 + xy + y^2 - 2x - y$.
2. Phân loại điểm dừng của $z = x^3 + y^3 - 3xy$.
3. Kiểm tra điểm yên ngựa của $z = x^2 - y^2 + 4x$.
4. Tìm GTLN và GTNN của $z = x^2 - y^2$ trên đĩa đóng $x^2 + y^2 \le 1$.
5. Tìm GTLN và GTNN của $z = xy$ trên hình vuông $[0, 2] \times [0, 2]$.
6. Dùng nhân tử Lagrange tìm cực trị của $z = x + y$ với ràng buộc $x^2 + y^2 = 2$.
7. Tìm khoảng cách ngắn nhất từ gốc tọa độ đến đường thẳng $3x + 4y = 25$.
8. Tìm cực trị của $u = xyz$ với $x + y + z = 12$ ($x, y, z > 0$).
9. Tìm điểm trên mặt $z = xy + 1$ gần gốc tọa độ nhất.
10. Dùng bình phương tối thiểu tìm đường thẳng $y = ax + b$ khớp nhất với $(0, 1), (1, 2), (2, 4)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 12)</summary>

1. $(1, 0)$, cực tiểu $z = -1$.
2. $(0, 0)$ yên ngựa; $(1, 1)$ cực tiểu địa phương $z = -1$.
3. $(-2, 0)$ là điểm yên ngựa.
4. $\max = 1$ tại $(\pm 1, 0)$; $\min = -1$ tại $(0, \pm 1)$.
5. $\max = 4$ tại $(2, 2)$; $\min = 0$.
6. $\max = 2$ tại $(1, 1)$; $\min = -2$ tại $(-1, -1)$.
7. $5$ tại $(3, 4)$.
8. $x = y = z = 4$, $\max = 64$.
9. $(0, 0, 1)$, khoảng cách $1$.
10. $a = \tfrac{3}{2}$, $b = \tfrac{5}{6}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hai ràng buộc:** $\nabla f=\lambda\nabla g+\mu\nabla h$ khi $\nabla g, \nabla h$ không cùng phương.
- **Định lý bao:** $M\'(c)=\lambda(c)$ — nhân tử Lagrange đo tốc độ thay đổi của giá trị tối ưu khi nới ràng buộc.
- **Ý nghĩa thực tế:** giá bóng (kinh tế), phản lực liên kết (cơ học), và điều kiện KKT cho ràng buộc bất đẳng thức.
</div>
