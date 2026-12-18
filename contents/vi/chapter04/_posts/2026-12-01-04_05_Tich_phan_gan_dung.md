---
layout: post
title: "Tích phân gần đúng"
chapter: '04'
order: 5
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Từ bài toán đo vận tốc rời rạc đến trực giác xấp xỉ diện tích, nội suy đa thức, phân tích sai số hội tụ và các ứng dụng trong vật lý, học máy, kinh tế."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được *vì sao* cần các phương pháp cầu phương và tư tưởng xấp xỉ hàm bằng đa thức;
- áp dụng và so sánh được quy tắc điểm giữa, hình thang và Simpson;
- sử dụng định lý chặn sai số và bậc hội tụ $O(n^{-2})$, $O(n^{-4})$ để ước lượng độ chính xác và chọn số đoạn chia $n$;
- tính được tích phân từ dữ liệu rời rạc (quãng đường từ bảng vận tốc, AUC của đường cong ROC, hệ số Gini).

</div>

## 1. Bài toán mở đầu: Tại sao cần tích phân gần đúng?

Hãy bắt đầu bằng một tình huống thực tế. Một chiếc ô tô chuyển động trên đường thẳng, cảm biến ghi lại vận tốc mỗi giây trong $5$ giây đầu tiên:

| Thời gian $t$ (s) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| Vận tốc $v(t)$ (m/s) | $0$ | $8$ | $14$ | $18$ | $20$ | $19$ |

**Câu hỏi:** Ta chỉ biết vận tốc tại $6$ thời điểm rời rạc, hoàn toàn không biết công thức giải tích của $v(t)$ tại mọi thời điểm. Làm sao tính được quãng đường ô tô đã đi trong $5$ giây đó?

Chiến lược tự nhiên nhất là:
1. Chia khoảng thời gian $[0, 5]$ thành những khoảng nhỏ.
2. Xấp xỉ vận tốc trên mỗi khoảng bằng một hình đơn giản (hằng số hoặc đường thẳng).
3. Cộng các quãng đường nhỏ lại.

Về mặt toán học, quãng đường chính là tích phân xác định $s = \int_0^5 v(t)\,dt$. Và câu hỏi rộng hơn đặt ra là: **nếu không tính được tích phân chính xác thì sao?**

Trong thực hành khoa học và kỹ thuật, điều này xảy ra rất thường xuyên vì ba lý do:
- **Chỉ có bảng số liệu rời rạc:** dữ liệu đo từ cảm biến, thí nghiệm, hay mô hình học máy (như đường cong ROC).
- **Không có nguyên hàm sơ cấp:** chẳng hạn $\int_0^1 e^{-x^2}\,dx$ (xuất hiện trong phân phối chuẩn của xác suất – thống kê) không thể viết dưới dạng hàm sơ cấp (bài 04_04).
- **Nguyên hàm quá cồng kềnh:** việc tìm công thức giải tích tốn kém hoặc khó đánh giá hơn nhiều so với tính xấp xỉ số.

Đó chính là lý do tồn tại của các **phương pháp cầu phương (numerical integration)**.

## 2. Trực giác hình học: Xấp xỉ diện tích dưới đường cong

![Quy tắc hình thang và quy tắc Simpson]({{ site.baseurl }}/img/chapter04/04_05_trapezoid_simpson.svg)
*Xấp xỉ tích phân bằng dây cung tuyến tính (quy tắc hình thang) so với cung parabol bậc hai (quy tắc Simpson).*

Thay vì học rời rạc ba công thức, hãy đặt một câu hỏi chung: **Làm thế nào tính diện tích dưới đồ thị $y = f(x)$ trên $[a, b]$ khi không biết nguyên hàm?**

Chia $[a, b]$ thành $n$ đoạn bằng nhau có độ dài $h = \dfrac{b-a}{n}$, với các điểm chia $x_i = a + ih$ và giá trị $y_i = f(x_i)$ ($i = 0, 1, \dots, n$). Ta đi qua bốn ý tưởng cải tiến dần:

1. **Hình chữ nhật ($L_n, R_n$):** Xấp xỉ $f(x)$ trên mỗi đoạn bằng giá trị ở đầu trái $f(x_{i-1})$ hoặc đầu phải $f(x_i)$. Cách này đơn giản nhưng luôn bị lệch hẳn lên hoặc xuống khi hàm đơn điệu.
2. **Điểm giữa ($M_n$):** Thay vì lấy đầu mút, lấy chiều cao tại trung điểm $m_i = \dfrac{x_{i-1}+x_i}{2}$. Phần thừa ở một nửa đoạn sẽ bù một phần cho phần thiếu ở nửa còn lại.
3. **Hình thang ($T_n$):** Nối hai đầu mút $(x_{i-1}, y_{i-1})$ và $(x_i, y_i)$ bằng một **đoạn thẳng** thay vì đường nằm ngang. Dễ thấy $T_n = \dfrac{L_n + R_n}{2}$.
4. **Parabol – Quy tắc Simpson ($S_n$):** Đường thẳng vẫn còn "cứng" trước đường cong uốn lượn. Trên mỗi cặp đoạn $[x_{2k}, x_{2k+2}]$ ($n$ chẵn), ta nối $3$ điểm liên tiếp bằng một **parabol** (đa thức bậc hai) để bám sát độ cong của đồ thị hơn.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các quy tắc cầu phương).** Với $h = \dfrac{b-a}{n}$, $x_i = a + ih$, $y_i = f(x_i)$:

- **Điểm giữa:** $M_n = h\sum_{i=1}^n f\!\left(\dfrac{x_{i-1}+x_i}{2}\right)$.
- **Hình thang:** $T_n = h\left(\dfrac{y_0}{2} + y_1 + y_2 + \dots + y_{n-1} + \dfrac{y_n}{2}\right) = \dfrac{L_n + R_n}{2}$.
- **Simpson ($n$ chẵn):** $S_n = \dfrac{h}{3}\bigl(y_0 + 4y_1 + 2y_2 + 4y_3 + \dots + 2y_{n-2} + 4y_{n-1} + y_n\bigr)$.
</div>


### Video ngắn: Tích phân gần đúng: Hình thang và Simpson

{% include reel.html src="calc-0405-numerical-integration.mp4" caption="Tích phân gần đúng bằng quy tắc hình thang, trung điểm và Simpson." %}

{% include reel.html src="calc-0405-trapezoid-simpson.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): So sánh quy tắc Hình thang (h/2)[1,2,...,2,1], sai số O(1/n²) và quy tắc Simpson (h/3)[1,4,2,...,4,1] với n chẵn, sai số O(1/n⁴) chính xác tuyệt đối tới đa thức bậc 3 (khoảng 3 phút 4 giây)." %}

## 3. Bản chất toán học: Nội suy đa thức và sự đặc biệt của Simpson

Tại sao hình chữ nhật, hình thang và parabol lại là nền tảng của tính tích phân gần đúng?

Một hàm đủ trơn có thể được xấp xỉ cục bộ bằng đa thức (chẳng hạn đa thức nội suy hoặc đa thức Taylor):

$$f(x) \approx P_k(x).$$

Mà tích phân của đa thức thì luôn tính được **chính xác** bằng công thức sơ cấp. Do đó:

$$\int_a^b f(x)\,dx \approx \int_a^b P_k(x)\,dx.$$

Đây là tư tưởng chính của mọi quy tắc cầu phương cổ điển: **thay đối tượng phức tạp $f(x)$ bằng đa thức đơn giản $P_k(x)$ rồi lấy tích phân chính xác của $P_k(x)$**.

| Phương pháp | Tư tưởng xấp xỉ trên mỗi mảnh | Bậc đa thức nội suy |
|---|---|---|
| Điểm giữa ($M_n$) | Giá trị đại diện tại trung điểm (hàm hằng, tiếp tuyến tại trung điểm cũng cho cùng diện tích) | Bậc $0$ (đúng đến bậc $1$ nhờ đối xứng) |
| Hình thang ($T_n$) | Đường thẳng nối hai đầu mút | Bậc $1$ |
| Simpson ($S_n$) | Parabol qua $3$ điểm trên $2$ đoạn liên tiếp | Bậc $2$ (đúng đến bậc $3$ nhờ đối xứng) |

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Simpson đúng với đa thức bậc ba).** Với mọi đa thức $p(x)$ có bậc không quá $3$,

