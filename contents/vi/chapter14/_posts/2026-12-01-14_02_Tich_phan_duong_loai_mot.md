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

- hình dung tích phân đường loại một là diện tích "bức rèm" dựng dọc đường cong $C$;
- tính $\int_C f\,ds$ bằng tham số hóa $r(t)$ với phần tử độ dài $ds=\lVert r\'(t)\rVert\,dt$;
- chứng minh giá trị tích phân **không phụ thuộc cách tham số hóa hay chiều đi**;
- tính độ dài, khối lượng và trọng tâm của một sợi dây cong có mật độ thay đổi.

</div>

## 1. Bài toán mở đầu: Khối lượng một sợi dây thép uốn cong không đồng chất

Một nghệ nhân uốn một sợi dây thép mảnh thành nửa vòng tròn bán kính $R$, nhưng độ dày (mật độ khối lượng $\rho(x, y)$) thay đổi dọc theo sợi dây — chẳng hạn đầu dây nặng hơn giữa dây. Tổng khối lượng của sợi dây là bao nhiêu, và trọng tâm của nó nằm ở đâu?

Khác với đoạn thẳng trên trục $Ox$ (dùng $dx$), sợi dây nằm uốn lượn trong mặt phẳng $\mathbb{R}^2$ hoặc không gian $\mathbb{R}^3$. Một đoạn dây nhỏ không còn dài $\Delta x$ nữa mà có độ dài cung $\Delta s \approx \sqrt{\Delta x^2 + \Delta y^2}$.

**Câu hỏi:** Làm thế nào quy việc cộng khối lượng dọc theo đường cong $C$ về một tích phân xác định quen thuộc theo tham số $t$, và nếu hai người chọn hai cách tham số hóa (hoặc đi theo hai chiều ngược nhau) thì kết quả có giống nhau không?

## 2. Trực giác hình học: Diện tích bức rèm cong

![Tích phân đường loại một như diện tích bức màn đứng]({{ site.baseurl }}/img/chapter14/14_02_line_integral_scalar.svg)
*Tích phân đường loại một $\int_C f(x, y)\,ds$ chính là diện tích bức màn dựng thẳng đứng dọc theo đường cong $C$ với chiều cao $f(x, y)$.*

Nếu $f(x, y) \ge 0$, hãy tưởng tượng dựng thẳng đứng trên đường cong $C$ một **bức rèm** có chiều cao tại mỗi điểm bằng $f(x, y)$. Cắt bức rèm thành nhiều dải hẹp có bề rộng là độ dài cung nhỏ $\Delta s_i$:
- Trên mỗi mẩu cung rất ngắn, đường cong gần như thẳng nên $\Delta s_i \approx \lVert r'(t_i)\rVert\,\Delta t_i$.
- Diện tích dải rèm thứ $i$ xấp xỉ $f(r(t_i))\,\lVert r'(t_i)\rVert\,\Delta t_i$.
Cộng tất cả các dải rèm và cho $\Delta t \to 0$, ta thu được toàn bộ diện tích bức rèm!

{% include reel.html src="line-integral-curtain.mp4" caption="Tích phân đường loại một là diện tích bức rèm: một điểm chạy dọc C quét lên bức rèm cao f; cắt thành dải hẹp, phóng to để thấy ds = √(dx² + dy²), mượn tham số t với ds = ‖r′(t)‖ dt, trải phẳng rèm theo s rồi theo t, đổi tham số mà diện tích không đổi, kiểm tra đường tròn bán kính 2 (16π), và dây nửa vòng tròn có mật độ 1 + y: khối lượng π + 2, trọng tâm (video không lời, khoảng 4 phút 20 giây)." %}

{% include reel.html src="calc-1402-line-integral-scalar-workflow.mp4" subtitle="calc-1402-line-integral-scalar-workflow.vtt" caption="Quy trình 3 bước tính tích phân đường loại một theo vi phân cung ds, 3 tham số hóa kinh điển, ví dụ nửa đường tròn và tính bất biến theo chiều đi (video có lời thuyết minh, khoảng 3 phút)." %}

## 3. Định nghĩa và Tính bất biến theo tham số hóa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Cho đường cong trơn $C$ tham số hóa bởi $r:[a,b]\to\mathbb R^n$ ($r\'(t)\ne 0$) và hàm $f$ liên tục trên $C$. **Tích phân đường loại một** (theo độ dài cung $ds$) là

$$\int_C f\,ds = \int_a^b f(r(t))\,\lVert r'(t)\rVert\,dt.$$
</div>

