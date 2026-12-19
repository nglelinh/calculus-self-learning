---
layout: post
title: "Tọa độ cực, trụ, cầu"
chapter: '09'
order: 4
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Toạ độ cực và đường cong cực (đường tròn, cardioid, hoa hồng); diện tích trong toạ độ cực; toạ độ trụ và toạ độ cầu, khoảng cách trên mặt Trái Đất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- chuyển đổi chính xác giữa tọa độ Descartes và tọa độ cực (kể cả chọn góc phần tư);
- vẽ phác các đường cong cực quen thuộc (đường tròn, cardioid, hoa hồng, xoắn ốc);
- chứng minh và tính diện tích miền giới hạn bởi đường cong cực bằng $\tfrac12\int r^2\,d\theta$;
- chuyển đổi giữa tọa độ Descartes, trụ và cầu, nhận dạng mặt cơ bản trong mỗi hệ và tính khoảng cách trên mặt cầu Trái Đất.

</div>

## 1. Bài toán mở đầu: Chọn hệ lưới cho bài toán

Một trạm radar hàng hải quét thấy một con tàu cách trạm $12\text{ km}$ ở góc phương vị $120^\circ$; một chiếc máy bay bay ở độ cao $10\text{ km}$ quanh sân bay theo quỹ đạo tròn bán kính $5\text{ km}$; và một vệ tinh GPS xác định vị trí trên Trái Đất bằng vĩ độ, kinh độ và bán kính $R = 6371\text{ km}$.

Nếu ép cả ba bài toán vào hệ lưới vuông Descartes $(x, y, z)$, các phương trình lập tức trở nên cồng kềnh với căn thức và bình phương ($x^2 + y^2 = 25$, $x^2 + y^2 + z^2 = R^2$). Ngược lại, một hệ tọa độ phù hợp với **tính đối xứng tròn hoặc cầu** sẽ làm bài toán nhẹ đi gấp bội: đường tròn $x^2 + y^2 = 4$ chỉ còn là $r = 2$, mặt cầu chỉ là $\rho = R$. Hơn nữa, ở Chương 13, chính các hệ tọa độ này sẽ giúp ta tính những tích phân bội tưởng chừng bất khả thi.

## 2. Trực giác hình học: Lưới cực và các đường cong cực

![Đường cong cực cardioid r = 1 + cos theta]({{ site.baseurl }}/img/chapter09/09_04_polar_cyl_sph.svg)
*Đường cong hình tim (cardioid) $r = 1 + \cos\theta$ biểu diễn tự nhiên trong hệ tọa độ cực $(r, \theta)$.*

Thay vì đi sang phải $x$ bước rồi đi lên $y$ bước, **tọa độ cực** xác định vị trí điểm $P$ bằng **khoảng cách** $r$ từ gốc cực $O$ và **góc quay** $\theta$ tính từ tia $Ox$ dương (ngược chiều kim đồng hồ).

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tọa độ cực).** Điểm $P$ có tọa độ cực $(r, \theta)$ liên hệ với tọa độ Descartes $(x, y)$ qua:

$$x = r\cos\theta, \quad y = r\sin\theta; \qquad r^2 = x^2 + y^2, \quad \tan\theta = \frac{y}{x}\ (x \ne 0).$$
</div>

**Lưu ý quan trọng khi đổi từ $(x,y)$ sang $(r,\theta)$:**
- Công thức $\theta = \arctan(y/x)$ chỉ trả về góc trong $(-\tfrac{\pi}{2}, \tfrac{\pi}{2})$ (góc phần tư I và IV), nên bạn **phải kiểm tra dấu của $x, y$** để chọn góc phần tư (trong lập trình, hàm `atan2(y, x)` tự động làm việc này).
- Khác với Descartes, tọa độ cực **không duy nhất**: cùng một điểm có thể viết là $(r, \theta)$, $(r, \theta + 2\pi k)$, hoặc $(-r, \theta + \pi)$ (nếu cho phép $r < 0$: quay tới tia $\theta + \pi$ rồi lùi ngược lại $r$ đơn vị).

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
- Điểm $(-1, \sqrt{3})$ có $r = \sqrt{(-1)^2 + (\sqrt{3})^2} = 2$. Vì $x = -1 < 0$ và $y = \sqrt{3} > 0$, điểm nằm ở góc phần tư thứ II, nên $\theta = \tfrac{2\pi}{3}$ (không phải $-\tfrac{\pi}{3}$).
- Phương trình cực $r = 2\cos\theta$: nhân hai vế với $r$ được $r^2 = 2r\cos\theta \iff x^2 + y^2 = 2x \iff (x-1)^2 + y^2 = 1$, đó là đường tròn tâm $(1, 0)$ bán kính $1$.
</div>

