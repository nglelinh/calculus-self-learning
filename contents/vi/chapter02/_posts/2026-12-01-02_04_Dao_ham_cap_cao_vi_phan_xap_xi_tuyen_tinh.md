---
layout: post
title: "Đạo hàm cấp cao, vi phân và xấp xỉ tuyến tính"
chapter: '02'
order: 4
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Đạo hàm cấp hai và cấp n, công thức Leibniz, vi phân dy = f'(x)dx, xấp xỉ f(a + h) ≈ f(a) + f'(a)h và ước lượng sai số đo."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính được đạo hàm cấp hai, cấp $n$ của các hàm sơ cấp và áp dụng công thức Leibniz cho đạo hàm cấp $n$ của tích;
- phát biểu và chứng minh tính chất tương đương: khả vi tại $a \iff f(a+h) = f(a) + Ah + o(h)$;
- sử dụng vi phân $dy = f'(x)\,dx$ và xấp xỉ tuyến tính $L(x)$ để tính nhẩm giá trị hàm và ước lượng sai số;
- tính được sự lan truyền sai số tuyệt đối và sai số tương đối trong đo đạc vật lý, và giải thích bước giảm gradient.

</div>

## 1. Bài toán mở đầu: Sai số đo đạc lan truyền thế nào?

Một kỹ sư đo bán kính của một quả cầu kim loại được $r = 10\text{ cm}$, với sai số thiết bị đo là $\Delta r = \pm 0{,}05\text{ cm}$ (tức sai số tương đối $0{,}5\%$). Thể tích quả cầu là $V = \dfrac{4}{3}\pi r^3 \approx 4189\text{ cm}^3$. Vậy sai số của thể tích $V$ lớn nhất khoảng bao nhiêu?

Ta có thể bấm máy tính $V(10{,}05) - V(10) \approx 63{,}1\text{ cm}^3$. Nhưng nếu công thức phụ thuộc vào nhiều biến đo phức tạp hơn — chẳng hạn đo gia tốc trọng trường $g = \dfrac{4\pi^2 L}{T^2}$ từ chiều dài $L$ và chu kỳ $T$ của con lắc — thì việc tính hiệu ở mọi tổ hợp sai số rất cồng kềnh.

Câu hỏi đặt ra là: **có quy tắc nào cho ta biết ngay độ nhạy của hàm số trước những nhiễu nhỏ đầu vào, đồng thời cho biết sai số của phép xấp xỉ đó là bao nhiêu không?**

Đó chính là vai trò của **vi phân** (xấp xỉ bậc nhất) và **đạo hàm cấp cao** (đo độ cong và kiểm soát sai số bậc hai).

## 2. Trực giác hình học: Đường thẳng tiếp tuyến và độ cong

![Xấp xỉ tuyến tính L(x) quanh x = a]({{ site.baseurl }}/img/chapter02/02_04_linear_approx.svg)
*Đường tiếp tuyến $L(x) = f(a) + f'(a)(x-a)$ xấp xỉ $f(x)$ gần $a$ với sai số tỷ lệ với $(\Delta x)^2$.*

1. **Xấp xỉ tuyến tính (Vi phân) — Phóng đại đường cong:** Khi phóng đại thật lớn đồ thị hàm khả vi $y = f(x)$ quanh điểm $(a, f(a))$, đường cong trông gần như trùng khít với đường tiếp tuyến:
   $$L(x) = f(a) + f'(a)(x - a).$$
   Độ cao của tiếp tuyến thay đổi một lượng $dy = f'(a)\,h$ (gọi là **vi phân**), trong khi độ cao thật của đường cong thay đổi $\Delta y = f(a+h) - f(a)$.
2. **Đạo hàm cấp hai — Vì sao tiếp tuyến vẫn lệch khỏi đường cong?** Tiếp tuyến có độ dốc không đổi, nhưng đường cong thật sự lại **uốn cong** lên hoặc xuống. Tốc độ thay đổi của độ dốc — tức $f''(a)$ — quyết định đường cong tách khỏi tiếp tuyến nhanh hay chậm. Độ cong $|f''|$ càng nhỏ thì xấp xỉ tuyến tính càng chính xác trên một khoảng rộng.


### Video ngắn: Đạo hàm cấp cao, vi phân và xấp xỉ tuyến tính

{% include reel.html src="calc-0204-higher-deriv-linear-approx.mp4" caption="Đạo hàm cấp cao, quy tắc Leibniz, vi phân và xấp xỉ tuyến tính." %}

