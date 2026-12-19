---
layout: post
title: "Mặt tham số và diện tích mặt"
chapter: '15'
order: 1
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "Tham số hoá mặt cầu, mặt trụ, đồ thị và mặt xuyến; vector pháp tuyến r_u × r_v và công thức diện tích mặt; định lý của Archimedes về đới cầu và phép chiếu bảo toàn diện tích."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tham số hóa mặt cầu, mặt trụ, mặt nón, đồ thị $z=g(x,y)$ và mặt xuyến;
- giải thích trực giác $dS = \lVert r_u\times r_v\rVert\,du\,dv$ và $r_u\times r_v$ là vector pháp tuyến;
- tính diện tích mặt cong bằng tích phân kép;
- hiểu định lý Archimedes về đới cầu và ứng dụng trong phép chiếu bản đồ bảo toàn diện tích.

</div>

## 1. Bài toán mở đầu: Lượng nhiệt thoát qua vỏ nồi và Diện tích một mái vòm

Ở Chương 14, ta đã học cách tích phân dọc theo một đường cong (một tham số $t$). Nhưng nhiều bài toán vật lý và kỹ thuật diễn ra trên một **bề mặt cong hai chiều** trong không gian $3\text{D}$:
- Tính diện tích tôn cần dùng để gò một mái vòm paraboloid hay mặt xuyến (torus).
- Đo lượng chất lỏng chảy qua một tấm lưới cong, hoặc lượng nhiệt thoát qua thành bình.

**Câu hỏi:** Không phải mặt nào cũng viết được dưới dạng đồ thị $z = g(x, y)$ (chẳng hạn mặt cầu hay mặt xuyến tự khép kín). Làm sao mô tả một mặt cong bất kỳ bằng **hai tham số $(u, v)$**, và hệ số co giãn diện tích khi uốn một ô chữ nhật $du\,dv$ thành mảnh mặt cong là gì?

## 2. Trực giác hình học: Lưới cong $r(u, v)$ và Hình bình hành tiếp xúc

![Mặt tham số r(u, v) và vector pháp tuyến r_u x r_v]({{ site.baseurl }}/img/chapter15/15_01_parametric_surface_normal.svg)
*Mặt tham số $\mathbf{r}(u, v)$ mang hai họ đường tọa độ; tích có hướng $\mathbf{r}_u \times \mathbf{r}_v$ cho vector pháp tuyến và diện tích mảnh mặt.*

Tương tự đường cong $r(t)$ uốn đoạn thẳng $t \in [a,b]$ vào không gian, một **mặt tham số** $r(u, v) = (x(u,v), y(u,v), z(u,v))$ uốn một miền phẳng $D \subset \mathbb{R}^2$ thành một mặt cong $S \subset \mathbb{R}^3$.

Xét một ô nhỏ $[u, u+\Delta u] \times [v, v+\Delta v]$ trong $D$:
- Khi $u$ tăng $\Delta u$ (giữ $v$), điểm trên mặt dịch chuyển xấp xỉ theo vector tiếp tuyến $r_u\,\Delta u$.
- Khi $v$ tăng $\Delta v$ (giữ $u$), điểm dịch chuyển theo vector tiếp tuyến $r_v\,\Delta v$.

Do đó, mảnh mặt cong nhỏ xấp xỉ một **hình bình hành** căng trên $r_u\,\Delta u$ và $r_v\,\Delta v$. Trong $\mathbb{R}^3$, diện tích hình bình hành đó chính là độ dài tích có hướng (bài 09_01):

$$\Delta S \approx \lVert r_u \times r_v\rVert\,\Delta u\,\Delta v,$$

và bản thân vector $r_u \times r_v$ vuông góc với cả hai tiếp tuyến nên chính là **vector pháp tuyến** của mặt.

### Video ngắn: Mặt tham số và diện tích mặt

{% include reel.html src="calc-1501-parametric-surfaces-area.mp4" caption="Trực quan hóa mặt tham số r(u, v), hình bình hành tiếp xúc r_u × r_v, mặt cầu, mặt xuyến, paraboloid và định lý Archimedes về diện tích đới cầu." %}

