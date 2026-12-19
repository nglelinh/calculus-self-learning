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

- giải thích sự khác biệt căn bản giữa tích phân đường loại một (vô hướng) và loại hai (có hướng);
- tính công $\int_C F\cdot dr = \int_C P\,dx + Q\,dy$ dọc một đường cong có hướng;
- chứng minh định lý đổi chiều đường đi thì tích phân đổi dấu;
- nhận biết trường hợp công phụ thuộc vào hình dạng đường đi hay chỉ phụ thuộc hai đầu mút.

</div>

## 1. Bài toán mở đầu: Đi xuôi gió và đi ngược gió

Ở bài 14_02, khối lượng của một sợi dây thép không đổi dù bạn cân từ đầu A sang đầu B hay ngược lại. Nhưng trong thực tế, có những đại lượng mà **chiều đi** làm thay đổi hoàn toàn dấu của kết quả:
- Khi di chuyển từ $A$ đến $B$ ngược chiều trường lực, lực cản thực hiện công **âm**; khi quay từ $B$ về $A$ xuôi chiều trường lực, lực đẩy thực hiện công **dương**.
- Hơn nữa, nếu đi vòng vèo qua một thung lũng lặng gió hay đi thẳng qua đèo gió lộng, công cản tổng cộng có thể khác nhau.

**Câu hỏi:** Công của một trường lực biến thiên $F(x, y, z)$ dọc theo đường cong có hướng $C$ được định nghĩa như thế nào, và khi nào công đó phụ thuộc vào đường đi?

## 2. Trực giác và Định nghĩa: Cộng thành phần tiếp tuyến dọc đường

![Tích phân đường loại hai tính công dọc đường cong C]({{ site.baseurl }}/img/chapter14/14_03_line_integral_work.svg)
*Công nguyên tố $\mathbf{F}\cdot d\mathbf{r}$ chỉ giữ lại thành phần lực $\mathbf{F}$ chiếu dọc theo hướng chuyển động $d\mathbf{r}$.*

Chia đường cong có hướng $C$ từ $A$ đến $B$ thành các mẩu nhỏ $\Delta r_i \approx r'(t_i)\,\Delta t_i$. Trên mỗi mẩu nhỏ, chỉ có thành phần lực **dọc theo hướng chuyển động** mới sinh công:

$$\Delta W_i \approx F(r(t_i)) \cdot \Delta r_i = F(r(t_i)) \cdot r'(t_i)\,\Delta t_i.$$

<div class="textbook-definition" markdown="1">
**Định nghĩa (Tích phân đường loại hai).** Cho đường cong có hướng $C$ tham số hóa bởi $r:[a,b]\to\mathbb R^n$ (đi từ $r(a)$ tới $r(b)$) và trường vector liên tục $F$. **Tích phân đường loại hai** là

$$\int_C F\cdot dr = \int_a^b F(r(t))\cdot r'(t)\,dt.$$

Trong mặt phẳng, với $F=(P,Q)$, $r=(x(t),y(t))$, ta viết $\int_C P\,dx+Q\,dy = \int_a^b\big(P\,x'(t)+Q\,y'(t)\big)dt$.
</div>

**Liên hệ với tích phân loại một:** Đặt $T=r'/\lVert r'\rVert$ là vector tiếp tuyến đơn vị, khi đó $F\cdot r'\,dt=(F\cdot T)\lVert r'\rVert\,dt = (F\cdot T)\,ds$, nên $\int_C F\cdot dr = \int_C (F\cdot T)\,ds$.

### Video ngắn: Tích phân đường loại hai

{% include reel.html src="calc-1403-line-integral-vector.mp4" caption="Hiểu tích phân đường loại hai như công cơ học của trường vector F dọc theo đường cong định hướng C và sự đổi dấu khi đảo chiều đi (video có lời, khoảng 3 phút 8 giây)." %}

{% include reel.html src="calc-1403-line-integral-vector-work.mp4" subtitle="calc-1403-line-integral-vector-work.vtt" caption="Quy trình 3 bước tính tích phân đường loại hai, so sánh với loại một, ví dụ trường xoáy (−y, x), mẹo kiểm tra trường bảo toàn và 2 bẫy hay mất điểm (video có lời thuyết minh, khoảng 3 phút 3 giây)." %}

