---
layout: post
title: "Trường vector, divergence và curl"
chapter: '14'
order: 1
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Trường vector trong mặt phẳng và không gian, divergence là mật độ thông lượng, curl là mật độ lưu thông; chứng minh curl của gradient và div của curl bằng 0; trường hấp dẫn và dòng chất lỏng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- đọc hiểu hình ảnh trực quan của trường vector (nguồn, giếng, xoáy, trượt);
- giải thích $\operatorname{div} F$ là **mật độ thông lượng** (nguồn/hút) và $\operatorname{curl} F$ là **mật độ lưu thông** (độ xoáy);
- tính thành thạo $\operatorname{div} F$, $\operatorname{curl} F$ và chứng minh $\operatorname{curl}(\nabla f)=0$, $\operatorname{div}(\operatorname{curl} F)=0$;
- liên hệ với trường hấp dẫn và dòng chảy chất lỏng không nén được.

</div>

## 1. Bài toán mở đầu: Làm sao đo "độ phun" và "độ xoáy" của một dòng chảy?

Xét một dòng nước chảy trên mặt hồ hoặc trường vận tốc gió trong không khí: tại mỗi điểm $(x, y, z)$, ta gắn một vector vận tốc $F(x, y, z)$. Ánh xạ đó xác định một **trường vector**.

Xét một vòng kín rất nhỏ hoặc một chong chóng nhỏ đặt tại điểm $P$:
1. Lượng nước **phun ra** nhiều hơn **chảy vào** vòng nhỏ đó (như có một cái vòi ngầm bên dưới) hay ngược lại?
2. Chiếc chong chóng có bị dòng chảy làm **quay tròn** quanh trục của nó không, dù dòng chảy trông có vẻ đi thẳng?

**Câu hỏi:** Hai phép đo vật lý địa phương này ("nguồn" và "xoáy") tương ứng với hai phép toán vi phân nào trên các thành phần $(P, Q, R)$ của trường vector $F$?

## 2. Trực giác và Khám phá: Thông lượng và Lưu thông trên một ô nhỏ

![Trường nguồn (div > 0) và trường xoáy (curl > 0)]({{ site.baseurl }}/img/chapter14/14_01_vector_field_div_curl.svg)
*Trường $\mathbf{F} = (x, y)$ tỏa ra như nguồn ($\operatorname{div}\mathbf{F} = 2, \operatorname{curl} = 0$, trái); trường $\mathbf{F} = (-y, x)$ xoay tròn ($\operatorname{div} = 0, \operatorname{curl}\mathbf{F} = 2$, phải).*

Xét một ô vuông nhỏ cạnh $h$ tâm $(a, b)$ trong mặt phẳng với trường $F=(P, Q)$:
- **Thông lượng ra (Flux out):** lượng chất lỏng chảy ra qua cạnh phải xấp xỉ $P(a+\tfrac h2, b)\,h$, qua cạnh trái là $-P(a-\tfrac h2, b)\,h$; cộng lại xấp xỉ $P_x\,h^2$. Tương tự, hai cạnh trên dưới cho $Q_y\,h^2$. Do đó:
  $$\frac{\text{thông lượng ra}}{\text{diện tích ô}} \to P_x + Q_y = \operatorname{div} F \qquad (h \to 0).$$
  Div dương: điểm **nguồn** (phun ra); div âm: điểm **hút/giếng**.
- **Lưu thông (Circulation):** tổng thành phần tiếp tuyến dọc biên đi ngược chiều kim đồng hồ (đo xem chong chóng quay mạnh cỡ nào) là $\big[Q(a+\tfrac h2, b)-Q(a-\tfrac h2, b)\big]h - \big[P(a, b+\tfrac h2)-P(a, b-\tfrac h2)\big]h \approx (Q_x - P_y)h^2$. Chia cho diện tích $h^2$ cho **curl vô hướng** $Q_x - P_y$.

{% include reel.html src="field-flow-div-curl.mp4" caption="Hạt trôi trong ba trường vectơ (xoáy, nguồn, trượt); bánh xe nhỏ đo curl, vòng chất lỏng đo div; thêm trường giếng (div âm), xoắn ốc (vừa xoáy vừa co) và yên ngựa (biến dạng mà div = curl = 0), cùng mẹo div = vết của M (video không lời, khoảng 3 phút 4 giây)." %}

{% include interactive-frame.html path="interactives/chapter14/vector-field.html" title="Trường vectơ, divergence và curl" description="Thả hạt để xem đường dòng; kéo vòng tròn nhỏ để đo div và curl." height="720px" %}

