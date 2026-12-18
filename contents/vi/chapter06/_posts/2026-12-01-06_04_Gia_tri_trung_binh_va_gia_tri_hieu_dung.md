---
layout: post
title: "Giá trị trung bình và giá trị hiệu dụng"
chapter: '06'
order: 4
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Giá trị trung bình của hàm trên một đoạn, định lý giá trị trung bình cho tích phân, và giá trị hiệu dụng (RMS) của dòng điện xoay chiều."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính giá trị trung bình của một hàm liên tục (hoặc khả tích) trên đoạn $[a, b]$ và hiểu ý nghĩa "san phẳng diện tích";
- phát biểu và chứng minh định lý giá trị trung bình cho tích phân;
- tính giá trị hiệu dụng (RMS) và giải thích vì sao điện áp lưới 220 V có biên độ khoảng 311 V;
- nhận ra MSE, RMSE trong học máy và kỳ vọng trong xác suất là những trường hợp đặc biệt của trung bình tích phân.

</div>

## 1. Bài toán mở đầu: Trung bình của vô hạn giá trị và bí ẩn con số 220 V

Hãy xét hai câu hỏi quen thuộc nhưng ẩn chứa hai khái niệm trung bình hoàn toàn khác nhau:

1. **Nhiệt độ trung bình trong ngày:** Nếu bạn đo nhiệt độ mỗi giờ được $24$ số liệu, trung bình là $\tfrac{1}{24}\sum_{i=1}^{24} T_i$. Nhưng nhiệt độ ngoài trời biến thiên *liên tục* tại vô hạn thời điểm trong ngày. Làm sao tính trung bình của vô hạn giá trị?
2. **Bí ẩn con số 220 V trên ổ điện:** Điện áp lưới xoay chiều ở Việt Nam biến thiên theo hàm sin: $v(t) = V_0\sin(\omega t)$, nửa chu kỳ dương và nửa chu kỳ âm đối xứng nhau. Nếu lấy trung bình cộng thông thường trên một chu kỳ, $\bar v = 0\text{ V}$! Vậy tại sao dòng điện có trung bình bằng $0$ lại làm ấm đun nước sôi sùng sục, và con số **220 V** ghi trên thiết bị điện thực chất đo đại lượng gì?

## 2. Trực giác hình học và vật lý

![Giá trị trung bình và giá trị hiệu dụng RMS trên sin x]({{ site.baseurl }}/img/chapter06/06_04_avg_rms_value.svg)
*Trên $[0, \pi]$, giá trị trung bình của $\sin x$ là $\frac{2}{\pi} \approx 0{,}637$ còn giá trị hiệu dụng $\text{RMS} = \frac{1}{\sqrt{2}} \approx 0{,}707$.*

1. **Chuyển từ rời rạc sang liên tục (Giá trị trung bình):** Chia $[a, b]$ thành $n$ khoảng đều nhau $\Delta x = \tfrac{b-a}{n}$ và lấy mẫu $f(x_i)$. Trung bình cộng của $n$ mẫu là:
   $$\frac{1}{n}\sum_{i=1}^n f(x_i) = \frac{1}{b-a}\sum_{i=1}^n f(x_i)\,\Delta x \xrightarrow{n \to \infty} \frac{1}{b-a}\int_a^b f(x)\,dx.$$
   Về mặt hình học, $\bar f$ chính là **chiều cao của một hình chữ nhật** có đáy $[a, b]$ và có *cùng diện tích (có dấu)* với miền nằm dưới đồ thị $y = f(x)$ — giống như ta san phẳng các đỉnh đồi để lấp đầy các thung lũng cho đến khi mặt nước nằm ngang ở độ cao $\bar f$.