## 3. Tính chất định hướng và Chứng minh

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Đổi chiều thì đổi dấu).** Gọi $-C$ là đường cong $C$ đi theo chiều ngược lại. Khi đó $\int_{-C} F\cdot dr = -\int_C F\cdot dr$. Còn nếu đổi tham số hóa nhưng giữ nguyên chiều đi thì tích phân không đổi.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tham số hóa $-C$ bằng $\tilde r(u)=r(a+b-u)$, $u\in[a,b]$, nên $\tilde r'(u)=-r'(a+b-u)$. Đổi biến $t=a+b-u$:

$$\int_a^b F(\tilde r(u))\cdot\tilde r'(u)\,du = -\int_a^b F(r(a+b-u))\cdot r'(a+b-u)\,du = -\int_a^b F(r(t))\cdot r'(t)\,dt.$$

Nếu đổi tham số cùng chiều $t=\varphi(u)$ ($\varphi'>0$), phép đổi biến tương tự bài 14_02 (không có dấu trị tuyệt đối) cho cùng giá trị.
</div>

{% include interactive-frame.html path="interactives/chapter14/line-integral-work.html" title="Công dọc đường đi" description="Uốn đường đi giữa A và B; so trường bảo toàn với không bảo toàn." height="720px" %}

## 4. Khám phá: Khi nào đường đi khác nhau cho công khác nhau?

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lưu thông trên vòng kín).** Trường xoáy $F=(-y,x)$ dọc đường tròn đơn vị ngược chiều kim đồng hồ $r=(\cos t,\sin t)$: $F\cdot r'=\sin^2 t+\cos^2 t=1 \implies \oint_C F\cdot dr=2\pi \ne 0$. Lực luôn đẩy xuôi theo chiều chuyển động nên công quanh vòng kín dương.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phụ thuộc đường đi).** Tính công của $F=(x^2,xy)$ từ $(0,0)$ tới $(1,1)$ theo hai con đường:
- *Đoạn thẳng* $r=(t,t)$: $\int_0^1(t^2+t^2)\,dt=\tfrac23$.
- *Parabol* $r=(t,t^2)$, $r'=(1,2t)$: $\int_0^1(t^2+t\cdot t^2\cdot 2t)\,dt=\tfrac13+\tfrac25=\tfrac{11}{15}$.

Cùng điểm đầu và điểm cuối, nhưng công khác nhau ($\tfrac23 \ne \tfrac{11}{15}$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Trọng lực – không phụ thuộc đường đi).** $F=(0,0,-mg)$. Với **mọi** đường $r(t)$ nối điểm độ cao $h_1$ tới $h_2$: $F\cdot r'=-mg\,z'(t)$, nên công là $-mg(h_2-h_1)$, chỉ phụ thuộc độ cao đầu cuối. (Bài 14_04 sẽ trình bày đầy đủ điều kiện phân biệt hai loại trường này.)
</div>


**Ví dụ 4 (Cùng một đường cong, nhưng đi ngược chiều đổi dấu).** Cho $F(x, y) = (y^2, x)$ và đoạn thẳng $C$ nối từ $A(0, 0)$ đến $B(2, 4)$.

- **Bước 1 — Tham số hóa $C$ theo chiều $A \to B$:**
  $$r(t) = (2t, 4t), \qquad t \in [0, 1] \implies r'(t) = (2, 4).$$
- **Bước 2 — Tính $F(r(t))$ và tích vô hướng $F(r(t)) \cdot r'(t)$:**
  $$F(r(t)) = ((4t)^2, 2t) = (16t^2, 2t),$$
  $$F(r(t)) \cdot r'(t) = 16t^2 \cdot 2 + 2t \cdot 4 = 32t^2 + 8t.$$
- **Bước 3 — Tích phân theo $t$:**
  $$\int_C F \cdot dr = \int_0^1 (32t^2 + 8t)\,dt = \left[\frac{32}{3}t^3 + 4t^2\right]_0^1 = \frac{44}{3}.$$
