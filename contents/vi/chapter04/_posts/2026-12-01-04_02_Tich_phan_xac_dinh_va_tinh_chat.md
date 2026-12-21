---
layout: post
title: "Tích phân xác định và tính chất"
chapter: '04'
order: 2
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Định nghĩa tích phân xác định là giới hạn của tổng Riemann, các lớp hàm khả tích, và các tính chất tuyến tính, cộng khoảng, so sánh, đối xứng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu định nghĩa tích phân xác định qua giới hạn của tổng Riemann khi bước chia lớn nhất tiến về $0$;
- phân biệt các lớp hàm khả tích (liên tục, đơn điệu, bị chặn có hữu hạn điểm gián đoạn) với hàm bị chặn không khả tích;
- vận dụng tính tuyến tính, cộng khoảng, so sánh, chặn và đối xứng để tính hoặc ước lượng tích phân;
- phân biệt độ dời và quãng đường đi được trong chuyển động.

</div>

## 1. Bài toán mở đầu: Cần một khái niệm độc lập với cách chia

Ở bài 04_01, tổng Riemann của $y = x^2$ trên $[0, 1]$ cùng tiến về $\dfrac{1}{3}$ với cả ba kiểu điểm mẫu trái, phải và giữa trên phân hoạch đều.

Tuy nhiên, trong thực tế, bài toán đặt ra phức tạp hơn:
- Các điểm đo thường **không cách đều nhau**.
- Vận tốc $v(t) = t - 2$ có thể **âm** khi vật đi lùi, rồi **dương** khi vật đi tới.
- Hàm số có thể có điểm nhảy bậc hoặc điểm gián đoạn.

**Câu hỏi đặt ra:** Làm sao định nghĩa một con số duy nhất cho "diện tích có dấu" mà **không phụ thuộc vào cách chia hay cách chọn điểm mẫu**? Và làm sao có bộ quy tắc tính toán nhanh để không phải lập tổng Riemann và lấy giới hạn mỗi lần?

## 2. Trực giác hình học: Độ mịn phân hoạch và diện tích có dấu

![Diện tích có dấu và tính cộng tính của tích phân xác định]({{ site.baseurl }}/img/chapter04/04_02_definite_integral_props.svg)
*Tích phân xác định tính diện tích có dấu: phần trên trục hoành mang dấu dương (xanh), phần dưới mang dấu âm (đỏ), và cộng tính qua điểm $c$.*

Để mọi tổng Riemann đều hội tụ về cùng một con số bất kể ta chia đều hay không đều, ta không chỉ đòi hỏi số đoạn $n \to \infty$, mà phải đòi hỏi **bề rộng của mảnh lớn nhất tiến về $0$**:

$$\lVert P\rVert = \max_{1\le i\le n} \Delta x_i \to 0.$$

Nếu $\lVert P\rVert$ nhỏ, mọi hình chữ nhật đều mảnh đi đồng loạt trên toàn bộ đoạn $[a, b]$.

Về mặt hình học, tích phân xác định $\int_a^b f(x)\,dx$ mang ba trực giác quan trọng:
1. **Diện tích có dấu:** Phần đồ thị nằm *trên* trục hoành đóng góp giá trị dương, phần nằm *dưới* trục hoành đóng góp giá trị âm.
2. **Hộp chữ nhật bao quanh:** Nếu $m \le f(x) \le M$ trên $[a, b]$, vùng dưới đồ thị luôn chứa hình chữ nhật cao $m$ và nằm gọn trong hình chữ nhật cao $M$, tức là diện tích bị chặn giữa $m(b-a)$ và $M(b-a)$.
3. **Tính đối xứng qua trục $Oy$ hoặc gốc $O$:** Trên đoạn đối xứng $[-a, a]$, hai nửa đồ thị của hàm lẻ triệt tiêu nhau hoàn toàn về $0$; còn của hàm chẵn thì bằng hai lần tích phân trên $[0, a]$.


### Video ngắn: Tích phân xác định và tính chất hình học

{% include reel.html src="calc-0402-definite-integral-properties.mp4" caption="Tích phân xác định, diện tích có dấu, hàm khả tích và đối xứng chẵn lẻ." %}

