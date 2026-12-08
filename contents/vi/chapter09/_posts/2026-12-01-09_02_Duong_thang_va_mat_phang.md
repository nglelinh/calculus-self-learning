---
layout: post
title: "Đường thẳng và mặt phẳng"
chapter: '09'
order: 2
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Phương trình tham số của đường thẳng, phương trình tổng quát của mặt phẳng, giao điểm, góc, khoảng cách từ điểm đến mặt phẳng và giữa hai đường thẳng chéo nhau."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- viết phương trình tham số của đường thẳng qua một điểm theo một hướng;
- viết phương trình mặt phẳng qua một điểm với vectơ pháp tuyến, hoặc qua ba điểm;
- tìm giao điểm đường thẳng với mặt phẳng và góc giữa hai mặt phẳng;
- tính khoảng cách từ điểm đến mặt phẳng và giữa hai đường thẳng chéo nhau.

</div>

## Vì sao cần bài này

Đường thẳng và mặt phẳng là các vật "tuyến tính" của không gian. Chúng là xấp xỉ bậc một của đường cong và mặt cong: tiếp tuyến (bài 09_03) và mặt phẳng tiếp xúc (chương 10). Trong học máy, một bộ phân loại tuyến tính chính là một mặt phẳng (siêu phẳng) chia đôi không gian dữ liệu.

## Đường thẳng

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Đường thẳng qua điểm $P_0$ (vectơ vị trí $\mathbf r_0$) với vectơ chỉ phương $\mathbf d\ne\mathbf 0$ là tập các điểm

$$\mathbf r(t)=\mathbf r_0+t\,\mathbf d,\qquad t\in\mathbb R,$$

tức $x=x_0+td_1$, $y=y_0+td_2$, $z=z_0+td_3$.
</div>

Có thể hiểu $t$ là thời gian: một hạt xuất phát tại $P_0$ và chuyển động thẳng đều với vận tốc $\mathbf d$.

## Mặt phẳng

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Mặt phẳng qua $P_0$ với vectơ pháp tuyến $\mathbf n=(a,b,c)\ne\mathbf 0$ là tập các điểm $P$ sao cho $\overrightarrow{P_0P}\perp\mathbf n$:

$$\mathbf n\cdot(\mathbf r-\mathbf r_0)=0\iff ax+by+cz=d,\qquad d=\mathbf n\cdot\mathbf r_0 .$$

</div>

Qua ba điểm không thẳng hàng $A,B,C$: lấy $\mathbf n=\overrightarrow{AB}\times\overrightarrow{AC}$ (bài 09_01).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Mặt phẳng qua $A(1,0,0)$, $B(0,2,0)$, $C(0,0,3)$: $\mathbf n=(-1,2,0)\times(-1,0,3)=(6,3,2)$, nên $6x+3y+2z=6$ (thay $A$ để tìm $d$). Chia cho 6: $\tfrac x1+\tfrac y2+\tfrac z3=1$, dạng "đoạn chắn" đọc ngay ba giao điểm với các trục.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giao điểm).** Đường thẳng qua gốc với hướng $(1,2,3)$: $\mathbf r(t)=(t,2t,3t)$. Thay vào $6x+3y+2z=6$: $6t+6t+6t=6$, $t=\tfrac13$. Giao điểm $\left(\tfrac13,\tfrac23,1\right)$.
</div>

**Góc giữa hai mặt phẳng** là góc giữa hai pháp tuyến (lấy góc nhọn): $\cos\varphi=\tfrac{\vert \mathbf n_1\cdot\mathbf n_2\vert }{\lVert\mathbf n_1\rVert\lVert\mathbf n_2\rVert}$. Mặt phẳng ở ví dụ 1 và mặt $z=0$ (pháp tuyến $\mathbf k$): $\cos\varphi=\tfrac27$, $\varphi\approx73.4^\circ$.

## Khoảng cách

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Khoảng cách từ điểm $Q(x_1,y_1,z_1)$ đến mặt phẳng $ax+by+cz=d$ là

