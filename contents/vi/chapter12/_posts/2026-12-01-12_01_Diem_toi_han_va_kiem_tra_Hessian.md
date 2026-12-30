---
layout: post
title: "Điểm tới hạn và kiểm tra Hessian"
chapter: '12'
order: 1
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Định lý Fermat nhiều biến, kiểm tra đạo hàm cấp hai bằng định thức Hessian có chứng minh, trị riêng và điểm yên ngựa; tối đa hoá lợi nhuận hai sản phẩm và điểm yên ngựa trong học sâu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích vì sao không gian nhiều chiều xuất hiện thêm **điểm yên ngựa** bên cạnh cực đại và cực tiểu;
- tìm điểm tới hạn bằng cách giải hệ $\nabla f=0$;
- phân loại điểm tới hạn bằng định thức Hessian $D=f_{xx}f_{yy}-f_{xy}^2$ hoặc dấu trị riêng của $H$;
- chứng minh tiêu chuẩn cấp hai từ khai triển Taylor nhiều biến và nhận biết khi tiêu chuẩn bất lực ($D=0$).

</div>

## 1. Bài toán mở đầu: Tại sao $\nabla f = 0$ chưa chắc là đáy hay đỉnh?

Ở hàm một biến $f(x)$, tại điểm có tiếp tuyến nằm ngang $f'(a) = 0$, đồ thị chỉ có hai khả năng chính (ngoài điểm uốn): uốn lên ($f'' > 0$, đáy thung lũng) hoặc uốn xuống ($f'' < 0$, đỉnh đồi).

Nhưng trên mặt cong $z = f(x, y)$ trong $3\text{D}$, xét mặt $z = x^2 - y^2$ tại gốc $(0, 0)$:
- $\nabla f(0, 0) = (2x, -2y)\big|_{(0,0)} = (0, 0)$ (mặt phẳng tiếp xúc nằm ngang).
- Dọc theo trục $Ox$ ($y = 0$), $z = x^2$ cong lên $\implies$ $(0,0)$ có dạng **đáy**.
- Dọc theo trục $Oy$ ($x = 0$), $z = -y^2$ cong xuống $\implies$ $(0,0)$ có dạng **đỉnh**.

**Câu hỏi:** Có thêm một dạng điểm dừng thứ ba — **điểm yên ngựa**. Làm sao dựa vào các đạo hàm cấp hai ($f_{xx}, f_{xy}, f_{yy}$) để phân loại chắc chắn một điểm tới hạn là cực tiểu, cực đại, hay yên ngựa theo *mọi* hướng?

## 2. Trực giác hình học và Khám phá qua ma trận Hessian

![Phân loại cực tiểu địa phương và điểm yên ngựa bằng ma trận Hessian]({{ site.baseurl }}/img/chapter12/12_01_critical_points_hessian.svg)
*Đường đồng mức elip khép kín khi $\det H > 0, f_{xx} > 0$ (cực tiểu, trái) và đường đồng mức hyperbol khi $\det H < 0$ (điểm yên ngựa, phải).*

Từ công thức Taylor bậc hai (bài 11_04), tại điểm có $\nabla f(a) = 0$, dáng điệu của $f(a+h) - f(a)$ hoàn toàn do dạng toàn phương của ma trận Hessian $H(a)$ chi phối:

$$f(a+h) - f(a) \approx \frac{1}{2} h^\top H(a) h = \frac{1}{2}\bigl(A p^2 + 2B pq + C q^2\bigr), \qquad h = (p, q).$$

Vì $H$ đối xứng (định lý Schwarz), $H$ có hai trục cong chính trực giao với hai độ cong chính là hai **trị riêng** $\lambda_1, \lambda_2$:
- $\lambda_1 > 0, \lambda_2 > 0$: cong lên theo mọi hướng $\implies$ **cực tiểu địa phương**.
- $\lambda_1 < 0, \lambda_2 < 0$: cong xuống theo mọi hướng $\implies$ **cực đại địa phương**.
- $\lambda_1, \lambda_2$ trái dấu: một hướng lên, một hướng xuống $\implies$ **điểm yên ngựa**.

