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

- viết phương trình tham số và chính tắc của đường thẳng qua một điểm theo một hướng;
- viết phương trình mặt phẳng qua một điểm với vector pháp tuyến, hoặc qua ba điểm không thẳng hàng;
- tìm giao điểm đường thẳng với mặt phẳng, giao tuyến hai mặt phẳng và góc giữa chúng;
- chứng minh và tính khoảng cách từ điểm đến mặt phẳng, từ điểm đến đường thẳng và giữa hai đường thẳng chéo nhau.

</div>

## 1. Bài toán mở đầu: Mô tả hình học tuyến tính trong không gian 3D

Trong mặt phẳng $\mathbb{R}^2$, một phương trình bậc nhất $ax + by = c$ xác định một đường thẳng. Nhưng khi bước sang không gian $\mathbb{R}^3$, một phương trình bậc nhất $ax + by + cz = d$ không còn là đường thẳng nữa—nó xác định cả một **mặt phẳng** vô hạn!

Hãy xét tình huống trong **đồ họa máy tính (ray tracing)**: một camera đặt tại gốc tọa độ $O(0,0,0)$ phát ra tia sáng đi theo hướng $\mathbf{d} = (1, 2, 3)$ hướng tới một tam giác tường phẳng có ba đỉnh $A(1,0,0)$, $B(0,2,0)$, $C(0,0,3)$. Để dựng hình ảnh, máy tính cần trả lời ba câu hỏi:
1. Làm sao biểu diễn tia sáng (đường thẳng) và bức tường (mặt phẳng) bằng đại số?
2. Tia sáng cắt mặt phẳng tường tại điểm nào và nghiêng với pháp tuyến góc bao nhiêu?
3. Nếu có một nguồn sáng tại $Q(1,1,1)$ hoặc một thanh xà thứ hai trong phòng, khoảng cách ngắn nhất từ $Q$ tới tường (hoặc giữa hai thanh xà chéo nhau) là bao nhiêu?

Để giải quyết trọn vẹn, ta cần phân biệt rõ vai trò của **vector chỉ phương** (cho vật 1 chiều là đường thẳng) và **vector pháp tuyến** (cho vật 2 chiều là mặt phẳng).

## 2. Trực giác hình học: Chỉ phương và Pháp tuyến

![Mặt phẳng xác định bởi điểm P0 và vector pháp tuyến n]({{ site.baseurl }}/img/chapter09/09_02_lines_planes.svg)
*Mặt phẳng đi qua $P_0$ nhận vector pháp tuyến $\mathbf{n}$ gồm mọi điểm $P$ sao cho $\mathbf{n}\cdot(P - P_0) = 0$.*

**Đường thẳng ($1$ bậc tự do):** Một đường thẳng hoàn toàn được xác định nếu biết *nơi xuất phát* $P_0$ và *hướng đi* $\mathbf{d} \ne \mathbf{0}$. Hãy hình dung một hạt xuất phát tại $P_0$ ở thời điểm $t = 0$ và chuyển động thẳng đều với vận tốc $\mathbf{d}$: tại thời điểm $t$, vị trí của hạt là $\mathbf{r}_0 + t\mathbf{d}$.

**Mặt phẳng ($2$ bậc tự do):** Ta có thể mô tả mặt phẳng bằng $P_0$ và *hai* vector chỉ phương không cùng phương nằm trên nó. Tuy nhiên, có một cách gọn hơn nhiều: thay vì chỉ ra hai hướng nằm *trong* mặt phẳng, ta chỉ ra **một hướng duy nhất vuông góc** với mặt phẳng đó—gọi là **vector pháp tuyến** $\mathbf{n} \ne \mathbf{0}$. Một điểm $P$ nằm trên mặt phẳng khi và chỉ khi mũi tên nối từ $P_0$ đến $P$ vuông góc với $\mathbf{n}$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường thẳng và Mặt phẳng).**
- **Đường thẳng** qua điểm $P_0(x_0, y_0, z_0)$ (vector vị trí $\mathbf{r}_0$) với vector chỉ phương $\mathbf{d} = (d_1, d_2, d_3) \ne \mathbf{0}$ là tập các điểm có vector vị trí:
  $$\mathbf{r}(t) = \mathbf{r}_0 + t\,\mathbf{d}, \qquad t \in \mathbb{R},$$
  tức dạng tham số $x = x_0 + td_1$, $y = y_0 + td_2$, $z = z_0 + td_3$. Khi $d_1, d_2, d_3 \ne 0$, khử $t$ cho **dạng chính tắc** $\dfrac{x-x_0}{d_1} = \dfrac{y-y_0}{d_2} = \dfrac{z-z_0}{d_3}$.
