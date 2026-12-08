---
layout: post
title: "Chuyển động trong không gian"
chapter: '09'
order: 6
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Vận tốc, tốc độ, gia tốc; vectơ tiếp tuyến và pháp tuyến đơn vị; độ cong; thành phần tiếp tuyến và pháp tuyến của gia tốc; chuyển động ném xiên và quỹ đạo vệ tinh."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính vận tốc, tốc độ và gia tốc của chuyển động $\mathbf r(t)$;
- định nghĩa và tính độ cong $\kappa$ của một đường cong;
- tách gia tốc thành thành phần tiếp tuyến $a_T$ và pháp tuyến $a_N$;
- giải bài toán ném xiên và chuyển động tròn đều.

</div>

## Vì sao cần bài này

Định luật Newton $\mathbf F=m\mathbf a$ là một phương trình vectơ. Muốn hiểu vì sao xe bị văng ở khúc cua, vì sao vệ tinh không rơi, hay robot phải giảm tốc trước khi rẽ, ta cần tách gia tốc thành phần làm thay đổi **tốc độ** và phần làm thay đổi **hướng**. Phần thứ hai phụ thuộc vào độ cong của đường đi.

## Vận tốc và gia tốc

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Với vị trí $\mathbf r(t)$: **vận tốc** $\mathbf v=\mathbf r\'(t)$, **tốc độ** $\lVert\mathbf v\rVert=\tfrac{ds}{dt}$, **gia tốc** $\mathbf a=\mathbf r\'\'(t)$. Khi $\mathbf v\ne\mathbf 0$: **vectơ tiếp tuyến đơn vị** $\mathbf T=\tfrac{\mathbf v}{\lVert\mathbf v\rVert}$; **vectơ pháp tuyến đơn vị** $\mathbf N=\tfrac{\mathbf T\'}{\lVert\mathbf T\'\rVert}$ (khi $\mathbf T\'\ne\mathbf 0$).
</div>

Vì $\lVert\mathbf T\rVert=1$ nên $\mathbf T\'\perp\mathbf T$ (bài tập 6 bài 09_03): $\mathbf N$ chỉ về phía đường cong đang uốn vào.

## Độ cong

<div class="textbook-definition" markdown="1">
**Định nghĩa.** **Độ cong** là tốc độ quay của vectơ tiếp tuyến theo độ dài cung: $\kappa=\left\lVert\dfrac{d\mathbf T}{ds}\right\rVert$. Bán kính cong là $\tfrac1\kappa$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với chuyển động trơn $\mathbf r(t)$:

$$\mathbf a=\frac{d\lVert\mathbf v\rVert}{dt}\,\mathbf T+\kappa\lVert\mathbf v\rVert^2\,\mathbf N,\qquad\kappa=\frac{\lVert\mathbf r'\times\mathbf r''\rVert}{\lVert\mathbf r'\rVert^3}.$$

Do đó $a_T=\dfrac{d\lVert\mathbf v\rVert}{dt}=\dfrac{\mathbf v\cdot\mathbf a}{\lVert\mathbf v\rVert}$ và $a_N=\kappa\lVert\mathbf v\rVert^2=\dfrac{\lVert\mathbf v\times\mathbf a\rVert}{\lVert\mathbf v\rVert}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $\mathbf v=\lVert\mathbf v\rVert\mathbf T$ và đạo hàm: $\mathbf a=\tfrac{d\lVert\mathbf v\rVert}{dt}\mathbf T+\lVert\mathbf v\rVert\mathbf T\'$. Theo quy tắc dây chuyền $\mathbf T\'=\tfrac{d\mathbf T}{ds}\tfrac{ds}{dt}$, và $\tfrac{d\mathbf T}{ds}=\kappa\mathbf N$ (cùng hướng với $\mathbf T\'$, độ dài $\kappa$). Vậy $\mathbf T\'=\kappa\lVert\mathbf v\rVert\mathbf N$, cho công thức đầu.

Nhân có hướng với $\mathbf v=\lVert\mathbf v\rVert\mathbf T$: $\mathbf v\times\mathbf a=\kappa\lVert\mathbf v\rVert^3\,\mathbf T\times\mathbf N$ (vì $\mathbf T\times\mathbf T=\mathbf 0$). Mà $\mathbf T\perp\mathbf N$ đều là vectơ đơn vị nên $\lVert\mathbf T\times\mathbf N\rVert=1$. Suy ra $\kappa=\tfrac{\lVert\mathbf v\times\mathbf a\rVert}{\lVert\mathbf v\rVert^3}$. Công thức $a_T$ có từ $\mathbf v\cdot\mathbf a=\lVert\mathbf v\rVert a_T$.
</div>