- **Nhận xét về hướng:** Nếu đi ngược từ $B(2,4)$ về $A(0,0)$ dọc cùng đoạn thẳng đó ($-C$), công đổi dấu ngay thành $\int_{-C} F \cdot dr = -\frac{44}{3}$ — khác hẳn tích phân đường loại một (luôn giữ nguyên dấu).

**Ví dụ 5 (Tích phân dạng vi phân $\int_C P\,dx + Q\,dy$ trong $\mathbb{R}^2$).** Tính $I = \int_C (x\,y\,dx + x^2\,dy)$, với $C$ là cung parabol $y = x^2$ đi từ $(0, 0)$ đến $(2, 4)$.

- **Bước 1 — Tham số hóa tự nhiên theo $x$:**
  Chọn $x = t$, $y = t^2$ với $t$ chạy từ $0$ đến $2$. Khi đó $dx = dt$ và $dy = 2t\,dt$.
- **Bước 2 — Thay đồng thời cả $x, y$ lẫn $dx, dy$:**
  $$xy\,dx + x^2\,dy = (t \cdot t^2)\,dt + t^2(2t\,dt) = 3t^3\,dt.$$
- **Bước 3 — Tính tích phân:**
  $$I = \int_0^2 3t^3\,dt = \left[\frac{3}{4}t^4\right]_0^2 = \frac{3}{4}\cdot 16 = 12.$$
  *(Lưu ý kiểm tra chiều: vì $C$ đi từ $x=0$ đến $x=2$, cận dưới là $0$ và cận trên là $2$, không phụ thuộc việc cận trên lớn hơn hay nhỏ hơn cận dưới.)*

### Cạm bẫy thường gặp khi làm bài
- **Nhầm sang độ dài cung $ds$:** Tích phân đường **loại hai** $\int_C F \cdot dr = \int_a^b F(r(t)) \cdot r'(t)\,dt$ **không có** dấu chuẩn $\|r'(t)\|$ và **không** chia cho $\|r'(t)\|$.
- **Viết sai chiều cận $a, b$:** Luôn đặt $t = a$ ứng với **điểm đầu** và $t = b$ ứng với **điểm cuối** của đường định hướng $C$. Đôi khi $a > b$ hoàn toàn bình thường (ví dụ đi theo góc $\theta$ giảm từ $\pi$ về $0$).
- **Quên thay $dx, dy$ khi viết dạng vi phân:** Trong $\int_C P\,dx + Q\,dy$, sau khi chọn tham số $t$, phải đổi **tất cả** $x, y, z$ và **cả** $dx = x'(t)\,dt$, $dy = y'(t)\,dt$, $dz = z'(t)\,dt$.

## 5. Ứng dụng

**Vật lý: Lực không bảo toàn (Ma sát).** Lực ma sát luôn ngược chiều vận tốc ($F\cdot T=-\mu N$), nên công là $-\mu N\cdot(\text{độ dài đường đi})$. Đường đi càng dài càng tốn công, và công quanh một vòng kín luôn âm (khác $0$).

