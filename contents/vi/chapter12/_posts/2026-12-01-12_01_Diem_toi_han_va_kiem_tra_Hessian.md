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

- tìm điểm tới hạn bằng cách giải $\nabla f=0$;
- phân loại cực tiểu, cực đại, điểm yên ngựa bằng $D=f_{xx}f_{yy}-f_{xy}^2$ hoặc trị riêng của Hessian;
- chứng minh tiêu chuẩn đó từ công thức Taylor bậc hai;
- nhận ra các trường hợp tiêu chuẩn không kết luận được.

</div>

## Vì sao cần bài này

Một biến: cực trị ở chỗ $f\'=0$, và dấu $f\'\'$ cho biết đáy hay đỉnh. Hai biến có thêm khả năng thứ ba: **điểm yên ngựa**, cong lên theo một hướng và cong xuống theo hướng khác. Trong học sâu, phần lớn điểm tới hạn của hàm mất mát là điểm yên ngựa chứ không phải cực tiểu.

## Điều kiện cần

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Fermat).** Nếu $f$ đạt cực trị địa phương tại điểm trong $a$ và có các đạo hàm riêng tại đó thì $\nabla f(a)=0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Hàm một biến $g(t)=f(a+te_1)$ đạt cực trị địa phương tại $t=0$ nên $g\'(0)=f_x(a)=0$ (định lý Fermat một biến). Tương tự $f_y(a)=0$.
</div>

Điểm có $\nabla f=0$ gọi là **điểm tới hạn** (hay điểm dừng). Điều kiện chỉ là cần: $f=xy$ có $\nabla f(0,0)=0$ nhưng gốc không phải cực trị.

## Kiểm tra đạo hàm cấp hai

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Giả sử $f$ có đạo hàm riêng cấp hai liên tục gần điểm tới hạn $a$, và đặt $D=f_{xx}f_{yy}-f_{xy}^2$ tại $a$.

1. $D>0$, $f_{xx}>0$: cực tiểu địa phương.
2. $D>0$, $f_{xx}<0$: cực đại địa phương.
3. $D<0$: điểm yên ngựa.
4. $D=0$: chưa kết luận được.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo bài 11_04, vì $\nabla f(a)=0$: $f(a+h)-f(a)=\tfrac12Q(h)+R(h)$ với $Q(h)=h^\top Hh$ và $R(h)/\lVert h\rVert^2\to0$. Viết $h=(p,q)$, $A=f_{xx}$, $B=f_{xy}$, $C=f_{yy}$. Khi $A\ne0$, bù bình phương:

$$Q=Ap^2+2Bpq+Cq^2=A\Big(p+\frac BAq\Big)^2+\frac DAq^2.$$

(1) Nếu $A>0$, $D>0$ thì $Q(h)>0$ với $h\ne0$. Trên đường tròn đơn vị, $Q$ liên tục nên đạt giá trị nhỏ nhất $m>0$; do $Q$ thuần nhất bậc hai, $Q(h)\ge m\lVert h\rVert^2$. Khi đó $f(a+h)-f(a)\ge\big(\tfrac m2-\tfrac{\lvert R\rvert}{\lVert h\rVert^2}\big)\lVert h\rVert^2>0$ với $h\ne0$ đủ nhỏ.

(2) Áp dụng (1) cho $-f$.

(3) Nếu $D<0$ thì $Q$ nhận cả giá trị dương và âm: với $A\ne0$, lấy $q=0$ được $Q=Ap^2$ cùng dấu $A$, lấy $p=-Bq/A$ được $Q=Dq^2/A$ trái dấu $A$; với $A=0$ thì $B\ne0$ và $Q(p,q)=q(2Bp+Cq)$ đổi dấu. Dọc hướng $u$ có $Q(u)>0$, $f(a+tu)-f(a)=t^2\big(\tfrac12Q(u)+R(tu)/t^2\big)>0$ với $t$ nhỏ; tương tự theo hướng có $Q<0$ thì hiệu âm. Vậy $a$ là điểm yên ngựa.

(4) Xem ví dụ 2.
</div>