{% include reel.html src="saddle-point-hessian.mp4" caption="Điểm yên ngựa và ma trận Hessian: z = x² − y² có mặt phẳng tiếp xúc nằm ngang nhưng cong lên theo x, cong xuống theo y; độ cong theo mọi hướng, ba loại điểm tới hạn, yên ngựa xy, kiểm tra D, ví dụ x³ − 3x + y² và viên bi lăn khỏi yên ngựa (video không lời, khoảng 3 phút 4 giây)." %}

{% include reel.html src="calc-1201-hessian-extrema.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Tìm điểm dừng ∇f = (0, 0), tính biệt thức Hessian D = f_xx f_yy − (f_xy)², phân loại cực đại/cực tiểu/yên ngựa trên f(x, y) = x³ + y³ − 3xy tại (0, 0) và (1, 1) (khoảng 3 phút 4 giây)." %}

{% include interactive-frame.html path="interactives/chapter12/hessian-classifier.html" title="Hessian và loại điểm tới hạn" description="Kéo điểm, xem Hessian, hai trị riêng và màu theo loại; nền xanh lá phủ kín nghĩa là hàm lồi." height="720px" %}

## 3. Điều kiện cần và Tiêu chuẩn đạo hàm cấp hai

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Fermat nhiều biến).** Nếu $f$ đạt cực trị địa phương tại điểm trong $a$ và tồn tại các đạo hàm riêng tại đó thì $\nabla f(a)=0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Hàm một biến $g(t)=f(a+te_1)$ đạt cực trị địa phương tại $t=0$ nên $g'(0)=f_x(a)=0$ (định lý Fermat một biến). Tương tự $f_y(a)=0$.
</div>

Điểm có $\nabla f(a)=0$ gọi là **điểm tới hạn** (điểm dừng). Để phân loại mà không cần tính trực tiếp trị riêng, ta dùng định thức $D = \det H = \lambda_1\lambda_2$:

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Kiểm tra Hessian).** Giả sử $f$ có đạo hàm riêng cấp hai liên tục gần điểm tới hạn $a$, và đặt $D=f_{xx}f_{yy}-f_{xy}^2$ tại $a$.

1. $D>0$, $f_{xx}>0$: **cực tiểu địa phương**.
2. $D>0$, $f_{xx}<0$: **cực đại địa phương**.
3. $D<0$: **điểm yên ngựa**.
4. $D=0$: **chưa kết luận được** (phải xét trực tiếp hoặc bậc cao hơn).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Từ bài 11_04, vì $\nabla f(a)=0$: $f(a+h)-f(a)=\tfrac12Q(h)+R(h)$ với $Q(h)=h^\top Hh$ và $R(h)/\lVert h\rVert^2\to 0$. Viết $h=(p,q)$, $A=f_{xx}$, $B=f_{xy}$, $C=f_{yy}$. Khi $A\ne 0$, bù bình phương:

$$Q=Ap^2+2Bpq+Cq^2=A\Big(p+\frac BAq\Big)^2+\frac DAq^2.$$

1. Nếu $A>0, D>0$ thì $Q(h)>0$ với mọi $h\ne 0$. Trên đường tròn đơn vị, $Q$ liên tục nên đạt giá trị nhỏ nhất $m>0$; do $Q$ thuần nhất bậc hai, $Q(h)\ge m\lVert h\rVert^2$. Khi đó $f(a+h)-f(a)\ge\big(\tfrac m2-\tfrac{\lvert R\rvert}{\lVert h\rVert^2}\big)\lVert h\rVert^2>0$ với $h\ne 0$ đủ nhỏ $\implies$ cực tiểu địa phương.
2. Áp dụng (1) cho $-f$.
3. Nếu $D<0$ thì $Q$ nhận cả giá trị dương lẫn âm (khi $A\ne 0$, chọn $q=0$ cho $Q=Ap^2$ cùng dấu $A$, còn $p=-Bq/A$ cho $Q=Dq^2/A$ trái dấu $A$; khi $A=0$ thì $B\ne 0$ và $Q=q(2Bp+Cq)$ đổi dấu). Dọc hướng $u$ có $Q(u)>0$ thì $f(a+tu)>f(a)$; dọc hướng có $Q(u)<0$ thì $f(a+tu)<f(a)$ khi $t$ nhỏ $\implies$ điểm yên ngựa.
4. Khi $D=0$, một trị riêng bằng $0$, hạng bậc hai suy biến theo phương đó nên không đủ quyết định (xem Ví dụ 2).
</div>

