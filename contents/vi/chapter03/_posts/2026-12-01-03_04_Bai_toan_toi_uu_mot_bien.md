---
layout: post
title: "Bài toán tối ưu một biến"
chapter: '03'
order: 4
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Lập hàm mục tiêu từ đề bài, tìm max và min kể cả ở biên: rào đất, lon nước tốn ít vật liệu nhất, định luật khúc xạ Snell, lợi nhuận và bình phương tối thiểu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này bạn có thể:

- chuyển một bài toán thực tế thành bài toán tìm max, min của một hàm một biến trên một miền xác định rõ;
- tìm nghiệm tối ưu và chứng minh được nó là cực trị *toàn cục* (kể cả khi nghiệm nằm ở biên);
- suy ra định luật khúc xạ Snell từ nguyên lý thời gian ngắn nhất của Fermat;
- giải bài toán bình phương tối thiểu một tham số — thành phần cơ bản của hồi quy tuyến tính.

</div>

## 1. Bài toán mở đầu: Chiếc lon $330\text{ ml}$ tốn ít nhôm nhất

Một nhà sản xuất nước giải khát cần thiết kế lon hình trụ có thể tích đúng $V = 330\text{ ml} = 330\text{ cm}^3$. Để tiết kiệm chi phí nhôm, diện tích toàn phần $S$ của vỏ lon (gồm hai nắp tròn và thân trụ) phải **nhỏ nhất**.

Lon nên làm lùn và rộng, hay cao và mảnh? Hãy thử tính vài kích thước bán kính $r$ (với $h = \frac{330}{\pi r^2}$):

| Bán kính $r$ (cm) | $2{,}5$ | $3{,}0$ | $3{,}5$ | $3{,}745$ | $4{,}0$ | $4{,}5$ |
|---|---|---|---|---|---|---|
| Chiều cao $h$ (cm) | $16{,}81$ | $11{,}67$ | $8{,}58$ | $7{,}49$ | $6{,}57$ | $5{,}19$ |
| Diện tích nhôm $S(r)$ ($\text{cm}^2$) | $303{,}3$ | $276{,}5$ | $265{,}6$ | $264{,}4$ | $265{,}5$ | $273{,}9$ |

**Câu hỏi:** Nhìn bảng, $S(r)$ giảm rồi lại tăng, chạm đáy đâu đó quanh $r \approx 3{,}7\text{ cm}$. Làm sao tìm được kích thước tối ưu chính xác tuyệt đối, và làm sao **chắc chắn** không có giá trị $r$ nào khác (rất nhỏ hoặc rất lớn) cho diện tích nhỏ hơn?

Hầu hết mọi bài toán "tốt nhất", "rẻ nhất", "nhanh nhất" trong kỹ thuật, vật lý và kinh tế đều đi theo cùng một quy trình giải tích.

## 2. Trực giác hình học và mô hình hóa: Đưa thực tế về một biến

![Đồ thị diện tích toàn phần vỏ lon theo bán kính r]({{ site.baseurl }}/img/chapter03/03_04_optimization_can.svg)
*Diện tích vỏ lon $A(r) = 2\pi r^2 + \frac{660}{r}$ (thể tích $330\text{ ml}$) đạt cực tiểu khi chiều cao bằng đường kính ($h = 2r$).*

Tại sao một hàm một biến lại có điểm tối ưu? Hãy nắm bốn trực giác chính sau:

1. **Sự đánh đổi (Trade-off):** Trong bài toán lon nước, diện tích vỏ gồm hai phần đối nghịch: diện tích hai đáy $2\pi r^2$ (tăng khi $r$ tăng) và diện tích thân $\frac{2V}{r}$ (giảm khi $r$ tăng). Cực tiểu nằm đúng tại điểm cân bằng giữa hai xu hướng đó.
2. **Dùng ràng buộc để khử biến:** Đề bài thực tế thường có 2–3 biến ($r$ và $h$), nhưng luôn đi kèm một phương trình ràng buộc (như $\pi r^2 h = 330$). Ràng buộc giúp rút mọi thứ về **một biến duy nhất**.
3. **Miền xác định thực tế:** Kích thước hình học không âm, hoặc bị chặn bởi lượng vật liệu có sẵn. Do đó hàm mục tiêu luôn sống trên một đoạn đóng $[a, b]$ hoặc khoảng mở $(0, \infty)$ — và đầu mút luôn phải được kiểm tra.
4. **Độ phẳng quanh đáy:** Tại điểm tối ưu trơn ($S'(r^*) = 0$), tiếp tuyến nằm ngang. Nhờ vậy, nếu lệch bán kính đi một chút (chẳng hạn $10\%$), diện tích chỉ tăng rất ít (cỡ $(\Delta r)^2 \sim 1\%$). Đây là lý do kỹ thuật cho phép điều chỉnh hình dáng sản phẩm mà gần như không mất tính tối ưu.

## 3. Quy trình và Định lý chuẩn xác

**Quy trình 5 bước giải bài toán tối ưu một biến:**
1. **Đặt biến và ghi đơn vị:** Vẽ hình (nếu có), gọi tên biến, viết đại lượng cần tối ưu (hàm mục tiêu).
2. **Khử biến và tìm miền:** Dùng phương trình ràng buộc đưa hàm mục tiêu về một biến, xác định rõ miền giá trị hợp lệ của biến.
3. **Tìm điểm tới hạn:** Giải $f'(x) = 0$ hoặc tìm nơi $f'(x)$ không tồn tại trong miền đó.
4. **Chứng minh cực trị toàn cục:**
   - Nếu miền là đoạn đóng $[a, b]$: tính và so sánh giá trị $f$ tại các điểm tới hạn và hai đầu mút $a, b$.
   - Nếu miền là khoảng mở hoặc nửa khoảng: dùng dấu của $f'$ (Định lý 1 dưới đây), hoặc kiểm tra tính lồi $f'' \ge 0$ (bài 03_02).
5. **Kết luận:** Trả lời đúng câu hỏi ban đầu, kèm đơn vị và kiểm tra tính hợp lý thực tế.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Một điểm tới hạn duy nhất).** Cho $f$ khả vi trên khoảng $I$ và có **đúng một** điểm tới hạn $c$ trong $I$. Nếu $c$ là cực tiểu địa phương thì $c$ là **cực tiểu toàn cục** trên $I$ (tương tự cho cực đại).
</div>

## 4. Bản chất toán học và chứng minh ("Tại sao lại thế?")

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Giả sử ngược lại, tồn tại $d \in I$ (chẳng hạn $d > c$) sao cho $f(d) < f(c)$.

Vì $c$ là cực tiểu địa phương, tồn tại $\delta > 0$ sao cho $f(x) \ge f(c)$ với mọi $x \in [c, c+\delta]$ (và $c + \delta < d$). Xét hàm liên tục $f$ trên đoạn đóng $[c, d]$: theo định lý Weierstrass, $f$ đạt giá trị lớn nhất tại một điểm $e \in [c, d]$, và:

$$f(e) \ge f(c) > f(d) \implies e \ne d.$$

- Nếu $e \in (c, d)$: theo định lý Fermat, $f'(e) = 0$, tức $e \ne c$ là một điểm tới hạn thứ hai trong $I$ — mâu thuẫn với giả thiết $c$ duy nhất.
- Nếu $e = c$: khi đó $f(x) \le f(c)$ trên toàn đoạn $[c, d]$. Kết hợp với $f(x) \ge f(c)$ trên $[c, c+\delta]$, suy ra $f(x) = f(c)$ (hàm hằng) trên $[c, c+\delta]$. Mọi điểm trong $(c, c+\delta)$ đều có $f' = 0$, lại mâu thuẫn với $c$ duy nhất!

Vậy không thể có $d \in I$ nào với $f(d) < f(c)$, tức $c$ là cực tiểu toàn cục trên $I$.
</div>

