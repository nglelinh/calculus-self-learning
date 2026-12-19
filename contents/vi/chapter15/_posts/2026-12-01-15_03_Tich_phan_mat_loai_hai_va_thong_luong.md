---
layout: post
title: "Tích phân mặt loại hai và thông lượng"
chapter: '15'
order: 3
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "Mặt có hướng, thông lượng của trường vector qua mặt, công thức cho đồ thị và mặt cầu; dải Möbius không định hướng được; thông lượng điện trường của điện tích điểm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích khái niệm **mặt định hướng được** và vì sao dải Möbius không định hướng được;
- hiểu trực giác vật lý của **thông lượng** $\iint_S F\cdot n\,dS$ là lưu lượng chảy qua mặt;
- tính thông lượng qua mặt tham số, đồ thị $z=g(x,y)$ và mặt cầu;
- tính thông lượng điện trường của điện tích điểm qua mặt cầu.

</div>

## 1. Bài toán mở đầu: Lượng mưa rơi vào mái vòm hay lưu lượng nước qua lưới

Đặt một tấm lưới cong vào một dòng nước chảy với vận tốc $F(x, y, z)$. Mỗi giây có bao nhiêu mét khối nước chảy xuyên qua tấm lưới đó?

- Nếu dòng nước chảy **song song** với tấm lưới, lượng nước xuyên qua bằng $0$.
- Chỉ thành phần vận tốc **vuông góc** với mặt lưới ($F\cdot n$) mới thực sự đưa nước xuyên qua lưới, và ta phải thống nhất chiều nào là "chảy ra" (dương) và chiều nào là "chảy vào" (âm).

**Câu hỏi:** Đại lượng này gọi là **thông lượng (flux)**. Làm thế nào tính thông lượng qua một mặt cong tổng quát, và có những bề mặt nào mà ta không thể xác định được "mặt trong – mặt ngoài" để tính thông lượng?

## 2. Trực giác hình học: Mặt định hướng được và Dải Möbius

![Thông lượng trường vector xuyên qua mặt định hướng]({{ site.baseurl }}/img/chapter15/15_03_surface_flux.svg)
*Thông lượng $\iint_S \mathbf{F}\cdot\mathbf{n}\,dS$ đo lượng dòng chảy $\mathbf{F}$ xuyên qua mặt $S$ theo chiều pháp tuyến đơn vị $\mathbf{n}$.*

Muốn nói dòng chảy đi "xuyên qua" mặt $S$ theo chiều nào, trên toàn mặt $S$ ta phải chọn được một trường vector pháp tuyến đơn vị $n$ biến thiên liên tục (gọi là chọn **hướng** cho mặt). Với mặt kín bao quanh một khối (như mặt cầu), quy ước chuẩn là **pháp tuyến hướng ra ngoài**.

Xét **dải Möbius** (tạo thành bằng cách xoắn một băng chữ nhật nửa vòng $180^\circ$ rồi dán hai đầu lại): đặt một vector pháp tuyến vuông góc với mặt dải tại điểm xuất phát và dịch chuyển liên tục dọc theo một vòng quanh dải. Khi quay về vị trí ban đầu, vector pháp tuyến chỉ **ngược chiều** với chính nó. Dải Möbius chỉ có một phía duy nhất — nó **không định hướng được**, nên không thể định nghĩa thông lượng qua dải Möbius.

<div class="textbook-definition" markdown="1">
**Định nghĩa (Mặt có hướng & Thông lượng).** Mặt $S$ **định hướng được** nếu tồn tại trường pháp tuyến đơn vị $n$ biến thiên liên tục trên toàn $S$.

**Thông lượng** của trường vector liên tục $F$ qua mặt có hướng $S$ là

$$\iint_S F\cdot dS = \iint_S F\cdot n\,dS.$$

Nếu $r:D\to\mathbb R^3$ tham số hóa $S$ sao cho $r_u\times r_v$ cùng chiều với $n$, thì $n\,dS=(r_u\times r_v)\,du\,dv$, và:

$$\iint_S F\cdot dS = \iint_D F(r(u,v))\cdot(r_u\times r_v)\,du\,dv.$$
</div>

Đổi hướng pháp tuyến $n \to -n$ thì thông lượng đổi dấu. Riêng với **đồ thị $z=g(x,y)$ định hướng lên trên** ($r_x\times r_y=(-g_x,-g_y,1)$):

$$\iint_S F\cdot dS = \iint_D \big(-P g_x - Q g_y + R\big)\,dA.$$

{% include interactive-frame.html path="interactives/chapter15/surface-flux.html" title="Thông lượng qua mặt" description="Các ô tô màu theo dấu F · n; tổng của chúng là thông lượng." height="720px" %}

