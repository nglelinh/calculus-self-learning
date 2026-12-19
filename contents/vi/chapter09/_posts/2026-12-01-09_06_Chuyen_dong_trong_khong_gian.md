---
layout: post
title: "Chuyển động trong không gian"
chapter: '09'
order: 6
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Vận tốc, tốc độ, gia tốc; vector tiếp tuyến và pháp tuyến đơn vị; độ cong; thành phần tiếp tuyến và pháp tuyến của gia tốc; chuyển động ném xiên và quỹ đạo vệ tinh."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính vận tốc, tốc độ, gia tốc và dựng các vector đơn vị $\mathbf{T}, \mathbf{N}$ của chuyển động $\mathbf{r}(t)$;
- hiểu bản chất hình học và tính được độ cong $\kappa$ của đường cong phẳng và đường cong không gian;
- phân tách gia tốc thành thành phần tiếp tuyến $a_T$ (đổi tốc độ) và pháp tuyến $a_N$ (đổi hướng);
- vận dụng phân tách gia tốc để giải bài toán ném xiên, quỹ đạo vệ tinh và thiết kế khúc cua an toàn.

</div>

## 1. Bài toán mở đầu: Điều gì thực sự xảy ra ở khúc cua?

Hãy tưởng tượng bạn đang lái xe ô tô với tốc độ $72\text{ km/h}$ ($20\text{ m/s}$) đi vào một khúc cua tròn bán kính $100\text{ m}$. Dù đồng hồ tốc độ đứng yên ở $72\text{ km/h}$, bạn vẫn cảm thấy một lực đẩy ngang rất mạnh ép mình vào thành cửa xe. Theo định luật II Newton $\mathbf{F} = m\mathbf{a}$, đã có lực ngang nghĩa là phải có **gia tốc**—ngay cả khi tốc độ không đổi!

Và nếu kỹ sư đường bộ nối thẳng tắp một đoạn đường thẳng vào ngay cung tròn bán kính $100\text{ m}$, tại điểm nối, hành khách sẽ bị một cú "giật" ngang đột ngột cực kỳ khó chịu. Tại sao vậy? Và vì sao vệ tinh bay quanh Trái Đất với tốc độ không đổi lại luôn rơi tự do mà không bao giờ chạm đất?

Câu trả lời nằm ở việc **tách gia tốc $\mathbf{a}$ thành hai thành phần vuông góc**: phần dọc theo đường đi làm thay đổi **tốc độ**, và phần vuông góc với đường đi làm bẻ cong **hướng** chuyển động.

## 2. Trực giác hình học: Khung $\mathbf{T}, \mathbf{N}$ và Độ cong

![Vector tiếp tuyến đơn vị T và pháp tuyến N trên quỹ đạo cong]({{ site.baseurl }}/img/chapter09/09_06_space_motion_frenet.svg)
*Gia tốc chuyển động phân tách thành thành phần tiếp tuyến dọc theo $\mathbf{T}$ (đổi tốc độ) và thành phần pháp tuyến dọc theo $\mathbf{N}$ (bẻ cong quỹ đạo, $a_N = \kappa v^2$).*

Xét chất điểm chuyển động theo quỹ đạo $\mathbf{r}(t)$ trong $\mathbb{R}^3$. Khi $t$ thay đổi, tại mỗi vị trí trên đường cong ta gắn một hệ trục di động gồm hai vector đơn vị trực giao với nhau:
- **Vector tiếp tuyến đơn vị $\mathbf{T}(t)$:** chỉ đúng hướng đang đi tới của chất điểm.
- **Vector pháp tuyến chính đơn vị $\mathbf{N}(t)$:** vì $\lVert\mathbf{T}(t)\rVert = 1$ không đổi nên theo bài 09_03, $\mathbf{T}'(t) \perp \mathbf{T}(t)$. Chuẩn hóa $\mathbf{T}'(t)$ cho $\mathbf{N}(t)$—mũi tên luôn **chỉ vào phía lõm** nơi đường cong đang uốn vào!