$$\int_{-h}^{h} p(x)\,dx = \frac{h}{3}\bigl(p(-h) + 4p(0) + p(h)\bigr).$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cả hai vế đều tuyến tính theo $p$, nên chỉ cần kiểm tra trên cơ sở $p(x) = 1, x, x^2, x^3$:
- Với $p(x) = 1$: vế trái bằng $2h$, vế phải $\frac{h}{3}(1 + 4 + 1) = 2h$.
- Với $p(x) = x^2$: vế trái bằng $\frac{2h^3}{3}$, vế phải $\frac{h}{3}(h^2 + 0 + h^2) = \frac{2h^3}{3}$.
- Với $p(x) = x$ và $p(x) = x^3$ (hàm lẻ trên $[-h, h]$): vế trái bằng $0$, và do $p(-h) = -p(h)$, $p(0) = 0$ nên vế phải cũng bằng $0$.
</div>

**Điểm cần lưu ý:** Simpson được xây dựng bằng cách nội suy đa thức *bậc hai*, nhưng nó tự động cho kết quả chính xác với cả đa thức *bậc ba*. Điều này không phải vì parabol trùng với đường bậc ba, mà **nhờ tính đối xứng** của các trọng số $(1, 4, 1)$ quanh tâm đoạn $[-h, h]$ khiến phần sai số bậc ba tự triệt tiêu.

## 4. Phân tích sai số và bậc hội tụ

Để đánh giá độ tin cậy của một phép xấp xỉ, ta cần trả lời: *Sai số phụ thuộc vào điều gì?*

Có hai yếu tố quyết định:
1. **Độ cong (dao động) của hàm số:** hàm càng cong hoặc dao động mạnh ($|f''|$ hoặc $|f^{(4)}|$ lớn), đường thẳng hay parabol càng khó bám sát.
2. **Kích thước các đoạn chia $h = \dfrac{b-a}{n}$:** chia càng mịn ($n$ càng lớn, $h$ càng nhỏ), sai số càng nhỏ.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Chặn sai số).** Giả sử $\lvert f''(x)\rvert \le M_2$ và $\lvert f^{(4)}(x)\rvert \le M_4$ trên $[a, b]$, và đặt $h = \dfrac{b-a}{n}$. Khi đó các sai số $E = I - \text{xấp xỉ}$ thỏa mãn:

$$\lvert E_M\rvert \le \frac{M_2 (b-a)^3}{24 n^2} = \frac{M_2(b-a)h^2}{24}, \qquad \lvert E_T\rvert \le \frac{M_2 (b-a)^3}{12 n^2} = \frac{M_2(b-a)h^2}{12},$$

và với $n$ chẵn:

$$\lvert E_S\rvert \le \frac{M_4 (b-a)^5}{180 n^4} = \frac{M_4(b-a)h^4}{180}.$$
</div>

Chứng minh định lý này dùng khai triển Taylor (sẽ học ở Chương 8). Từ đây ta rút ra khái niệm **bậc hội tụ**:

$$E_{\text{trapezoid}} = O(n^{-2}), \qquad E_{\text{midpoint}} = O(n^{-2}), \qquad E_{\text{Simpson}} = O(n^{-4}).$$

Ý nghĩa thực hành khi **tăng gấp đôi số đoạn chia $n$**:
- Chặn sai số của quy tắc **Điểm giữa** và **Hình thang** giảm $2^2 = 4$ lần.
- Chặn sai số của quy tắc **Simpson** giảm $2^4 = 16$ lần.

*Lưu ý quan trọng:* Đây là mức giảm của **chặn trên sai số** khi $f$ đủ trơn; sai số thực tế ở từng $n$ cụ thể có thể dao động và không nhất thiết giảm đúng chính xác $4$ hay $16$ lần trong mọi trường hợp. Ngoài ra, để tính cùng một độ chính xác, quy tắc Điểm giữa thường chỉ cần sai số bằng khoảng một nửa Hình thang (và trái dấu nhau khi hàm lồi/lõm thuần).

## 5. Thí nghiệm số và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét tích phân không có nguyên hàm sơ cấp $I = \int_0^1 e^{-x^2}\,dx \approx 0.74682413$. Ta tính xấp xỉ với $n = 4, 8, 16$ bằng cả ba quy tắc:

| $n$ | Điểm giữa $M_n$ (sai số) | Hình thang $T_n$ (sai số) | Simpson $S_n$ (sai số) |
|---|---|---|---|
| $4$ | $0.748747$ ($+1.92\cdot 10^{-3}$) | $0.742984$ ($-3.84\cdot 10^{-3}$) | $0.746855$ ($+3.12\cdot 10^{-5}$) |
| $8$ | $0.747304$ ($+4.79\cdot 10^{-4}$) | $0.745866$ ($-9.59\cdot 10^{-4}$) | $0.746826$ ($+1.99\cdot 10^{-6}$) |
| $16$ | $0.746944$ ($+1.20\cdot 10^{-4}$) | $0.746585$ ($-2.40\cdot 10^{-4}$) | $0.746824$ ($+1.25\cdot 10^{-7}$) |

