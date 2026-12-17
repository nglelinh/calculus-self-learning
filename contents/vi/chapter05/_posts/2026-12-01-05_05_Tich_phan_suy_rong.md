---
layout: post
title: "Tích phân suy rộng"
chapter: '05'
order: 5
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Tích phân trên khoảng vô hạn và tích phân của hàm không bị chặn: định nghĩa qua giới hạn, tích phân p, tiêu chuẩn so sánh và hội tụ tuyệt đối."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được trực giác vì sao một miền kéo dài vô tận vẫn có thể có diện tích hữu hạn;
- định nghĩa tích phân suy rộng loại 1 (cận vô hạn) và loại 2 (hàm không bị chặn) qua giới hạn;
- biết chính xác khi nào $\int_1^\infty x^{-p}\,dx$ và $\int_0^1 x^{-p}\,dx$ hội tụ;
- xét hội tụ bằng tiêu chuẩn so sánh, so sánh giới hạn và hội tụ tuyệt đối, đồng thời phân biệt với giá trị chính Cauchy;
- tính vận tốc thoát, giá trị hiện tại của dòng tiền vĩnh viễn và biến đổi Laplace của các hàm đơn giản.

</div>

## 1. Bài toán mở đầu: Phóng vệ tinh và cái bẫy $\int_{-1}^1 x^{-2}\,dx$

Trong nhiều bài toán thực tế, khoảng tích phân hoặc giá trị hàm số không còn nằm gọn trong một hình chữ nhật hữu hạn:
1. **Hàng không vũ trụ:** Để đưa một vệ tinh khối lượng $m$ từ mặt đất (bán kính $R$) thoát hẳn khỏi lực hút Trái Đất ra vô cùng, ta cần thực hiện công $W = \displaystyle\int_R^\infty \frac{GMm}{r^2}\,dr$. Cận trên là $+\infty$!
2. **Nghịch lý cũ từ bài 04_03:** Nếu áp dụng mù quáng công thức Newton–Leibniz cho $\displaystyle\int_{-1}^1 \frac{dx}{x^2}$, ta ra $\left[-\dfrac{1}{x}\right]_{-1}^1 = -1 - 1 = -2 < 0$, dù hàm $\dfrac{1}{x^2} > 0$ tại mọi điểm!

**Câu hỏi:** Tích phân Riemann (Chương 4) chỉ định nghĩa cho hàm *bị chặn* trên đoạn *hữu hạn*. Khi cận chạy ra $\pm\infty$ hoặc hàm vọt lên $\infty$ tại một điểm, làm sao ta định nghĩa chặt chẽ tích phân và biết được khi nào diện tích đó là một con số hữu hạn?

## 2. Trực giác hình học: Chiếc đuôi mảnh và ống khói hẹp

![Tích phân suy rộng 1/x^2 hội tụ và 1/x phân kỳ]({{ site.baseurl }}/img/chapter05/05_05_improper_integral.svg)
*Trên $[1, \infty)$, diện tích dưới $1/x^2$ (xanh) hội tụ về $1$, trong khi $1/x$ (đỏ) suy giảm quá chậm nên phân kỳ ra $\infty$.*

Hãy hình dung hai cách một miền hình học có thể "vươn tới vô cùng" nhưng vẫn chứa diện tích hữu hạn:

1. **Chiếc đuôi kéo dài vô tận (Loại 1, miền $[1, \infty)$):** Diện tích dưới đường cong $y = \dfrac{1}{x^p}$ từ $1$ đến $\infty$ kéo dài mãi sang phải. Nếu đường cong ép sát trục hoành **đủ nhanh** ($p > 1$, ví dụ $1/x^2$), phần diện tích tăng thêm ở phía xa co nhỏ lại nhanh đến mức tổng cộng lại vẫn hữu hạn. Ngược lại, nếu ép quá chậm ($p \le 1$, như $1/x$), diện tích cứ tích tụ mãi và vượt mọi giới hạn.
2. **Ống khói cao vô tận (Loại 2, miền $(0, 1]$):** Gần $x = 0$, đồ thị $y = \dfrac{1}{x^p}$ vọt thẳng đứng lên $\infty$. Nếu bề ngang của ống khói thu hẹp về trục tung đủ nhanh khi đi lên cao ($p < 1$, ví dụ $1/\sqrt{x}$), diện tích vẫn hữu hạn! Ngược lại, nếu ống khói quá "béo" ($p \ge 1$, như $1/x$ hay $1/x^2$), diện tích bằng $+\infty$ — đó là lý do $\int_{-1}^1 \frac{dx}{x^2}$ ở bài 04_03 hoàn toàn không thể bằng $-2$.

