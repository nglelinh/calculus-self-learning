---
layout: post
title: "Hàm lồi, lõm và điểm uốn"
chapter: '03'
order: 2
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Định nghĩa hàm lồi bằng dây cung, dấu hiệu f'' ≥ 0, điểm uốn, bất đẳng thức Jensen và hệ quả AM–GM; hàm mất mát lồi và tâm lý ngại rủi ro."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này bạn có thể:

- giải thích được ý nghĩa hình học của hàm lồi, hàm lõm qua dây cung và tiếp tuyến;
- chứng minh $f'' \ge 0$ trên khoảng thì $f$ lồi, và dùng dấu $f''$ tìm khoảng lồi, lõm, điểm uốn;
- phát biểu, chứng minh bất đẳng thức Jensen và suy ra các bất đẳng thức kinh điển như AM–GM;
- giải thích vì sao hàm mất mát lồi bảo đảm tìm được nghiệm tối ưu toàn cục trong học máy và vì sao hàm lõm mô tả tâm lý ngại rủi ro trong kinh tế.

</div>

## 1. Bài toán mở đầu: Tại sao con người lại ngại rủi ro?

Một người đang có $100$ triệu đồng được mời tham gia trò chơi tung đồng xu công bằng:
- Mặt sấp: tài sản giảm xuống còn $50$ triệu đồng.
- Mặt ngửa: tài sản tăng lên $150$ triệu đồng.

Xét về mặt tiền bạc trung bình, kỳ vọng của trò chơi là $\frac{1}{2}(50) + \frac{1}{2}(150) = 100$ triệu đồng — hoàn toàn công bằng. Thế nhưng thực nghiệm cho thấy đa số mọi người **từ chối** chơi.

Kinh tế học giải thích hiện tượng này bằng **hàm độ thỏa dụng** $u(w) = \ln w$ (với $w$ là tài sản, đơn vị triệu đồng):

| Tài sản $w$ (triệu đồng) | $50$ | $100$ | $150$ |
|---|---|---|---|
| Độ thỏa dụng $u(w) = \ln w$ | $3{,}912$ | $4{,}605$ | $5{,}011$ |

Nhìn vào bảng: từ $100$ triệu lên $150$ triệu, độ thỏa dụng chỉ tăng thêm $0{,}406$; nhưng từ $100$ triệu tụt xuống $50$ triệu, độ thỏa dụng mất đi tới $0{,}693$. Khoản mất $50$ triệu gây sụt giảm độ thỏa dụng lớn hơn mức tăng do khoản nhận thêm $50$ triệu mang lại.