*(Sai số ghi theo $\text{xấp xỉ} - I$.)*

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Với cùng một $n$, phương pháp nào chính xác hơn?
2. Khi tăng $n$ từ $4 \to 8 \to 16$, sai số của từng phương pháp giảm xấp xỉ bao nhiêu lần?
3. Vì sao Simpson hội tụ nhanh hơn hẳn Hình thang?
4. Có phải lúc nào Simpson cũng tốt hơn Hình thang?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Simpson chính xác hơn rõ rệt (ở $n=4$ đã đạt cỡ $10^{-5}$, trong khi Hình thang mới ở $10^{-3}$). Điểm giữa chính xác gấp đôi Hình thang và có dấu ngược lại.
2. Khi gấp đôi $n$, sai số $M_n$ và $T_n$ giảm gần đúng $4$ lần; sai số $S_n$ giảm gần đúng $16$ lần ($3.12\cdot 10^{-5} \to 1.99\cdot 10^{-6} \to 1.25\cdot 10^{-7}$).
3. Nhờ bậc hội tụ $O(n^{-4})$ thay vì $O(n^{-2})$, xuất phát từ việc Simpson khử hết sai số bậc $2$ và bậc $3$.
4. **Không phải lúc nào cũng vậy.** Nếu hàm không có đạo hàm bậc $4$ liên tục (chẳng hạn có điểm gãy, nhảy bậc), hoặc dữ liệu rời rạc có bước chia không đều/nhiễu đo đạc lớn, chặn sai số bậc $4$ không còn hiệu lực; khi đó Hình thang ổn định và tự nhiên hơn.

</details>
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chọn $n$ đạt sai số cho trước).** Cần chia tối thiểu bao nhiêu đoạn để tính $\ln 2 = \int_1^2 \dfrac{dx}{x}$ với sai số nhỏ hơn $10^{-4}$?

Trên $[1, 2]$, ta có $f''(x) = \dfrac{2}{x^3} \le 2$ ($M_2 = 2$) và $f^{(4)}(x) = \dfrac{24}{x^5} \le 24$ ($M_4 = 24$):
- **Hình thang:** $\lvert E_T\rvert \le \dfrac{2 \cdot 1^3}{12 n^2} = \dfrac{1}{6n^2} < 10^{-4} \iff n^2 > 1666.7 \implies n \ge 41$.
- **Simpson:** $\lvert E_S\rvert \le \dfrac{24 \cdot 1^5}{180 n^4} = \dfrac{2}{15n^4} < 10^{-4} \iff n^4 > 1333.3 \implies n \ge 7$; vì $n$ phải chẵn nên chọn $n = 8$.
</div>

{% include interactive-frame.html path="interactives/chapter04/numerical-integration.html" title="Minh họa 1 & 2: Xấp xỉ hình học và đồ thị sai số log–log" description="Chọn hàm số (bao gồm e^(-x²)), điều chỉnh số đoạn n và quan sát độ dốc -1, -2, -4 trên thang log–log." height="660px" %}

{% include interactive-frame.html path="interactives/chapter04/discrete-integration.html" title="Minh họa 3: Tích phân từ dữ liệu rời rạc (Vận tốc ô tô & ROC-AUC)" description="Chỉnh sửa trực tiếp bảng số liệu hoặc kéo điểm trên đồ thị để tính quãng đường và diện tích AUC." height="560px" %}

## 6. Ứng dụng

Các bài toán thực tế chia làm hai nhóm rõ rệt tùy vào việc ta biết *dữ liệu rời rạc* hay biết *công thức hàm số*.

### Nhóm A – Tích phân từ dữ liệu rời rạc

Khi chỉ có bảng số liệu đo đạc—đặc biệt khi các điểm đo có **bước chia không đều**—quy tắc hình thang áp dụng trên từng đoạn $[x_{i-1}, x_i]$ là lựa chọn tự nhiên và tổng quát nhất:

$$\int_{x_0}^{x_n} f(x)\,dx \approx \sum_{i=1}^n (x_i - x_{i-1})\frac{y_{i-1} + y_i}{2}.$$

