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

- xếp năm định lý lớn của giải tích vào cùng một khuôn "tích phân của đạo hàm trên miền bằng tích phân trên biên";
- đọc dạng chung $\int_{\partial\Omega}\omega=\int_\Omega d\omega$ ở mức giới thiệu;
- liên hệ $\operatorname{curl}\nabla=0$, $\operatorname{div}\operatorname{curl}=0$ với $d^2=0$;
- viết bốn phương trình Maxwell ở dạng tích phân và dạng vi phân.

</div>

## Vì sao cần bài này

Từ chương 4 tới đây ta đã gặp năm định lý trông rất khác nhau. Thật ra chúng là một: mỗi định lý nói rằng cộng "đạo hàm" bên trong một miền thì bằng cộng hàm trên biên của miền, vì các đóng góp bên trong triệt tiêu nhau. Nhìn thấy điều này giúp nhớ, giúp kiểm tra dấu, và mở đường sang hình học vi phân.

## Bảng tổng kết

| Định lý | Miền $\Omega$ | Biên $\partial\Omega$ | Công thức |
|---|---|---|---|
| Newton–Leibniz (bài 04_03) | đoạn $[a,b]$ | hai điểm $a$, $b$ | $\int_a^bf\'\,dx=f(b)-f(a)$ |
| Tích phân đường của gradient (bài 14_04) | đường cong $C$ | hai đầu $A$, $B$ | $\int_C\nabla f\cdot dr=f(B)-f(A)$ |
| Green (bài 14_05) | miền phẳng $D$ | đường cong kín | $\oint P\,dx+Q\,dy=\iint(Q_x-P_y)\,dA$ |
| Stokes (bài 15_04) | mặt $S$ | đường cong kín | $\oint F\cdot dr=\iint\operatorname{curl}F\cdot n\,dS$ |
| Gauss (bài 15_05) | khối $E$ | mặt kín | $\iint F\cdot n\,dS=\iiint\operatorname{div}F\,dV$ |

Trong mỗi dòng: bên trái là tích phân trên biên (có hướng), bên phải là tích phân của một "đạo hàm" ($f\'$, $\nabla$, curl, div) trên miền. Chứng minh của mọi định lý đều cùng một ý: chia miền thành ô nhỏ, áp dụng định lý cơ bản của giải tích trên mỗi ô, các mặt chung triệt tiêu.

## Dạng vi phân và công thức chung

Không đi vào chi tiết kỹ thuật, ta có thể mô tả ngôn ngữ thống nhất như sau.

- **Dạng 0** là hàm $f$. **Dạng 1** là biểu thức $P\,dx+Q\,dy+R\,dz$, thứ ta tích phân trên đường cong. **Dạng 2** là $A\,dy\wedge dz+B\,dz\wedge dx+C\,dx\wedge dy$, thứ ta tích phân trên mặt (tương ứng với thông lượng của $(A,B,C)$). **Dạng 3** là $g\,dx\wedge dy\wedge dz$, thứ ta tích phân trên khối.
- **Đạo hàm ngoài** $d$ biến dạng $k$ thành dạng $k+1$: $df=f_xdx+f_ydy+f_zdz$ (gradient); $d$ của một dạng 1 cho dạng 2 ứng với curl; $d$ của một dạng 2 cho dạng 3 ứng với div. Quy tắc tính: $dx\wedge dx=0$ và $dy\wedge dx=-dx\wedge dy$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Stokes tổng quát, phát biểu không chứng minh).** Với $\Omega$ là "đa tạp" có hướng, bị chặn, chiều $k$, với biên $\partial\Omega$ định hướng tương thích, và $\omega$ là dạng $k-1$ trơn:

