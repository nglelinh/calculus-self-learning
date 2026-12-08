---
layout: post
title: "Đường cong tham số"
chapter: '09'
order: 3
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Hàm vectơ và đường cong tham số trong mặt phẳng và không gian; vectơ tiếp tuyến, tiếp tuyến, độ dốc; độ dài cung và tham số hoá theo độ dài cung."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- mô tả đường cong bằng hàm vectơ $\mathbf r(t)$ và vẽ phác các đường quen thuộc;
- tính vectơ tiếp tuyến $\mathbf r\'(t)$, viết phương trình tiếp tuyến và độ dốc $\tfrac{dy}{dx}$;
- tính độ dài cung $\int_a^b\lVert\mathbf r\'(t)\rVert\,dt$;
- tham số hoá lại một đường cong theo độ dài cung.

</div>

## Vì sao cần bài này

Nhiều đường cong không phải đồ thị của một hàm $y=f(x)$: đường tròn, quỹ đạo của một điểm trên bánh xe, đường xoắn của lò xo, đường đi của cánh tay robot. Mô tả chúng bằng tham số $t$ (thường là thời gian) vừa tự nhiên vừa dễ tính toán: mỗi toạ độ là một hàm một biến, và mọi công cụ của chương 2–6 dùng được ngay.

## Hàm vectơ và đường cong

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **hàm vectơ** là $\mathbf r(t)=(x(t),y(t),z(t))$ với $t\in I$. Tập các điểm $\mathbf r(t)$ là một **đường cong tham số**. Giới hạn, liên tục và đạo hàm lấy theo từng toạ độ:

$$\mathbf r'(t)=\lim_{h\to0}\frac{\mathbf r(t+h)-\mathbf r(t)}h=(x'(t),y'(t),z'(t)).$$

Đường cong **trơn** nếu $\mathbf r\'$ liên tục và $\mathbf r\'(t)\ne\mathbf 0$.
</div>

Ví dụ: đường tròn $(\cos t,\sin t)$; elip $(a\cos t,b\sin t)$; đường xoắn $(\cos t,\sin t,t)$; cycloid $(t-\sin t,\,1-\cos t)$, quỹ đạo của một điểm trên vành bánh xe bán kính 1 lăn trên đường thẳng.

## Tiếp tuyến

Vectơ $\mathbf r(t+h)-\mathbf r(t)$ là dây cung; chia cho $h$ và cho $h\to0$ được $\mathbf r\'(t)$, tiếp xúc với đường cong. Nếu $t$ là thời gian, $\mathbf r\'(t)$ là **vận tốc** (bài 09_06). Tiếp tuyến tại $t_0$ là đường thẳng $\mathbf r(t_0)+s\,\mathbf r\'(t_0)$.

Với đường cong phẳng, nếu $x\'(t)\ne0$ thì theo quy tắc dây chuyền

$$\frac{dy}{dx}=\frac{y'(t)}{x'(t)} .$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Elip $(2\cos t,\sin t)$ tại $t=\tfrac\pi4$: điểm $\left(\sqrt2,\tfrac{\sqrt2}2\right)$, $\tfrac{dy}{dx}=\tfrac{\cos t}{-2\sin t}=-\tfrac12$.

Đường xoắn $(\cos t,\sin t,t)$ tại $t=\tfrac\pi2$: điểm $\left(0,1,\tfrac\pi2\right)$, $\mathbf r\'=(-\sin t,\cos t,1)=(-1,0,1)$. Tiếp tuyến $\left(0,1,\tfrac\pi2\right)+s(-1,0,1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Điểm không trơn).** $\mathbf r(t)=(t^2,t^3)$ có $\mathbf r\'(0)=\mathbf 0$. Đường cong ($y^2=x^3$) có một điểm lùi (mũi nhọn) tại gốc: tham số hoá khả vi vẫn có thể cho một đường có góc nhọn khi vận tốc bằng 0.
</div>

## Độ dài cung

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $\mathbf r$ trơn trên $[a,b]$ và đi qua đường cong đúng một lần, độ dài của nó là

$$L=\int_a^b\lVert\mathbf r'(t)\rVert\,dt=\int_a^b\sqrt{x'(t)^2+y'(t)^2+z'(t)^2}\,dt .$$

</div>

