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

- tính $\iint_Sf\,dS$ bằng một tham số hoá của mặt;
- dùng tính đối xứng để rút gọn tích phân trên mặt cầu;
- tính khối lượng, trọng tâm, mômen quán tính của vỏ mỏng.

</div>

## Vì sao cần bài này

Tích phân đường loại một (bài 14_02) cộng một đại lượng dọc sợi dây. Tích phân mặt loại một làm điều tương tự trên một tấm vỏ mỏng: khối lượng của vỏ trứng có độ dày thay đổi, điện tích trên mặt vật dẫn, nhiệt độ trung bình trên bề mặt Trái Đất.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Cho mặt trơn $S$ tham số hoá bởi $r:D\to\mathbb R^3$ và $f$ liên tục trên $S$:

$$\iint_Sf\,dS=\iint_Df(r(u,v))\,\lVert r_u\times r_v\rVert\,du\,dv.$$

</div>

Với $f=1$ ta được diện tích (bài 15_01). Như với tích phân loại một trên đường cong, giá trị không phụ thuộc tham số hoá: đổi tham số $(u,v)=\Phi(s,t)$ thì $r_s\times r_t=(r_u\times r_v)\det J_\Phi$, và công thức đổi biến (bài 13_03) hấp thụ $\lvert\det J_\Phi\rvert$.

Hai trường hợp hay dùng: mặt cầu, $dS=R^2\sin\varphi\,d\varphi\,d\theta$; đồ thị $z=g(x,y)$, $dS=\sqrt{1+g_x^2+g_y^2}\,dA$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đối xứng).** $\iint_Sz^2\,dS$ trên mặt cầu đơn vị. Do đối xứng, $\iint x^2=\iint y^2=\iint z^2$, và tổng là $\iint1\,dS=4\pi$ (vì $x^2+y^2+z^2=1$ trên $S$). Vậy $\iint_Sz^2\,dS=\tfrac{4\pi}3$, không cần tích phân.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $\iint_Sz\,dS$ trên nửa mặt cầu $z\ge0$ bán kính $R$:

$$\int_0^{2\pi}\int_0^{\pi/2}R\cos\varphi\cdot R^2\sin\varphi\,d\varphi\,d\theta=2\pi R^3\cdot\frac12=\pi R^3.$$

Chia cho diện tích $2\pi R^2$: trọng tâm của vỏ bán cầu ở độ cao $\bar z=R/2$, đúng giữa (hệ quả của định lý Archimedes, bài 15_01). So với bán cầu đặc, $\bar z=\tfrac38R$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đồ thị).** $\iint_Sy\,dS$ với $S$: $z=x+y^2$, $0\le x\le1$, $0\le y\le2$. $dS=\sqrt{1+1+4y^2}\,dA$:

$$\int_0^1\int_0^2y\sqrt{2+4y^2}\,dy\,dx=\Big[\frac{(2+4y^2)^{3/2}}{12}\Big]_0^2=\frac{18^{3/2}-2^{3/2}}{12}=\frac{13\sqrt2}3\approx6.13.$$

</div>

## Ứng dụng

**Mômen quán tính của vỏ cầu.** Vỏ cầu mỏng đồng chất bán kính $R$, khối lượng $M$: theo ví dụ 1 (phóng to theo $R$), $\iint(x^2+y^2)\,dS=\tfrac23\iint(x^2+y^2+z^2)\,dS=\tfrac23R^2\cdot4\pi R^2$. Nhân với mật độ $\tfrac M{4\pi R^2}$: $I_z=\tfrac23MR^2$, khớp bài 13_05 (bài tập 6). Quả bóng rỗng khó quay hơn quả cầu đặc cùng khối lượng ($\tfrac25MR^2$).

**Nhiệt độ trung bình.** Trung bình của $f$ trên $S$ là $\tfrac1{A(S)}\iint_Sf\,dS$. Một mô hình đơn giản cho nhiệt độ bề mặt hành tinh là $T=T_0-T_1\cos^2\varphi$ với $T_1>0$ ($T_0$ ở xích đạo $\varphi=\pi/2$, lạnh hơn $T_1$ ở hai cực); theo ví dụ 1, trung bình là $T_0-\tfrac13T_1$, gần nhiệt độ xích đạo hơn nhiệt độ cực. Chú ý: trung bình theo diện tích, không theo vĩ độ; vùng gần xích đạo chiếm nhiều diện tích hơn.

## Bài tập

**Cơ bản.**

