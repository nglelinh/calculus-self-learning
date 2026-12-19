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

- giải thích vì sao xấp xỉ tuyến tính chưa đủ để phân biệt cực đại, cực tiểu hay yên ngựa;
- viết khai triển Taylor bậc hai $f(a+h)\approx f(a)+\nabla f(a)\cdot h+\tfrac12h^\top H(a)h$;
- chứng minh công thức bằng cách cắt theo tia một biến $g(t)=f(a+th)$;
- áp dụng xấp xỉ bậc hai vào ước lượng số và bước nhảy Newton $h=-H^{-1}\nabla f$.

</div>

## 1. Bài toán mở đầu: Mặt phẳng tiếp xúc không phân biệt được đáy thung lũng và đỉnh đồi

Tại điểm đứng bằng phẳng ($\nabla f(a) = 0$), mặt phẳng tiếp xúc nằm ngang $z = f(a)$ hoàn toàn trùng nhau cho cả ba mặt cong:
- Đáy chén $z = x^2 + y^2$,
- Đỉnh vòm $z = -x^2 - y^2$,
- Yên ngựa $z = x^2 - y^2$.

Xấp xỉ bậc một không phân biệt được ba mặt này vì đều cho mặt phẳng ngang giống nhau. Hơn nữa, trong bài 11_02, khi thung lũng bị kéo dẹt $L = (w_1-1)^2 + 10w_2^2$, gradient descent chỉ dùng thông tin bậc một ($\nabla L$) nên phải đi zíc zắc chậm chạp.

**Câu hỏi:** Làm thế nào đưa **độ cong** của mặt vào công thức xấp xỉ quanh điểm $a$, để vừa phân loại được hình dáng mặt cong tại $\nabla f = 0$, vừa nhảy thẳng tới đáy chỉ sau một bước?

## 2. Trực giác và Khám phá: Cắt mặt cong theo đường thẳng

![Xấp xỉ Taylor bậc hai nhiều biến qua gradient và Hessian]({{ site.baseurl }}/img/chapter11/11_04_taylor_2d_hessian.svg)
*Xấp xỉ bậc nhất $T_1$ chỉ giữ độ dốc $\nabla f$, còn $T_2$ bổ sung số hạng bậc hai $\frac{1}{2}\mathbf{h}^T H\mathbf{h}$ để bám sát độ cong mặt.*

Ý chính: thay vì xử lý cùng lúc nhiều biến, ta **chiếu xuống một đường thẳng** đi qua $a$ theo hướng $h = (h_1, h_2)$:

$$g(t) = f(a + th), \qquad t \in [0, 1].$$

Khi $t$ chạy từ $0$ đến $1$, điểm $a+th$ đi từ $a$ đến $a+h$. Vì $g(t)$ là hàm **một biến**, ta áp dụng trực tiếp khai triển Taylor một biến (bài 08_01):

$$f(a+h) = g(1) \approx g(0) + g'(0) + \frac{1}{2}g''(0).$$

- $g'(0) = \nabla f(a) \cdot h$ chính là phần **bậc một** (mặt phẳng tiếp xúc).
- $g''(0)$ chính là độ cong dọc theo hướng $h$, thu được bằng ma trận **Hessian** $H(a)$:

$$h^\top Hh = f_{xx}h_1^2 + 2f_{xy}h_1h_2 + f_{yy}h_2^2.$$

### Video ngắn: Công thức Taylor hàm nhiều biến

{% include reel.html src="calc-1104-multivar-taylor.mp4" caption="Khai triển Taylor bậc hai với ma trận Hessian phân biệt đáy cực tiểu, đỉnh cực đại và điểm yên ngựa tại nơi gradient bằng không, cùng ứng dụng phương pháp Newton nhiều biến (video có lời, khoảng 3 phút 8 giây)." %}

{% include reel.html src="calc-1104-taylor-2d-quad.mp4" caption="Khai triển Taylor bậc hai cho hàm hai biến, dạng toàn phương ½ hᵀ H h, ví dụ e^x cos y tại (0, 0) và ý nghĩa phân loại cực trị qua Hessian (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 3. Định lý Taylor bậc hai và Chứng minh

Với $H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}$ (đối xứng nhờ định lý Schwarz, bài 10_05):

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Taylor bậc hai nhiều biến).** Nếu $f$ có các đạo hàm riêng cấp hai liên tục gần $a$ thì

$$f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12h^\top H(a)h+R(h),\qquad\frac{R(h)}{\lVert h\rVert^2}\to 0\ \text{khi}\ h\to 0.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cố định $h$ nhỏ và đặt $g(t)=f(a+th)$, $t\in[0,1]$. Áp dụng quy tắc chuỗi hai lần (và gộp $f_{xy}=f_{yx}$):

$$g'(t)=\nabla f(a+th)\cdot h,\qquad g''(t)=h^\top H(a+th)\,h.$$

