---
layout: post
title: "Tích phân đường loại một"
chapter: '14'
order: 2
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Tích phân theo độ dài cung dọc một đường cong, chứng minh không phụ thuộc cách tham số hoá; độ dài, khối lượng và trọng tâm của dây kim loại."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tính $\int_Cf\,ds$ bằng một tham số hoá $r(t)$ của đường cong;
- chứng minh kết quả không phụ thuộc tham số hoá;
- tính khối lượng và trọng tâm của một dây kim loại.

</div>

## Vì sao cần bài này

Một sợi dây cong có mật độ thay đổi: khối lượng của nó là bao nhiêu? Ta cần cộng mật độ dọc theo đường cong, với "phần tử độ dài" $ds$ thay cho $dx$. Tích phân đường loại một là phiên bản dọc đường cong của tích phân thường.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Cho đường cong trơn $C$ với tham số hoá $r:[a,b]\to\mathbb R^n$, $r\'(t)\ne0$, và $f$ liên tục trên $C$. **Tích phân đường loại một** (theo độ dài cung) là

$$\int_Cf\,ds=\int_a^bf(r(t))\,\lVert r'(t)\rVert\,dt.$$

</div>

Đó là giới hạn của tổng $\sum f(r(t_i^*))\,\Delta s_i$, với $\Delta s_i\approx\lVert r\'(t_i)\rVert\Delta t$ là độ dài một đoạn cung nhỏ (bài 06_02 và 09_03). Với $f=1$ ta được độ dài của $C$.

<div class="textbook-statement" markdown="1">
**Ý nghĩa hình học.** Nếu $f\ge0$ thì $\int_Cf\,ds$ là diện tích của "bức rèm" dựng thẳng đứng trên $C$, cao $f(x,y)$ tại mỗi điểm. Mỗi mẩu cung ngắn gần như thẳng, nên $ds=\sqrt{dx^2+dy^2}=\lVert r\'(t)\rVert\,dt$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $\int_Cf\,ds$ không phụ thuộc tham số hoá: nếu $t=\varphi(u)$ với $\varphi:[\alpha,\beta]\to[a,b]$ khả vi liên tục, song ánh, $\varphi\'\ne0$, và $\tilde r(u)=r(\varphi(u))$, thì hai công thức cho cùng giá trị (kể cả khi $\varphi$ đảo chiều).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\tilde r\'(u)=r\'(\varphi(u))\varphi\'(u)$, nên $\lVert\tilde r\'(u)\rVert=\lVert r\'(\varphi(u))\rVert\,\lvert\varphi\'(u)\rvert$. Nếu $\varphi\'>0$, đổi biến $t=\varphi(u)$:

$$\int_\alpha^\beta f(\tilde r(u))\lVert\tilde r'(u)\rVert\,du=\int_\alpha^\beta f(r(\varphi(u)))\lVert r'(\varphi(u))\rVert\varphi'(u)\,du=\int_a^bf(r(t))\lVert r'(t)\rVert\,dt.$$

Nếu $\varphi\'<0$ thì $\varphi(\alpha)=b$, $\varphi(\beta)=a$; dấu trừ của $\lvert\varphi\'\rvert=-\varphi\'$ bù cho việc đảo cận, kết quả như cũ.
</div>

Như vậy tích phân loại một **không phụ thuộc chiều đi**: khối lượng của dây không đổi dù ta đo từ đầu nào.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $\int_C(x^2+y^2)\,ds$ với $C$ là đường tròn bán kính 2. Trên $C$, $f=4$ và độ dài là $4\pi$, nên tích phân bằng $16\pi$. (Tham số hoá $r=(2\cos t,2\sin t)$, $\lVert r\'\rVert=2$: $\int_0^{2\pi}4\cdot2\,dt=16\pi$.)
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $\int_Cx\,ds$ với $C$ là parabol $y=x^2$, $0\le x\le1$. Tham số $r=(t,t^2)$, $\lVert r\'\rVert=\sqrt{1+4t^2}$:

$$\int_0^1t\sqrt{1+4t^2}\,dt=\frac1{12}\big(5^{3/2}-1\big)\approx0.848.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đường xoắn ốc).** $r=(\cos t,\sin t,t)$, $0\le t\le2\pi$: $\lVert r\'\rVert=\sqrt2$. Độ dài $2\sqrt2\pi$, và $\int_Cz\,ds=\sqrt2\int_0^{2\pi}t\,dt=2\sqrt2\pi^2\approx27.9$.
</div>

## Video ngắn

{% include reel.html src="line-integral-curtain.mp4" caption="Tích phân đường loại một là diện tích bức rèm: một điểm chạy dọc C quét lên bức rèm cao f; cắt thành dải hẹp, phóng to để thấy ds = √(dx² + dy²), mượn tham số t với ds = ‖r′(t)‖ dt, trải phẳng rèm theo s rồi theo t, đổi tham số mà diện tích không đổi, kiểm tra đường tròn bán kính 2 (16π), và dây nửa vòng tròn có mật độ 1 + y: khối lượng π + 2, trọng tâm (video không lời, khoảng 4 phút 20 giây)." %}

## Ứng dụng: dây kim loại

