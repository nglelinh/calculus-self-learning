---
layout: post
title: "Đổi biến và Jacobian"
chapter: '13'
order: 3
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Công thức đổi biến trong tích phân kép, trị tuyệt đối Jacobian là hệ số co giãn diện tích; toạ độ cực dA = r dr dθ, đổi biến tuyến tính; thể tích hình cầu và diện tích elip."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích ý nghĩa hình học của $\lvert J\rvert$ là hệ số co giãn diện tích khi đổi hệ tọa độ;
- phát biểu và vận dụng công thức đổi biến $\iint_D f(x,y)\,dx\,dy = \iint_S f(T(u,v))\,\lvert J\rvert\,du\,dv$;
- tính nhanh tích phân trên hình tròn, vành khăn bằng tọa độ cực $dA = r\,dr\,d\theta$;
- thiết kế phép đổi biến tuyến tính để biến hình bình hành xiên thành hình chữ nhật.

</div>

## 1. Bài toán mở đầu: Tại sao $dx\,dy$ không thể thay trực tiếp bằng $dr\,d\theta$?

Khi tính tích phân trên đĩa tròn $x^2 + y^2 \le 4$ trong hệ Descartes, cận của $y$ là $\pm\sqrt{4 - x^2}$ rất cồng kềnh. Nhưng nếu chuyển sang tọa độ cực $x = r\cos\theta, y = r\sin\theta$, miền tròn trở thành một **hình chữ nhật** trong mặt phẳng $(r, \theta)$: $0 \le r \le 2$, $0 \le \theta \le 2\pi$.

Ở tích phân một biến, đổi biến $x = g(u)$ bắt buộc phải nhân thêm $dx = g'(u)\,du$ vì đoạn $[u, u+du]$ bị giãn dài thành $g'(u)\,du$. Ở hai biến, một ô lưới cực $[r, r+dr]\times[\theta, \theta+d\theta]$ gần tâm $r \approx 0$ có diện tích rất nhỏ, còn ở xa tâm cung tròn có độ dài $r\,d\theta$.

**Câu hỏi:** Phép đổi biến tổng quát $T(u, v) = (x, y)$ làm biến dạng diện tích của một ô vuông nhỏ $du\,dv$ theo hệ số chính xác nào, và vì sao trong tích phân kép ta luôn lấy **giá trị tuyệt đối** của hệ số đó?

## 2. Trực giác hình học: Ô lưới cong và Hình bình hành Jacobi

![Phần tử diện tích cực dA = r dr dtheta]({{ site.baseurl }}/img/chapter13/13_03_jacobian_area_scaling.svg)
*Khi đổi sang tọa độ cực, hình chữ nhật nhỏ $(dr, d\theta)$ biến thành mảnh quạt cong có diện tích $dA = r\,dr\,d\theta$ (hệ số Jacobian là $r$).*

Lấy một ô chữ nhật nhỏ $du \times dv$ tại $(u, v)$. Nhờ xấp xỉ tuyến tính (bài 11_01), ánh xạ $T(u, v)$ biến hai cạnh $du$ và $dv$ thành hai vector $T_u\,du$ và $T_v\,dv$ nằm gần như thẳng:

$$T_u = (x_u, y_u), \qquad T_v = (x_v, y_v).$$

Do đó, ảnh của ô vuông $du\,dv$ xấp xỉ một **hình bình hành** có diện tích bằng trị tuyệt đối của định thức:

$$\Delta A \approx \lvert\det(T_u, T_v)\rvert\,du\,dv = \left\lvert\det\begin{pmatrix}x_u & x_v \\ y_u & y_v\end{pmatrix}\right\rvert du\,dv = \lvert J\rvert\,du\,dv.$$

{% include reel.html src="jacobian-area-scaling.mp4" caption="Định thức Jacobi là hệ số phóng diện tích: từ phép biến đổi tuyến tính, phép cong, đến tích phân Gauss bằng tọa độ cực; lưới cực với dA = r dr dθ, ví dụ ∬(x² + y²) dA và nửa cầu, định thức âm làm lật hướng, và phép đổi biến u = x + y, v = y − x (video không lời, khoảng 3 phút 1 giây)." %}

