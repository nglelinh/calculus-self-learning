---
layout: post
title: "Tổng kết: một công thức cho mọi định lý"
chapter: '15'
order: 6
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "So sánh Newton–Leibniz, định lý cơ bản cho tích phân đường, Green, Stokes và Gauss; dạng chung ∫ trên biên của ω bằng ∫ của dω; d² = 0 và biên của biên là rỗng; bốn phương trình Maxwell."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- thống nhất $5$ định lý lớn của giải tích vào một nguyên lý duy nhất: *tích phân đạo hàm trên miền bằng tích phân trên biên*;
- đọc và áp dụng ở mức nhập môn công thức Stokes tổng quát $\int_{\partial\Omega}\omega=\int_\Omega d\omega$;
- hiểu sự tương ứng đối ngẫu giữa $d^2=0$ ($\operatorname{curl}\nabla=0$, $\operatorname{div}\operatorname{curl}=0$) và $\partial\partial\Omega = \varnothing$ (*biên của biên là rỗng*);
- viết bốn phương trình Maxwell ở cả dạng tích phân lẫn dạng vi phân.

</div>

## 1. Bài toán mở đầu: Năm định lý trông khác nhau nhưng thực chất là một

Từ Chương 4 đến Chương 15, ta đã gặp năm định lý lớn: Newton–Leibniz, Định lý cơ bản cho tích phân đường, Green, Stokes và Gauss. Bề ngoài chúng có ký hiệu khác nhau hoàn toàn ($\int, \oint, \iint, \iiint$; $f', \nabla, \operatorname{curl}, \operatorname{div}$).

**Câu hỏi:** Tại sao cả năm định lý đều có chung một cơ chế chứng minh (*chia nhỏ miền, các phần chung bên trong triệt tiêu nhau, chỉ còn lại biên*)? Liệu có một ngôn ngữ toán học duy nhất viết gọn cả năm định lý thành **một phương trình dài chưa tới một dòng**?

## 2. Bảng đối chiếu: Năm định lý dưới cùng một mái nhà

![Sơ đồ hợp nhất năm định lý lớn dưới công thức Stokes tổng quát]({{ site.baseurl }}/img/chapter15/15_06_unified_stokes_diagram.svg)
*Năm định lý lớn từ Newton–Leibniz, tích phân đường, Green, Stokes đến Gauss đều quy về một công thức duy nhất $\int_{\partial\Omega}\omega = \int_\Omega d\omega$.*

| Định lý | Miền $\Omega$ | Biên $\partial\Omega$ | Công thức |
|---|---|---|---|
| Newton–Leibniz (bài 04_03) | đoạn $[a,b]$ | hai điểm $a$, $b$ | $\int_a^b f'\,dx=f(b)-f(a)$ |
| Tích phân đường của gradient (bài 14_04) | đường cong $C$ | hai đầu $A$, $B$ | $\int_C\nabla f\cdot dr=f(B)-f(A)$ |
| Green (bài 14_05) | miền phẳng $D$ | đường cong kín | $\oint P\,dx+Q\,dy=\iint(Q_x-P_y)\,dA$ |
| Stokes (bài 15_04) | mặt $S$ | đường cong kín | $\oint F\cdot dr=\iint\operatorname{curl}F\cdot n\,dS$ |
| Gauss (bài 15_05) | khối $E$ | mặt kín | $\iint F\cdot n\,dS=\iiint\operatorname{div}F\,dV$ |

Trong mọi hàng: **bên trái** là tích phân trên *biên có hướng* $\partial\Omega$, **bên phải** là tích phân của một *"đạo hàm"* ($f'$, $\nabla$, $\operatorname{curl}$, $\operatorname{div}$) trên toàn *miền* $\Omega$.

### Video ngắn: Tổng kết: một công thức cho mọi định lý

{% include reel.html src="calc-1506-unified-stokes-summary.mp4" caption="Tổng hợp năm định lý lớn của giải tích dưới công thức Stokes tổng quát ∫_{∂Ω} ω = ∫_Ω dω, ngôn ngữ dạng vi phân, đạo hàm ngoài d và tính chất đối ngẫu ∂² = ∅, d² = 0." %}

{% include reel.html src="calc-1506-stokes-forms-maxwell.mp4" caption="Chuyên sâu: Đại hợp nhất giải tích dưới một công thức ∫_{∂Ω} ω = ∫_Ω dω — thống nhất Newton–Leibniz, tích phân đường, Green, Stokes, Gauss, đẳng thức d² = 0 và 4 phương trình Maxwell (video có lời, khoảng 3 phút 3 giây)." %}

{% include reel.html src="vector-calculus-blueprint.mp4" caption="Toàn cảnh Giải tích Vectơ theo phong cách Bản vẽ Kỹ thuật (Blueprint): kết nối Gradient ∇f và trường bảo toàn, Divergence ∇·F và Định lý Gauss, Curl ∇×F và Định lý Stokes, hợp nhất Green–Stokes–Gauss thành một công thức duy nhất ∫_Ω dω = ∫_{∂Ω} ω." %}

## 3. Ngôn ngữ thống nhất: Dạng vi phân và Định lý Stokes tổng quát

Để gom cả $5$ hàng vào một công thức, Élie Cartan đưa ra ngôn ngữ **dạng vi phân (differential forms)** và **đạo hàm ngoài $d$**:
- **Dạng $0$:** hàm số $f$ (tích phân trên $0$-chiều là đánh giá tại các điểm biên).
- **Dạng $1$:** $\omega = P\,dx+Q\,dy+R\,dz$ (thứ ta tích phân dọc đường cong).
- **Dạng $2$:** $\omega = A\,dy\wedge dz+B\,dz\wedge dx+C\,dx\wedge dy$ (thứ ta tích phân trên mặt).
- **Dạng $3$:** $\omega = g\,dx\wedge dy\wedge dz$ (thứ ta tích phân trên khối).

**Đạo hàm ngoài $d$** nâng bậc dạng lên $1$ đơn vị, với quy tắc phản đối xứng $dx\wedge dx=0$ và $dy\wedge dx=-dx\wedge dy$:
- $d(\text{dạng }0) \longleftrightarrow \nabla f$ (gradient).
- $d(\text{dạng }1) \longleftrightarrow \operatorname{curl} F$.
- $d(\text{dạng }2) \longleftrightarrow \operatorname{div} F$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Stokes tổng quát – phát biểu không chứng minh).** Với $\Omega$ là miền ("đa tạp") có hướng, bị chặn, chiều $k$, có biên $\partial\Omega$ định hướng tương thích, và $\omega$ là $(k-1)$-dạng trơn:

$$\int_{\partial\Omega}\omega = \int_\Omega d\omega.$$
</div>

## 4. Khám phá vẻ đẹp của $d^2 = 0$ và $\partial\partial\Omega = \varnothing$

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Green là trường hợp $k=2$).** Với $\omega=P\,dx+Q\,dy$:

$$d\omega=dP\wedge dx+dQ\wedge dy=(P_y\,dy)\wedge dx+(Q_x\,dx)\wedge dy=(Q_x-P_y)\,dx\wedge dy,$$

khôi phục ngay định lý Green.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($d^2=0$ và Biên của biên là rỗng).** Lấy $d$ hai lần liên tiếp trên hàm $f$:

$$d(df)=d(f_x\,dx+f_y\,dy)=(f_{xy}-f_{yx})\,dx\wedge dy=0$$

nhờ định lý Schwarz. Trong $3\text{D}$, đẳng thức $d^2 = 0$ chính là hai đồng nhất thức $\operatorname{curl}(\nabla f)=0$ và $\operatorname{div}(\operatorname{curl}F)=0$ ở bài 14_01.

Về mặt hình học, đối ngẫu của $d^2=0$ là **biên của biên là rỗng ($\partial\partial\Omega=\varnothing$)**: chẳng hạn biên của quả cầu đặc là mặt cầu, và mặt cầu là mặt kín không có biên. Áp dụng Định lý 1 hai lần cho thấy sự thống nhất:

$$\int_\Omega d(d\omega) = \int_{\partial\Omega} d\omega = \int_{\partial\partial\Omega} \omega = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Một phép tính, hai cách nhìn).** Thông lượng của $\operatorname{curl}F$ ra khỏi mặt cầu: theo Gauss bằng $\iiint \operatorname{div}(\operatorname{curl}F)\,dV=0$ ($d^2=0$); theo Stokes bằng tích phân trên biên của mặt cầu, mà biên rỗng nên bằng $0$ ($\partial^2=\varnothing$).
</div>