Điều thú vị là đường cong ranh giới $y = \dfrac{1}{x}$ ($p=1$) có phép đối xứng qua đường $y = x$: nó phân kỳ ở **cả hai đầu**!

## 3. Khám phá quy luật qua bảng số liệu

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá.** Để thấy tốc độ hội tụ hoặc phân kỳ của $\displaystyle\int_1^b \frac{dx}{x^p}$ khi $b$ tăng thật lớn, hãy quan sát bảng giá trị sau:

| Cận trên $b$ | $p = 0.5$ ($\int_1^b x^{-0.5}\,dx = 2\sqrt{b}-2$) | $p = 1$ ($\int_1^b x^{-1}\,dx = \ln b$) | $p = 2$ ($\int_1^b x^{-2}\,dx = 1 - 1/b$) |
|---|---|---|---|
| $10$ | $4.3246$ | $2.3026$ | $0.9000$ |
| $10^3$ | $61.2456$ | $6.9078$ | $0.9990$ |
| $10^6$ | $1998.0000$ | $13.8155$ | $0.999999$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Ở cột $p = 1$, tại sao khi $b = 10^6$ mà tích phân mới chỉ bằng $13.8155$ (tăng cực chậm), nhưng ta vẫn kết luận nó phân kỳ ra $+\infty$?
2. So sánh với bài toán trên đoạn $(0, 1]$: tại sao điều kiện hội tụ của $\int_0^1 x^{-p}\,dx$ lại đảo chiều thành $p < 1$ (thay vì $p > 1$)?
3. Nếu không tính được nguyên hàm của $\int_1^\infty e^{-x^2}\,dx$, làm sao dựa vào một hàm đơn giản hơn (như $e^{-x}$) để biết chắc chắn nó hội tụ?

<details markdown="1">
<summary>Gợi ý phân tích khám phá</summary>

1. Vì $\lim_{b\to\infty} \ln b = +\infty$: dù chậm đến đâu (để $\ln b = 100$ cần $b \approx 2.7 \times 10^{43}$!), hàm $\ln b$ vẫn không bị chặn trên, nên không có giới hạn hữu hạn.
2. Trên $(0, 1]$, ta đặt $u = 1/x \in [1, \infty)$, biến $x \to 0^+$ thành $u \to \infty$: $\int_0^1 x^{-p}\,dx = \int_1^\infty u^{p-2}\,du$. Điều kiện hội tụ ở vô cùng là $2 - p > 1 \iff p < 1$!
3. Vì với mọi $x \ge 1$, $0 < e^{-x^2} \le e^{-x}$, nên diện tích dưới $e^{-x^2}$ bị kẹp dưới diện tích hữu hạn của $e^{-x}$ ($\int_1^\infty e^{-x}\,dx = e^{-1}$). Do đó nó buộc phải hội tụ!

</details>
</div>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích phân suy rộng).**

**Loại 1 (Cận vô hạn).** Nếu $f$ khả tích trên $[a,b]$ với mọi $b>a$:

$$\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^b f(x)\,dx .$$

Tương tự cho $\int_{-\infty}^b f(x)\,dx$. Với $\int_{-\infty}^\infty f(x)\,dx$, chọn một điểm $c\in\mathbb{R}$ bất kỳ và yêu cầu **cả hai** tích phân $\int_{-\infty}^c f$ và $\int_c^\infty f$ cùng hội tụ; khi đó $\int_{-\infty}^\infty f = \int_{-\infty}^c f + \int_c^\infty f$.

**Loại 2 (Hàm không bị chặn).** Nếu $f$ khả tích trên $[a,c]$ với mọi $c<b$ nhưng không bị chặn gần $b$:

$$\int_a^b f(x)\,dx=\lim_{c\to b^-}\int_a^c f(x)\,dx .$$