### Video ngắn: Tích phân mặt loại hai và thông lượng

{% include reel.html src="calc-1503-surface-flux.mp4" caption="Trực quan hóa thông lượng qua mặt định hướng, dải Möbius không định hướng được, định lý chiếu bóng mái vòm, định luật Gauss cho điện tích điểm và truyền nhiệt Fourier." %}

{% include reel.html src="calc-1503-flux-mobius-gauss.mp4" caption="Chuyên sâu: Định hướng mặt và thông lượng trường vectơ, phép khử căn bậc hai trong r_u × r_v, nghịch lý dải Möbius một phía và định luật Gauss q/ε₀ (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Tính toán Thông lượng qua các mặt điển hình

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mặt cầu).** Tính thông lượng của $F=(x,y,z)$ ra khỏi mặt cầu bán kính $R$ (hướng ra ngoài). Trên mặt cầu, $n=r/R$, nên $F\cdot n = \frac{r\cdot r}{R} = R$ không đổi. Vậy thông lượng là $R\cdot 4\pi R^2 = 4\pi R^3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Mưa rơi trên mái vòm).** Mưa rơi thẳng đứng đều với $F=(0,0,-1)$. Tính lượng mưa đi vào qua nửa mặt cầu trên bán kính $R$ ($n$ hướng vào trong xuống dưới). Trên mặt cầu, $n = -r/R \implies F\cdot n = \cos\varphi$:

$$\int_0^{2\pi}\int_0^{\pi/2}\cos\varphi\cdot R^2\sin\varphi\,d\varphi\,d\theta = \pi R^2.$$

Lượng mưa đi qua mái vòm **bằng đúng lượng mưa đi qua hình chiếu phẳng** (đĩa tròn đáy) của nó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đồ thị).** Tính thông lượng của $F=(y,x,z)$ qua mặt paraboloid $z=1-x^2-y^2$ ($z\ge 0$), hướng lên trên. Với $g_x=-2x, g_y=-2y$:

$$\iint_D\big(2xy+2xy+1-x^2-y^2\big)\,dA = 0 + \int_0^{2\pi}\int_0^1 (1-r^2)\,r\,dr\,d\theta = \frac{\pi}{2}$$

(số hạng $4xy$ triệt tiêu trên hình tròn do đối xứng).
</div>

## 4. Ứng dụng: Điện trường điểm và Dòng nhiệt

**Điện học: Điện tích điểm.** Một điện tích $q$ đặt tại gốc tạo ra điện trường $E=\dfrac{q}{4\pi\varepsilon_0}\dfrac{r}{\lVert r\rVert^3}$. Trên mặt cầu bán kính $R$ tâm $O$, $E\cdot n = \dfrac{q}{4\pi\varepsilon_0 R^2}$, nên thông lượng điện trường thoát ra ngoài là:

$$\iint_{S_R} E\cdot n\,dS = \frac{q}{4\pi\varepsilon_0 R^2}\cdot 4\pi R^2 = \frac{q}{\varepsilon_0}.$$

Kết quả $q/\varepsilon_0$ **không phụ thuộc vào bán kính $R$**: tổng thông lượng đi ra được bảo toàn. Bài 15_05 sẽ chứng minh điều này đúng cho *mọi* mặt kín hình dáng bất kỳ bao quanh điện tích (Định luật Gauss).

**Truyền nhiệt:** Theo định luật Fourier, mật độ dòng nhiệt là $q=-k\nabla T$. Thông lượng $\iint_S q\cdot n\,dS$ qua thành nồi chính là công suất nhiệt (tính bằng Watt) đang thất thoát ra môi trường.