{% include reel.html src="calc-0402-signed-area-properties.mp4" subtitle="calc-0402-signed-area-properties.vtt" caption="Diện tích có dấu, 3 quy tắc đổi cận, đối xứng chẵn/lẻ, tính chất tuần hoàn, tính chất vua và 2 sai lầm kinh điển của tích phân xác định (video có lời thuyết minh, khoảng 3 phút 17 giây)." %}

## 3. Khám phá quy luật: Khi nào tổng Riemann hội tụ?

Hãy so sánh ba hàm số sau trên đoạn $[0, 1]$ khi $\lVert P\rVert \to 0$:

| Hàm số | Đặc điểm đồ thị | Tổng Riemann khi $\lVert P\rVert \to 0$ | Khả tích? |
|---|---|---|---|
| $f(x) = x^2$ | Liên tục trên $[0, 1]$ | Mọi cách chia và chọn $\xi_i$ đều hội tụ về $\dfrac{1}{3}$ | Có |
| $g(x) = \begin{cases} 1 & x = 0.5 \\ 0 & x \neq 0.5 \end{cases}$ | Gián đoạn tại đúng $1$ điểm | Nếu $\xi_i = 0.5$, đóng góp thêm $1\cdot \Delta x_i \le \lVert P\rVert \to 0$ | Có (bằng $0$) |
| $D(x) = \begin{cases} 1 & x \in \mathbb{Q} \\ 0 & x \notin \mathbb{Q} \end{cases}$ | Nhảy giữa $0$ và $1$ dày đặc khắp nơi | Chọn $\xi_i \in \mathbb{Q} \implies S = 1$; chọn $\xi_i \notin \mathbb{Q} \implies S = 0$ | **Không** |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Vì sao thay đổi giá trị của một hàm số tại hữu hạn điểm (như hàm $g(x)$) không làm thay đổi tích phân của nó?
2. Điểm khác biệt chính nào khiến hàm Dirichlet $D(x)$ không thể có giới hạn chung, dù nó bị chặn ($0 \le D(x) \le 1$)?
3. Không cần tính tổng Riemann, hãy đoán xem $\int_{-2}^2 (x^3 + 5)\,dx$ bằng bao nhiêu dựa trên trực giác đối xứng?

<details markdown="1">
<summary>Gợi ý phân tích khám phá</summary>

1. Một điểm gián đoạn chỉ nằm trong tối đa $2$ đoạn con của phân hoạch. Độ dài các đoạn con này không vượt quá $\lVert P\rVert$, nên sai lệch trong tổng Riemann tối đa cỡ $2M\lVert P\rVert \to 0$.
2. Trong *mọi* đoạn con nhỏ tùy ý $[x_{i-1}, x_i]$, luôn tồn tại cả số hữu tỷ lẫn số vô tỷ. Vì thế dù chia mịn đến đâu, người chọn $\xi_i$ hữu tỷ luôn ra $1$, còn người chọn $\xi_i$ vô tỷ luôn ra $0$: hai tổng không bao giờ tiến lại gần nhau.
3. Tách thành $\int_{-2}^2 x^3\,dx + \int_{-2}^2 5\,dx$. Hàm $x^3$ lẻ trên $[-2, 2]$ nên phần âm và dương triệt tiêu thành $0$; phần còn lại là hình chữ nhật rộng $4$, cao $5$, diện tích bằng $20$.

</details>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích phân xác định).** Với phân hoạch $P$, gọi $\lVert P\rVert=\max_i\Delta x_i$ là độ mịn (bước lớn nhất) của $P$. Hàm $f$ xác định trên $[a,b]$ gọi là khả tích (Riemann) nếu có số $I$ sao cho: với mọi $\varepsilon>0$ có $\delta>0$ để mọi tổng Riemann với $\lVert P\rVert<\delta$, bất kể chọn điểm mẫu thế nào, đều thoả $\left\lvert\sum f(\xi_i)\Delta x_i-I\right\rvert<\varepsilon$. Khi đó

$$\int_a^b f(x)\,dx=I=\lim_{\lVert P\rVert\to0}\sum_{i=1}^n f(\xi_i)\,\Delta x_i .$$

</div>

Ký hiệu $\int$ là chữ S kéo dài (sum), $dx$ nhắc đến $\Delta x$. Biến $x$ là **biến câm**: $\int_a^bf(x)\,dx=\int_a^bf(t)\,dt$.

Quy ước cận tích phân: $\int_a^af(x)\,dx=0$ và $\int_b^af(x)\,dx=-\int_a^bf(x)\,dx$.