Tương tự khi $f$ không bị chặn gần $a$, hoặc gần một điểm $d \in (a, b)$ bên trong (khi đó phải tách $\int_a^b = \int_a^d + \int_d^b$ và đòi hỏi cả hai nửa cùng hội tụ).

Nếu các giới hạn trên tồn tại và hữu hạn, ta nói tích phân **hội tụ**; ngược lại, tích phân **phân kỳ**.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tích phân $p$).**

- $\displaystyle\int_1^\infty\frac{dx}{x^p}$ hội tụ khi và chỉ khi $p>1$, và khi đó bằng $\dfrac{1}{p-1}$.
- $\displaystyle\int_0^1\frac{dx}{x^p}$ hội tụ khi và chỉ khi $p<1$, và khi đó bằng $\dfrac{1}{1-p}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tiêu chuẩn so sánh).** Giả sử $0\le f(x)\le g(x)$ với $x\ge a$, và $f,g$ khả tích trên mọi $[a,b]$.

- Nếu $\int_a^\infty g$ hội tụ thì $\int_a^\infty f$ hội tụ.
- Nếu $\int_a^\infty f$ phân kỳ thì $\int_a^\infty g$ phân kỳ.

**Định lý 3 (So sánh giới hạn).** Nếu $f,g>0$ và $\displaystyle\lim_{x\to\infty}\frac{f(x)}{g(x)}=L\in(0,\infty)$ thì $\int_a^\infty f$ và $\int_a^\infty g$ cùng hội tụ hoặc cùng phân kỳ.

**Định lý 4 (Hội tụ tuyệt đối).** Nếu $\int_a^\infty\lvert f(x)\rvert\,dx$ hội tụ thì $\int_a^\infty f(x)\,dx$ hội tụ.
</div>

*(Các định lý 2, 3, 4 cũng có phát biểu tương tự hoàn toàn cho tích phân suy rộng loại 2 tại điểm kỳ dị.)*

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Với $p\ne 1$: $\int_1^b x^{-p}\,dx=\dfrac{b^{1-p}-1}{1-p}$. Khi $b\to\infty$, $b^{1-p}\to 0$ nếu $p>1$ (cho giới hạn $\frac{1}{p-1}$) và $b^{1-p}\to\infty$ nếu $p<1$. Với $p=1$: $\int_1^b\frac{dx}{x}=\ln b\to\infty$.

Phần thứ hai tương tự với $\int_c^1 x^{-p}\,dx=\dfrac{1-c^{1-p}}{1-p}$ khi $c\to 0^+$: $c^{1-p}\to 0$ khi và chỉ khi $1-p > 0 \iff p<1$ (cho giới hạn $\frac{1}{1-p}$); với $p=1$ được $-\ln c\to\infty$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2.** Đặt $F(b)=\int_a^b f(x)\,dx$. Vì $f\ge 0$, $F(b)$ là hàm đơn điệu tăng theo $b$, đồng thời $F(b)\le\int_a^b g(x)\,dx\le\int_a^\infty g(x)\,dx < \infty$. Một hàm tăng và bị chặn trên luôn có giới hạn hữu hạn khi $b\to\infty$ (tính đầy đủ của $\mathbb{R}$, bài 00_01). Phần thứ hai là mệnh đề phản đảo của phần thứ nhất.
</div>

**Bản chất các định lý so sánh:**
- **Định lý 3** suy ra trực tiếp từ Định lý 2: khi $x$ đủ lớn, $\tfrac{L}{2}g(x)\le f(x)\le 2Lg(x)$, nghĩa là $f$ và $g$ có "cùng bậc tốc độ" khi $x \to \infty$.
- **Định lý 4** giải thích vì sao hàm đổi dấu (như $\frac{\sin x}{x^2}$) vẫn kiểm soát được: viết $0\le f(x)+\lvert f(x)\rvert\le 2\lvert f(x)\rvert$, áp dụng Định lý 2 suy ra $\int (f+\lvert f\rvert)$ hội tụ, rồi trừ đi $\int\lvert f\rvert$.

Quy tắc ghi nhớ thực hành: ở vô cùng, hàm phải giảm **nhanh hơn** $1/x$; gần $0$, hàm phải tăng **chậm hơn** $1/x$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính trực tiếp theo định nghĩa).**

