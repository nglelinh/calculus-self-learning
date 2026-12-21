---
layout: post
title: "Các định lý giá trị trung bình"
chapter: '02'
order: 5
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Định lý Fermat, Rolle, Lagrange và Cauchy, cùng chứng minh; hệ quả về hàm hằng và hàm đơn điệu; dùng định lý Lagrange để chứng minh bất đẳng thức."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được liên kết giữa tốc độ *tức thời* ($f'(c)$) và biến thiên *trung bình* trên cả đoạn ($\frac{f(b)-f(a)}{b-a}$);
- phát biểu và chứng minh được chuỗi bốn định lý Fermat, Rolle, Lagrange, Cauchy;
- suy ra được từ dấu của $f'$ tính hằng, tính đơn điệu ngặt và điều kiện Lipschitz của $f$;
- vận dụng định lý Lagrange để chứng minh các bất đẳng thức kinh điển như $\lvert\sin a - \sin b\rvert \le \lvert a - b\rvert$ và $\dfrac{x}{1+x} < \ln(1+x) < x$.

</div>

## 1. Bài toán mở đầu: Chiếc xe có chắc chắn đã vượt tốc độ?

Một đoạn đường cao tốc dài $15\text{ km}$ lắp hai camera đo biển số ở đầu vào và đầu ra (giới hạn tốc độ $90\text{ km/h}$). Một chiếc xe đi qua camera đầu lúc $8{:}00$ và qua camera cuối lúc $8{:}09$ — hết đúng $9$ phút ($0{,}15$ giờ), tức vận tốc trung bình là $\dfrac{15}{0{,}15} = 100\text{ km/h}$.

Khi nhận giấy phạt, tài xế lập luận: *"Hai camera chỉ ghi nhận thời điểm chứ không đo vận tốc tức thời; tại thời điểm qua hai camera, xe chỉ chạy ở tốc độ $80\text{ km/h}$."*

Câu hỏi đặt ra: **Có khả năng nào xe đi được $15\text{ km}$ trong $9$ phút mà đồng hồ tốc độ suốt chặng đường không bao giờ chỉ $100\text{ km/h}$ không?**

Trực giác nói không — nhưng toán học cần một lời khẳng định chặt chẽ: nếu vị trí $s(t)$ thay đổi liên tục và có vận tốc tức thời ở mọi thời điểm, thì **chắc chắn tồn tại ít nhất một thời điểm $c$ mà vận tốc tức thời $s'(c)$ bằng đúng vận tốc trung bình $100\text{ km/h}$**. Đó là nội dung của **Định lý giá trị trung bình Lagrange** — liên kết quan trọng nhất giữa *thông tin cục bộ* ($f'$) và *hành vi toàn cục* ($f$).

{% include living-textbook.html src="living_textbook_calc_mvt.mp4" caption="Định lý giá trị trung bình Lagrange: trượt song song đường dây cung nối hai đầu mút [a, b] cho tới khi tiếp xúc đường cong tại điểm c có độ dốc tức thời bằng độ dốc trung bình (Living Math Textbook, thuyết minh tiếng Việt)." %}

## 2. Trực giác hình học: Đường dây cung và tiếp tuyến song song

![Định lý giá trị trung bình Lagrange]({{ site.baseurl }}/img/chapter02/02_05_mvt_rolle.svg)
*Định lý giá trị trung bình: tồn tại ít nhất một điểm $c \in (a, b)$ có tiếp tuyến song song với dây cung nối $(a, f(a))$ và $(b, f(b))$.*

Xét chuỗi lập luận hình học đi từ cực trị đến dây cung nghiêng:

1. **Đỉnh đồi nằm ngang (Fermat):** Nếu một đường cong trơn đạt đỉnh cao nhất (cực đại) hoặc đáy thấp nhất (cực tiểu) tại điểm trong $c$, tiếp tuyến tại $c$ không thể chúc lên hay chúc xuống — nó buộc phải **nằm ngang** ($f'(c) = 0$).
2. **Hai đầu bằng nhau thì có đỉnh/đáy ở giữa (Rolle):** Nếu một sợi dây trơn nối hai điểm có cùng độ cao $f(a) = f(b)$, sợi dây hoặc nằm ngang thẳng tắp, hoặc phải vồng lên cao nhất / võng xuống thấp nhất tại ít nhất một điểm trong $c \in (a, b)$ — nơi tiếp tuyến nằm ngang ($f'(c) = 0$).
3. **Nghiêng khung tọa độ (Lagrange):** Nếu $f(a) \ne f(b)$, nối hai đầu mút bằng một **dây cung** có hệ số góc $\dfrac{f(b)-f(a)}{b-a}$. Khi trừ đi hàm bậc nhất biểu diễn dây cung (hoặc xoay hệ trục để dây cung nằm ngang), bài toán quy về đúng định lý Rolle. Điểm có tiếp tuyến song song với dây cung chính là điểm mà $f'(c) = \dfrac{f(b)-f(a)}{b-a}$.

{% include reel.html src="mean-value-theorem.mp4" caption="Định lý giá trị trung bình: xe đi 120 km hết 2 giờ, có lúc đồng hồ chỉ đúng 60 km/h, nơi tiếp tuyến song song với cát tuyến; với x² điểm c nằm chính giữa, |x| có góc nhọn nên định lý hỏng, ước lượng |sin b − sin a| ≤ |b − a| và tính nhẩm √101 (video không lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-0205-mvt-rolle-cauchy.mp4" caption="Định lý giá trị trung bình từ Rolle đến Lagrange: trực giác xe đi 120 km hết 2 giờ, định lý Rolle f(a) = f(b) suy ra tiếp tuyến ngang tại đỉnh, trượt dây cung song song chạm tiếp xúc đường cong, mẹo chứng minh bằng hàm h(x), kiểm chứng f(x) = x² trên [0, 2] có c = 1, phản ví dụ |x| gãy góc, cùng hệ quả |sin b − sin a| ≤ |b − a| và f' = 0 ⇒ hàm hằng (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

## 3. Khám phá quy luật qua ví dụ kiểm chứng

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét ba hàm số trên đoạn $[-1, 1]$ có cùng giá trị hai đầu $f(-1) = f(1) = 1$:

| Hàm số | $f(-1)$ và $f(1)$ | Khả vi trên $(-1, 1)$? | Điểm $c \in (-1, 1)$ thỏa $f'(c) = 0$ |
|---|---|---|---|
| $f_1(x) = x^2$ | $1$ và $1$ | Có ($f_1'(x) = 2x$) | $c = 0$ (duy nhất) |
| $f_2(x) = \cos(\pi x) + 2$ | $1$ và $1$ | Có ($f_2'(x) = -\pi\sin(\pi x)$) | $c = 0$ (nếu xét trên $[-2, 2]$ có tới $3$ điểm) |
| $f_3(x) = \lvert x\rvert$ | $1$ và $1$ | **Không** (gãy tại $x = 0$) | **Không có** điểm nào ($f_3' = \pm 1 \ne 0$) |

Xét $3$ câu hỏi sau:
1. Định lý Rolle đảm bảo tồn tại *ít nhất một* điểm $c$, nhưng $c$ có nhất thiết duy nhất không?
2. Nếu bỏ giả thiết *"khả vi trên khoảng mở $(a, b)$"* (như $f_3(x) = \lvert x\rvert$), kết luận còn đúng không?
3. Định lý có đòi hỏi $f$ phải khả vi tại hai đầu mút $a$ và $b$ không? (Gợi ý: thử xét $f(x) = \sqrt{1 - x^2}$ trên $[-1, 1]$.)

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. **Không duy nhất:** Nếu hàm dao động lên xuống nhiều lần (như $\cos(\pi x)$ trên $[-2, 2]$), có thể có nhiều đỉnh và đáy, tức nhiều điểm $c$.
2. **Không:** Hàm $f_3(x) = \lvert x\rvert$ liên tục trên $[-1, 1]$ và $f_3(-1) = f_3(1)$, nhưng vì thiếu khả vi tại $0$ nên không có điểm nào có tiếp tuyến nằm ngang.
3. **Không cần khả vi tại $a, b$:** Nửa đường tròn $f(x) = \sqrt{1 - x^2}$ có tiếp tuyến thẳng đứng tại $\pm 1$ (không khả vi tại hai đầu mút), nhưng vẫn liên tục trên $[-1, 1]$ và khả vi trên $(-1, 1)$, nên vẫn có $c = 0$ thỏa $f'(0) = 0$.

</details>
</div>

## 4. Các định lý chuẩn xác

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Fermat).** Nếu $f$ đạt cực đại hoặc cực tiểu địa phương tại điểm trong $c$ và $f$ khả vi tại $c$ thì $f'(c) = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Rolle).** Nếu $f$ liên tục trên $[a, b]$, khả vi trên $(a, b)$ và $f(a) = f(b)$ thì tồn tại $c \in (a, b)$ sao cho $f'(c) = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Lagrange — Giá trị trung bình).** Nếu $f$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$ thì tồn tại $c \in (a, b)$ sao cho:

$$f'(c) = \frac{f(b) - f(a)}{b - a}, \qquad \text{hay} \qquad f(b) - f(a) = f'(c)(b - a).$$
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1 (Từ đạo hàm suy ra hành vi toàn cục).** Cho $f$ khả vi trên khoảng $I$.

1. Nếu $f'(x) = 0$ với mọi $x \in I$ thì $f$ là hàm hằng trên $I$.
2. Nếu $f'(x) > 0$ với mọi $x \in I$ thì $f$ tăng ngặt trên $I$ (tương tự, $f' < 0$ thì giảm ngặt).
3. Nếu $\lvert f'(x)\rvert \le K$ trên $I$ thì $\lvert f(x) - f(y)\rvert \le K\lvert x - y\rvert$ với mọi $x, y \in I$ (điều kiện Lipschitz).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Cauchy — Giá trị trung bình mở rộng).** Nếu $f, g$ liên tục trên $[a, b]$, khả vi trên $(a, b)$, và $g'(x) \ne 0$ trên $(a, b)$, thì tồn tại $c \in (a, b)$ sao cho:

$$\frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)}.$$
</div>

## 5. Chứng minh và bản chất toán học

Chuỗi bốn định lý tạo thành một bậc thang suy diễn chặt chẽ: **Weierstrass (01_06) + Fermat $\implies$ Rolle $\implies$ Lagrange & Cauchy**.

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1 (Fermat).** Giả sử $f$ đạt cực đại địa phương tại $c$: $f(c+h) \le f(c)$ với $\lvert h\rvert$ đủ nhỏ. Với $h > 0$, $\dfrac{f(c+h) - f(c)}{h} \le 0$, nên $f'(c) = f'_+(c) \le 0$. Với $h < 0$, tỷ số sai phân $\ge 0$, nên $f'(c) = f'_-(c) \ge 0$. Kết hợp lại được $f'(c) = 0$. Trường hợp cực tiểu làm tương tự.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2 (Rolle).** Theo định lý Weierstrass (bài 01_06), $f$ đạt giá trị lớn nhất $M$ và giá trị nhỏ nhất $m$ trên đoạn đóng $[a, b]$. Nếu $M = m$ thì $f$ là hàm hằng và $f' = 0$ khắp nơi. Nếu $M > m$ thì ít nhất một trong hai giá trị $M$ hoặc $m$ phải khác $f(a) = f(b)$, nên nó đạt được tại một điểm trong $c \in (a, b)$. Theo Định lý Fermat, $f'(c) = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 3 (Lagrange).** Xét hiệu giữa đường cong và dây cung nối hai đầu mút:

$$g(x) = f(x) - f(a) - \frac{f(b) - f(a)}{b - a}(x - a).$$

Hàm $g$ liên tục trên $[a, b]$, khả vi trên $(a, b)$, và $g(a) = g(b) = 0$. Theo Định lý Rolle tồn tại $c \in (a, b)$ sao cho $g'(c) = 0$, tức $f'(c) = \dfrac{f(b) - f(a)}{b - a}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Hệ quả 1.** Với mọi $x < y$ trong $I$, Định lý Lagrange cho $f(y) - f(x) = f'(c)(y - x)$ với $c \in (x, y)$. Nếu $f' = 0$ thì $f(y) = f(x)$. Nếu $f' > 0$ thì $f(y) > f(x)$. Nếu $\lvert f'\rvert \le K$ thì $\lvert f(y) - f(x)\rvert \le K(y - x)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 4 (Cauchy).** Trước hết $g(b) \ne g(a)$, vì nếu bằng nhau thì Rolle suy ra $g'(c) = 0$ ở đâu đó, trái giả thiết. Đặt hàm phụ:

$$h(x) = \big(f(b) - f(a)\big)g(x) - \big(g(b) - g(a)\big)f(x).$$

Tính trực tiếp được $h(a) = f(b)g(a) - g(b)f(a) = h(b)$. Theo Rolle có $c \in (a, b)$ với $h'(c) = 0$, tức $\big(f(b) - f(a)\big)g'(c) = \big(g(b) - g(a)\big)f'(c)$. Chia hai vế cho $g'(c)\big(g(b) - g(a)\big)$ là xong.
</div>

**Điểm cần lưu ý:**
- Hệ quả 1.1 (*"$f' = 0$ trên khoảng thì $f$ hằng"*) là lý do hai nguyên hàm bất kỳ của cùng một hàm trên một khoảng chỉ khác nhau một hằng số (Chương 4). Lưu ý từ khóa **"trên một khoảng"**: nếu miền xác định bị tách làm hai khoảng rời nhau (như $f(x) = \operatorname{sgn}(x)$ trên $\mathbb{R}\setminus\{0\}$), $f'$ vẫn bằng $0$ tại mọi điểm thuộc miền xác định nhưng $f$ không là hàm hằng trên toàn miền.
- Định lý Lagrange là trường hợp riêng của Định lý Cauchy khi $g(x) = x$. Còn Định lý Cauchy chính là công cụ để chứng minh Quy tắc L'Hôpital ở bài sau.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm $c$ trong định lý Lagrange).** Với $f(x) = x^3$ trên $[0, 2]$: hệ số góc dây cung là $\dfrac{8 - 0}{2 - 0} = 4$. Giải $f'(c) = 3c^2 = 4$ được $c = \dfrac{2}{\sqrt{3}} \approx 1{,}1547 \in (0, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chứng minh bất đẳng thức bằng Lagrange).**

- **$\lvert\sin a - \sin b\rvert \le \lvert a - b\rvert$:** Vì $\lvert(\sin x)'\rvert = \lvert\cos x\rvert \le 1$, suy ra ngay từ Hệ quả 1.3.
- **$\dfrac{x}{1+x} < \ln(1+x) < x$ với $x > 0$:** Áp dụng Lagrange cho $\ln t$ trên $[1, 1+x]$: $\ln(1+x) - \ln 1 = \dfrac{1}{c}\cdot x$ với $1 < c < 1+x$. Vì $\dfrac{1}{1+x} < \dfrac{1}{c} < 1$, nhân với $x > 0$ ta được bất đẳng thức. (Thử $x = 0{,}5$: $0{,}333 < 0{,}405 < 0{,}5$.)
- **$e^x \ge 1 + x$ với mọi $x \in \mathbb{R}$:** Với $x > 0$, $e^x - 1 = e^c x > x$ (vì $e^c > 1$); với $x < 0$, $e^x - 1 = e^c x$ với $c \in (x, 0)$, lúc này $e^c < 1$ và $x < 0$ nên $e^c x > x$.
</div>

## 6. Ứng dụng

### Nhóm A – Giao thông: Camera đo tốc độ trung bình

Quay lại bài toán ở mục 1: vị trí $s(t)$ của ô tô là hàm khả vi theo thời gian, $s(0{,}15) - s(0) = 15\text{ km}$. Theo Định lý Lagrange, tồn tại ít nhất một thời điểm $c \in (0, 0{,}15)$ sao cho:

$$s'(c) = \frac{15}{0{,}15} = 100\text{ km/h}.$$

Dù tại hai đầu camera xe chỉ chạy $80\text{ km/h}$, chắc chắn ở giữa quãng đường xe đã phải chạy ít nhất $100\text{ km/h}$ để bù lại thời gian.

### Nhóm B – Học máy: Hằng số Lipschitz và ổn định mạng nơ-ron

Hệ quả 1.3 cho ta công thức tường minh để tính **hằng số Lipschitz** (đã gặp ở bài 01_02): $K = \sup\lvert f'\rvert$. Với hàm kích hoạt sigmoid $\sigma$, ta đã biết ở bài 02_02 rằng $0 < \sigma'(x) = \sigma(x)(1-\sigma(x)) \le \dfrac{1}{4}$, nên:

$$\lvert\sigma(x) - \sigma(y)\rvert \le \frac{1}{4}\lvert x - y\rvert.$$

Một mạng nơ-ron nhiều lớp có hằng số Lipschitz không vượt quá tích các hằng số Lipschitz của từng lớp. Nếu tích này quá lớn, một nhiễu nhỏ ở ảnh đầu vào có thể bị khuếch đại thành dự đoán sai hoàn toàn (adversarial examples). Kỹ thuật *spectral normalization* kiểm soát chuẩn ma trận trọng số từng lớp để giữ tích này nhỏ, giúp mạng sinh ảnh (GAN) và bộ phân loại ổn định hơn.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm $c$ trong định lý Lagrange cho $f(x) = x^2 - 3x$ trên $[1, 4]$.
2. Kiểm tra giả thiết định lý Rolle cho $f(x) = \lvert x\rvert$ trên $[-1, 1]$. Kết luận có đúng không?

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Dây cung: $\dfrac{4 - (-2)}{3} = 2$. Giải $2c - 3 = 2$ được $c = 2{,}5$.
2. $f$ không khả vi tại $0$; không có $c$ nào với $f'(c) = 0$. Giả thiết khả vi là cần thiết.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh $\lvert\arctan a - \arctan b\rvert \le \lvert a - b\rvert$ với mọi $a, b \in \mathbb{R}$.
4. Chứng minh phương trình $x^5 + x - 1 = 0$ có đúng một nghiệm thực.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\lvert(\arctan x)'\rvert = \dfrac{1}{1+x^2} \le 1$, suy ra từ Hệ quả 1.3.
4. Có ít nhất một nghiệm theo định lý giá trị trung gian ($f(0) = -1 < 0$, $f(1) = 1 > 0$). Nếu có hai nghiệm, Rolle suy ra $f'(c) = 5c^4 + 1 = 0$, vô lý.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $\sqrt{1 + x} < 1 + \dfrac{x}{2}$ với mọi $x > 0$.
6. Cho $f$ khả vi trên $\mathbb{R}$ với $f'(x) = f(x)$ mọi $x$. Chứng minh $f(x) = Ce^x$ với một hằng số $C$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Áp dụng Lagrange cho $\sqrt{t}$ trên $[1, 1+x]$: $\sqrt{1+x} - 1 = \dfrac{x}{2\sqrt{c}} < \dfrac{x}{2}$ (vì $c > 1$).
6. Xét $g(x) = f(x)e^{-x}$: $g'(x) = f'(x)e^{-x} - f(x)e^{-x} = 0$ mọi $x \in \mathbb{R}$, nên $g$ là hằng số $C$ theo Hệ quả 1.1.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Xét hàm $f(x) = \dfrac{1}{x}$ trên $[-1, 1]$. Vì $f(-1) = -1$ và $f(1) = 1$, hệ số góc dây cung là $\dfrac{1 - (-1)}{1 - (-1)} = 1$. Thế nhưng $f'(x) = -\dfrac{1}{x^2} < 0$ với mọi $x \ne 0$, không nhận giá trị $1$. Điều này có mâu thuẫn với Định lý Lagrange không?
8. *(Tư duy lựa chọn)* Trong Định lý Cauchy, tại sao ta không thể thay $\dfrac{f(b)-f(a)}{g(b)-g(a)} = \dfrac{f'(c)}{g'(c)}$ bằng cách áp dụng Định lý Lagrange riêng cho $f$ (ra $f'(c_1)$) và riêng cho $g$ (ra $g'(c_2)$) rồi chia cho nhau?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. **Không mâu thuẫn:** $f(x) = \dfrac{1}{x}$ không liên tục (và không xác định) tại $x = 0 \in [-1, 1]$, nên vi phạm giả thiết của Định lý Lagrange.
8. Vì Lagrange cho $f$ và cho $g$ nói chung tạo ra **hai điểm khác nhau** $c_1 \ne c_2$, nên $\dfrac{f'(c_1)}{g'(c_2)}$ không phải là tỷ số tại *cùng một điểm* $c$ như Định lý Cauchy đảm bảo. (Ví dụ trên $[0, 1]$ với $f(x) = x^2$, $g(x) = x^3$, $c_1 = \tfrac{1}{2}$ và $c_2 = \tfrac{1}{\sqrt{3}}$.)
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu **Định lý Giá trị Trung bình của Tích phân** (Chương 4) và **Định lý Darboux**: dù $f'$ không nhất thiết liên tục (như $f(x) = x^2\sin\tfrac{1}{x}$ ở bài 02_01), nhưng nếu $f$ khả vi trên $[a, b]$ thì $f'$ vẫn mang tính chất giá trị trung gian — tức nhận mọi giá trị nằm giữa $f'(a)$ và $f'(b)$.
{: start="9"}

**Mức tổng hợp (phong cách Demidovich).**

7. Kiểm tra các giả thiết của định lý Rolle cho $f(x) = \sqrt[3]{x^2} - 1$ trên $[-1, 1]$ và giải thích kết luận.
8. Dùng định lý Lagrange chứng minh $\dfrac{x}{1 + x} < \ln(1 + x) < x$ với mọi $x > 0$.
9. Chứng minh bất đẳng thức $\lvert \sin a - \sin b\rvert \le \lvert a - b\rvert$ với mọi $a, b \in \mathbb{R}$.
10. Tìm $c$ trong định lý Cauchy cho $f(x) = x^3$, $g(x) = x^2 + 1$ trên $[1, 2]$.
11. Chứng minh phương trình $e^x = 1 + 2x$ có đúng hai nghiệm thực.
12. Cho $f$ khả vi trên $\mathbb{R}$ với $\lvert f'(x)\rvert \le M$ mọi $x \in \mathbb{R}$. Chứng minh $f$ thỏa mãn điều kiện Lipschitz $\lvert f(x) - f(y)\rvert \le M\lvert x - y\rvert$ với mọi $x, y \in \mathbb{R}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $f$ liên tục trên $[-1, 1]$ và $f(-1) = f(1) = 0$, nhưng $f'(x) = \tfrac{2}{3x^{1/3}}$ không tồn tại tại $x = 0$, nên định lý Rolle không áp dụng được (thật vậy $f'(x) \ne 0$ với mọi $x \ne 0$).
8. Áp dụng Lagrange cho $\ln t$ trên $[1, 1+x]$: $\ln(1+x) = \tfrac{x}{c}$ với $1 < c < 1+x$, suy ra $\tfrac{x}{1+x} < \tfrac{x}{c} < x$.
9. Nếu $a = b$ hiển nhiên; nếu $a \ne b$, theo Lagrange $\sin a - \sin b = (\cos c)(a - b)$, lấy trị tuyệt đối và dùng $\lvert\cos c\rvert \le 1$.
10. $\dfrac{f(2)-f(1)}{g(2)-g(1)} = \dfrac{7}{3}$ và $\dfrac{f'(c)}{g'(c)} = \dfrac{3c^2}{2c} = \dfrac{3c}{2}$, suy ra $c = \dfrac{14}{9} \in (1, 2)$.
11. Đặt $h(x) = e^x - 1 - 2x$. $h(0) = 0$; $h(1) = e - 3 < 0$, $h(2) = e^2 - 5 > 0$ nên có thêm ít nhất một nghiệm trong $(1, 2)$. Nếu có từ $3$ nghiệm trở lên, định lý Rolle suy ra $h'(x) = e^x - 2 = 0$ có ít nhất $2$ nghiệm, vô lý.
12. Với $x \ne y$, theo Lagrange tồn tại $c$ giữa $x$ và $y$ sao cho $\lvert f(x) - f(y)\rvert = \lvert f'(c)\rvert\,\lvert x - y\rvert \le M\lvert x - y\rvert$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bậc thang định lý:** Fermat (cực trị khả vi $\implies f' = 0$) $\to$ Rolle ($f(a) = f(b) \implies f'(c) = 0$) $\to$ Lagrange ($f(b) - f(a) = f'(c)(b - a)$) $\to$ Cauchy ($\tfrac{f(b)-f(a)}{g(b)-g(a)} = \tfrac{f'(c)}{g'(c)}$).
- **Từ cục bộ ra toàn cục trên khoảng $I$:** $f' = 0 \implies$ hằng; $f' > 0 \implies$ tăng ngặt; $\lvert f'\rvert \le K \implies$ Lipschitz hằng số $K$.
- **Kỹ thuật chứng minh:** Dùng Rolle để đếm nghiệm phương trình; dùng Lagrange để chứng minh bất đẳng thức bằng cách chặn $f'(c)$.
</div>