## 5. Ứng dụng đỉnh cao: Bốn phương trình Maxwell và Ánh sáng

| Định luật | Dạng tích phân | Dạng vi phân (qua Gauss hoặc Stokes) |
|---|---|---|
| Gauss cho điện | $\iint_S E\cdot n\,dS=Q/\varepsilon_0$ | $\operatorname{div}E=\rho/\varepsilon_0$ |
| Không có đơn cực từ | $\iint_S B\cdot n\,dS=0$ | $\operatorname{div}B=0$ |
| Faraday | $\oint_C E\cdot dr=-\tfrac{d}{dt}\iint_S B\cdot n\,dS$ | $\operatorname{curl}E=-\partial_t B$ |
| Ampère–Maxwell | $\oint_C B\cdot dr=\mu_0 I+\mu_0\varepsilon_0\tfrac{d}{dt}\iint_S E\cdot n\,dS$ | $\operatorname{curl}B=\mu_0 J+\mu_0\varepsilon_0\partial_t E$ |

Từ dạng vi phân trong chân không ($\rho=0, J=0$), lấy curl phương trình Faraday và dùng đồng nhất thức $\operatorname{curl}(\operatorname{curl}E)=\nabla(\operatorname{div}E)-\Delta E$ (bài 14_01) thu được phương trình sóng:

$$\partial_t^2 E = \frac{1}{\mu_0\varepsilon_0}\Delta E,$$