### Tổng Darboux và tiêu chuẩn khả tích
{: #tong-darboux}

Cho $f \colon [a, b] \to \mathbb{R}$ bị chặn và $P = \{a = x_0 < x_1 < \dots < x_n = b\}$ là một phân hoạch của $[a, b]$. Trên mỗi đoạn con $[x_{i-1}, x_i]$, đặt

$$m_i = \inf_{[x_{i-1}, x_i]} f, \qquad M_i = \sup_{[x_{i-1}, x_i]} f .$$

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tổng Darboux).** Tổng Darboux dưới và tổng Darboux trên của $f$ ứng với phân hoạch $P$ là

$$L(f, P) = \sum_{i=1}^n m_i\,\Delta x_i, \qquad U(f, P) = \sum_{i=1}^n M_i\,\Delta x_i .$$
</div>

Vì $m_i \le f(\xi_i) \le M_i$ với mọi điểm mẫu $\xi_i$, mọi tổng Riemann ứng với $P$ đều bị kẹp: $L(f, P) \le \sum f(\xi_i)\,\Delta x_i \le U(f, P)$.

Phân hoạch $P'$ gọi là **tinh chế** của $P$ nếu $P \subset P'$.

<div class="textbook-theorem" markdown="1">
**Tính đơn điệu khi tinh chế.** Nếu $P'$ là tinh chế của $P$ thì

$$L(f, P) \le L(f, P') \le U(f, P') \le U(f, P).$$

Do đó $L(f, P_1) \le U(f, P_2)$ với hai phân hoạch bất kỳ $P_1, P_2$.
</div>

Thêm một điểm chia $c$ vào đoạn con $[x_{i-1}, x_i]$ thì $\inf$ trên mỗi đoạn con mới không nhỏ hơn $m_i$ và $\sup$ trên mỗi đoạn con mới không lớn hơn $M_i$, nên tổng dưới không giảm và tổng trên không tăng; lặp lại cho từng điểm thêm vào được bất đẳng thức trên. Với hai phân hoạch bất kỳ, $L(f, P_1) \le L(f, P_1 \cup P_2) \le U(f, P_1 \cup P_2) \le U(f, P_2)$.

Tập các tổng dưới bị chặn trên (bởi mọi tổng trên) và tập các tổng trên bị chặn dưới, nên tồn tại **tích phân dưới** và **tích phân trên**

$$\underline{\int_a^b} f = \sup_P L(f, P), \qquad \overline{\int_a^b} f = \inf_P U(f, P),$$

và luôn có $\underline{\int_a^b} f \le \overline{\int_a^b} f$.

<div class="textbook-statement" markdown="1">
**Tiêu chuẩn khả tích Darboux.** Hàm bị chặn $f$ khả tích trên $[a, b]$ khi và chỉ khi với mọi $\varepsilon > 0$, tồn tại phân hoạch $P$ của $[a, b]$ sao cho

$$U(f, P) - L(f, P) < \varepsilon .$$

Điều này tương đương với $\underline{\int_a^b} f = \overline{\int_a^b} f$, và khi đó giá trị chung bằng $\int_a^b f(x)\,dx$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ (Hàm bậc thang có một điểm gián đoạn).** Xét trên $[0, 2]$ hàm

$$f(x) = \begin{cases} 1, & 0 \le x < 1, \\ 3, & 1 \le x \le 2. \end{cases}$$

Cho $\varepsilon > 0$. Chọn $h > 0$ với $h < 1$ và $4h < \varepsilon$, rồi lấy $P = \{0,\ 1 - h,\ 1 + h,\ 2\}$. Trên $[0, 1 - h]$ hàm bằng $1$, trên $[1 + h, 2]$ hàm bằng $3$, còn trên $[1 - h, 1 + h]$ có $\inf f = 1$, $\sup f = 3$. Do đó

$$U(f, P) - L(f, P) = (3 - 1)\cdot 2h = 4h < \varepsilon .$$

Theo tiêu chuẩn Darboux, $f$ khả tích trên $[0, 2]$, và $\int_0^2 f(x)\,dx = 1\cdot 1 + 3\cdot 1 = 4$.
</div>