Cả $y = w$ và $u(w) = \ln w$ đều là hàm tăng ($u' > 0$). Điều làm nên sự khác biệt nằm ở **độ cong** của đồ thị — thứ được đo bằng đạo hàm cấp hai $f''$.

{% include living-textbook.html src="living_textbook_calc_convexity.mp4" caption="Tính lồi, lõm và điểm uốn: quan sát tiếp tuyến trượt dọc đường cong bậc ba khi f′′(x) đổi dấu từ âm sang dương qua điểm uốn x₀ (Living Math Textbook, thuyết minh tiếng Việt)." %}

## 2. Trực giác hình học: Dây cung, tiếp tuyến và độ cong

![Hàm lồi, dây cung và điểm uốn]({{ site.baseurl }}/img/chapter03/03_02_convexity_jensen.svg)
*Hàm lồi ($f'' > 0$) luôn nằm dưới dây cung nối hai điểm trên đồ thị (bất đẳng thức Jensen) và đổi chiều uốn tại $f'' = 0$.*

Xét hai dạng độ cong của một đồ thị trên khoảng $I$:

1. **Tốc độ thay đổi của độ dốc:** Với $f(x) = x^2$ hay $e^x$, càng đi sang phải, tiếp tuyến càng dốc lên ($f'$ tăng, tức $f'' \ge 0$) — đồ thị uốn lên như một cái bát ngửa. Ngược lại, với $\ln x$ hay $\sqrt{x}$, độ dốc giảm dần ($f'$ giảm, tức $f'' \le 0$) — đồ thị uốn xuống như một mái vòm.
2. **Phép thử dây cung:** Nối hai điểm bất kỳ $(x, f(x))$ và $(y, f(y))$ trên đồ thị bằng một đoạn thẳng (dây cung). Nếu dây cung luôn nằm *phía trên* (hoặc trùng) đồ thị thì hàm là **hàm lồi**; nếu dây cung nằm *phía dưới* thì hàm là **hàm lõm**.
3. **Phép thử tiếp tuyến:** Với hàm lồi khả vi, đồ thị luôn nằm *phía trên* mọi tiếp tuyến của nó; với hàm lõm, đồ thị nằm *phía dưới* mọi tiếp tuyến.
4. **Điểm chuyển tiếp (điểm uốn):** Nơi đường cong đổi từ dạng mái vòm (lõm) sang dạng cái bát (lồi), hoặc ngược lại, giống hình chữ S của đường cong tăng trưởng.

## 3. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm lồi, hàm lõm).** Hàm $f$ được gọi là *lồi* (convex) trên khoảng $I$ nếu với mọi $x, y \in I$ và mọi $t \in [0, 1]$:

$$f\big(tx + (1-t)y\big) \le t f(x) + (1-t)f(y).$$

Về mặt hình học, dây cung nối hai điểm trên đồ thị luôn nằm phía trên đồ thị. Hàm $f$ gọi là *lõm* (concave) nếu $-f$ lồi (tức bất đẳng thức đổi chiều $\ge$).
</div>

*Lưu ý thuật ngữ:* Một số sách phổ thông Việt Nam dùng từ ngược lại (gọi hàm uốn lên là "lõm"). Trong giáo trình này, chúng ta thống nhất dùng chuẩn quốc tế của tối ưu hóa và học máy: $x^2$, $e^x$ là **hàm lồi**; $\ln x$, $\sqrt{x}$ là **hàm lõm**.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Dấu hiệu đạo hàm cấp hai).** Cho $f$ khả vi hai lần trên khoảng $I$. Nếu $f''(x) \ge 0$ với mọi $x \in I$ thì $f$ lồi trên $I$; nếu $f''(x) \le 0$ với mọi $x \in I$ thì $f$ lõm trên $I$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Điểm uốn).** Điểm $c$ mà $f$ liên tục tại đó và đổi từ lồi sang lõm (hoặc từ lõm sang lồi) khi đi qua $c$ được gọi là *điểm uốn* (inflection point). Nếu $f''(c)$ tồn tại tại điểm uốn thì bắt buộc $f''(c) = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Bất đẳng thức Jensen).** Nếu $f$ lồi trên khoảng $I$, $x_1, \dots, x_n \in I$ và các trọng số $\lambda_i \ge 0$ thỏa $\lambda_1 + \dots + \lambda_n = 1$, thì:

$$f\Big(\sum_{i=1}^n \lambda_i x_i\Big) \le \sum_{i=1}^n \lambda_i f(x_i).$$

Nếu $f$ lõm trên $I$, bất đẳng thức đổi chiều ($\ge$).
</div>

## 4. Bản chất toán học và chứng minh ("Tại sao lại thế?")

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Lấy $x < z < y$ trong $I$ và viết $z = tx + (1-t)y$ với $t \in (0, 1)$. Khi đó $z - x = (1-t)(y-x)$ và $y - z = t(y-x)$.

Theo định lý Lagrange, tồn tại $\xi_1 \in (x, z)$ và $\xi_2 \in (z, y)$ sao cho:

$$\frac{f(z) - f(x)}{z - x} = f'(\xi_1), \qquad \frac{f(y) - f(z)}{y - z} = f'(\xi_2).$$

Vì $f'' \ge 0$ trên $I$ nên $f'$ là hàm tăng, kéo theo $f'(\xi_1) \le f'(\xi_2)$. Do đó:

$$\frac{f(z) - f(x)}{(1-t)(y-x)} \le \frac{f(y) - f(z)}{t(y-x)}.$$

Nhân hai vế với $t(1-t)(y-x) > 0$ rồi rút gọn, ta thu được $f(z) \le t f(x) + (1-t)f(y)$. Vậy $f$ lồi.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2 (Jensen).** Chứng minh bằng quy nạp theo $n$. Trường hợp $n = 2$ chính là Định nghĩa 1.