với tốc độ truyền sóng $c = \dfrac{1}{\sqrt{\mu_0\varepsilon_0}} \approx 3\times 10^8\text{ m/s}$ — chứng minh **ánh sáng là sóng điện từ**.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Mỗi tích phân sau nên dùng định lý nào? *(a)* $\oint_C$ trên đường tròn trong mặt phẳng; *(b)* thông lượng ra khỏi mặt khối lập phương; *(c)* lưu thông dọc mép một chiếc ô.
2. Tính $d\omega$ với $\omega=x\,dy-y\,dx$, và suy ra công thức diện tích của bài 14_05.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. *(a)* Green; *(b)* Gauss; *(c)* Stokes (mép ô là biên của mặt ô).
2. $d\omega=dx\wedge dy-dy\wedge dx=2\,dx\wedge dy \implies \oint\omega = 2\cdot\text{diện tích}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Với $\omega=P\,dx+Q\,dy+R\,dz$, tính $d\omega$ và nhận ra các hệ số là ba thành phần của $\operatorname{curl}F$.
4. Dùng định luật Ampère tính từ trường bên trong một dây dẫn hình trụ bán kính $a$ mang dòng $I$ phân bố đều, tại khoảng cách $r<a$ tới trục.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $d\omega=(R_y-Q_z)\,dy\wedge dz+(P_z-R_x)\,dz\wedge dx+(Q_x-P_y)\,dx\wedge dy$.
4. Dòng qua đĩa bán kính $r$ là $I\,r^2/a^2 \implies B\cdot 2\pi r=\mu_0 I r^2/a^2 \implies B=\dfrac{\mu_0 I r}{2\pi a^2}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Kiểm chứng $\partial\partial=\varnothing$ cho tam giác có hướng $[A,B,C]$: biên là $\partial[A,B,C] = [B,C]-[A,C]+[A,B]$; hãy tính biên của biên với quy tắc $\partial[P,Q]=Q-P$.
6. Lấy $\operatorname{div}$ hai vế phương trình Ampère–Maxwell và dùng định luật Gauss để suy ra $\partial_t\rho+\operatorname{div}J=0$. Ý nghĩa vật lý của phương trình này là gì?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\partial(\partial[A,B,C]) = (C-B)-(C-A)+(B-A)=0$.
6. $\operatorname{div}(\operatorname{curl}B)=0 \implies 0=\mu_0\operatorname{div}J+\mu_0\varepsilon_0\partial_t\operatorname{div}E=\mu_0(\operatorname{div}J+\partial_t\rho)$: **định luật bảo toàn điện tích** (cùng dạng phương trình liên tục ở bài 15_05). Số hạng dòng dịch của Maxwell $\mu_0\varepsilon_0\partial_t E$ là bắt buộc để phương trình này đúng khi điện tích biến thiên.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Trong bài tập 11 Demidovich bên dưới, ta có $1$-dạng $\omega = \frac{-y\,dx + x\,dy}{x^2+y^2}$ trên $\mathbb{R}^2\setminus\lbrace 0\rbrace$ thỏa mãn $d\omega = 0$ (dạng đóng), nhưng $\oint_{x^2+y^2=1} \omega = 2\pi \ne 0$. Tại sao kết quả này cho thấy tôpô (số lỗ hổng của miền) quyết định trực tiếp đến việc một dạng đóng $d\omega = 0$ có viết được thành $df$ hay không?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Nếu $\omega = df$ với một hàm trơn $f$ thì $\oint_C \omega = 0$ trên mọi vòng kín. Việc $\oint \omega = 2\pi \ne 0$ chứng tỏ tồn tại một "lỗ" ở gốc $(0,0)$ khiến đường tròn đơn vị không là biên của bất kỳ mặt nào nằm trọn trong miền xác định (nên không áp dụng được $\int_{\partial\Omega}\omega = \int_\Omega d\omega$).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy nhìn lại toàn bộ hành trình từ Chương 0 đến Chương 15: từ khái niệm xấp xỉ tuyến tính ($f(a+h)\approx f(a)+f'(a)h$, mặt phẳng tiếp xúc, ma trận Jacobi) đến tư tưởng chia nhỏ – cộng lại (tổng Riemann, tích phân bội, tích phân đường/mặt) và kết thúc ở $\int_{\partial\Omega}\omega = \int_\Omega d\omega$. Theo bạn, liên kết quan trọng nhất nối *phép tính vi phân* và *phép tính tích phân* qua mọi số chiều là gì?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Cho $2$-dạng $\omega=x\,dy\wedge dz+y\,dz\wedge dx+z\,dx\wedge dy$. Tính $d\omega$ và giải thích vì sao $\iint_{\partial E}\omega=\iiint_E d\omega$ khôi phục công thức thể tích $V(E)=\tfrac13\iint_{\partial E}r\cdot n\,dS$.
10. Tính đạo hàm ngoài $d\omega$ của $1$-dạng $\omega=f\,dg$ với $f,g$ là các hàm trơn trên $\mathbb R^2$, từ đó suy ra dạng $\oint_{\partial D}f\,dg=\iint_D df\wedge dg$ của định lý Green.
11. Xác định định lý cổ điển tương ứng với $\int_{\partial M}\omega=\int_M d\omega$ khi: *(a)* $\omega$ là $0$-dạng trên $[a,b]$; *(b)* $\omega$ là $1$-dạng trên mặt cong có biên trong $\mathbb R^3$; *(c)* $\omega$ là $2$-dạng trên khối đặc trong $\mathbb R^3$.
12. Kiểm tra trực tiếp $d(d\omega)=0$ cho mọi $1$-dạng $\omega=P\,dx+Q\,dy+R\,dz$ khả vi cấp $2$ trên $\mathbb R^3$, và nêu đồng nhất thức giải tích vector tương ứng.
13. Xét $1$-dạng $\omega=\dfrac{-y\,dx+x\,dy}{x^2+y^2}$ trên $\mathbb R^2\setminus\lbrace 0\rbrace$. Kiểm tra $d\omega=0$, nhưng $\oint_{x^2+y^2=1}\omega=2\pi\ne 0$. Vì sao điều này không mâu thuẫn với định lý Stokes/Green?
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $d\omega=3\,dx\wedge dy\wedge dz \implies \iint_{\partial E}r\cdot n\,dS=3V(E)$.
10. $d(f\,dg)=df\wedge dg+f\,d(dg)=df\wedge dg$.
11. *(a)* Định lý cơ bản của giải tích; *(b)* Định lý Stokes; *(c)* Định lý Gauss.
12. Đạo hàm ngoài $d(d\omega)$ cho $(R_{yx}-Q_{zx}+P_{zy}-R_{xy}+Q_{xz}-P_{yz})\,dx\wedge dy\wedge dz=0$, tương ứng $\operatorname{div}(\operatorname{curl}F)=0$.
13. Đĩa $x^2+y^2\le 1$ chứa điểm kỳ dị $(0,0)$, không nằm trọn trong miền xác định $\mathbb R^2\setminus\lbrace 0\rbrace$.
{: start="9"}

</details>

## Bài tập tổng hợp Demidovich (Chương 15)

Tuyển chọn $10$ bài tập Tích phân mặt, Định lý Stokes và Định lý Gauss–Ostrogradsky từ Demidovich (Chương 7, §6–§7):

1. Tính diện tích phần mặt paraboloid $z = x^2 + y^2$ nằm dưới mặt phẳng $z = 4$.
2. Tính tích phân mặt loại I: $\iint_S (x^2 + y^2)\,dS$ với $S$ là mặt cầu $x^2 + y^2 + z^2 = R^2$.
3. Tính $\iint_S z\,dS$ với $S$ là phần mặt phẳng $x + y + z = 1$ ở góc phần tám thứ nhất.
4. Tính thông lượng của $\vec{F} = (x, y, z)$ qua mặt cầu $x^2 + y^2 + z^2 = R^2$ hướng ra ngoài.
5. Dùng định lý Gauss–Ostrogradsky tính thông lượng của $\vec{F} = (x^3, y^3, z^3)$ qua mặt cầu đơn vị $x^2 + y^2 + z^2 = 1$.
6. Dùng định lý Gauss tính thông lượng của $\vec{F} = (2x, -y, 3z)$ qua mặt biên khối hộp $[0, 1] \times [0, 2] \times [0, 3]$.
7. Kiểm chứng $\text{div}(\text{curl}\,\vec{F}) = 0$ bằng định lý Gauss đối với thông lượng qua mặt kín.
8. Dùng định lý Stokes tính $\oint_C y\,dx + z\,dy + x\,dz$ với $C$ là giao tuyến mặt phẳng $x + y + z = 1$ với các mặt tọa độ (hướng dương từ $(1,0,0)$).
9. Dùng định lý Stokes tính $\oint_C (z\,dx + x\,dy + y\,dz)$ quanh đường tròn $x^2 + y^2 = R^2$, $z = 1$.
10. Cho $\vec{F} = (x - y, y - z, z - x)$. Tính thông lượng qua mặt cầu bán kính $2$ tâm tại gốc tọa độ.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 15)</summary>