Với hàm Dirichlet $D$ trên $[0, 1]$, mọi đoạn con đều có $\inf D = 0$ và $\sup D = 1$, nên $U(D, P) - L(D, P) = 1$ với mọi phân hoạch $P$: tiêu chuẩn không thỏa, $D$ không khả tích.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hàm khả tích).** Trên đoạn $[a,b]$:

1. hàm liên tục thì khả tích;
2. hàm đơn điệu thì khả tích;
3. hàm bị chặn, chỉ có hữu hạn điểm gián đoạn thì khả tích, và giá trị tại hữu hạn điểm không ảnh hưởng đến tích phân.

Hàm khả tích thì bị chặn.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hàm bị chặn nhưng không khả tích.** Hàm Dirichlet $D(x)=1$ nếu $x$ hữu tỷ, $D(x)=0$ nếu $x$ vô tỷ. Trên $[0,1]$, mọi đoạn con đều chứa cả số hữu tỷ lẫn vô tỷ. Chọn mọi $\xi_i$ hữu tỷ thì tổng Riemann bằng $1$; chọn mọi $\xi_i$ vô tỷ thì bằng $0$. Không có giới hạn chung, nên $D$ không khả tích Riemann.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính chất của tích phân).** Cho $f,g$ khả tích trên các đoạn liên quan, $c$ là hằng số.

1. Tuyến tính: $\int_a^b(f+g)=\int_a^bf+\int_a^bg$ và $\int_a^bcf=c\int_a^bf$.
2. Cộng khoảng: $\int_a^bf=\int_a^cf+\int_c^bf$ với mọi $a,b,c$ (khi các tích phân tồn tại).
3. So sánh: nếu $f\le g$ trên $[a,b]$ ($a<b$) thì $\int_a^bf\le\int_a^bg$.
4. Chặn: nếu $m\le f\le M$ trên $[a,b]$ thì $m(b-a)\le\int_a^bf\le M(b-a)$.
5. Bất đẳng thức giá trị tuyệt đối: $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Đối xứng).** Cho $f$ khả tích trên $[-a,a]$.

- Nếu $f$ lẻ thì $\int_{-a}^af=0$.
- Nếu $f$ chẵn thì $\int_{-a}^af=2\int_0^af$.
</div>

## 5. Chứng minh và bản chất toán học: Tại sao lại thế?

### Vì sao các hàm quen thuộc đều khả tích?

Chứng minh phần 1 của Định lý 1 dùng **tính liên tục đều** trên đoạn đóng $[a, b]$ (bài 01_06): khi $\lVert P\rVert$ đủ nhỏ, dao động $\sup - \inf$ của $f$ trên *mọi* đoạn con đồng loạt nhỏ hơn $\varepsilon/(b-a)$, nên tổng trên và tổng dưới cách nhau không quá $\varepsilon$. Phần 2 với phân hoạch đều được suy ra trực tiếp từ Định lý 1 bài 04_01: mọi tổng Riemann nằm giữa $L_n$ và $R_n$, hai tổng này cách nhau $\lvert f(b)-f(a)\rvert(b-a)/n\to0$.

### Tại sao các tính chất đại số và đối xứng đúng?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2 (1, 3, 4) và ý tưởng Định lý 3.** Với cùng phân hoạch và điểm mẫu,

$$\sum(f+g)(\xi_i)\Delta x_i=\sum f(\xi_i)\Delta x_i+\sum g(\xi_i)\Delta x_i, \qquad \sum cf(\xi_i)\Delta x_i=c\sum f(\xi_i)\Delta x_i.$$

Cho $\lVert P\rVert\to0$ được tính chất (1). Nếu $f\le g$ trên $[a,b]$ thì mọi tổng Riemann của $f$ không lớn hơn tổng tương ứng của $g$; qua giới hạn giữ nguyên dấu $\le$, được (3). Áp dụng (3) cho $m\le f\le M$ và dùng $\int_a^bm\,dx=m(b-a)$ được (4).

Với Định lý 3, ta chọn phân hoạch đối xứng qua $0$ và các điểm mẫu đối xứng $\xi_{-i} = -\xi_i$: các số hạng của tổng Riemann ở hai bên $[-a, 0]$ và $[0, a]$ sẽ đối dấu triệt tiêu nhau (nếu $f$ lẻ) hoặc bằng hệt nhau (nếu $f$ chẵn).
</div>