Giả sử bất đẳng thức đúng với $n$ điểm. Xét $n+1$ điểm với $\lambda_{n+1} < 1$ (nếu $\lambda_{n+1} = 1$ thì hiển nhiên đúng). Đặt $s = 1 - \lambda_{n+1} = \lambda_1 + \dots + \lambda_n > 0$ và $y = \sum_{i=1}^n \frac{\lambda_i}{s} x_i \in I$ (vì đây là tổ hợp lồi của các điểm trong khoảng $I$). Khi đó $\sum_{i=1}^{n+1} \lambda_i x_i = sy + \lambda_{n+1} x_{n+1}$. Áp dụng Định nghĩa 1 rồi giả thiết quy nạp:

$$f(sy + \lambda_{n+1}x_{n+1}) \le s f(y) + \lambda_{n+1} f(x_{n+1}) \le s \sum_{i=1}^n \frac{\lambda_i}{s} f(x_i) + \lambda_{n+1} f(x_{n+1}) = \sum_{i=1}^{n+1} \lambda_i f(x_i).$$
</div>

**Điểm cần lưu ý:**
- **Tại sao $f''(c) = 0$ chưa đủ để có điểm uốn?** Điểm uốn đòi hỏi $f''$ phải **đổi dấu** qua $c$ (tức lồi sang lõm hoặc ngược lại). Chẳng hạn $f(x) = x^4$ có $f''(0) = 0$, nhưng $f''(x) = 12x^2 \ge 0$ ở cả hai phía nên $x^4$ lồi trên toàn $\mathbb{R}$ và *không có điểm uốn*.
- **Tính lồi vượt xa đạo hàm:** Định nghĩa qua dây cung không đòi hỏi $f$ phải khả vi. Chẳng hạn $f(x) = \lvert x\rvert$ không có đạo hàm tại $0$, nhưng vẫn là hàm lồi chuẩn mực vì dây cung nối hai điểm bất kỳ luôn nằm trên đồ thị hình chữ V.

## 5. Ví dụ minh họa và thí nghiệm khám phá

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm khoảng lồi, lõm và điểm uốn của $f(x) = x^4 - 4x^3$.

Ta có $f'(x) = 4x^3 - 12x^2$ và $f''(x) = 12x^2 - 24x = 12x(x - 2)$.

| $x$ | $(-\infty, 0)$ | $(0, 2)$ | $(2, \infty)$ |
|---|---|---|---|
| $f''$ | $+$ | $-$ | $+$ |
| $f$ | lồi | lõm | lồi |

Đồ thị có hai điểm uốn là $(0, 0)$ và $(2, -16)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chứng minh AM–GM bằng Jensen).** Hàm $\ln x$ lõm trên $(0, \infty)$ vì $(\ln x)'' = -\dfrac{1}{x^2} < 0$. Áp dụng Jensen với $\lambda_i = \dfrac{1}{n}$ cho $x_1, \dots, x_n > 0$:

$$\ln\!\left(\frac{x_1 + \dots + x_n}{n}\right) \ge \frac{\ln x_1 + \dots + \ln x_n}{n} = \ln\sqrt[n]{x_1 \cdots x_n}.$$

Vì $\ln$ là hàm tăng ngặt, suy ra $\dfrac{x_1 + \dots + x_n}{n} \ge \sqrt[n]{x_1 \cdots x_n}$. Với $x_1 = 2, x_2 = 8$: trung bình cộng $5 \ge$ trung bình nhân $4$.
</div>

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá.** Ta kiểm tra giá trị tại trung điểm $f\!\left(\dfrac{a+b}{2}\right)$ so với trung bình hai đầu $\dfrac{f(a)+f(b)}{2}$ trên một số hàm quen thuộc:

| Hàm $f(x)$ | Đoạn $[a, b]$ | $f\!\left(\dfrac{a+b}{2}\right)$ | $\dfrac{f(a)+f(b)}{2}$ | So sánh & Dấu $f''$ |
|---|---|---|---|---|
| $x^2$ | $[1, 3]$ | $4$ | $5$ | $f\!\left(\frac{a+b}{2}\right) < \frac{f(a)+f(b)}{2}$ ($f'' > 0$) |
| $e^x$ | $[0, 2]$ | $e \approx 2{,}718$ | $\frac{1+e^2}{2} \approx 4{,}195$ | $f\!\left(\frac{a+b}{2}\right) < \frac{f(a)+f(b)}{2}$ ($f'' > 0$) |
| $\ln x$ | $[1, 3]$ | $\ln 2 \approx 0{,}693$ | $\frac{\ln 3}{2} \approx 0{,}549$ | $f\!\left(\frac{a+b}{2}\right) > \frac{f(a)+f(b)}{2}$ ($f'' < 0$) |
| $\sin x$ | $[0, \pi]$ | $\sin(\frac{\pi}{2}) = 1$ | $\frac{0+0}{2} = 0$ | $f\!\left(\frac{a+b}{2}\right) > \frac{f(a)+f(b)}{2}$ ($f'' \le 0$) |