**Điểm cần lưu ý:**
- **Địa phương $\ne$ Toàn cục:** Giải $f'(c) = 0$ và thấy $f''(c) > 0$ chỉ mới bảo đảm $c$ là cực tiểu *trong một lân cận nhỏ*. Nếu miền là khoảng mở $(0, \infty)$ mà hàm có nhiều hơn một điểm tới hạn (hoặc có tiệm cận), ta **bắt buộc** phải lập bảng biến thiên hoặc dùng Định lý 1 / tính lồi để khẳng định toàn cục.
- **Độ nhạy bậc hai quanh điểm tối ưu:** Theo xấp xỉ Taylor bậc hai tại điểm tối ưu $f'(x^*) = 0$, ta có $\Delta f = f(x^* + \Delta x) - f(x^*) \approx \frac{1}{2}f''(x^*)(\Delta x)^2$. Sai số hàm mục tiêu chỉ tỷ lệ với *bình phương* độ lệch biến!

## 5. Ví dụ minh họa và thí nghiệm khám phá

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Rào đất ven sông).** Có $100\text{ m}$ lưới để rào một mảnh đất hình chữ nhật dọc bờ sông (cạnh giáp sông không cần rào). Diện tích lớn nhất bằng bao nhiêu?

Gọi $x$ (m) là cạnh vuông góc với sông. Cạnh song song với sông dài $100 - 2x$. Diện tích cần tối đa hóa là:

$$A(x) = x(100 - 2x), \qquad x \in [0, 50].$$

Ta có $A'(x) = 100 - 4x = 0 \iff x = 25$. So sánh giá trị tại điểm tới hạn và hai biên: $A(0) = A(50) = 0$, $A(25) = 1250$. Vậy diện tích lớn nhất là $1250\text{ m}^2$ với kích thước $25\text{ m} \times 50\text{ m}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Lon nước $330\text{ ml}$).** Hình trụ bán kính $r$, chiều cao $h$, thể tích $V = \pi r^2 h = 330\text{ cm}^3$. Rút $h = \dfrac{V}{\pi r^2}$, diện tích toàn phần là:

$$S(r) = 2\pi r^2 + 2\pi rh = 2\pi r^2 + \frac{2V}{r}, \qquad r > 0.$$

Giải $S'(r) = 4\pi r - \dfrac{2V}{r^2} = 0 \iff r^3 = \dfrac{V}{2\pi}$, cho $r^* = \left(\dfrac{330}{2\pi}\right)^{1/3} \approx 3{,}745\text{ cm}$. Khi đó $h^* = \dfrac{V}{\pi (r^*)^2} = 2r^* \approx 7{,}49\text{ cm}$ và $S_{\min} \approx 264{,}4\text{ cm}^2$. Vì $S''(r) = 4\pi + \dfrac{4V}{r^3} > 0$ trên $(0, \infty)$, $S$ lồi nên đây chắc chắn là min toàn cục.

Kết luận: lon tiết kiệm nhôm nhất có **chiều cao bằng đường kính** ($h = 2r$). Với lon thực tế $r = 3{,}3\text{ cm}$, $S \approx 268{,}4\text{ cm}^2$, chỉ tốn hơn tối ưu $1{,}5\%$. Lon ngoài đời cao hơn vì nắp và đáy làm dày hơn thân để chịu áp suất, đồng thời lon mảnh dễ cầm hơn.
</div>

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá (Độ nhạy quanh điểm tối ưu).** Kiểm tra mức tăng diện tích nhôm khi bán kính $r$ lệch khỏi giá trị tối ưu $r^* \approx 3{,}745\text{ cm}$ của lon $330\text{ ml}$:

| Kịch bản | Bán kính $r$ (cm) | Độ lệch $\frac{r - r^*}{r^*}$ | Diện tích $S(r)$ ($\text{cm}^2$) | Mức tăng $\frac{S(r) - S_{\min}}{S_{\min}}$ |
|---|---|---|---|---|
| Tối ưu lý thuyết | $3{,}745$ | $0\%$ | $264{,}4$ | $0\%$ |
| Lệch $-10\%$ | $3{,}371$ | $-10\%$ | $267{,}2$ | $+1{,}06\%$ |
| Lệch $+10\%$ | $4{,}120$ | $+10\%$ | $266{,}9$ | $+0{,}95\%$ |
| Lon chuẩn $330\text{ ml}$ | $3{,}300$ | $-11{,}9\%$ | $268{,}4$ | $+1{,}51\%$ |