{% include reel.html src="calc-1501-param-surfaces-archimedes.mp4" caption="Chuyên sâu: Mặt tham số r(u,v) và phần tử diện tích |r_u × r_v| du dv, mặt cầu, mặt xuyến, paraboloid và định lý đới cầu Archimedes (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Định nghĩa và Công thức Diện tích mặt

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **mặt tham số** là ảnh của hàm $r(u,v)=(x(u,v),y(u,v),z(u,v))$ với $(u,v)\in D\subset\mathbb R^2$. Các vector $r_u=\partial r/\partial u$ và $r_v=\partial r/\partial v$ tiếp xúc với mặt; nếu $r_u\times r_v\ne 0$, mặt **trơn** tại đó và $r_u\times r_v$ là một **vector pháp tuyến**.
</div>

Các tham số hóa chuẩn cần nhớ:
- **Mặt cầu** bán kính $R$: $r(\varphi,\theta)=(R\sin\varphi\cos\theta,\,R\sin\varphi\sin\theta,\,R\cos\varphi)$, $0\le\varphi\le\pi$, $0\le\theta\le 2\pi$.
- **Mặt trụ:** $r(\theta,z)=(R\cos\theta,R\sin\theta,z)$.
- **Đồ thị $z=g(x,y)$:** $r(x,y)=(x,y,g(x,y))$.
- **Mặt xuyến (torus):** $r(u,v)=\big((a+b\cos v)\cos u,\,(a+b\cos v)\sin u,\,b\sin v\big)$, $0<b<a$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Diện tích mặt).** Diện tích của mặt trơn $S$ tham số hóa một-một bởi $r:D\to\mathbb R^3$ là

$$A(S)=\iint_D\lVert r_u\times r_v\rVert\,du\,dv.$$

Riêng với đồ thị $z=g(x,y)$ trên miền $D$: $A(S)=\iint_D\sqrt{1+g_x^2+g_y^2}\,dA$.
</div>

<div class="textbook-proof" markdown="1">
**Lý do.** Chia $D$ thành các ô $\Delta u\,\Delta v$, cộng diện tích các hình bình hành tiếp xúc $\lVert r_u\times r_v\rVert\Delta u\,\Delta v$ và cho lưới mịn dần. Với đồ thị $r(x,y)=(x,y,g(x,y))$, ta có $r_x=(1,0,g_x)$ và $r_y=(0,1,g_y)$, nên $r_x\times r_y=(-g_x,-g_y,1)$ có độ dài $\sqrt{1+g_x^2+g_y^2}$.
</div>

## 4. Tính toán diện tích các mặt kinh điển

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mặt cầu).** Tính $r_\varphi=(R\cos\varphi\cos\theta,R\cos\varphi\sin\theta,-R\sin\varphi)$, $r_\theta=(-R\sin\varphi\sin\theta,R\sin\varphi\cos\theta,0)$. Tích có hướng cho $r_\varphi\times r_\theta=R\sin\varphi\cdot r$, có độ dài $R^2\sin\varphi$. Do đó:

$$A=\int_0^{2\pi}\int_0^\pi R^2\sin\varphi\,d\varphi\,d\theta=4\pi R^2.$$

Pháp tuyến $r_\varphi\times r_\theta$ cùng phương với $r$, tức hướng thẳng ra ngoài tâm cầu.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Paraboloid).** Phần mặt $z=x^2+y^2$ với $z\le 1$: $g_x=2x, g_y=2y$ trên hình tròn đơn vị, chuyển sang tọa độ cực:

$$A=\int_0^{2\pi}\int_0^1\sqrt{1+4r^2}\,r\,dr\,d\theta=\frac\pi 6\big(5\sqrt 5-1\big)\approx 5.33.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Mặt xuyến).** Tính được $\lVert r_u\times r_v\rVert=b(a+b\cos v)$, nên $A=\int_0^{2\pi}\int_0^{2\pi}b(a+b\cos v)\,du\,dv=4\pi^2 ab$: bằng chu vi đường tròn nhỏ ($2\pi b$) nhân quãng đường tâm của nó đi được ($2\pi a$) — chính là định lý Pappus.
</div>

## 5. Ứng dụng: Định lý Archimedes và Bản đồ bảo toàn diện tích

Phần mặt cầu bán kính $R$ nằm kẹp giữa hai mặt phẳng song song cách nhau một khoảng $h$ (một **đới cầu**, $\varphi_1\le\varphi\le\varphi_2$) có diện tích:

$$\int_0^{2\pi}\int_{\varphi_1}^{\varphi_2}R^2\sin\varphi\,d\varphi\,d\theta=2\pi R^2(\cos\varphi_1-\cos\varphi_2)=2\pi Rh,$$

**chỉ phụ thuộc vào chiều cao $h$**, hoàn toàn không phụ thuộc đới đó nằm ở xích đạo hay gần cực. Con số $2\pi R h$ này trùng khớp với diện tích phần mặt trụ bao quanh mặt cầu có cùng chiều cao $h$. Đây là kết quả mà Archimedes tự hào nhất (và cho khắc lên bia mộ mình).