Theo công thức Taylor một biến với phần dư Lagrange (bài 08_01), tồn tại $\theta\in(0,1)$ sao cho $g(1)=g(0)+g'(0)+\tfrac12g''(\theta)$. Do đó

$$R(h)=\tfrac12h^\top\big(H(a+\theta h)-H(a)\big)h,\qquad\lvert R(h)\rvert\le\tfrac12\lVert H(a+\theta h)-H(a)\rVert\,\lVert h\rVert^2.$$

Vì các đạo hàm cấp hai liên tục tại $a$, $H(a+\theta h)\to H(a)$ khi $h\to 0$, suy ra $R(h)/\lVert h\rVert^2\to 0$.
</div>

## 4. Tính toán và Thử nghiệm xấp xỉ

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Khai triển $f=e^x\cos y$ tại $(0,0)$: $f=1$, $\nabla f=(1,0)$, $H=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$. Suy ra:

$$e^x\cos y\approx 1+x+\tfrac12(x^2-y^2).$$

Tại $(0.1,0.2)$: xấp xỉ bậc một cho $1.10000$, xấp xỉ bậc hai cho $1.08500$, rất sát giá trị đúng $1.08314$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $f=\ln(1+x+2y)$ tại $(0,0)$: $\nabla f=(1,2)$, $H=-\begin{pmatrix}1&2\\2&4\end{pmatrix}$, nên $f\approx (x+2y)-\tfrac12(x+2y)^2$, khớp hoàn toàn với khai triển $\ln(1+u)\approx u-u^2/2$ khi đặt $u=x+2y$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Xem trước Chương 12).** $f=x^2+xy+y^2$ có $\nabla f(0,0)=0$ và $H=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ với hai trị riêng $1$ và $3$ đều dương. Quanh gốc $f(h)\approx \tfrac12h^\top Hh > 0$ với mọi $h\ne 0$, nên gốc chắc chắn là điểm cực tiểu.
</div>

## 5. Ứng dụng: Phương pháp Newton và Dao động vật lý

**Tối ưu & Học máy: Phương pháp Newton.** Thay hàm $f$ quanh điểm $a$ bằng mô hình bậc hai $m(h)=f(a)+\nabla f\cdot h+\tfrac12h^\top Hh$, rồi tìm đáy của paraboloid $m(h)$ bằng cách giải $\nabla m=\nabla f+Hh=0$:

$$h = -H^{-1}\nabla f.$$

Quay lại hàm mất mát dẹt $L=(w_1-1)^2+10w_2^2$ từ $(0,1)$ ở bài 11_02: $\nabla L=(-2,20)$, $H=\operatorname{diag}(2,20)$, bước Newton cho $h=(1,-1)$, đưa tới cực tiểu $(1,0)$ **chỉ sau $1$ bước**, không bị ảnh hưởng bởi độ dẹt của đường đồng mức. Tuy nhiên, chi phí tính và nghịch đảo ma trận $H$ kích thước $n\times n$ là rất lớn trong mạng nơ-ron sâu.