**Bản chất của $\left\lvert\int_a^b f\right\rvert \le \int_a^b \lvert f\rvert$:** Ở vế trái, các vùng dương và vùng âm có thể triệt tiêu bớt lẫn nhau trước khi lấy trị tuyệt đối. Ở vế phải, mọi vùng âm đều bị lật ngược lên thành dương trước khi cộng, nên tổng luôn lớn hơn hoặc bằng.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính bằng hình học và đối xứng).**

- $\int_0^2(2x+1)\,dx$ là diện tích hình thang có hai đáy $f(0)=1$, $f(2)=5$, cao $2$: bằng $\dfrac{1+5}2\cdot2=6$.
- $\int_{-2}^2\sqrt{4-x^2}\,dx$ là diện tích nửa hình tròn bán kính $2$: bằng $2\pi$.
- $\int_{-1}^1x^3\,dx=0$ vì $x^3$ lẻ trên $[-1, 1]$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng tính tuyến tính).** Biết $\int_0^1x^2\,dx=\tfrac13$ và $\int_0^1x\,dx=\tfrac12$ (bài 04_01). Khi đó

$$\int_0^1(3x^2-2x+5)\,dx=3\cdot\tfrac13-2\cdot\tfrac12+5\cdot1=5 .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ước lượng khi không có nguyên hàm sơ cấp).** Trên $[0,1]$, vì $0 \le x^2 \le 1$ nên $e^{-1}\le e^{-x^2}\le1$. Áp dụng tính chất chặn (Định lý 2, phần 4) với $b-a = 1$:

$$0.367\approx e^{-1}\le\int_0^1e^{-x^2}\,dx\le1 .$$

Tích phân này không tính được bằng hàm sơ cấp; giá trị gần đúng là $0.7468$ (bài 04_05).
</div>

## 6. Ứng dụng

Từ bản chất "diện tích có dấu" và "tính cộng khoảng", tích phân xác định đóng vai trò nền tảng trong nhiều lĩnh vực:

### Nhóm A – Vật lý: Độ dời và quãng đường

Một vật chuyển động thẳng với vận tốc $v(t)=t-2$ (m/s), $0\le t\le4$.
- **Độ dời** là $\int_0^4v\,dt$: gồm hai tam giác diện tích $2$ nằm dưới trục ($0\le t\le2$) và $2$ nằm trên trục ($2\le t\le4$), nên độ dời bằng $-2+2=0$: vật đi lùi $2\text{ m}$ rồi đi tới $2\text{ m}$, quay về đúng chỗ cũ.
- **Quãng đường đi được** không cho phép triệt tiêu chiều đi lùi, nên là $\int_0^4\lvert v\rvert\,dt = 2 + 2 = 4\text{ m}$.

### Nhóm B – Học máy, Xác suất & Kinh tế