- **Mặt phẳng** qua $P_0$ với vector pháp tuyến $\mathbf{n} = (a, b, c) \ne \mathbf{0}$ là tập các điểm $P(x,y,z)$ thỏa mãn $\overrightarrow{P_0P} \perp \mathbf{n}$:
  $$\mathbf{n}\cdot(\mathbf{r} - \mathbf{r}_0) = 0 \iff ax + by + cz = d, \qquad d = \mathbf{n}\cdot\mathbf{r}_0.$$
</div>

Khi biết **ba điểm không thẳng hàng** $A, B, C$ trên mặt phẳng, hai vector $\overrightarrow{AB}$ và $\overrightarrow{AC}$ nằm trong mặt phẳng, nên tích có hướng $\mathbf{n} = \overrightarrow{AB} \times \overrightarrow{AC}$ (bài 09_01) lập tức cho ta một vector pháp tuyến.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Viết phương trình mặt phẳng qua $A(1,0,0)$, $B(0,2,0)$, $C(0,0,3)$:

Ta có $\overrightarrow{AB} = (-1,2,0)$ và $\overrightarrow{AC} = (-1,0,3)$, suy ra pháp tuyến

$$\mathbf{n} = (-1,2,0)\times(-1,0,3) = (6,3,2).$$

Thay tọa độ $A(1,0,0)$ để tìm $d = 6(1) + 3(0) + 2(0) = 6$, ta được $6x + 3y + 2z = 6$. Chia hai vế cho $6$: $\dfrac{x}{1} + \dfrac{y}{2} + \dfrac{z}{3} = 1$, đây là dạng **đoạn chắn** giúp đọc ngay ba giao điểm với các trục tọa độ.
</div>

### Video ngắn: Đường thẳng và mặt phẳng trong không gian 3D

{% include reel.html src="calc-0902-lines-planes-3d.mp4" caption="Phương trình tham số đường thẳng qua vectơ chỉ phương, mặt phẳng qua vectơ pháp tuyến, góc và giao tuyến hai mặt phẳng, công thức khoảng cách điểm-mặt và ray-tracing 3D (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0902-lines-planes-distances.mp4" caption="Chuyên sâu: Phương trình pháp tuyến mặt phẳng, góc giữa hai mặt phẳng và đường-mặt, khoảng cách hai đường thẳng chéo nhau qua pháp tuyến chung và giao điểm tia-mặt trong ray-tracing 3D (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Bản chất toán học: Giao điểm, góc và khoảng cách

Từ phương trình tham số của đường thẳng và phương trình pháp tuyến của mặt phẳng, các bài toán hình học không gian đều quy về những phép tính tích vô hướng và tích có hướng đơn giản.

- **Giao điểm đường thẳng và mặt phẳng:** Thay $(x(t), y(t), z(t))$ của đường thẳng vào $ax + by + cz = d$ để giải tìm $t$. Nếu phương trình bậc nhất theo $t$ có nghiệm duy nhất, đường thẳng cắt mặt phẳng; nếu vô nghiệm ($0\cdot t = \text{số} \ne 0$), đường thẳng song song; nếu đúng với mọi $t$, đường thẳng nằm trọn trong mặt phẳng.
- **Góc giữa hai mặt phẳng:** Hai mặt phẳng cắt nhau tạo thành góc $\varphi \in [0, \tfrac{\pi}{2}]$ đúng bằng góc nhọn giữa hai vector pháp tuyến $\mathbf{n}_1, \mathbf{n}_2$:
  $$\cos\varphi = \frac{\lvert\mathbf{n}_1\cdot\mathbf{n}_2\rvert}{\lVert\mathbf{n}_1\rVert\,\lVert\mathbf{n}_2\rVert}.$$

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giao điểm và góc).** Đường thẳng qua gốc $O$ với hướng $(1,2,3)$ có phương trình $\mathbf{r}(t) = (t, 2t, 3t)$. Thay vào mặt phẳng $6x + 3y + 2z = 6$:

$$6t + 6t + 6t = 6 \implies 18t = 6 \implies t = \frac{1}{3}.$$

Giao điểm là $\left(\tfrac{1}{3}, \tfrac{2}{3}, 1\right)$. Ngoài ra, góc giữa mặt phẳng $6x + 3y + 2z = 6$ (pháp tuyến $\mathbf{n}_1 = (6,3,2)$) và mặt phẳng $z = 0$ (pháp tuyến $\mathbf{n}_2 = \mathbf{k} = (0,0,1)$) thỏa mãn $\cos\varphi = \dfrac{2}{7} \implies \varphi \approx 73.4^\circ$.
</div>

Bây giờ, tại sao công thức khoảng cách từ điểm đến mặt phẳng và khoảng cách giữa hai đường thẳng chéo nhau lại có dạng trị tuyệt đối chia cho độ dài pháp tuyến? Câu trả lời nằm ở **hình chiếu vuông góc** (bài 09_01).

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức khoảng cách).**
1. Khoảng cách từ điểm $Q(x_1, y_1, z_1)$ đến mặt phẳng $ax + by + cz = d$ là
   $$\operatorname{dist}(Q, \text{mp}) = \frac{\lvert ax_1 + by_1 + cz_1 - d\rvert}{\sqrt{a^2 + b^2 + c^2}}.$$
2. Khoảng cách giữa hai đường thẳng chéo nhau $L_1: \mathbf{r} = \mathbf{a} + t\mathbf{u}$ và $L_2: \mathbf{r} = \mathbf{b} + s\mathbf{v}$ (với $\mathbf{u}\times\mathbf{v} \ne \mathbf{0}$) là
   $$\operatorname{dist}(L_1, L_2) = \frac{\lvert(\mathbf{b} - \mathbf{a})\cdot(\mathbf{u}\times\mathbf{v})\rvert}{\lVert\mathbf{u}\times\mathbf{v}\rVert}.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.**
1. Lấy một điểm $P_0$ bất kỳ trên mặt phẳng (vector vị trí $\mathbf{r}_0$, nên $\mathbf{n}\cdot\mathbf{r}_0 = d$). Khoảng cách ngắn nhất từ $Q$ (vector vị trí $\mathbf{q}$) đến mặt phẳng chính là độ dài hình chiếu vuông góc của $\overrightarrow{P_0Q} = \mathbf{q} - \mathbf{r}_0$ lên vector pháp tuyến $\mathbf{n} = (a,b,c)$:
   $$\operatorname{dist}(Q, \text{mp}) = \frac{\lvert\mathbf{n}\cdot(\mathbf{q} - \mathbf{r}_0)\rvert}{\lVert\mathbf{n}\rVert} = \frac{\lvert\mathbf{n}\cdot\mathbf{q} - \mathbf{n}\cdot\mathbf{r}_0\rvert}{\lVert\mathbf{n}\rVert} = \frac{\lvert ax_1 + by_1 + cz_1 - d\rvert}{\sqrt{a^2 + b^2 + c^2}}.$$
2. Hai đường thẳng $L_1, L_2$ nằm trên hai mặt phẳng song song có cùng vector pháp tuyến chung $\mathbf{n} = \mathbf{u}\times\mathbf{v}$ (vuông góc với cả hai hướng $\mathbf{u}$ và $\mathbf{v}$). Lấy đoạn nối $\mathbf{b} - \mathbf{a}$ từ điểm $A \in L_1$ đến điểm $B \in L_2$ rồi chiếu lên phương pháp tuyến $\mathbf{n}$: độ dài hình chiếu chính là khoảng cách giữa hai mặt phẳng song song đó, tức công thức (2). (Lưu ý tử số là thể tích hình hộp và mẫu số là diện tích đáy!) Khi $L_1$ và $L_2$ cắt nhau, $\mathbf{b}-\mathbf{a}, \mathbf{u}, \mathbf{v}$ đồng phẳng nên khoảng cách bằng $0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Khoảng cách từ gốc $O(0,0,0)$ đến $6x + 3y + 2z = 6$ là $\dfrac{\lvert 0 - 6\rvert}{\sqrt{36 + 9 + 4}} = \dfrac{6}{7}$. Từ điểm $Q(1,1,1)$: $\dfrac{\lvert 6 + 3 + 2 - 6\rvert}{7} = \dfrac{5}{7}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Tính khoảng cách giữa hai đường thẳng $L_1: (1,0,0) + t(1,1,0)$ và $L_2: (0,0,2) + s(0,1,1)$.