{% include reel.html src="calc-0204-leibniz-linear-approx.mp4" subtitle="calc-0204-leibniz-linear-approx.vtt" caption="Đạo hàm cấp cao theo quy tắc Leibniz, ước lượng nhanh bằng vi phân toàn phần và đánh giá sai số xấp xỉ tuyến tính (video có lời thuyết minh, khoảng 3 phút)." %}

## 3. Khám phá quy luật qua bảng số liệu

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét hàm $f(x) = \sqrt{x}$ quanh $a = 4$, với $f(4) = 2$ và $f'(4) = \dfrac{1}{4} = 0{,}25$. Ta dùng xấp xỉ tuyến tính $L(4+h) = 2 + 0{,}25h$ để ước lượng $\sqrt{4+h}$ khi thu nhỏ $h$:

| $h$ | Giá trị đúng $\sqrt{4+h}$ | Xấp xỉ $L(4+h) = 2 + 0{,}25h$ | Sai số $\lvert \Delta y - dy\rvert$ | Tỷ số $\dfrac{\text{Sai số}}{h^2}$ |
|---|---|---|---|---|
| $1$ | $2{,}236068$ | $2{,}250000$ | $0{,}013932$ | $0{,}0139$ |
| $0{,}1$ | $2{,}024846$ | $2{,}025000$ | $0{,}000154$ | $0{,}0154$ |
| $0{,}01$ | $2{,}00249844$ | $2{,}00250000$ | $0{,}00000156$ | $0{,}0156$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Khi giảm $h$ đi $10$ lần (từ $0{,}1$ xuống $0{,}01$), sai số giảm đi khoảng bao nhiêu lần?
2. Quan sát cột cuối cùng $\dfrac{\text{Sai số}}{h^2} \approx 0{,}0156 \approx \dfrac{1}{64}$. Hãy tính $\dfrac{1}{2}\lvert f''(4)\rvert$ và so sánh!
3. Vì sao $L(4+h)$ luôn lớn hơn giá trị đúng $\sqrt{4+h}$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Sai số giảm khoảng **$100$ lần** ($0{,}000154 \to 0{,}00000156$), đúng theo tỷ lệ $h^2$!
2. Với $f(x) = x^{1/2}$, $f''(x) = -\dfrac{1}{4x^{3/2}}$, nên $\lvert f''(4)\rvert = \dfrac{1}{32}$, và $\dfrac{1}{2}\lvert f''(4)\rvert = \dfrac{1}{64} = 0{,}015625$ — khớp chính xác đến 4 chữ số!
3. Vì $f''(x) < 0$ (đồ thị $\sqrt{x}$ lõm xuống), nên đường cong luôn nằm **bên dưới** tiếp tuyến của nó.

</details>
</div>

## 4. Định nghĩa và định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đạo hàm cấp cao).** Nếu $f'$ khả vi thì đạo hàm của nó là *đạo hàm cấp hai* $f'' = (f')'$. Tổng quát, đạo hàm cấp $n$ được định nghĩa quy nạp bởi $f^{(n)} = \big(f^{(n-1)}\big)'$. Ký hiệu Leibniz: $\dfrac{d^n y}{dx^n}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức Leibniz cho đạo hàm cấp $n$ của tích).** Nếu $u, v$ có đạo hàm đến cấp $n$ thì:

$$(uv)^{(n)} = \sum_{k=0}^n \binom{n}{k} u^{(k)} v^{(n-k)}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Đặc trưng khả vi bằng xấp xỉ bậc nhất).** $f$ khả vi tại $a$ khi và chỉ khi tồn tại hằng số $A$ sao cho:

$$f(a+h) = f(a) + Ah + o(h) \quad (h \to 0),$$

và khi đó $A = f'(a)$ là duy nhất.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Vi phân và xấp xỉ tuyến tính).** *Vi phân* của $f$ tại $x$ ứng với số gia $dx$ là:

$$dy = f'(x)\,dx.$$

