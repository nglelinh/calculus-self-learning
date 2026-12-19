---
layout: post
title: "Tích phân mặt loại một"
chapter: '15'
order: 2
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "Tích phân của hàm vô hướng trên mặt, dùng tính đối xứng; khối lượng, trọng tâm và mômen quán tính của vỏ mỏng; nhiệt độ trung bình trên mặt cầu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tính $\iint_S f\,dS$ bằng cách quy về tích phân kép qua phần tử diện tích $dS=\lVert r_u\times r_v\rVert\,du\,dv$;
- khai thác tính đối xứng để tính nhanh tích phân trên mặt cầu mà không cần lấy nguyên hàm;
- tính khối lượng, trọng tâm và mômen quán tính của một vỏ mỏng $3\text{D}$;
- tính giá trị trung bình theo diện tích trên bề mặt hành tinh.

</div>

## 1. Bài toán mở đầu: Nhiệt độ trung bình trên bề mặt Trái Đất

Giả sử nhiệt độ trên bề mặt một hành tinh hình cầu bán kính $R$ phụ thuộc vào vĩ độ theo mô hình $T = T_0 - T_1 \cos^2\varphi$ (ấm nhất $T_0$ ở xích đạo $\varphi = \pi/2$, lạnh nhất $T_0 - T_1$ ở hai cực $\varphi = 0, \pi$).

Nếu chỉ lấy trung bình cộng theo góc vĩ độ $\varphi$, vùng cực sẽ bị gán trọng số quá lớn vì các vòng vĩ tuyến gần cực nhỏ hơn nhiều so với vùng xích đạo. Để tính đúng nhiệt độ trung bình của hành tinh, ta phải lấy trung bình có trọng số theo **diện tích thực tế** từng mảnh vỏ cầu: $\dfrac{1}{A(S)}\iint_S T\,dS$.

**Câu hỏi:** Tích phân mặt loại một $\iint_S f\,dS$ được tính như thế nào, và có mẹo đối xứng nào giúp ta tính $\iint_S \cos^2\varphi\,dS$ trong $10$ giây?

## 2. Trực giác và Định nghĩa

![Tích phân mặt loại một cộng dồn trên từng mảnh dS]({{ site.baseurl }}/img/chapter15/15_02_surface_integral_scalar.svg)
*Mỗi mảnh nhỏ $dS = \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert\,du\,dv$ được nhân với mật độ $f$ rồi cộng dồn trên toàn mặt $S$.*

Nếu tích phân đường loại một (bài 14_02) cộng một đại lượng vô hướng dọc theo sợi dây ($ds$), thì **tích phân mặt loại một** cộng đại lượng vô hướng $f(x, y, z)$ trên từng mảnh diện tích nhỏ $dS$ của một tấm vỏ mỏng.

<div class="textbook-definition" markdown="1">
**Định nghĩa (Tích phân mặt loại một).** Cho mặt trơn $S$ tham số hóa bởi $r:D\to\mathbb R^3$ và hàm $f$ liên tục trên $S$:

$$\iint_S f\,dS = \iint_D f(r(u,v))\,\lVert r_u\times r_v\rVert\,du\,dv.$$
</div>

Tương tự tích phân đường loại một, giá trị của $\iint_S f\,dS$ **không phụ thuộc cách tham số hóa hay hướng pháp tuyến** của mặt $S$. Hai công thức $dS$ dùng nhiều nhất là:
- **Mặt cầu** bán kính $R$: $dS = R^2\sin\varphi\,d\varphi\,d\theta$.
- **Đồ thị** $z=g(x,y)$: $dS = \sqrt{1+g_x^2+g_y^2}\,dA$.

### Video ngắn: Tích phân mặt loại một

{% include reel.html src="calc-1502-surface-integral-scalar.mp4" caption="Trực quan hóa tích phân mặt vô hướng trên dS, mẹo đối xứng trên mặt cầu đơn vị, trọng tâm và mômen quán tính vỏ bán cầu cùng bài toán nhiệt độ trung bình hành tinh." %}

