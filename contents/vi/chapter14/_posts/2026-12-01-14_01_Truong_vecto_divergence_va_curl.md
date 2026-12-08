---
layout: post
title: "Trường vectơ, divergence và curl"
chapter: '14'
order: 1
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Trường vectơ trong mặt phẳng và không gian, divergence là mật độ thông lượng, curl là mật độ lưu thông; chứng minh curl của gradient và div của curl bằng 0; trường hấp dẫn và dòng chất lỏng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- đọc hình ảnh một trường vectơ và vẽ vài mũi tên của nó;
- tính $\operatorname{div}F$ và $\operatorname{curl}F$;
- giải thích div là "nguồn" và curl là "xoáy" bằng thông lượng và lưu thông qua một ô nhỏ;
- chứng minh $\operatorname{curl}\nabla f=0$ và $\operatorname{div}\operatorname{curl}F=0$.

</div>

## Vì sao cần bài này

Gió, dòng nước, lực hấp dẫn, điện trường: mỗi điểm trong không gian gắn với một vectơ. Muốn biết chất lỏng đang phun ra hay hút vào ở một điểm, hay một bánh xe nhỏ đặt vào dòng chảy có quay không, ta cần hai phép toán: divergence và curl. Chúng là nền của các định lý Green, Stokes, Gauss (chương 15).

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **trường vectơ** trên miền $D\subset\mathbb R^3$ là hàm $F=(P,Q,R):D\to\mathbb R^3$. Với các đạo hàm riêng tồn tại,

$$\operatorname{div}F=\nabla\cdot F=P_x+Q_y+R_z,\qquad\operatorname{curl}F=\nabla\times F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y).$$

Trong mặt phẳng, $F=(P,Q)$ có $\operatorname{div}F=P_x+Q_y$ và **curl vô hướng** $Q_x-P_y$ (thành phần $z$ của curl).
</div>

{% include reel.html src="field-flow-div-curl.mp4" caption="Hạt trôi trong ba trường vectơ (xoáy, nguồn, trượt); bánh xe nhỏ đo curl, vòng chất lỏng đo div; thêm trường giếng (div âm), xoắn ốc (vừa xoáy vừa co) và yên ngựa (biến dạng mà div = curl = 0), cùng mẹo div = vết của M (video không lời, khoảng 3 phút 4 giây)." %}

