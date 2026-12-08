---
layout: post
title: "Tích phân đường loại hai"
chapter: '14'
order: 3
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Công của lực dọc đường đi, dạng P dx + Q dy, chứng minh đổi chiều thì đổi dấu; tích phân phụ thuộc đường đi; công của trọng lực, lưu thông của dòng chảy."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- tính công $\int_CF\cdot dr$ của trường lực dọc một đường cong có hướng;
- viết tích phân dưới dạng $\int_CP\,dx+Q\,dy$ và liên hệ với tích phân loại một;
- chứng minh đổi chiều đường đi thì tích phân đổi dấu;
- nhận ra khi tích phân phụ thuộc đường đi.

</div>

## Vì sao cần bài này

Ở vật lý phổ thông, công là lực nhân quãng đường. Khi lực thay đổi theo vị trí và đường đi cong, ta cộng các phần công nhỏ $F\cdot\Delta r$. Khác tích phân loại một, ở đây **chiều đi** quan trọng: đi xuôi gió và ngược gió cho công trái dấu.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Cho đường cong có hướng $C$ với tham số hoá $r:[a,b]\to\mathbb R^n$ (đi từ $r(a)$ tới $r(b)$) và trường liên tục $F$. **Tích phân đường loại hai** là

$$\int_CF\cdot dr=\int_a^bF(r(t))\cdot r'(t)\,dt.$$