**Hệ quả bản đồ học:** Phép chiếu ngang từ quả địa cầu lên hình trụ tiếp xúc (phép chiếu trụ diện tích bằng nhau của Lambert) **bảo toàn chính xác tỷ lệ diện tích** của mọi quốc gia, dù làm dẹt hình dạng gần hai cực.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính diện tích phần mặt phẳng $z=2x+y$ nằm trên hình vuông $[0,1]^2$.
2. Tính diện tích mặt xung quanh hình trụ bán kính $R$, chiều cao $h$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\sqrt{1+4+1}=\sqrt 6$.
2. $\lVert r_\theta\times r_z\rVert=R \implies 2\pi Rh$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính diện tích phần mặt cầu bán kính $2$ nằm phía trên mặt phẳng $z=1$.
4. Tính diện tích mặt nón $z=\sqrt{x^2+y^2}$, $0\le z\le 1$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Đới cầu có chiều cao $h=2-1=1$: $2\pi\cdot 2\cdot 1=4\pi$.
4. $\sqrt{1+g_x^2+g_y^2}=\sqrt 2$ trên hình tròn đơn vị: $\sqrt 2\pi$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Đặt $E=r_u\cdot r_u$, $F=r_u\cdot r_v$, $G=r_v\cdot r_v$ (các hệ số dạng cơ bản thứ nhất). Chứng minh $\lVert r_u\times r_v\rVert^2=EG-F^2$.
6. Chứng minh mặt phẳng tiếp xúc của mặt tham số tại $r(u_0,v_0)$ có phương trình $(X-r(u_0,v_0))\cdot(r_u\times r_v)=0$, và kiểm tra với Ví dụ 1.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đồng nhất thức Lagrange: $\lVert a\times b\rVert^2=\lVert a\rVert^2\lVert b\rVert^2-(a\cdot b)^2$.
6. Hai đường cong $u\mapsto r(u,v_0)$ và $v\mapsto r(u_0,v)$ có tiếp tuyến $r_u, r_v$ nằm trong mặt phẳng tiếp xúc, nên pháp tuyến là $r_u\times r_v$. Với mặt cầu, pháp tuyến cùng phương bán kính $r$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Tại sao một mặt phẳng nghiêng $z = ax + by$ nằm trên miền $D$ có diện tích $A(D)$ lại luôn có diện tích mặt bằng $\sqrt{1+a^2+b^2}\,A(D) \ge A(D)$, và hệ số $\sqrt{1+a^2+b^2}$ chính là $\dfrac{1}{\cos\alpha}$ (với $\alpha$ là góc giữa mặt phẳng nghiêng và mặt phẳng $Oxy$)?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Pháp tuyến đơn vị của mặt nghiêng là $n = \frac{(-a,-b,1)}{\sqrt{1+a^2+b^2}}$, nên $\cos\alpha = n\cdot (0,0,1) = \frac{1}{\sqrt{1+a^2+b^2}}$. Diện tích hình chiếu là $A(S)\cos\alpha \implies A(S) = \frac{A(D)}{\cos\alpha} = \sqrt{1+a^2+b^2}\,A(D)$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong bài tập 11 Demidovich bên dưới (*Cửa sổ Viviani*), một mặt trụ cắt một mặt cầu tạo thành đường cong số 8 trong không gian. Hãy giải thích vì sao diện tích phần mặt cầu nằm *bên trong* hình trụ lại có biểu thức đơn giản $2(\pi-2)a^2$.
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tính diện tích phần mặt yên ngựa $z=xy$ nằm trong hình trụ $x^2+y^2\le 1$.
10. Tính diện tích mặt xuyến (torus) tham số hóa bởi $r(u,v)=\big((R+r\cos v)\cos u,\ (R+r\cos v)\sin u,\ r\sin v\big)$ với $0<r<R$ và $0\le u,v\le 2\pi$.
11. Tính diện tích một vòng mặt đinh ốc (helicoid) $r(u,v)=(u\cos v,\ u\sin v,\ v)$ với $0\le u\le 1$, $0\le v\le 2\pi$.
12. Tính diện tích phần mặt trụ $x^2+y^2=R^2$ nằm bên trong mặt trụ $x^2+z^2=R^2$.
13. *(Cửa sổ Viviani)* Tính diện tích phần mặt cầu $x^2+y^2+z^2=a^2$ ($a>0$) nằm bên trong mặt trụ $x^2+y^2=ax$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $\dfrac{2\pi(2\sqrt 2-1)}{3}$.
10. $4\pi^2 Rr$.
11. $\pi\big(\sqrt 2+\ln(1+\sqrt 2)\big)$.
12. $8R^2$.
13. $2(\pi-2)a^2$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Mặt tham số $r(u,v)$:** $r_u, r_v$ tiếp xúc với mặt; $r_u\times r_v$ là vector pháp tuyến.
- **Diện tích mặt:** $A(S)=\iint_D\lVert r_u\times r_v\rVert\,du\,dv$; với đồ thị $z=g(x,y)$ là $\iint_D\sqrt{1+g_x^2+g_y^2}\,dA$.
- **Mặt cầu:** $dS=R^2\sin\varphi\,d\varphi\,d\theta$, diện tích $4\pi R^2$; đới cầu cao $h$ có diện tích $2\pi Rh$.
</div>
