---
layout: post
title: "Đạo hàm riêng cấp cao và định lý Schwarz"
chapter: '10'
order: 5
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Đạo hàm riêng cấp hai và cao hơn; định lý Schwarz về đạo hàm hỗn hợp với chứng minh và phản ví dụ; phương trình Laplace, nhiệt, sóng; ma trận Hessian và toán tử Laplace trong xử lý ảnh."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính các đạo hàm riêng cấp hai $f_{xx}$, $f_{xy}$, $f_{yx}$, $f_{yy}$ và cấp cao hơn;
- phát biểu, chứng minh định lý Schwarz và biết khi nào nó không áp dụng được;
- kiểm tra một hàm có thoả phương trình Laplace, phương trình nhiệt, phương trình sóng không;
- hiểu vai trò của ma trận Hessian.

</div>

## Vì sao cần bài này

Đạo hàm cấp hai của hàm một biến cho biết độ cong, và dùng để phân loại cực trị. Với hàm nhiều biến, các đạo hàm cấp hai tạo thành **ma trận Hessian**, nền tảng của phân loại cực trị (chương 12) và các phương pháp tối ưu bậc hai. Các định luật vật lý cơ bản (nhiệt, sóng, điện thế) đều là phương trình với đạo hàm riêng cấp hai.

## Đạo hàm riêng cấp hai

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Lấy đạo hàm riêng của các đạo hàm riêng:

$$f_{xx}=\frac{\partial^2f}{\partial x^2},\quad f_{yy}=\frac{\partial^2f}{\partial y^2},\quad f_{xy}=(f_x)_y=\frac{\partial^2f}{\partial y\,\partial x},\quad f_{yx}=(f_y)_x=\frac{\partial^2f}{\partial x\,\partial y}.$$

$f_{xy}$ và $f_{yx}$ gọi là **đạo hàm hỗn hợp**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f=x^3y^2+e^{xy}$. Ta có $f_x=3x^2y^2+ye^{xy}$, $f_y=2x^3y+xe^{xy}$, và

$$f_{xx}=6xy^2+y^2e^{xy},\quad f_{yy}=2x^3+x^2e^{xy},\quad f_{xy}=6x^2y+e^{xy}+xye^{xy}=f_{yx}.$$

</div>

Hai đạo hàm hỗn hợp bằng nhau không phải ngẫu nhiên.

## Định lý Schwarz

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Schwarz, còn gọi là Clairaut).** Nếu $f_{xy}$ và $f_{yx}$ tồn tại gần $(a,b)$ và liên tục tại $(a,b)$ thì $f_{xy}(a,b)=f_{yx}(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét "sai phân kép" với $h\ne0$ nhỏ:

$$\Delta(h)=f(a+h,b+h)-f(a+h,b)-f(a,b+h)+f(a,b).$$

*Cách 1.* Đặt $\varphi(x)=f(x,b+h)-f(x,b)$, thì $\Delta=\varphi(a+h)-\varphi(a)$. Theo định lý Lagrange, $\Delta=h\varphi\'(a+\theta_1h)=h\big[f_x(a+\theta_1h,b+h)-f_x(a+\theta_1h,b)\big]$. Áp dụng định lý Lagrange lần nữa cho $y\mapsto f_x(a+\theta_1h,y)$: $\Delta=h^2f_{xy}(a+\theta_1h,b+\theta_2h)$.

*Cách 2.* Đặt $\psi(y)=f(a+h,y)-f(a,y)$, thì $\Delta=\psi(b+h)-\psi(b)$, và lập luận tương tự cho $\Delta=h^2f_{yx}(a+\theta_3h,b+\theta_4h)$.

Vậy $f_{xy}(a+\theta_1h,b+\theta_2h)=f_{yx}(a+\theta_3h,b+\theta_4h)$. Cho $h\to0$, cả hai điểm dần về $(a,b)$, và tính liên tục cho $f_{xy}(a,b)=f_{yx}(a,b)$.
</div>

Hệ quả: với hàm có các đạo hàm riêng cấp $n$ liên tục, thứ tự lấy đạo hàm không quan trọng. Hàm hai biến chỉ có $3$ đạo hàm cấp hai khác nhau và $4$ đạo hàm cấp ba khác nhau ($f_{xxx}$, $f_{xxy}$, $f_{xyy}$, $f_{yyy}$).

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phản ví dụ).** $f(x,y)=\dfrac{xy(x^2-y^2)}{x^2+y^2}$, $f(0,0)=0$. Với $y$ cố định, $f_x(0,y)=\lim_{h\to0}\tfrac{f(h,y)}h=\lim_{h\to0}\tfrac{y(h^2-y^2)}{h^2+y^2}=-y$, nên $f_{xy}(0,0)=-1$. Tương tự $f_y(x,0)=x$, nên $f_{yx}(0,0)=1$. Hai đạo hàm hỗn hợp khác nhau; định lý Schwarz không áp dụng vì $f_{xy}$ không liên tục tại gốc.
</div>

