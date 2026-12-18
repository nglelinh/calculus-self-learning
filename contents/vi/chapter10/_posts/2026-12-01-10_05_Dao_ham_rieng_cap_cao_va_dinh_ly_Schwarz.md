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
- phát biểu, chứng minh định lý Schwarz và nhận biết điều kiện khiến $f_{xy} \ne f_{yx}$;
- kiểm tra nghiệm của phương trình Laplace, phương trình nhiệt và phương trình sóng;
- hiểu vai trò đối xứng của ma trận Hessian trong tối ưu hóa và toán tử Laplace trong xử lý ảnh.

</div>

## 1. Bài toán mở đầu: Thứ tự lấy đạo hàm có quan trọng không?

Cho hàm $f(x, y) = x^3 y^2 + e^{xy}$. Hãy thử tính:
1. Lấy đạo hàm theo $x$ trước rồi theo $y$: $f_x = 3x^2 y^2 + y e^{xy} \implies f_{xy} = 6x^2 y + e^{xy} + xy e^{xy}$.
2. Lấy đạo hàm theo $y$ trước rồi theo $x$: $f_y = 2x^3 y + x e^{xy} \implies f_{yx} = 6x^2 y + e^{xy} + xy e^{xy}$.

**Câu hỏi:** Hai kết quả trùng khớp hoàn toàn! Phải chăng với mọi hàm số $f(x, y)$, thứ tự lấy đạo hàm hỗn hợp luôn đổi chỗ được cho nhau, hay có trường hợp ngoại lệ? Và tại sao các đạo hàm cấp hai lại tạo thành ngôn ngữ của cả vật lý cổ điển lẫn học máy?

## 2. Trực giác và Khám phá: Sai phân kép trên hình vuông nhỏ

![Định lý Schwarz: f_xy = f_yx]({{ site.baseurl }}/img/chapter10/10_05_schwarz_symmetry.svg)
*Tính đối xứng $f_{xy} = f_{yx}$ phản ánh việc lấy sai phân theo $x$ rồi $y$ hay theo $y$ rồi $x$ trên hình chữ nhật nhỏ cho cùng kết quả.*

Đạo hàm riêng cấp hai đo "tốc độ biến thiên của độ dốc" — tức **độ cong** của mặt:

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Đạo hàm riêng cấp hai thu được bằng cách lấy đạo hàm riêng của các đạo hàm riêng cấp một:

$$f_{xx}=\frac{\partial^2f}{\partial x^2},\quad f_{yy}=\frac{\partial^2f}{\partial y^2},\quad f_{xy}=(f_x)_y=\frac{\partial^2f}{\partial y\,\partial x},\quad f_{yx}=(f_y)_x=\frac{\partial^2f}{\partial x\,\partial y}.$$

$f_{xy}$ và $f_{yx}$ gọi là các **đạo hàm hỗn hợp**.
</div>

Về trực giác, xét một hình vuông nhỏ cạnh $h$ có bốn đỉnh $(a,b)$, $(a+h,b)$, $(a,b+h)$, $(a+h,b+h)$. Ta tính độ lệch giữa hai cạnh đối diện:

$$\Delta(h) = f(a+h,b+h) - f(a+h,b) - f(a,b+h) + f(a,b).$$

- Nhóm theo hàng ngang trước rồi trừ theo chiều dọc $\implies$ ta đo được sự thay đổi theo $y$ của $f_x$, tức $h^2 f_{xy}$.
- Nhóm theo cột dọc trước rồi trừ theo chiều ngang $\implies$ ta đo được sự thay đổi theo $x$ của $f_y$, tức $h^2 f_{yx}$.

Vì $\Delta(h)$ là **cùng một đại lượng** trên hình vuông đó, nếu $f_{xy}$ và $f_{yx}$ biến thiên liên tục quanh $(a, b)$, chúng buộc phải bằng nhau!

### Video ngắn: Đạo hàm riêng cấp cao và định lý Schwarz

{% include reel.html src="calc-1005-higher-partials-schwarz.mp4" caption="Ma trận Hessian và 4 đạo hàm riêng cấp 2, trực giác sai phân kép đối xứng, định lý Schwarz f_xy = f_yx cùng phản ví dụ Peano và các phương trình PDE cổ điển của vật lý (video có lời, khoảng 3 phút 8 giây)." %}

{% include reel.html src="calc-1005-schwarz-laplacian-pde.mp4" caption="Chuyên sâu: Ma trận Hessian, trực giác sai phân kép của định lý Schwarz, phản ví dụ Peano trái dấu tại gốc, ba PDE cổ điển và mặt nạ Laplace rời rạc tách biên ảnh (video có lời, khoảng 3 phút 7 giây)." %}