Khi $f \equiv 1$, $\int_C 1\,ds$ cho chính xác **độ dài** của đường cong $C$ (bài 06_02 và 09_03).

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Độc lập với tham số hóa và chiều đi).** Nếu đổi tham số $t=\varphi(u)$ với $\varphi:[\alpha,\beta]\to[a,b]$ khả vi liên tục, song ánh, $\varphi\'\ne 0$, và đặt $\tilde r(u)=r(\varphi(u))$, thì công thức tích phân cho **cùng một giá trị** (kể cả khi $\varphi\' < 0$, tức đi ngược chiều).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo quy tắc chuỗi, $\tilde r\'(u)=r\'(\varphi(u))\varphi\'(u) \implies \lVert\tilde r\'(u)\rVert=\lVert r\'(\varphi(u))\rVert\,\lvert\varphi\'(u)\rvert$.
- Nếu $\varphi\'>0$, phép thế $t=\varphi(u)$ cho ngay:
  $$\int_\alpha^\beta f(\tilde r(u))\lVert\tilde r'(u)\rVert\,du=\int_\alpha^\beta f(r(\varphi(u)))\lVert r'(\varphi(u))\rVert\varphi'(u)\,du=\int_a^b f(r(t))\lVert r'(t)\rVert\,dt.$$
- Nếu $\varphi\'<0$, thì $\varphi(\alpha)=b, \varphi(\beta)=a$; dấu trừ của $\lvert\varphi\'\rvert = -\varphi\'$ tự động triệt tiêu với dấu trừ khi đảo ngược hai cận từ $\int_b^a$ thành $\int_a^b$.
</div>

Vì vậy, khối lượng hay diện tích bức rèm chỉ phụ thuộc vào hình dáng đường cong $C$, hoàn toàn không phụ thuộc bạn đi nhanh hay chậm, đi xuôi hay đi ngược!

## 4. Tính toán và Ứng dụng: Dây kim loại

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\int_C(x^2+y^2)\,ds$ với $C$ là đường tròn bán kính $2$. Trên $C$, $x^2+y^2 = 4$ không đổi, còn độ dài đường tròn là $4\pi \implies 4\cdot 4\pi = 16\pi$. (Tham số hóa $r=(2\cos t,2\sin t)$, $\lVert r\'\rVert=2$: $\int_0^{2\pi} 4\cdot 2\,dt=16\pi$.)
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $\int_C x\,ds$ với $C$ là parabol $y=x^2$, $0\le x\le 1$. Đặt $r=(t,t^2)$, $\lVert r\'\rVert=\sqrt{1+4t^2}$:

$$\int_0^1 t\sqrt{1+4t^2}\,dt=\frac1{12}\big(5^{3/2}-1\big)\approx 0.848.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đường xoắn ốc $3\text{D}$).** $r=(\cos t,\sin t,t)$, $0\le t\le 2\pi$: $\lVert r\'\rVert=\sqrt{\sin^2 t + \cos^2 t + 1}=\sqrt 2$. Độ dài $2\sqrt 2\pi$, và $\int_C z\,ds=\sqrt 2\int_0^{2\pi} t\,dt=2\sqrt 2\pi^2\approx 27.9$.
</div>

**Ứng dụng: Khối lượng và trọng tâm dây kim loại.** Dây có mật độ tuyến tính $\rho$ có khối lượng $m=\int_C\rho\,ds$ và trọng tâm $\bar x=\tfrac1m\int_C x\rho\,ds$ (tương tự cho $\bar y, \bar z$). Với dây nửa đường tròn đồng chất bán kính $R$, $r=(R\cos\theta, R\sin\theta)$ ($0\le\theta\le\pi$): $m=\pi R\rho$, và

$$\bar y=\frac{1}{\pi R}\int_0^\pi R\sin\theta\cdot R\,d\theta=\frac{2R}{\pi}\approx 0.637 R.$$

So với nửa đĩa đặc (bài 13_06, $\bar y=\tfrac{4R}{3\pi}\approx 0.424R$), trọng tâm dây nằm cao hơn hẳn vì toàn bộ khối lượng tập trung ở vành ngoài!