Với đồ thị phẳng $y=f(x)$ (tham số $(t,f(t),0)$), công thức cho $\kappa=\dfrac{\vert f\'\'(x)\vert }{\left(1+f\'(x)^2\right)^{3/2}}$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Đường tròn bán kính $R$, $\mathbf r=(R\cos t,R\sin t,0)$: $\lVert\mathbf r\'\rVert=R$, $\lVert\mathbf r\'\times\mathbf r\'\'\rVert=R^2$, nên $\kappa=\tfrac1R$: đường tròn nhỏ cong nhiều. Đường xoắn $(\cos t,\sin t,t)$: $\mathbf r\'\times\mathbf r\'\'=(\sin t,-\cos t,1)$, độ dài $\sqrt2$, nên $\kappa=\tfrac{\sqrt2}{2\sqrt2}=\tfrac12$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Chuyển động $\mathbf r=(t,t^2,0)$ tại $t=1$: $\mathbf v=(1,2,0)$, $\mathbf a=(0,2,0)$, $\mathbf v\times\mathbf a=(0,0,2)$. Vậy $\kappa=\tfrac2{5^{3/2}}\approx0.179$, $a_T=\tfrac4{\sqrt5}\approx1.789$, $a_N=\tfrac2{\sqrt5}\approx0.894$. Kiểm tra: $a_T^2+a_N^2=\tfrac{16}5+\tfrac45=4=\lVert\mathbf a\rVert^2$.
</div>

## Ném xiên

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Bỏ qua sức cản, vật ném từ gốc với tốc độ $v_0$, góc $\alpha$: $\mathbf a=(0,-g)$, tích phân hai lần:

$$\mathbf r(t)=\left(v_0\cos\alpha\,t,\ v_0\sin\alpha\,t-\tfrac12gt^2\right).$$

Vật chạm đất khi $t=\tfrac{2v_0\sin\alpha}g$, tầm xa $\tfrac{v_0^2\sin2\alpha}g$, lớn nhất khi $\alpha=45^\circ$. Với $v_0=20$ m/s, $g=9.8$ m/s²: tầm xa tối đa $40.8$ m.
</div>

{% include interactive-frame.html path="interactives/chapter09/motion-in-space.html" title="Vận tốc và gia tốc" description="Gia tốc tách thành phần tiếp tuyến và pháp tuyến." height="700px" %}

## Ứng dụng

**Vật lý: quỹ đạo vệ tinh.** Chuyển động tròn đều bán kính $r$, tốc độ $v$ có $a_T=0$ và $a_N=\tfrac{v^2}r$. Lực hấp dẫn cung cấp gia tốc này: $\tfrac{v^2}r=\tfrac{GM}{r^2}$, nên $v=\sqrt{GM/r}$. Với $GM=3.986\times10^{14}$ m³/s² và độ cao 400 km ($r=6771$ km): $v\approx7.67$ km/s, chu kỳ khoảng 92 phút, đúng với Trạm Vũ trụ Quốc tế.

**Giao thông: khúc cua và đường cong chuyển tiếp.** Xe chạy 72 km/h (20 m/s) qua khúc cua bán kính 100 m chịu gia tốc pháp tuyến $\tfrac{20^2}{100}=4$ m/s², khoảng $0.41g$. Nếu đường thẳng nối thẳng vào cung tròn, độ cong nhảy từ 0 lên $\tfrac1{100}$ và hành khách bị giật. Kỹ sư cầu đường chèn đường cong clothoid, có độ cong tăng tuyến tính theo độ dài cung, để $a_N$ tăng dần.

## Bài tập

**Cơ bản.**

1. Cho $\mathbf r=(t,t^2,t^3)$. Tính vận tốc, tốc độ, gia tốc tại $t=1$.
2. Tính độ cong của $y=\sin x$ tại $x=\tfrac\pi2$ và tại $x=0$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\mathbf v=(1,2,3)$, tốc độ $\sqrt{14}$, $\mathbf a=(0,2,6)$.
2. Tại $\tfrac\pi2$: $f\'=0$, $\vert f\'\'\vert =1$, $\kappa=1$. Tại 0: $f\'\'=0$, $\kappa=0$ (điểm uốn).

</details>

**Trung bình.**

3. Với chuyển động ở câu 1 tại $t=1$, tính $\kappa$, $a_T$, $a_N$.
4. Ném vật với $v_0=20$ m/s. Góc ném nào cho tầm xa 30 m?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\mathbf v\times\mathbf a=(6,-6,2)$, độ dài $\sqrt{76}$. $\kappa=\tfrac{\sqrt{76}}{14^{3/2}}\approx0.166$, $a_T=\tfrac{22}{\sqrt{14}}\approx5.88$, $a_N=\tfrac{\sqrt{76}}{\sqrt{14}}\approx2.33$.
4. $\sin2\alpha=\tfrac{30\cdot9.8}{400}=0.735$: $\alpha\approx23.7^\circ$ hoặc $66.3^\circ$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh chuyển động có tốc độ không đổi thì gia tốc vuông góc với vận tốc.
6. Tính độ cong của đường xoắn $(a\cos t,a\sin t,bt)$ và giải thích hai trường hợp giới hạn $b=0$ và $a\to0$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Đạo hàm $\mathbf v\cdot\mathbf v=c$: $2\,\mathbf v\cdot\mathbf a=0$. Đây cũng là $a_T=0$ trong định lý 1.
6. $\kappa=\tfrac a{a^2+b^2}$. Khi $b=0$: đường tròn, $\kappa=\tfrac1a$. Khi $a\to0$: đường xoắn duỗi thành đường thẳng, $\kappa\to0$.
{: start="5"}

</details>

## Bài tập tổng hợp Demidovich (Chương 9)

Tuyển chọn $10$ bài tập Hình học giải tích không gian và Đường cong tham số từ Demidovich (Chương 3, §5 & Chương 6):

1. Cho $\vec{a} = (1, -2, 2)$ và $\vec{b} = (2, 1, -2)$. Tính $\vec{a}\cdot\vec{b}$ và $\vec{a}\times\vec{b}$.
2. Viết phương trình mặt phẳng qua $M(1, 2, 3)$ và vuông góc với $\vec{n} = (2, -1, 4)$.
3. Tìm khoảng cách từ gốc toạ độ $O$ tới mặt phẳng $2x - 2y + z - 9 = 0$.
4. Tìm vectơ tiếp tuyến đơn vị $\vec{T}(t)$ của đường xoắn ốc $\vec{r}(t) = (a\cos t, a\sin t, bt)$.
5. Tính độ dài một vòng của đường xoắn ốc $\vec{r}(t) = (3\cos t, 3\sin t, 4t)$ ($0 \le t \le 2\pi$).
6. Tính độ cong $\kappa$ của đường tròn bán kính $R$: $\vec{r}(t) = (R\cos t, R\sin t, 0)$.
7. Tính độ cong của parabol $y = x^2$ tại đỉnh $(0, 0)$.
8. Chuyển phương trình mặt trụ $x^2 + y^2 = 4$ sang toạ độ trụ $(r, \theta, z)$ và mặt cầu $x^2 + y^2 + z^2 = 9$ sang toạ độ cầu $(\rho, \varphi, \theta)$.
9. Nhận dạng mặt bậc hai $x^2 + 4y^2 - z^2 = 1$.
10. Cho vật chuyển động với $\vec{r}(t) = (\cos 2t, \sin 2t, 3t)$. Tìm gia tốc $\vec{a}(t)$ và kiểm tra $\vec{v}\cdot\vec{a}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 9)</summary>