## 4. Tính toán và Nhận diện trường hợp suy biến

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Phân loại điểm tới hạn của $f=x^3-3x+y^2$.
$\nabla f=(3x^2-3, 2y)=0 \implies (1,0)$ và $(-1,0)$. Ma trận Hessian $H=\operatorname{diag}(6x,2)$:
- Tại $(1,0)$: $D=12>0$, $f_{xx}=6>0 \implies$ cực tiểu địa phương, $f=-2$.
- Tại $(-1,0)$: $D=-12<0 \implies$ điểm yên ngựa.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($D=0$ không kết luận được).** Cả $f(x,y)=x^4+y^4$ và $g(x,y)=x^4-y^4$ đều có $\nabla = 0$ và $H(0,0)=0$ ($D=0$). Nhưng gốc là cực tiểu của $f$ ($x^4+y^4 \ge 0$) và là điểm yên ngựa của $g$ (dọc $Ox$ dương, dọc $Oy$ âm).
</div>

{% include reel.html src="peano-surface-obsidian3d.mp4" caption="Mặt Peano f(x, y) = (y − x²)(y − 3x²) (Obsidian 3D): phản ví dụ kinh điển năm 1899 của Giuseppe Peano khi det H(0, 0) = 0 — mọi tia thẳng từ gốc đều đi lên dốc, nhưng giữa hai parabol y = x² và y = 3x² ẩn một rãnh đỏ tụt xuống (f(x, 2x²) = −x⁴ < 0)." %}

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $f=x^3+y^3-3xy$. Giải $\nabla f=(3x^2-3y, 3y^2-3x)=0$ được $(0,0)$ và $(1,1)$. $H=\begin{pmatrix}6x&-3\\-3&6y\end{pmatrix}$:
- Tại $(0,0)$: $D=-9<0 \implies$ điểm yên ngựa.
- Tại $(1,1)$: $D=36-9=27>0$, $f_{xx}=6>0 \implies$ cực tiểu địa phương, $f=-1$.
</div>

## 5. Ứng dụng

**Kinh tế: tối đa lợi nhuận hai sản phẩm.** Một công ty có lợi nhuận $P(x,y)=-x^2-y^2+xy+10x+4y$ (triệu đồng) theo sản lượng hai mặt hàng. Giải $\nabla P=(-2x+y+10,\,-2y+x+4)=0$ được $(x,y)=(8,6)$. Hessian $H=\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$ có $D=3>0$, $P_{xx}=-2<0$: cực đại, $P(8,6)=52$ triệu đồng.