## 3. Định lý Schwarz, Chứng minh và Phản ví dụ

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Schwarz / Clairaut).** Nếu $f_{xy}$ và $f_{yx}$ tồn tại trong một lân cận của $(a,b)$ và liên tục tại $(a,b)$ thì $f_{xy}(a,b)=f_{yx}(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét $\Delta(h)=f(a+h,b+h)-f(a+h,b)-f(a,b+h)+f(a,b)$ với $h\ne 0$ nhỏ:

- *Cách 1:* Đặt $\varphi(x)=f(x,b+h)-f(x,b)$, thì $\Delta=\varphi(a+h)-\varphi(a)$. Theo định lý Lagrange, có $\theta_1\in(0,1)$ sao cho $\Delta=h\varphi\'(a+\theta_1h)=h\big[f_x(a+\theta_1h,b+h)-f_x(a+\theta_1h,b)\big]$. Dùng Lagrange lần nữa cho biến $y$ được $\Delta=h^2f_{xy}(a+\theta_1h,b+\theta_2h)$.
- *Cách 2:* Đặt $\psi(y)=f(a+h,y)-f(a,y)$ và lập luận tương tự theo biến $y$ rồi biến $x$ cho $\Delta=h^2f_{yx}(a+\theta_3h,b+\theta_4h)$.

Suy ra $f_{xy}(a+\theta_1h,b+\theta_2h)=f_{yx}(a+\theta_3h,b+\theta_4h)$. Cho $h\to 0$, nhờ tính liên tục tại $(a,b)$, ta được $f_{xy}(a,b)=f_{yx}(a,b)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phản ví dụ khi mất tính liên tục).** Xét $f(x,y)=\dfrac{xy(x^2-y^2)}{x^2+y^2}$ với $f(0,0)=0$.
- Với $y$ cố định, $f_x(0,y)=\lim_{h\to 0}\tfrac{f(h,y)}{h}=\lim_{h\to 0}\tfrac{y(h^2-y^2)}{h^2+y^2}=-y \implies f_{xy}(0,0)=-1$.
- Tương tự $f_y(x,0)=x \implies f_{yx}(0,0)=1$.

Hai đạo hàm hỗn hợp khác nhau! Định lý Schwarz không áp dụng được vì $f_{xy}$ bị gián đoạn tại gốc.
</div>

## 4. Các phương trình đạo hàm riêng cổ điển