- **Vật lý (Quãng đường từ bảng vận tốc):** Quay lại bài toán ô tô ở mục 1 với $h = 1\text{ s}$:
  $$s \approx T_5 = 1\cdot\left(\frac{0+19}{2} + 8 + 14 + 18 + 20\right) = 69.5\text{ m}.$$
  (Với bảng vận tốc ở bài 04_01, quy tắc hình thang cũng cho $T_5 = \dfrac{L_5+R_5}{2} = 520\text{ m}$.)

- **Học máy (AUC của đường cong ROC):** Đường cong ROC biểu diễn cặp $(\text{FPR}, \text{TPR})$ của bộ phân loại nhị phân. Để tính diện tích dưới đường cong ($\text{AUC}$), dữ liệu $\text{FPR}$ **phải được sắp xếp tăng dần** và xác định rõ điểm đầu $(0,0)$, điểm cuối $(1,1)$. Với các điểm $(0,0)$, $(0.1,0.5)$, $(0.3,0.75)$, $(0.6,0.9)$, $(1,1)$ (bước không đều):
  $$\text{AUC} = 0.1\cdot\frac{0+0.5}{2} + 0.2\cdot\frac{0.5+0.75}{2} + 0.3\cdot\frac{0.75+0.9}{2} + 0.4\cdot\frac{0.9+1}{2} = 0.7775.$$
  Bộ phân loại đoán ngẫu nhiên có $\text{AUC} = 0.5$, bộ phân loại hoàn hảo có $\text{AUC} = 1$. Đây cũng là cách `sklearn.metrics.auc` tính.

- **Kinh tế học (Hệ số Gini):** Đường cong Lorenz $L(x)$ cho biết phần trăm $x$ dân số có thu nhập thấp nhất nắm giữ bao nhiêu phần tổng thu nhập. Hệ số bất bình đẳng Gini được định nghĩa bằng:
  $$G = 1 - 2\int_0^1 L(x)\,dx.$$
  Với số liệu $L(0)=0$, $L(0.2)=0.05$, $L(0.4)=0.15$, $L(0.6)=0.30$, $L(0.8)=0.52$, $L(1)=1$ ($h=0.2$):
  $$\int_0^1 L(x)\,dx \approx 0.2\left(\frac{0+1}{2} + 0.05 + 0.15 + 0.30 + 0.52\right) = 0.304 \implies G \approx 1 - 2(0.304) = 0.392.$$

### Nhóm B – Tích phân khi không có nguyên hàm thuận tiện

Khi biết công thức hàm trơn $f(x)$ nhưng không có nguyên hàm sơ cấp, ta có thể tùy ý chọn $n$ và ưu tiên các quy tắc bậc cao như Simpson:
- **Xác suất (Phân phối chuẩn):** Tính xác suất tích lũy $\Phi(z) = \dfrac{1}{\sqrt{2\pi}}\int_{-\infty}^z e^{-t^2/2}\,dt$ bằng cách đưa về đoạn hữu hạn và áp dụng Simpson.
- **Khoa học & Kỹ thuật:** Tính độ dài cung đường cong, năng lượng, hay thông lượng qua mặt cong khi hàm dưới dấu tích phân chứa căn thức hoặc hàm đặc biệt không lấy được nguyên hàm sơ cấp.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá.

**Tầng 1 – Tính toán (Computational).**