{% include reel.html src="calc-1303-jacobian-local-scaling.mp4" caption="Đổi biến và định thức Jacobi: biến hình ô vuông đơn vị thành hình bình hành có diện tích |det(A)|, ô lưới cong duỗi thẳng cục bộ, dẫn ra J = r trong tọa độ cực và so sánh trực tiếp ô lưới r = 3 lớn gấp 3× ô r = 1, cùng ví dụ đổi biến tuyến tính u = x + y, v = y − x (|J| = 1/2) (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

{% include interactive-frame.html path="interactives/chapter13/change-of-variables.html" title="Lưới đổi biến và hệ số |J|" description="Tọa độ cực, phép tuyến tính, (u² − v², 2uv): so diện tích ô ảnh với |J|·ΔuΔv." height="720px" %}

## 3. Định lý đổi biến và Chứng minh ý chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Đổi biến trong tích phân kép).** Cho $T(u,v)=(x(u,v),y(u,v))$ có các đạo hàm riêng liên tục, là song ánh từ miền $S$ lên $D$ với Jacobian $J=\dfrac{\partial(x,y)}{\partial(u,v)}=\det\begin{pmatrix}x_u&x_v\\y_u&y_v\end{pmatrix}\ne 0$ (trừ trên tập có diện tích $0$). Với $f$ liên tục trên $D$:

$$\iint_D f(x,y)\,dx\,dy = \iint_S f(T(u,v))\,\lvert J(u,v)\rvert\,du\,dv.$$
</div>

<div class="textbook-proof" markdown="1">
**Ý chính của chứng minh.** Chia $S$ thành các ô nhỏ $[u_i, u_i+\Delta u]\times[v_j, v_j+\Delta v]$. Dưới tác động của $T$, mỗi ô biến thành một mảnh cong trên $D$ được xấp xỉ bởi hình bình hành căng trên $T_u\Delta u$ và $T_v\Delta v$, có diện tích $\lvert J(u_i,v_j)\rvert\Delta u\Delta v$. Tổng Riemann trên $D$ do đó xấp xỉ tổng Riemann $\sum f(T(u_i,v_j))\lvert J(u_i,v_j)\rvert\Delta u\Delta v$ trên $S$; tính liên tục đều của đạo hàm riêng bảo đảm sai số xấp xỉ triệt tiêu khi lưới mịn dần.
</div>

## 4. Tọa độ cực và Đổi biến tuyến tính

Với **tọa độ cực** $x=r\cos\theta, y=r\sin\theta$, ta đã tính $J = r$ (bài 11_01), nên $dA = r\,dr\,d\theta$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $\iint_{x^2+y^2\le 4}(x^2+y^2)\,dA=\int_0^{2\pi}\int_0^2 r^2\cdot r\,dr\,d\theta=2\pi\cdot 4=8\pi$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Thể tích hình cầu).** Hình cầu bán kính $R$ gồm hai nửa đối xứng nằm dưới $z=\sqrt{R^2-x^2-y^2}$ trên đĩa $r\le R$:

$$V=2\int_0^{2\pi}\int_0^R\sqrt{R^2-r^2}\,r\,dr\,d\theta=4\pi\Big[-\tfrac13(R^2-r^2)^{3/2}\Big]_0^R=\frac43\pi R^3.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đổi biến tuyến tính).** Tính $\iint_D(x+y)^2\,dA$ trên hình vuông xoay $D: \lvert x+y\rvert\le 1$, $\lvert x-y\rvert\le 1$. Đặt $u=x+y, v=x-y \iff x=\tfrac{u+v}{2}, y=\tfrac{u-v}{2}$:

$$J=\det\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix}=-\tfrac12 \implies \lvert J\rvert = \tfrac12, \qquad \iint_D(x+y)^2\,dA=\int_{-1}^1\int_{-1}^1 u^2\cdot\tfrac12\,du\,dv=\tfrac23.$$
</div>

## 5. Ứng dụng

**Hình học: Diện tích hình elip.** Với phép đổi biến $x=au, y=bv$, hình elip $\tfrac{x^2}{a^2}+\tfrac{y^2}{b^2}\le 1$ là ảnh của hình tròn đơn vị $u^2+v^2\le 1$, và $J = ab$, nên diện tích là $ab\cdot \pi(1)^2 = \pi ab$. Tổng quát, mọi phép biến đổi tuyến tính $A$ nhân diện tích mọi hình lên $\lvert\det A\rvert$ lần.