## Các phương trình đạo hàm riêng cổ điển

<div class="content-box insight-box textbook-block" markdown="1">
- **Laplace** $u_{xx}+u_{yy}=0$ (điện thế, nhiệt độ cân bằng). Nghiệm gọi là hàm **điều hoà**: $x^2-y^2$, $e^x\sin y$, $\ln(x^2+y^2)$ (ngoài gốc).
- **Nhiệt** $u_t=k\,u_{xx}$: $u=e^{-kt}\sin x$ (bài 10_03).
- **Sóng** $u_{tt}=c^2u_{xx}$: $u=F(x-ct)+G(x+ct)$ với $F$, $G$ bất kỳ khả vi hai lần (nghiệm d'Alembert): hai sóng chạy ngược chiều với tốc độ $c$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $u=\ln(x^2+y^2)$: $u_x=\tfrac{2x}{x^2+y^2}$, $u_{xx}=\tfrac{2(y^2-x^2)}{(x^2+y^2)^2}$; do đối xứng $u_{yy}=\tfrac{2(x^2-y^2)}{(x^2+y^2)^2}$. Tổng bằng 0: $u$ điều hoà ngoài gốc. Đây (nhân hằng số) là điện thế của một dây dẫn thẳng dài tích điện.
</div>

## Ứng dụng

**Học máy: ma trận Hessian.** Ma trận $H=\begin{pmatrix}f_{xx}&f_{xy}\\\\f_{yx}&f_{yy}\end{pmatrix}$ mô tả độ cong của hàm mất mát. Theo định lý Schwarz, $H$ đối xứng, nên có các trị riêng thực và các hướng cong chính vuông góc nhau. Phương pháp Newton nhiều biến dùng bước $-H^{-1}\nabla f$; trong học sâu, người ta xấp xỉ $H$ (Adam, K-FAC) vì $H$ quá lớn để tính đầy đủ.

**Xử lý ảnh: toán tử Laplace.** Với ảnh $u(i,j)$, sai phân $u_{xx}\approx u(i+1,j)-2u(i,j)+u(i-1,j)$ (cộng hai khai triển Taylor, bài 08_01) cho Laplace rời rạc với nhân $\begin{pmatrix}0&1&0\\\\1&-4&1\\\\0&1&0\end{pmatrix}$. Giá trị lớn tại những nơi cường độ đổi đột ngột, nên toán tử này dùng để phát hiện cạnh và làm nét ảnh.

## Bài tập

**Cơ bản.**

1. Tính mọi đạo hàm cấp hai của $f=x^4-3x^2y^3$.
2. Tính mọi đạo hàm cấp hai của $f=\sin(x+2y)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $f_{xx}=12x^2-6y^3$, $f_{yy}=-18x^2y$, $f_{xy}=f_{yx}=-18xy^2$.
2. $f_{xx}=-\sin(x+2y)$, $f_{xy}=f_{yx}=-2\sin(x+2y)$, $f_{yy}=-4\sin(x+2y)$.

</details>

**Trung bình.**

3. Hàm nào điều hoà: $x^3-3xy^2$, $x^2+y^2$, $e^{-y}\cos x$?
4. Với $k>0$, tìm $\lambda$ để $u=e^{\lambda t}\sin(3x)$ thoả $u_t=k\,u_{xx}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $x^3-3xy^2$: $6x-6x=0$, điều hoà. $x^2+y^2$: $2+2\ne0$. $e^{-y}\cos x$: $-e^{-y}\cos x+e^{-y}\cos x=0$, điều hoà.
4. $\lambda=-9k$: tần số cao hơn tắt nhanh hơn.
{: start="3"}

</details>

**Nâng cao.**

5. Kiểm tra chi tiết các giới hạn trong ví dụ 2, và chứng minh $f_{xy}$ không liên tục tại gốc.
6. Chứng minh nếu $u(x,y)$ điều hoà thì $u_x$ cũng điều hoà (giả sử $u$ có đạo hàm riêng cấp ba liên tục).
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Với $(x,y)\ne(0,0)$, tính trực tiếp cho $f_{xy}=\tfrac{x^6+9x^4y^2-9x^2y^4-y^6}{(x^2+y^2)^3}$. Dọc trục $Ox$ giá trị là 1, dọc trục $Oy$ là $-1$: không có giới hạn tại gốc.
6. $(u_x)_{xx}+(u_x)_{yy}=(u_{xx}+u_{yy})_x=0$, đổi thứ tự lấy đạo hàm nhờ định lý Schwarz.
{: start="5"}

</details>

## Bài tập tổng hợp Demidovich (Chương 10)

Tuyển chọn $10$ bài tập Hàm nhiều biến & Đạo hàm riêng từ Demidovich (Chương 6, §1–§7):

1. Tìm miền xác định của $z = \sqrt{1 - x^2 - y^2} + \ln(x + y)$.
2. Tính giới hạn $\lim_{(x,y)\to(0,0)}\dfrac{xy}{x^2 + y^2}$ (chỉ ra có tồn tại không).
3. Tính $f_x, f_y$ của $f(x, y) = \arctan\dfrac{y}{x}$ ($x \ne 0$).
4. Chứng minh $u(x, y) = \ln(x^2 + y^2)$ thoả phương trình Laplace $u_{xx} + u_{yy} = 0$ ($(x, y) \ne (0, 0)$).
5. Viết phương trình mặt phẳng tiếp xúc của $z = x^2 + y^2$ tại điểm $(1, -2, 5)$.
6. Tính vi phân toàn phần $dz$ của $z = x^y$ ($x > 0$).
7. Tính gần đúng $\sqrt{(1{,}02)^2 + (1{,}97)^2}$? Thay bằng $f(x, y) = \sqrt{x^2 + y^2}$ tại $(3{,}02; 3{,}97)$ quanh $(3, 4)$.
8. Kiểm chứng định lý Schwarz ($f_{xy} = f_{yx}$) cho $f(x, y) = x^2 \sin y + y e^x$.
9. Kiểm chứng công thức Euler $x u_x + y u_y = n u$ cho $u(x, y) = \dfrac{x^3 + y^3}{x + y}$.
10. Tính $\dfrac{\partial^2 z}{\partial x \partial y}$ của $z = \ln(x^2 + y)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 10)</summary>