Ta có $\mathbf{u}\times\mathbf{v} = (1,1,0)\times(0,1,1) = (1,-1,1)$, và $\mathbf{b}-\mathbf{a} = (-1,0,2)$. Tích hỗn tạp $(\mathbf{b}-\mathbf{a})\cdot(\mathbf{u}\times\mathbf{v}) = -1 + 0 + 2 = 1$. Do đó khoảng cách là $\dfrac{1}{\sqrt{1^2+(-1)^2+1^2}} = \dfrac{1}{\sqrt{3}} \approx 0.577$.
</div>

## 4. Thí nghiệm hình học và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Vị trí tương đối đường thẳng – mặt phẳng).** Xét mặt phẳng cố định $(P): 6x + 3y + 2z = 6$ (pháp tuyến $\mathbf{n} = (6,3,2)$) và họ đường thẳng $L: \mathbf{r}(t) = (0, 0, z_0) + t(1, 2, c)$ (đi qua $M_0(0,0,z_0)$ với chỉ phương $\mathbf{d} = (1,2,c)$). Thay vào phương trình $(P)$ ta được $(12 + 2c)t = 6 - 2z_0$:

| Trường hợp | $(z_0, c)$ | $\mathbf{d}\cdot\mathbf{n}$ | Phương trình tìm $t$ | Kết luận hình học |
|---|---|---|---|---|
| 1 | $(0, 3)$ | $18$ | $18t = 6 \implies t = \tfrac{1}{3}$ | Cắt tại $(\tfrac{1}{3}, \tfrac{2}{3}, 1)$ |
| 2 | $(0, -6)$ | $0$ | $0\cdot t = 6$ (vô nghiệm) | Song song, không cắt |
| 3 | $(3, -6)$ | $0$ | $0\cdot t = 0$ (vô số nghiệm) | Nằm trọn trong $(P)$ |
| 4 | $(3, 1)$ | $14$ | $14t = 0 \implies t = 0$ | Cắt tại chính $M_0(0,0,3)$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau:
1. Đại lượng $\mathbf{d}\cdot\mathbf{n}$ đóng vai trò gì trong việc quyết định đường thẳng có cắt mặt phẳng hay không?
2. Khi $\mathbf{d}\cdot\mathbf{n} = 0$, làm sao phân biệt được đường thẳng *song song* với mặt phẳng hay *nằm trong* mặt phẳng?
3. Trong trường hợp 2 (song song), khoảng cách từ đường thẳng $L$ đến mặt phẳng $(P)$ bằng bao nhiêu?
4. Nếu giữ nguyên điểm $M_0(0,0,0)$ và muốn đường thẳng cắt $(P)$ *vuông góc*, ta phải chọn chỉ phương $\mathbf{d}$ thế nào?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. $\mathbf{d}\cdot\mathbf{n}$ là hệ số của $t$. Khi $\mathbf{d}\cdot\mathbf{n} \ne 0$, đường thẳng không vuông góc với pháp tuyến nên chắc chắn cắt mặt phẳng tại đúng một điểm.
2. Khi $\mathbf{d}\cdot\mathbf{n} = 0$, ta kiểm tra xem điểm xuất phát $M_0$ có nằm trên $(P)$ không (tức $6x_0 + 3y_0 + 2z_0 = 6$ hay không): ở TH 2 thì $0 \ne 6$ (song song), còn TH 3 thì $6 = 6$ (nằm trong $(P)$).
3. Lấy bất kỳ điểm nào trên $L$, chẳng hạn $M_0(0,0,0)$: khoảng cách là $\dfrac{\lvert 0 - 6\rvert}{7} = \dfrac{6}{7}$.
4. Đường thẳng vuông góc với $(P)$ khi chỉ phương $\mathbf{d}$ cùng phương với pháp tuyến $\mathbf{n}$, chẳng hạn $\mathbf{d} = (6,3,2)$ (ứng với $c = \tfrac{2}{3}$ nếu viết dạng $(1, 2, c)$ thì không cùng phương với $(6,3,2)$, vì $1:2 \ne 6:3$!).