$$\int_{\partial\Omega}\omega=\int_\Omega d\omega.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Green là trường hợp $k=2$).** $\omega=P\,dx+Q\,dy$. Khi đó $d\omega=dP\wedge dx+dQ\wedge dy=(P_y\,dy)\wedge dx+(Q_x\,dx)\wedge dy=(Q_x-P_y)\,dx\wedge dy$ (các số hạng $dx\wedge dx$, $dy\wedge dy$ bằng 0). Công thức chung cho đúng định lý Green.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 ($d^2=0$).** Với hàm $f$ hai biến: $d(df)=d(f_x\,dx+f_y\,dy)=(f_{xy}-f_{yx})\,dx\wedge dy=0$ theo Schwarz. Trong ba chiều, $d^2=0$ chính là hai đồng nhất thức $\operatorname{curl}\nabla f=0$ và $\operatorname{div}\operatorname{curl}F=0$ của bài 14_01. Đối ngẫu hình học: **biên của biên là rỗng** ($\partial\partial\Omega=\varnothing$), ví dụ biên của quả cầu là mặt cầu, và mặt cầu không có biên. Kết hợp với định lý 1: $\int_\Omega d(d\omega)=\int_{\partial\Omega}d\omega=\int_{\partial\partial\Omega}\omega=0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Một phép tính, hai cách).** Thông lượng của $\operatorname{curl}F$ ra khỏi mặt cầu: theo Gauss bằng $\iiint\operatorname{div}\operatorname{curl}F=0$; theo Stokes, mặt cầu không có biên nên bằng 0. Hai cách là hai mặt của $d^2=0$ và $\partial^2=\varnothing$.
</div>

## Ứng dụng: bốn phương trình Maxwell

| Định luật | Dạng tích phân | Dạng vi phân (qua Gauss hoặc Stokes) |
|---|---|---|
| Gauss cho điện | $\iint_SE\cdot n\,dS=Q/\varepsilon_0$ | $\operatorname{div}E=\rho/\varepsilon_0$ |
| Không có đơn cực từ | $\iint_SB\cdot n\,dS=0$ | $\operatorname{div}B=0$ |
| Faraday | $\oint_CE\cdot dr=-\tfrac{d}{dt}\iint_SB\cdot n\,dS$ | $\operatorname{curl}E=-\partial_tB$ |
| Ampère–Maxwell | $\oint_CB\cdot dr=\mu_0I+\mu_0\varepsilon_0\tfrac{d}{dt}\iint_SE\cdot n\,dS$ | $\operatorname{curl}B=\mu_0J+\mu_0\varepsilon_0\partial_tE$ |

Từ dạng vi phân, lấy curl của phương trình Faraday và dùng $\operatorname{curl}\operatorname{curl}=\nabla\operatorname{div}-\Delta$ (bài 14_01, bài tập 5) trong chân không, ta được phương trình sóng $\partial_t^2E=\tfrac1{\mu_0\varepsilon_0}\Delta E$ với tốc độ $1/\sqrt{\mu_0\varepsilon_0}\approx3\times10^8$ m/s: ánh sáng là sóng điện từ.

## Bài tập

**Cơ bản.**

1. Mỗi tích phân sau nên dùng định lý nào? (a) $\oint_C$ trên đường tròn trong mặt phẳng; (b) thông lượng ra khỏi mặt khối lập phương; (c) lưu thông dọc mép một chiếc ô.
2. Tính $d\omega$ với $\omega=x\,dy-y\,dx$, và suy ra công thức diện tích của bài 14_05.

<details markdown="1">
<summary>Đáp án</summary>

1. (a) Green; (b) Gauss; (c) Stokes (mép ô là biên của mặt ô).
2. $d\omega=dx\wedge dy-dy\wedge dx=2\,dx\wedge dy$, nên $\oint\omega=2\cdot$ diện tích.

</details>

**Trung bình.**

3. Với $\omega=P\,dx+Q\,dy+R\,dz$, tính $d\omega$ và nhận ra các hệ số là ba thành phần của $\operatorname{curl}F$.
4. Dùng Ampère tính từ trường bên trong một dây dẫn hình trụ bán kính $a$ mang dòng $I$ phân bố đều, ở khoảng cách $r<a$ tới trục.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $d\omega=(R_y-Q_z)\,dy\wedge dz+(P_z-R_x)\,dz\wedge dx+(Q_x-P_y)\,dx\wedge dy$.
4. Dòng qua đĩa bán kính $r$ là $I\,r^2/a^2$, nên $B\cdot2\pi r=\mu_0Ir^2/a^2$, $B=\dfrac{\mu_0Ir}{2\pi a^2}$.
{: start="3"}