Dây có mật độ (khối lượng trên độ dài) $\rho$ có khối lượng $m=\int_C\rho\,ds$ và trọng tâm $\bar x=\tfrac1m\int_Cx\rho\,ds$ (tương tự cho $\bar y$, $\bar z$).

Dây nửa đường tròn bán kính $R$, đồng chất, $r=(R\cos\theta,R\sin\theta)$, $0\le\theta\le\pi$: $m=\pi R\rho$, và

$$\bar y=\frac{1}{\pi R}\int_0^\pi R\sin\theta\cdot R\,d\theta=\frac{2R}\pi.$$

So với nửa đĩa đặc (bài 13_06, $\bar y=\tfrac{4R}{3\pi}\approx0.42R$), trọng tâm của dây cao hơn ($\approx0.64R$) vì toàn bộ khối lượng ở mép.

## Bài tập

**Cơ bản.**

1. $\int_C(x+y)\,ds$ với $C$ là đoạn thẳng từ $(0,0)$ tới $(1,1)$.
2. $\int_Cxy\,ds$ với $C$ là đoạn từ $(0,0)$ tới $(2,1)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $r=(t,t)$, $\lVert r\'\rVert=\sqrt2$: $\int_0^12t\sqrt2\,dt=\sqrt2$.
2. $r=(2t,t)$, $\lVert r\'\rVert=\sqrt5$: $\int_0^12t^2\sqrt5\,dt=\tfrac{2\sqrt5}3$.

</details>

**Trung bình.**

3. Khối lượng của dây phần tư đường tròn đơn vị trong góc phần tư thứ nhất, mật độ $\rho=xy$.
4. Tính độ dài của đường $r=(t^2,\tfrac23t^3)$, $0\le t\le1$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=\tfrac12$.
4. $\lVert r\'\rVert=\sqrt{4t^2+4t^4}=2t\sqrt{1+t^2}$; $\int_0^12t\sqrt{1+t^2}\,dt=\tfrac23(2\sqrt2-1)\approx1.219$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh: nếu $C$ được tham số hoá theo độ dài cung ($\lVert r\'(s)\rVert=1$) thì $\int_Cf\,ds=\int_0^Lf(r(s))\,ds$. Vì sao đây là cách tham số hoá "tự nhiên"?
6. Tìm trọng tâm của dây xoắn ốc ở ví dụ 3 (mật độ đều).
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Thay $\lVert r\'\rVert=1$ vào định nghĩa. Tham số là chính quãng đường đã đi, không phụ thuộc tốc độ đi.
6. $m\propto2\sqrt2\pi$; $\int\cos t\,dt=\int\sin t\,dt=0$ trên $[0,2\pi]$, nên $\bar x=\bar y=0$; $\bar z=\tfrac{2\sqrt2\pi^2}{2\sqrt2\pi}=\pi$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tính $\int_C(x^2+y^2)\,ds$ dọc theo đường tròn $x=R\cos t$, $y=R\sin t$, $0\le t\le2\pi$.
8. Tính $\int_C\sqrt{x^2+y^2}\,ds$ dọc theo đường xoắn ốc logarit $r(t)=(e^t\cos t,\ e^t\sin t)$, $0\le t\le1$.
9. Tính $\int_C(x-y)\,ds$ dọc theo chu vi tam giác có các đỉnh $(0,0)$, $(1,0)$, $(0,1)$.
10. Tính $\int_C(x+y+z)\,ds$ dọc theo đường xoắn ốc trụ $r(t)=(\cos t,\sin t,t)$, $0\le t\le2\pi$.
11. Tìm khối lượng của cung hình sao (astroid) $x=a\cos^3 t$, $y=a\sin^3 t$, $0\le t\le\pi/2$ ($a>0$), biết mật độ tuyến tính $\rho(x,y)=xy$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $\lVert r'(t)\rVert=R$ và $x^2+y^2=R^2$: $\int_0^{2\pi}R^3\,dt=2\pi R^3$.
8. $r'(t)=e^t(\cos t-\sin t,\ \sin t+\cos t)$ có $\lVert r'(t)\rVert=\sqrt2\,e^t$, nên $\int_0^1 e^t\cdot\sqrt2\,e^t\,dt=\dfrac{\sqrt2(e^2-1)}{2}$.
9. Tổng trên ba cạnh: $\int_0^1 t\,dt+\int_0^1(1-2t)\sqrt2\,dt+\int_0^1(-t)\,dt=\dfrac12+0-\dfrac12=0$.
10. $\lVert r'(t)\rVert=\sqrt2$: $\int_0^{2\pi}(\cos t+\sin t+t)\sqrt2\,dt=2\sqrt2\pi^2$.
11. $ds=3a\sin t\cos t\,dt$, $\rho=a^2\cos^3 t\sin^3 t$: $m=3a^3\int_0^{\pi/2}\cos^4 t\sin^4 t\,dt=\dfrac{9\pi a^3}{256}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\int_Cf\,ds=\int_a^bf(r(t))\lVert r\'(t)\rVert\,dt$.
- Không phụ thuộc tham số hoá và chiều đi.
- $f=1$ cho độ dài; $f=\rho$ cho khối lượng; $x\rho$ cho trọng tâm.
- Dây nửa đường tròn có $\bar y=\tfrac{2R}\pi$.
</div>