1. $\iint_S(x^2+y^2)\,dS$ trên mặt cầu đơn vị.
2. $\iint_Sz\,dS$ trên mặt trụ $x^2+y^2=1$, $0\le z\le2$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\tfrac23\cdot4\pi=\tfrac{8\pi}3$.
2. $dS=d\theta\,dz$: $2\pi\int_0^2z\,dz=4\pi$.

</details>

**Trung bình.**

3. $\iint_Sz^2\,dS$ trên nửa mặt cầu $z\ge0$ bán kính $R$.
4. $\iint_Sxyz\,dS$ trên mặt cầu đơn vị. Giải thích không cần tính.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\int_0^{2\pi}\int_0^{\pi/2}R^2\cos^2\varphi\,R^2\sin\varphi\,d\varphi\,d\theta=\tfrac{2\pi R^4}3$.
4. Bằng 0: đổi $x\to-x$ giữ nguyên mặt cầu nhưng đổi dấu hàm.
{: start="3"}

</details>

**Nâng cao.**

5. Tính $\iint_S\dfrac{dS}{\lVert X-P\rVert}$ với $S$ là mặt cầu đơn vị và $P=(0,0,d)$, $d>1$. (Đây là thế năng hấp dẫn của vỏ cầu tại một điểm ngoài.)
6. Chứng minh trọng tâm của vỏ bán cầu ở $R/2$ bằng định lý đới cầu (bài 15_01), không cần tích phân $z$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\lVert X-P\rVert^2=1+d^2-2d\cos\varphi$. Đặt $w=\cos\varphi$: $2\pi\int_{-1}^1\tfrac{dw}{\sqrt{1+d^2-2dw}}=\tfrac{2\pi}{d}\big[(d+1)-(d-1)\big]=\tfrac{4\pi}d$: như thể toàn bộ khối lượng $4\pi$ tập trung ở tâm (Newton).
6. Diện tích phân bố đều theo $z$ trên $[0,R]$ (mỗi lát dày $dz$ có diện tích $2\pi R\,dz$), nên trung bình của $z$ là $R/2$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tính $\iint_S(x+y+z)\,dS$ với $S$ là phần mặt phẳng $x+y+z=1$ nằm trong góc phần tám thứ nhất.
8. Tính $\iint_S z\,dS$ với $S$ là phần mặt paraboloid $z=x^2+y^2$ nằm dưới mặt phẳng $z=1$.
9. Tính $\iint_S\dfrac{dS}{x^2+y^2+z^2}$ với $S$ là mặt xung quanh của hình trụ $x^2+y^2=R^2$, $-h\le z\le h$ ($R,h>0$).
10. Tìm trọng tâm của mặt nón đồng chất $z=\sqrt{x^2+y^2}$, $0\le z\le h$.
11. Tính mômen quán tính $I_z$ quanh trục $Oz$ của vỏ cầu đồng chất $x^2+y^2+z^2=R^2$ có khối lượng $M$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Trên $S$, $x+y+z=1$ và $dS=\sqrt3\,dx\,dy$: $\sqrt3\cdot\tfrac12=\dfrac{\sqrt3}{2}$.
8. $dS=\sqrt{1+4r^2}\,r\,dr\,d\theta$: $2\pi\int_0^1 r^3\sqrt{1+4r^2}\,dr=\dfrac{\pi(25\sqrt5+1)}{60}$ (đặt $u=1+4r^2$).
9. $dS=R\,d\theta\,dz$: $2\pi\int_{-h}^h\dfrac{R}{R^2+z^2}\,dz=4\pi\arctan\dfrac hR$.
10. Theo đối xứng $\bar x=\bar y=0$. Vì $dS=\sqrt2\,r\,dr\,d\theta$ và $z=r$: $\bar z=\dfrac{\int_0^h r^2\,dr}{\int_0^h r\,dr}=\dfrac23 h$.
11. Mật độ $\sigma=\tfrac{M}{4\pi R^2}$: $I_z=\sigma\int_0^{2\pi}\int_0^\pi (R\sin\varphi)^2 R^2\sin\varphi\,d\varphi\,d\theta=\tfrac23 MR^2$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\iint_Sf\,dS=\iint_Df(r)\lVert r_u\times r_v\rVert\,du\,dv$, không phụ thuộc tham số hoá.
- Mặt cầu: $dS=R^2\sin\varphi\,d\varphi\,d\theta$; đồ thị: $dS=\sqrt{1+g_x^2+g_y^2}\,dA$.
- Đối xứng giúp tính nhanh: $\iint x^2=\iint y^2=\iint z^2$ trên mặt cầu.
- Vỏ bán cầu có $\bar z=R/2$; vỏ cầu có $I=\tfrac23MR^2$.
</div>