**Khí động học: Lưu thông của dòng chảy.** Với trường vận tốc $v$, tích phân $\oint_C v\cdot dr$ gọi là **lưu thông (circulation)** quanh đường kín $C$. Lưu thông khác $0$ quanh tiết diện cánh máy bay chính là nguồn gốc tạo ra lực nâng (định lý Kutta–Joukowski).

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int_C y\,dx+x\,dy$ với $C$ là đoạn thẳng từ $(0,0)$ tới $(1,2)$.
2. Tính $\oint_C F\cdot dr$ với $F=(x,y)$ trên đường tròn đơn vị.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $r=(t,2t)$: $\int_0^1(2t+2t)\,dt=2$.
2. $F\cdot r'=-\cos t\sin t+\sin t\cos t=0 \implies 0$ (lực hướng tâm luôn vuông góc với chuyển động tròn).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\oint_C(y\,dx-x\,dy)$ trên đường tròn đơn vị ngược chiều kim đồng hồ.
4. Tính $\int_C y^2\,dx+x\,dy$ dọc parabol $y=x^2$ từ $(0,0)$ tới $(1,1)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $-\sin^2 t-\cos^2 t=-1$: tổng $-2\pi$.
4. $r=(t,t^2)$: $\int_0^1(t^4+2t^2)\,dt=\tfrac15+\tfrac23=\tfrac{13}{15}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Cho lực đàn hồi $F=-k\,r$. Chứng minh công từ $A$ tới $B$ dọc mọi đường cong trơn đều bằng $-\tfrac k2\big(\lVert B\rVert^2-\lVert A\rVert^2\big)$.
6. Chứng minh bất đẳng thức ước lượng $\big\lvert\int_C F\cdot dr\big\rvert\le M\cdot L$, với $M=\max_C\lVert F\rVert$ và $L$ là độ dài đường cong $C$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $F\cdot r'=-k\,r\cdot r'=-\tfrac k2\tfrac{d}{dt}\lVert r\rVert^2$; lấy tích phân từ $a$ đến $b$.
6. $\lvert F\cdot T\rvert\le\lVert F\rVert\le M \implies \lvert\int_C(F\cdot T)\,ds\rvert\le\int_C M\,ds=ML$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. So sánh $\int_C (x^2+y^2)\,ds$ (loại một) và $\int_C (x\,dx + y\,dy)$ (loại hai) trên **cùng** đường tròn $x^2+y^2 = 1$: cái nào bằng $0$, cái nào khác $0$, và vì sao đổi chiều đường tròn chỉ làm đổi dấu một trong hai tích phân?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. $\int_C (x^2+y^2)\,ds = 2\pi$ (cộng đại lượng vô hướng dương dọc độ dài cung, không đổi khi đảo chiều). $\oint_C (x\,dx+y\,dy) = 0$ (lực hướng tâm vuông góc tiếp tuyến mọi nơi; nếu lấy trên nửa cung thì đổi dấu khi đảo chiều).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong bài tập 9 Demidovich bên dưới, hai đường đi khác nhau cho cùng kết quả $1$, còn ở Ví dụ 2 thì hai đường cho hai kết quả khác nhau. Hãy kiểm tra biểu thức $Q_x - P_y$ cho cả hai trường $F$ đó để nhận ra quy luật trước khi sang bài 14_04.
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tính $\int_C(x^2-2xy)\,dx+(y^2-2xy)\,dy$ dọc theo parabol $y=x^2$ từ $(-1,1)$ tới $(1,1)$.
10. Tính $\int_C y\,dx+z\,dy+x\,dz$ dọc theo đường xoắn ốc $r(t)=(\cos t,\sin t,t)$ từ $t=0$ tới $t=2\pi$.
11. Tính $\int_C(x+y)\,dx+(x-y)\,dy$ dọc đường gấp khúc $(0,0)\to(1,0)\to(1,1)$ và so sánh với đoạn thẳng $(0,0)\to(1,1)$.
12. Tính công của lực $F=(y^2,z^2,x^2)$ dọc đường cong xoắn $r(t)=(t,t^2,t^3)$ từ $(0,0,0)$ tới $(1,1,1)$.
13. Tính $\oint_C\dfrac{x\,dy-y\,dx}{x^2+4y^2}$ dọc elip $x^2+4y^2=4$ ngược chiều kim đồng hồ.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $-\dfrac{14}{15}$.
10. $-\pi$.
11. Cả hai đều bằng $1$ ($P_y=1=Q_x$).
12. $\dfrac{21}{20}$.
13. $\pi$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tích phân loại hai:** $\int_C F\cdot dr=\int_a^b F(r(t))\cdot r'(t)\,dt=\int_C P\,dx+Q\,dy=\int_C(F\cdot T)\,ds$.
- **Định hướng:** đổi chiều đường đi thì đổi dấu; đổi tham số cùng chiều thì giữ nguyên giá trị.
- Nói chung công phụ thuộc đường đi; các trường như trọng lực, lực đàn hồi là ngoại lệ (trường bảo toàn).
</div>