</details>

**Nâng cao.**

5. Kiểm tra $\partial\partial=\varnothing$ cho tam giác có hướng $[A,B,C]$: biên là $[B,C]-[A,C]+[A,B]$; tính biên của biên với $\partial[P,Q]=Q-P$.
6. Lấy div của phương trình Ampère–Maxwell và dùng định luật Gauss để suy ra $\partial_t\rho+\operatorname{div}J=0$. Ý nghĩa vật lý?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $(C-B)-(C-A)+(B-A)=0$.
6. $\operatorname{div}\operatorname{curl}B=0$ cho $0=\mu_0\operatorname{div}J+\mu_0\varepsilon_0\partial_t\operatorname{div}E=\mu_0(\operatorname{div}J+\partial_t\rho)$: bảo toàn điện tích, cùng dạng phương trình liên tục ở bài 15_05. Số hạng của Maxwell là cần thiết để điều này đúng.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Cho $2$-dạng $\omega=x\,dy\wedge dz+y\,dz\wedge dx+z\,dx\wedge dy$. Tính $d\omega$ và giải thích vì sao $\iint_{\partial E}\omega=\iiint_E d\omega$ khôi phục công thức thể tích $V(E)=\tfrac13\iint_{\partial E}r\cdot n\,dS$.
8. Tính đạo hàm ngoài $d\omega$ của $1$-dạng $\omega=f\,dg$ với $f,g$ là các hàm trơn trên $\mathbb R^2$, từ đó suy ra dạng $\oint_{\partial D}f\,dg=\iint_D df\wedge dg$ của định lý Green.
9. Xác định định lý cổ điển tương ứng với $\int_{\partial M}\omega=\int_M d\omega$ khi: (a) $\omega$ là $0$-dạng trên $[a,b]$; (b) $\omega$ là $1$-dạng trên mặt cong có biên trong $\mathbb R^3$; (c) $\omega$ là $2$-dạng trên khối đặc trong $\mathbb R^3$.
10. Kiểm tra trực tiếp $d(d\omega)=0$ cho mọi $1$-dạng $\omega=P\,dx+Q\,dy+R\,dz$ khả vi cấp 2 trên $\mathbb R^3$, và nêu đồng nhất thức giải tích vectơ tương ứng.
11. Xét $1$-dạng $\omega=\dfrac{-y\,dx+x\,dy}{x^2+y^2}$ trên $\mathbb R^2\setminus\lbrace 0\rbrace$. Kiểm tra $d\omega=0$, nhưng $\oint_{x^2+y^2=1}\omega=2\pi\ne0$. Vì sao điều này không mâu thuẫn với định lý Stokes/Green?
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $d\omega=dx\wedge dy\wedge dz+dy\wedge dz\wedge dx+dz\wedge dx\wedge dy=3\,dx\wedge dy\wedge dz$. Vì $\omega$ ứng với thông lượng của $r=(x,y,z)$, $\iint_{\partial E}r\cdot n\,dS=3\iiint_E dV=3V(E)$.
8. $d(f\,dg)=df\wedge dg+f\,d(dg)=df\wedge dg$, vì $d^2g=0$. Áp dụng định lý Stokes tổng quát $\int_{\partial D}\omega=\int_D d\omega$ cho kết quả.
9. (a) Định lý cơ bản của giải tích; (b) Định lý Stokes; (c) Định lý Gauss (divergence).
10. $d\omega=(R_y-Q_z)\,dy\wedge dz+(P_z-R_x)\,dz\wedge dx+(Q_x-P_y)\,dx\wedge dy$. Lấy $d$ thêm lần nữa được $(R_{yx}-Q_{zx}+P_{zy}-R_{xy}+Q_{xz}-P_{yz})\,dx\wedge dy\wedge dz=0$ nhờ Schwarz. Đây chính là đồng nhất thức $\operatorname{div}(\operatorname{curl}F)=0$.
11. Tính trực tiếp cho $Q_x-P_y=0$, nên $d\omega=0$ trên $\mathbb R^2\setminus\lbrace 0\rbrace$. Không mâu thuẫn vì hình tròn đơn vị bao quanh gốc $(0,0)$, điểm kỳ dị không thuộc miền xác định của $\omega$, nên đĩa $x^2+y^2\le1$ không nằm trọn trong $\mathbb R^2\setminus\lbrace 0\rbrace$.
{: start="7"}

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
8. Dùng định lý Stokes tính $\oint_C y\,dx + z\,dy + x\,dz$ với $C$ là giao tuyến mặt phẳng $x + y + z = 1$ với các mặt toạ độ (hướng dương từ $(1,0,0)$).
9. Dùng định lý Stokes tính $\oint_C (z\,dx + x\,dy + y\,dz)$ quanh đường tròn $x^2 + y^2 = R^2$, $z = 1$.
10. Cho $\vec{F} = (x - y, y - z, z - x)$. Tính thông lượng qua mặt cầu bán kính $2$ tâm tại gốc toạ độ.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 15)</summary>