## 5. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int_C(x+y)\,ds$ với $C$ là đoạn thẳng từ $(0,0)$ tới $(1,1)$.
2. Tính $\int_C xy\,ds$ với $C$ là đoạn thẳng từ $(0,0)$ tới $(2,1)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $r=(t,t)$, $\lVert r\'\rVert=\sqrt 2$: $\int_0^1 2t\sqrt 2\,dt=\sqrt 2$.
2. $r=(2t,t)$, $\lVert r\'\rVert=\sqrt 5$: $\int_0^1 2t^2\sqrt 5\,dt=\tfrac{2\sqrt 5}{3}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính khối lượng của dây phần tư đường tròn đơn vị trong góc phần tư thứ nhất với mật độ $\rho=xy$.
4. Tính độ dài của đường cong $r=(t^2,\tfrac23 t^3)$, $0\le t\le 1$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=\tfrac12$.
4. $\lVert r\'\rVert=2t\sqrt{1+t^2}$; $\int_0^1 2t\sqrt{1+t^2}\,dt=\tfrac23(2\sqrt 2-1)\approx 1.219$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh: nếu $C$ được tham số hóa theo **độ dài cung** ($\lVert r\'(s)\rVert=1$) thì $\int_C f\,ds=\int_0^L f(r(s))\,ds$. Vì sao đây là tham số hóa "tự nhiên" nhất về mặt hình học?
6. Tìm trọng tâm của dây xoắn ốc đồng chất ở Ví dụ 3.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Thay $\lVert r\'\rVert=1$ vào định nghĩa. Tham số $s$ chính là quãng đường thực tế dọc theo dây, không phụ thuộc tốc độ di chuyển.
6. $\bar x=\bar y=0$ (do $\int_0^{2\pi}\cos t=\int_0^{2\pi}\sin t=0$); $\bar z=\tfrac{2\sqrt 2\pi^2}{2\sqrt 2\pi}=\pi$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Cho $C$ là đường tròn tâm $O$, bán kính $1$. Tích phân đường loại một $\int_C x\,ds$ bằng $0$ hay khác $0$? Còn $\int_C (x^2+y^2)\,ds$ thì sao? Hãy giải thích cách tận dụng tính đối xứng của đường cong trước khi đặt bút tham số hóa!
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. $\int_C x\,ds = 0$ vì đường tròn đối xứng qua $Oy$ còn $x$ là hàm lẻ theo $x$. Còn trên $C$, $x^2+y^2 \equiv 1$ là hằng số nên $\int_C 1\,ds = 2\pi$ ngay lập tức mà không cần tính tích phân!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong bài 14_03 tiếp theo, ta sẽ học tích phân đường loại hai (công của lực $\int_C F\cdot dr$), vốn **đổi dấu** khi đi ngược chiều. Hãy dự đoán: giữa "khối lượng một sợi dây" và "công của lực đẩy dọc đường", đại lượng nào gắn với $ds$ và đại lượng nào gắn với vector tiếp tuyến $dr$?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tính $\int_C(x^2+y^2)\,ds$ dọc theo đường tròn $x=R\cos t$, $y=R\sin t$, $0\le t\le 2\pi$.
10. Tính $\int_C\sqrt{x^2+y^2}\,ds$ dọc theo đường xoắn ốc logarit $r(t)=(e^t\cos t,\ e^t\sin t)$, $0\le t\le 1$.
11. Tính $\int_C(x-y)\,ds$ dọc theo chu vi tam giác có các đỉnh $(0,0)$, $(1,0)$, $(0,1)$.
12. Tính $\int_C(x+y+z)\,ds$ dọc theo đường xoắn ốc trụ $r(t)=(\cos t,\sin t,t)$, $0\le t\le 2\pi$.
13. Tìm khối lượng của cung hình sao (astroid) $x=a\cos^3 t$, $y=a\sin^3 t$, $0\le t\le\pi/2$ ($a>0$), biết mật độ tuyến tính $\rho(x,y)=xy$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $2\pi R^3$.
10. $\lVert r'(t)\rVert=\sqrt 2\,e^t \implies \dfrac{\sqrt 2(e^2-1)}{2}$.
11. $0$.
12. $2\sqrt 2\pi^2$.
13. $ds=3a\sin t\cos t\,dt \implies m=\dfrac{9\pi a^3}{256}$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Công thức:** $\int_C f\,ds=\int_a^b f(r(t))\lVert r\'(t)\rVert\,dt$ (diện tích bức rèm cao $f$ trên $C$).
- **Tính bất biến:** hoàn toàn không phụ thuộc tham số hóa và chiều đi trên $C$.
- **Ứng dụng:** $f=1 \implies$ độ dài; $f=\rho \implies$ khối lượng dây; $x\rho \implies$ trọng tâm.
</div>
