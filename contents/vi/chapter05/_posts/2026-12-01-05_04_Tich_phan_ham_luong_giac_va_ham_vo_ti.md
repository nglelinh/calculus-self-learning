---
layout: post
title: "Tích phân hàm lượng giác và hàm vô tỉ"
chapter: '05'
order: 4
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Tích phân lũy thừa và tích của hàm lượng giác, phép thế lượng giác cho căn bậc hai của tam thức, và phép đổi biến t = tan(x/2)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được trực giác hình học (tam giác vuông Pythagoras và phép chiếu trên đường tròn đơn vị) đằng sau các phép thế lượng giác và $t = \tan\frac{x}{2}$;
- tính $\int\sin^mx\cos^nx\,dx$ bằng cách tách một thừa số (lũy thừa lẻ) hoặc hạ bậc (lũy thừa chẵn);
- dùng công thức biến tích thành tổng và quan hệ trực giao của $\sin nx$, $\cos nx$;
- chọn phép thế lượng giác cho $\sqrt{a^2-x^2}$, $\sqrt{a^2+x^2}$, $\sqrt{x^2-a^2}$, và sử dụng $t=\tan\frac{x}{2}$ một cách an toàn khi qua điểm gián đoạn.

</div>

## 1. Bài toán mở đầu: Diện tích hình tròn và điện áp xoay chiều

Hãy xét hai bài toán kinh điển mà bảng nguyên hàm cơ bản chưa giải quyết trực tiếp được:
1. **Hình học:** Diện tích một phần tư hình tròn đơn vị là $A = \displaystyle\int_0^1 \sqrt{1-x^2}\,dx$. Biểu thức dưới dấu căn $1-x^2$ không có đạo hàm $-2x$ ở ngoài, nên phép đổi biến xuôi $u = 1-x^2$ không dùng được.
2. **Kỹ thuật điện:** Điện áp xoay chiều có dạng $v(t) = V_0\sin(\omega t)$. Để tính giá trị hiệu dụng (RMS), ta phải tính trung bình của bình phương điện áp trên một chu kỳ: $\displaystyle\frac{1}{2\pi}\int_0^{2\pi} \sin^2 t\,dt$.

**Câu hỏi:** Làm sao phá vỡ dấu căn $\sqrt{a^2 \pm x^2}$ và hạ bậc các lũy thừa lượng giác để đưa chúng về các phép đổi biến (bài 05_01) hoặc hàm hữu tỷ (bài 05_03) đã biết?

## 2. Trực giác hình học: Tam giác vuông và đường tròn đơn vị

![Tam giác vuông cho phép thế lượng giác x = a sin theta]({{ site.baseurl }}/img/chapter05/05_04_trig_substitution.svg)
*Tam giác vuông tham chiếu cho phép thế $x = a\sin\theta$, biến căn thức $\sqrt{a^2 - x^2}$ thành $a\cos\theta$.*

Thay vì học thuộc lòng một bảng công thức rời rạc, hãy dùng hai hình ảnh hình học đơn giản:

**1. Tam giác vuông Pythagoras cho hàm vô tỷ:**
Định lý Pythagoras $c^2 = a^2 + b^2$ chính là "cỗ máy khử căn":
- Gặp $\sqrt{a^2 - x^2}$: hãy hình dung một tam giác vuông có **cạnh huyền $a$** và **cạnh đối $x$** (với góc nhọn $t$). Cạnh kề tự động là $\sqrt{a^2-x^2} = a\cos t$, và phép thế chính là $x = a\sin t$.
- Gặp $\sqrt{a^2 + x^2}$: hãy đặt hai **cạnh góc vuông là $a$ và $x$**. Cạnh huyền là $\sqrt{a^2+x^2}$, nên $x = a\tan t$ và $\sqrt{a^2+x^2} = \dfrac{a}{\cos t}$.
- Gặp $\sqrt{x^2 - a^2}$: hãy đặt **cạnh huyền là $x$** và **cạnh kề là $a$**, nên $x = \dfrac{a}{\cos t}$ và cạnh đối là $a\tan t$.

