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

- giải bài toán cực trị với hai ràng buộc bằng $\nabla f=\lambda\nabla g+\mu\nabla h$;
- chứng minh $\lambda=dM/dc$, với $M(c)$ là giá trị tối ưu;
- giải thích nhân tử là giá bóng (kinh tế) và lực liên kết (cơ học).

</div>

## Vì sao cần bài này

Bài 12_03 xem $\lambda$ như một ẩn phụ. Thực ra nó mang thông tin quý: nếu nới ràng buộc thêm một đơn vị thì giá trị tối ưu tăng bao nhiêu. Trong kinh tế đó là giá bóng của nguồn lực; trong tối ưu, nó dẫn tới bài toán đối ngẫu và điều kiện KKT.

## Hai ràng buộc

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Giả sử $f$, $g$, $h$ (ba biến) có đạo hàm riêng liên tục, $f$ đạt cực trị địa phương trên tập $\lbrace g=c_1,\ h=c_2\rbrace$ tại $a$, và $\nabla g(a)$, $\nabla h(a)$ không cùng phương. Khi đó có $\lambda$, $\mu$ với

$$\nabla f(a)=\lambda\nabla g(a)+\mu\nabla h(a).$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Khi hai gradient không cùng phương, định lý hàm ẩn cho hệ (bài 11_03) cho thấy gần $a$ tập ràng buộc là một đường cong khả vi $r(t)$, $r(0)=a$, với vectơ tiếp tuyến $T=r\'(0)\ne0$. Như bài 12_03, $\nabla f(a)\cdot T=0$, và từ $g(r(t))=c_1$, $h(r(t))=c_2$: $\nabla g(a)\cdot T=\nabla h(a)\cdot T=0$. Các vectơ vuông góc với $T$ trong $\mathbb R^3$ tạo thành một mặt phẳng; $\nabla g(a)$ và $\nabla h(a)$ độc lập nên sinh ra mặt phẳng đó, và $\nabla f(a)$ thuộc mặt phẳng đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm giá trị lớn nhất của $f=x+2y+3z$ trên giao của mặt phẳng $x-y+z=1$ và mặt trụ $x^2+y^2=1$ (một elip, đóng và bị chặn).

Hệ $(1,2,3)=\lambda(1,-1,1)+\mu(2x,2y,0)$. Thành phần $z$: $\lambda=3$. Khi đó $2\mu x=-2$, $2\mu y=5$, nên $x=-1/\mu$, $y=5/(2\mu)$. Từ $x^2+y^2=1$: $\mu=\pm\sqrt{29}/2$. Thay $z=1-x+y$: $f=3-2x+5y=3\pm\sqrt{29}$. Lớn nhất $3+\sqrt{29}\approx8.385$, nhỏ nhất $3-\sqrt{29}$.
</div>

## Ý nghĩa của nhân tử

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý bao).** Gọi $x^*(c)$ là điểm tối ưu của $f$ trên $g=c$ với nhân tử $\lambda(c)$, và $M(c)=f(x^*(c))$. Nếu $x^*(c)$ khả vi theo $c$ thì

$$M'(c)=\lambda(c).$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo quy tắc chuỗi, $M\'(c)=\nabla f(x^*)\cdot\dfrac{dx^*}{dc}=\lambda\,\nabla g(x^*)\cdot\dfrac{dx^*}{dc}$. Mặt khác $g(x^*(c))=c$ với mọi $c$; lấy đạo hàm: $\nabla g(x^*)\cdot\dfrac{dx^*}{dc}=1$. Vậy $M\'(c)=\lambda$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giá bóng).** Ở ví dụ 3 bài 12_03, $U=\sqrt{xy}$, ngân sách $2x+3y=B$. Nghiệm $x=B/4$, $y=B/6$ nên $M(B)=B/\sqrt{24}$ và $M\'(B)=1/\sqrt{24}\approx0.204$, đúng bằng $\lambda$ đã tìm. Thêm 1 đơn vị tiền thì thoả dụng tối đa tăng khoảng $0.204$: đó là **thoả dụng biên của thu nhập**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Tối đa $xy$ với $x+y=c$: $y=\lambda$, $x=\lambda$, nên $x=y=c/2$, $\lambda=c/2$. Giá trị tối ưu $M(c)=c^2/4$ có $M\'(c)=c/2=\lambda$.
</div>