$$\operatorname{dist}=\frac{|ax_1+by_1+cz_1-d|}{\sqrt{a^2+b^2+c^2}}.$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Lấy $P_0$ bất kỳ trên mặt phẳng. Khoảng cách là độ dài hình chiếu của $\overrightarrow{P_0Q}$ lên pháp tuyến: $\dfrac{\vert \mathbf n\cdot(\mathbf q-\mathbf r_0)\vert }{\lVert\mathbf n\rVert}$. Mà $\mathbf n\cdot\mathbf q-\mathbf n\cdot\mathbf r_0=ax_1+by_1+cz_1-d$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Từ gốc đến $6x+3y+2z=6$: $\tfrac6{\sqrt{49}}=\tfrac67$. Từ $(1,1,1)$: $\tfrac{\vert 6+3+2-6\vert }7=\tfrac57$.
</div>

**Hai đường thẳng chéo nhau** $\mathbf r=\mathbf a+t\mathbf u$ và $\mathbf r=\mathbf b+s\mathbf v$ (không song song): vectơ $\mathbf n=\mathbf u\times\mathbf v$ vuông góc với cả hai, nên khoảng cách là $\dfrac{\vert (\mathbf b-\mathbf a)\cdot(\mathbf u\times\mathbf v)\vert }{\lVert\mathbf u\times\mathbf v\rVert}$; bằng 0 khi hai đường cắt nhau.

<div class="textbook-example" markdown="1">
**Ví dụ 4.** $L_1:(1,0,0)+t(1,1,0)$, $L_2:(0,0,2)+s(0,1,1)$. $\mathbf u\times\mathbf v=(1,-1,1)$, $\mathbf b-\mathbf a=(-1,0,2)$, tích vô hướng $1$. Khoảng cách $\tfrac1{\sqrt3}\approx0.577$.
</div>

## Ứng dụng

**Đồ hoạ 3D: chiếu sáng.** Mỗi mặt tam giác của mô hình 3D có pháp tuyến $\mathbf n=\overrightarrow{AB}\times\overrightarrow{AC}$ (thứ tự đỉnh quyết định mặt nào là "mặt ngoài"). Theo mô hình Lambert, độ sáng tỉ lệ với $\max(0,\hat{\mathbf n}\cdot\hat{\mathbf l})$, với $\hat{\mathbf l}$ là hướng tới nguồn sáng.

**Học máy: máy vectơ hỗ trợ (SVM).** Bộ phân loại tuyến tính dùng siêu phẳng $\mathbf w\cdot\mathbf x+b=0$. Theo định lý 1 (trong $\mathbb R^n$), khoảng cách từ điểm dữ liệu $\mathbf x$ đến siêu phẳng là $\tfrac{\vert \mathbf w\cdot\mathbf x+b\vert }{\lVert\mathbf w\rVert}$. Với chuẩn hoá $\vert \mathbf w\cdot\mathbf x+b\vert =1$ tại các điểm gần nhất, lề bằng $\tfrac2{\lVert\mathbf w\rVert}$; SVM cực đại hoá lề bằng cách cực tiểu hoá $\lVert\mathbf w\rVert$.

## Bài tập

**Cơ bản.**

1. Viết phương trình tham số của đường thẳng qua $A(1,2,3)$ và $B(3,1,0)$.
2. Viết phương trình mặt phẳng qua $(1,-1,2)$ vuông góc với $(2,1,-1)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $(1,2,3)+t(2,-1,-3)$.
2. $2x+y-z=-1$.

</details>

**Trung bình.**

3. Tìm giao tuyến của hai mặt phẳng $x+y+z=1$ và $x-y=0$.
4. Tìm khoảng cách giữa hai mặt phẳng song song $x+2y+2z=3$ và $x+2y+2z=12$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Hướng $(1,1,1)\times(1,-1,0)=(1,1,-2)$; một điểm chung $(0,0,1)$. Giao tuyến $(0,0,1)+t(1,1,-2)$.
4. Lấy $(3,0,0)$ trên mặt thứ nhất: $\tfrac{\vert 3-12\vert }3=3$.
{: start="3"}

</details>

**Nâng cao.**