**2. Chiếu đường tròn đơn vị cho phép thế $t = \tan\frac{x}{2}$:**
Trên đường tròn đơn vị $u^2 + v^2 = 1$, kẻ một đường thẳng đi qua điểm cực tây $(-1, 0)$ với hệ số góc $t = \tan\frac{x}{2}$. Đường thẳng này cắt đường tròn tại điểm $P(\cos x, \sin x)$. Nhờ đồng nhất thức hình học này, mọi tọa độ $(\cos x, \sin x)$ trên đường tròn đều biến thành **phân thức hữu tỷ** theo độ dốc $t$!


### Video ngắn: Tích phân lượng giác và phép thế tam giác

{% include reel.html src="calc-0504-trig-irrational-integrals.mp4" caption="Tích phân lượng giác, phép thế tam giác vuông, Weierstrass và RMS." %}

{% include reel.html src="calc-0504-trig-sub-strategy.mp4" caption="Chiến lược chọn phép thế lượng giác cho √(a² − x²), √(a² + x²), √(x² − a²), trả biến bằng tam giác vuông và mẹo tích sin^m x cos^n x (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 3. Khám phá quy luật qua bảng nhận dạng

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá.** Quan sát bảng tổng hợp các chiến lược biến đổi:

| Dạng tích phân | Ý chính | Phép biến đổi / Công thức dùng |
|---|---|---|
| $\int \sin^{2k+1}x \cos^n x\,dx$ | Giữ lại $1$ thừa số $\sin x\,dx$ làm $du$ | $\sin^2 x = 1-\cos^2 x$, đặt $u = \cos x$ |
| $\int \sin^{2k}x \cos^{2m}x\,dx$ | Hạ bậc tuyến tính hóa | $\sin^2 x = \tfrac{1-\cos 2x}{2}$, $\cos^2 x = \tfrac{1+\cos 2x}{2}$ |
| $\int \sin mx \cos nx\,dx$ | Tách tích thành tổng hai dao động | $\sin mx\cos nx = \tfrac{1}{2}\bigl(\sin(m+n)x+\sin(m-n)x\bigr)$ |
| Chứa $\sqrt{a^2-x^2}$, $\sqrt{a^2+x^2}$, $\sqrt{x^2-a^2}$ | Khử căn bằng tam giác vuông | $x = a\sin t$, $x = a\tan t$, $x = \dfrac{a}{\cos t}$ |
| Hữu tỷ của $\sin x, \cos x$ | Biểu diễn điểm trên đường tròn qua độ dốc | $t = \tan\dfrac{x}{2}$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Vì sao khi có ít nhất một lũy thừa **lẻ** (ví dụ $\sin^3 x \cos^4 x$), ta chỉ cần tách một thừa số lẻ và đổi biến ngay, không cần hạ bậc?
2. Khi đặt $x = a\sin t$ để tính $\sqrt{a^2-x^2} = \sqrt{a^2\cos^2 t}$, tại sao phải giới hạn $t \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$? Nếu lấy $t \in [0, \pi]$ thì có chuyện gì xảy ra?
3. Phép thế $t = \tan\frac{x}{2}$ đưa được *mọi* hàm hữu tỷ của $\sin x, \cos x$ về hàm hữu tỷ của $t$. Vậy tại sao ta không dùng nó cho mọi bài lượng giác?

<details markdown="1">
<summary>Gợi ý phân tích khám phá</summary>

1. Vì phần còn lại có số mũ **chẵn**, nên dùng $\sin^2 x = 1-\cos^2 x$ luôn biểu diễn được hoàn toàn theo $\cos x$ mà không sinh ra căn thức!
2. Vì $\sqrt{\cos^2 t} = \lvert\cos t\rvert$. Trên $[-\frac{\pi}{2}, \frac{\pi}{2}]$, $\cos t \ge 0$ nên ta bỏ được trị tuyệt đối thành $a\cos t$ (hơn nữa $\sin t$ đơn ánh trên đoạn này). Nếu chọn $[0, \pi]$, $\cos t$ đổi dấu tại $\frac{\pi}{2}$ và $\sin t$ không có hàm ngược duy nhất.
3. Vì $t = \tan\frac{x}{2}$ thường tạo ra phân thức bậc cao (mẫu $(1+t^2)^k$) phải phân tích rất dài, trong khi tách thừa số lẻ hoặc hạ bậc giải quyết nhanh hơn nhiều. Chỉ dùng $t = \tan\frac{x}{2}$ như "vũ khí cuối cùng".

</details>
</div>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các phép thế chuẩn).**