Xét 3 câu hỏi sau:
1. Chênh lệch $\dfrac{f(a)+f(b)}{2} - f\!\left(\dfrac{a+b}{2}\right)$ (gọi là *khoảng cách Jensen*) dương khi nào và âm khi nào?
2. Nếu xét $\sin x$ trên $[0, 2\pi]$ với $a = 0, b = 2\pi$, bất đẳng thức Jensen có còn đúng không? Vì sao?
3. Với bài toán tối ưu $f(x)$ có đạo hàm, nếu $f$ lồi thì mọi điểm có $f'(x^*) = 0$ đều là gì?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Khoảng cách Jensen luôn $\ge 0$ với hàm lồi ($f'' \ge 0$) và $\le 0$ với hàm lõm ($f'' \le 0$).
2. Không còn đúng trên $[0, 2\pi]$, vì $\sin x$ lõm trên $[0, \pi]$ nhưng lồi trên $[\pi, 2\pi]$ — không thuần lồi hay thuần lõm trên toàn đoạn $[0, 2\pi]$.
3. Nếu $f$ lồi khả vi, đồ thị nằm hoàn toàn phía trên tiếp tuyến tại $x^*$ (nằm ngang), nên $f(y) \ge f(x^*)$ với mọi $y$ — tức $x^*$ là **cực tiểu toàn cục**.

</details>
</div>

## Video ngắn

{% include reel.html src="convexity-chord-jensen.mp4" caption="Dây cung nằm trên đồ thị là hàm lồi: dấu của f″, điểm uốn của x³ − 3x² + 2, x⁴ không có điểm uốn, tiếp tuyến dưới đồ thị, Jensen và AM–GM, người ngại rủi ro và hàm mất mát lồi (video không lời, 3 phút 16 giây)." %}