Hãy tự trả lời 3 câu hỏi khám phá sau:
1. Tại sao lệch bán kính tới $\pm 10\%$ mà diện tích nhôm chỉ tăng khoảng $1\%$?
2. Nếu giữ nguyên tỷ lệ vật liệu (nắp/đáy dày gấp $k$ lần thân), điều kiện $h = 2r$ sẽ thay đổi thành gì (xem thêm bài tập 5)?
3. Nếu bỏ đi một nắp trên (làm cốc trụ không nắp), chiều cao tối ưu sẽ bằng $r$ hay $2r$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì tại $r^*$, $S'(r^*) = 0$: sai số cấp một triệt tiêu, độ tăng tỷ lệ với $(\Delta r)^2$, mà $(0{,}1)^2 = 0{,}01 = 1\%$.
2. Khi nắp và đáy dày gấp $k$ lần thân, lượng vật liệu tỷ lệ với $2k\pi r^2 + \frac{2V}{r}$, cực tiểu đạt tại $h = 2kr$ (nắp dày hơn $\implies$ thu nhỏ bán kính và tăng chiều cao!).
3. Không nắp: $S = \pi r^2 + \frac{2V}{r}$, đạo hàm $2\pi r - \frac{2V}{r^2} = 0 \implies V = \pi r^3 \implies h = r$ (chiều cao bằng bán kính).

</details>
</div>

## Video ngắn

{% include reel.html src="optimal-can.mp4" caption="Lon nước tiết kiệm nhất: lon trụ thể tích 330 cm³, đổi bán kính; diện tích nhỏ nhất khi chiều cao bằng đường kính, lúc đó A′(r) = 0; A'' > 0 xác nhận cực tiểu, nắp đắt gấp đôi cho h = 4r, đổi thể tích mà h = 2r vẫn giữ, so với hộp lập phương và quả cầu, và đáy phẳng: lệch bán kính 10% chỉ tốn thêm khoảng 1% (video không lời, khoảng 3 phút 12 giây)." %}

{% include reel.html src="calc-0304-optim-constraints-bounds.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Quy trình 4 bước giải bài toán tối ưu một biến qua bài toán hàng rào 120 m sát tường (max 1 800 m² tại x = 30 m, y = 60 m), kiểm tra A″ < 0 và cái bẫy điểm biên trên g(x) = x³ − 3x² + 2 đoạn [0, 4] (khoảng 3 phút 4 giây)." %}

## 6. Ứng dụng

Từ nguyên lý cực tiểu hóa thời gian trong vật lý đến tối ưu hóa lợi nhuận và khớp dữ liệu trong học máy, cùng một bộ công cụ đạo hàm đều giải quyết trọn vẹn.

### Nhóm A – Vật lý: Định luật khúc xạ Snell từ nguyên lý Fermat

Ánh sáng đi từ điểm $A$ (cao $a$ trên mặt nước) đến điểm $B$ (sâu $b$ dưới mặt nước), hai điểm cách nhau $d$ theo phương ngang; vận tốc ánh sáng trong không khí là $v_1$, trong nước là $v_2$. Theo nguyên lý Fermat, tia sáng chọn đường đi mất **ít thời gian nhất**. Nếu tia cắt mặt nước tại hoành độ $x$, tổng thời gian đi là:

$$T(x) = \frac{\sqrt{a^2 + x^2}}{v_1} + \frac{\sqrt{b^2 + (d-x)^2}}{v_2}.$$

Đạo hàm theo $x$:

$$T'(x) = \frac{x}{v_1\sqrt{a^2 + x^2}} - \frac{d-x}{v_2\sqrt{b^2 + (d-x)^2}} = \frac{\sin\theta_1}{v_1} - \frac{\sin\theta_2}{v_2},$$