</details>
</div>

## 5. Ứng dụng

Từ hình học tuyến tính của đường thẳng và mặt phẳng, hai lĩnh vực ứng dụng nổi bật nhất là **đồ họa máy tính** và **học máy phân loại**.

### Nhóm A – Đồ họa 3D: Chiếu sáng Lambert và Dò tia

- **Chiếu sáng bề mặt:** Mọi mô hình 3D trong game hay hoạt hình đều được ghép từ hàng triệu mặt tam giác. Mỗi tam giác $ABC$ có vector pháp tuyến $\mathbf{n} = \overrightarrow{AB}\times\overrightarrow{AC}$ (thứ tự các đỉnh theo quy tắc bàn tay phải quy định mặt nào hướng ra ngoài). Theo mô hình phản xạ khuếch tán **Lambert**, độ sáng của tam giác tỷ lệ với $\max(0, \hat{\mathbf{n}}\cdot\hat{\mathbf{l}})$, trong đó $\hat{\mathbf{l}}$ là vector đơn vị hướng tới nguồn sáng. Nếu mặt quay lưng lại nguồn sáng ($\hat{\mathbf{n}}\cdot\hat{\mathbf{l}} < 0$), tam giác nhận độ sáng $0$ (nằm trong bóng tối).

### Nhóm B – Học máy: Máy vector hỗ trợ (SVM)

- **Siêu phẳng phân cách và lề cực đại:** Trong bài toán phân loại nhị phân (ví dụ phân biệt email rác và email thường dựa trên $n$ đặc trưng), bộ phân loại tuyến tính dùng một **siêu phẳng** $\mathbf{w}\cdot\mathbf{x} + b = 0$ trong $\mathbb{R}^n$ để chia đôi không gian dữ liệu. Theo Định lý 1 (tổng quát hóa cho $\mathbb{R}^n$), khoảng cách từ một điểm dữ liệu $\mathbf{x}_i$ đến siêu phẳng là $\dfrac{\lvert\mathbf{w}\cdot\mathbf{x}_i + b\rvert}{\lVert\mathbf{w}\rVert}$.
- Với quy ước chuẩn hóa $\lvert\mathbf{w}\cdot\mathbf{x}_i + b\rvert = 1$ tại các điểm gần siêu phẳng nhất (gọi là các *vector hỗ trợ*), bề rộng của hành lang an toàn (**lề** – margin) giữa hai lớp dữ liệu đúng bằng $\dfrac{2}{\lVert\mathbf{w}\rVert}$. Thuật toán **SVM** tìm siêu phẳng tốt nhất bằng cách cực đại hóa lề, tức cực tiểu hóa $\lVert\mathbf{w}\rVert$.