{% include reel.html src="calc-1502-surface-scalar-shell.mp4" caption="Chuyên sâu: Tích phân mặt loại một bất biến với định hướng, mẹo đối xứng, khối lượng, trọng tâm, mômen quán tính vỏ cầu rỗng (2/3 MR²) và nhiệt độ trung bình mặt cầu (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Khám phá sức mạnh của Đối xứng và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mẹo đối xứng trên mặt cầu).** Tính $\iint_S z^2\,dS$ trên mặt cầu đơn vị $x^2+y^2+z^2=1$.
Do mặt cầu hoàn toàn đối xứng khi đổi vai trò ba trục $x, y, z$, ta có:

$$\iint_S x^2\,dS = \iint_S y^2\,dS = \iint_S z^2\,dS.$$

Cộng cả ba tích phân lại: $3\iint_S z^2\,dS = \iint_S (x^2+y^2+z^2)\,dS = \iint_S 1\,dS = 4\pi$. Suy ra ngay $\iint_S z^2\,dS = \dfrac{4\pi}{3}$ mà **không cần tính tích phân trực tiếp**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Trọng tâm vỏ bán cầu).** Tính $\iint_S z\,dS$ trên nửa mặt cầu trên $z\ge 0$ bán kính $R$:

$$\int_0^{2\pi}\int_0^{\pi/2} R\cos\varphi\cdot R^2\sin\varphi\,d\varphi\,d\theta = 2\pi R^3\cdot\frac12 = \pi R^3.$$

Chia cho diện tích $2\pi R^2$: trọng tâm của vỏ bán cầu ở độ cao $\bar z = \dfrac{R}{2}$ (đúng chính giữa — hệ quả trực tiếp của định lý đới cầu Archimedes, cao hơn trọng tâm $\tfrac{3}{8}R$ của bán cầu đặc).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Mặt đồ thị).** $\iint_S y\,dS$ với $S: z=x+y^2$, $0\le x\le 1$, $0\le y\le 2$. Có $dS=\sqrt{1+1+4y^2}\,dA$:

$$\int_0^1\int_0^2 y\sqrt{2+4y^2}\,dy\,dx=\Big[\frac{(2+4y^2)^{3/2}}{12}\Big]_0^2=\frac{18^{3/2}-2^{3/2}}{12}=\frac{13\sqrt 2}{3}\approx 6.13.$$
</div>


**Ví dụ 4 (Mặt nón tròn xoay — tham số hóa trực tiếp hay mặt đồ thị?).** Tính $\iint_S z\,dS$, trong đó $S$ là phần mặt nón $z = \sqrt{x^2 + y^2}$ nằm giữa hai mặt phẳng $z = 1$ và $z = 3$.

- **Bước 1 — Dùng công thức mặt đồ thị $z = g(x, y)$.** Với $g(x, y) = \sqrt{x^2 + y^2}$ (khả vi với $(x, y) \ne (0, 0)$):
  $$g_x = \frac{x}{\sqrt{x^2 + y^2}}, \qquad g_y = \frac{y}{\sqrt{x^2 + y^2}}.$$
  Do đó:
  $$dS = \sqrt{1 + g_x^2 + g_y^2}\,dA = \sqrt{1 + \frac{x^2 + y^2}{x^2 + y^2}}\,dA = \sqrt{2}\,dA.$$
  *(Ý nghĩa hình học: mặt nón nghiêng $45^\circ$ so với mặt phẳng $Oxy$, nên mỗi phần tử diện tích trên mặt nón bằng $\sqrt{2}$ lần diện tích hình chiếu của nó lên mặt phẳng $Oxy$.)*
- **Bước 2 — Đọc miền chiếu $D$ trên mặt $Oxy$.** Vì $1 \le z \le 3$ và $z = r$, miền $D$ là hình vành khăn $1 \le x^2 + y^2 \le 9$.
- **Bước 3 — Chuyển sang tọa độ cực và tính:**
  $$\iint_S z\,dS = \iint_D \sqrt{x^2 + y^2}\cdot\sqrt{2}\,dA = \sqrt{2}\int_0^{2\pi}\int_1^3 r \cdot r\,dr\,d\theta = 2\pi\sqrt{2}\left[\frac{r^3}{3}\right]_1^3 = \frac{52\pi\sqrt{2}}{3}.$$
  *(Kiểm tra nhanh diện tích khi đặt $f = 1$: $\iint_S 1\,dS = \sqrt{2}\cdot\pi(3^2 - 1^2) = 8\pi\sqrt{2}$, khớp công thức diện tích xung quanh nón cụt $\pi(R_1 + R_2)\ell = \pi(1+3)(2\sqrt{2}) = 8\pi\sqrt{2}$.)*

**Ví dụ 5 (Mặt trụ thẳng đứng — không viết được dạng $z = g(x, y)$).** Tính khối lượng vỏ trụ $S: x^2 + y^2 = 4$, $0 \le z \le 3$, với mật độ khối lượng mặt $\rho(x, y, z) = z + 1$.