**Một số đường cong cực kinh điển:**
- $r = a$: đường tròn tâm gốc bán kính $\lvert a\rvert$; $\theta = \alpha$: đường thẳng qua gốc.
- $r = 1 + \cos\theta$: **đường tim (cardioid)**, đi qua gốc khi $\theta = \pi$.
- $r = \cos(k\theta)$: **đường hoa hồng**, có $k$ cánh nếu $k$ lẻ và $2k$ cánh nếu $k$ chẵn.
- $r = e^{a\theta}$: **xoắn ốc logarit** (hình dạng vỏ ốc anh vũ, cánh tay thiên hà xoắn).

## 3. Bản chất toán học: Diện tích và độ dài cung trong tọa độ cực

Tại sao diện tích miền giới hạn bởi đường cong cực $r = f(\theta)$ trên $[\alpha, \beta]$ lại là $\dfrac{1}{2}\int_\alpha^\beta r^2\,d\theta$, chứ không phải $\int_\alpha^\beta r\,d\theta$?

Bởi khi chia $[a, b]$ trong tọa độ Descartes, mỗi mảnh con là một **hình chữ nhật** rộng $\Delta x$, cao $y$. Còn trong tọa độ cực, khi chia góc $[\alpha, \beta]$ thành các góc nhỏ $\Delta\theta_i$, mỗi mảnh con không phải hình chữ nhật mà là một **hình quạt tròn** bán kính $r = f(\theta_i^*)$! Một hình quạt góc $\Delta\theta$ chiếm tỷ lệ $\dfrac{\Delta\theta}{2\pi}$ của cả hình tròn diện tích $\pi r^2$, nên diện tích của nó là $\dfrac{\Delta\theta}{2\pi}\cdot \pi r^2 = \dfrac{1}{2}r^2\Delta\theta$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Diện tích trong tọa độ cực).** Nếu $f(\theta) \ge 0$ liên tục trên $[\alpha, \beta]$ với $0 < \beta - \alpha \le 2\pi$, thì diện tích miền giới hạn bởi $r = f(\theta)$ và hai tia $\theta = \alpha$, $\theta = \beta$ là

$$A = \frac{1}{2}\int_\alpha^\beta f(\theta)^2\,d\theta.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Chia $[\alpha, \beta]$ thành $n$ góc con $\Delta\theta_i = \theta_i - \theta_{i-1}$. Trên mỗi góc con $[\theta_{i-1}, \theta_i]$, gọi $m_i$ và $M_i$ là giá trị nhỏ nhất và lớn nhất của $f(\theta)$. Khi đó miền con bị kẹp giữa hai hình quạt bán kính $m_i$ và $M_i$, nên diện tích $\Delta A_i$ thỏa mãn

$$\frac{1}{2}m_i^2\Delta\theta_i \le \Delta A_i \le \frac{1}{2}M_i^2\Delta\theta_i.$$

Cộng theo $i = 1, \dots, n$, tổng diện tích $A$ bị kẹp giữa tổng Darboux dưới và tổng Darboux trên của hàm liên tục $\frac{1}{2}f(\theta)^2$. Khi $\max\Delta\theta_i \to 0$, cả hai tổng hội tụ về $\frac{1}{2}\int_\alpha^\beta f(\theta)^2\,d\theta$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Diện tích Cardioid).** Tính diện tích miền nằm trong $r = 1 + \cos\theta$:

$$A = \frac{1}{2}\int_0^{2\pi}(1+\cos\theta)^2\,d\theta = \frac{1}{2}\int_0^{2\pi}\left(1 + 2\cos\theta + \cos^2\theta\right)d\theta = \frac{1}{2}(2\pi + 0 + \pi) = \frac{3\pi}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Một cánh hoa hồng).** Đường $r = \cos(2\theta)$ bằng $0$ khi $2\theta = \pm\tfrac{\pi}{2}$, tức $\theta = \pm\tfrac{\pi}{4}$, nên một cánh nằm trọn trên $-\tfrac{\pi}{4} \le \theta \le \tfrac{\pi}{4}$. Diện tích một cánh là

$$A_{\text{1 cánh}} = \frac{1}{2}\int_{-\pi/4}^{\pi/4}\cos^2(2\theta)\,d\theta = \frac{1}{2}\cdot\frac{\pi}{4} = \frac{\pi}{8}.$$

Cả bông hoa có $4$ cánh bằng nhau nên tổng diện tích là $4\cdot\tfrac{\pi}{8} = \tfrac{\pi}{2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Miền giữa hai đường cong cực).** Tìm diện tích phần nằm bên trong $r = 2\cos\theta$ và bên ngoài $r = 1$.

Hai đường cắt nhau khi $2\cos\theta = 1 \iff \cos\theta = \tfrac{1}{2} \implies \theta = \pm\tfrac{\pi}{3}$. Trên $[-\tfrac{\pi}{3}, \tfrac{\pi}{3}]$, lấy quạt lớn trừ quạt nhỏ:

$$A = \frac{1}{2}\int_{-\pi/3}^{\pi/3}\left(4\cos^2\theta - 1\right)d\theta = \frac{\pi}{3} + \frac{\sqrt{3}}{2} \approx 1.913.$$
</div>

**Độ dài cung cực:** Áp dụng công thức độ dài cung tham số (bài 09_03) cho $\mathbf{r}(\theta) = (f(\theta)\cos\theta, f(\theta)\sin\theta)$, các số hạng hỗn hợp triệt tiêu cho công thức gọn đẹp:

$$L = \int_\alpha^\beta \sqrt{r^2 + \left(\frac{dr}{d\theta}\right)^2}\,d\theta.$$

Chẳng hạn, chu vi đường cardioid $r = 1 + \cos\theta$ bằng $8$.

## 4. Mở rộng lên 3D: Tọa độ trụ và Tọa độ cầu

Khi lên không gian ba chiều, ta có hai cách tự nhiên để mở rộng tọa độ cực tùy vào đối xứng của bài toán: giữ thẳng trục $Oz$ (đối xứng trụ) hoặc thay bằng thêm một góc nghiêng nữa (đối xứng cầu).

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tọa độ trụ và Tọa độ cầu).**
- **Tọa độ trụ $(r, \theta, z)$:** dùng tọa độ cực $(r, \theta)$ cho hình chiếu $(x, y)$ xuống mặt phẳng $Oxy$, và giữ nguyên độ cao $z$:
  $$x = r\cos\theta, \quad y = r\sin\theta, \quad z = z.$$
  Mặt $r = a$ là **mặt trụ** tròn xoay quanh $Oz$; mặt $\theta = \alpha$ là nửa mặt phẳng đứng; mặt $z = c$ là mặt phẳng ngang.
- **Tọa độ cầu $(\rho, \varphi, \theta)$:** với $\rho \ge 0$ là khoảng cách đến gốc $O$, $\varphi \in [0, \pi]$ là **góc cực** tính từ trục $Oz$ dương xuống, và $\theta \in [0, 2\pi)$ là góc phương vị như trong tọa độ cực:
  $$x = \rho\sin\varphi\cos\theta, \quad y = \rho\sin\varphi\sin\theta, \quad z = \rho\cos\varphi.$$
  (Chú ý $\rho^2 = x^2 + y^2 + z^2$ và bán kính hình chiếu trên $Oxy$ là $r = \rho\sin\varphi$.) Mặt $\rho = a$ là **mặt cầu**; $\varphi = \alpha$ là **mặt nón**; $\theta = \alpha$ là nửa mặt phẳng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5.** Đổi điểm $M(1, 1, \sqrt{2})$ sang tọa độ trụ và cầu:
- **Tọa độ trụ:** $r = \sqrt{1^2+1^2} = \sqrt{2}$, $\theta = \tfrac{\pi}{4}$, $z = \sqrt{2} \implies (\sqrt{2}, \tfrac{\pi}{4}, \sqrt{2})$.
- **Tọa độ cầu:** $\rho = \sqrt{1+1+2} = 2$, $\cos\varphi = \tfrac{z}{\rho} = \tfrac{\sqrt{2}}{2} \implies \varphi = \tfrac{\pi}{4}$, $\theta = \tfrac{\pi}{4} \implies (2, \tfrac{\pi}{4}, \tfrac{\pi}{4})$.
- Mặt nón $z = \sqrt{x^2+y^2}$ trong tọa độ trụ là $z = r$, còn trong tọa độ cầu là $\rho\cos\varphi = \rho\sin\varphi \iff \varphi = \tfrac{\pi}{4}$.
</div>

## 5. Thí nghiệm hình học và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Bí ẩn số cánh và tổng diện tích đường hoa hồng $r = \cos k\theta$).** Xét họ hoa hồng $r = \cos(k\theta)$ nằm trong hình tròn đơn vị $r = 1$ (diện tích $\pi$) với $k = 1, 2, 3, 4$:

| $k$ | Phương trình | Số cánh | Chu kỳ $\theta$ vẽ hết bông | Diện tích $1$ cánh | Tổng diện tích hoa |
|---|---|---|---|---|---|
| $1$ | $r = \cos\theta$ | $1$ (hình tròn) | $[0, \pi]$ | $\tfrac{\pi}{4}$ | $\tfrac{\pi}{4}$ |
| $2$ | $r = \cos(2\theta)$ | $4$ | $[0, 2\pi]$ | $\tfrac{\pi}{8}$ | $\tfrac{\pi}{2}$ |
| $3$ | $r = \cos(3\theta)$ | $3$ | $[0, \pi]$ | $\tfrac{\pi}{12}$ | $\tfrac{\pi}{4}$ |
| $4$ | $r = \cos(4\theta)$ | $8$ | $[0, 2\pi]$ | $\tfrac{\pi}{16}$ | $\tfrac{\pi}{2}$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau:
1. Tại sao khi $k = 3$ (lẻ), hoa chỉ có $3$ cánh trên $[0, \pi]$, còn khi $k = 2$ (chẵn) lại có $4$ cánh trên $[0, 2\pi]$?
2. Quan sát cột cuối cùng: tổng diện tích của mọi bông hoa $k$ lẻ luôn bằng bao nhiêu phần diện tích hình tròn đơn vị $\pi$? Và của mọi bông hoa $k$ chẵn là bao nhiêu?
3. Nếu một sinh viên viết diện tích hoa $3$ cánh $r = \cos(3\theta)$ là $\tfrac{1}{2}\int_0^{2\pi}\cos^2(3\theta)\,d\theta = \tfrac{\pi}{2}$, kết quả đó sai ở đâu?
4. Điều gì xảy ra nếu ta dùng $\sin(k\theta)$ thay cho $\cos(k\theta)$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Khi $k$ lẻ, điểm ở góc $\theta + \pi$ có $r(\theta+\pi) = \cos(k\theta + k\pi) = -\cos(k\theta) = -r(\theta)$, tức là **trùng khít** với điểm ở góc $\theta$! Do đó nửa sau $[\pi, 2\pi]$ vẽ đè lại y hệt $k$ cánh đã có ở $[0, \pi]$. Khi $k$ chẵn, $r(\theta+\pi) = +r(\theta)$, nên nửa sau tạo ra $k$ cánh mới đối xứng ở góc phần tư khác, thành $2k$ cánh.
2. Khi $k$ lẻ: tổng diện tích luôn bằng $\tfrac{\pi}{4}$ (đúng $\tfrac{1}{4}$ hình tròn). Khi $k$ chẵn: tổng diện tích luôn bằng $\tfrac{\pi}{2}$ (đúng $\tfrac{1}{2}$ hình tròn), không phụ thuộc vào $k$!
3. Vì đi từ $0$ đến $2\pi$ đã quét mỗi cánh **hai lần**, làm kết quả bị nhân đôi thành $\tfrac{\pi}{2}$ thay vì $\tfrac{\pi}{4}$!
4. Chỉ làm **xoay** bông hoa đi một góc $\tfrac{\pi}{2k}$ (vì $\sin(k\theta) = \cos(k\theta - \tfrac{\pi}{2})$); số cánh và diện tích giữ nguyên hoàn toàn.