<div class="textbook-proof" markdown="1">
**Ý chứng minh.** Chia $[a,b]$ bằng các điểm $t_0<t_1<\cdots<t_n$ và xấp xỉ đường cong bằng đường gấp khúc. Theo định lý giá trị trung bình cho từng toạ độ, mỗi đoạn có độ dài xấp xỉ $\lVert\mathbf r\'(t_i^*)\rVert\Delta t_i$. Tổng là tổng Riemann của $\lVert\mathbf r\'\rVert$ (như bài 06_02, nơi đây là trường hợp $\mathbf r(t)=(t,f(t))$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Đường xoắn $(\cos t,\sin t,t)$: $\lVert\mathbf r\'\rVert=\sqrt{\sin^2t+\cos^2t+1}=\sqrt2$. Một vòng ($0\le t\le2\pi$) dài $2\pi\sqrt2\approx8.886$, đúng bằng đường chéo của hình chữ nhật $2\pi\times2\pi$ khi "trải phẳng" mặt trụ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Cycloid).** $\mathbf r\'=(1-\cos t,\sin t)$, $\lVert\mathbf r\'\rVert=\sqrt{2-2\cos t}=2\left\lvert\sin\tfrac t2\right\rvert$. Một vòm ($0\le t\le2\pi$) dài $\int_0^{2\pi}2\sin\tfrac t2\,dt=8$: gấp 4 lần đường kính bánh xe.
</div>

**Tham số hoá theo độ dài cung.** Đặt $s(t)=\int_a^t\lVert\mathbf r\'(u)\rVert\,du$. Vì $s\'(t)=\lVert\mathbf r\'(t)\rVert>0$, có thể đổi biến sang $s$; khi đó $\left\lVert\tfrac{d\mathbf r}{ds}\right\rVert=1$: đi với tốc độ đơn vị. Với đường xoắn: $s=\sqrt2\,t$, nên $\mathbf r(s)=\left(\cos\tfrac s{\sqrt2},\sin\tfrac s{\sqrt2},\tfrac s{\sqrt2}\right)$. Tham số này dùng để định nghĩa độ cong ở bài 09_06.

{% include interactive-frame.html path="interactives/chapter09/parametric-curve.html" title="Đường cong tham số" description="Cho t chạy: vectơ tiếp tuyến, độ dài cung và đường tròn mật tiếp." height="720px" %}

## Ứng dụng

**Robot: cánh tay hai khớp.** Cánh tay có hai đoạn dài $L_1,L_2$ và hai góc khớp $\theta_1,\theta_2$. Đầu tay ở

$$\mathbf p=\big(L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2),\ L_1\sin\theta_1+L_2\sin(\theta_1+\theta_2)\big).$$

Cho các góc thay đổi theo thời gian, đầu tay vẽ một đường cong tham số; vận tốc $\mathbf p\'(t)$ cho biết robot cần quay khớp nhanh thế nào. Theo định lý cosin, $\lVert\mathbf p\rVert^2=L_1^2+L_2^2+2L_1L_2\cos\theta_2$, nên vùng với tới là hình vành khăn $\vert L_1-L_2\vert \le\lVert\mathbf p\rVert\le L_1+L_2$.

**Đồ hoạ: đường cong Bézier.** Phông chữ và công cụ vẽ vectơ dùng đường Bézier bậc ba $\mathbf B(t)=(1-t)^3\mathbf P_0+3(1-t)^2t\,\mathbf P_1+3(1-t)t^2\mathbf P_2+t^3\mathbf P_3$, $t\in[0,1]$. Ta có $\mathbf B\'(0)=3(\mathbf P_1-\mathbf P_0)$: điểm điều khiển $\mathbf P_1$ quyết định hướng tiếp tuyến tại đầu, đó là "tay nắm" bạn kéo trong phần mềm thiết kế.

## Bài tập

**Cơ bản.**

1. Tìm tiếp tuyến của $(t^2,t^3)$ tại $t=1$.
2. Tìm vectơ tiếp tuyến đơn vị của $(e^t\cos t,e^t\sin t)$ tại $t=0$.

<details markdown="1">
<summary>Đáp án</summary>

1. Điểm $(1,1)$, $\mathbf r\'=(2,3)$: $(1,1)+s(2,3)$, độ dốc $\tfrac32$.
2. $\mathbf r\'=e^t(\cos t-\sin t,\sin t+\cos t)=(1,1)$ tại 0; vectơ đơn vị $\tfrac1{\sqrt2}(1,1)$.

</details>

**Trung bình.**

3. Tính độ dài của $(t,t^{3/2})$, $0\le t\le4$.
4. Tính độ dài của $(e^t\cos t,e^t\sin t)$, $0\le t\le1$ (đường xoắn ốc logarit).
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\int_0^4\sqrt{1+\tfrac94t}\,dt=\tfrac8{27}\left(10^{3/2}-1\right)\approx9.073$.
4. $\lVert\mathbf r\'\rVert=\sqrt2\,e^t$, độ dài $\sqrt2(e-1)\approx2.430$.
{: start="3"}

</details>

**Nâng cao.**