Để đo xem đường cong "gắt" hay "thoai thoải" đến mức nào, ta không thể dùng $\lVert\mathbf{T}'(t)\rVert$ trực tiếp vì nó phụ thuộc vào tốc độ chạy nhanh hay chậm. Thay vào đó, ta đo tốc độ quay của $\mathbf{T}$ theo **độ dài cung $s$** (tức đi với tốc độ chuẩn $1\text{ m/s}$): đại lượng đó chính là **độ cong $\kappa$**.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vận tốc, Gia tốc, Khung $\mathbf{T}, \mathbf{N}$ và Độ cong).** Với hàm vị trí $\mathbf{r}(t)$ khả vi hai lần:
- **Vận tốc:** $\mathbf{v}(t) = \mathbf{r}'(t)$; **tốc độ:** $v = \lVert\mathbf{v}(t)\rVert = \dfrac{ds}{dt}$; **gia tốc:** $\mathbf{a}(t) = \mathbf{r}''(t)$.
- Khi $\mathbf{v} \ne \mathbf{0}$: **vector tiếp tuyến đơn vị** $\mathbf{T} = \dfrac{\mathbf{v}}{\lVert\mathbf{v}\rVert}$; và khi $\mathbf{T}' \ne \mathbf{0}$: **vector pháp tuyến đơn vị** $\mathbf{N} = \dfrac{\mathbf{T}'}{\lVert\mathbf{T}'\rVert}$.
- **Độ cong** là tốc độ thay đổi hướng của tiếp tuyến theo độ dài cung $s$:
  $$\kappa = \left\lVert\frac{d\mathbf{T}}{ds}\right\rVert.$$
  Nghịch đảo $R = \dfrac{1}{\kappa}$ (khi $\kappa > 0$) gọi là **bán kính cong** (bán kính của đường tròn bám sát đường cong nhất tại điểm đó).
</div>

### Video ngắn: Chuyển động trong không gian và độ cong quỹ đạo

{% include reel.html src="calc-0906-space-motion-curvature.mp4" caption="Khung động Frenet T, N trượt theo quỹ đạo, độ cong kappa và đường tròn mật tiếp, phân tách gia tốc thành thành phần tiếp tuyến a_T và hướng tâm a_N = kappa v², cùng đường xoắn ốc 3D (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0906-frenet-curvature-accel.mp4" caption="Chuyên sâu: Khung động trực chuẩn Frenet–Serret (T, N, B), công thức tính độ cong nhanh κ(t), mặt phẳng mật tiếp, tách gia tốc tiếp tuyến–pháp tuyến và thiết kế đường cao tốc (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Bản chất toán học: Phân tách gia tốc $a_T$ và $a_N$

Việc tính $\kappa$ trực tiếp theo tham số độ dài cung $s$ thường rất cồng kềnh. Định lý dưới đây vừa giải thích cấu trúc vật lý của gia tốc $\mathbf{a}$, vừa cho công thức tính $\kappa, a_T, a_N$ trực tiếp từ $\mathbf{r}'(t)$ và $\mathbf{r}''(t)$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân tách gia tốc và công thức độ cong).** Với chuyển động trơn $\mathbf{r}(t)$:

$$\mathbf{a} = a_T\,\mathbf{T} + a_N\,\mathbf{N} = \frac{d\lVert\mathbf{v}\rVert}{dt}\,\mathbf{T} + \kappa\lVert\mathbf{v}\rVert^2\,\mathbf{N}, \qquad \kappa = \frac{\lVert\mathbf{r}'\times\mathbf{r}''\rVert}{\lVert\mathbf{r}'\rVert^3}.$$

Do đó hai thành phần của gia tốc tính trực tiếp bằng:

$$a_T = \frac{d\lVert\mathbf{v}\rVert}{dt} = \frac{\mathbf{v}\cdot\mathbf{a}}{\lVert\mathbf{v}\rVert}, \qquad a_N = \kappa\lVert\mathbf{v}\rVert^2 = \frac{\lVert\mathbf{v}\times\mathbf{a}\rVert}{\lVert\mathbf{v}\rVert}.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết vận tốc dưới dạng tích độ dài và hướng: $\mathbf{v} = \lVert\mathbf{v}\rVert\,\mathbf{T}$. Lấy đạo hàm hai vế theo $t$ bằng quy tắc tích:

$$\mathbf{a} = \mathbf{v}' = \frac{d\lVert\mathbf{v}\rVert}{dt}\,\mathbf{T} + \lVert\mathbf{v}\rVert\,\mathbf{T}'.$$

Theo quy tắc dây chuyền, $\mathbf{T}' = \dfrac{d\mathbf{T}}{ds}\dfrac{ds}{dt} = \dfrac{d\mathbf{T}}{ds}\lVert\mathbf{v}\rVert$. Vì $\mathbf{N}$ là vector đơn vị cùng hướng với $\mathbf{T}'$ (nên cùng hướng với $\dfrac{d\mathbf{T}}{ds}$) và độ dài của $\dfrac{d\mathbf{T}}{ds}$ bằng $\kappa$, ta có $\dfrac{d\mathbf{T}}{ds} = \kappa\mathbf{N}$. Suy ra $\mathbf{T}' = \kappa\lVert\mathbf{v}\rVert\mathbf{N}$. Thay vào biểu thức $\mathbf{a}$ thu được:

$$\mathbf{a} = \frac{d\lVert\mathbf{v}\rVert}{dt}\,\mathbf{T} + \kappa\lVert\mathbf{v}\rVert^2\,\mathbf{N}.$$

Bây giờ, lấy tích vô hướng với $\mathbf{v} = \lVert\mathbf{v}\rVert\mathbf{T}$ (nhớ $\mathbf{T}\cdot\mathbf{T}=1$ và $\mathbf{T}\cdot\mathbf{N}=0$): $\mathbf{v}\cdot\mathbf{a} = \lVert\mathbf{v}\rVert\, a_T \implies a_T = \dfrac{\mathbf{v}\cdot\mathbf{a}}{\lVert\mathbf{v}\rVert}$.

Tương tự, lấy tích có hướng với $\mathbf{v} = \lVert\mathbf{v}\rVert\mathbf{T}$ (nhớ $\mathbf{T}\times\mathbf{T}=\mathbf{0}$): $\mathbf{v}\times\mathbf{a} = \kappa\lVert\mathbf{v}\rVert^3(\mathbf{T}\times\mathbf{N})$. Vì $\mathbf{T}$ và $\mathbf{N}$ vuông góc và đều có độ dài $1$, nên $\lVert\mathbf{T}\times\mathbf{N}\rVert = 1$. Lấy độ dài hai vế được $\lVert\mathbf{v}\times\mathbf{a}\rVert = \kappa\lVert\mathbf{v}\rVert^3$, cho cả công thức $\kappa$ lẫn $a_N = \kappa\lVert\mathbf{v}\rVert^2 = \dfrac{\lVert\mathbf{v}\times\mathbf{a}\rVert}{\lVert\mathbf{v}\rVert}$.
</div>

**Điểm cần lưu ý:**
- Thành phần pháp tuyến $a_N = \kappa v^2$ tỷ lệ với **bình phương tốc độ** $v^2$: nếu bạn chạy vào cùng một khúc cua với tốc độ tăng gấp đôi, gia tốc ngang (và lực ma sát cần để xe không trượt) tăng gấp **4 lần**!
- Với đồ thị phẳng $y = f(x)$ (coi như đường cong không gian $\mathbf{r}(t) = (t, f(t), 0)$), công thức Định lý 1 rút gọn thành:
  $$\kappa(x) = \frac{\lvert f''(x)\rvert}{\bigl(1 + f'(x)^2\bigr)^{3/2}}.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đường tròn và Đường xoắn).**
- Đường tròn bán kính $R$: $\mathbf{r}(t) = (R\cos t, R\sin t, 0)$. Ta có $\lVert\mathbf{r}'\rVert = R$ và $\lVert\mathbf{r}'\times\mathbf{r}''\rVert = R^2$, nên $\kappa = \dfrac{R^2}{R^3} = \dfrac{1}{R}$: đường tròn bán kính càng nhỏ thì uốn cong càng gắt!
- Đường xoắn ốc $\mathbf{r}(t) = (\cos t, \sin t, t)$: $\mathbf{r}'\times\mathbf{r}'' = (-\sin t,\cos t,1)\times(-\cos t,-\sin t,0) = (\sin t, -\cos t, 1)$ có độ dài $\sqrt{2}$, còn $\lVert\mathbf{r}'\rVert = \sqrt{2}$, nên $\kappa = \dfrac{\sqrt{2}}{(\sqrt{2})^3} = \dfrac{1}{2}$ (nhỏ hơn độ cong $1$ của đường tròn đáy vì đường xoắn được "kéo dãn" theo chiều cao $z$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phân tách gia tốc).** Xét chuyển động $\mathbf{r}(t) = (t, t^2, 0)$ tại $t = 1$:

Ta có $\mathbf{v} = (1, 2, 0)$, $\mathbf{a} = (0, 2, 0)$, $\lVert\mathbf{v}\rVert = \sqrt{5}$, và $\mathbf{v}\times\mathbf{a} = (0, 0, 2)$. Vậy:

$$\kappa = \frac{2}{5^{3/2}} \approx 0.179, \qquad a_T = \frac{\mathbf{v}\cdot\mathbf{a}}{\lVert\mathbf{v}\rVert} = \frac{4}{\sqrt{5}} \approx 1.789, \qquad a_N = \frac{\lVert\mathbf{v}\times\mathbf{a}\rVert}{\lVert\mathbf{v}\rVert} = \frac{2}{\sqrt{5}} \approx 0.894.$$

Kiểm tra bằng định lý Pythagore: $a_T^2 + a_N^2 = \tfrac{16}{5} + \tfrac{4}{5} = 4 = \lVert\mathbf{a}\rVert^2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chuyển động ném xiên).** Bỏ qua sức cản không khí, một vật ném từ gốc $O$ với tốc độ đầu $v_0$ và góc nâng $\alpha$ chịu gia tốc trọng trường không đổi $\mathbf{a}(t) = (0, -g)$. Tích phân hai lần với điều kiện $\mathbf{v}(0) = (v_0\cos\alpha, v_0\sin\alpha)$ và $\mathbf{r}(0) = (0, 0)$ thu được:

$$\mathbf{r}(t) = \left(v_0\cos\alpha\,t,\ v_0\sin\alpha\,t - \frac{1}{2}gt^2\right).$$

Vật chạm đất khi $y(t) = 0 \implies t = \dfrac{2v_0\sin\alpha}{g}$, đạt tầm xa $x = \dfrac{v_0^2\sin(2\alpha)}{g}$, lớn nhất khi $\alpha = 45^\circ$. Với $v_0 = 20\text{ m/s}$, $g = 9.8\text{ m/s}^2$: tầm xa tối đa là $\dfrac{400}{9.8} \approx 40.8\text{ m}$.
</div>

## 4. Thí nghiệm hình học và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Theo dõi $a_T, a_N, \kappa$ dọc theo parabol $\mathbf{r}(t) = (t, t^2, 0)$).** Ở đây gia tốc toàn phần không đổi $\mathbf{a} = (0, 2, 0)$ ($\lVert\mathbf{a}\rVert = 2$), nhưng cách nó chia cho $a_T$ và $a_N$ thay đổi liên tục theo $t$:

| Thời điểm $t$ | Tốc độ $\sqrt{1+4t^2}$ | $a_T = \dfrac{4t}{\sqrt{1+4t^2}}$ | $a_N = \dfrac{2}{\sqrt{1+4t^2}}$ | Độ cong $\kappa = \dfrac{2}{(1+4t^2)^{3/2}}$ |
|---|---|---|---|---|
| $0$ | $1$ | $0$ | $2$ | $2$ |
| $0.5$ | $\sqrt{2} \approx 1.414$ | $\sqrt{2} \approx 1.414$ | $\sqrt{2} \approx 1.414$ | $\tfrac{1}{\sqrt{2}} \approx 0.707$ |
| $1$ | $\sqrt{5} \approx 2.236$ | $\tfrac{4}{\sqrt{5}} \approx 1.789$ | $\tfrac{2}{\sqrt{5}} \approx 0.894$ | $\tfrac{2}{5\sqrt{5}} \approx 0.179$ |
| $2$ | $\sqrt{17} \approx 4.123$ | $\tfrac{8}{\sqrt{17}} \approx 1.940$ | $\tfrac{2}{\sqrt{17}} \approx 0.485$ | $\tfrac{2}{17\sqrt{17}} \approx 0.029$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau:
1. Tại đỉnh parabol ($t = 0$), tại sao $a_T = 0$ và toàn bộ gia tốc dồn hết vào $a_N$?
2. Khi $t$ tăng lớn ($t = 2$ trở đi), $a_T$ và $a_N$ biến đổi ra sao, và điều đó phản ánh hình dáng nhánh parabol như thế nào?
3. Ở thời điểm nào trên bảng thì hai thành phần $a_T$ và $a_N$ bằng nhau?
4. Tổng $a_T^2 + a_N^2$ ở mỗi hàng bằng bao nhiêu?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Tại đáy $t = 0$, chất điểm chuyển động ngang với $\mathbf{v} = (1,0,0)$ vuông góc hoàn toàn với gia tốc $\mathbf{a} = (0,2,0)$. Vì tốc độ đạt cực tiểu tại đáy ($d\lVert\mathbf{v}\rVert/dt = 0$) nên $a_T = 0$; toàn bộ gia tốc dùng để bẻ cong đường đi tại chỗ uốn gắt nhất ($\kappa = 2$ đạt cực đại).
2. Khi $t$ lớn, đường parabol dốc đứng gần như thẳng, độ cong $\kappa \to 0$, nên gia tốc chủ yếu dồn vào việc tăng tốc độ ($a_T \to 2$), còn thành phần bẻ hướng $a_N \to 0$.
3. Tại $t = 0.5$, cả $a_T$ và $a_N$ đều bằng $\sqrt{2}$ (khi đó $\mathbf{v} = (1, 1, 0)$ hợp với $\mathbf{a} = (0, 2, 0)$ góc $45^\circ$).
4. Luôn bằng $a_T^2 + a_N^2 = \dfrac{16t^2 + 4}{1 + 4t^2} = 4 = \lVert\mathbf{a}\rVert^2$.

</details>
</div>

{% include interactive-frame.html path="interactives/chapter09/motion-in-space.html" title="Vận tốc và gia tốc" description="Gia tốc tách thành phần tiếp tuyến và pháp tuyến." height="700px" %}

## 5. Ứng dụng

Phân tách gia tốc thành $a_T$ và $a_N$ là công cụ không thể thiếu trong vật lý thiên văn và thiết kế hạ tầng giao thông.

### Nhóm A – Vật lý thiên văn: Quỹ đạo vệ tinh

- **Tại sao vệ tinh không rơi xuống đất?** Một vệ tinh chuyển động tròn đều trên quỹ đạo bán kính $r$ với tốc độ $v$ không đổi có $a_T = 0$ và gia tốc hướng tâm $a_N = \dfrac{v^2}{r}$. Lực hấp dẫn của Trái Đất cung cấp đúng gia tốc này:
  $$\frac{v^2}{r} = \frac{GM}{r^2} \implies v = \sqrt{\frac{GM}{r}}.$$
  Với $GM = 3.986\times 10^{14}\text{ m}^3/\text{s}^2$ và độ cao $400\text{ km}$ (tức $r = 6371 + 400 = 6771\text{ km}$), ta tính được $v \approx 7.67\text{ km/s}$ và chu kỳ quay một vòng khoảng $92$ phút—khớp chính xác với Trạm Vũ trụ Quốc tế (ISS).

### Nhóm B – Kỹ thuật giao thông: Khúc cua và đường cong chuyển tiếp

- **Tránh cú giật ở khúc cua:** Xe chạy $72\text{ km/h}$ ($20\text{ m/s}$) qua khúc cua bán kính $100\text{ m}$ chịu gia tốc pháp tuyến $a_N = \dfrac{20^2}{100} = 4\text{ m/s}^2 \approx 0.41g$. Nếu đường thẳng ($\kappa = 0$) nối trực tiếp vào cung tròn ($\kappa = \tfrac{1}{100}$), độ cong bị nhảy bậc đột ngột khiến $a_N$ nhảy từ $0$ lên $4\text{ m/s}^2$ tức thì—hành khách bị giật mạnh và xe dễ mất lái. Để khắc phục, kỹ sư cầu đường chèn thêm **đường cong chuyển tiếp Clothoid** (xoắn ốc Euler), có độ cong $\kappa(s)$ tăng *tuyến tính* từ $0$ lên $\tfrac{1}{R}$ theo độ dài cung $s$, giúp lực ngang tăng êm ái và người lái xoay vô-lăng đều tay.

## 6. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá, kèm phần Bài tập tổng hợp Demidovich (Chương 9).

**Tầng 1 – Tính toán (Computational).**

1. Cho $\mathbf{r}=(t,t^2,t^3)$. Tính vận tốc, tốc độ, gia tốc tại $t=1$.
2. Tính độ cong của $y=\sin x$ tại $x=\tfrac\pi2$ và tại $x=0$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\mathbf{v}=(1,2,3)$, tốc độ $\sqrt{14}$, $\mathbf{a}=(0,2,6)$.
2. Tại $\tfrac\pi2$: $f'=0$, $\lvert f''\rvert=1$, $\kappa=1$. Tại $0$: $f''=0$, $\kappa=0$ (điểm uốn).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Với chuyển động ở câu 1 tại $t=1$, tính $\kappa$, $a_T$, $a_N$.
4. Ném vật với $v_0=20$ m/s. Góc ném nào cho tầm xa $30$ m?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\mathbf{v}\times\mathbf{a}=(6,-6,2)$, độ dài $\sqrt{76}$. $\kappa=\tfrac{\sqrt{76}}{14^{3/2}}\approx0.166$, $a_T=\tfrac{22}{\sqrt{14}}\approx5.88$, $a_N=\tfrac{\sqrt{76}}{\sqrt{14}}\approx2.33$.
4. $\sin2\alpha=\tfrac{30\cdot9.8}{400}=0.735$: $\alpha\approx23.7^\circ$ hoặc $66.3^\circ$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh chuyển động có tốc độ không đổi thì gia tốc vuông góc với vận tốc.
6. Tính độ cong của đường xoắn $(a\cos t,a\sin t,bt)$ và giải thích hai trường hợp giới hạn $b=0$ và $a\to0$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đạo hàm $\mathbf{v}\cdot\mathbf{v}=c$: $2\,\mathbf{v}\cdot\mathbf{a}=0$. Đây cũng là $a_T=0$ trong Định lý 1.
6. $\kappa=\tfrac{a}{a^2+b^2}$. Khi $b=0$: đường tròn, $\kappa=\tfrac1a$. Khi $a\to0$: đường xoắn duỗi thành đường thẳng, $\kappa\to0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Xét hai xe chạy qua cùng một khúc cua bán kính $R = 50\text{ m}$: xe A chạy đều $10\text{ m/s}$, xe B đang chạy $20\text{ m/s}$ và đạp phanh làm giảm tốc đều $3\text{ m/s}^2$. Xe nào chịu tổng gia tốc $\lVert\mathbf{a}\rVert$ lớn hơn? (Hãy tính cả $a_T$ và $a_N$ để so sánh.)
8. *(Tư duy phản biện)* Một bạn phát biểu: "Tại điểm mà gia tốc $\mathbf{a}(t) = \mathbf{0}$, tốc độ chắc chắn không đổi; và ngược lại, nếu tốc độ không đổi thì gia tốc phải bằng $\mathbf{0}$." Nửa nào của phát biểu đúng, nửa nào sai? Cho phản ví dụ.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Xe A: $a_T = 0, a_N = \frac{10^2}{50} = 2\text{ m/s}^2 \implies \lVert\mathbf{a}_A\rVert = 2\text{ m/s}^2$. Xe B: $a_T = -3\text{ m/s}^2, a_N = \frac{20^2}{50} = 8\text{ m/s}^2 \implies \lVert\mathbf{a}_B\rVert = \sqrt{(-3)^2 + 8^2} = \sqrt{73} \approx 8.54\text{ m/s}^2$ (lớn hơn gấp $4$ lần!).
8. Nửa đầu **đúng** ($\mathbf{a} = \mathbf{0} \implies a_T = 0 \implies d\lVert\mathbf{v}\rVert/dt = 0$). Nửa sau **sai**: chuyển động tròn đều có tốc độ không đổi ($a_T = 0$) nhưng $a_N = v^2/R \ne 0$, nên $\mathbf{a} \ne \mathbf{0}$ (gia tốc hướng vào tâm).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Bộ đôi $(\mathbf{T}, \mathbf{N})$ mới chỉ mô tả độ uốn của đường cong trong mặt phẳng mật tiếp. Trong không gian 3D, đường cong còn có thể "xoắn" ra khỏi mặt phẳng đó (như đường xoắn ốc). Hãy tìm hiểu **vector binormal** $\mathbf{B} = \mathbf{T}\times\mathbf{N}$, **độ xoắn (torsion) $\tau$** và hệ phương trình **Frenet–Serret** mô tả trọn vẹn hình học của mọi đường cong 3D!
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Hệ công thức Frenet–Serret: $\dfrac{d\mathbf{T}}{ds} = \kappa\mathbf{N}$, $\dfrac{d\mathbf{N}}{ds} = -\kappa\mathbf{T} + \tau\mathbf{B}$, $\dfrac{d\mathbf{B}}{ds} = -\tau\mathbf{N}$. Đường cong nằm trọn trong một mặt phẳng khi và chỉ khi độ xoắn $\tau \equiv 0$.
{: start="9"}

</details>

## Bài tập tổng hợp Demidovich (Chương 9)

Tuyển chọn $10$ bài tập Hình học giải tích không gian và Đường cong tham số từ Demidovich (Chương 3, §5 & Chương 6):

1. Cho $\vec{a} = (1, -2, 2)$ và $\vec{b} = (2, 1, -2)$. Tính $\vec{a}\cdot\vec{b}$ và $\vec{a}\times\vec{b}$.
2. Viết phương trình mặt phẳng qua $M(1, 2, 3)$ và vuông góc với $\vec{n} = (2, -1, 4)$.
3. Tìm khoảng cách từ gốc toạ độ $O$ tới mặt phẳng $2x - 2y + z - 9 = 0$.
4. Tìm vector tiếp tuyến đơn vị $\vec{T}(t)$ của đường xoắn ốc $\vec{r}(t) = (a\cos t, a\sin t, bt)$.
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
- **Khung chuyển động $\{\mathbf{T}, \mathbf{N}\}$:** $\mathbf{T} = \frac{\mathbf{v}}{\lVert\mathbf{v}\rVert}$ chỉ hướng đi tới; $\mathbf{N} = \frac{\mathbf{T}'}{\lVert\mathbf{T}'\rVert}$ vuông góc với $\mathbf{T}$ và chỉ về phía đường cong uốn vào.
- **Độ cong:** $\kappa = \left\lVert\frac{d\mathbf{T}}{ds}\right\rVert = \frac{\lVert\mathbf{r}'\times\mathbf{r}''\rVert}{\lVert\mathbf{r}'\rVert^3}$; đường tròn bán kính $R$ có $\kappa = \frac{1}{R}$.
- **Phân tách gia tốc:** $\mathbf{a} = a_T\mathbf{T} + a_N\mathbf{N}$, trong đó $a_T = \frac{d\lVert\mathbf{v}\rVert}{dt} = \frac{\mathbf{v}\cdot\mathbf{a}}{\lVert\mathbf{v}\rVert}$ làm đổi **tốc độ**, còn $a_N = \kappa\lVert\mathbf{v}\rVert^2 = \frac{\lVert\mathbf{v}\times\mathbf{a}\rVert}{\lVert\mathbf{v}\rVert}$ làm đổi **hướng**.
- **Ứng dụng:** ném xiên, tốc độ quỹ đạo vệ tinh $v = \sqrt{GM/r}$, thiết kế khúc cua với đường cong chuyển tiếp Clothoid.
</div>