1. Tính $T_4$ và $S_4$ cho $\int_0^2 x^3\,dx$. So sánh với giá trị đúng $4$.
2. Tính $T_4$ và $S_4$ cho $\int_0^\pi \sin x\,dx$. So sánh với giá trị đúng $2$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $h=0.5$, $y=0,\ 0.125,\ 1,\ 3.375,\ 8$. $T_4 = 0.5(0+0.125+1+3.375+4) = 4.25$. $S_4 = \tfrac{0.5}{3}(0+0.5+2+13.5+8) = 4$: đúng tuyệt đối theo Định lý 1.
2. $T_4 \approx 1.8961$, $S_4 \approx 2.0046$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Cần $n$ tối thiểu bao nhiêu để quy tắc hình thang tính $\int_0^1 e^{-x^2}\,dx$ với sai số dưới $10^{-6}$? (Dùng $\lvert f''\rvert = \lvert(4x^2-2)e^{-x^2}\rvert \le 2$ trên $[0,1]$.)
4. *(Tư duy hội tụ)* Giả sử sai số quy tắc hình thang giảm theo $O(n^{-2})$. Nếu muốn giảm chặn sai số xuống $1/100$ lần hiện tại thì cần tăng số đoạn chia $n$ lên bao nhiêu lần? Với quy tắc Simpson ($O(n^{-4})$) thì cần tăng $n$ lên bao nhiêu lần?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\dfrac{2h^2}{12} = \dfrac{1}{6n^2} < 10^{-6} \iff n^2 > \dfrac{10^6}{6} \implies n \ge 409$.
4. Hình thang: $(k)^2 = 100 \implies$ tăng $n$ lên **$10$ lần**. Simpson: $(k)^4 = 100 \implies k = \sqrt{10} \approx 3.16$, tức chỉ cần tăng $n$ lên khoảng **$3.2$ lần** (chọn $n$ chẵn).
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $T_n = \dfrac{L_n+R_n}{2}$.
6. *(Tư duy hình học)* Chứng minh nếu $f$ lồi trên $[a,b]$ thì:
   $$M_n \le \int_a^b f(x)\,dx \le T_n.$$
   *(Tức điểm giữa ước lượng thiếu, còn hình thang ước lượng thừa.)*
7. Chứng minh $S_{2n} = \dfrac{T_n + 2M_n}{3}$ và kiểm tra bằng số với $\int_0^1 e^{-x^2}\,dx$, $n = 4$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $L_n = h(y_0 + \dots + y_{n-1})$, $R_n = h(y_1 + \dots + y_n)$. Lấy trung bình cộng thu được $h\bigl(\tfrac{y_0}{2} + y_1 + \dots + y_{n-1} + \tfrac{y_n}{2}\bigr) = T_n$.
6. Hàm lồi nằm dưới dây cung nối hai đầu mút trên mỗi đoạn con $\implies \int_{x_{i-1}}^{x_i} f \le \text{diện tích hình thang}$. Ngược lại, hàm lồi nằm phía trên tiếp tuyến tại trung điểm $m_i$; mà diện tích hình thang tạo bởi tiếp tuyến đó trên $[x_{i-1}, x_i]$ đúng bằng $h f(m_i)$ $\implies M_n \le \int_a^b f$.
7. Trên đoạn $[x_{i-1}, x_i]$ với trung điểm $m_i$, bước chia của $S_{2n}$ là $h/2$: $\tfrac{h}{6}\bigl(y_{i-1} + 4f(m_i) + y_i\bigr) = \tfrac{1}{3}\cdot\tfrac{h}{2}(y_{i-1}+y_i) + \tfrac{2}{3}\cdot h f(m_i)$. Cộng theo $i$. Bằng số: $\tfrac{0.742984 + 2\cdot 0.748747}{3} \approx 0.746826 = S_8$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