- **Bước 1 — Tham số hóa mặt trụ.** Dùng góc $\theta$ và chiều cao $z$:
  $$r(\theta, z) = (2\cos\theta,\, 2\sin\theta,\, z), \qquad 0 \le \theta \le 2\pi, \quad 0 \le z \le 3.$$
- **Bước 2 — Tính yếu tố diện tích $dS$:**
  $$r_\theta = (-2\sin\theta,\, 2\cos\theta,\, 0), \qquad r_z = (0, 0, 1),$$
  $$r_\theta \times r_z = (2\cos\theta,\, 2\sin\theta,\, 0) \implies \|r_\theta \times r_z\| = 2.$$
  Vậy $dS = 2\,d\theta\,dz$ (trực quan: khi trải phẳng vỏ trụ ta thu được hình chữ nhật có chiều dài $2\pi R = 4\pi$ và chiều cao $3$).
- **Bước 3 — Tính tích phân khối lượng:**
  $$M = \iint_S (z + 1)\,dS = \int_0^{2\pi}\int_0^3 (z + 1)\cdot 2\,dz\,d\theta = 4\pi\left[\frac{z^2}{2} + z\right]_0^3 = 4\pi\left(\frac{9}{2} + 3\right) = 30\pi.$$

### Cạm bẫy thường gặp khi làm bài
- **Cố ép mặt trụ $x^2 + y^2 = R^2$ thành $z = g(x, y)$:** Không làm được vì mặt trụ đứng không biểu diễn được $z$ theo $(x, y)$. Hãy dùng tham số $(\theta, z)$ hoặc đổi sang $x = g(y, z)$ cho từng nửa.
- **Thay $dS = dA$:** Sai số lớn vì yếu tố diện tích mặt cong luôn lớn hơn hoặc bằng diện tích hình chiếu phẳng theo hệ số $\sqrt{1 + g_x^2 + g_y^2} \ge 1$ (bằng $1$ chỉ khi mặt nằm ngang).
- **Quên thay $z = g(x, y)$ vào hàm dưới dấu tích phân:** Khi chiếu về $D$ trên mặt phẳng $Oxy$, biểu thức bên trong $\iint_D$ chỉ được còn $x$ và $y$ — mọi chữ $z$ đều phải được thay bằng phương trình mặt $S$.

## 4. Ứng dụng: Mômen quán tính vỏ cầu và Nhiệt độ hành tinh

**Vật lý: Mômen quán tính của vỏ cầu rỗng.** Vỏ cầu mỏng đồng chất bán kính $R$, khối lượng $M$ (mật độ mặt $\sigma = \tfrac{M}{4\pi R^2}$): dùng kết quả đối xứng ở Ví dụ 1 (phóng theo $R$), $\iint_S (x^2+y^2)\,dS = \tfrac23 R^2\cdot 4\pi R^2$, nhân với $\sigma$ được:

$$I_z = \frac23 MR^2.$$

Vì $\tfrac23 > \tfrac25$, một quả bóng rỗng có mômen quán tính lớn hơn quả cầu đặc cùng khối lượng và bán kính — nên nó khó quay hơn và lăn chậm hơn quả cầu đặc.

**Khí hậu: Giải bài toán mở đầu.** Với $T = T_0 - T_1\cos^2\varphi = T_0 - T_1\tfrac{z^2}{R^2}$, nhờ Ví dụ 1, giá trị trung bình của $\tfrac{z^2}{R^2}$ trên mặt cầu là $\tfrac13$. Vậy nhiệt độ trung bình hành tinh là $T_0 - \tfrac13 T_1$ (gần nhiệt độ xích đạo hơn nhiệt độ cực, vì vùng xích đạo chiếm diện tích lớn hơn).