## 6. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá, kèm phần bài tập bổ sung phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Viết phương trình tham số của đường thẳng qua $A(1,2,3)$ và $B(3,1,0)$.
2. Viết phương trình mặt phẳng qua $(1,-1,2)$ vuông góc với $(2,1,-1)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $(1,2,3)+t(2,-1,-3)$.
2. $2x+y-z=-1$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm giao tuyến của hai mặt phẳng $x+y+z=1$ và $x-y=0$.
4. Tìm khoảng cách giữa hai mặt phẳng song song $x+2y+2z=3$ và $x+2y+2z=12$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Hướng $(1,1,1)\times(1,-1,0)=(1,1,-2)$; một điểm chung $(0,0,1)$. Giao tuyến $(0,0,1)+t(1,1,-2)$.
4. Lấy $(3,0,0)$ trên mặt thứ nhất: $\tfrac{\lvert 3-12\rvert}{3}=3$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tìm điểm trên mặt phẳng $6x+3y+2z=6$ gần gốc tọa độ nhất.
6. Chứng minh rằng bốn điểm $A,B,C,D$ đồng phẳng khi và chỉ khi $\overrightarrow{AD}\cdot(\overrightarrow{AB}\times\overrightarrow{AC})=0$, và kiểm tra cho $(1,0,0)$, $(0,2,0)$, $(0,0,3)$, $\left(\tfrac13,\tfrac23,1\right)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đi từ gốc theo pháp tuyến: $t(6,3,2)$ với $49t=6$. Điểm $\tfrac6{49}(6,3,2)$, cách gốc $\tfrac67$.
6. Thể tích hình hộp bằng $0$. Với các điểm đã cho: $\overrightarrow{AD}=\left(-\tfrac23,\tfrac23,1\right)$, nhân vô hướng với $(6,3,2)$: $-4+2+2=0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Trong $\mathbb{R}^3$, tại sao ta biểu diễn **mặt phẳng** bằng một phương trình đại số $ax+by+cz=d$, còn **đường thẳng** lại thường biểu diễn bằng hệ phương trình tham số $\mathbf{r}(t)=\mathbf{r}_0+t\mathbf{d}$ (thay vì cố viết một phương trình duy nhất)?
8. *(Tư duy phản biện)* Một sinh viên muốn tìm khoảng cách giữa hai đường thẳng chéo nhau $L_1, L_2$ và áp dụng công thức $\dfrac{\lvert(\mathbf{b}-\mathbf{a})\cdot(\mathbf{u}\times\mathbf{v})\rvert}{\lVert\mathbf{u}\times\mathbf{v}\rVert}$, nhưng nhận được kết quả mẫu số $\lVert\mathbf{u}\times\mathbf{v}\rVert = 0$. Điều gì đã xảy ra, và làm sao tính khoảng cách đúng trong trường hợp đó?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Mỗi phương trình tuyến tính độc lập làm giảm $1$ bậc tự do: trong $\mathbb{R}^3$, $1$ phương trình $ax+by+cz=d$ cắt còn $3 - 1 = 2$ bậc tự do (mặt phẳng); để còn $1$ bậc tự do (đường thẳng), cần giao của *hai* mặt phẳng độc lập. Phương trình tham số mô tả trực tiếp $1$ bậc tự do thông qua đúng $1$ tham số $t$.
8. Khi $\mathbf{u}\times\mathbf{v} = \mathbf{0}$, hai đường thẳng **song song** (hoặc trùng nhau), không phải chéo nhau! Khi đó chỉ cần lấy một điểm $A \in L_1$ và tính khoảng cách từ $A$ đến $L_2$: $d = \dfrac{\lVert(\mathbf{b}-\mathbf{a})\times\mathbf{v}\rVert}{\lVert\mathbf{v}\rVert}$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Trong đồ họa 3D, phép kiểm tra va chạm giữa tia sáng $\mathbf{r}(t) = \mathbf{o} + t\mathbf{d}$ ($t \ge 0$) và một tam giác $ABC$ không chỉ tìm giao điểm $P$ với mặt phẳng $(ABC)$ mà còn phải kiểm tra $P$ có nằm *bên trong* tam giác $ABC$ hay không. Hãy tìm hiểu **tọa độ trọng tâm (barycentric coordinates)** $P = \alpha A + \beta B + \gamma C$ ($\alpha + \beta + \gamma = 1$) và điều kiện $\alpha, \beta, \gamma \ge 0$.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Các hệ số $\alpha, \beta, \gamma$ chính là tỷ số diện tích các tam giác con $\frac{S_{PBC}}{S_{ABC}}$, $\frac{S_{APC}}{S_{ABC}}$, $\frac{S_{ABP}}{S_{ABC}}$, có thể tính trực tiếp bằng tích có hướng! Phương pháp **Möller–Trumbore** nổi tiếng trong đồ họa tính trực tiếp $(t, \beta, \gamma)$ chỉ bằng tích vô hướng và tích có hướng mà không cần dựng phương trình mặt phẳng riêng.
{: start="9"}

</details>

**Bổ sung (phong cách Demidovich).**