với $\theta_1, \theta_2$ là góc tới và góc khúc xạ so với pháp tuyến. Giải $T'(x) = 0$ cho ngay $\dfrac{\sin\theta_1}{v_1} = \dfrac{\sin\theta_2}{v_2}$ — chính là **định luật Snell**! Hơn nữa, cả hai số hạng của $T(x)$ đều có đạo hàm cấp hai dương, nên $T(x)$ lồi và điểm dừng là min toàn cục duy nhất.

### Nhóm B – Kinh tế học: Giá bán tối ưu

Hàm cầu thị trường là $p = 100 - 0{,}5q$ (nghìn đồng), chi phí sản xuất là $C(q) = 20q + 500$. Lợi nhuận theo sản lượng $q$ là:

$$P(q) = (100 - 0{,}5q)q - 20q - 500 = 80q - 0{,}5q^2 - 500.$$

Giải $P'(q) = 80 - q = 0 \implies q = 80$, khi đó giá bán tối ưu là $p = 60$ nghìn đồng và lợi nhuận cực đại $P(80) = 2700$. Vì $P''(q) = -1 < 0$ nên đây là max toàn cục.

### Nhóm C – Học máy: Bình phương tối thiểu một tham số

Tìm hệ số góc $w$ để đường thẳng $y = wx$ khớp nhất với tập dữ liệu $(1, 2), (2, 3), (3, 7)$ theo nghĩa cực tiểu tổng bình phương sai số $L(w) = \sum_{i} (y_i - w x_i)^2$. Giải $L'(w) = -2\sum_i x_i(y_i - wx_i) = 0$ cho công thức đóng:

$$w = \frac{\sum x_i y_i}{\sum x_i^2} = \frac{1\cdot 2 + 2\cdot 3 + 3\cdot 7}{1^2 + 2^2 + 3^2} = \frac{29}{14} \approx 2{,}071.$$

