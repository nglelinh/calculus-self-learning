---
layout: post
title: "Cực trị có điều kiện, nhân tử Lagrange"
chapter: '12'
order: 3
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Phương pháp nhân tử Lagrange với một ràng buộc, chứng minh bằng hàm ẩn và tiếp tuyến đường mức; hộp có thể tích lớn nhất với diện tích cho trước; tối đa hoá thoả dụng với ràng buộc ngân sách."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải bài toán cực trị của $f$ với ràng buộc $g=c$ bằng hệ $\nabla f=\lambda\nabla g$, $g=c$;
- chứng minh điều kiện Lagrange và hiểu nó qua hình ảnh đường mức tiếp xúc;
- nhận ra khi phương pháp thất bại ($\nabla g=0$).

</div>

## Vì sao cần bài này

Hầu hết bài toán tối ưu có ràng buộc: tối đa thoả dụng trong ngân sách, tối đa thể tích với lượng vật liệu cho trước, tối thiểu năng lượng trên một mặt. Thế ràng buộc vào để khử biến thường rối hoặc không làm được. Lagrange cho một điều kiện hình học gọn gàng và đối xứng.

## Định lý Lagrange

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Giả sử $f$, $g$ có đạo hàm riêng liên tục, $f$ đạt cực trị địa phương trên tập $\lbrace g=c\rbrace$ tại $a$, và $\nabla g(a)\ne0$. Khi đó có số $\lambda$ (nhân tử Lagrange) sao cho

$$\nabla f(a)=\lambda\nabla g(a).$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (hai biến).** Vì $\nabla g(a)\ne0$, theo định lý hàm ẩn (bài 11_03), gần $a$ tập $g=c$ là đồ thị của một hàm khả vi ($y=\varphi(x)$ hoặc $x=\psi(y)$), nên có thể tham số hoá bởi đường cong khả vi $r(t)$ với $r(0)=a$, $r\'(0)\ne0$. Hàm $t\mapsto f(r(t))$ đạt cực trị tại $t=0$, nên $\nabla f(a)\cdot r\'(0)=0$. Mặt khác $g(r(t))=c$ cho $\nabla g(a)\cdot r\'(0)=0$. Trong mặt phẳng, hai vectơ cùng vuông góc với vectơ khác 0 $r\'(0)$ thì song song; vì $\nabla g(a)\ne0$, có $\lambda$ với $\nabla f(a)=\lambda\nabla g(a)$.

Trong ba biến, lập luận tương tự cho mọi đường cong trên mặt $g=c$ qua $a$: $\nabla f(a)$ vuông góc với mặt phẳng tiếp xúc, tức song song với pháp tuyến $\nabla g(a)$.
</div>

Hình ảnh: đi dọc đường ràng buộc, giá trị $f$ tăng hay giảm khi ta cắt ngang các đường mức của $f$. Tại cực trị, đường ràng buộc *tiếp xúc* với một đường mức, nên hai pháp tuyến $\nabla f$ và $\nabla g$ song song.

{% include reel.html src="lagrange-tangent-contours.mp4" caption="Đường mức xy = c phồng dần cho tới khi vừa chạm elip x²/4 + y² = 1; tại điểm chạm ∇f song song ∇g; cực tiểu −1 với λ âm, ý nghĩa của λ khi nới ràng buộc (giá bóng), và bài toán hàng rào x + 2y = 2 (video không lời, khoảng 3 phút 5 giây)." %}

{% include interactive-frame.html path="interactives/chapter12/lagrange.html" title="Nhân tử Lagrange" description="Đi dọc ràng buộc; tại cực trị ∇f song song với ∇g." height="700px" %}

**Cách giải.** Giải hệ $\nabla f=\lambda\nabla g$, $g=c$ (ba phương trình, ba ẩn $x,y,\lambda$ trong hai biến). So sánh $f$ tại các nghiệm; nếu tập ràng buộc đóng, bị chặn thì giá trị lớn nhất, nhỏ nhất nằm trong số đó (cùng các điểm có $\nabla g=0$, nếu có).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cực trị của $f=x^2+2y^2$ trên đường tròn $x^2+y^2=1$. Hệ: $2x=2\lambda x$, $4y=2\lambda y$. Nếu $x\ne0$ thì $\lambda=1$, kéo theo $y=0$, $x=\pm1$, $f=1$. Nếu $x=0$ thì $y=\pm1$ ($\lambda=2$), $f=2$. Lớn nhất $2$, nhỏ nhất $1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hộp thể tích lớn nhất).** Tối đa $V=xyz$ với diện tích $2(xy+yz+zx)=24$, $x,y,z>0$. Hệ:

$$yz=2\lambda(y+z),\quad xz=2\lambda(x+z),\quad xy=2\lambda(x+y).$$

Nhân phương trình đầu với $x$, phương trình thứ hai với $y$ và trừ: $2\lambda z(x-y)=0$. Vì $\lambda\ne0$ (nếu không thì $yz=0$), $x=y$; tương tự $y=z$. Từ ràng buộc $6x^2=24$, $x=2$: hình lập phương cạnh $2$, $V=8$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Thoả dụng và ngân sách).** Tối đa $U=x^{1/2}y^{1/2}$ với $2x+3y=60$. Hệ $U_x=2\lambda$, $U_y=3\lambda$ cho $\dfrac{U_x}{U_y}=\dfrac yx=\dfrac23$: tỉ lệ thay thế biên (bài 11_03) bằng tỉ lệ giá. Vậy $y=2x/3$, $4x=60$, $x=15$, $y=10$, $\lambda=U_x/2\approx0.204$. Ý nghĩa của $\lambda$ ở bài 12_05.
</div>