- $\int_0^\infty e^{-x}\,dx=\lim_{b\to\infty}\bigl(1-e^{-b}\bigr)=1$.
- $\int_{-\infty}^\infty\dfrac{dx}{1+x^2}=\lim_{b\to\infty}\arctan b-\lim_{a\to-\infty}\arctan a=\dfrac{\pi}{2}+\dfrac{\pi}{2}=\pi$.
- $\int_0^1\ln x\,dx=\lim_{c\to 0^+}\Big[x\ln x-x\Big]_c^1=-1-\lim_{c\to 0^+}(c\ln c-c)=-1$ (vì $c\ln c\to 0$, bài 02_06).
- $\int_{-1}^1\dfrac{dx}{x^2}$: tách tại $0$; $\int_0^1\dfrac{dx}{x^2}=\lim_{c\to 0^+}\left(\dfrac{1}{c}-1\right)=\infty$. Phân kỳ!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng các tiêu chuẩn so sánh).**

- $\int_1^\infty e^{-x^2}\,dx$ **hội tụ**: với $x\ge 1$, $e^{-x^2}\le e^{-x}$ và $\int_1^\infty e^{-x}\,dx$ hội tụ.
- $\int_1^\infty\dfrac{1+\sin^2 x}{x}\,dx$ **phân kỳ**: vì $1+\sin^2 x \ge 1$ nên hàm $\ge\dfrac{1}{x}$.
- $\int_1^\infty\dfrac{dx}{\sqrt{x^3+1}}$ **hội tụ**: so sánh giới hạn với $x^{-3/2}$ ($p=\tfrac{3}{2}>1$), tỉ số $\frac{x^{3/2}}{\sqrt{x^3+1}} \to 1 \in (0, \infty)$.
- $\int_1^\infty\dfrac{\sin x}{x^2}\,dx$ **hội tụ tuyệt đối**: $\left\lvert\dfrac{\sin x}{x^2}\right\rvert\le\dfrac{1}{x^2}$, mà $\int_1^\infty \frac{dx}{x^2}$ hội tụ.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai đầu vô hạn phải xét riêng.** Với mọi $b > 0$, $\int_{-b}^b x\,dx=0$, nhưng $\int_0^\infty x\,dx=\infty$, nên $\int_{-\infty}^\infty x\,dx$ **phân kỳ**. Giới hạn đối xứng $\lim_{b\to\infty}\int_{-b}^b f(x)\,dx$ được gọi là **giá trị chính Cauchy**; nó hữu ích trong một số ngành vật lý/giải tích phức, nhưng không phải định nghĩa chuẩn của tích phân suy rộng.
</div>

{% include interactive-frame.html path="interactives/chapter05/improper-integral.html" title="Tích phân suy rộng của 1/xᵖ" description="Kéo cận ra xa và kéo p qua ngưỡng 1." height="680px" %}

## Video ngắn

{% include reel.html src="gabriel-horn.mp4" caption="Sừng Gabriel: thể tích hữu hạn bằng π nhưng diện tích mặt vô hạn, cùng lời giải nghịch lý lớp sơn; vì sao thể tích bằng π (lát đĩa π/x²), ranh giới p = 1 của họ 1/x^p, sừng béo hơn y = 1/√x có thể tích vô hạn, ln X lớn cực chậm (diện tích 100 cần X ≈ 8 triệu), và chuỗi điều hòa, họ hàng của ∫ dx/x (video không lời, khoảng 3 phút 12 giây)." %}

{% include reel.html src="calc-0505-improper-p-test-limit.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): Mẹo cắt cụt lấy giới hạn cho tích phân suy rộng loại 1 và loại 2, so sánh 1/x² vs 1/√x vs 1/x, và bảng đối xứng ranh giới vàng p = 1 trên [1, ∞) và (0, 1] (khoảng 3 phút 4 giây)." %}

## 6. Ứng dụng

Tích phân suy rộng là ngôn ngữ tự nhiên để mô tả các quá trình kéo dài vô hạn trong không gian, thời gian hoặc miền giá trị ngẫu nhiên.

### Nhóm A – Vật lý và Kỹ thuật