2. **Tại sao điện xoay chiều cần bình phương trước khi lấy trung bình (RMS)?** Công suất tỏa nhiệt trên điện trở $R$ là $P(t) = \dfrac{v(t)^2}{R}$. Dù điện áp $v(t)$ âm hay dương, $v(t)^2$ luôn không âm: dòng điện chạy xuôi hay chạy ngược đều làm nóng dây điện trở! Để tìm một điện áp *một chiều* tương đương tạo ra cùng công suất tỏa nhiệt trung bình, ta phải:
   - **Bình phương** tín hiệu ($v^2$, *Square*),
   - **Lấy trung bình** trên một chu kỳ (*Mean*),
   - **Khai căn bậc hai** (*Root*) để đưa kết quả về đúng đơn vị Volt.
   Đó chính là tên gọi **Root Mean Square (RMS)** — giá trị hiệu dụng.

### Video ngắn: Giá trị trung bình và giá trị hiệu dụng RMS

{% include reel.html src="calc-0604-average-rms-value.mp4" caption="San phẳng diện tích dưới đường cong để tìm giá trị trung bình, định lý giá trị trung bình tích phân và giá trị hiệu dụng RMS của dòng điện xoay chiều 220 V (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0604-avg-rms-comparison.mp4" subtitle="calc-0604-avg-rms-comparison.vtt" caption="So sánh giá trị trung bình f_avg và giá trị hiệu dụng RMS, giải mã điện áp đỉnh 311 V từ ổ cắm 220 V và bất đẳng thức |f_avg| ≤ f_RMS (video có lời thuyết minh, khoảng 3 phút 3 giây)." %}

## 3. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giá trị trung bình).** Giá trị trung bình của hàm khả tích $f$ trên đoạn $[a, b]$ ($a < b$) là:

$$\bar f = \frac{1}{b-a}\int_a^b f(x)\,dx.$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Giá trị hiệu dụng, RMS).** Giá trị hiệu dụng (*root mean square*) của $f$ trên $[a, b]$ là:

$$f_{\text{rms}} = \sqrt{\frac{1}{b-a}\int_a^b f(x)^2\,dx}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Giá trị trung bình cho tích phân).** Nếu $f$ **liên tục** trên đoạn đóng $[a, b]$ thì tồn tại ít nhất một điểm $c \in [a, b]$ sao cho:

$$f(c) = \bar f = \frac{1}{b-a}\int_a^b f(x)\,dx.$$
</div>

## 4. Chứng minh và bản chất toán học: "Tại sao lại thế?"

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Vì $f$ liên tục trên đoạn đóng $[a, b]$, theo Định lý Weierstrass, $f$ đạt giá trị nhỏ nhất $m$ và giá trị lớn nhất $M$ trên $[a, b]$. Theo tính chất chặn của tích phân (bài 04_02):

$$m(b-a) \le \int_a^b f(x)\,dx \le M(b-a) \implies m \le \bar f \le M.$$

Theo Định lý giá trị trung gian (bài 01_06), một hàm liên tục nhận mọi giá trị nằm giữa $m$ và $M$. Do đó tồn tại $c \in [a, b]$ sao cho $f(c) = \bar f$.
</div>

**Hai điểm cần lưu ý:**
1. **Giả thiết liên tục là bắt buộc:** Nếu hàm bị gián đoạn, Định lý 1 có thể sai. Chẳng hạn hàm bằng $0$ trên $[0, 1)$ và bằng $1$ trên $[1, 2]$ có giá trị trung bình $\bar f = \tfrac{1}{2}$, nhưng bản thân hàm chỉ nhận giá trị $0$ và $1$, không bao giờ đạt $\tfrac{1}{2}$.
2. **Liên hệ với Định lý Lagrange:** Nếu $F$ là một nguyên hàm của $f$ trên $[a, b]$, thì $\tfrac{1}{b-a}\int_a^b f(x)\,dx = \tfrac{F(b)-F(a)}{b-a}$. Vậy $f(c) = \bar f$ chính là $F'(c) = \tfrac{F(b)-F(a)}{b-a}$ — Định lý giá trị trung bình cho tích phân thực chất là Định lý Lagrange viết dưới ngôn ngữ tích phân!

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Trung bình của $f(x)=x^2$ trên $[0,3]$ là $\bar f=\tfrac{1}{3}\int_0^3 x^2\,dx=3$. Điểm $c\in[0,3]$ thỏa $c^2=3$ là $c=\sqrt{3}\approx 1.73$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhiệt độ trong ngày).** Nhiệt độ $T(t)=25+5\sin\dfrac{\pi t}{12}$ (°C), $t$ tính bằng giờ từ $6$ giờ sáng. Trung bình cả ngày ($0\le t\le 24$): phần $\sin$ có tích phân $0$ trên một chu kỳ, nên $\bar T=25\text{ °C}$. Trung bình $12$ giờ ban ngày ($0 \le t \le 12$):