## Khi phương pháp thất bại

Điều kiện $\nabla g(a)\ne0$ là cần thiết. Tối thiểu $f=x$ trên đường $y^2=x^3$: vì $x^3=y^2\ge0$ nên $x\ge0$, nhỏ nhất tại $(0,0)$. Nhưng $\nabla f=(1,0)$ và $\nabla g=(-3x^2,2y)=(0,0)$ tại gốc, nên không có $\lambda$ nào. Phải luôn kiểm tra riêng các điểm $\nabla g=0$.

## Bài tập

**Cơ bản.**

1. Cực trị của $x+y$ trên $x^2+y^2=2$.
2. Giá trị nhỏ nhất của $x^2+y^2$ trên đường thẳng $x+2y=5$.

<details markdown="1">
<summary>Đáp án</summary>

1. $1=2\lambda x=2\lambda y$ nên $x=y=\pm1$: lớn nhất $2$, nhỏ nhất $-2$.
2. $(x,y)=\lambda(1,2)/2$ nên $y=2x$, $x=1$, $y=2$, giá trị $5$.

</details>

**Trung bình.**

3. Tìm điểm trên mặt phẳng $x+2y+2z=9$ gần gốc nhất.
4. Tìm giá trị lớn nhất của $xy$ trên elip $\dfrac{x^2}8+\dfrac{y^2}2=1$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $(x,y,z)$ tỉ lệ với $(1,2,2)$: $(1,2,2)$, khoảng cách $3$.
4. $y=\lambda x/4$, $x=\lambda y$ cho $\lambda=\pm2$; với $x=2y$: $y^2=1$, giá trị lớn nhất $xy=2$ tại $\pm(2,1)$.
{: start="3"}

</details>

**Nâng cao.**

5. Dùng Lagrange chứng minh bất đẳng thức AM-GM cho ba số dương: $xyz\le\big(\tfrac{x+y+z}3\big)^3$.
6. Giải thích bằng hình vẽ đường mức vì sao trong ví dụ 1, điểm $(\pm1,0)$ cho giá trị nhỏ nhất.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Tối đa $xyz$ với $x+y+z=S$: $yz=xz=xy=\lambda$ cho $x=y=z=S/3$. Tập ràng buộc với $x,y,z\ge0$ là tam giác đóng và $xyz=0$ trên cạnh, nên đó là giá trị lớn nhất.
6. Đường mức $x^2+2y^2=k$ là elip dẹt theo trục $y$. Elip nhỏ nhất chạm đường tròn có $k=1$, chạm tại $(\pm1,0)$; elip lớn nhất còn chạm có $k=2$, tại $(0,\pm1)$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tìm cực trị của $f(x,y)=x^2+2xy+3y^2$ với điều kiện $x-y=1$.
8. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y,z)=x-2y+2z$ trên mặt cầu $x^2+y^2+z^2=9$.
9. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y)=x^4+y^4$ trên đường tròn $x^2+y^2=1$.
10. Dùng nhân tử Lagrange tìm kích thước hình trụ đóng (có hai đáy) thể tích $V$ cố định sao cho diện tích toàn phần nhỏ nhất.
11. Dùng nhân tử Lagrange tìm giá trị lớn nhất của $f(x,y,z)=x^a y^b z^c$ ($a,b,c>0$) với $x+y+z=S$ ($x,y,z>0$), từ đó suy ra bất đẳng thức AM-GM có trọng số.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $2x+2y=\lambda$, $2x+6y=-\lambda\Rightarrow 4x+8y=0\Rightarrow x=-2y$. Thay vào $x-y=1$ được $(2/3,-1/3)$, $f_{\min}=1/3$.
8. $(1,-2,2)=2\lambda(x,y,z)$ cho $(x,y,z)=\pm(1,-2,2)$. Giá trị lớn nhất $9$ tại $(1,-2,2)$, nhỏ nhất $-9$ tại $(-1,2,-2)$.
9. $4x^3=2\lambda x$, $4y^3=2\lambda y$. Nếu $x=0$ được $(0,\pm1)$ với $f=1$; tương tự $(\pm1,0)$ cho $f=1$. Nếu $x,y\ne0$ thì $x^2=y^2=\tfrac12$, cho $(\pm\tfrac1{\sqrt2},\pm\tfrac1{\sqrt2})$ với $f_{\min}=\tfrac12$.
10. Tối thiểu $S=2\pi r^2+2\pi rh$ với $\pi r^2 h=V$: $4\pi r+2\pi h=2\lambda\pi rh$ và $2\pi r=\lambda\pi r^2$, suy ra $h=2r$ (chiều cao bằng đường kính đáy).
11. Tối đa $\ln f=a\ln x+b\ln y+c\ln z$ với $x+y+z=S$ cho $\tfrac ax=\tfrac by=\tfrac cz=\lambda$, nên $x=\tfrac{aS}{a+b+c}$, $y=\tfrac{bS}{a+b+c}$, $z=\tfrac{cS}{a+b+c}$. Suy ra $x^a y^b z^c\le\left(\tfrac{ax_0+by_0+cz_0}{a+b+c}\right)^{a+b+c}$ (viết lại với $x=ax_0$, v.v.).
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tại cực trị có điều kiện (với $\nabla g\ne0$): $\nabla f=\lambda\nabla g$.
- Hình học: đường mức của $f$ tiếp xúc với đường ràng buộc.
- Giải hệ $\nabla f=\lambda\nabla g$, $g=c$ rồi so sánh giá trị; kiểm tra riêng điểm $\nabla g=0$.
- Kinh tế: tỉ lệ thay thế biên bằng tỉ lệ giá.
</div>