- **Vật lý (Vận tốc thoát):** Công để đưa vật khối lượng $m$ từ mặt đất (bán kính $R$) ra vô cùng là:
  $$W=\int_R^\infty\frac{GMm}{r^2}\,dr=\frac{GMm}{R} .$$
  Cho động năng tối thiểu $\tfrac{1}{2}mv^2=W$ và dùng gia tốc trọng trường $g=GM/R^2$:
  $$v=\sqrt{2gR}=\sqrt{2\cdot 9.8\cdot 6.37\cdot 10^6}\approx 11.2\text{ km/s}.$$
- **Kỹ thuật (Biến đổi Laplace):** Biến đổi Laplace $\mathcal{L}\lbrace f\rbrace(s)=\int_0^\infty e^{-st}f(t)\,dt$ là một tích phân suy rộng loại 1. Chẳng hạn $\mathcal{L}\lbrace e^{at}\rbrace(s)=\int_0^\infty e^{-(s-a)t}\,dt=\dfrac{1}{s-a}$, hội tụ khi $s>a$. Khóa Phương trình vi phân dùng phép biến đổi này để giải phương trình tuyến tính.

### Nhóm B – Kinh tế, Xác suất và Học máy

- **Kinh tế (Dòng tiền vĩnh viễn):** Một trái phiếu vĩnh viễn trả $R=100$ triệu đồng/năm mãi mãi, lãi suất liên tục $r=8\%$:
  $$PV=\int_0^\infty Re^{-rt}\,dt=\dfrac{R}{r}=1250\text{ triệu đồng}.$$
  So với $688.3$ triệu đồng cho $10$ năm ở bài 05_01, toàn bộ phần thu nhập từ năm thứ $11$ đến vô cùng chỉ đóng góp thêm $561.7$ triệu đồng giá trị hiện tại.