Hàm $L(x) = f(a) + f'(a)(x - a)$ gọi là *xấp xỉ tuyến tính* (hay tuyến tính hóa) của $f$ tại $a$; đồ thị của nó chính là tiếp tuyến tại $(a, f(a))$.
</div>

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Quy nạp theo $n$, hoàn toàn tương tự chứng minh nhị thức Newton: với $n=1$ đúng theo quy tắc tích; bước chuyển từ $n$ sang $n+1$ dùng đẳng thức Pascal $\binom{n}{k} + \binom{n}{k-1} = \binom{n+1}{k}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2.** Nếu $f$ khả vi tại $a$, đặt phần dư $r(h) = f(a+h) - f(a) - f'(a)h$. Khi đó $\dfrac{r(h)}{h} = \dfrac{f(a+h) - f(a)}{h} - f'(a) \xrightarrow{h\to 0} 0$, tức $r(h) = o(h)$. Ngược lại, nếu $f(a+h) = f(a) + Ah + r(h)$ với $r(h)/h \to 0$ thì $\dfrac{f(a+h) - f(a)}{h} = A + \dfrac{r(h)}{h} \xrightarrow{h\to 0} A$, nên $f$ khả vi tại $a$ và $f'(a) = A$.
</div>

**Bản chất toán học của vi phân:** Định lý 2 cho thấy số gia thật $\Delta y = f(a+h) - f(a)$ và vi phân $dy = f'(a)\,h$ chỉ khác nhau một vô cùng bé bậc cao hơn $h$ (tức $o(h)$). Chương 8 (Công thức Taylor) sẽ chứng minh cụ thể hơn: nếu $f''$ tồn tại thì sai số xấp xỉ đúng bằng $\tfrac{1}{2}f''(\xi)h^2$ với $\xi$ nằm giữa $a$ và $a+h$ — đúng như quy luật $O(h^2)$ ta vừa phát hiện ở Thí nghiệm 1!

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đạo hàm cấp $n$ của một số hàm quen thuộc).**

- $(\sin x)^{(n)} = \sin\left(x + \tfrac{n\pi}{2}\right)$: mỗi lần đạo hàm, đồ thị dịch trái $\tfrac{\pi}{2}$. Kiểm tra $n=1$: $\sin(x + \tfrac{\pi}{2}) = \cos x$.
- $\left(\dfrac{1}{1+x}\right)^{(n)} = \dfrac{(-1)^n n!}{(1+x)^{n+1}}$. Kiểm tra $n=2$: $\left(-\tfrac{1}{(1+x)^2}\right)' = \tfrac{2}{(1+x)^3}$.
- $(e^{ax})^{(n)} = a^n e^{ax}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng công thức Leibniz).** Tính $(x^2 e^x)^{(10)}$. Với $u = x^2$ chỉ có ba đạo hàm khác $0$: $u = x^2$, $u' = 2x$, $u'' = 2$, từ cấp $3$ trở đi đều bằng $0$. Vậy tổng Leibniz chỉ còn $3$ số hạng:

$$(x^2 e^x)^{(10)} = \binom{10}{0}x^2 e^x + \binom{10}{1}(2x)e^x + \binom{10}{2}(2)e^x = (x^2 + 20x + 90)e^x.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính gần đúng $\sqrt{4{,}1}$).**

Chọn $f(x) = \sqrt{x}$, $a = 4$, $h = 0{,}1$, $f'(4) = \tfrac{1}{4}$. Vậy $\sqrt{4{,}1} \approx 2 + \tfrac{0{,}1}{4} = 2{,}025$. Giá trị đúng $2{,}024846$, sai số $0{,}000154$. Dự đoán sai số bằng đạo hàm cấp hai: $\tfrac{1}{2}\lvert f''(4)\rvert h^2 = \tfrac{1}{2}\cdot\tfrac{1}{32}\cdot 0{,}01 \approx 0{,}000156$, rất khớp.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính gần đúng $\sin 31^\circ$ — nhớ đổi sang radian!).**

$31^\circ = \tfrac{\pi}{6} + \tfrac{\pi}{180}$. Với $f = \sin$, $a = \tfrac{\pi}{6}$, $h = \tfrac{\pi}{180} \approx 0{,}017453$:

$$\sin 31^\circ \approx \frac{1}{2} + \frac{\sqrt{3}}{2}\cdot 0{,}017453 \approx 0{,}51511.$$

Giá trị đúng là $0{,}51504$.
</div>

## 6. Ứng dụng

Ý tưởng thay hàm cong bằng đường thẳng tiếp tuyến $f(a+h) \approx f(a) + f'(a)h$ là nền tảng của phân tích sai số đo đạc và thuật toán tối ưu hóa hiện đại.

### Nhóm A – Vật lý và kỹ thuật: Lan truyền sai số đo

Quay lại bài toán quả cầu ở mục 1 với $V = \dfrac{4}{3}\pi r^3$, $r = 10\text{ cm}$, $dr = 0{,}05\text{ cm}$:
- Sai số tuyệt đối: $dV = 4\pi r^2\,dr = 4\pi\cdot 100\cdot 0{,}05 \approx 62{,}8\text{ cm}^3$.
- Sai số tương đối: $\dfrac{dV}{V} = 3\dfrac{dr}{r} = 3\cdot 0{,}5\% = 1{,}5\%$.