{% include reel.html src="curl-circulation-square.mp4" caption="Cho một chấm sáng đi một vòng quanh hình vuông nhỏ và cộng phần của F theo hướng đi trên từng cạnh; thu nhỏ ô thì tỷ số lưu thông / diện tích tiến tới $\operatorname{curl}F=\partial Q/\partial x-\partial P/\partial y$ (có lời thuyết minh, khoảng 3 phút 05 giây)." %}

{% include reel.html src="calc-1401-div-curl-jacobian.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Đọc vị trường vectơ qua ma trận đạo hàm M (2×2): div F = tr(M), curl F = Q_x − P_y, phân tích trực quan trường nguồn, xoáy, yên ngựa, xoắn ốc và tách đối xứng / phản đối xứng (khoảng 3 phút 4 giây)." %}

## 3. Định nghĩa chính thức và Tính toán

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **trường vector** trên miền $D\subset\mathbb R^3$ là ánh xạ $F=(P,Q,R):D\to\mathbb R^3$. Khi các đạo hàm riêng tồn tại:

$$\operatorname{div}F=\nabla\cdot F=P_x+Q_y+R_z,\qquad\operatorname{curl}F=\nabla\times F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y).$$

Trong mặt phẳng, $F=(P,Q)$ có $\operatorname{div}F=P_x+Q_y$ và **curl vô hướng** $Q_x-P_y$ (thành phần $z$ của curl).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Trường nguồn tỏa đều).** $F=(x,y)$: mũi tên chỉ thẳng ra xa gốc. $\operatorname{div}F=1+1=2 > 0$, $\text{curl}=0$: nguồn đều, không xoáy.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Vật rắn quay).** $F=(-y,x)$: mũi tên quay ngược chiều kim đồng hồ quanh gốc. $\operatorname{div}F=0$, $\text{curl}=1-(-1)=2$. Đây là vận tốc của đĩa quay với tốc độ góc $\omega=1$, và curl đúng bằng $2\omega$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $F=(xy,yz,zx)$: $\operatorname{div}F=y+z+x$ và $\operatorname{curl}F=(0-y,\ 0-z,\ 0-x)=(-y,-z,-x)$.
</div>

## 4. Hai đồng nhất thức cơ bản và Chứng minh

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f$ và các thành phần của $F$ có đạo hàm riêng cấp hai liên tục thì

$$\operatorname{curl}(\nabla f)=0,\qquad\operatorname{div}(\operatorname{curl}F)=0.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $\nabla f=(f_x,f_y,f_z)$, thành phần đầu của curl là $f_{zy}-f_{yz}=0$ nhờ định lý Schwarz (bài 10_05); hai thành phần còn lại tương tự. Với $F=(P,Q,R)$:

$$\operatorname{div}\operatorname{curl}F=(R_y-Q_z)_x+(P_z-R_x)_y+(Q_x-P_y)_z=(R_{yx}-R_{xy})+(P_{zy}-P_{yz})+(Q_{xz}-Q_{zx})=0.$$
</div>

**Hệ quả thực hành:** Một trường có $\operatorname{curl} F \ne 0$ **không thể** là gradient của bất kỳ hàm thế $f$ nào. Đây là điều kiện cần nhanh nhất để kiểm tra trường bảo toàn ở bài 14_04.

## 5. Ứng dụng

**Vật lý: Trường hấp dẫn.** Một khối lượng $M$ đặt tại gốc tạo ra trường lực $F=-GM\,\dfrac{r}{\lVert r\rVert^3}$ với $r=(x,y,z), \rho=\lVert r\rVert$. Tính trực tiếp: $\partial_x(x/\rho^3)=1/\rho^3-3x^2/\rho^5$; cộng cả ba thành phần cho $3/\rho^3-3\rho^2/\rho^5=0$. Vậy $\operatorname{div}F=0$ mọi nơi ngoài gốc: không gian trống không tự sinh ra "nguồn" hấp dẫn nào; mọi thông lượng đều xuất phát từ khối lượng $M$ tại gốc (Chương 15 chứng minh thông lượng qua mọi mặt kín bao gốc đều bằng $-4\pi GM$).