## 5. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính thông lượng của $F=(0,0,z)$ ra khỏi mặt cầu đơn vị.
2. Tính thông lượng của $F=(x,y,0)$ ra khỏi mặt bên hình trụ $x^2+y^2=1$, $0\le z\le 2$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $F\cdot n=z^2 \implies \iint z^2\,dS=\tfrac{4\pi}{3}$ (bài 15_02).
2. $F\cdot n=x^2+y^2=1$: bằng diện tích mặt bên $4\pi$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính thông lượng của $F=(1,1,1)$ qua tam giác $x+y+z=1$, $x,y,z\ge 0$, hướng lên trên.
4. Tính thông lượng của trường hằng $F=(0,0,1)$ ra khỏi mặt cầu đơn vị (cả mặt kín). Giải thích kết quả không cần tính tích phân.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $g=1-x-y$: $-P(-1)-Q(-1)+R=3$, nhân diện tích hình chiếu $\tfrac12$ được $\tfrac32$.
4. Nửa trên cho $+\pi$, nửa dưới cho $-\pi$: tổng $0$. Trường đều đi vào mặt cầu bao nhiêu thì đi ra bấy nhiêu.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh thông lượng của trường xuyên tâm $F=\dfrac{r}{\lVert r\rVert^3}$ qua một mảnh mặt cầu tâm gốc đúng bằng **góc khối** (diện tích của mảnh khi chiếu xuyên tâm lên mặt cầu đơn vị).
6. Viết tham số hóa dải Möbius $r(u,v)=\big((1+\tfrac v2\cos\tfrac u2)\cos u,\,(1+\tfrac v2\cos\tfrac u2)\sin u,\,\tfrac v2\sin\tfrac u2\big)$ và kiểm tra rằng tại đường giữa $v=0$, vector pháp tuyến $r_u\times r_v$ ở $u=0$ và $u=2\pi$ ngược chiều nhau.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Trên mặt cầu bán kính $R$, $F\cdot n=1/R^2$ và $dS=R^2\,d\Omega \implies \iint F\cdot n\,dS=\iint d\Omega$.
6. Tại $v=0$: $r_u=(-\sin u,\cos u,0)$, $r_v=\tfrac12(\cos\tfrac u2\cos u,\cos\tfrac u2\sin u,\sin\tfrac u2)$. Ở $u=0$: $r_v=(\tfrac12,0,0)$; ở $u=2\pi$: $r_v=(-\tfrac12,0,0)$ trong khi $r_u=(0,1,0)$ giữ nguyên, nên $r_u\times r_v$ đổi dấu.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. So sánh giữa $\iint_S f\,dS$ (tích phân mặt loại một) và $\iint_S F\cdot n\,dS$ (tích phân mặt loại hai): nếu ta lật ngược pháp tuyến $n \to -n$, tích phân nào giữ nguyên và tích phân nào đổi dấu? Tại sao?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Tích phân loại một không phụ thuộc hướng pháp tuyến (đo khối lượng/diện tích, luôn giữ nguyên); tích phân loại hai đổi dấu vì hướng "chảy ra" biến thành "chảy vào".
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong Ví dụ 2, tại sao thông lượng mưa rơi thẳng đứng $F = (0, 0, -1)$ qua mái vòm bán cầu lại bằng đúng $\pi R^2$ (diện tích đáy tròn), và điều đó còn đúng không nếu thay mái vòm bán cầu bằng một mái nhà hình chóp hay paraboloid bất kỳ có cùng đáy hình tròn $x^2+y^2 \le R^2$?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tính thông lượng của $F=(x,y,z^2)$ hướng lên trên qua phần mặt paraboloid $z=x^2+y^2$ nằm dưới $z=1$.
10. Tính thông lượng của $F=(y,-x,z)$ hướng ra ngoài qua mặt xung quanh của hình trụ $x^2+y^2=R^2$, $0\le z\le h$.
11. Tính thông lượng của $F=(x^2,y^2,z^2)$ hướng lên trên qua phần mặt phẳng $x+y+z=1$ trong góc phần tám thứ nhất.
12. Tính thông lượng của $F=(x,y,0)$ hướng lên trên qua nửa mặt cầu $x^2+y^2+z^2=R^2$, $z\ge 0$.
13. Cho $S$ là phần mặt phẳng $ax+by+cz=d$ ($c>0$) nằm phía trên miền phẳng $D$ có diện tích $A$, định hướng lên trên. Chứng minh thông lượng của trường hằng $F=(F_1,F_2,F_3)$ qua $S$ bằng $\dfrac{aF_1+bF_2+cF_3}{c}A$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $-\dfrac{2\pi}{3}$.
10. $0$ ($F\cdot n=0$).
11. $\dfrac{1}{4}$.
12. $\dfrac{4\pi R^3}{3}$.
13. $n\,dS=\big(\tfrac ac,\tfrac bc,1\big)\,dA \implies \iint_D\tfrac{aF_1+bF_2+cF_3}{c}\,dA$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Mặt có hướng:** chọn trường pháp tuyến đơn vị $n$ liên tục; dải Möbius không định hướng được.
- **Thông lượng:** $\iint_S F\cdot n\,dS=\iint_D F(r)\cdot(r_u\times r_v)\,du\,dv$; đổi hướng thì đổi dấu.
- **Đồ thị hướng lên:** $\iint_D(-Pg_x-Qg_y+R)\,dA$.
- **Điện tích điểm:** thông lượng qua mặt cầu là $q/\varepsilon_0$, độc lập với bán kính $R$.
</div>