**Học máy: vì sao điểm yên ngựa thống trị ở chiều cao.** Với $n$ tham số, một điểm tới hạn là cực tiểu địa phương khi **cả $n$ trị riêng** của Hessian đều dương. Nếu dấu các trị riêng phân bố ngẫu nhiên độc lập, xác suất cả $n$ trị riêng cùng dương chỉ cỡ $2^{-n}$. Ở mạng nơ-ron hàng triệu tham số, hầu hết điểm có $\nabla L \approx 0$ là **điểm yên ngựa** chứ không phải cực tiểu địa phương. Nhiễu ngẫu nhiên trong SGD giúp các tham số trượt khỏi yên ngựa theo hướng có trị riêng âm.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm và phân loại điểm tới hạn của $f=x^2+y^2-2x+4y$.
2. Chứng minh gốc là điểm yên ngựa của $f=xy$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $(1,-2)$, $D=4>0$, $f_{xx}=2>0$: cực tiểu $f=-5$.
2. $H=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $D=-1<0$. Dọc $y=x$ có $f=x^2>0$, dọc $y=-x$ có $f=-x^2<0$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm và phân loại điểm tới hạn của $f=x^2+xy+y^2-3x$.
4. Tìm và phân loại điểm tới hạn của $f=x^3-12x+y^2$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $2x+y=3$, $x+2y=0$ cho $(2,-1)$; $D=3>0$, $f_{xx}=2$: cực tiểu $f=-3$.
4. $(2,0)$: $D=24>0$, cực tiểu $f=-16$. $(-2,0)$: $D=-24$, điểm yên ngựa.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh dạng toàn phương $Ap^2+2Bpq+Cq^2$ dương với mọi $(p,q)\ne 0$ khi và chỉ khi $A>0$ và $AC-B^2>0$.
6. *(Ví dụ kinh điển của Peano)* Xét $f=(y-x^2)(y-2x^2)$. Chứng minh trên **mọi đường thẳng** đi qua gốc, $f$ đạt cực tiểu tại gốc, nhưng gốc **không phải** cực tiểu địa phương của $f$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Chiều thuận: lấy $(p,q)=(1,0)$ được $A>0$; lấy $p=-Bq/A, q=1$ được $D/A>0$. Chiều nghịch: dùng công thức bù bình phương trong chứng minh Định lý 2.
6. Trên $y=mx$ ($m\ne 0$): $f=m^2x^2-3mx^3+2x^4>0$ khi $x\ne 0$ đủ nhỏ; trên $y=0$: $f=2x^4$; trên $x=0$: $f=y^2$. Nhưng dọc parabol $y=1.5x^2$: $f=(0.5x^2)(-0.5x^2)=-0.25x^4<0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Tại sao phương pháp kiểm tra dấu $D = f_{xx}f_{yy} - f_{xy}^2$ chỉ dùng trực tiếp được cho $2$ biến, còn với $n$ biến người ta chuyển sang kiểm tra dấu các **trị riêng** của ma trận Hessian?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Với $n=3$, $\det H = \lambda_1\lambda_2\lambda_3 > 0$ không đảm bảo cả $3$ trị riêng dương (có thể $1$ dương, $2$ âm). Do đó ở chiều $n \ge 3$ cần kiểm tra dấu của tất cả $n$ trị riêng (hoặc tiêu chuẩn Sylvester về các định thức con chính).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Kiểm tra xem đường cong phân tách giữa miền cực tiểu và miền yên ngựa trong mặt phẳng hệ số của $f(x,y) = x^2 + axy + y^2$ xảy ra ở giá trị $a$ nào, và khi $a = 2$ thì mặt cong có hình dáng gì?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tìm và phân loại các điểm tới hạn của $f(x,y)=x^3+y^3-3xy$.
10. Tìm và phân loại các điểm tới hạn của $f(x,y)=(2x^2+y^2)e^{-x^2-y^2}$.
11. Tìm và phân loại các điểm tới hạn của $f(x,y)=x^4+y^4-2x^2+4xy-2y^2$.
12. Tìm điều kiện của tham số $a\in\mathbb R$ để gốc $(0,0)$ là điểm cực tiểu địa phương chặt của $f(x,y)=x^2+axy+2y^2+x^3$.
13. Chứng minh $f(x,y)=x^2+xy+y^2+x-y+1$ có duy nhất một điểm tới hạn và đó là cực tiểu toàn cục trên $\mathbb R^2$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $(0,0)$ yên ngựa ($D=-9$); $(1,1)$ cực tiểu địa phương ($f=-1$).
10. $(0,0)$ cực tiểu ($0$); $(\pm 1,0)$ cực đại ($2/e$); $(0,\pm 1)$ yên ngựa ($1/e$).
11. $(\pm\sqrt 2,\mp\sqrt 2)$ cực tiểu ($-8$). Tại $(0,0)$: $D=0$; dọc $y=x$ thì $f=2x^4>0$, dọc $y=-x$ thì $f=2x^4-8x^2<0$ gần $0 \implies$ yên ngựa.
12. $\lvert a\rvert < 2\sqrt 2$. Khi $a=\pm 2\sqrt 2$, dọc $x\pm\sqrt 2\,y=0$ có $f=x^3$ đổi dấu qua $0$.
13. Điểm tới hạn $(-1,1)$ và $f(x,y)=\tfrac12(x+y)^2+\tfrac12(x+1)^2+\tfrac12(y-1)^2\ge 0=f(-1,1)$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Điều kiện cần:** tại cực trị địa phương bên trong miền, $\nabla f = 0$.
- **Kiểm tra Hessian ($2$ biến):** $D=f_{xx}f_{yy}-f_{xy}^2$; $D>0$ cho cực trị (dấu $f_{xx}$ phân biệt tiểu/đại), $D<0$ cho yên ngựa, $D=0$ chưa kết luận.
- **Tổng quát $n$ biến:** dựa vào dấu của tất cả các trị riêng của $H$.
- Ở không gian nhiều chiều, điểm yên ngựa xuất hiện áp đảo so với cực tiểu địa phương.
</div>
