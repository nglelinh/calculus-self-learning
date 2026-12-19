---
layout: post
title: "Tích phân Gauss và hàm Gamma"
chapter: '05'
order: 6
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Hàm Gamma mở rộng giai thừa, công thức Γ(s+1) = sΓ(s), tích phân Gauss ∫e^{-x²}dx = √π và việc chuẩn hoá phân phối chuẩn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được trực giác liên kết giữa hàm Gamma (mở rộng giai thừa) và tích phân Gauss (đối xứng tròn trong mặt phẳng);
- định nghĩa hàm Gamma và chứng minh nó hội tụ với mọi $s>0$;
- chứng minh $\Gamma(s+1)=s\Gamma(s)$ và suy ra $\Gamma(n)=(n-1)!$;
- dùng tích phân Gauss $\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt{\pi}$ (chứng minh ở chương 13) để tính $\Gamma(\tfrac{1}{2})$ và chuẩn hoá phân phối chuẩn;
- đưa các tích phân dạng $\int_0^\infty x^n e^{-ax}\,dx$, $\int_0^\infty x^n e^{-x^2}\,dx$ về hàm Gamma.

</div>

## 1. Bài toán mở đầu: Hai bí ẩn từ phân phối chuẩn và giai thừa

Hai bài toán tưởng như hoàn toàn xa lạ lại gặp nhau tại cùng một điểm ở cuối chương tích phân suy rộng:
1. **Bí ẩn hằng số $\sqrt{2\pi}$:** Hàm mật độ của phân phối chuẩn chuẩn tắc là $p(x) = \dfrac{1}{\sqrt{2\pi}}e^{-x^2/2}$. Ta đã biết ở bài 04_04 rằng $e^{-x^2/2}$ **không có nguyên hàm sơ cấp**. Vậy làm sao ta biết chắc chắn diện tích toàn phần dưới đường cong hình chuông $\int_{-\infty}^\infty e^{-x^2/2}\,dx$ bằng đúng $\sqrt{2\pi}$?
2. **Bí ẩn "giai thừa của số nửa nguyên":** Giai thừa $n! = 1\cdot 2\cdots n$ chỉ định nghĩa cho số nguyên dương. Nhưng trong thống kê và vật lý, các công thức phân phối $\chi^2$ hay thể tích hình cầu $d$ chiều lại đòi hỏi tính "$(\tfrac{1}{2})!$" hay "$(\tfrac{3}{2})!$".

Cả hai câu hỏi này dẫn đến hai tích phân suy rộng quan trọng nhất của giải tích ứng dụng: **hàm Gamma** và **tích phân Gauss**.

## 2. Trực giác: Cuộc kéo co $x^{s-1}e^{-x}$ và vòng tròn ẩn trong $e^{-x^2}$

![Đường cong Gauss e^(-x^2) với diện tích căn pi]({{ site.baseurl }}/img/chapter05/05_06_gaussian_gamma.svg)
*Đường cong chuông Gauss $e^{-x^2}$ suy giảm siêu nhanh ở hai đuôi, cho tổng diện tích đúng bằng $\sqrt{\pi}$.*

1. **Hàm Gamma như một "chiếc cầu trơn" nối các giai thừa:**
   Xét hàm dưới dấu tích phân $f_s(x) = x^{s-1} e^{-x}$ trên $(0, \infty)$. Khi $x$ tăng, nhân tử $x^{s-1}$ kéo đồ thị đi lên, còn $e^{-x}$ dìm đồ thị về $0$, tạo ra một đỉnh nhô lên (đạt cực đại tại $x = s-1$ khi $s > 1$). Tích phân từng phần cho thấy việc tăng $s$ thêm $1$ đơn vị chỉ nhân tổng diện tích lên đúng $s$ lần—giống hệt quy luật $(n)! = n\cdot (n-1)!$, nhưng giờ đây hoạt động liên tục cho **mọi** số thực $s > 0$.