Vì $L''(w) = 2\sum x_i^2 > 0$, $L$ là hàm lồi ngặt nên đây là min toàn cục duy nhất. Hồi quy tuyến tính nhiều biến (chương 12) làm đúng công việc này bằng gradient.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá & Mở rộng, tiếp nối bởi mức tổng hợp Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Hai số dương có tổng $20$. Tích lớn nhất bằng bao nhiêu?
2. Tìm điểm trên parabol $y = x^2$ gần điểm $(0, 2)$ nhất.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $x(20 - x)$ lớn nhất khi $x = 10$: tích $100$.
2. Cực tiểu $D(x) = x^2 + (x^2 - 2)^2$: $D' = 2x(2x^2 - 3) = 0$, $x = \pm\sqrt{3/2}$. Điểm $(\pm\sqrt{1{,}5};\ 1{,}5)$, khoảng cách $\tfrac{\sqrt{7}}{2} \approx 1{,}32$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Từ tấm bìa vuông cạnh $12\text{ cm}$, cắt bốn hình vuông cạnh $x$ ở bốn góc rồi gấp thành hộp không nắp. Tìm $x$ để thể tích lớn nhất.
4. Một cửa sổ gồm hình chữ nhật và nửa hình tròn phía trên, chu vi $6\text{ m}$. Tìm bán kính để cửa sổ có diện tích lớn nhất.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $V = x(12 - 2x)^2$, $x \in [0, 6]$. $V' = (12 - 2x)(12 - 6x) = 0$ tại $x = 2$. $V_{\max} = 128\text{ cm}^3$.
4. Chiều rộng $2r$, chiều cao $h$: $2r + 2h + \pi r = 6$. $A = 2rh + \tfrac{1}{2}\pi r^2 = r(6 - 2r - \pi r) + \tfrac{1}{2}\pi r^2$. $A' = 6 - 4r - \pi r = 0$, $r = \tfrac{6}{4 + \pi} \approx 0{,}84\text{ m}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh rằng với lon có thể tích $V$ mà nắp và đáy dày gấp $k$ lần thân, lượng vật liệu nhỏ nhất khi $h = 2kr$.
6. Tổng quát hóa bài bình phương tối thiểu: tìm $b$ cực tiểu $\sum (y_i - b)^2$. Còn $\sum \lvert y_i - b\rvert$ thì sao?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Vật liệu tỷ lệ với $M = 2k\pi r^2 + 2\pi rh = 2k\pi r^2 + \tfrac{2V}{r}$. $M' = 0$ cho $r^3 = \tfrac{V}{2k\pi}$, tức $\pi r^2 h = V = 2k\pi r^3$, suy ra $h = 2kr$.
6. $b = \bar{y}$ (trung bình cộng). Với trị tuyệt đối, đạo hàm (khi tồn tại) bằng số điểm $y_i < b$ trừ số điểm $y_i > b$; cực tiểu đạt tại **trung vị** (median).
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi tối ưu trên một đoạn đóng $[a, b]$ so với trên một khoảng mở $(0, \infty)$, bước kiểm tra cực trị toàn cục khác nhau ở điểm nào?
8. *(Tư duy phản biện)* Một sinh viên giải bài toán rào đất ven sông (Ví dụ 1) bằng cách đặt $A'(x) = 0 \implies x = 25$, thấy $A''(25) = -4 < 0$ rồi kết luận ngay $A(25)$ là diện tích lớn nhất mà không xét miền $[0, 50]$. Lối làm này có thể sai nghiêm trọng ở bài toán nào? Hãy nêu ví dụ một bài toán tối ưu mà nghiệm thực tế nằm ở **đầu mút biên** chứ không phải điểm dừng $f'(x) = 0$.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Trên $[a, b]$, ta chỉ cần liệt kê điểm tới hạn trong $(a, b)$ và tính $f(a), f(b)$ rồi so sánh trực tiếp (không bắt buộc xét $f''$). Trên $(0, \infty)$ không có đầu mút để tính, nên bắt buộc phải dùng bảng biến thiên, Định lý 1 (duy nhất điểm tới hạn) hoặc tính lồi ($f'' \ge 0$) để loại trừ khả năng hàm tụt sâu hơn ở vô cực.
8. Lỗi bỏ qua biên rất nguy hiểm khi điểm dừng nằm *ngoài* miền hợp lệ hoặc khi hàm đạt cực trị tại biên. Ví dụ: trong bài toán đường dây từ bờ $A$ ra đảo $B$ (bài 9 dưới đây), nếu chi phí đi trên bờ đắt gần bằng dưới nước (chẳng hạn $480$ vs $500$ triệu/km) và khoảng cách $AC = 5\text{ km}$ quá ngắn, nghiệm giải tích $C'(x) = 0$ có thể vượt quá $5\text{ km}$ (tức $x > 5$, nằm ngoài đoạn $[0, 5]$) — khi đó phương án tối ưu là kéo thẳng một mạch từ $A$ ra $B$ (đầu mút $x = 5$)!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Nếu mô hình hóa đường thẳng tổng quát $y = wx + b$ (hai tham số $w, b$) để khớp dữ liệu bằng bình phương tối thiểu $L(w, b) = \sum_{i=1}^n (y_i - wx_i - b)^2$, ta làm thế nào để tối ưu *đồng thời* cả $w$ và $b$? Gợi ý: cố định $w$ để tìm $b$ tối ưu theo bài tập 6, rồi thế ngược lại thành bài toán tối ưu một biến theo $w$!
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Với $w$ cố định, $b$ cực tiểu $\sum (y_i - wx_i - b)^2$ là trung bình cộng: $b^*(w) = \bar{y} - w\bar{x}$. Thế vào $L(w, b^*(w)) = \sum \big[(y_i - \bar{y}) - w(x_i - \bar{x})\big]^2$: đây lại là bài toán một biến đi qua gốc tọa độ sau khi trừ trung bình, cho ngay $w^* = \dfrac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$!
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