10. Viết phương trình mặt phẳng đi qua $M_0(1, -2, 3)$ và chứa đường thẳng $\dfrac{x - 1}{2} = \dfrac{y + 1}{-1} = \dfrac{z - 2}{4}$.
11. Tìm giao điểm của đường thẳng $\dfrac{x - 2}{1} = \dfrac{y + 1}{-2} = \dfrac{z - 1}{3}$ và mặt phẳng $2x + y - z + 3 = 0$.
12. Tính khoảng cách giữa hai mặt phẳng song song $2x - 2y + z - 5 = 0$ và $2x - 2y + z + 7 = 0$.
13. Tính khoảng cách từ điểm $P(1, 2, -1)$ đến đường thẳng $\mathbf{r}(t) = (0, 1, 2) + t(1, -1, 2)$.
14. Tính khoảng cách giữa hai đường thẳng chéo nhau $d_1: \dfrac{x - 1}{2} = \dfrac{y}{1} = \dfrac{z + 1}{-1}$ và $d_2: \dfrac{x + 1}{1} = \dfrac{y - 2}{-1} = \dfrac{z}{2}$.
15. Viết phương trình tham số của hình chiếu vuông góc của đường thẳng $\dfrac{x - 1}{1} = \dfrac{y + 1}{2} = \dfrac{z}{1}$ lên mặt phẳng $x + y + z - 3 = 0$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. Lấy $A(1, -1, 2)$ và $\mathbf{u} = (2, -1, 4)$ trên đường thẳng; $\mathbf{n} = \mathbf{u}\times\vec{AM_0} = (3, -2, -2) \implies 3x - 2y - 2z - 1 = 0$.
11. Thế $x = 2+t$, $y = -1-2t$, $z = 1+3t$ vào mặt phẳng được $5 - 3t = 0 \implies t = \frac{5}{3}$, giao điểm $\left(\frac{11}{3}, -\frac{13}{3}, 6\right)$.
12. $d = \frac{\lvert 7 - (-5)\rvert}{\sqrt{2^2 + (-2)^2 + 1^2}} = \frac{12}{3} = 4$.
13. Với $A(0, 1, 2)$ và $\mathbf{u} = (1, -1, 2)$, ta có $\vec{AP}\times\mathbf{u} = (-1, -5, -2) \implies d = \frac{\sqrt{30}}{\sqrt{6}} = \sqrt{5}$.
14. $\vec{A_1A_2} = (-2, 2, 1)$, $\mathbf{u}_1\times\mathbf{u}_2 = (1, -5, -3) \implies d = \frac{\lvert (\mathbf{u}_1\times\mathbf{u}_2)\cdot\vec{A_1A_2}\rvert}{\lVert\mathbf{u}_1\times\mathbf{u}_2\rVert} = \frac{15}{\sqrt{35}} = \frac{3\sqrt{35}}{7}$.
15. Mặt phẳng phụ chứa đường thẳng và vuông góc với $x+y+z-3=0$ có pháp tuyến $(1,2,1)\times(1,1,1) = (1, 0, -1)$ và đi qua $(1, -1, 0)$ nên là $x - z - 1 = 0$. Giao tuyến hai mặt phẳng cho $\mathbf{r}(t) = (1, 2, 0) + t(1, -2, 1)$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Đường thẳng ($1$ bậc tự do):** $\mathbf{r}(t) = \mathbf{r}_0 + t\mathbf{d}$, đặc trưng bởi điểm đi qua và vector chỉ phương $\mathbf{d}$.
- **Mặt phẳng ($2$ bậc tự do):** $\mathbf{n}\cdot(\mathbf{r} - \mathbf{r}_0) = 0 \iff ax + by + cz = d$, đặc trưng bởi điểm đi qua và vector pháp tuyến $\mathbf{n}$; qua ba điểm không thẳng hàng lấy $\mathbf{n} = \overrightarrow{AB}\times\overrightarrow{AC}$.
- **Khoảng cách (bản chất là hình chiếu lên pháp tuyến):** từ điểm đến mặt phẳng là $\frac{\lvert ax_1+by_1+cz_1-d\rvert}{\sqrt{a^2+b^2+c^2}}$; giữa hai đường chéo nhau là $\frac{\lvert(\mathbf{b}-\mathbf{a})\cdot(\mathbf{u}\times\mathbf{v})\rvert}{\lVert\mathbf{u}\times\mathbf{v}\rVert}$.
- **Ứng dụng:** chiếu sáng Lambert & dò tia trong đồ họa 3D, siêu phẳng phân cách có lề cực đại trong SVM.
</div>