2. **Tại sao số $\pi$ lại xuất hiện trong $\int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt{\pi}$?**
   Thoạt nhìn, $e^{-x^2}$ không liên quan gì đến đường tròn. Nhưng nếu xét tích phân hai chiều trên toàn mặt phẳng $\mathbb{R}^2$:
   $$I^2 = \left(\int_{-\infty}^\infty e^{-x^2}\,dx\right)\left(\int_{-\infty}^\infty e^{-y^2}\,dy\right) = \iint_{\mathbb{R}^2} e^{-(x^2+y^2)}\,dx\,dy,$$
   ta nhận ra $x^2+y^2 = r^2$ chỉ phụ thuộc vào **bán kính $r$**! Đường đồng mức của hàm mũ $2$ chiều chính là các **đường tròn đồng tâm**—tích phân theo góc $\theta \in [0, 2\pi]$ sinh ra thừa số $\pi$, và lấy căn bậc hai cho $\sqrt{\pi}$.


### Video ngắn: Tích phân Gauss và Hàm Gamma

{% include reel.html src="calc-0506-gaussian-gamma-integrals.mp4" caption="Tích phân Gauss, mẹo tọa độ cực, Hàm Gamma và cầu nối √π." %}

{% include reel.html src="calc-0506-gauss-gamma-tricks.mp4" subtitle="calc-0506-gauss-gamma-tricks.vtt" caption="Mẹo bình phương sang tọa độ cực cho tích phân Gauss, thủ thuật Feynman đạo hàm theo tham số, hàm Gamma và cầu nối Γ(½) = √π (video có lời thuyết minh, khoảng 3 phút 3 giây)." %}

## 3. Khám phá quy luật qua bảng giá trị

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá.** Quan sát bảng giá trị của hàm Gamma $\Gamma(s) = \int_0^\infty x^{s-1}e^{-x}\,dx$ và họ tích phân Gauss $\int_0^\infty x^n e^{-x^2}\,dx$:

| $s$ | $\Gamma(s)$ | Giá trị xấp xỉ | $n$ | $\int_0^\infty x^n e^{-x^2}\,dx$ |
|---|---|---|---|---|
| $1/2$ | $\sqrt{\pi}$ | $1.7725$ | $0$ | $\dfrac{\sqrt{\pi}}{2} \approx 0.8862$ |
| $1$ | $0! = 1$ | $1.0000$ | $1$ | $\dfrac{1}{2} = 0.5000$ |
| $3/2$ | $\dfrac{1}{2}\sqrt{\pi}$ | $0.8862$ | $2$ | $\dfrac{\sqrt{\pi}}{4} \approx 0.4431$ |
| $2$ | $1! = 1$ | $1.0000$ | $3$ | $\dfrac{1}{2} = 0.5000$ |
| $5/2$ | $\dfrac{3}{4}\sqrt{\pi}$ | $1.3293$ | $4$ | $\dfrac{3\sqrt{\pi}}{8} \approx 0.6646$ |
| $3$ | $2! = 2$ | $2.0000$ | $5$ | $1$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Tại sao ở $s = 1$ và $s = 2$, $\Gamma(1) = \Gamma(2) = 1$, rồi sau đó $\Gamma(s)$ mới tăng nhanh? (Nghĩa là $\Gamma(s)$ có cực tiểu ở đâu đó giữa $1$ và $2$!)
2. Ở bảng bên phải, $\int_0^\infty x e^{-x^2}\,dx = \frac{1}{2}$ và $\int_0^\infty x^3 e^{-x^2}\,dx = \frac{1}{2}$ tính được bằng phương pháp sơ cấp nào (không cần $\sqrt{\pi}$)? Tại sao với $n$ lẻ thì ra số hữu tỉ, còn với $n$ chẵn lại luôn dính $\sqrt{\pi}$?
3. Từ $\Gamma(\frac{1}{2}) = \sqrt{\pi}$ và quy luật $\Gamma(s+1) = s\Gamma(s)$, hãy dự đoán giá trị của $\Gamma(\frac{7}{2})$.

<details markdown="1">
<summary>Gợi ý phân tích khám phá</summary>