Theo ngôn ngữ trị riêng: $H$ đối xứng có hai trị riêng thực $\lambda_1$, $\lambda_2$ với $D=\lambda_1\lambda_2$. Cả hai dương: cực tiểu; cả hai âm: cực đại; trái dấu: yên ngựa. Cách này mở rộng ngay sang $n$ biến.

{% include reel.html src="saddle-point-hessian.mp4" caption="Điểm yên ngựa và ma trận Hessian: z = x² − y² có mặt phẳng tiếp xúc nằm ngang nhưng cong lên theo x, cong xuống theo y; độ cong theo mọi hướng, ba loại điểm tới hạn, yên ngựa xy, kiểm tra D, ví dụ x³ − 3x + y² và viên bi lăn khỏi yên ngựa (video không lời, khoảng 3 phút 4 giây)." %}

{% include interactive-frame.html path="interactives/chapter12/hessian-classifier.html" title="Hessian và loại điểm tới hạn" description="Kéo điểm, xem Hessian, hai trị riêng và màu theo loại; nền xanh lá phủ kín nghĩa là hàm lồi." height="720px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f=x^3-3x+y^2$. $\nabla f=(3x^2-3,2y)=0$ cho $(\pm1,0)$. $H=\operatorname{diag}(6x,2)$.

- $(1,0)$: $D=12>0$, $f_{xx}=6>0$: cực tiểu, $f=-2$.
- $(-1,0)$: $D=-12<0$: điểm yên ngựa.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($D=0$).** $x^4+y^4$ và $x^4-y^4$ đều có $H(0,0)=0$, $D=0$. Hàm thứ nhất có cực tiểu tại gốc, hàm thứ hai có điểm yên ngựa. Bậc hai không đủ thông tin; phải xem bậc cao hơn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $f=x^3+y^3-3xy$. $\nabla f=(3x^2-3y,3y^2-3x)=0$ cho $y=x^2$, $x^4=x$, nên $(0,0)$ và $(1,1)$. $H=\begin{pmatrix}6x&-3\\\\-3&6y\end{pmatrix}$.

- $(0,0)$: $D=-9$: điểm yên ngựa.
- $(1,1)$: $D=36-9=27>0$, $f_{xx}=6>0$: cực tiểu, $f=-1$.
</div>

## Ứng dụng

**Kinh tế: lợi nhuận hai sản phẩm.** Một công ty có lợi nhuận $P(x,y)=-x^2-y^2+xy+10x+4y$ (triệu đồng) theo sản lượng hai mặt hàng. $\nabla P=(-2x+y+10,\,-2y+x+4)=0$ cho $(x,y)=(8,6)$. $H=\begin{pmatrix}-2&1\\\\1&-2\end{pmatrix}$, $D=3>0$, $P_{xx}<0$: cực đại, $P(8,6)=52$.

**Học máy: điểm yên ngựa.** Với $n$ tham số, điểm tới hạn là cực tiểu khi cả $n$ trị riêng của Hessian dương. Nếu mỗi dấu "ngẫu nhiên", xác suất đó cỡ $2^{-n}$, nên ở không gian nhiều chiều điểm yên ngựa phổ biến hơn cực tiểu nhiều. Gradient descent có nhiễu (SGD) thường thoát được điểm yên ngựa theo hướng có trị riêng âm.

## Bài tập

**Cơ bản.**

1. Tìm và phân loại điểm tới hạn của $f=x^2+y^2-2x+4y$.
2. Chứng minh gốc là điểm yên ngựa của $f=xy$.

<details markdown="1">
<summary>Đáp án</summary>

1. $(1,-2)$, $D=4>0$, $f_{xx}=2>0$: cực tiểu $f=-5$.
2. $H=\begin{pmatrix}0&1\\\\1&0\end{pmatrix}$, $D=-1<0$. Dọc $y=x$ có $f=x^2>0$, dọc $y=-x$ có $f=-x^2<0$.

</details>

**Trung bình.**

3. Tìm và phân loại điểm tới hạn của $f=x^2+xy+y^2-3x$.
4. Tìm và phân loại điểm tới hạn của $f=x^3-12x+y^2$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $2x+y=3$, $x+2y=0$ cho $(2,-1)$; $D=3>0$, $f_{xx}=2$: cực tiểu $f=-3$.
4. $(2,0)$: $D=24>0$, cực tiểu $f=-16$. $(-2,0)$: $D=-24$, điểm yên ngựa.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh dạng toàn phương $Ap^2+2Bpq+Cq^2$ dương với mọi $(p,q)\ne0$ khi và chỉ khi $A>0$ và $AC-B^2>0$.
6. (Ví dụ của Peano.) $f=(y-x^2)(y-2x^2)$. Chứng minh trên mọi đường thẳng qua gốc, $f$ có cực tiểu tại gốc, nhưng gốc không phải cực tiểu địa phương của $f$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Chiều thuận: lấy $(p,q)=(1,0)$ được $A>0$; lấy $p=-Bq/A$, $q=1$ được $D/A>0$. Chiều nghịch: công thức bù bình phương trong chứng minh.
6. Trên $y=mx$ với $m\ne0$: $f=m^2x^2-3mx^3+2x^4>0$ khi $x\ne0$ nhỏ; trên $y=0$: $f=2x^4$; trên $x=0$: $f=y^2$. Nhưng trên $y=1.5x^2$: $f=(0.5x^2)(-0.5x^2)<0$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tìm và phân loại các điểm tới hạn của $f(x,y)=x^3+y^3-3xy$.
8. Tìm và phân loại các điểm tới hạn của $f(x,y)=(2x^2+y^2)e^{-x^2-y^2}$.
9. Tìm và phân loại các điểm tới hạn của $f(x,y)=x^4+y^4-2x^2+4xy-2y^2$.
10. Tìm điều kiện của tham số $a\in\mathbb R$ để gốc $(0,0)$ là điểm cực tiểu địa phương chặt của $f(x,y)=x^2+axy+2y^2+x^3$.
11. Chứng minh $f(x,y)=x^2+xy+y^2+x-y+1$ có duy nhất một điểm tới hạn và đó là cực tiểu toàn cục trên $\mathbb R^2$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $(0,0)$ có $D=-9<0$: điểm yên ngựa; $(1,1)$ có $D=27>0$, $f_{xx}=6>0$: cực tiểu địa phương $f(1,1)=-1$.
8. $(0,0)$: $D=8>0$, $f_{xx}=4>0$ (cực tiểu $0$); $(\pm1,0)$: $D=16e^{-2}>0$, $f_{xx}=-8e^{-1}<0$ (cực đại $2/e$); $(0,\pm1)$: $D=-8e^{-2}<0$ (yên ngựa $1/e$).
9. Cộng hai phương trình đạo hàm riêng được $x^3+y^3=0\Rightarrow y=-x$. Tại $(\pm\sqrt2,\mp\sqrt2)$: $D=384>0$, $f_{xx}=20>0$ (cực tiểu $-8$). Tại $(0,0)$: $D=0$; dọc $y=x$ có $f=2x^4>0$, dọc $y=-x$ có $f=2x^4-8x^2<0$ khi $x\ne0$ nhỏ, nên $(0,0)$ là yên ngựa.
10. $D=8-a^2>0\iff \lvert a\rvert<2\sqrt2$. Khi $a=\pm2\sqrt2$, trên đường $x\pm\sqrt2\,y=0$ ta có $f=x^3$ đổi dấu qua $0$, nên không phải cực tiểu; vậy điều kiện cần và đủ là $\lvert a\rvert<2\sqrt2$.
11. Điểm tới hạn duy nhất $(-1,1)$. Biến đổi $f(x,y)=\tfrac12(x+y)^2+\tfrac12(x+1)^2+\tfrac12(y-1)^2\ge0=f(-1,1)$ với mọi $(x,y)\in\mathbb R^2$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Điều kiện cần: $\nabla f=0$.
- $D=f_{xx}f_{yy}-f_{xy}^2$: $D>0$ thì cực trị (dấu $f_{xx}$ quyết định loại), $D<0$ thì yên ngựa, $D=0$ chưa biết.
- Tương đương: dấu các trị riêng của Hessian.
- Ở nhiều chiều, điểm yên ngựa phổ biến hơn cực tiểu.
</div>