- **Học máy và Xác suất (Phân phối đuôi nặng):** Mọi hàm mật độ xác suất $p(x)$ phải thỏa $\int_{-\infty}^\infty p(x)\,dx=1$. Phân phối Cauchy $p(x)=\dfrac{1}{\pi(1+x^2)}$ thỏa điều kiện này (Ví dụ 1), nhưng $\int_{-\infty}^\infty\lvert x\rvert p(x)\,dx$ lại **phân kỳ** (so sánh giới hạn với $1/x$): phân phối Cauchy **không có kỳ vọng**, nên trung bình mẫu của nó không hội tụ dù lấy bao nhiêu dữ liệu đi nữa!

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int_1^\infty\dfrac{dx}{x^3}$ và $\int_0^1\dfrac{dx}{\sqrt{x}}$.
2. Tính $\int_0^\infty xe^{-x^2}\,dx$. Xét hội tụ của $\int_2^\infty\dfrac{dx}{x\ln x}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\tfrac{1}{2}$; $2$.
2. $\Big[-\tfrac{1}{2}e^{-x^2}\Big]_0^\infty=\tfrac{1}{2}$. Với tích phân sau: $\int_2^b\dfrac{dx}{x\ln x}=\ln\ln b-\ln\ln 2\to\infty$, nên phân kỳ.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Xét hội tụ: $\int_1^\infty\dfrac{dx}{x^2+\sqrt{x}}$ và $\int_1^\infty\dfrac{2+\cos x}{\sqrt{x}}\,dx$.
4. Tính $\displaystyle\int_0^\infty\frac{dx}{\sqrt{x}\,(1+x)}$ (tích phân suy rộng ở cả hai đầu).
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. (a) Hội tụ, vì $0 < \dfrac{1}{x^2+\sqrt{x}} \le \dfrac{1}{x^2}$. (b) Phân kỳ, vì $\dfrac{2+\cos x}{\sqrt{x}} \ge \dfrac{1}{\sqrt{x}}$ ($p=\tfrac{1}{2} \le 1$).
4. Đặt $u=\sqrt{x}$, $dx=2u\,du$: $\int_0^\infty\dfrac{2\,du}{1+u^2}=\pi$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Với giá trị nào của $p$ thì $\int_2^\infty\dfrac{dx}{x(\ln x)^p}$ hội tụ?
6. Chứng minh $\mathcal{L}\lbrace t\rbrace(s)=\int_0^\infty te^{-st}\,dt=\dfrac{1}{s^2}$ với $s>0$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đặt $u=\ln x$ đưa về $\int_{\ln 2}^\infty\dfrac{du}{u^p}$: hội tụ khi và chỉ khi $p>1$.
6. Từng phần với $u=t$, $dv=e^{-st}\,dt$ (như phần kỳ vọng phân phối mũ ở bài 05_02), dùng $\lim_{b\to\infty} b e^{-sb}=0$ khi $s>0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi nào nên dùng **Tiêu chuẩn so sánh trực tiếp** (Định lý 2) và khi nào nên dùng **Tiêu chuẩn so sánh giới hạn** (Định lý 3)? Hãy minh họa trên $\displaystyle\int_1^\infty \frac{dx}{x^2 - \frac{1}{2}}$ (để ý dấu trừ ở mẫu!).
8. *(Tư duy phản biện)* Một bạn phát biểu: *"Nếu $\displaystyle\int_a^\infty f(x)\,dx$ hội tụ, thì bắt buộc $\displaystyle\lim_{x\to\infty} f(x) = 0$."* Phát biểu này đúng hay sai? (Gợi ý: hãy nghĩ tới một hàm liên tục có các "gai nhọn" ngày càng cao nhưng ngày càng hẹp!)
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Dấu trừ ở mẫu làm $\frac{1}{x^2 - 1/2} > \frac{1}{x^2}$, nên không kẹp $\le \frac{1}{x^2}$ một cách thô sơ được (dùng Định lý 2 trực tiếp hơi bất tiện, phải chặn $\le \frac{2}{x^2}$ với $x \ge 1$). Dùng **Định lý 3 (so sánh giới hạn)** với $g(x) = \frac{1}{x^2}$ cho $\lim_{x\to\infty}\frac{x^2}{x^2 - 1/2} = 1$, kết luận hội tụ ngay lập tức!
8. **Sai!** Nếu $f \ge 0$ có các xung tam giác tại mỗi số nguyên $n \ge 1$ với chiều cao $1$ (hoặc thậm chí chiều cao $n$) và đáy rộng $\frac{1}{n^3}$, tổng diện tích các tam giác là $\sum \frac{1}{2n^2} < \infty$ nên $\int_1^\infty f(x)\,dx$ hội tụ, nhưng $\lim_{x\to\infty} f(x)$ **không tồn tại** (không bằng $0$)! (Điều này khác với chuỗi số $\sum a_n$ hội tụ $\implies a_n \to 0$.)
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Sừng Gabriel và nghịch lý lớp sơn)* Quay đường cong $y = \dfrac{1}{x}$ ($x \ge 1$) quanh trục $Ox$ tạo thành chiếc kèn dài vô hạn (Sừng Gabriel). Chứng minh thể tích của chiếc kèn hữu hạn ($V = \pi \int_1^\infty \frac{dx}{x^2} = \pi$), nhưng diện tích bề mặt lại vô hạn ($S = 2\pi \int_1^\infty \frac{\sqrt{1+x^{-4}}}{x}\,dx > 2\pi \int_1^\infty \frac{dx}{x} = \infty$). Tại sao ta có thể đổ đầy $\pi$ lít sơn vào trong kèn, nhưng không thể sơn hết mặt ngoài của nó?
10. *(Liên kết sang Chương 7 – Chuỗi số)* Tích phân $\int_1^\infty \frac{dx}{x^p}$ hội tụ khi $p > 1$ là hình ảnh liên tục của **chuỗi $p$** $\sum_{n=1}^\infty \frac{1}{n^p}$ (Tiêu chuẩn tích phân Cauchy, bài 07_03). Theo bạn, $\sum_{n=2}^\infty \frac{1}{n\ln n}$ hội tụ hay phân kỳ?
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Nghịch lý biến mất khi xét độ dày lớp sơn $d$: để sơn bề mặt cần lượng sơn thể tích $d \cdot S$, nhưng bên trong kèn khi bán kính $y = 1/x < d$ thì lớp sơn dày $d$ không còn nằm vừa với độ dày cố định nữa (đổ đầy bên trong thực chất phủ mặt trong bằng một lớp sơn *mỏng dần về $0$* theo $1/x$!).
10. Phân kỳ, vì tương ứng với $\int_2^\infty \frac{dx}{x\ln x} = \infty$ (đã tính ở Bài 2 Tầng 1).
{: start="9"}