$$\bar T=25+\frac{1}{12}\int_0^{12}5\sin\frac{\pi t}{12}\,dt=25+\frac{1}{12}\cdot\frac{120}{\pi}=25+\frac{10}{\pi}\approx 28.2\ \text{°C}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Điện xoay chiều 220 V).** Xét $v(t)=V_0\sin(\omega t)$, chu kỳ $T=\tfrac{2\pi}{\omega}$. Vì $\sin^2(\omega t)$ có giá trị trung bình bằng $\tfrac{1}{2}$ trên một chu kỳ (bài 05_04):

$$v_{\text{rms}}=\sqrt{\frac{1}{T}\int_0^T V_0^2\sin^2(\omega t)\,dt}=\frac{V_0}{\sqrt{2}}.$$

Lưới điện Việt Nam ghi $220\text{ V}$ là giá trị hiệu dụng; vậy biên độ cực đại thực sự của điện áp là $V_0 = 220\sqrt{2}\approx 311\text{ V}$. Một bóng đèn sợi đốt $100\text{ W}$ dùng điện áp hiệu dụng $220\text{ V}$ có điện trở $R=\tfrac{220^2}{100}=484\ \Omega$.
</div>

## 5. Khám phá quy luật: So sánh $\bar f$ và $f_{\text{rms}}$ trên các dạng sóng

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét $4$ dạng tín hiệu có cùng biên độ $V_0 > 0$ trên một chu kỳ $[0, T]$:
1. **Điện một chiều không đổi:** $f(t) = V_0$.
2. **Sóng vuông đối xứng:** $f(t) = +V_0$ trên nửa đầu chu kỳ, $-V_0$ trên nửa sau.
3. **Sóng sin:** $f(t) = V_0\sin(2\pi t/T)$.
4. **Sóng tam giác đối xứng:** tăng tuyến tính từ $-V_0$ đến $+V_0$ (tỷ lệ với $t$).

| Dạng tín hiệu | Trung bình $\bar f$ | Giá trị hiệu dụng $f_{\text{rms}}$ | Hệ số đỉnh ($V_0 / f_{\text{rms}}$) |
|---|---|---|---|
| Một chiều $V_0$ | $V_0$ | $V_0$ | $1.000$ |
| Sóng vuông $\pm V_0$ | $0$ | $V_0$ | $1.000$ |
| Sóng sin $V_0\sin(\omega t)$ | $0$ | $V_0/\sqrt{2} \approx 0.707\,V_0$ | $\sqrt{2} \approx 1.414$ |
| Sóng răng cưa / tam giác | $0$ | $V_0/\sqrt{3} \approx 0.577\,V_0$ | $\sqrt{3} \approx 1.732$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Trong cả $4$ trường hợp, mối quan hệ bất đẳng thức giữa $\lvert \bar f\rvert$ và $f_{\text{rms}}$ là gì?
2. Tại sao sóng vuông $\pm V_0$ có $\bar f = 0$ nhưng lại tỏa nhiệt mạnh ngang bằng điện một chiều $V_0$?
3. Với cùng giá trị hiệu dụng $220\text{ V}$, sóng nào đòi hỏi lớp vỏ cách điện chịu được điện áp đỉnh $V_0$ cao nhất?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Luôn có $\lvert \bar f\rvert \le f_{\text{rms}}$; dấu bằng chỉ xảy ra khi $f$ là hằng số (như điện một chiều $V_0$).
2. Vì $f(t)^2 = V_0^2$ tại mọi thời điểm (trừ điểm đổi dấu), nên công suất tỏa nhiệt $V_0^2/R$ không hề giảm đi khi đảo chiều dòng điện.
3. Sóng tam giác/răng cưa có hệ số đỉnh cao nhất ($\sqrt{3} \approx 1.732$), nên để đạt $f_{\text{rms}} = 220\text{ V}$, đỉnh của nó lên tới $220\sqrt{3} \approx 381\text{ V}$ (cao hơn mức $311\text{ V}$ của sóng sin).