1. Theo định lý Rolle (bài 02_05), vì $\Gamma(1) = \Gamma(2) = 1$ và $\Gamma$ khả vi, tồn tại cực tiểu địa phương trên $(1, 2)$ (thực tế tại $s \approx 1.4616$, $\Gamma_{\min} \approx 0.8856$).
2. Với $n$ lẻ ($n=1, 3, 5$), đặt $t = x^2$ ($dt = 2x\,dx$) biến $x^{2k+1}e^{-x^2}\,dx$ thành $\frac{1}{2}t^k e^{-t}\,dt$, cho $\frac{1}{2}k!$ (số hữu tỉ)! Với $n$ chẵn, đặt $t = x^2$ cho $\frac{1}{2}\Gamma(k+\frac{1}{2})$, luôn chứa thừa số $\Gamma(\frac{1}{2}) = \sqrt{\pi}$.
3. $\Gamma(\frac{7}{2}) = \frac{5}{2}\Gamma(\frac{5}{2}) = \frac{5}{2}\cdot\frac{3}{4}\sqrt{\pi} = \frac{15}{8}\sqrt{\pi}$.

</details>
</div>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm Gamma).** Với $s>0$, hàm Gamma được định nghĩa bởi tích phân suy rộng:

$$\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx .$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Miền hội tụ của hàm Gamma).** Tích phân $\Gamma(s)$ hội tụ với mọi $s>0$ (và phân kỳ với $s \le 0$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hàm Gamma mở rộng giai thừa).** $\Gamma(1)=1$ và $\Gamma(s+1)=s\,\Gamma(s)$ với mọi $s>0$. Do đó, với mọi số nguyên dương $n$:

$$\Gamma(n)=(n-1)! .$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Tích phân Gauss).**

$$\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt{\pi},\qquad\int_0^\infty e^{-x^2}\,dx=\frac{\sqrt{\pi}}{2} .$$

</div>

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Tách tích phân tại $x = 1$: $\Gamma(s) = \int_0^1 x^{s-1}e^{-x}\,dx + \int_1^\infty x^{s-1}e^{-x}\,dx$.
- **Trên $(0,1]$ (suy rộng loại 2 tại $0$ khi $s < 1$):** $0<x^{s-1}e^{-x}\le x^{s-1}=\dfrac{1}{x^{1-s}}$. Vì $s > 0 \iff 1-s<1$, tích phân trên $(0,1]$ hội tụ theo Định lý 1 bài 05_05.
- **Trên $[1,\infty)$ (suy rộng loại 1):** Khi $x\to\infty$, $x^{s-1}e^{-x/2}\to 0$ (hàm mũ thắng mọi lũy thừa, bài 02_06), nên tồn tại hằng số $C > 0$ sao cho $x^{s-1}e^{-x/2}\le C$ với mọi $x \ge 1$, tức $x^{s-1}e^{-x}\le Ce^{-x/2}$. Vì $\int_1^\infty Ce^{-x/2}\,dx = 2Ce^{-1/2} < \infty$, tích phân trên $[1, \infty)$ hội tụ theo tiêu chuẩn so sánh.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2.** Trước hết $\Gamma(1)=\int_0^\infty e^{-x}\,dx = \lim_{b\to\infty}(1-e^{-b}) = 1$.

Với $s > 0$, tích phân từng phần với $u=x^s$, $dv=e^{-x}\,dx$ ($du = s x^{s-1}\,dx$, $v = -e^{-x}$) trên $[c,b]$ rồi cho $c\to 0^+$, $b\to\infty$:

$$\Gamma(s+1)=\Big[-x^s e^{-x}\Big]_0^\infty+s\int_0^\infty x^{s-1}e^{-x}\,dx=0+s\,\Gamma(s),$$

vì $\lim_{b\to\infty} b^s e^{-b}=0$ và $\lim_{c\to 0^+} c^s e^{-c}=0$ (do $s > 0$). Bằng quy nạp cho số nguyên dương $n$: $\Gamma(n)=(n-1)\Gamma(n-1)=\dots=(n-1)!\,\Gamma(1) = (n-1)!$.
</div>