1. **Phép thế lượng giác** (với $a > 0$):

| Biểu thức | Phép thế | Miền chọn $t$ | Đồng nhất thức dùng |
|---|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin t$ | $t\in\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]$ | $1-\sin^2 t=\cos^2 t$ |
| $\sqrt{a^2+x^2}$ | $x=a\tan t$ | $t\in\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)$ | $1+\tan^2 t=\dfrac{1}{\cos^2 t}$ |
| $\sqrt{x^2-a^2}$ | $x=\dfrac{a}{\cos t}$ | $t\in\left[0,\dfrac{\pi}{2}\right) \cup \left[\pi, \dfrac{3\pi}{2}\right)$ | $\dfrac{1}{\cos^2 t}-1=\tan^2 t$ |

2. **Phép thế Weierstrass (vạn năng):** Với $t=\tan\dfrac{x}{2}$, $x\in(-\pi,\pi)$:

$$\sin x=\frac{2t}{1+t^2},\qquad\cos x=\frac{1-t^2}{1+t^2},\qquad dx=\frac{2\,dt}{1+t^2}.$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính trực giao của hệ hàm lượng giác).** Với mọi số nguyên dương $m,n$:

$$\int_0^{2\pi}\sin mx\sin nx\,dx=\int_0^{2\pi}\cos mx\cos nx\,dx=\begin{cases}0,&m\ne n,\\ \pi,&m=n,\end{cases}\qquad\int_0^{2\pi}\sin mx\cos nx\,dx=0 .$$

</div>

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1 (trường hợp tích $\sin$).** Dùng công thức biến tích thành tổng:

$$\sin mx\sin nx = \frac{1}{2}\bigl(\cos(m-n)x - \cos(m+n)x\bigr).$$

- Khi $m\ne n$: cả $m-n$ và $m+n$ đều là số nguyên khác $0$. Vì $\int_0^{2\pi}\cos kx\,dx=\Big[\tfrac{\sin kx}{k}\Big]_0^{2\pi}=0$ với mọi số nguyên $k\ne 0$, nên tích phân bằng $0$.
- Khi $m=n$: $\sin^2 nx = \frac{1}{2}(1-\cos 2nx)$, nên $\int_0^{2\pi}\tfrac{1}{2}(1-\cos 2nx)\,dx=\pi - 0 = \pi$.

Hai đẳng thức còn lại chứng minh hoàn toàn tương tự bằng $\cos mx\cos nx=\tfrac{1}{2}\bigl(\cos(m-n)x+\cos(m+n)x\bigr)$ và $\sin mx\cos nx=\tfrac{1}{2}\bigl(\sin(m+n)x+\sin(m-n)x\bigr)$.
</div>

**Bản chất toán học:** Định lý 1 cho thấy các sóng điều hòa $\sin nx, \cos nx$ có tần số khác nhau thì **"vuông góc" (trực giao)** với nhau trên một chu kỳ $[0, 2\pi]$. Chính sự triệt tiêu chéo này giúp ta tách từng tần số ra khỏi một tín hiệu hỗn hợp—nền tảng của chuỗi Fourier và nén âm thanh/hình ảnh.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lũy thừa của $\sin$ và $\cos$).**

- **Lũy thừa lẻ:** $\int\sin^3 x\,dx=\int(1-\cos^2 x)\sin x\,dx$. Đặt $u=\cos x$ ($du=-\sin x\,dx$): $-\int(1-u^2)\,du=-\cos x+\dfrac{\cos^3 x}{3}+C$.
- **Cả hai lũy thừa chẵn:** $\int\sin^2 x\cos^2 x\,dx=\int\dfrac{\sin^2 2x}{4}\,dx=\int\dfrac{1-\cos 4x}{8}\,dx=\dfrac{x}{8}-\dfrac{\sin 4x}{32}+C$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Diện tích hình elip).** Elip $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ có diện tích $4\displaystyle\int_0^a\frac{b}{a}\sqrt{a^2-x^2}\,dx$. Đặt $x=a\sin t$, $dx=a\cos t\,dt$, $t$ đi từ $0$ đến $\tfrac{\pi}{2}$:

$$4\frac{b}{a}\int_0^{\pi/2}a^2\cos^2 t\,dt=4ab\cdot\frac{\pi}{4}=\pi ab .$$

Với $a=b=1$: $\int_0^1\sqrt{1-x^2}\,dx=\tfrac{\pi}{4}$, đúng bằng một phần tư diện tích hình tròn đơn vị!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Khử căn $\sqrt{x^2+a^2}$).** Tính $\int\dfrac{dx}{\sqrt{x^2+a^2}}$ ($a>0$).

Đặt $x=a\tan t$ với $t\in(-\tfrac{\pi}{2},\tfrac{\pi}{2})$: $dx=\dfrac{a\,dt}{\cos^2 t}$, $\sqrt{x^2+a^2}=\dfrac{a}{\cos t}$, được $\int\dfrac{dt}{\cos t}=\ln\left\lvert\dfrac{1}{\cos t}+\tan t\right\rvert+C$. Dùng tam giác vuông để quay về $x$: $\tan t = \dfrac{x}{a}$ và $\dfrac{1}{\cos t} = \dfrac{\sqrt{x^2+a^2}}{a}$, nên (gộp $-\ln a$ vào hằng số $C$):

$$\int\frac{dx}{\sqrt{x^2+a^2}}=\ln\left(x+\sqrt{x^2+a^2}\right)+C .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phép thế $t = \tan\frac{x}{2}$).** Tính $\int\dfrac{dx}{2+\cos x}$.

Thay $\cos x = \dfrac{1-t^2}{1+t^2}$ và $dx = \dfrac{2\,dt}{1+t^2}$:

$$\int\frac{2\,dt}{2(1+t^2)+1-t^2}=\int\frac{2\,dt}{t^2+3}=\frac{2}{\sqrt{3}}\arctan\frac{t}{\sqrt{3}}+C = \frac{2}{\sqrt{3}}\arctan\left(\frac{\tan(x/2)}{\sqrt{3}}\right)+C\quad\text{trên }(-\pi,\pi).$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cẩn thận với điểm gián đoạn.** Nếu thay cận "ngây thơ" vào Ví dụ 4 trên đoạn $[0, 2\pi]$: $\tan\pi=\tan 0=0$, nên kết quả bằng $0$. Điều này vô lý vì hàm dưới dấu tích phân dương hoàn toàn! Nguyên nhân là công thức nguyên hàm trên chỉ đúng trên $(-\pi,\pi)$, còn $\tan(x/2)$ bị gián đoạn tại $x=\pi$. Cách tính đúng: do tính đối xứng của $\cos x$, $\int_0^{2\pi}=2\int_0^\pi$, và khi $x\to\pi^-$ thì $\tan(x/2)\to+\infty$:

$$\int_0^{2\pi}\frac{dx}{2+\cos x}=2\cdot\frac{2}{\sqrt{3}}\cdot\frac{\pi}{2}=\frac{2\pi}{\sqrt{3}}\approx 3.628 .$$

</div>

## 6. Ứng dụng

Từ phân tích phổ âm thanh đến tính điện trường của dây dẫn, các tích phân lượng giác và vô tỷ xuất hiện dày đặc trong khoa học và kỹ thuật.

### Nhóm A – Xử lý tín hiệu, Học máy và Kỹ thuật điện