## Ứng dụng

**Kinh tế.** Trong bài toán sản xuất tối đa lợi nhuận với nguồn lực giới hạn (giờ máy, nguyên liệu), nhân tử của mỗi ràng buộc là giá trị biên của nguồn lực đó: số tiền tối đa đáng trả để có thêm một đơn vị.

**Cơ học.** Một hạt trượt không ma sát trên dây có dạng $g=c$. Phương trình chuyển động là $m\ddot x=-\nabla V+\lambda\nabla g$; số hạng $\lambda\nabla g$ là phản lực của dây, vuông góc với dây, và $\lambda$ đo độ lớn của nó.

**Tối ưu (giới thiệu KKT).** Với ràng buộc bất đẳng thức $g\le c$ khi tối đa hoá $f$: hoặc ràng buộc không chặt và $\nabla f=0$; hoặc ràng buộc chặt và $\nabla f=\lambda\nabla g$ với $\lambda\ge0$ (nới $c$ không thể làm giá trị tối ưu giảm). Đó là các điều kiện Karush–Kuhn–Tucker, trọng tâm của khoá Tối ưu.

## Bài tập

**Cơ bản.**

1. Tìm giá trị nhỏ nhất của $x^2+y^2+z^2$ với $x+y=2$, $y+z=2$.
2. Tối thiểu $x^2+y^2$ với $x+y=c$. Kiểm tra $M\'(c)=\lambda$.

<details markdown="1">
<summary>Đáp án</summary>

1. $2x=\lambda$, $2y=\lambda+\mu$, $2z=\mu$ cho $y=x+z$; giải được $x=z=2/3$, $y=4/3$, giá trị $8/3$.
2. $x=y=c/2$, $\lambda=c$, $M=c^2/2$, $M\'=c=\lambda$.

</details>

**Trung bình.**

3. Tìm điểm gần gốc nhất trên đường giao của $x+y+z=1$ và $x-y=0$.
4. Ở ví dụ 1, thay $x-y+z=1$ bằng $x-y+z=1+\varepsilon$. Giá trị lớn nhất thay đổi xấp xỉ bao nhiêu?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\nabla f=(2x,2y,2z)=\lambda(1,1,1)+\mu(1,-1,0)$; $x=y$ buộc $\mu=0$, nên $x=y=z=1/3$, khoảng cách bình phương $1/3$.
4. Nhân tử của ràng buộc mặt phẳng là $\lambda=3$, nên tăng khoảng $3\varepsilon$ (kiểm tra: $f=3(1+\varepsilon)-2x+5y$).
{: start="3"}

</details>

**Nâng cao.**