- **Học máy và xác suất (Hàm mật độ):** Một biến ngẫu nhiên liên tục $X$ có hàm mật độ $p(x)\ge0$ thoả mãn $\int_{-\infty}^{\infty}p(x)\,dx=1$, và xác suất rơi vào đoạn $[a,b]$ là $P(a\le X\le b)=\int_a^bp(x)\,dx$. Ví dụ $X$ phân phối đều trên $[0,10]$ có $p(x)=0.1$ trên $[0,10]$, nên $P(2\le X\le5)=0.1\cdot3=0.3$. Tính cộng khoảng của tích phân tương ứng trực tiếp với quy tắc cộng xác suất của các biến cố rời nhau.
- **Kinh tế (Doanh thu tích lũy):** Tổng doanh thu từ thời điểm $t=a$ đến $t=b$ khi biết tốc độ doanh thu $r(t)$ (đồng/ngày) là $\int_a^br(t)\,dt$; tính cộng khoảng cho phép cộng tổng doanh thu theo từng quý thành doanh thu cả năm.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int_0^3\lvert x-1\rvert\,dx$ bằng hình học.
2. Biết $\int_0^2f=3$ và $\int_0^5f=7$. Tính $\int_2^5f$ và $\int_5^22f$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Hai tam giác: diện tích $\tfrac12\cdot1\cdot1+\tfrac12\cdot2\cdot2=2.5$.
2. $\int_2^5f=7-3=4$; $\int_5^22f=-2\cdot4=-8$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh $\dfrac12\le\int_1^2\dfrac{dx}x\le1$.
4. Tính $\int_{-\pi}^{\pi}x^2\sin x\,dx$ và $\int_{-1}^1(x^5+3)\,dx$ không cần tính nguyên hàm.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Trên $[1,2]$, $\tfrac12\le\tfrac1x\le1$; dùng tính chất chặn với $b-a=1$. (Giá trị đúng $\ln2\approx0.693$.)
4. $x^2\sin x$ lẻ nên tích phân bằng $0$. $\int_{-1}^1x^5=0$, $\int_{-1}^13=6$, tổng bằng $6$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$ (giả sử $f$ và $\lvert f\rvert$ khả tích).
6. Cho $f$ liên tục, $f\ge0$ trên $[a,b]$ và $\int_a^bf=0$. Chứng minh $f\equiv0$ trên $[a,b]$. Kết luận còn đúng nếu bỏ giả thiết liên tục không?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Ta có $-\lvert f\rvert\le f\le\lvert f\rvert$, dùng tính chất so sánh suy ra $-\int_a^b\lvert f\rvert \le \int_a^b f \le \int_a^b\lvert f\rvert$.
6. Nếu có $c\in[a,b]$ mà $f(c)>0$ thì do liên tục có đoạn $[c-\delta,c+\delta]\cap[a,b]$ (độ dài $\ell>0$) trên đó $f\ge f(c)/2$; cộng khoảng và so sánh cho $\int_a^bf\ge\ell f(c)/2>0$ (vô lý). Bỏ liên tục thì sai: hàm bằng $1$ tại một điểm và $0$ ở nơi khác có tích phân bằng $0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một bạn khẳng định: *"Nếu $\int_{-1}^1 f(x)\,dx = 0$ thì $f$ bắt buộc phải là hàm lẻ."* Nhận định này đúng hay sai? Nếu sai, hãy đưa ra phản ví dụ.
8. *(Tư duy lựa chọn)* Sắp xếp theo mức độ rộng dần các lớp hàm trên $[a, b]$: hàm khả vi, hàm liên tục, hàm đơn điệu, hàm khả tích Riemann, hàm bị chặn. Chỉ ra ranh giới phân tách giữa từng cặp lớp hàm đó.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. **Sai.** Định lý 3 chỉ nói chiều thuận ($f$ lẻ $\implies \int_{-a}^a f = 0$), không có chiều đảo. Phản ví dụ đơn giản: $f(x) = x^2 - \dfrac{1}{3}$ là hàm **chẵn**, không phải hàm lẻ, nhưng $\int_{-1}^1 \left(x^2 - \frac{1}{3}\right)dx = \frac{2}{3} - \frac{2}{3} = 0$.
8. Hàm khả vi $\subsetneq$ hàm liên tục $\subsetneq$ hàm khả tích Riemann $\subsetneq$ hàm bị chặn (còn hàm đơn điệu nằm trong hàm khả tích Riemann nhưng không nhất thiết liên tục). Ranh giới: có hàm liên tục không khả vi ($\lvert x\rvert$); có hàm khả tích không liên tục (hàm bậc thang); có hàm bị chặn không khả tích (hàm Dirichlet).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu sơ lược sự khác biệt giữa **tích phân Riemann** (chia miền hoành độ $x$) và **tích phân Lebesgue** (chia miền giá trị $y$). Tại sao hàm Dirichlet $D(x)$ không khả tích Riemann nhưng lại khả tích Lebesgue với giá trị bằng $0$?
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Tích phân Lebesgue gom các điểm $x$ có cùng mức giá trị $f(x)$ lại rồi nhân với "độ đo" (measure) của tập điểm đó. Với hàm Dirichlet trên $[0,1]$, tập các số hữu tỷ $\mathbb{Q}\cap[0,1]$ là tập đếm được nên có độ đo Lebesgue bằng $0$, còn tập số vô tỷ có độ đo bằng $1$. Do đó $\int_{[0,1]} D\,d\mu = 1\cdot 0 + 0\cdot 1 = 0$.
{: start="9"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

10. Tính $\displaystyle\int_{-2}^{2} \left(x^3\cos x + \sqrt{4-x^2}\right)\,dx$ dựa vào tính chất chẵn lẻ và ý nghĩa hình học.
11. Chứng minh bất đẳng thức: $\dfrac{1}{2} \le \displaystyle\int_0^1 \frac{dx}{\sqrt{4-x^2+x^4}} \le \frac{2}{\sqrt{15}}$.
12. Không tính tích phân, hãy so sánh $I_1=\displaystyle\int_0^1 e^{-x^2}\,dx$ và $I_2=\displaystyle\int_0^1 e^{-x^3}\,dx$.
13. Cho $f, g$ liên tục trên $[a,b]$. Chứng minh bất đẳng thức Cauchy–Schwarz:
$$\left(\int_a^b f(x)g(x)\,dx\right)^2 \le \left(\int_a^b f(x)^2\,dx\right)\left(\int_a^b g(x)^2\,dx\right)$$
bằng cách xét $P(t)=\displaystyle\int_a^b \big(f(x)+t\,g(x)\big)^2\,dx \ge 0$ với mọi $t\in\mathbb{R}$.
14. Chứng minh $\displaystyle\lim_{n\to\infty}\int_0^1 \frac{x^n}{1+x}\,dx = 0$ bằng tính chất so sánh tích phân.
15. Cho $f$ liên tục trên $\mathbb{R}$ thoả mãn $f(x)+f(1-x)=1$ với mọi $x$. Tính $\displaystyle\int_0^1 f(x)\,dx$.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

10. Hàm $x^3\cos x$ lẻ trên $[-2,2]$ nên tích phân bằng $0$; $\int_{-2}^2\sqrt{4-x^2}\,dx$ là diện tích nửa hình tròn bán kính $2$, bằng $2\pi$.
11. Trên $[0,1]$, $0\le x^2(1-x^2)\le \dfrac{1}{4}$, suy ra $\dfrac{15}{4}\le 4-x^2+x^4\le 4$. Lấy nghịch đảo căn bậc hai rồi tích phân trên $[0,1]$ được $\dfrac{1}{2}\le I\le \dfrac{2}{\sqrt{15}}$.
12. Trên $(0,1)$, $x^2 > x^3$ nên $e^{-x^2} < e^{-x^3}$, do đó $I_1 < I_2$.
13. Khai triển $P(t)=At^2+2Bt+C\ge 0$ với $A=\int_a^b g^2\,dx$, $B=\int_a^b fg\,dx$, $C=\int_a^b f^2\,dx$. Nếu $A=0$ thì $g\equiv 0$ nên $B=0$; nếu $A>0$ thì biệt thức $\Delta'=B^2-AC\le 0$.
14. Trên $[0,1]$, $0\le \dfrac{x^n}{1+x}\le x^n$, suy ra $0\le \int_0^1 \dfrac{x^n}{1+x}\,dx \le \int_0^1 x^n\,dx = \dfrac{1}{n+1}\to 0$.
15. Đặt $I=\int_0^1 f(x)\,dx = \int_0^1 f(1-x)\,dx$. Cộng lại: $2I=\int_0^1 [f(x)+f(1-x)]\,dx = 1$, nên $I=\dfrac{1}{2}$.
{: start="10"}

</details>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định nghĩa chuẩn xác:** $\int_a^b f(x)\,dx = \lim_{\lVert P\rVert\to 0}\sum f(\xi_i)\Delta x_i$, độc lập với cách chia và cách chọn điểm mẫu khi bước chia lớn nhất tiến về $0$.
- **Tổng Darboux:** Với $f$ bị chặn, $L(f, P) \le U(f, P)$; tinh chế làm tổng dưới tăng và tổng trên giảm. Hàm $f$ khả tích khi và chỉ khi với mọi $\varepsilon > 0$ có phân hoạch $P$ sao cho $U(f, P) - L(f, P) < \varepsilon$.
- **Điều kiện khả tích:** Hàm liên tục, hàm đơn điệu, hàm bị chặn có hữu hạn điểm gián đoạn đều khả tích. Hàm Dirichlet bị chặn nhưng gián đoạn dày đặc nên không khả tích Riemann.
- **Bộ tính chất chính:** Tuyến tính, cộng khoảng, so sánh, chặn $m(b-a)\le\int_a^b f\le M(b-a)$, $\left\lvert\int_a^b f\right\rvert\le\int_a^b\lvert f\rvert$, và tính đối xứng chẵn/lẻ trên $[-a, a]$.
- **Phân biệt thực tế:** Tích phân của vận tốc $v(t)$ là độ dời (có dấu); tích phân của tốc độ $\lvert v(t)\rvert$ là quãng đường đi được.
</div>