</details>
</div>

{% include interactive-frame.html path="interactives/chapter09/polar-curves.html" title="Đường cong cực và diện tích" description="Vẽ dần r = f(θ) và cộng diện tích các hình quạt." height="720px" %}

## Video ngắn

{% include reel.html src="polar-grid-warp.mp4" caption="Tờ giấy kẻ ô (θ, r) cuộn thành lưới cực, ô diện tích r dr dθ, hoa hồng r = cos kθ và lưới cầu; diện tích hình tròn bằng cách bóc vành, đường tim với diện tích 3π/2, xoắn ốc Archimedes và lô-ga-rít, đổi phương trình sang tọa độ cực, và tích phân Gauss ∫ e^(−x²) dx = √π (video không lời, khoảng 3 phút 10 giây)." %}

{% include reel.html src="calc-0904-polar-cylindrical-spherical.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Ý nghĩa hình học của hệ số Jacobian trong tọa độ cực (r dr dθ), trụ (r dr dθ dz) và cầu (ρ² sin φ dρ dφ dθ), ví dụ r = 2 cos θ và kiểm chứng thể tích hình cầu (4/3)πR³ (khoảng 3 phút 4 giây)." %}

## 6. Ứng dụng

Hệ tọa độ cực, trụ và cầu là nền tảng cho định vị địa lý toàn cầu và điều khiển cảm biến kỹ thuật.

### Nhóm A – Địa lý: Khoảng cách đường tròn lớn trên mặt Trái Đất

- **Tính khoảng cách giữa hai thành phố:** Trên quả cầu Trái Đất bán kính $R = 6371\text{ km}$, mỗi vị trí có vĩ độ $\lambda = 90^\circ - \varphi$ và kinh độ $\theta$. Đổi hai vị trí về vector đơn vị Descartes $(\cos\lambda\cos\theta,\ \cos\lambda\sin\theta,\ \sin\lambda)$ rồi lấy tích vô hướng để tìm góc ở tâm $\Delta\sigma$: khoảng cách ngắn nhất dọc theo mặt cầu là $d = R\,\Delta\sigma$.
- Với **Hà Nội** ($21.03^\circ\text{B}, 105.85^\circ\text{Đ}$) và **TP. Hồ Chí Minh** ($10.78^\circ\text{B}, 106.70^\circ\text{Đ}$), góc ở tâm là $\Delta\sigma \approx 0.1795\text{ rad}$, cho khoảng cách chim bay là $6371 \times 0.1795 \approx 1143\text{ km}$.

### Nhóm B – Kỹ thuật Radar và Robot