</details>
</div>

## 6. Ứng dụng

### Nhóm A – Vật lý và Kinh tế

- **Vật lý (Vận tốc trung bình):** Giá trị trung bình của vận tốc $v(t) = s'(t)$ trên $[t_1, t_2]$ là $\tfrac{1}{t_2-t_1}\int_{t_1}^{t_2} v(t)\,dt = \tfrac{s(t_2)-s(t_1)}{t_2-t_1}$, khớp hoàn toàn với định nghĩa vận tốc trung bình. Định lý 1 khẳng định luôn có thời điểm vận tốc tức thời bằng vận tốc trung bình.
- **Kinh tế (Tồn kho trung bình):** Kho nhận $600$ sản phẩm đầu mỗi tháng ($30$ ngày), bán đều nên lượng tồn kho tại ngày $t$ là $I(t)=600-20t$. Tồn kho trung bình là $\tfrac{1}{30}\int_0^{30}(600-20t)\,dt=300$ sản phẩm; chi phí lưu kho hàng tháng được tính theo con số này.

### Nhóm B – Học máy và Xác suất

- **Học máy (MSE và RMSE):** Sai số bình phương trung bình $\text{MSE}=\tfrac{1}{n}\sum(y_i-\hat y_i)^2$ là bản rời rạc của $\tfrac{1}{b-a}\int_a^b \bigl(f(x)-\hat f(x)\bigr)^2\,dx$, và $\text{RMSE} = \sqrt{\text{MSE}}$ chính là **giá trị hiệu dụng (RMS) của phần dư**. Dùng bình phương giúp phạt nặng các sai số lớn và giữ cho hàm mất mát khả vi trơn.
- **Xác suất (Kỳ vọng có trọng số):** Với biến ngẫu nhiên có mật độ $p(x)$, kỳ vọng $E[g(X)] = \int g(x)p(x)\,dx$ là "trung bình có trọng số"; trường hợp phân phối đều trên $[a, b]$ ($p(x)=\tfrac{1}{b-a}$) cho lại đúng Định nghĩa 1.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính giá trị trung bình của $\sin x$ trên $[0,\pi]$.
2. Tính giá trị trung bình của $\tfrac{1}{x}$ trên $[1,e]$.
3. Tìm $c$ trong Định lý 1 cho $f(x)=\sqrt{x}$ trên $[0,4]$.
4. Tính giá trị hiệu dụng của sóng răng cưa $f(t)=t$ trên $[0,1]$ và của sóng vuông nhận giá trị $\pm V$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\tfrac{1}{\pi}\cdot 2=\tfrac{2}{\pi}\approx 0.637$.
2. $\tfrac{1}{e-1}\approx 0.582$.
3. $\bar f=\tfrac{1}{4}\cdot\tfrac{2}{3}\cdot 8=\tfrac{4}{3}$, nên $\sqrt{c}=\tfrac{4}{3}$, $c=\tfrac{16}{9}$.
4. $\sqrt{\int_0^1t^2\,dt}=\tfrac{1}{\sqrt{3}}\approx 0.577$; sóng vuông có $f^2=V^2$ nên RMS bằng $V$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