**Về chứng minh Định lý 3 (Tích phân Gauss):** Sự hội tụ của $\int_{-\infty}^\infty e^{-x^2}\,dx$ đã chứng minh ở Ví dụ 2 bài 05_05 (so sánh với $e^{-x}$). Giá trị chính xác $\sqrt{\pi}$ được chứng minh chặt chẽ ở Chương 13 bằng cách bình phương tích phân thành tích phân kép trên mặt phẳng rồi chuyển sang tọa độ cực. Bài 04_05 cũng đã kiểm chứng bằng số: $\int_0^1 e^{-x^2}\,dx\approx 0.7468$ (bằng Simpson), phần đuôi $\int_1^\infty e^{-x^2}\,dx \approx 0.1394$, cộng lại được $0.8862\approx \sqrt{\pi}/2$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Quy về hàm Gamma bằng đổi biến tuyến tính).** Với $a>0$, đặt $t=ax$ ($dx = \frac{dt}{a}$):

$$\int_0^\infty x^n e^{-ax}\,dx=\frac{1}{a^{n+1}}\int_0^\infty t^n e^{-t}\,dt=\frac{\Gamma(n+1)}{a^{n+1}}=\frac{n!}{a^{n+1}} .$$

Chẳng hạn, $\displaystyle\int_0^\infty x^3 e^{-2x}\,dx=\dfrac{3!}{2^4}=\dfrac{6}{16}=\dfrac{3}{8}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính $\Gamma(\tfrac{1}{2})$).** Đổi biến $x=u^2$, $dx=2u\,du$ ($x: 0\to\infty \implies u: 0\to\infty$):

$$\Gamma\left(\tfrac{1}{2}\right)=\int_0^\infty x^{-1/2}e^{-x}\,dx=\int_0^\infty\frac{1}{u}e^{-u^2}\,2u\,du=2\int_0^\infty e^{-u^2}\,du=\sqrt{\pi} .$$

Từ đó dùng $\Gamma(s+1) = s\Gamma(s)$ tính liên tiếp được $\Gamma(\tfrac{3}{2})=\tfrac{1}{2}\sqrt{\pi}$, $\Gamma(\tfrac{5}{2})=\tfrac{3}{2}\cdot\tfrac{1}{2}\sqrt{\pi}=\tfrac{3}{4}\sqrt{\pi}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tích phân mô-men Gauss).** Tính $\int_0^\infty x^2 e^{-x^2}\,dx$. Đặt $t=x^2$, $x=\sqrt{t}$, $dx=\dfrac{dt}{2\sqrt{t}}$:

$$\int_0^\infty t\,e^{-t}\frac{dt}{2\sqrt{t}}=\frac{1}{2}\int_0^\infty t^{1/2}e^{-t}\,dt=\frac{1}{2}\Gamma\left(\tfrac{3}{2}\right)=\frac{\sqrt{\pi}}{4} .$$

Tổng quát với mọi $n > -1$: $\displaystyle\int_0^\infty x^n e^{-x^2}\,dx=\tfrac{1}{2}\Gamma\left(\tfrac{n+1}{2}\right)$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Công thức Stirling.** Với $n$ lớn, giai thừa tăng rất nhanh và có xấp xỉ tiệm cận nổi tiếng:
$$n! = \Gamma(n+1) \approx \sqrt{2\pi n}\left(\frac{n}{e}\right)^n.$$
Chẳng hạn với $n=10$: công thức cho $3\,598\,696$ so với giá trị đúng $10!=3\,628\,800$ (sai số chỉ $0.83\%$ và tỉ số tiến về $1$ khi $n\to\infty$). Công thức này cũng chứng minh được từ tích phân Gamma và tích phân Gauss (bằng phương pháp Laplace).
</div>

## 6. Ứng dụng

Hàm Gamma và tích phân Gauss là hai phần chính tính toán của xác suất thống kê hiện đại, học máy và vật lý thống kê.

### Nhóm A – Xác suất, Thống kê và Học máy