**Vật lý: Khối lượng đĩa không đồng chất.** Đĩa bán kính $R$ có mật độ $\sigma=k\sqrt{x^2+y^2}$ (đặc hơn ở vành ngoài) có khối lượng $\int_0^{2\pi}\int_0^R kr\cdot r\,dr\,d\theta=\tfrac23\pi k R^3$.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\iint_{x^2+y^2\le 1}e^{-(x^2+y^2)}\,dA$.
2. Tính $\iint_{1\le x^2+y^2\le 4}\dfrac{dA}{x^2+y^2}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $2\pi\int_0^1 e^{-r^2}r\,dr=\pi(1-e^{-1})$.
2. $2\pi\int_1^2\tfrac{dr}r=2\pi\ln 2$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\iint_D xy\,dA$ với $D$ là phần tư hình tròn đơn vị trong góc phần tư thứ nhất.
4. Chứng minh $\dfrac{\partial(x,y)}{\partial(u,v)}\cdot\dfrac{\partial(u,v)}{\partial(x,y)}=1$ và dùng tính chất này tính lại Jacobian ở Ví dụ 3 mà không cần giải ngược $x, y$ theo $u, v$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta\int_0^1 r^3dr=\tfrac12\cdot\tfrac14=\tfrac18$.
4. Theo quy tắc chuỗi, tích hai ma trận Jacobi là $I_2$; lấy định thức được tích hai Jacobian bằng $1$. Vì $\tfrac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}=-2$, nên $J=-\tfrac12$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính $\iint_D e^{(x-y)/(x+y)}\,dA$ với $D$ là tam giác $x,y\ge 0$, $x+y\le 1$.
6. Vì sao trong công thức đổi biến tích phân kép ta dùng $\lvert J\rvert$ (có trị tuyệt đối), trong khi ở tích phân một biến ta viết $dx=g'(u)\,du$ (có dấu)?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đặt $u=x-y, v=x+y$, $\lvert J\rvert=\tfrac12$, miền $0\le v\le 1$, $-v\le u\le v$: kết quả $\tfrac{e-e^{-1}}{4}\approx 0.588$.
6. Ở một biến, dấu âm của $g'$ tự động triệt tiêu bởi việc đảo ngược hai cận $\int_b^a = -\int_a^b$. Tích phân kép lấy trên miền không định hướng, ta đo diện tích thực (luôn dương) nên phải lấy $\lvert J\rvert$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Một sinh viên đặt phép đổi biến tọa độ cực nhưng quên nhân thêm $r$ (tức viết $dx\,dy = dr\,d\theta$) khi tính diện tích hình tròn bán kính $R$. Bạn ấy sẽ thu được kết quả là $2\pi R$ thay vì $\pi R^2$. Hãy giải thích về mặt hình học sai lầm này: vì sao thiếu $r$ lại biến diện tích hình tròn thành... chu vi?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Nếu không có hệ số $r$, mỗi dải vành khăn độ dày $dr$ ở bất kỳ bán kính nào cũng bị đếm là có chiều dài $2\pi$ bằng nhau (như một hình chữ nhật $R \times 2\pi$), làm phần gần tâm bị phóng đại và phần ngoài bị thu hẹp.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong bài tập 11 Demidovich bên dưới, ta chứng minh được $\int_0^\infty e^{-x^2}\,dx = \frac{\sqrt{\pi}}{2}$ nhờ bình phương lên rồi chuyển sang tọa độ cực. Vì sao phương pháp này không áp dụng được trực tiếp cho $\int_0^\infty e^{-x^3}\,dx$?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Chuyển sang tọa độ cực tính $\iint_D\sqrt{4-x^2-y^2}\,dA$ trên nửa đĩa $x^2+y^2\le 4$, $y\ge 0$.
10. Tính $\iint_D\arctan\dfrac yx\,dA$ với $D=\lbrace(x,y):1\le x^2+y^2\le 4,\ 0\le y\le x\rbrace$.
11. Dùng phép đổi biến $u=xy$, $v=\dfrac yx$ tính $\iint_D\dfrac yx\,dA$ trên miền $1\le xy\le 2$, $1\le\dfrac yx\le 4$, $x,y>0$.
12. Dùng phép đổi biến tuyến tính $u=x+y$, $v=x-2y$ tính $\iint_D(x+y)^2\,dA$ trên hình bình hành giới hạn bởi $x+y=0$, $x+y=2$, $x-2y=0$, $x-2y=3$.
13. Đặt $I=\int_0^\infty e^{-x^2}\,dx$. Kẹp hình vuông $[0,R]^2$ giữa hai hình quạt $r\le R$ và $r\le R\sqrt 2$ trong góc phần tư thứ nhất để chứng minh $I=\dfrac{\sqrt\pi}{2}$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $\dfrac{8\pi}{3}$.
10. $\dfrac{3\pi^2}{64}$.
11. $\lvert J\rvert=\dfrac{1}{2v} \implies \dfrac{3}{2}$.
12. $\lvert J\rvert=\dfrac{1}{3} \implies \dfrac{8}{3}$.
13. $\tfrac\pi 4(1-e^{-R^2})\le I(R)^2\le \tfrac\pi 4(1-e^{-2R^2})$, cho $R\to\infty$ được $I=\tfrac{\sqrt\pi}{2}$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Công thức đổi biến:** $dx\,dy=\lvert J\rvert\,du\,dv$, trong đó $\lvert J\rvert$ là hệ số co giãn diện tích cục bộ.
- **Tọa độ cực:** $dA=r\,dr\,d\theta$, lý tưởng cho miền tròn và hàm phụ thuộc $x^2+y^2$.
- **Mẹo tính Jacobian:** có thể tính $\dfrac{\partial(u,v)}{\partial(x,y)}$ rồi lấy nghịch đảo.
</div>