- **Xử lý tín hiệu và Học máy (Chuỗi Fourier):** Định lý 1 khẳng định các hàm $1,\cos x,\sin x,\cos 2x,\dots$ trực giao với nhau trên $[0,2\pi]$. Nhờ đó biên độ của tín hiệu $f$ tại tần số $n$ tách biệt hoàn toàn với các tần số khác và tính được qua tích phân: $a_n=\tfrac{1}{\pi}\int_0^{2\pi}f(x)\cos nx\,dx$. Đặc trưng Fourier (Fourier features) và phổ tần số của âm thanh trong học máy dựa trên đúng tính chất này.
- **Kỹ thuật điện (Điện áp hiệu dụng RMS):** Tích phân $\int_0^{2\pi}\sin^2 t\,dt=\pi$ cho giá trị trung bình của $\sin^2 t$ trên một chu kỳ bằng $\tfrac{1}{2}$: lấy căn bậc hai ta có hệ số $\tfrac{1}{\sqrt{2}}$ trong công thức điện áp hiệu dụng $V_{\text{rms}} = V_0/\sqrt{2}$ (bài 06_04).

### Nhóm B – Vật lý

**Điện trường của dây thẳng tích điện.** Một dây thẳng dài $2L$ có mật độ điện tích đều $\lambda$, xét điểm cách dây một khoảng $a$ trên đường trung trực. Thành phần vuông góc của điện trường là:

$$E=k\lambda a\int_{-L}^{L}\frac{dx}{(x^2+a^2)^{3/2}}.$$