Quy tắc tổng quát cho mọi công thức dạng lũy thừa $y = Cx^n$: sai số tương đối của $y$ gấp $\lvert n\rvert$ lần sai số tương đối của $x$. Khi đo gia tốc trọng trường bằng con lắc đơn $g = \dfrac{4\pi^2 L}{T^2}$, sai số $1\%$ ở chu kỳ $T$ gây ra sai số $2\%$ ở $g$ (vì số mũ của $T$ là $-2$), nên trong thí nghiệm phải đo chu kỳ $T$ cẩn thận hơn đo chiều dài $L$.

### Nhóm B – Học máy: Vì sao Gradient Descent luôn đi xuống?

Theo xấp xỉ tuyến tính, khi dịch chuyển biến $x$ ngược chiều đạo hàm một bước $\eta > 0$:

$$f\big(x - \eta f'(x)\big) \approx f(x) - \eta\big(f'(x)\big)^2.$$

Nếu $f'(x) \ne 0$ và tốc độ học $\eta > 0$ đủ nhỏ thì vế phải nhỏ hơn hẳn $f(x)$: mỗi bước cập nhật đều làm hàm mất mát giảm! Cụm từ *"đủ nhỏ"* ở đây có nghĩa chính xác là: nhỏ đến mức phần dư $o(h)$ (cỡ $\tfrac{1}{2}f''\eta^2(f')^2$) bị bỏ qua không lấn át được số hạng giảm $-\eta(f')^2$ — đúng như phản ví dụ phân kỳ $\eta = 1{,}5$ ở bài 00_04.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**, kèm các bài tập tổng hợp phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Tính $f''$ của $f(x) = x\ln x$ và $f(x) = e^{-x^2}$.
2. Tính gần đúng $\sqrt[3]{8{,}06}$ và $\ln(1{,}02)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\dfrac{1}{x}$; $(4x^2 - 2)e^{-x^2}$.
2. $2 + \dfrac{0{,}06}{12} = 2{,}005$; $\ln(1{,}02) \approx 0{,}02$ (giá trị đúng $0{,}0198$).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm công thức $(\ln x)^{(n)}$.
4. Cạnh hình lập phương đo được $5\text{ cm}$ với sai số $0{,}1\text{ mm}$. Ước lượng sai số tuyệt đối và tương đối của thể tích.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\dfrac{(-1)^{n-1}(n-1)!}{x^n}$.
4. $dV = 3\cdot 25\cdot 0{,}01 = 0{,}75\text{ cm}^3$; sai số tương đối $3\cdot 0{,}2\% = 0{,}6\%$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Dùng công thức Leibniz tính $(x^3\sin x)^{(20)}$ tại $x = 0$.
6. Chứng minh nếu $f''$ liên tục gần $a$ thì $\lim_{h\to 0}\dfrac{f(a+h) - 2f(a) + f(a-h)}{h^2} = f''(a)$. Công thức này dùng để tính đạo hàm cấp hai bằng số.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Chỉ số hạng $k = 3$ khác $0$ tại $x = 0$: $\binom{20}{3}\cdot 6\cdot(\sin)^{(17)}(0) = 1140\cdot 6\cdot\sin\tfrac{17\pi}{2} = 6840$.
6. Dùng quy tắc L'Hôpital (bài 02_06) hai lần theo $h$, hoặc khai triển Taylor ở Chương 8.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một bạn tính gần đúng $\sin 31^\circ$ như sau: lấy $f(x) = \sin x$, $a = 30^\circ$, $h = 1^\circ$, nên $\sin 31^\circ \approx \sin 30^\circ + \cos 30^\circ \cdot 1 = 0{,}5 + 0{,}866 = 1{,}366$. Kết quả lớn hơn $1$ — vô lý! Sai lầm nằm ở đâu?
8. *(Tư duy lựa chọn)* Xấp xỉ tuyến tính $\sqrt{4{,}1} \approx 2{,}025$ có sai số cỡ $1{,}5\cdot 10^{-4}$, nhưng nếu dùng cùng tiếp tuyến tại $a = 4$ để tính $\sqrt{9}$ ($h = 5$) thì ra $2 + 0{,}25\cdot 5 = 3{,}25$ (sai số tới $0{,}25$). Khi nào xấp xỉ tuyến tính đáng tin, và khi nào cần dùng đa thức bậc cao hơn?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Sai lầm kinh điển: công thức $(\sin x)' = \cos x$ chỉ đúng khi $x$ đo bằng **radian**, nên $h = 1^\circ$ phải đổi thành $h = \dfrac{\pi}{180} \approx 0{,}01745\text{ rad}$ chứ không phải $h = 1$.
8. Xấp xỉ tuyến tính chỉ đáng tin khi $h$ đủ nhỏ sao cho $\tfrac{1}{2}\lvert f''\rvert h^2$ nhỏ hơn nhiều so với ngưỡng sai số cho phép. Khi $h$ lớn hoặc đường cong uốn mạnh, phải chuyển sang **đa thức Taylor** bậc $2, 3, \dots$ (Chương 8).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu cách kết hợp đạo hàm bậc hai $f''$ vào tối ưu hóa qua **phương pháp Newton**: thay vì đi từng bước nhỏ theo đường thẳng tiếp tuyến (Gradient Descent), phương pháp Newton xấp xỉ hàm bằng một **parabol** (khai triển bậc $2$) và nhảy thẳng tới đáy parabol đó chỉ trong vài bước (xem trước bài 03_05).
{: start="9"}

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm công thức đạo hàm cấp $n$ của $y = \dfrac{1}{x^2 - 1}$.
8. Tìm công thức đạo hàm cấp $n$ ($n \ge 1$) của $y = \sin^2 x$.
9. Dùng công thức Leibniz tìm đạo hàm cấp $n$ của $y = (x^2 + 1)e^{2x}$.
10. Dùng vi phân tính gần đúng $\tan 46^\circ$ (lấy $\pi \approx 3{,}1416$).
11. Chu kỳ con lắc đơn là $T = 2\pi\sqrt{\dfrac{l}{g}}$. Nếu chiều dài $l$ tăng $2\%$ (giữ $g$ cố định), chu kỳ $T$ tăng xấp xỉ bao nhiêu phần trăm?
12. Cho $y = \arcsin x$ ($\lvert x\rvert < 1$). Chứng minh hệ thức $(1 - x^2)y'' - x y' = 0$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Tách $y = \tfrac{1}{2}\left(\tfrac{1}{x-1} - \tfrac{1}{x+1}\right)$, suy ra $y^{(n)} = \dfrac{(-1)^n n!}{2}\left(\dfrac{1}{(x - 1)^{n+1}} - \dfrac{1}{(x + 1)^{n+1}}\right)$.
8. Dùng $\sin^2 x = \tfrac{1 - \cos 2x}{2}$: $y^{(n)} = -2^{n-1}\cos\left(2x + \dfrac{n\pi}{2}\right)$.
9. $y^{(n)} = (x^2+1)2^n e^{2x} + n(2x)2^{n-1}e^{2x} + \tfrac{n(n-1)}{2}\cdot 2\cdot 2^{n-2}e^{2x} = 2^{n-2}(4x^2 + 4nx + n^2 - n + 4)e^{2x}$.
10. Đặt $x_0 = \tfrac{\pi}{4}$, $\Delta x = \tfrac{\pi}{180}$. Vì $(\tan x)'\big|_{x_0} = 2$, $\tan 46^\circ \approx 1 + 2\cdot\tfrac{\pi}{180} \approx 1{,}0349$.
11. Lấy vi phân logarit: $\dfrac{dT}{T} = \dfrac{1}{2}\dfrac{dl}{l} = \dfrac{1}{2}\cdot 2\% = 1\%$.
12. $y' = (1-x^2)^{-1/2}$, $y'' = x(1-x^2)^{-3/2}$, nhân $(1-x^2)$ vào $y''$ được $x(1-x^2)^{-1/2} = xy'$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Đạo hàm cấp cao:** $f'' = (f')'$ đo độ cong; $(\sin x)^{(n)} = \sin(x + \tfrac{n\pi}{2})$; dùng công thức Leibniz cho $(uv)^{(n)}$.
- **Đặc trưng khả vi:** $f$ khả vi tại $a \iff f(a+h) = f(a) + f'(a)h + o(h)$.
- **Vi phân & xấp xỉ tuyến tính:** $dy = f'(x)\,dx$ và $f(a+h) \approx f(a) + f'(a)h$, với sai số cỡ $\tfrac{1}{2}f''h^2$ (nhớ dùng radian cho hàm lượng giác).
- **Lan truyền sai số:** Với $y = Cx^n$, sai số tương đối của $y$ bằng $\lvert n\rvert$ lần sai số tương đối của $x$.
</div>