{% include interactive-frame.html path="interactives/chapter14/vector-field.html" title="Trường vectơ, divergence và curl" description="Thả hạt để xem đường dòng; kéo vòng tròn nhỏ để đo div và curl." height="720px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $F=(x,y)$: mũi tên chỉ ra xa gốc, dài dần. $\operatorname{div}F=2$, curl $=0$: một nguồn đều, không xoáy.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $F=(-y,x)$: mũi tên vòng quanh gốc ngược chiều kim đồng hồ. $\operatorname{div}F=0$, curl $=1-(-1)=2$. Đây là vận tốc của vật rắn quay với tốc độ góc $\omega=1$, và curl bằng $2\omega$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $F=(xy,yz,zx)$: $\operatorname{div}F=y+z+x$ và $\operatorname{curl}F=(0-y,\ 0-z,\ 0-x)=(-y,-z,-x)$.
</div>

## Ý nghĩa: thông lượng và lưu thông qua một ô nhỏ

Xét hình vuông nhỏ cạnh $h$ tâm $(a,b)$ trong mặt phẳng. **Thông lượng ra** qua cạnh phải xấp xỉ $P(a+\tfrac h2,b)\,h$, qua cạnh trái là $-P(a-\tfrac h2,b)\,h$; cộng lại xấp xỉ $P_x\,h^2$. Hai cạnh trên dưới cho $Q_y\,h^2$. Vậy

$$\frac{\text{thông lượng ra}}{\text{diện tích}}\to P_x+Q_y=\operatorname{div}F\quad(h\to0).$$

Tương tự, **lưu thông** (tổng thành phần tiếp tuyến dọc biên, đi ngược chiều kim đồng hồ) là $\big[Q(a+\tfrac h2,b)-Q(a-\tfrac h2,b)\big]h-\big[P(a,b+\tfrac h2)-P(a,b-\tfrac h2)\big]h\approx(Q_x-P_y)h^2$. Div dương: nguồn; div âm: điểm hút; curl khác 0: xoáy. Bài 14_05 biến các xấp xỉ này thành đẳng thức (định lý Green).

**Minh hoạ: curl là lưu thông trên một ô nhỏ**

{% include reel.html src="curl-circulation-square.mp4" caption="Cho một chấm sáng đi một vòng quanh hình vuông nhỏ và cộng phần của F theo hướng đi trên từng cạnh; thu nhỏ ô thì tỉ số lưu thông / diện tích tiến tới $\operatorname{curl}F=\partial Q/\partial x-\partial P/\partial y$ (có lời thuyết minh, khoảng 3 phút 05 giây)." %}

## Hai đồng nhất thức

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f$ và các thành phần của $F$ có đạo hàm riêng cấp hai liên tục thì

$$\operatorname{curl}(\nabla f)=0,\qquad\operatorname{div}(\operatorname{curl}F)=0.$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $\nabla f=(f_x,f_y,f_z)$, thành phần đầu của curl là $f_{zy}-f_{yz}=0$ theo định lý Schwarz (bài 10_05); hai thành phần kia tương tự. Với $F=(P,Q,R)$:

$$\operatorname{div}\operatorname{curl}F=(R_y-Q_z)_x+(P_z-R_x)_y+(Q_x-P_y)_z=(R_{yx}-R_{xy})+(P_{zy}-P_{yz})+(Q_{xz}-Q_{zx})=0.$$

</div>

Hệ quả: một trường có curl khác 0 không thể là gradient của hàm nào. Đây là phép thử nhanh cho trường bảo toàn ở bài 14_04.

## Ứng dụng

**Vật lý: trường hấp dẫn.** Một khối lượng $M$ ở gốc tạo trường $F=-GM\,\dfrac{r}{\lVert r\rVert^3}$. Với $r=(x,y,z)$, $\rho=\lVert r\rVert$: $\partial_x(x/\rho^3)=1/\rho^3-3x^2/\rho^5$; cộng ba thành phần được $3/\rho^3-3\rho^2/\rho^5=0$. Vậy $\operatorname{div}F=0$ ở mọi nơi trừ gốc: không có "nguồn" nào ngoài khối lượng. Chương 15 cho thấy thông lượng qua mọi mặt kín bao gốc đều bằng $-4\pi GM$.

**Chất lỏng.** Chất lỏng không nén được có trường vận tốc $\operatorname{div}v=0$. Curl của vận tốc gọi là độ xoáy (vorticity); với vật rắn quay $v=\omega\times r$ thì $\operatorname{curl}v=2\omega$.

## Bài tập

**Cơ bản.**

1. Tính div và curl vô hướng của $F=(x^2y,\,xy^2)$.
2. Tính div và curl của $F=(yz,xz,xy)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\operatorname{div}F=2xy+2xy=4xy$; curl $=y^2-x^2$.
2. $\operatorname{div}F=0$, $\operatorname{curl}F=(x-x,\,y-y,\,z-z)=0$; thật ra $F=\nabla(xyz)$.

</details>

**Trung bình.**

3. Chứng minh $\operatorname{div}(fF)=f\operatorname{div}F+\nabla f\cdot F$.
4. Tìm $a$ để $F=(ax+y,\,x-3y)$ có divergence bằng 0. Khi đó trường có xoáy không?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Quy tắc tích cho từng số hạng: $(fP)_x=f_xP+fP_x$, rồi cộng.
4. $a-3=0$, $a=3$. Curl $=1-1=0$: không xoáy.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh thành phần $x$ của $\operatorname{curl}(\operatorname{curl}F)$ bằng $\partial_x(\operatorname{div}F)-\Delta P$, với $\Delta P=P_{xx}+P_{yy}+P_{zz}$.
6. Với $\omega=(0,0,\omega)$ và $v=\omega\times r$, chứng minh $\operatorname{curl}v=2\omega$ và $\operatorname{div}v=0$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Thành phần $x$ là $(Q_x-P_y)_y-(P_z-R_x)_z=Q_{xy}+R_{xz}-P_{yy}-P_{zz}$; cộng và trừ $P_{xx}$.
6. $v=(-\omega y,\omega x,0)$; curl $=(0,0,\omega+\omega)$, div $=0$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tính $\operatorname{div}F$ và $\operatorname{curl}F$ của trường $F=(e^x\sin y,\ e^x\cos y,\ z^2)$.
8. Với trường xuyên tâm $F=\dfrac{r}{\lVert r\rVert^3}$ trên $\mathbb R^3\setminus\lbrace 0\rbrace$ ($r=(x,y,z)$), chứng minh $\operatorname{div}F=0$ và $\operatorname{curl}F=0$.
9. Chứng minh hằng đẳng thức $\operatorname{curl}(fF)=f\operatorname{curl}F+\nabla f\times F$ với hàm vô hướng $f$ và trường $F$ khả vi liên tục.
10. Tìm điều kiện của các hằng số $a,b,c$ để trường $F=(ax+2y+z,\ 2x+by-z,\ x-y+cz)$ vừa không xoáy ($\operatorname{curl}F=0$) vừa không nguồn ($\operatorname{div}F=0$).
11. Cho vectơ hằng $a=(a_1,a_2,a_3)$ và $r=(x,y,z)$. Tính $\operatorname{div}(r\times a)$ và $\operatorname{curl}(r\times a)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $\operatorname{div}F=e^x\sin y-e^x\sin y+2z=2z$; $\operatorname{curl}F=(0-0,\ 0-0,\ e^x\cos y-e^x\cos y)=(0,0,0)$.
8. Đặt $\rho=\lVert r\rVert$. Vì $\partial_x(x\rho^{-3})=\rho^{-3}-3x^2\rho^{-5}$, cộng ba thành phần cho $\operatorname{div}F=3\rho^{-3}-3(x^2+y^2+z^2)\rho^{-5}=0$. Theo đối xứng, $\partial_y(z\rho^{-3})=-3yz\rho^{-5}=\partial_z(y\rho^{-3})$, nên $\operatorname{curl}F=0$.
9. Tính thành phần $x$: $\partial_y(fR)-\partial_z(fQ)=f(R_y-Q_z)+(f_y R-f_z Q)$, chính là thành phần $x$ của $f\operatorname{curl}F+\nabla f\times F$. Tương tự cho $y,z$.
10. Ma trận Jacobian của $F$ đối xứng sẵn nên $\operatorname{curl}F=0$ với mọi $a,b,c$; điều kiện $\operatorname{div}F=0$ là $a+b+c=0$.
11. $r\times a=(ya_3-za_2,\ za_1-xa_3,\ xa_2-ya_1)$, nên $\operatorname{div}(r\times a)=0$ và $\operatorname{curl}(r\times a)=(-2a_1,-2a_2,-2a_3)=-2a$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{div}F=P_x+Q_y+R_z$ là thông lượng ra trên một đơn vị diện tích (thể tích): nguồn hay điểm hút.
- $\operatorname{curl}F=\nabla\times F$ là lưu thông trên một đơn vị diện tích: độ xoáy.
- $\operatorname{curl}\nabla f=0$, $\operatorname{div}\operatorname{curl}F=0$ (định lý Schwarz).
- Trường hấp dẫn có div bằng 0 ngoài khối lượng; vật rắn quay có curl bằng $2\omega$.
</div>