1. $\vec{a}\cdot\vec{b} = -4$; $\vec{a}\times\vec{b} = (2, 6, 5)$.
2. $2(x-1) - (y-2) + 4(z-3) = 0 \iff 2x - y + 4z - 12 = 0$.
3. $\dfrac{\lvert -9\rvert}{\sqrt{4+4+1}} = 3$.
4. $\dfrac{(-a\sin t, a\cos t, b)}{\sqrt{a^2 + b^2}}$.
5. $\int_0^{2\pi} \sqrt{9 + 16}\,dt = 10\pi$.
6. $\kappa = \dfrac{1}{R}$.
7. $\kappa = \dfrac{\lvert y''\rvert}{(1 + y'^2)^{3/2}}\Big|_{0} = 2$.
8. Trụ: $r = 2$; Cầu: $\rho = 3$.
9. Hyperboloid một tầng.
10. $\vec{v} = (-2\sin 2t, 2\cos 2t, 3)$, $\vec{a} = (-4\cos 2t, -4\sin 2t, 0) \implies \vec{v}\cdot\vec{a} = 0$ (tốc độ không đổi).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\mathbf v=\mathbf r\'$, $\mathbf a=\mathbf r\'\'$, $\mathbf T=\tfrac{\mathbf v}{\lVert\mathbf v\rVert}$, $\mathbf N=\tfrac{\mathbf T\'}{\lVert\mathbf T\'\rVert}$.
- Độ cong $\kappa=\tfrac{\lVert\mathbf r\'\times\mathbf r\'\'\rVert}{\lVert\mathbf r\'\rVert^3}$; đường tròn bán kính $R$ có $\kappa=\tfrac1R$.
- $\mathbf a=a_T\mathbf T+a_N\mathbf N$ với $a_T=\tfrac{\mathbf v\cdot\mathbf a}{\lVert\mathbf v\rVert}$, $a_N=\kappa\lVert\mathbf v\rVert^2$.
- Ứng dụng: ném xiên, vệ tinh $v=\sqrt{GM/r}$, thiết kế khúc cua.
</div>