Trong mặt phẳng, với $F=(P,Q)$, $r=(x(t),y(t))$, ta viết $\int_CP\,dx+Q\,dy=\int_a^b\big(P\,x\'(t)+Q\,y\'(t)\big)dt$.
</div>

Với $T=r\'/\lVert r\'\rVert$ là vectơ tiếp tuyến đơn vị, $F\cdot r\'\,dt=(F\cdot T)\lVert r\'\rVert\,dt$, nên $\int_CF\cdot dr=\int_C(F\cdot T)\,ds$: tích phân loại một của thành phần tiếp tuyến của lực.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Gọi $-C$ là $C$ đi theo chiều ngược lại. Khi đó $\int_{-C}F\cdot dr=-\int_CF\cdot dr$. Đổi tham số hoá cùng chiều thì giá trị không đổi.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tham số hoá $-C$ bằng $\tilde r(u)=r(a+b-u)$, $u\in[a,b]$, nên $\tilde r\'(u)=-r\'(a+b-u)$. Đổi biến $t=a+b-u$:

$$\int_a^bF(\tilde r(u))\cdot\tilde r'(u)\,du=-\int_a^bF(r(a+b-u))\cdot r'(a+b-u)\,du=-\int_a^bF(r(t))\cdot r'(t)\,dt.$$

Với đổi tham số $t=\varphi(u)$, $\varphi\'>0$, phép đổi biến như bài 14_02 nhưng không có trị tuyệt đối cho cùng giá trị.
</div>

{% include interactive-frame.html path="interactives/chapter14/line-integral-work.html" title="Công dọc đường đi" description="Uốn đường đi giữa A và B; so trường bảo toàn với không bảo toàn." height="720px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lưu thông).** $F=(-y,x)$ dọc đường tròn đơn vị ngược chiều kim đồng hồ, $r=(\cos t,\sin t)$: $F\cdot r\'=\sin^2t+\cos^2t=1$, nên $\oint_CF\cdot dr=2\pi$. Lực luôn cùng hướng chuyển động, công dương trên cả vòng kín.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phụ thuộc đường đi).** $F=(x^2,xy)$ từ $(0,0)$ tới $(1,1)$.

- Đoạn thẳng $r=(t,t)$: $\int_0^1(t^2+t^2)\,dt=\tfrac23$.
- Parabol $r=(t,t^2)$, $r\'=(1,2t)$: $\int_0^1(t^2+t\cdot t^2\cdot2t)\,dt=\tfrac13+\tfrac25=\tfrac{11}{15}$.

Hai đường cùng điểm đầu, điểm cuối mà công khác nhau. Bài 14_04 cho biết khi nào điều này không xảy ra.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Trọng lực).** $F=(0,0,-mg)$. Với mọi đường $r(t)$ từ độ cao $h_1$ tới $h_2$: $F\cdot r\'=-mg\,z\'(t)$, nên công là $-mg(h_2-h_1)$, chỉ phụ thuộc độ cao đầu cuối. Ví dụ đi xuống theo đường xoắn ốc hay rơi thẳng cho cùng công.
</div>

## Ứng dụng

**Lực không bảo toàn.** Lực ma sát luôn ngược chiều vận tốc, độ lớn $\mu N$: $F\cdot T=-\mu N$, nên công là $-\mu N\cdot(\text{độ dài đường đi})$. Đường dài hơn tốn công hơn, và công trên vòng kín khác 0.

**Lưu thông của dòng chảy.** Với trường vận tốc $v$, $\oint_Cv\cdot dr$ là lưu thông quanh $C$. Lưu thông khác 0 quanh cánh máy bay là nguồn gốc lực nâng (định lý Kutta–Joukowski).

## Bài tập

**Cơ bản.**

1. $\int_Cy\,dx+x\,dy$ với $C$ là đoạn từ $(0,0)$ tới $(1,2)$.
2. $\oint_CF\cdot dr$ với $F=(x,y)$ trên đường tròn đơn vị.

<details markdown="1">
<summary>Đáp án</summary>

1. $r=(t,2t)$: $\int_0^1(2t+2t)\,dt=2$.
2. $F\cdot r\'=-\cos t\sin t+\sin t\cos t=0$: bằng 0. Lực hướng tâm vuông góc với chuyển động.

</details>

**Trung bình.**

3. $\oint_C(y\,dx-x\,dy)$ trên đường tròn đơn vị ngược chiều kim đồng hồ.
4. $\int_Cy^2\,dx+x\,dy$ dọc $y=x^2$ từ $(0,0)$ tới $(1,1)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $-\sin^2t-\cos^2t=-1$: tổng $-2\pi$.
4. $r=(t,t^2)$: $\int_0^1(t^4+2t^2)\,dt=\tfrac15+\tfrac23=\tfrac{13}{15}$.
{: start="3"}

</details>

**Nâng cao.**

5. Lực đàn hồi $F=-k\,r$. Chứng minh công từ $A$ tới $B$ dọc mọi đường là $-\tfrac k2\big(\lVert B\rVert^2-\lVert A\rVert^2\big)$.
6. Chứng minh $\big\lvert\int_CF\cdot dr\big\rvert\le M\cdot L$, với $M=\max_C\lVert F\rVert$ và $L$ là độ dài $C$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $F\cdot r\'=-k\,r\cdot r\'=-\tfrac k2\tfrac{d}{dt}\lVert r\rVert^2$; tích phân.
6. $\lvert F\cdot T\rvert\le\lVert F\rVert\le M$, nên $\lvert\int(F\cdot T)\,ds\rvert\le\int M\,ds=ML$.
{: start="5"}

</details>

**Luyện tập thêm (phong cách Demidovich).**

7. Tính $\int_C(x^2-2xy)\,dx+(y^2-2xy)\,dy$ dọc theo parabol $y=x^2$ từ $(-1,1)$ tới $(1,1)$.
8. Tính $\int_C y\,dx+z\,dy+x\,dz$ dọc theo đường xoắn ốc $r(t)=(\cos t,\sin t,t)$ từ $t=0$ tới $t=2\pi$.
9. Tính $\int_C(x+y)\,dx+(x-y)\,dy$ dọc đường gấp khúc $(0,0)\to(1,0)\to(1,1)$ và so sánh với đoạn thẳng $(0,0)\to(1,1)$.
10. Tính công của lực $F=(y^2,z^2,x^2)$ dọc đường cong xoắn $r(t)=(t,t^2,t^3)$ từ $(0,0,0)$ tới $(1,1,1)$.
11. Tính $\oint_C\dfrac{x\,dy-y\,dx}{x^2+4y^2}$ dọc elip $x^2+4y^2=4$ ngược chiều kim đồng hồ.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. Tham số $x=t, y=t^2$: $\int_{-1}^1\big((t^2-2t^3)+(t^4-2t^3)\cdot2t\big)\,dt=\int_{-1}^1(2t^5-4t^4+t^2)\,dt=-\dfrac{14}{15}$.
8. $\int_0^{2\pi}(-\sin^2 t+t\cos t+\cos t)\,dt=-\pi$.
9. Cả hai đường đều cho kết quả $1$, vì trường $F=(x+y,\ x-y)$ thoả mãn $P_y=1=Q_x$ (bảo toàn, hàm thế $\tfrac12 x^2+xy-\tfrac12 y^2$).
10. $\int_0^1(t^4+t^6\cdot2t+t^2\cdot3t^2)\,dt=\int_0^1(4t^4+2t^7)\,dt=\dfrac45+\dfrac14=\dfrac{21}{20}$.
11. Tham số $x=2\cos t$, $y=\sin t$ ($0\le t\le2\pi$): $x\,dy-y\,dx=2(\cos^2 t+\sin^2 t)\,dt=2\,dt$ và $x^2+4y^2=4$, nên $\int_0^{2\pi}\tfrac24\,dt=\pi$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\int_CF\cdot dr=\int_a^bF(r(t))\cdot r\'(t)\,dt=\int_CP\,dx+Q\,dy=\int_C(F\cdot T)\,ds$.
- Đổi chiều thì đổi dấu; đổi tham số cùng chiều thì không đổi.
- Nói chung tích phân phụ thuộc đường đi; trọng lực và lực đàn hồi là ngoại lệ.
- Lưu thông $\oint v\cdot dr$ đo độ xoáy của dòng chảy dọc một vòng.
</div>