{% include reel.html src="calc-0302-convexity-inflection.mp4" caption="Tính lồi, lõm, dấu đạo hàm cấp hai f″, cái bẫy f″(0) = 0 của x⁴ không phải điểm uốn và quy trình 3 bước xét điểm uốn (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 6. Ứng dụng

Từ định nghĩa dây cung và bất đẳng thức Jensen, tính lồi – lõm trở thành ngôn ngữ chung của kinh tế học hành vi và học máy hiện đại.

### Nhóm A – Kinh tế học: Tâm lý ngại rủi ro

Quay lại trò chơi đầu bài với $u(w) = \ln w$: độ thỏa dụng kỳ vọng của trò chơi là:

$$\frac{1}{2}\ln 50 + \frac{1}{2}\ln 150 = \ln\sqrt{7500} \approx \ln 86{,}6 < \ln 100.$$

Theo bất đẳng thức Jensen cho hàm lõm, điều này đúng với **mọi** hàm độ thỏa dụng lõm và mọi trò chơi rủi ro: kỳ vọng của độ thỏa dụng luôn nhỏ hơn độ thỏa dụng của giá trị kỳ vọng. Người chơi coi trò chơi $50/150$ tương đương với việc chắc chắn cầm trong tay $86{,}6$ triệu, nên sẵn sàng trả tối đa $13{,}4$ triệu phí bảo hiểm để tránh rủi ro.

### Nhóm B – Học máy: Hàm mất mát lồi

Trong hồi quy tuyến tính, hàm mất mát bình phương $L(w) = \sum_{i=1}^n (y_i - w x_i)^2$ có đạo hàm cấp hai $L''(w) = 2\sum_{i=1}^n x_i^2 \ge 0$, nên là **hàm lồi**. Như đã chứng minh ở bài tập 5–6 dưới đây, với hàm lồi khả vi, mọi điểm dừng $L'(w^*) = 0$ đều là **cực tiểu toàn cục**.

Đó là lý do vì sao hồi quy tuyến tính và hồi quy logistic luôn bảo đảm tìm được lời giải tốt nhất bằng thuật toán giảm gradient (gradient descent), trong khi mạng nơ-ron sâu (hàm mất mát không lồi, nhiều cực tiểu địa phương và điểm yên ngựa) không có được sự bảo đảm này.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm khoảng lồi, lõm và điểm uốn của $f(x) = x^3 - 6x^2 + 5$.
2. Hàm $f(x) = e^{-x^2}$ lồi trên khoảng nào?

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $f''(x) = 6x - 12$. Lõm trên $(-\infty, 2)$, lồi trên $(2, \infty)$, điểm uốn $(2, -11)$.
2. $f''(x) = (4x^2 - 2)e^{-x^2} \ge 0$ khi $\lvert x\rvert \ge \tfrac{1}{\sqrt{2}}$. Lồi trên $(-\infty, -\tfrac{1}{\sqrt{2}})$ và $(\tfrac{1}{\sqrt{2}}, \infty)$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Dùng bất đẳng thức Jensen cho $f(x) = x^2$ chứng minh $\left(\dfrac{a+b+c}{3}\right)^2 \le \dfrac{a^2+b^2+c^2}{3}$.
4. Chứng minh hàm sigmoid $\sigma(x) = \dfrac{1}{1+e^{-x}}$ lồi trên $(-\infty, 0)$ và lõm trên $(0, \infty)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $x^2$ lồi ($f'' = 2 > 0$); áp dụng Jensen với $\lambda_i = \tfrac{1}{3}$.
4. $\sigma'' = \sigma(1-\sigma)(1-2\sigma)$. Dấu của $1 - 2\sigma$: dương khi $x < 0$ ($\sigma < \tfrac{1}{2}$), âm khi $x > 0$. Điểm uốn $(0, \tfrac{1}{2})$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh: hàm lồi khả vi nằm phía trên mọi tiếp tuyến của nó, tức $f(y) \ge f(x) + f'(x)(y - x)$ với mọi $x, y$.
6. Suy ra từ bài 5: nếu $f$ lồi khả vi và $f'(x^*) = 0$ thì $x^*$ là cực tiểu toàn cục.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Từ định nghĩa dây cung: $\dfrac{f(x + t(y-x)) - f(x)}{t} \le f(y) - f(x)$ với $t \in (0, 1]$; cho $t \to 0^+$.
6. Đặt $x = x^*$ vào bất đẳng thức ở bài 5: $f(y) \ge f(x^*) + 0 = f(x^*)$ với mọi $y$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi nào ta dùng tiêu chuẩn dây cung ($f(tx + (1-t)y) \le tf(x) + (1-t)f(y)$) thay vì kiểm tra $f'' \ge 0$ để chứng minh một hàm là lồi?
8. *(Tư duy phản biện)* Một bạn khẳng định: *"Hàm $f(x) = x^4$ có $f''(0) = 0$ nên $(0,0)$ là điểm uốn; còn hàm $g(x) = \lvert x\rvert$ không có đạo hàm cấp hai nên không thể là hàm lồi."* Hãy phản biện cả hai ý trong khẳng định trên.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Dùng tiêu chuẩn dây cung khi hàm không khả vi (ví dụ $\lvert x\rvert$, $\max(f_1, f_2)$) hoặc khi $f$ là tổng/hợp thành các hàm lồi mà tính đạo hàm cấp hai rườm rà.
8. Cả hai ý đều sai: (a) $f''(0) = 0$ chỉ là điều kiện cần nếu $f''$ tồn tại; với $x^4$, $f''(x) = 12x^2 \ge 0$ không đổi dấu qua $0$ nên $(0,0)$ không phải điểm uốn. (b) Tính lồi định nghĩa qua dây cung, không cần khả vi; với $g(x) = \lvert x\rvert$, bất đẳng thức tam giác cho $\lvert tx + (1-t)y\rvert \le t\lvert x\rvert + (1-t)\lvert y\rvert$, nên $g$ lồi trên $\mathbb{R}$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Hàm được gọi là **lồi ngặt** (strictly convex) nếu $f''(x) > 0$ trên khoảng $I$ (hoặc dấu $<$ trong Định nghĩa 1 với $x \ne y, t \in (0,1)$). Chứng minh rằng nếu $f$ lồi ngặt thì phương trình $f'(x) = 0$ có *tối đa một* nghiệm, tức điểm cực tiểu toàn cục (nếu có) là **duy nhất**. Áp dụng ý tưởng này để giải thích vai trò của số hạng hiệu chuẩn Ridge ($\lambda w^2$) trong học máy.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Nếu có hai cực tiểu $x_1 \ne x_2$ cùng giá trị $m$, thì tại trung điểm $x_0 = \frac{x_1+x_2}{2}$, tính lồi ngặt cho $f(x_0) < \frac{f(x_1)+f(x_2)}{2} = m$, mâu thuẫn với $m$ là giá trị nhỏ nhất. Trong hồi quy Ridge, cộng thêm $\lambda w^2$ ($\lambda > 0$) khiến $L''(w)$ tăng thêm $2\lambda > 0$, biến hàm mất mát thành lồi ngặt và bảo đảm nghiệm tối ưu duy nhất.
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

10. Tìm khoảng lồi, lõm và điểm uốn của hàm số $f(x) = \ln(x^2 + 1)$.
11. Tìm khoảng lồi, lõm và điểm uốn của hàm số $f(x) = x e^{-x}$.
12. Tìm $a, b$ để đồ thị hàm số $y = x^3 + ax^2 + bx$ có điểm uốn tại $(1, -2)$.
13. Dùng bất đẳng thức Jensen chứng minh $\sqrt{ab} \le \dfrac{a + b}{2}$ với $a, b > 0$.
14. Chứng minh với mọi $x, y \in \left(0, \dfrac{\pi}{2}\right)$, $\dfrac{\sin x + \sin y}{2} \le \sin\!\left(\dfrac{x + y}{2}\right)$.
15. Cho $f(x) = x^4 - 4x^3 + 6x^2$. Giải thích vì sao $f''(x) = 0$ có nghiệm nhưng đồ thị $f$ không có điểm uốn.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

10. $f''(x) = \dfrac{2(1 - x^2)}{(x^2 + 1)^2}$: lồi trên $(-1, 1)$, lõm trên $(-\infty, -1)$ và $(1, +\infty)$; điểm uốn $(-1, \ln 2)$ và $(1, \ln 2)$.
11. $f''(x) = (x - 2)e^{-x}$: lõm trên $(-\infty, 2)$, lồi trên $(2, +\infty)$, điểm uốn $(2, 2e^{-2})$.
12. $y''(1) = 6 + 2a = 0 \implies a = -3$. Điểm $(1, -2)$ thuộc đồ thị: $1 - 3 + b = -2 \implies b = 0$.
13. Hàm $f(x) = -\ln x$ lồi trên $(0, +\infty)$ vì $f''(x) = \tfrac{1}{x^2} > 0$. Áp dụng Jensen với $\lambda_1 = \lambda_2 = \tfrac{1}{2}$: $-\ln\tfrac{a+b}{2} \le -\tfrac{\ln a + \ln b}{2} = -\ln\sqrt{ab}$.
14. Trên $(0, \tfrac{\pi}{2})$, $(\sin x)'' = -\sin x < 0$ nên $\sin x$ là hàm lõm; áp dụng bất đẳng thức Jensen cho hàm lõm.
15. $f''(x) = 12(x - 1)^2 \ge 0$ với mọi $x \in \mathbb{R}$. Tại $x = 1$ đạo hàm cấp hai bằng $0$ nhưng không đổi dấu, nên không phải điểm uốn.
{: start="10"}

</details>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hàm lồi & lõm:** Dây cung nằm trên đồ thị (và tiếp tuyến nằm dưới) là hàm lồi; khi $f$ khả vi hai lần, $f'' \ge 0$ thì lồi, $f'' \le 0$ thì lõm.
- **Điểm uốn:** Nơi đồ thị đổi từ lồi sang lõm (hoặc ngược lại); tại đó $f'' = 0$ nếu tồn tại, nhưng $f'' = 0$ chưa đủ (phải đổi dấu).
- **Bất đẳng thức Jensen:** $f\bigl(\sum \lambda_i x_i\bigr) \le \sum \lambda_i f(x_i)$ với $f$ lồi (đổi chiều với $f$ lõm); cho ngay AM–GM từ tính lõm của $\ln x$ và giải thích tâm lý ngại rủi ro.
- **Sức mạnh tối ưu:** Với hàm lồi khả vi, mọi điểm dừng $f'(x^*) = 0$ đều là cực tiểu toàn cục — nền tảng cho hồi quy tuyến tính và học máy.
</div>