- **Phân phối chuẩn (Gaussian Distribution):** Thực hiện đổi biến $x=\mu+\sigma\sqrt{2}\,u$ ($dx = \sigma\sqrt{2}\,du$) trong Định lý 3:
  $$\int_{-\infty}^\infty e^{-(x-\mu)^2/(2\sigma^2)}\,dx=\sigma\sqrt{2\pi} .$$
  Nhờ đó hàm mật độ $p(x)=\dfrac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)}$ có tổng xác suất đúng bằng $1$. Hằng số chuẩn hoá $\sigma\sqrt{2\pi}$ xuất hiện trực tiếp trong hàm mất mát log-likelihood của hồi quy tuyến tính, mô hình hỗn hợp Gauss (GMM), và mạng sinh VAE.
- **Phân phối Gamma và phân phối $\chi^2$:** Thời gian chờ đến sự kiện thứ $k$ trong một quá trình Poisson có mật độ $p(x)=\dfrac{x^{k-1}e^{-x/\theta}}{\Gamma(k)\,\theta^k}$ ($x>0$). Ví dụ 1 đảm bảo $\int_0^\infty p(x)\,dx=1$ và kỳ vọng bằng $k\theta$ (bài tập 6). Đặc biệt, phân phối khi bình phương ($\chi^2_\nu$) với $\nu$ bậc tự do là trường hợp riêng $\theta=2$, $k=\tfrac{\nu}{2}$ — nên khi $\nu$ lẻ ta bắt buộc phải tính $\Gamma$ tại nửa số nguyên!

### Nhóm B – Vật lý thống kê

**Phân bố vận tốc phân tử khí Maxwell–Boltzmann.** Tốc độ $v \ge 0$ của các phân tử khí lý tưởng có mật độ tỷ lệ với $v^2 e^{-av^2}$ (trong đó $a = \frac{m}{2k_B T}$). Để tìm hằng số chuẩn hóa và tốc độ trung bình, ta cần hai tích phân:

$$\int_0^\infty v^2 e^{-av^2}\,dv=\dfrac{\sqrt{\pi}}{4a^{3/2}}, \qquad \int_0^\infty v^3 e^{-av^2}\,dv=\dfrac{1}{2a^2},$$