<div class="content-box insight-box textbook-block" markdown="1">
- **Laplace:** $u_{xx}+u_{yy}=0$ (điện thế, nhiệt độ cân bằng). Nghiệm gọi là hàm **điều hòa**: $x^2-y^2$, $e^x\sin y$, $\ln(x^2+y^2)$ (ngoài gốc).
- **Nhiệt:** $u_t=k\,u_{xx}$: $u=e^{-kt}\sin x$ (bài 10_03).
- **Sóng:** $u_{tt}=c^2u_{xx}$: $u=F(x-ct)+G(x+ct)$ với mọi $F, G$ khả vi hai lần (nghiệm d'Alembert mô tả hai sóng truyền ngược chiều với tốc độ $c$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Kiểm tra $u=\ln(x^2+y^2)$ ($(x,y)\ne(0,0)$): $u_x=\tfrac{2x}{x^2+y^2}$, $u_{xx}=\tfrac{2(y^2-x^2)}{(x^2+y^2)^2}$; do đối xứng $u_{yy}=\tfrac{2(x^2-y^2)}{(x^2+y^2)^2}$. Tổng $u_{xx}+u_{yy}=0$: $u$ là hàm điều hòa (mô tả điện thế của dây dẫn thẳng dài tích điện).
</div>

## 5. Ứng dụng

**Học máy: ma trận Hessian.** Ma trận $H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{pmatrix}$ mô tả độ cong của hàm mất mát. Nhờ định lý Schwarz, $H$ **đối xứng**, nên luôn có các trị riêng thực và các trục cong chính trực giao (nền tảng phân loại cực trị ở chương 12). Phương pháp Newton nhiều biến dùng bước $-H^{-1}\nabla f$; trong học sâu, các bộ tối ưu như Adam hay K-FAC xấp xỉ độ cong từ $H$ để tránh chi phí nghịch đảo ma trận hàng triệu chiều.

**Xử lý ảnh: toán tử Laplace.** Với ảnh số $u(i,j)$, xấp xỉ $u_{xx}\approx u(i+1,j)-2u(i,j)+u(i-1,j)$ (cộng hai khai triển Taylor, bài 08_01) cho toán tử Laplace rời rạc $\begin{pmatrix}0&1&0\\1&-4&1\\0&1&0\end{pmatrix}$. Giá trị của tích chập này bật mạnh tại nơi cường độ sáng đổi đột ngột, giúp phát hiện cạnh và làm nét ảnh.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính mọi đạo hàm cấp hai của $f=x^4-3x^2y^3$.
2. Tính mọi đạo hàm cấp hai của $f=\sin(x+2y)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $f_{xx}=12x^2-6y^3$, $f_{yy}=-18x^2y$, $f_{xy}=f_{yx}=-18xy^2$.
2. $f_{xx}=-\sin(x+2y)$, $f_{xy}=f_{yx}=-2\sin(x+2y)$, $f_{yy}=-4\sin(x+2y)$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Hàm nào điều hòa: $x^3-3xy^2$, $x^2+y^2$, $e^{-y}\cos x$?
4. Với $k>0$, tìm $\lambda$ để $u=e^{\lambda t}\sin(3x)$ thỏa $u_t=k\,u_{xx}$. Giải thích ý nghĩa vật lý của dấu và độ lớn $\lambda$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $x^3-3xy^2$: $6x-6x=0$, điều hòa. $x^2+y^2$: $2+2\ne 0$. $e^{-y}\cos x$: $-e^{-y}\cos x+e^{-y}\cos x=0$, điều hòa.
4. $\lambda=-9k$: dấu âm cho biết biên độ nhiệt tắt dần theo thời gian, và tần số không gian càng cao ($3x$) thì tắt càng nhanh ($9k$).
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Kiểm tra chi tiết các giới hạn trong Ví dụ 1, và chứng minh $f_{xy}$ không liên tục tại gốc.
6. Chứng minh nếu $u(x,y)$ điều hòa thì $u_x$ cũng điều hòa (giả sử $u$ có đạo hàm riêng cấp ba liên tục).
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Với $(x,y)\ne(0,0)$, tính trực tiếp cho $f_{xy}=\tfrac{x^6+9x^4y^2-9x^2y^4-y^6}{(x^2+y^2)^3}$. Dọc trục $Ox$ giá trị là $1$, dọc trục $Oy$ là $-1$: không có giới hạn tại gốc.
6. $(u_x)_{xx}+(u_x)_{yy}=(u_{xx}+u_{yy})_x=0$, đổi thứ tự lấy đạo hàm nhờ định lý Schwarz.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Định lý Schwarz đảm bảo với hàm $C^2$, ma trận Hessian $H$ luôn đối xứng. Điều này giúp ích gì khi tìm cực trị hàm nhiều biến (so với một ma trận vuông bất kỳ không đối xứng)?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Theo định lý phổ (Đại số tuyến tính), ma trận đối xứng thực luôn chéo hóa trực giao được với mọi trị riêng đều thực, giúp xác định rõ độ cong dương (cực tiểu), âm (cực đại), hay trái dấu (yên ngựa) theo các trục vuông góc.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Với hàm $n$ biến $f(x_1, \dots, x_n)$ thuộc lớp $C^k$, có tối đa bao nhiêu đạo hàm riêng cấp $k$ *khác nhau* (sau khi gộp các đạo hàm hỗn hợp có cùng số lần lấy theo từng biến)?
{: start="8"}

## Bài tập tổng hợp Demidovich (Chương 10)

Tuyển chọn $10$ bài tập Hàm nhiều biến & Đạo hàm riêng từ Demidovich (Chương 6, §1–§7):

1. Tìm miền xác định của $z = \sqrt{1 - x^2 - y^2} + \ln(x + y)$.
2. Tính giới hạn $\lim_{(x,y)\to(0,0)}\dfrac{xy}{x^2 + y^2}$ (chỉ ra có tồn tại không).
3. Tính $f_x, f_y$ của $f(x, y) = \arctan\dfrac{y}{x}$ ($x \ne 0$).
4. Chứng minh $u(x, y) = \ln(x^2 + y^2)$ thỏa phương trình Laplace $u_{xx} + u_{yy} = 0$ ($(x, y) \ne (0, 0)$).
5. Viết phương trình mặt phẳng tiếp xúc của $z = x^2 + y^2$ tại điểm $(1, -2, 5)$.
6. Tính vi phân toàn phần $dz$ của $z = x^y$ ($x > 0$).
7. Dùng vi phân toàn phần của $f(x, y) = \sqrt{x^2 + y^2}$ tính gần đúng $\sqrt{(3{,}02)^2 + (3{,}97)^2}$ quanh $(3, 4)$.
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
- Định lý Schwarz: nếu $f_{xy}, f_{yx}$ liên tục tại $(a,b)$ thì $f_{xy}=f_{yx}$; nếu mất liên tục có thể khác nhau.
- Các phương trình Laplace, nhiệt, sóng đều dùng đạo hàm riêng cấp hai để mô tả cân bằng và lan truyền.
- Ma trận Hessian đối xứng mô tả độ cong trong tối ưu hóa; toán tử Laplace rời rạc phát hiện cạnh trong ảnh.
</div>