## 5. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\iint_S(x^2+y^2)\,dS$ trên mặt cầu đơn vị.
2. Tính $\iint_S z\,dS$ trên mặt bên hình trụ $x^2+y^2=1$, $0\le z\le 2$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\tfrac23\cdot 4\pi=\tfrac{8\pi}{3}$.
2. $dS=d\theta\,dz$: $2\pi\int_0^2 z\,dz=4\pi$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\iint_S z^2\,dS$ trên nửa mặt cầu $z\ge 0$ bán kính $R$.
4. Tính $\iint_S xyz\,dS$ trên mặt cầu đơn vị mà không cần viết cận tích phân.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\int_0^{2\pi}\int_0^{\pi/2} R^2\cos^2\varphi\,R^2\sin\varphi\,d\varphi\,d\theta=\tfrac{2\pi R^4}{3}$.
4. Bằng $0$: phép đối xứng $x\to -x$ giữ nguyên mặt cầu nhưng đổi dấu hàm $xyz$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. *(Định lý vỏ cầu Newton)* Tính $\iint_S\dfrac{dS}{\lVert X-P\rVert}$ với $S$ là mặt cầu đơn vị tâm $O$ và điểm $P=(0,0,d)$ nằm ngoài cầu ($d>1$). Giải thích ý nghĩa vật lý.
6. Chứng minh trọng tâm vỏ bán cầu nằm ở độ cao $\bar z = R/2$ chỉ bằng định lý đới cầu của Archimedes (bài 15_01), không cần tính tích phân $z$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\lVert X-P\rVert^2=1+d^2-2d\cos\varphi$. Đặt $w=\cos\varphi$: $2\pi\int_{-1}^1\tfrac{dw}{\sqrt{1+d^2-2dw}}=\tfrac{2\pi}{d}\big[(d+1)-(d-1)\big]=\tfrac{4\pi}{d}$. Thế năng hấp dẫn bên ngoài vỏ cầu giống như khi toàn bộ khối lượng $4\pi$ tập trung tại tâm $O$.
6. Theo Archimedes, diện tích đới cầu độ dày $dz$ là $2\pi R\,dz$ (đều theo $z \in [0, R]$), nên giá trị trung bình của $z$ đúng bằng trung điểm $R/2$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. So sánh ba quả có cùng khối lượng $M$ và bán kính $R$ lăn xuống dốc: *(a)* bánh xe trụ rỗng vành mỏng ($I = MR^2$); *(b)* vỏ cầu rỗng ($I = \tfrac23 MR^2$); *(c)* quả cầu đặc ($I = \tfrac25 MR^2$). Thứ tự về đích từ nhanh nhất đến chậm nhất là gì, và tại sao?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Nhanh nhất: quả cầu đặc ($\tfrac25$) $\to$ vỏ cầu ($\tfrac23$) $\to$ bánh xe vành mỏng ($1$). Càng tập trung khối lượng gần trục quay, mômen quán tính càng nhỏ, ít tốn năng lượng cho chuyển động quay nên lăn tịnh tiến nhanh hơn.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong bài tập 5, nếu điểm $P = (0, 0, d)$ nằm **bên trong** vỏ cầu ($0 < d < 1$), tích phân $\iint_S \frac{dS}{\lVert X - P\rVert}$ sẽ cho kết quả là bao nhiêu (chú ý $\sqrt{(1-d)^2} = 1 - d$)? Kết quả này cho thấy tính chất gì của trọng lực bên trong một vỏ cầu rỗng?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tính $\iint_S(x+y+z)\,dS$ với $S$ là phần mặt phẳng $x+y+z=1$ nằm trong góc phần tám thứ nhất.
10. Tính $\iint_S z\,dS$ với $S$ là phần mặt paraboloid $z=x^2+y^2$ nằm dưới mặt phẳng $z=1$.
11. Tính $\iint_S\dfrac{dS}{x^2+y^2+z^2}$ với $S$ là mặt xung quanh của hình trụ $x^2+y^2=R^2$, $-h\le z\le h$ ($R,h>0$).
12. Tìm trọng tâm của mặt nón đồng chất $z=\sqrt{x^2+y^2}$, $0\le z\le h$.
13. Tính mômen quán tính $I_z$ quanh trục $Oz$ của vỏ cầu đồng chất $x^2+y^2+z^2=R^2$ có khối lượng $M$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $\dfrac{\sqrt 3}{2}$.
10. $\dfrac{\pi(25\sqrt 5+1)}{60}$.
11. $4\pi\arctan\dfrac hR$.
12. $\bar x=\bar y=0, \bar z=\dfrac{2}{3}h$.
13. $\tfrac23 MR^2$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tích phân mặt loại một:** $\iint_S f\,dS=\iint_D f(r)\lVert r_u\times r_v\rVert\,du\,dv$, không phụ thuộc tham số hóa.
- **Đối xứng trên mặt cầu:** $\iint x^2=\iint y^2=\iint z^2=\tfrac13 R^2\cdot 4\pi R^2$.
- **Ứng dụng:** vỏ bán cầu có $\bar z=R/2$; vỏ cầu có mômen quán tính $I=\tfrac23 MR^2$.
</div>