5. Tính độ dài của đường astroid $(\cos^3t,\sin^3t)$, $0\le t\le2\pi$.
6. Chứng minh rằng nếu $\lVert\mathbf r(t)\rVert$ không đổi thì $\mathbf r\'(t)\perp\mathbf r(t)$. Giải thích bằng hình học.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\lVert\mathbf r\'\rVert=3\vert \cos t\sin t\vert $; trên $[0,\tfrac\pi2]$ tích phân bằng $\tfrac32$, nhân 4: độ dài 6.
6. Đạo hàm $\mathbf r\cdot\mathbf r=c$: $2\,\mathbf r\cdot\mathbf r\'=0$. Đường cong nằm trên mặt cầu, nên tiếp tuyến vuông góc với bán kính.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Viết phương trình đường thẳng tiếp tuyến của đường xoắn ốc $\mathbf{r}(t) = (2\cos t,\, 2\sin t,\, 3t)$ tại điểm ứng với $t = \dfrac{\pi}{2}$.
8. Tính độ dài cung của đường cong $\mathbf{r}(t) = \left(t^2,\, \dfrac{4}{3}t^{3/2},\, t\right)$ trên đoạn $0 \le t \le 2$.
9. Tính độ dài một nhịp của đường cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$ với $0 \le t \le 2\pi$ ($a > 0$).
10. Tham số hóa đường xoắn ốc $\mathbf{r}(t) = (a\cos t,\, a\sin t,\, bt)$ ($a, b > 0$) theo độ dài cung $s$ tính từ $t = 0$.
11. Tính độ cong $\kappa(0)$ của đường cong $\mathbf{r}(t) = (e^t\cos t,\, e^t\sin t,\, e^t)$ tại $t = 0$.
12. Chứng minh rằng nếu $\lVert\mathbf{r}(t)\rVert = c$ (hằng số) với mọi $t$, thì vectơ vị trí $\mathbf{r}(t)$ luôn vuông góc với vectơ tiếp tuyến $\mathbf{r}'(t)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\mathbf{r}(\pi/2) = \left(0, 2, \frac{3\pi}{2}\right)$ và $\mathbf{r}'(\pi/2) = (-2, 0, 3) \implies \mathbf{L}(u) = \left(0, 2, \frac{3\pi}{2}\right) + u(-2, 0, 3)$.
8. $\lVert\mathbf{r}'(t)\rVert = \sqrt{4t^2 + 4t + 1} = 2t + 1 \implies L = \int_0^2 (2t + 1)\,dt = 6$.
9. $\sqrt{(x')^2 + (y')^2} = a\sqrt{2 - 2\cos t} = 2a\sin\frac{t}{2}$ trên $[0, 2\pi]$, nên $L = \int_0^{2\pi} 2a\sin\frac{t}{2}\,dt = 8a$.
10. $s(t) = \int_0^t \sqrt{a^2 + b^2}\,du = t\sqrt{a^2 + b^2} \implies \mathbf{r}(s) = \left(a\cos\frac{s}{\sqrt{a^2+b^2}},\, a\sin\frac{s}{\sqrt{a^2+b^2}},\, \frac{bs}{\sqrt{a^2+b^2}}\right)$.
11. $\mathbf{r}'(0) = (1, 1, 1)$, $\mathbf{r}''(0) = (0, 2, 1) \implies \mathbf{r}'(0)\times\mathbf{r}''(0) = (-1, -1, 2)$. Do đó $\kappa(0) = \frac{\lVert\mathbf{r}'(0)\times\mathbf{r}''(0)\rVert}{\lVert\mathbf{r}'(0)\rVert^3} = \frac{\sqrt{6}}{3\sqrt{3}} = \frac{\sqrt{2}}{3}$.
12. Đạo hàm hai vế của $\mathbf{r}(t)\cdot\mathbf{r}(t) = c^2$ thu được $2\mathbf{r}(t)\cdot\mathbf{r}'(t) = 0 \implies \mathbf{r}(t) \perp \mathbf{r}'(t)$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đường cong tham số $\mathbf r(t)=(x(t),y(t),z(t))$; đạo hàm theo từng toạ độ.
- $\mathbf r\'(t)$ là vectơ tiếp tuyến (vận tốc); tiếp tuyến $\mathbf r(t_0)+s\mathbf r\'(t_0)$; độ dốc phẳng $\tfrac{y\'}{x\'}$.
- Độ dài cung $\int_a^b\lVert\mathbf r\'(t)\rVert\,dt$; đường xoắn $2\pi\sqrt2$ mỗi vòng, vòm cycloid dài 8.
- Theo độ dài cung, $\lVert d\mathbf r/ds\rVert=1$.
</div>