</details>

### Bài tập bổ sung (phong cách Demidovich)

7. Tính $\displaystyle\int_0^\infty \frac{dx}{(1+x^2)^2}$ và $\displaystyle\int_0^1 \ln x\,dx$.
8. Xét sự hội tụ của $\displaystyle\int_0^\infty \frac{\sin^2 x}{x^2}\,dx$.
9. Tìm tất cả các giá trị $\alpha\in\mathbb{R}$ để tích phân $\displaystyle\int_0^1 \frac{dx}{x^\alpha (1-x)^{1-\alpha}}$ hội tụ.
10. Chứng minh $\displaystyle\int_1^\infty \frac{\sin x}{x}\,dx$ hội tụ (bán hội tụ), nhưng không hội tụ tuyệt đối.
11. Tính giá trị chính Cauchy của $\displaystyle\int_{-1}^2 \frac{dx}{x}$ và giải thích vì sao tích phân suy rộng thông thường phân kỳ.
12. Tính $\displaystyle\int_0^\infty e^{-ax}\cos(bx)\,dx$ với $a>0$, $b\in\mathbb{R}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) $\left[\dfrac{x}{2(1+x^2)}+\dfrac{1}{2}\arctan x\right]_0^\infty = \dfrac{\pi}{4}$. (b) $\lim_{\varepsilon\to 0^+}[x\ln x - x]_\varepsilon^1 = -1$.
8. Tại $x=0$, $\lim_{x\to 0}\dfrac{\sin^2 x}{x^2}=1$ (khả triển liên tục). Trên $[1,\infty)$, $0\le\dfrac{\sin^2 x}{x^2}\le\dfrac{1}{x^2}$ nên hội tụ.
9. Tại $x=0^+$ cần $\alpha<1$; tại $x=1^-$ cần $1-\alpha<1 \iff \alpha>0$. Vậy hội tụ khi và chỉ khi $0<\alpha<1$.
10. Tích phân từng phần: $\int_1^B\dfrac{\sin x}{x}\,dx = \left[-\dfrac{\cos x}{x}\right]_1^B - \int_1^B\dfrac{\cos x}{x^2}\,dx$, hội tụ khi $B\to\infty$. Tuy nhiên $\int_{k\pi}^{(k+1)\pi}\dfrac{\lvert\sin x\rvert}{x}\,dx \ge \dfrac{2}{(k+1)\pi}$, nên không hội tụ tuyệt đối.
11. Tích phân thông thường phân kỳ vì $\int_0^2\dfrac{dx}{x}=\infty$. Giá trị chính Cauchy: $\lim_{\varepsilon\to 0^+}\left(\int_{-1}^{-\varepsilon}\dfrac{dx}{x}+\int_{\varepsilon}^2\dfrac{dx}{x}\right)=\ln 2$.
12. Tích phân từng phần hai lần cho nguyên hàm $\dfrac{e^{-ax}(b\sin bx - a\cos bx)}{a^2+b^2}$; với $a>0$, giá trị là $\dfrac{a}{a^2+b^2}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định nghĩa:** Tích phân suy rộng là giới hạn của tích phân xác định khi cận dần ra $\pm\infty$ (Loại 1) hoặc dần tới điểm hàm không bị chặn (Loại 2). Nếu có nhiều điểm kỳ dị hoặc cả hai đầu vô hạn, phải tách ra và xét hội tụ từng phần riêng biệt.
- **Mốc chuẩn tích phân $p$:** $\int_1^\infty x^{-p}\,dx$ hội tụ $\iff p>1$; $\int_0^1 x^{-p}\,dx$ hội tụ $\iff p<1$. Hàm $1/x$ phân kỳ ở cả hai đầu.
- **Công cụ xét hội tụ:** So sánh trực tiếp, so sánh giới hạn (khi biết bậc của hàm ở vô cùng/điểm kỳ dị), và hội tụ tuyệt đối ($\int\lvert f\rvert$ hội tụ $\implies \int f$ hội tụ).
- **Ứng dụng:** Vận tốc thoát trong vật lý, dòng tiền vĩnh viễn trong tài chính, biến đổi Laplace và phân phối xác suất đuôi nặng.
</div>