cả hai đều suy ra trực tiếp từ Ví dụ 3 bằng phép đổi biến $u = \sqrt{a}\,v$.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\Gamma(5)$ và $\Gamma(\tfrac{7}{2})$.
2. Tính $\int_0^\infty x^4 e^{-x}\,dx$ và $\int_0^\infty\sqrt{x}\,e^{-x}\,dx$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\Gamma(5)=4!=24$; $\Gamma(\tfrac{7}{2})=\tfrac{5}{2}\cdot\tfrac{3}{2}\cdot\tfrac{1}{2}\sqrt{\pi}=\tfrac{15}{8}\sqrt{\pi}\approx 3.323$.
2. $\Gamma(5)=24$; $\Gamma(\tfrac{3}{2})=\tfrac{\sqrt{\pi}}{2}\approx 0.886$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\int_0^\infty e^{-x^2/2}\,dx$ và $\int_0^\infty x^3 e^{-x^2}\,dx$.
4. Chứng minh $\int_0^1\left(\ln\dfrac{1}{x}\right)^n\,dx=n!$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Đặt $x=\sqrt{2}\,u$: $\sqrt{2}\cdot\tfrac{\sqrt{\pi}}{2}=\sqrt{\tfrac{\pi}{2}}\approx 1.2533$. Tích phân sau: $\tfrac{1}{2}\Gamma(2)=\tfrac{1}{2}$.
4. Đặt $x=e^{-t}$, $dx=-e^{-t}\,dt$, $x:0\to 1$ ứng với $t:\infty\to 0$: được $\int_0^\infty t^n e^{-t}\,dt=\Gamma(n+1)=n!$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh biến ngẫu nhiên chuẩn tắc $Z$ có phương sai $E[Z^2]=\dfrac{1}{\sqrt{2\pi}}\int_{-\infty}^\infty x^2 e^{-x^2/2}\,dx=1$.
6. Chứng minh phân phối Gamma ở phần ứng dụng có tổng xác suất bằng $1$ và kỳ vọng bằng $k\theta$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Hàm chẵn: $\tfrac{2}{\sqrt{2\pi}}\int_0^\infty x^2 e^{-x^2/2}\,dx$. Đặt $x=\sqrt{2}\,u$ và dùng Ví dụ 3: $\tfrac{2}{\sqrt{2\pi}}\cdot 2\sqrt{2}\cdot\tfrac{\sqrt{\pi}}{4}=1$.
6. Đặt $t=x/\theta$: $\int_0^\infty p(x)\,dx=\tfrac{\Gamma(k)}{\Gamma(k)}=1$ và $\int_0^\infty x p(x)\,dx=\theta\tfrac{\Gamma(k+1)}{\Gamma(k)}=k\theta$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Để tính $A = \int_0^\infty x^5 e^{-x^2}\,dx$, nên dùng **đổi biến $t = x^2$ rồi tích phân từng phần**, hay dùng trực tiếp công thức $\frac{1}{2}\Gamma(\frac{n+1}{2})$? Còn với $B = \int_0^\infty x^4 e^{-x^2}\,dx$ thì sao?
8. *(Tư duy phản biện)* Vì $\Gamma(s+1) = s\Gamma(s)$ đúng với mọi $s > 0$, một bạn suy ngược $\Gamma(s) = \dfrac{\Gamma(s+1)}{s}$ để tính $\Gamma(0) = \dfrac{\Gamma(1)}{0}$ và $\Gamma(-1) = \dfrac{\Gamma(0)}{-1}$. Hệ thức này cho biết điều gì về giá trị của $\Gamma(s)$ tại $s = 0, -1, -2, \dots$ và tại $s = -\tfrac{1}{2}$?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Cả hai cách cho cùng kết quả ($\frac{1}{2}\Gamma(3) = 1$ cho $A$ và $\frac{1}{2}\Gamma(\frac{5}{2}) = \frac{3\sqrt{\pi}}{8}$ cho $B$), nhưng công thức Gamma đồng nhất hóa cả $n$ chẵn lẫn $n$ lẻ chỉ trong một dòng! (Với $A$, nếu không nhớ Gamma, đặt $t=x^2$ rồi từng phần $2$ lần vẫn ra $1$.)
8. Tại $s = 0, -1, -2, \dots$, mẫu số triệt tiêu khi tử số hữu hạn khác $0$, nên hàm Gamma **tiến ra $\pm\infty$** (có cực đơn tại các số nguyên không dương, tích phân định nghĩa phân kỳ). Tuy nhiên tại $s = -\frac{1}{2}$ (không phải nguyên âm!), công thức thác triển giải tích vẫn cho giá trị hữu hạn hoàn toàn xác định: $\Gamma(-\frac{1}{2}) = \frac{\Gamma(1/2)}{-1/2} = -2\sqrt{\pi}$!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Hàm Beta)* Định nghĩa hàm Beta bởi $B(p, q) = \displaystyle\int_0^1 x^{p-1}(1-x)^{q-1}\,dx$ ($p, q > 0$). Hãy đặt $x = \sin^2\theta$ để biến $B(p, q)$ thành tích phân lượng giác $2\int_0^{\pi/2}\sin^{2p-1}\theta\cos^{2q-1}\theta\,d\theta$, rồi tính $B(\tfrac{1}{2}, \tfrac{1}{2})$ và so sánh với $\dfrac{\Gamma(1/2)\Gamma(1/2)}{\Gamma(1)}$!
10. *(Thể tích hình cầu $n$ chiều)* Trong không gian $\mathbb{R}^n$, thể tích của quả cầu đơn vị bán kính $1$ là $V_n = \dfrac{\pi^{n/2}}{\Gamma(\frac{n}{2}+1)}$. Hãy kiểm tra công thức này với $n = 2$ (hình tròn) và $n = 3$ (hình cầu), rồi quan sát chuyện gì xảy ra với $V_n$ khi $n \to \infty$!
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. $B(\frac{1}{2}, \frac{1}{2}) = 2\int_0^{\pi/2} 1\,d\theta = \pi$, trùng khớp với $\frac{\Gamma(1/2)^2}{\Gamma(1)} = \frac{(\sqrt{\pi})^2}{1} = \pi$. Tổng quát, $B(p, q) = \dfrac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}$ (chứng minh ở Chương 13 bằng tọa độ cực).
10. Với $n=2$: $V_2 = \frac{\pi}{\Gamma(2)} = \pi$. Với $n=3$: $V_3 = \frac{\pi^{3/2}}{\Gamma(5/2)} = \frac{\pi^{3/2}}{(3/4)\sqrt{\pi}} = \frac{4}{3}\pi$. Khi $n \to \infty$, $\Gamma(\frac{n}{2}+1)$ tăng nhanh hơn $\pi^{n/2}$ rất nhiều nên $V_n \to 0$ (đạt cực đại ở $n=5$)!
{: start="9"}