**Cơ học chất lỏng.** Chất lỏng không nén được có vận tốc thỏa $\operatorname{div} v=0$. Curl của trường vận tốc gọi là **độ xoáy (vorticity)**; với khối vật rắn quay $v=\omega\times r$, ta luôn có $\operatorname{curl} v=2\omega$.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính div và curl vô hướng của $F=(x^2y,\,xy^2)$.
2. Tính div và curl của $F=(yz,xz,xy)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\operatorname{div}F=4xy$; curl $=y^2-x^2$.
2. $\operatorname{div}F=0$, $\operatorname{curl}F=(0,0,0)$ (thực ra $F=\nabla(xyz)$).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh $\operatorname{div}(fF)=f\operatorname{div}F+\nabla f\cdot F$.
4. Tìm $a$ để $F=(ax+y,\,x-3y)$ có divergence bằng $0$. Khi đó trường có xoáy không?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Quy tắc tích cho từng thành phần: $(fP)_x=f_xP+fP_x$, rồi cộng lại.
4. $a-3=0 \implies a=3$. Curl $=1-1=0$: vừa không nguồn vừa không xoáy.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh thành phần $x$ của $\operatorname{curl}(\operatorname{curl}F)$ bằng $\partial_x(\operatorname{div}F)-\Delta P$, với $\Delta P=P_{xx}+P_{yy}+P_{zz}$.
6. Với vector góc $\omega=(0,0,\omega)$ và $v=\omega\times r$, chứng minh $\operatorname{curl}v=2\omega$ và $\operatorname{div}v=0$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Thành phần $x$ là $(Q_x-P_y)_y-(P_z-R_x)_z=Q_{xy}+R_{xz}-P_{yy}-P_{zz}$; thêm và bớt $P_{xx}$.
6. $v=(-\omega y,\omega x,0)$; curl $=(0,0,2\omega)$, div $=0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Xét trường trượt ngang $F(x, y) = (y, 0)$ (dòng sông chảy càng xa bờ càng nhanh, các đường dòng đều là đường thẳng nằm ngang). Liệu một chiếc chong chóng đặt trong dòng sông này có quay không (tính $\operatorname{curl} F$), và vì sao?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. $\operatorname{curl} F = Q_x - P_y = 0 - 1 = -1 \ne 0$. Dù đường dòng là đường thẳng, mặt trên của chong chóng bị đẩy mạnh hơn mặt dưới nên chong chóng vẫn quay theo chiều kim đồng hồ. Ngược lại, ở trường xoáy $\big(\frac{-y}{x^2+y^2}, \frac{x}{x^2+y^2}\big)$ ngoài gốc, đường dòng tròn nhưng $\operatorname{curl} = 0$: chong chóng trôi vòng quanh gốc mà không tự xoay quanh trục mình.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Kiểm tra xem phương trình Maxwell $\nabla \cdot \mathbf{B} = 0$ (không có đơn cực từ) liên hệ gì với đồng nhất thức $\operatorname{div}(\operatorname{curl}\mathbf{A}) = 0$ trong Định lý 1: tại sao từ trường $\mathbf{B}$ luôn viết được dưới dạng $\mathbf{B} = \operatorname{curl}\mathbf{A}$ (thế vector từ)?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tính $\operatorname{div}F$ và $\operatorname{curl}F$ của trường $F=(e^x\sin y,\ e^x\cos y,\ z^2)$.
10. Với trường xuyên tâm $F=\dfrac{r}{\lVert r\rVert^3}$ trên $\mathbb R^3\setminus\lbrace 0\rbrace$ ($r=(x,y,z)$), chứng minh $\operatorname{div}F=0$ và $\operatorname{curl}F=0$.
11. Chứng minh hằng đẳng thức $\operatorname{curl}(fF)=f\operatorname{curl}F+\nabla f\times F$ với hàm vô hướng $f$ và trường $F$ khả vi liên tục.
12. Tìm điều kiện của các hằng số $a,b,c$ để trường $F=(ax+2y+z,\ 2x+by-z,\ x-y+cz)$ vừa không xoáy ($\operatorname{curl}F=0$) vừa không nguồn ($\operatorname{div}F=0$).
13. Cho vector hằng $a=(a_1,a_2,a_3)$ và $r=(x,y,z)$. Tính $\operatorname{div}(r\times a)$ và $\operatorname{curl}(r\times a)$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $\operatorname{div}F=2z$; $\operatorname{curl}F=(0,0,0)$.
10. Tính trực tiếp từng đạo hàm riêng theo $\rho=\lVert r\rVert$.
11. Khai triển thành phần $x$: $\partial_y(fR)-\partial_z(fQ)=f(R_y-Q_z)+(f_y R-f_z Q)$.
12. $a+b+c=0$.
13. $\operatorname{div}(r\times a)=0$, $\operatorname{curl}(r\times a)=-2a$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **$\operatorname{div} F = P_x+Q_y+R_z$:** mật độ thông lượng ra tại một điểm (nguồn hay hút).
- **$\operatorname{curl} F = \nabla \times F$:** mật độ lưu thông tại một điểm (độ xoáy).
- **Hai đồng nhất thức:** $\operatorname{curl}(\nabla f)=0$ và $\operatorname{div}(\operatorname{curl}F)=0$.
</div>