5. Tìm điểm trên mặt phẳng $6x+3y+2z=6$ gần gốc toạ độ nhất.
6. Chứng minh rằng bốn điểm $A,B,C,D$ đồng phẳng khi và chỉ khi $\overrightarrow{AD}\cdot(\overrightarrow{AB}\times\overrightarrow{AC})=0$, và kiểm tra cho $(1,0,0)$, $(0,2,0)$, $(0,0,3)$, $\left(\tfrac13,\tfrac23,1\right)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Đi từ gốc theo pháp tuyến: $t(6,3,2)$ với $49t=6$. Điểm $\tfrac6{49}(6,3,2)$, cách gốc $\tfrac67$.
6. Thể tích hình hộp bằng 0. Với các điểm đã cho: $\overrightarrow{AD}=\left(-\tfrac23,\tfrac23,1\right)$, nhân vô hướng với $(6,3,2)$: $-4+2+2=0$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Viết phương trình mặt phẳng đi qua $M_0(1, -2, 3)$ và chứa đường thẳng $\dfrac{x - 1}{2} = \dfrac{y + 1}{-1} = \dfrac{z - 2}{4}$.
8. Tìm giao điểm của đường thẳng $\dfrac{x - 2}{1} = \dfrac{y + 1}{-2} = \dfrac{z - 1}{3}$ và mặt phẳng $2x + y - z + 3 = 0$.
9. Tính khoảng cách giữa hai mặt phẳng song song $2x - 2y + z - 5 = 0$ và $2x - 2y + z + 7 = 0$.
10. Tính khoảng cách từ điểm $P(1, 2, -1)$ đến đường thẳng $\mathbf{r}(t) = (0, 1, 2) + t(1, -1, 2)$.
11. Tính khoảng cách giữa hai đường thẳng chéo nhau $d_1: \dfrac{x - 1}{2} = \dfrac{y}{1} = \dfrac{z + 1}{-1}$ và $d_2: \dfrac{x + 1}{1} = \dfrac{y - 2}{-1} = \dfrac{z}{2}$.
12. Viết phương trình tham số của hình chiếu vuông góc của đường thẳng $\dfrac{x - 1}{1} = \dfrac{y + 1}{2} = \dfrac{z}{1}$ lên mặt phẳng $x + y + z - 3 = 0$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Lấy $A(1, -1, 2)$ và $\mathbf{u} = (2, -1, 4)$ trên đường thẳng; $\mathbf{n} = \mathbf{u}\times\vec{AM_0} = (3, -2, -2) \implies 3x - 2y - 2z - 1 = 0$.
8. Thế $x = 2+t$, $y = -1-2t$, $z = 1+3t$ vào mặt phẳng được $5 - 3t = 0 \implies t = \frac{5}{3}$, giao điểm $\left(\frac{11}{3}, -\frac{13}{3}, 6\right)$.
9. $d = \frac{\lvert 7 - (-5)\rvert}{\sqrt{2^2 + (-2)^2 + 1^2}} = \frac{12}{3} = 4$.
10. Với $A(0, 1, 2)$ và $\mathbf{u} = (1, -1, 2)$, ta có $\vec{AP}\times\mathbf{u} = (-1, -5, -2) \implies d = \frac{\sqrt{30}}{\sqrt{6}} = \sqrt{5}$.
11. $\vec{A_1A_2} = (-2, 2, 1)$, $\mathbf{u}_1\times\mathbf{u}_2 = (1, -5, -3) \implies d = \frac{\lvert (\mathbf{u}_1\times\mathbf{u}_2)\cdot\vec{A_1A_2}\rvert}{\lVert\mathbf{u}_1\times\mathbf{u}_2\rVert} = \frac{15}{\sqrt{35}} = \frac{3\sqrt{35}}{7}$.
12. Mặt phẳng phụ chứa đường thẳng và vuông góc với $x+y+z-3=0$ có pháp tuyến $(1,2,1)\times(1,1,1) = (1, 0, -1)$ và đi qua $(1, -1, 0)$ nên là $x - z - 1 = 0$. Giao tuyến hai mặt phẳng cho $\mathbf{r}(t) = (1, 2, 0) + t(1, -2, 1)$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đường thẳng: $\mathbf r=\mathbf r_0+t\mathbf d$. Mặt phẳng: $\mathbf n\cdot(\mathbf r-\mathbf r_0)=0$, tức $ax+by+cz=d$.
- Pháp tuyến qua ba điểm: $\overrightarrow{AB}\times\overrightarrow{AC}$.
- Khoảng cách điểm đến mặt phẳng: $\tfrac{\vert ax_1+by_1+cz_1-d\vert }{\sqrt{a^2+b^2+c^2}}$; giữa hai đường chéo nhau: $\tfrac{\vert (\mathbf b-\mathbf a)\cdot(\mathbf u\times\mathbf v)\vert }{\lVert\mathbf u\times\mathbf v\rVert}$.
- Ứng dụng: chiếu sáng trong đồ hoạ, lề của SVM.
</div>