1. $\int_0^{2\pi}\int_0^2 \sqrt{1 + 4r^2}\,r\,dr\,d\theta = \dfrac{\pi}{6}(17\sqrt{17} - 1)$.
2. $I_x = I_y = I_z = \tfrac{1}{3}\iint_S R^2\,dS = \tfrac{4}{3}\pi R^4 \implies \iint_S (x^2+y^2)\,dS = \dfrac{8\pi R^4}{3}$.
3. $dS = \sqrt{3}\,dx\,dy \implies \sqrt{3}\int_0^1\int_0^{1-x}(1 - x - y)\,dy\,dx = \dfrac{\sqrt{3}}{6}$.
4. $\text{div}\,\vec{F} = 3 \implies 3 \cdot \tfrac{4}{3}\pi R^3 = 4\pi R^3$.
5. $\text{div}\,\vec{F} = 3(x^2+y^2+z^2) \implies 3\int_0^{2\pi}\int_0^\pi\int_0^1 \rho^4\sin\varphi\,d\rho\,d\varphi\,d\theta = \dfrac{12\pi}{5}$.
6. $\text{div}\,\vec{F} = 2 - 1 + 3 = 4$; thể tích $6 \implies 24$.
7. $\iint_{\partial V} \text{curl}\,\vec{F}\cdot d\vec{S} = \iiint_V \text{div}(\text{curl}\,\vec{F})\,dV = 0$.
8. $\text{curl}\,\vec{F} = (-1, -1, -1)$, $\vec{n} = \tfrac{1}{\sqrt{3}}(1, 1, 1)$, diện tích $\tfrac{\sqrt{3}}{2} \implies -\dfrac{3}{2}$.
9. $\text{curl}\,\vec{F} = (1, 1, 1)$, $\vec{n} = (0, 0, 1) \implies \pi R^2$.
10. $\text{div}\,\vec{F} = 1 + 1 + 1 = 3$; thể tích cầu $\tfrac{32\pi}{3} \implies 32\pi$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Năm định lý (Newton–Leibniz, gradient, Green, Stokes, Gauss) đều có dạng: tích phân đạo hàm trên miền bằng tích phân trên biên.
- Ngôn ngữ chung: $\int_{\partial\Omega}\omega=\int_\Omega d\omega$.
- $d^2=0$ ứng với $\operatorname{curl}\nabla=0$, $\operatorname{div}\operatorname{curl}=0$; biên của biên là rỗng.
- Phương trình Maxwell chuyển qua lại giữa dạng tích phân và dạng vi phân nhờ Gauss và Stokes.
</div>