8. *(Tư duy lựa chọn)* Một bài toán yêu cầu sai số nhỏ hơn $10^{-6}$. Khi nào nên dùng Simpson, và khi nào nên dùng Hình thang?
9. *(Tư duy phản biện)* Có phải Simpson luôn cho kết quả chính xác hơn Hình thang với mọi hàm số và mọi số đoạn chia $n$? Hãy nêu ví dụ hoặc lý do phản bác.
{: start="8"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

8. Dùng **Simpson** khi hàm có công thức giải tích trơn ($f^{(4)}$ liên tục, không quá lớn), cần độ chính xác cao với ít lần tính hàm. Dùng **Hình thang** khi chỉ có dữ liệu rời rạc bước không đều, dữ liệu có nhiễu đo, hàm không trơn (ví dụ $\lvert x - c\rvert$, $\sqrt{x}$ tại $0$), hoặc tích phân hàm tuần hoàn trên đúng một chu kỳ (khi đó hình thang đạt độ chính xác cực cao).
9. Không. Với hàm không trơn như $f(x) = \lvert x - 0.5\rvert$ trên $[0, 1]$ và $n = 2$, $T_2$ hay $S_2$ có thể sai lệch bất thường tùy vị trí đỉnh nhọn so với lưới chia; hoặc với $f(x) = \sin^2(\pi x)$ và $n = 2$, Hình thang cho $0$, còn Simpson cho $2/3$ (trong khi giá trị đúng là $1/2$) — cả hai đều thô khi $n$ quá nhỏ so với tần số dao động.
{: start="8"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

10. *(Đọc thêm)* Tìm hiểu quy tắc cầu phương **Gauss–Legendre** (chỉ dùng $2$ điểm $x = \pm 1/\sqrt{3}$ trên $[-1, 1]$ đã tính đúng mọi đa thức bậc $\le 3$!). Tại sao việc chọn *vị trí nút lấy mẫu tự do* lại giúp đạt độ chính xác cao hơn với ít điểm hơn so với các nút cách đều? Ngoài ra, hãy tìm hiểu thêm về **tích phân Romberg** (khử sai số lặp từ $T_n, T_{2n}, T_{4n}, \dots$) và **cầu phương thích nghi (adaptive quadrature)**.
{: start="10"}

## Bài tập tổng hợp Demidovich (Chương 4)

Tuyển chọn $10$ bài tập Tích phân xác định cơ bản và Tổng Riemann từ Demidovich (Chương 5, §1–§6):

1. Tính $\lim_{n\to\infty}\dfrac{1^2 + 2^2 + \dots + n^2}{n^3}$ bằng tổng tích phân.
2. Tính $\lim_{n\to\infty}\dfrac{1}{n}\sum_{k=1}^n \sin\dfrac{k\pi}{n}$.
3. Tính đạo hàm $F'(x)$ với $F(x) = \int_0^{x^2} e^{-t^2}\,dt$.
4. Tính $\lim_{x\to 0}\dfrac{\int_0^x \sin(t^2)\,dt}{x^3}$.
5. Tính $\int_0^{\pi/2}\dfrac{\sin x}{\sin x + \cos x}\,dx$.
6. Tính $\int_{-a}^a x^3 \cos^2 x\,dx$.
7. Tính $\int_0^1 \lvert 2x - 1\rvert\,dx$.
8. Tìm giá trị trung bình của $f(x) = \sin^2 x$ trên $[0, \pi]$.
9. Dùng định lý giá trị trung bình ước lượng $\int_0^1 \dfrac{dx}{1 + x^4}$.
10. Tính $\int_1^e \dfrac{\ln x}{x}\,dx$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 4)</summary>

1. $\int_0^1 x^2\,dx = \dfrac{1}{3}$.
2. $\int_0^1 \sin(\pi x)\,dx = \dfrac{2}{\pi}$.
3. $2x e^{-x^4}$.
4. Dùng L'Hôpital: $\lim_{x\to 0}\dfrac{\sin(x^2)}{3x^2} = \dfrac{1}{3}$.
5. Đổi biến $x = \tfrac{\pi}{2} - t \implies I = \tfrac{1}{2}\int_0^{\pi/2} 1\,dx = \dfrac{\pi}{4}$.
6. Hàm lẻ trên miền đối xứng $\implies 0$.
7. $\int_0^{1/2}(1-2x)\,dx + \int_{1/2}^1(2x-1)\,dx = \dfrac{1}{2}$.
8. $\dfrac{1}{\pi}\int_0^\pi \sin^2 x\,dx = \dfrac{1}{2}$.
9. Do $\tfrac{1}{2} \le \tfrac{1}{1+x^4} \le 1$ trên $[0, 1]$, tích phân nằm trong $\left[\tfrac{1}{2}, 1\right]$.
10. $\left[\tfrac{1}{2}(\ln x)^2\right]_1^e = \dfrac{1}{2}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bản chất cầu phương:** Thay hàm phức tạp $f(x)$ bằng đa thức đơn giản $P_k(x)$ trên từng mảnh nhỏ rồi lấy tích phân chính xác của $P_k(x)$.
- **Ba công thức chính:** Điểm giữa ($M_n$), Hình thang ($T_n = \frac{L_n+R_n}{2}$), và Simpson ($S_n$, hệ số $1, 4, 2, 4, \dots, 4, 1$ nhân $h/3$; đúng với đa thức bậc $\le 3$ nhờ tính đối xứng).
- **Sai số & Hội tụ:** $T_n, M_n$ có bậc hội tụ $O(n^{-2})$ (gấp đôi $n \implies$ chặn sai số giảm $4$ lần); $S_n$ có bậc hội tụ $O(n^{-4})$ (gấp đôi $n \implies$ chặn sai số giảm $16$ lần).
- **Lựa chọn thực tế:** Với hàm trơn có công thức, ưu tiên Simpson; với dữ liệu rời rạc bước không đều (bảng vận tốc, ROC-AUC, Lorenz–Gini), dùng quy tắc hình thang trên từng đoạn.
</div>