10. Tìm diện tích lớn nhất của hình chữ nhật nội tiếp trong nửa đường tròn bán kính $R$ (hai đỉnh nằm trên đường kính, hai đỉnh trên nửa đường tròn).
11. Tìm bán kính $r$ và chiều cao $h$ của hình trụ có thể tích lớn nhất nội tiếp trong hình cầu bán kính $R$.
12. Đường dây nối từ trạm $A$ trên bờ biển thẳng đến đảo $B$ cách bờ $3\text{ km}$. Điểm $C$ trên bờ gần $B$ nhất cách $A$ $5\text{ km}$. Chi phí đi dây trên bờ là $300$ triệu đồng/km, dưới nước là $500$ triệu đồng/km. Chọn điểm $M$ trên $AC$ cách $C$ khoảng $x$ để tổng chi phí nhỏ nhất.
13. Tìm điểm trên đồ thị $y = \sqrt{x}$ gần điểm $(4, 0)$ nhất.
14. Trong các hình nón có đường sinh $l$ cho trước, tìm chiều cao $h$ để thể tích hình nón lớn nhất.
15. Cho $a, b > 0$. Tìm giá trị nhỏ nhất của $f(x) = \dfrac{a}{\sin x} + \dfrac{b}{\cos x}$ trên $\left(0, \dfrac{\pi}{2}\right)$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

10. Gọi nửa bề rộng là $x \in [0, R]$, chiều cao là $\sqrt{R^2 - x^2}$. Cực đại hóa $x^2(R^2 - x^2)$ được $x = \tfrac{R}{\sqrt{2}}$, diện tích lớn nhất $A_{\max} = R^2$.
11. $r^2 = R^2 - \tfrac{h^2}{4}$, $V(h) = \pi\left(R^2 - \tfrac{h^2}{4}\right)h$ với $h \in [0, 2R]$. $V'(h) = 0 \implies h = \dfrac{2R}{\sqrt{3}}$, $r = R\sqrt{\dfrac{2}{3}}$.
12. Chi phí $C(x) = 300(5 - x) + 500\sqrt{x^2 + 9}$, $x \in [0, 5]$. Giải $C'(x) = -300 + \tfrac{500x}{\sqrt{x^2+9}} = 0$ được $x = \dfrac{9}{4} = 2{,}25\text{ km}$.
13. Cực tiểu hóa $D^2(x) = (x - 4)^2 + x = x^2 - 7x + 16$ ($x \ge 0$): $x = \dfrac{7}{2}$, điểm $\left(\dfrac{7}{2},\, \sqrt{\dfrac{7}{2}}\right)$, khoảng cách $\dfrac{\sqrt{15}}{2}$.
14. $V(h) = \tfrac{1}{3}\pi(l^2 - h^2)h$ ($0 \le h \le l$). $V'(h) = \tfrac{1}{3}\pi(l^2 - 3h^2) = 0 \implies h = \dfrac{l}{\sqrt{3}}$.
15. $f'(x) = -\tfrac{a\cos x}{\sin^2 x} + \tfrac{b\sin x}{\cos^2 x} = 0 \implies \tan x = (a/b)^{1/3}$. Khi đó $\sin x = \tfrac{a^{1/3}}{\sqrt{a^{2/3}+b^{2/3}}}$, $\cos x = \tfrac{b^{1/3}}{\sqrt{a^{2/3}+b^{2/3}}}$, nên $f_{\min} = \left(a^{2/3} + b^{2/3}\right)^{3/2}$.
{: start="10"}

</details>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy trình 5 bước:** Đặt biến có đơn vị $\to$ Dùng ràng buộc rút về một biến & xác định miền $\to$ Tìm điểm tới hạn $\to$ Chứng minh cực trị toàn cục (so sánh biên hoặc Định lý 1 / tính lồi) $\to$ Kết luận hợp lý.
- **Bảo đảm toàn cục:** Một điểm tới hạn duy nhất là cực tiểu địa phương trên khoảng thì là cực tiểu toàn cục; với hàm lồi, mọi điểm dừng là cực tiểu toàn cục.
- **Kết quả kinh điển:** Lon trụ tối ưu có $h = 2r$; định luật Snell là điều kiện $T'(x) = 0$; bình phương tối thiểu cho $w = \sum x_i y_i / \sum x_i^2$.
</div>