5. Mở rộng định lý 2 cho hai ràng buộc: $\partial M/\partial c_1=\lambda$, $\partial M/\partial c_2=\mu$.
6. Tối đa $f=x+y$ với $x^2+y^2\le1$ và với $x^2+y^2\le r^2$. Kiểm tra $\lambda\ge0$ và $\lambda=dM/d(r^2)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Như chứng minh định lý 2: $\nabla g\cdot\partial x^*/\partial c_1=1$, $\nabla h\cdot\partial x^*/\partial c_1=0$.
6. Ràng buộc chặt, $x=y=r/\sqrt2$, $M=r\sqrt2$; $1=2\lambda x$ cho $\lambda=\tfrac1{r\sqrt2}>0$. Với $s=r^2$: $M=\sqrt{2s}$, $dM/ds=\tfrac1{\sqrt{2s}}=\lambda$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tìm giá trị nhỏ nhất của $f(x,y,z)=x^2+y^2+z^2$ với hai ràng buộc $x+y+z=3$ và $x-y+2z=2$.
8. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y,z)=x+y+z$ trên giao tuyến của hình trụ $x^2+y^2=2$ và mặt phẳng $x+z=1$.
9. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y,z)=x+2y+3z$ trên đường tròn giao tuyến của mặt cầu $x^2+y^2+z^2=14$ và mặt phẳng $x+y+z=0$.
10. Tối thiểu $f(x,y)=(x-3)^2+(y-4)^2$ với điều kiện $x^2+y^2\le c^2$ ($c>0$). Tìm giá trị nhỏ nhất $M(c)$ và nhân tử $\lambda(c)$, rồi kiểm tra hệ thức $\lambda=-\dfrac{dM}{d(c^2)}$.
11. Cho ví dụ cụ thể với hai ràng buộc $g(x,y)=0$, $h(x,y)=0$ tại một điểm cực trị có điều kiện mà $\nabla g$ và $\nabla h$ phụ thuộc tuyến tính nên quy tắc $\nabla f=\lambda\nabla g+\mu\nabla h$ không thoả mãn.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $2x=\lambda+\mu$, $2y=\lambda-\mu$, $2z=\lambda+2\mu$. Khử $\lambda,\mu$ được $x=y=z=1$ ($\lambda=2,\mu=0$), giá trị nhỏ nhất $3$.
8. $(1,1,1)=\lambda(2x,2y,0)+\mu(1,0,1)\Rightarrow \mu=1$, $2\lambda x=0$, $2\lambda y=1$. Suy ra $x=0$, $y=\pm\sqrt2$, $z=1$; giá trị lớn nhất $1+\sqrt2$, nhỏ nhất $1-\sqrt2$.
9. $(1,2,3)=\lambda(2x,2y,2z)+\mu(1,1,1)$. Cộng ba toạ độ và dùng $x+y+z=0$ được $6=3\mu\Rightarrow\mu=2$, suy ra $2\lambda(x,y,z)=(-1,0,1)$. Kết hợp $x^2+y^2+z^2=14$ cho $(\mp\sqrt7,0,\pm\sqrt7)$, cực đại $2\sqrt7$, cực tiểu $-2\sqrt7$.
10. Khi $c\ge5$, nghiệm là $(3,4)$ với $M(c)=0$, $\lambda=0$. Khi $0<c<5$, ràng buộc chặt tại $(\tfrac{3c}5,\tfrac{4c}5)$ với $M(c)=(5-c)^2$ và $\lambda=\tfrac{5-c}c$. Kiểm tra: $-\tfrac{dM}{d(c^2)}=-\tfrac{1}{2c}\tfrac{dM}{dc}=\tfrac{5-c}c=\lambda$.
11. Xét tối thiểu $f(x,y)=x$ với $g(x,y)=y=0$ và $h(x,y)=y-x^2=0$: tập khả thi chỉ có điểm $(0,0)$, nhưng $\nabla f(0,0)=(1,0)$ không phải tổ hợp tuyến tính của $\nabla g(0,0)=(0,1)$ và $\nabla h(0,0)=(0,1)$.
{: start="7"}

</details>

## Bài tập tổng hợp Demidovich (Chương 12)

Tuyển chọn $10$ bài tập Cực trị tự do và Cực trị có điều kiện Lagrange từ Demidovich (Chương 6, §11):

1. Tìm điểm dừng và cực trị của $z = x^2 + xy + y^2 - 2x - y$.
2. Phân loại điểm dừng của $z = x^3 + y^3 - 3xy$.
3. Kiểm tra điểm yên ngựa của $z = x^2 - y^2 + 4x$.
4. Tìm GTLN và GTNN của $z = x^2 - y^2$ trên đĩa đóng $x^2 + y^2 \le 1$.
5. Tìm GTLN và GTNN của $z = xy$ trên hình vuông $[0, 2] \times [0, 2]$.
6. Dùng nhân tử Lagrange tìm cực trị của $z = x + y$ với ràng buộc $x^2 + y^2 = 2$.
7. Tìm khoảng cách ngắn nhất từ gốc toạ độ đến đường thẳng $3x + 4y = 25$.
8. Tìm cực trị của $u = xyz$ với $x + y + z = 12$ ($x, y, z > 0$).
9. Tìm điểm trên mặt $z = xy + 1$ gần gốc toạ độ nhất.
10. Dùng bình phương tối thiểu tìm đường thẳng $y = ax + b$ khớp nhất với $(0, 1), (1, 2), (2, 4)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 12)</summary>

1. $2x + y = 2, x + 2y = 1 \implies (1, 0)$, Hessian xác định dương: cực tiểu $z = -1$.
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
- Hai ràng buộc: $\nabla f=\lambda\nabla g+\mu\nabla h$ khi hai gradient độc lập.
- Định lý bao: nhân tử là đạo hàm của giá trị tối ưu theo mức ràng buộc.
- Giá bóng (kinh tế), phản lực (cơ học).
- Ràng buộc bất đẳng thức dẫn tới điều kiện KKT với $\lambda\ge0$.
</div>
