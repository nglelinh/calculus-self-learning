---
layout: post
title: "Công thức Taylor nhiều biến"
chapter: '11'
order: 4
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Xấp xỉ bậc hai bằng gradient và ma trận Hessian, chứng minh qua hàm một biến g(t)=f(a+th); dạng toàn phương và điểm tới hạn; phương pháp Newton trong tối ưu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- viết khai triển Taylor bậc hai $f(a+h)\approx f(a)+\nabla f(a)\cdot h+\tfrac12h^\top H(a)h$;
- chứng minh công thức bằng cách đưa về một biến;
- dùng xấp xỉ bậc hai để ước lượng giá trị và hiểu phương pháp Newton.

</div>

## Vì sao cần bài này

Xấp xỉ tuyến tính (bài 10_04) là mặt phẳng tiếp xúc; nó không thấy được mặt cong lên hay cong xuống. Xấp xỉ bậc hai thêm độ cong, mô tả bằng ma trận Hessian. Đây là cơ sở để phân loại cực trị ở chương 12 và của phương pháp Newton trong tối ưu.

## Công thức

Với $h=(h_1,h_2)$ và ma trận Hessian $H=\begin{pmatrix}f_{xx}&f_{xy}\\\\f_{xy}&f_{yy}\end{pmatrix}$ (đối xứng nhờ định lý Schwarz):

$$h^\top Hh=f_{xx}h_1^2+2f_{xy}h_1h_2+f_{yy}h_2^2.$$

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Taylor bậc hai).** Nếu $f$ có các đạo hàm riêng cấp hai liên tục gần $a$ thì

$$f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12h^\top H(a)h+R(h),\qquad\frac{R(h)}{\lVert h\rVert^2}\to0\ \text{khi}\ h\to0.$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cố định $h$ nhỏ và đặt $g(t)=f(a+th)$, $t\in[0,1]$. Theo quy tắc chuỗi,

$$g'(t)=\nabla f(a+th)\cdot h,\qquad g''(t)=h^\top H(a+th)\,h.$$

(Lấy đạo hàm $g\'(t)=f_xh_1+f_yh_2$ thêm lần nữa, rồi gộp $f_{xy}=f_{yx}$.) Công thức Taylor một biến với phần dư Lagrange (bài 08_01) cho $g(1)=g(0)+g\'(0)+\tfrac12g\'\'(\theta)$ với $\theta\in(0,1)$. Do đó

$$R(h)=\tfrac12h^\top\big(H(a+\theta h)-H(a)\big)h,\qquad\lvert R(h)\rvert\le\tfrac12\lVert H(a+\theta h)-H(a)\rVert\,\lVert h\rVert^2,$$

với $\lVert\cdot\rVert$ của ma trận là chuẩn toán tử. Các đạo hàm cấp hai liên tục nên $H(a+\theta h)\to H(a)$, vậy $R(h)/\lVert h\rVert^2\to0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f=e^x\cos y$ tại $(0,0)$: $f=1$, $\nabla f=(1,0)$, $H=\begin{pmatrix}1&0\\\\0&-1\end{pmatrix}$. Vậy

$$e^x\cos y\approx1+x+\tfrac12(x^2-y^2).$$

Tại $(0.1,0.2)$: xấp xỉ $1.085$, giá trị đúng $1.08314$; xấp xỉ tuyến tính $1.1$ kém hơn nhiều.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $f=\ln(1+x+2y)$ tại $(0,0)$: $\nabla f=(1,2)$, $H=-\begin{pmatrix}1&2\\\\2&4\end{pmatrix}$, nên $f\approx(x+2y)-\tfrac12(x+2y)^2$, đúng là khai triển $\ln(1+u)\approx u-u^2/2$ với $u=x+2y$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Xem trước chương 12).** $f=x^2+xy+y^2$ có $\nabla f(0,0)=0$ và $H=\begin{pmatrix}2&1\\\\1&2\end{pmatrix}$ với trị riêng $1$ và $3$, đều dương. Gần gốc $f\approx\tfrac12h^\top Hh>0$, nên gốc là cực tiểu.
</div>

## Ứng dụng: phương pháp Newton (tối ưu, học máy)

Thay $f$ bằng mô hình bậc hai $m(h)=f(a)+\nabla f\cdot h+\tfrac12h^\top Hh$ rồi cực tiểu mô hình: $\nabla m=\nabla f+Hh=0$, nên

$$h=-H^{-1}\nabla f.$$

Với $L=(w_1-1)^2+10w_2^2$ từ $(0,1)$ ở bài 11_02: $\nabla L=(-2,20)$, $H=\operatorname{diag}(2,20)$, $h=(1,-1)$, đến ngay cực tiểu $(1,0)$ sau một bước, không phụ thuộc các đường mức dẹt. Cái giá là phải tính và giải hệ với $H$, rất đắt khi có hàng triệu tham số.

**Vật lý.** Gần vị trí cân bằng $\nabla V=0$, thế năng $V\approx V_0+\tfrac12h^\top Hh$, nên mọi dao động nhỏ là dao động điều hoà, với tần số do trị riêng của $H$ quyết định.

## Bài tập

**Cơ bản.**

1. Viết khai triển bậc hai của $f=x^2y$ tại $(1,1)$ theo $h$, $k$, và tìm phần dư chính xác.
2. Viết khai triển bậc hai của $\sin(x+y)$ tại $(0,0)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $1+2h+k+h^2+2hk$; giá trị đúng $(1+h)^2(1+k)$ hơn đúng $h^2k$.
2. $x+y$ (các số hạng bậc hai bằng 0).

</details>

**Trung bình.**