- **Radar và LiDAR:** Các cảm biến quét môi trường đo trực tiếp khoảng cách $r$ và góc quét $\theta$ (hoặc $(\rho, \varphi, \theta)$ trong LiDAR 3D) của vật cản. Dữ liệu thô thu được chính là tọa độ cực/cầu trước khi chuyển sang tọa độ Descartes $(x, y, z)$ để dựng bản đồ.
- **Vùng với tới của robot:** Cánh tay robot hai khớp có độ dài $L_1, L_2$ (bài 09_03) quét được miền hình vành khăn quanh gốc, mô tả cực kỳ gọn trong tọa độ cực: $\lvert L_1 - L_2\rvert \le r \le L_1 + L_2$.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá, kèm phần bài tập bổ sung phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Đổi sang tọa độ cực: $(0,-3)$, $(-2,-2)$.
2. Đổi phương trình $r=4\sin\theta$ sang tọa độ Descartes và nhận dạng đường cong.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $(3,\tfrac{3\pi}2)$; $(2\sqrt2,\tfrac{5\pi}4)$.
2. $x^2+y^2=4y$, tức $x^2+(y-2)^2=4$: đường tròn tâm $(0,2)$ bán kính $2$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính diện tích miền bên trong $r=2\sin\theta$.
4. Viết phương trình mặt cầu $x^2+y^2+z^2=2z$ trong tọa độ cầu.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\tfrac12\int_0^\pi4\sin^2\theta\,d\theta=\pi$ (đường tròn bán kính $1$).
4. $\rho^2=2\rho\cos\varphi$, tức $\rho=2\cos\varphi$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính diện tích một cánh của $r=\sin3\theta$ và tổng diện tích hoa hồng.
6. Chứng minh độ dài cardioid $r=1+\cos\theta$ bằng $8$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Một cánh trên $[0,\tfrac\pi3]$: $\tfrac12\int_0^{\pi/3}\sin^23\theta\,d\theta=\tfrac\pi{12}$; ba cánh: $\tfrac\pi4$.
6. $r^2+r'^2=(1+\cos\theta)^2+\sin^2\theta=2+2\cos\theta=4\cos^2\tfrac\theta2$; $\int_0^{2\pi}2\left\lvert\cos\tfrac\theta2\right\rvert d\theta=8$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Trong $\mathbb{R}^3$, một vật thể có phương trình $x^2 + y^2 + z^2 = 9$ và một vật thể khác có phương trình $z = 4 - (x^2 + y^2)$. Vật nào nên chọn **tọa độ cầu**, vật nào nên chọn **tọa độ trụ**? Vì sao?
8. *(Tư duy phản biện)* Để tìm giao điểm của hai đường cong cực $r = 1 + \cos\theta$ và $r = 1 - \cos\theta$, một bạn giải phương trình $1 + \cos\theta = 1 - \cos\theta \implies \cos\theta = 0 \implies \theta = \tfrac{\pi}{2}, \tfrac{3\pi}{2}$ và kết luận chỉ có $2$ giao điểm $(1, \tfrac{\pi}{2})$ và $(1, \tfrac{3\pi}{2})$. Bạn đó đã bỏ sót điểm nào, và tại sao?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Mặt cầu $x^2+y^2+z^2=9$ đối xứng quanh gốc $O$ nên trong tọa độ cầu chỉ là $\rho = 3$ (rất gọn). Mặt paraboloid $z = 4 - (x^2+y^2)$ đối xứng quanh trục $Oz$ nên trong tọa độ trụ chỉ là $z = 4 - r^2$ (trong tọa độ cầu sẽ dính $\cos\varphi, \sin^2\varphi$ rất rối).
8. Đã bỏ sót **gốc cực $O(0,0)$**! Đường thứ nhất đi qua gốc khi $\theta = \pi$ ($r=0$), còn đường thứ hai đi qua gốc khi $\theta = 0$ ($r=0$). Vì tọa độ cực của gốc không duy nhất (ứng với các góc $\theta$ khác nhau), giải đại số $f_1(\theta) = f_2(\theta)$ có thể bỏ sót gốc hoặc giao điểm dạng $(-r, \theta + \pi)$—luôn cần kiểm tra riêng gốc và vẽ phác hình!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Hai góc $(\varphi, \theta)$ trong tọa độ cầu mô tả một hướng bất kỳ trong không gian 3D (mặt cầu đơn vị $S^2$). Hãy tìm hiểu về **diện tích mặt cầu vi phân** $dS = \rho^2\sin\varphi\,d\varphi\,d\theta$ (tại sao có thừa số $\sin\varphi$?) và **tích phân Gauss** $\int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt{\pi}$ bằng cách bình phương thành tích phân kép rồi chuyển sang tọa độ cực!
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Thừa số $\sin\varphi$ xuất hiện vì bán kính của vòng vĩ tuyến ở góc $\varphi$ là $\rho\sin\varphi$ (lớn nhất ở xích đạo $\varphi = \tfrac{\pi}{2}$ và thu về $0$ ở hai cực $\varphi = 0, \pi$). Với tích phân Gauss: $I^2 = \iint_{\mathbb{R}^2} e^{-(x^2+y^2)}\,dx\,dy = \int_0^{2\pi}\int_0^\infty e^{-r^2} r\,dr\,d\theta = 2\pi\cdot\tfrac{1}{2} = \pi \implies I = \sqrt{\pi}$ (sẽ học kỹ ở Chương 13).
{: start="9"}