**Vật lý: Dao động điều hòa nhỏ.** Gần vị trí cân bằng $\nabla V(a)=0$, thế năng $V(a+h)\approx V(a)+\tfrac12h^\top Hh$, nên mọi hệ cơ học dao động quanh cân bằng đều hành xử như các dao động điều hòa độc lập, với tần số riêng do các trị riêng của $H$ quyết định.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Viết khai triển bậc hai của $f=x^2y$ tại $(1,1)$ theo $h$, $k$, và tìm phần dư chính xác.
2. Viết khai triển bậc hai của $\sin(x+y)$ tại $(0,0)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $1+2h+k+h^2+2hk$; giá trị đúng $(1+h)^2(1+k)$ chỉ hơn đúng $h^2k$.
2. $x+y$ (mọi đạo hàm riêng cấp hai tại $(0,0)$ đều bằng $0$).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Ước lượng $\sqrt{3.1^2+3.9^2}$ bằng xấp xỉ bậc một và bậc hai của $f=\sqrt{x^2+y^2}$ tại $(3,4)$, rồi so sánh với giá trị đúng.
4. Thực hiện một bước Newton cho $f=x^4+y^2$ xuất phát từ $(1,1)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\nabla f=(0.6,0.8)$, $H=\tfrac1{125}\begin{pmatrix}16&-12\\-12&9\end{pmatrix}$. Bậc một: $4.98$; bậc hai: $4.98+0.00196=4.98196$; giá trị đúng $4.98197$.
4. $\nabla f=(4,2)$, $H=\operatorname{diag}(12,2)$, $h=(-1/3,-1)$, điểm mới $(2/3,0)$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh: nếu $\nabla f(a)=0$ và $h^\top H(a)h\ge m\lVert h\rVert^2$ với một hằng số $m>0$ thì $a$ là cực tiểu địa phương ngặt.
6. Viết khai triển bậc hai của $f=xyz$ tại $(1,1,1)$ và so sánh với giá trị đúng $(1+h)(1+k)(1+l)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $f(a+h)-f(a)=\tfrac12h^\top Hh+R\ge\big(\tfrac m2-\tfrac{\lvert R\rvert}{\lVert h\rVert^2}\big)\lVert h\rVert^2>0$ khi $h\ne 0$ đủ nhỏ.
6. $1+(h+k+l)+(hk+kl+lh)$; hàm đúng chỉ thêm số hạng bậc ba $hkl$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Tại sao phương pháp Newton giải quyết được hàm bậc hai lồi trong $1$ bước bất kể đường đồng mức dẹt đến đâu, nhưng khi tối ưu mạng nơ-ron hàng triệu tham số người ta vẫn ưu tiên các biến thể gradient bậc một (như Adam)?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Với $n = 10^6$ tham số, ma trận Hessian $H$ có $10^{12}$ phần tử (không đủ bộ nhớ lưu trữ, và giải hệ $Hh = -\nabla f$ tốn $O(n^3)$ phép tính mỗi bước). Các phương pháp bậc một chỉ tốn $O(n)$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy thử viết phần dư cấp ba cho khai triển Taylor của $f(x, y)$ bằng cách tính $g'''(0)$ của $g(t) = f(a + th)$. Có bao nhiêu đạo hàm riêng cấp ba xuất hiện?
{: start="8"}

**Bổ sung (phong cách Demidovich).**

9. Viết khai triển Taylor bậc $2$ của $f(x, y) = e^x \cos y$ quanh $(0, 0)$ kèm phần dư Peano.
10. Khai triển đa thức $f(x, y) = x^2 + xy + y^2 - 2x - 4y + 3$ theo lũy thừa của $(x - 1)$ và $(y - 1)$.
11. Tìm và phân loại các điểm dừng của $f(x, y) = x^3 + y^3 - 3xy$ bằng ma trận Hessian.
12. Tìm và phân loại các điểm dừng của $f(x, y) = x^4 + y^4 - 2x^2 + 4xy - 2y^2$ (chú ý xét trực tiếp điểm suy biến).
13. Viết khai triển Taylor bậc $2$ của $f(x, y) = \ln(1 + x + 2y)$ quanh $(0, 0)$ và dùng nó tính gần đúng $f(-0.01, 0.02)$.
14. Chứng minh rằng nếu $f(x, y)$ khả vi cấp hai đạt cực tiểu địa phương tại $\mathbf{a}$, thì $\nabla f(\mathbf{a}) = \mathbf{0}$ và $\mathbf{h}^T H_f(\mathbf{a})\mathbf{h} \ge 0$ với mọi $\mathbf{h} \in \mathbb{R}^2$.
{: start="9"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

9. $f(x, y) = 1 + x + \frac{1}{2}(x^2 - y^2) + o(x^2 + y^2)$.
10. $f(x, y) = (x - 1) - (y - 1) + (x - 1)^2 + (x - 1)(y - 1) + (y - 1)^2$.
11. $(0, 0)$: yên ngựa ($\det H = -9 < 0$); $(1, 1)$: cực tiểu địa phương ($f_{xx} = 6 > 0, \det H = 27 > 0, f = -1$).
12. $(\pm\sqrt{2}, \mp\sqrt{2})$: cực tiểu địa phương ($f = -8$). Tại $(0, 0)$: $\det H = 0$, nhưng $f(x, x) = 2x^4 > 0$ và $f(x, -x) = 2x^4 - 8x^2 < 0$ quanh gốc $\implies$ yên ngựa.
13. $f(x, y) \approx (x + 2y) - \frac{1}{2}(x + 2y)^2 \implies f(-0.01, 0.02) \approx 0.02955$.
14. Xét $g(t) = f(\mathbf{a} + t\mathbf{h})$ đạt cực tiểu tại $t = 0$: $g'(0) = \nabla f(\mathbf{a})\cdot\mathbf{h} = 0 \implies \nabla f(\mathbf{a}) = \mathbf{0}$, và $g''(0) = \mathbf{h}^T H_f(\mathbf{a})\mathbf{h} \ge 0$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Taylor bậc hai:** $f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12h^\top H(a)h+o(\lVert h\rVert^2)$.
- **Chứng minh:** quy về hàm một biến $g(t)=f(a+th)$ rồi dùng định lý Taylor một biến.
- **Phân loại điểm dừng:** khi $\nabla f=0$, dấu của dạng toàn phương $h^\top Hh$ quyết định cực trị hay yên ngựa.
- **Newton:** $h=-H^{-1}\nabla f$, hội tụ cực nhanh nhưng tốn chi phí $H^{-1}$ ở chiều cao.
</div>