1. Hình tròn đóng $x^2 + y^2 \le 1$ giao nửa mặt phẳng $x + y > 0$.
2. Dọc $y = kx$, giá trị bằng $\dfrac{k}{1+k^2}$ phụ thuộc $k \implies$ không tồn tại.
3. $f_x = \dfrac{-y}{x^2 + y^2}$, $f_y = \dfrac{x}{x^2 + y^2}$.
4. $u_{xx} = \dfrac{2(y^2 - x^2)}{(x^2+y^2)^2}$, $u_{yy} = \dfrac{2(x^2 - y^2)}{(x^2+y^2)^2} \implies u_{xx} + u_{yy} = 0$.
5. $z - 5 = 2(x - 1) - 4(y + 2) \iff 2x - 4y - z = 5$.
6. $dz = y x^{y-1}\,dx + x^y \ln x\,dy$.
7. $5 + \tfrac{3}{5}(0{,}02) + \tfrac{4}{5}(-0{,}03) = 5 + 0{,}012 - 0{,}024 = 4{,}988$.
8. $f_{xy} = f_{yx} = 2x\cos y + e^x$.
9. Bậc thuần nhất $n = 2 \implies x u_x + y u_y = 2u$.
10. $z_x = \dfrac{2x}{x^2+y} \implies z_{xy} = -\dfrac{2x}{(x^2+y)^2}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đạo hàm cấp hai: $f_{xx}$, $f_{yy}$ và hai đạo hàm hỗn hợp $f_{xy}$, $f_{yx}$.
- Schwarz: nếu đạo hàm hỗn hợp liên tục thì $f_{xy}=f_{yx}$; phản ví dụ $\tfrac{xy(x^2-y^2)}{x^2+y^2}$.
- Phương trình Laplace, nhiệt, sóng dùng đạo hàm riêng cấp hai.
- Hessian đối xứng mô tả độ cong; Laplace rời rạc phát hiện cạnh trong ảnh.
</div>