3. Ước lượng $\sqrt{3.1^2+3.9^2}$ bằng xấp xỉ bậc một và bậc hai của $f=\sqrt{x^2+y^2}$ tại $(3,4)$.
4. Thực hiện một bước Newton cho $f=x^4+y^2$ từ $(1,1)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\nabla f=(0.6,0.8)$, $H=\tfrac1{125}\begin{pmatrix}16&-12\\\\-12&9\end{pmatrix}$. Bậc một: $4.98$; bậc hai: $4.98+0.00196=4.98196$; giá trị đúng $4.98197$.
4. $\nabla f=(4,2)$, $H=\operatorname{diag}(12,2)$, $h=(-1/3,-1)$, điểm mới $(2/3,0)$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh: nếu $\nabla f(a)=0$ và $h^\top H(a)h\ge m\lVert h\rVert^2$ với một $m>0$ thì $a$ là cực tiểu địa phương ngặt.
6. Viết khai triển bậc hai của $f=xyz$ tại $(1,1,1)$ và so sánh với $(1+h)(1+k)(1+l)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $f(a+h)-f(a)=\tfrac12h^\top Hh+R\ge\big(\tfrac m2-\tfrac{\lvert R\rvert}{\lVert h\rVert^2}\big)\lVert h\rVert^2>0$ khi $h\ne0$ đủ nhỏ.
6. $1+(h+k+l)+(hk+kl+lh)$; hàm đúng chỉ thêm $hkl$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Viết khai triển Taylor bậc $2$ của $f(x, y) = e^x \cos y$ quanh $(0, 0)$ kèm phần dư Peano.
8. Khai triển đa thức $f(x, y) = x^2 + xy + y^2 - 2x - 4y + 3$ theo lũy thừa của $(x - 1)$ và $(y - 1)$.
9. Tìm và phân loại các điểm dừng của $f(x, y) = x^3 + y^3 - 3xy$ bằng ma trận Hesse.
10. Tìm và phân loại các điểm dừng của $f(x, y) = x^4 + y^4 - 2x^2 + 4xy - 2y^2$ (chú ý xét trực tiếp điểm suy biến).
11. Viết khai triển Taylor bậc $2$ của $f(x, y) = \ln(1 + x + 2y)$ quanh $(0, 0)$ và dùng nó tính gần đúng $f(-0.01, 0.02)$.
12. Chứng minh rằng nếu $f(x, y)$ khả vi cấp hai đạt cực tiểu địa phương tại $\mathbf{a}$, thì $\nabla f(\mathbf{a}) = \mathbf{0}$ và $\mathbf{h}^T H_f(\mathbf{a})\mathbf{h} \ge 0$ với mọi $\mathbf{h} \in \mathbb{R}^2$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $f(0,0) = 1$, $\nabla f(0,0) = (1, 0)$, $H_f(0,0) = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \implies f(x, y) = 1 + x + \frac{1}{2}(x^2 - y^2) + o(x^2 + y^2)$.
8. $f(1,1) = 0$, $f_x(1,1) = 1$, $f_y(1,1) = -1$, $f_{xx} = 2$, $f_{xy} = 1$, $f_{yy} = 2 \implies f(x, y) = (x - 1) - (y - 1) + (x - 1)^2 + (x - 1)(y - 1) + (y - 1)^2$.
9. Điểm dừng: $(0, 0)$ và $(1, 1)$. Tại $(0, 0)$: $\det H = -9 < 0$ (yên ngựa). Tại $(1, 1)$: $f_{xx} = 6 > 0$, $\det H = 27 > 0$ (cực tiểu địa phương, $f(1,1) = -1$).
10. Hệ $f_x = f_y = 0$ cho $(0, 0)$ và $(\pm\sqrt{2}, \mp\sqrt{2})$. Tại $(\pm\sqrt{2}, \mp\sqrt{2})$: $H = \begin{pmatrix} 20 & 4 \\ 4 & 20 \end{pmatrix}$, $\det H = 384 > 0$, $f_{xx} > 0$ (cực tiểu địa phương, $f = -8$). Tại $(0, 0)$: $\det H = 0$, nhưng $f(x, x) = 2x^4 > 0$ và $f(x, -x) = 2x^4 - 8x^2 < 0$ với $0 < \lvert x\rvert < 2$, nên $(0, 0)$ là điểm yên ngựa.
11. Đặt $u = x + 2y$: $f(x, y) = x + 2y - \frac{1}{2}(x + 2y)^2 + o(x^2 + y^2)$. Tại $(-0.01, 0.02)$ có $u = 0.03 \implies \approx 0.03 - 0.00045 = 0.02955$.
12. Xét $g(t) = f(\mathbf{a} + t\mathbf{h})$ đạt cực tiểu tại $t = 0$: $g'(0) = \nabla f(\mathbf{a})\cdot\mathbf{h} = 0$ với mọi $\mathbf{h} \implies \nabla f(\mathbf{a}) = \mathbf{0}$. Khi đó $g(t) - g(0) = \frac{t^2}{2}\mathbf{h}^T H_f(\mathbf{a})\mathbf{h} + o(t^2) \ge 0$ khi $t \to 0 \implies \mathbf{h}^T H_f(\mathbf{a})\mathbf{h} \ge 0$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $f(a+h)\approx f(a)+\nabla f\cdot h+\tfrac12h^\top Hh$, sai số $o(\lVert h\rVert^2)$.
- Chứng minh: áp dụng Taylor một biến cho $g(t)=f(a+th)$.
- Tại điểm tới hạn, dấu của $h^\top Hh$ quyết định loại cực trị.
- Newton: $h=-H^{-1}\nabla f$, chính xác sau một bước với hàm bậc hai.
</div>