5. Một hàm số $f$ liên tục trên $[0, 10]$ có giá trị trung bình $\bar f = 4$. Có thể kết luận gì về dấu của $\int_0^{10} (f(x) - 4)\,dx$? Giải thích ý nghĩa hình học của kết quả này.
{: start="5"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

5. $\int_0^{10} (f(x) - 4)\,dx = \int_0^{10} f(x)\,dx - 4\cdot 10 = 10\bar f - 40 = 0$. Về hình học, tổng diện tích phần đồ thị $f$ nằm phía trên đường ngang $y = 4$ luôn bằng đúng tổng diện tích phần nằm phía dưới đường ngang $y = 4$.

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

6. *(Bài tập nâng cao)* Tính giá trị hiệu dụng của $f(t)=1+2\sin t$ trên $[0,2\pi]$. Vì sao không bằng $1+\tfrac{2}{\sqrt{2}}$?
7. *(Bài tập nâng cao)* Chứng minh $\lvert\bar f\rvert\le f_{\text{rms}}$ (gợi ý: xét $\int_a^b(f-\bar f)^2\,dx\ge 0$). Khi nào dấu bằng xảy ra (với $f$ liên tục)?
{: start="6"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

6. $f^2=1+4\sin t+4\sin^2t$, trung bình $1+0+2=3$, RMS $\sqrt{3}\approx 1.732$. Giá trị hiệu dụng không cộng tuyến tính: thành phần một chiều và xoay chiều trực giao nhau nên cộng theo định lý Pythagoras, $\sqrt{1^2+(\sqrt{2})^2}$.
7. Khai triển $\tfrac{1}{b-a}\int_a^b(f-\bar f)^2\,dx=f_{\text{rms}}^2-\bar f^2\ge 0$. Dấu bằng khi $f$ là hằng số (bài tập 6 bài 04_02). Đây chính là công thức "phương sai = trung bình bình phương $-$ bình phương trung bình".
{: start="6"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

8. *(Tư duy phản biện)* Xét hàm bậc thang $f(x) = -1$ với $x \in [0, 1)$ và $f(x) = 1$ với $x \in [1, 2]$. Một bạn khẳng định: *"Theo Định lý giá trị trung bình cho tích phân, vì $\bar f = 0$, nên chắc chắn có điểm $c \in [0, 2]$ mà $f(c) = 0$."* Khẳng định này đúng hay sai? Tại sao?
{: start="8"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

8. Sai. Hàm $f$ bị gián đoạn nhảy tại $x = 1$, không thỏa mãn giả thiết **liên tục** của Định lý 1. Giá trị trung bình $\bar f = \tfrac{1}{2}(-1 + 1) = 0$, nhưng $f(x)$ chỉ nhận hai giá trị $-1$ và $1$, không tồn tại $c$ nào để $f(c) = 0$.

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm: Định lý giá trị trung bình có trọng số & Chuỗi Fourier)* Trong Định lý 1, ta có $\int_a^b f(x)g(x)\,dx = f(c)\int_a^b g(x)\,dx$ nếu $f$ liên tục và $g \ge 0$ trên $[a, b]$. Ngoài ra, hãy quan sát bài tập 13 bên dưới: hai sóng $\sin(\omega t)$ và $\cos(2\omega t)$ có tích phân tích bằng $0$ trên một chu kỳ (*trực giao*). Nhờ tính trực giao này, giá trị bình phương trung bình của một tín hiệu âm thanh tổng hợp từ nhiều tần số đúng bằng tổng bình phương các biên độ hiệu dụng của từng tần số thành phần (Định lý Parseval)!
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Để chứng minh định lý trung bình có trọng số: với $m \le f(x) \le M$ và $g(x) \ge 0$, ta có $m\int_a^b g \le \int_a^b fg \le M\int_a^b g$. Nếu $\int_a^b g > 0$, chia cho $\int_a^b g$ rồi dùng định lý giá trị trung gian suy ra có $c \in [a, b]$ để $f(c) = \dfrac{\int_a^b f(x)g(x)\,dx}{\int_a^b g(x)\,dx}$.

</details>

**Bài tập bổ sung (phong cách Demidovich).**

10. Tính giá trị trung bình của $f(x)=x e^{-x^2}$ trên $[0,2]$ và viết phương trình xác định điểm $c\in(0,2)$ trong định lý giá trị trung bình cho tích phân.
11. Tính giá trị trung bình và giá trị hiệu dụng (RMS) của $f(x)=\cos^2 x$ trên $[0,\pi]$.
12. Một điện áp chỉnh lưu toàn phần có dạng $v(t)=V_0\lvert\sin(\omega t)\rvert$. Tính giá trị trung bình và giá trị hiệu dụng trên $[0, \pi/\omega]$.
13. Cho $f(t)=A\sin(\omega t)+B\cos(2\omega t)$ trên một chu kỳ $[0, 2\pi/\omega]$. Chứng minh $f_{\text{rms}}=\sqrt{\dfrac{A^2+B^2}{2}}$.
14. Tính giá trị trung bình của khoảng cách từ một điểm chọn đều trên $[0,L]$ đến một đầu mút và đến trung điểm của đoạn.
15. Cho $f$ liên tục trên $[a,b]$ với $m=\min_{[a,b]} f$, $M=\max_{[a,b]} f$. Chứng minh bất đẳng thức phương sai $(f_{\text{rms}})^2 - (\bar{f})^2 \le \dfrac{(M-m)^2}{4}$.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

10. $\bar{f}=\dfrac{1}{2}\int_0^2 x e^{-x^2}\,dx = \dfrac{1-e^{-4}}{4}$. Điểm $c\in(0,2)$ thỏa $c e^{-c^2}=\dfrac{1-e^{-4}}{4}$.
11. $\bar{f}=\dfrac{1}{\pi}\int_0^\pi\cos^2 x\,dx = \dfrac{1}{2}$; $f_{\text{rms}}=\sqrt{\dfrac{1}{\pi}\int_0^\pi\cos^4 x\,dx} = \sqrt{\dfrac{3}{8}}=\dfrac{\sqrt{6}}{4}$.
12. $V_{\text{avg}}=\dfrac{\omega}{\pi}\int_0^{\pi/\omega} V_0\sin(\omega t)\,dt = \dfrac{2V_0}{\pi}$; $V_{\text{rms}}=\sqrt{\dfrac{\omega}{\pi}\int_0^{\pi/\omega} V_0^2\sin^2(\omega t)\,dt}=\dfrac{V_0}{\sqrt{2}}$.
13. Vì $\int_0^{2\pi/\omega}\sin(\omega t)\cos(2\omega t)\,dt=0$, giá trị bình phương trung bình bằng $\dfrac{A^2}{2}+\dfrac{B^2}{2}$, suy ra $f_{\text{rms}}=\sqrt{\dfrac{A^2+B^2}{2}}$.
14. Đến đầu mút: $\dfrac{1}{L}\int_0^L x\,dx = \dfrac{L}{2}$. Đến trung điểm: $\dfrac{1}{L}\int_0^L \left\lvert x-\dfrac{L}{2}\right\rvert dx = \dfrac{L}{4}$.
15. Từ $(M-f(x))(f(x)-m)\ge 0$, lấy trung bình trên $[a,b]$ thu được $(f_{\text{rms}})^2 - (\bar{f})^2 \le (M-\bar{f})(\bar{f}-m) \le \dfrac{(M-m)^2}{4}$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Giá trị trung bình:** $\bar f=\tfrac{1}{b-a}\int_a^b f(x)\,dx$ — chiều cao hình chữ nhật có cùng diện tích có dấu với miền dưới đồ thị.
- **Định lý giá trị trung bình:** Nếu $f$ liên tục trên $[a,b]$, tồn tại $c\in[a,b]$ với $f(c)=\bar f$ (tương đương Định lý Lagrange cho nguyên hàm).
- **Giá trị hiệu dụng (RMS):** $f_{\text{rms}}=\sqrt{\tfrac{1}{b-a}\int_a^b f(x)^2\,dx}$; với sóng sin, $V_{\text{rms}} = V_0/\sqrt{2}$ (lưới $220\text{ V}$ có biên độ $311\text{ V}$).
- **Liên kết thống kê & học máy:** $f_{\text{rms}}^2 - \bar f^2 \ge 0$ chính là phương sai; MSE và RMSE là các trung bình tích phân của phần dư.
</div>