</details>

## Bài tập tổng hợp Demidovich (Chương 5)

Tuyển chọn $10$ bài tập Kỹ thuật Tính tích phân từ Demidovich (Chương 4 & Chương 5, §3):

1. Tính $\int \dfrac{x\,dx}{x^4 + 1}$.
2. Tính $\int \dfrac{dx}{x^2 - 5x + 6}$.
3. Tính $\int \dfrac{dx}{\sin x}$.
4. Tính $\int \sqrt{a^2 - x^2}\,dx$.
5. Tính $\int \arctan x\,dx$.
6. Tính $\int \dfrac{\ln x}{x^2}\,dx$.
7. Tính $\int \sin^3 x \cos^2 x\,dx$.
8. Tính tích phân suy rộng $\int_0^\infty x e^{-x}\,dx$.
9. Xét sự hội tụ của $\int_1^\infty \dfrac{dx}{x^p}$ theo tham số $p$.
10. Tính tích phân suy rộng loại II: $\int_0^1 \dfrac{dx}{\sqrt{1 - x^2}}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 5)</summary>

1. $\tfrac{1}{2}\arctan(x^2) + C$.
2. $\ln\left\lvert\dfrac{x-3}{x-2}\right\rvert + C$.
3. $\ln\left\lvert\tan\dfrac{x}{2}\right\rvert + C$.
4. $\tfrac{x}{2}\sqrt{a^2-x^2} + \tfrac{a^2}{2}\arcsin\dfrac{x}{a} + C$.
5. $x\arctan x - \tfrac{1}{2}\ln(1+x^2) + C$.
6. $-\dfrac{\ln x + 1}{x} + C$.
7. $-\dfrac{\cos^3 x}{3} + \dfrac{\cos^5 x}{5} + C$.
8. $1$.
9. Hội tụ khi $p > 1$, phân kỳ khi $p \le 1$.
10. $\dfrac{\pi}{2}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hàm Gamma:** $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx$ hội tụ với mọi $s>0$, thỏa tính chất truy hồi $\Gamma(s+1)=s\Gamma(s)$ và mở rộng giai thừa $\Gamma(n)=(n-1)!$.
- **Tích phân Gauss:** $\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt{\pi}$ (chứng minh ở chương 13 bằng tọa độ cực), kéo theo giá trị mốc $\Gamma(\tfrac{1}{2})=\sqrt{\pi}$.
- **Công thức quy đổi nhanh:** $\int_0^\infty x^n e^{-ax}\,dx=\dfrac{n!}{a^{n+1}}$ và $\int_0^\infty x^n e^{-x^2}\,dx=\tfrac{1}{2}\Gamma\left(\tfrac{n+1}{2}\right)$.
- **Ứng dụng:** Hằng số chuẩn hoá $\sigma\sqrt{2\pi}$ của phân phối chuẩn, $\Gamma(k)\theta^k$ của phân phối Gamma/$\chi^2$, và phân bố vận tốc Maxwell.
</div>