Thế $x=a\tan t$ cho nguyên hàm $\displaystyle\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}$, nên $E=\dfrac{2k\lambda L}{a\sqrt{L^2+a^2}}$. Khi dây dài vô hạn ($L\to\infty$), $E\to\dfrac{2k\lambda}{a}$, khớp với định luật Gauss trong tĩnh điện học.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int\cos^3 x\,dx$ và $\int_0^\pi\sin^2 x\,dx$.
2. Tính $\int\dfrac{dx}{\sqrt{4-x^2}}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\sin x-\dfrac{\sin^3 x}{3}+C$; $\dfrac{\pi}{2}$.
2. Đặt $x=2\sin t$: $\arcsin\dfrac{x}{2}+C$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\int\dfrac{x^2}{\sqrt{1-x^2}}\,dx$.
4. Tính $\int\dfrac{dx}{1+\sin x}$ bằng phép thế $t=\tan\frac{x}{2}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Đặt $x=\sin t$: $\int\sin^2 t\,dt=\tfrac{t}{2}-\tfrac{\sin 2t}{4}$, tức $\dfrac{\arcsin x-x\sqrt{1-x^2}}{2}+C$.
4. $\displaystyle\int\frac{2\,dt}{(1+t)^2}=-\frac{2}{1+\tan(x/2)}+C$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $\int_0^{2\pi}\cos mx\cos nx\,dx=0$ với $m\ne n$, và tính $\int_0^{2\pi}(3\sin x+4\cos 2x)^2\,dx$.
6. Chứng minh $\displaystyle\int_0^{2\pi}\frac{dx}{a+b\cos x}=\frac{2\pi}{\sqrt{a^2-b^2}}$ với $a>\lvert b\rvert$, và áp dụng với $a=5$, $b=3$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Dùng công thức biến tích thành tổng. Khai triển bình phương, các tích chéo $\sin x\cos 2x$ có tích phân bằng $0$ theo Định lý 1: kết quả $9\pi+16\pi=25\pi$.
6. Làm như Ví dụ 4 và lời cảnh báo: tính $2\int_0^\pi$, thế $t=\tan\frac{x}{2}$ cho $\displaystyle 2\int_0^\infty\frac{2\,dt}{(a+b)+(a-b)t^2}=\frac{2\pi}{\sqrt{a^2-b^2}}$. Với $a=5$, $b=3$: $\dfrac{\pi}{2}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Cho ba tích phân: (a) $\int\dfrac{x\,dx}{\sqrt{9-x^2}}$, (b) $\int\dfrac{dx}{\sqrt{9-x^2}}$, và (c) $\int\dfrac{dx}{\sqrt{9-x^2+2x}}$. Bài nào dùng đổi biến sơ cấp $u = \dots$, bài nào dùng phép thế lượng giác ngay, và bài nào cần hoàn thành bình phương trước?
8. *(Tư duy phản biện)* Khi tính $\int \dfrac{dx}{x\sqrt{x^2-1}}$ trên miền $x < -1$, một bạn đặt $x = \dfrac{1}{\cos t}$ với $t \in (0, \pi/2)$, thay $\sqrt{x^2-1} = \tan t$ và kết luận nguyên hàm là $\operatorname{arcsec} x + C$ (tức $\arccos(1/x) + C$). Kết quả này có đúng dấu cho $x < -1$ không?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. (a) Có $x\,dx$ ở tử nên đặt $u = 9-x^2$ (ra $-\sqrt{9-x^2}+C$). (b) Đặt $x = 3\sin t$ (ra $\arcsin\frac{x}{3}+C$). (c) Viết $9+2x-x^2 = 10 - (x-1)^2$, hoàn thành bình phương rồi đặt $x-1 = \sqrt{10}\sin t$.
8. Cần cẩn thận dấu! Khi $x < -1$, đạo hàm của $\arccos(1/x)$ là $\frac{-1}{\sqrt{1-1/x^2}}\cdot\left(-\frac{1}{x^2}\right) = \frac{1}{x^2\sqrt{1-1/x^2}} = \frac{1}{\lvert x\rvert\sqrt{x^2-1}} = -\frac{1}{x\sqrt{x^2-1}}$ (vì $\lvert x\rvert = -x$). Do đó nguyên hàm đúng trên $x < -1$ là $-\arccos(1/x) + C$ (hoặc $\operatorname{arcsec}\lvert x\rvert$ kèm dấu, hay $\arctan\sqrt{x^2-1}$ có xét dấu).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Hàm Hyperbolic thay cho lượng giác)* Khi gặp $\sqrt{x^2+a^2}$, thay vì $x = a\tan t$, ta có thể dùng phép thế hyperbolic $x = a\sinh u$ (với $\cosh^2 u - \sinh^2 u = 1$). Hãy tính lại $\int\dfrac{dx}{\sqrt{x^2+a^2}}$ bằng $x = a\sinh u$ và giải thích vì sao kết quả khớp với $\ln(x+\sqrt{x^2+a^2}) + C$ (Ví dụ 3).
10. *(Tích phân không sơ cấp)* Dùng phép thế lượng giác cho $\int \sqrt{1 - k^2\sin^2\theta}\,d\theta$ (chu vi hình elip thực tế, khi tính độ dài cung ở bài 06_02), ta vẫn không tìm được nguyên hàm sơ cấp! Đây là **tích phân elliptic loại 2**—hãy nêu lý do vì sao diện tích elip tính được sơ cấp (Ví dụ 2) nhưng chu vi elip thì không.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Đặt $x = a\sinh u \implies dx = a\cosh u\,du$ và $\sqrt{x^2+a^2} = a\cosh u$. Tích phân thành $\int du = u + C = \operatorname{arsinh}(x/a) + C = \ln\left(\frac{x+\sqrt{x^2+a^2}}{a}\right) + C$, trùng với Ví dụ 3!
10. Diện tích elip chỉ tích phân $y = \frac{b}{a}\sqrt{a^2-x^2}$ (khử được thành $\cos^2 t$). Còn chu vi elip tích phân $\sqrt{1 + (y')^2} = \sqrt{\frac{a^2 - (1-b^2/a^2)x^2}{a^2-x^2}}$, sau khi đặt $x = a\sin t$ vẫn còn thừa $\sqrt{1 - e^2\sin^2 t}$ (với tâm sai $e$), là một hàm vô tỷ bậc $4$ theo $\sin t$ không thể biểu diễn bằng hàm sơ cấp.
{: start="9"}

</details>

### Bài tập bổ sung (phong cách Demidovich)

7. Tính $\displaystyle\int \frac{dx}{\cos x}$ và $\displaystyle\int \tan^3 x\,dx$.
8. Tính $\displaystyle\int \frac{dx}{2+\sin x+\cos x}$ bằng phép thế vạn năng $t=\tan\dfrac{x}{2}$.
9. Tính $\displaystyle\int \frac{dx}{(1+x^2)^{3/2}}$ bằng phép thế lượng giác $x=\tan\theta$.
10. Tính $\displaystyle\int \sqrt{a^2-x^2}\,dx$ ($a>0$) bằng $x=a\sin\theta$, từ đó suy ra diện tích hình tròn bán kính $a$.
11. Tính $\displaystyle\int \frac{dx}{x+\sqrt{x^2+x+1}}$ bằng phép thế Euler $\sqrt{x^2+x+1}=t-x$.
12. Tính $\displaystyle\int_0^{\pi/2} \frac{\sin^3 x}{\sin^3 x + \cos^3 x}\,dx$ và $\displaystyle\int \frac{dx}{\sqrt{x^2+4x+5}}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) $\ln\lvert\sec x+\tan x\rvert+C$. (b) $\int\tan x(\sec^2 x-1)\,dx = \dfrac{1}{2}\tan^2 x + \ln\lvert\cos x\rvert + C$.
8. Thế $t=\tan\frac{x}{2}$ đưa về $\int\dfrac{2\,dt}{t^2+2t+3} = \sqrt{2}\arctan\dfrac{\tan(x/2)+1}{\sqrt{2}}+C$.
9. Thế $x=\tan\theta$: $\int\cos\theta\,d\theta = \sin\theta + C = \dfrac{x}{\sqrt{1+x^2}} + C$.
10. $\dfrac{x}{2}\sqrt{a^2-x^2} + \dfrac{a^2}{2}\arcsin\dfrac{x}{a} + C$; diện tích nửa hình tròn trên $[-a,a]$ là $\dfrac{\pi a^2}{2}$, cả hình tròn là $\pi a^2$.
11. Đặt $t=x+\sqrt{x^2+x+1}$, suy ra $x=\dfrac{t^2-1}{2t+1}$, $dx=\dfrac{2(t^2+t+1)}{(2t+1)^2}\,dt$. Phân tích hữu tỷ cho $2\ln\lvert t\rvert - \dfrac{3}{2}\ln\lvert 2t+1\rvert + \dfrac{3}{2(2t+1)} + C$.
12. (a) Đổi biến $u=\dfrac{\pi}{2}-x$ cho $\dfrac{\pi}{4}$. (b) $\ln\big(x+2+\sqrt{x^2+4x+5}\big)+C$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Phép thế Euler cho $\sqrt{ax^2 + bx + c}$

Khi hàm dưới dấu tích phân chứa $\sqrt{ax^2 + bx + c}$ không thể khử ngay bằng lượng giác, Demidovich (Chương 4, §9) dùng **phép thế Euler thứ nhất** (khi $a > 0$): đặt $\sqrt{ax^2 + bx + c} = \pm \sqrt{a}\,x + t$, biến đổi tích phân về dạng **hữu tỷ** theo $t$.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Tính $I = \int \dfrac{dx}{\sqrt{x^2 + 1}}$.

Đặt $\sqrt{x^2 + 1} = t - x \implies x^2 + 1 = t^2 - 2tx + x^2 \implies x = \dfrac{t^2 - 1}{2t}$, $dx = \dfrac{t^2 + 1}{2t^2}\,dt$, và $\sqrt{x^2 + 1} = \dfrac{t^2 + 1}{2t}$. Khi đó:
$$I = \int \frac{dt}{t} = \ln\lvert t\rvert + C = \ln\left(x + \sqrt{x^2 + 1}\right) + C.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Lũy thừa $\sin, \cos$:** Lũy thừa lẻ $\to$ tách một thừa số rồi đổi biến; cả hai lũy thừa chẵn $\to$ hạ bậc. Tích khác tần số $\to$ biến tích thành tổng; hệ $\sin nx, \cos nx$ trực giao trên $[0, 2\pi]$.
- **Phép thế lượng giác (từ tam giác vuông Pythagoras):** $\sqrt{a^2-x^2} \to x=a\sin t$; $\sqrt{a^2+x^2} \to x=a\tan t$; $\sqrt{x^2-a^2} \to x=a/\cos t$ (luôn kiểm tra miền góc để bỏ trị tuyệt đối đúng dấu).
- **Phép thế Weierstrass:** $t=\tan\frac{x}{2}$ biến mọi hàm hữu tỷ của $\sin x,\cos x$ thành hàm hữu tỷ của $t$, nhưng chỉ đúng trên $(-\pi,\pi)$—phải tách cận nếu miền tích phân đi qua điểm gián đoạn $\pm\pi$.
</div>