1. $\dfrac{\pi}{6}(17\sqrt{17} - 1)$.
2. $\dfrac{8\pi R^4}{3}$.
3. $\dfrac{\sqrt{3}}{6}$.
4. $4\pi R^3$.
5. $\dfrac{12\pi}{5}$.
6. $24$.
7. $\iint_{\partial V} \text{curl}\,\vec{F}\cdot d\vec{S} = \iiint_V \text{div}(\text{curl}\,\vec{F})\,dV = 0$.
8. $-\dfrac{3}{2}$.
9. $\pi R^2$.
10. $32\pi$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Năm định lý lớn** (Newton–Leibniz, Tích phân đường bảo toàn, Green, Stokes, Gauss) đều là một: tích phân đạo hàm trên miền bằng tích phân trên biên.
- **Công thức tổng quát:** $\int_{\partial\Omega}\omega = \int_\Omega d\omega$.
- **Đối ngẫu sâu sắc:** $d^2=0$ ($\operatorname{curl}\nabla=0$, $\operatorname{div}\operatorname{curl}=0$) ứng với $\partial\partial\Omega=\varnothing$ (biên của biên là rỗng).
- **Phương trình Maxwell:** chuyển đổi qua lại giữa dạng tích phân và vi phân nhờ Gauss và Stokes.
</div>