</details>

**Bổ sung (phong cách Demidovich).**

10. Đổi điểm $M(1, \sqrt{3}, 2)$ từ tọa độ Descartes sang tọa độ trụ $(r, \theta, z)$ và tọa độ cầu $(\rho, \theta, \varphi)$ ($\varphi$ là góc cực tính từ trục $Oz$).
11. Tính diện tích miền giới hạn bởi một cánh hoa hồng $r = a\cos(2\theta)$ ($a > 0$).
12. Tính diện tích miền nằm bên trong đường tròn $r = 3\cos\theta$ và bên ngoài đường tim $r = 1 + \cos\theta$.
13. Tính độ dài chu vi của đường tim (cardioid) $r = a(1 + \cos\theta)$ ($a > 0$, $0 \le \theta \le 2\pi$).
14. Nhận dạng mặt có phương trình tọa độ trụ $r = 2\cos\theta$ và mặt có phương trình tọa độ cầu $\rho = 4\cos\varphi$.
15. Viết phương trình mặt nón $z = \sqrt{x^2 + y^2}$ trong tọa độ trụ và trong tọa độ cầu.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. Tọa độ trụ: $\left(2, \frac{\pi}{3}, 2\right)$. Tọa độ cầu: $\rho = 2\sqrt{2}$, $\theta = \frac{\pi}{3}$, $\cos\varphi = \frac{2}{2\sqrt{2}} \implies \varphi = \frac{\pi}{4}$, tức $\left(2\sqrt{2}, \frac{\pi}{3}, \frac{\pi}{4}\right)$.
11. Một cánh ứng với $\theta \in \left[-\frac{\pi}{4}, \frac{\pi}{4}\right]$: $S = \frac{1}{2}\int_{-\pi/4}^{\pi/4} a^2\cos^2(2\theta)\,d\theta = \frac{\pi a^2}{8}$.
12. Hai đường cắt nhau tại $\cos\theta = \frac{1}{2} \implies \theta = \pm\frac{\pi}{3}$. $S = \frac{1}{2}\int_{-\pi/3}^{\pi/3}\big[(3\cos\theta)^2 - (1+\cos\theta)^2\big]\,d\theta = \pi$.
13. $\sqrt{r^2 + (r')^2} = a\sqrt{2 + 2\cos\theta} = 2a\lvert\cos\frac{\theta}{2}\rvert \implies L = 2\int_0^\pi 2a\cos\frac{\theta}{2}\,d\theta = 8a$.
14. $r^2 = 2r\cos\theta \iff (x-1)^2 + y^2 = 1$: mặt trụ tròn bán kính $1$. $\rho^2 = 4\rho\cos\varphi \iff x^2 + y^2 + (z-2)^2 = 4$: mặt cầu tâm $(0, 0, 2)$, bán kính $2$.
15. Tọa độ trụ: $z = r$ ($r \ge 0$). Tọa độ cầu: $\rho\cos\varphi = \rho\sin\varphi \implies \varphi = \frac{\pi}{4}$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tọa độ cực $(r, \theta)$:** $x = r\cos\theta, y = r\sin\theta$; chú ý chọn $\theta$ đúng góc phần tư và kiểm tra riêng gốc $r = 0$ khi tìm giao điểm.
- **Diện tích & độ dài cung cực:** $A = \frac{1}{2}\int_\alpha^\beta r^2\,d\theta$ (cộng diện tích các hình quạt tròn); $L = \int_\alpha^\beta \sqrt{r^2 + (r')^2}\,d\theta$.
- **Tọa độ trụ & cầu:** Trụ $(r, \theta, z)$ hợp với đối xứng quanh trục $Oz$; Cầu $(\rho, \varphi, \theta)$ với $x=\rho\sin\varphi\cos\theta, y=\rho\sin\varphi\sin\theta, z=\rho\cos\varphi$ hợp với đối xứng quanh gốc $O$.
- **Ứng dụng:** khoảng cách đường tròn lớn trên Trái Đất, dữ liệu radar/LiDAR, vùng với tới của robot.
</div>
