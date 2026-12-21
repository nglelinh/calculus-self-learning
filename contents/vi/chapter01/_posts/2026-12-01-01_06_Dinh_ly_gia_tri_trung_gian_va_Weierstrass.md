---
layout: post
title: "Định lý giá trị trung gian và định lý Weierstrass"
chapter: '01'
order: 6
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Hàm liên tục trên đoạn nhận mọi giá trị trung gian và đạt max, min; phương pháp chia đôi để tìm nghiệm; giới thiệu liên tục đều."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích được *vì sao* tính liên tục trên đoạn đóng $[a, b]$ bảo đảm sự tồn tại nghiệm và cực trị trước khi tìm nghiệm bằng số;
- phát biểu và chứng minh định lý giá trị trung gian bằng cận trên đúng ($\sup$);
- dùng hệ quả Bolzano chứng minh phương trình có nghiệm và khoanh vùng nghiệm bằng phương pháp chia đôi;
- phát biểu định lý Weierstrass và chỉ ra phản ví dụ khi thiếu một trong các giả thiết đoạn đóng, bị chặn, liên tục;
- phân biệt liên tục và liên tục đều qua ví dụ $x^2$ trên $[0,1]$ và $\tfrac{1}{x}$ trên $(0,1]$.

</div>

## 1. Bài toán mở đầu: Chắc chắn có nghiệm trước khi đi tìm

Phương trình $x^3+x-1=0$ không có công thức nghiệm sơ cấp dễ nhớ. Nhưng ta dễ dàng tính được $f(0)=-1<0$ và $f(1)=1>0$. Một câu hỏi thực tế nảy sinh trong cả toán học lẫn lập trình số: nếu ta viết một thuật toán tìm nghiệm trên đoạn $[0, 1]$, làm sao biết chắc phương trình **có ít nhất một nghiệm** để thuật toán không chạy vô ích?

Tương tự, trong kinh tế, một doanh nghiệp có hàm lợi nhuận liên tục $\Pi(q)$ trên dải công suất $q \in [0, q_{\max}]$. Làm sao bảo đảm chắc chắn tồn tại một mức sản lượng $q^*$ cho lợi nhuận **lớn nhất tuyệt đối** trước khi đi tìm nó bằng đạo hàm ở Chương 3?

Cả hai câu hỏi về "sự tồn tại" này được giải quyết trọn vẹn nhờ ba định lý lớn về hàm liên tục trên đoạn đóng $[a, b]$: **Định lý Giá trị trung gian**, **Định lý Weierstrass**, và **Định lý Cantor**.

{% include living-textbook.html src="living_textbook_calc_ivt.mp4" caption="Định lý giá trị trung gian (IVT): một đường cong liên tục nối hai đầu mút (a, f(a)) và (b, f(b)) luôn phải cắt mọi đường ngang y = k nằm giữa hai giá trị đầu mút (Living Math Textbook, thuyết minh tiếng Việt)." %}

## 2. Trực giác hình học: Vượt sông không nhảy cóc và đoạn đóng an toàn

![Định lý giá trị trung gian và Weierstrass]({{ site.baseurl }}/img/chapter01/01_06_ivt_weierstrass.svg)
*Hàm liên tục trên đoạn đóng $[a, b]$ đổi dấu chắc chắn cắt trục hoành tại $c$ (IVT) và đạt cực đại $M$, cực tiểu $m$ (Weierstrass).*

1. **Giá trị trung gian (Định lý Bolzano–Cauchy):** Nếu đồ thị của hàm liên tục $f$ xuất phát ở nửa mặt phẳng dưới ($f(a) < 0$) và kết thúc ở nửa mặt phẳng trên ($f(b) > 0$), vì không có bước nhảy gián đoạn nên đường cong bắt buộc phải cắt trục hoành tại ít nhất một điểm $c \in (a, b)$.
2. **Weierstrass (Cực trị trên đoạn đóng):** Nếu bạn đi bộ liên tục trên một đoạn đường hữu hạn có cả điểm đầu và điểm cuối ($[a, b]$), bạn không thể leo lên độ cao vô hạn (vì bị chặn), cũng không thể tiến sát một đỉnh bị "khoét lỗ" rồi tụt mất (vì đường liên tục và chứa cả hai đầu mút). Do đó, chắc chắn có một bước cao nhất và một bước thấp nhất.
3. **Liên tục đều:** Với $f(x) = \frac{1}{x}$ trên $(0, 1]$, càng lại gần $0$ đường cong càng dựng đứng, nên dung sai $\delta$ phải co nhỏ dần về $0$ theo vị trí $a$. Ngược lại, nếu xét trên một đoạn đóng $[a, b]$, hàm liên tục không thể dựng đứng vô hạn tại bất kỳ đâu, nên tồn tại **một $\delta$ dùng chung** cho mọi điểm trên đoạn.

### Video ngắn: Định lý giá trị trung gian, chia đôi, Weierstrass và liên tục đều

{% include reel.html src="calc-0106-ivt-weierstrass.mp4" caption="Qua sông không nhảy cóc (IVT), thuật toán chia đôi, ba phản ví dụ của Weierstrass và định lý Cantor về liên tục đều." %}

{% include reel.html src="calc-0106-ivt-bisection.mp4" caption="Đào sâu định lý giá trị trung gian (IVT) và thuật toán chia đôi: trực giác đường cong không nhảy cóc, phản ví dụ 1/x gián đoạn trên [−1, 1], giải x³ + x − 1 = 0 từng bước và chặn sai số (b − a)/2ⁿ (video có lời, 3 phút 4 giây)." %}

## 3. Định lý giá trị trung gian và bản chất của tính đầy đủ

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Giá trị trung gian).** Cho $f$ liên tục trên $[a,b]$ và $y$ là số nằm giữa $f(a)$ và $f(b)$. Khi đó tồn tại $c\in[a,b]$ sao cho $f(c)=y$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét trường hợp $f(a)<y<f(b)$ (các trường hợp khác tương tự hoặc hiển nhiên). Đặt $S=\lbrace x\in[a,b]\mid f(x)<y\rbrace$. Tập $S$ khác rỗng (chứa $a$) và bị chặn trên bởi $b$, nên theo tính đầy đủ của $\mathbb{R}$ có $c=\sup S\in[a,b]$.

- Giả sử $f(c)<y$. Khi đó $c\ne b$. Do $f$ liên tục tại $c$, có $\delta>0$ để $f(x)<y$ với mọi $x\in[c,c+\delta)\cap[a,b]$. Những điểm này thuộc $S$ và lớn hơn $c$, trái với $c=\sup S$.
- Giả sử $f(c)>y$. Khi đó $c\ne a$. Do liên tục, có $\delta>0$ để $f(x)>y$ với mọi $x\in(c-\delta,c]$. Vậy không điểm nào của $S$ nằm trong $(c-\delta,c]$, và mọi điểm của $S$ đều $\le c$, nên $c-\delta$ là một cận trên của $S$, nhỏ hơn $c$. Mâu thuẫn.

Vậy $f(c)=y$.
</div>

**Vai trò của tính đầy đủ:**
Chứng minh trên dựa vào **tiên đề đầy đủ của số thực $\mathbb{R}$**: mọi tập khác rỗng bị chặn trên đều có cận trên đúng $\sup S$. Nếu chỉ xét trên tập số hữu tỷ $\mathbb{Q}$, định lý này không còn đúng. Chẳng hạn hàm $f(x) = x^2 - 2$ liên tục trên $\mathbb{Q}$, có $f(1) = -1 < 0$ và $f(2) = 2 > 0$, nhưng không có bất kỳ số hữu tỷ $c \in \mathbb{Q}$ nào thoả mãn $f(c) = 0$ (vì $\sqrt{2} \notin \mathbb{Q}$). Tính đầy đủ của $\mathbb{R}$ bảo đảm trục số không có kẽ hở để đường cong liên tục có thể lọt qua.

<div class="textbook-theorem" markdown="1">
**Hệ quả 1 (Bolzano).** Nếu $f$ liên tục trên $[a,b]$ và $f(a)f(b)<0$ thì phương trình $f(x)=0$ có nghiệm trong $(a,b)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Chứng minh phương trình $\cos x=x$ có nghiệm trong $(0,1)$.

Đặt $g(x)=\cos x-x$, liên tục trên $[0, 1]$. Ta có $g(0)=1>0$ và $g(1)=\cos 1-1\approx-0{,}4597<0$. Theo Hệ quả 1, phương trình có ít nhất một nghiệm trong $(0, 1)$.
</div>

## 4. Thí nghiệm số và khám phá: Phương pháp chia đôi

Từ Hệ quả 1, ta có ngay một thuật toán tìm nghiệm cực kỳ tin cậy: **chia đôi (bisection)**.

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Khoanh vùng nghiệm của $f(x)=x^3+x-1$ trên $[0,1]$).** Mỗi bước lấy trung điểm $c = \dfrac{a+b}{2}$, giữ lại nửa đoạn mà $f$ đổi dấu:

| Bước | Đoạn chứa nghiệm | Trung điểm $c$ | $f(c)$ | Độ dài đoạn |
|---|---|---|---|---|
| $1$ | $[0;\,1]$ | $0{,}5$ | $-0{,}375$ | $0{,}5$ |
| $2$ | $[0{,}5;\,1]$ | $0{,}75$ | $0{,}171875$ | $0{,}25$ |
| $3$ | $[0{,}5;\,0{,}75]$ | $0{,}625$ | $-0{,}130859$ | $0{,}125$ |
| $4$ | $[0{,}625;\,0{,}75]$ | $0{,}6875$ | $0{,}012451$ | $0{,}0625$ |
| $5$ | $[0{,}625;\,0{,}6875]$ | $0{,}65625$ | $-0{,}061127$ | $0{,}03125$ |
| $6$ | $[0{,}65625;\,0{,}6875]$ | $0{,}671875$ | $-0{,}024830$ | $0{,}015625$ |

Sau $6$ bước, nghiệm nằm chắc chắn trong $[0{,}671875;\,0{,}6875]$ (nghiệm đúng $x\approx0{,}682328$; vì $f$ tăng ngặt nên nghiệm duy nhất).

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Sau $n$ bước chia đôi từ đoạn $[a, b]$, sai số tối đa là bao nhiêu? Muốn sai số dưới $10^{-6}$ trên $[0, 1]$ cần bao nhiêu bước?
2. Nếu $f$ đổi dấu trên $[0, 1]$ nhưng có **ba** nghiệm phân biệt, phương pháp chia đôi sẽ tìm được nghiệm nào?
3. Nếu $f$ **không liên tục** trên $[0, 1]$ (chẳng hạn $f(x) = -1$ với $x < 0{,}5$ và $f(x) = 1$ với $x \ge 0{,}5$), thuật toán chia đôi có phát hiện được lỗi không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Sau $n$ bước, độ dài đoạn còn $(b-a)2^{-n}$. Với $[0, 1]$: $2^{-n} < 10^{-6} \iff 2^n > 10^6 \implies n = 20$ bước ($2^{20} = 1\,048\,576$).
2. Ở mỗi bước, nửa đoạn nào đổi dấu sẽ được giữ lại (nếu cả hai nửa đều đổi dấu hoặc trung điểm là nghiệm, thuật toán chọn một nhánh cố định), nên nó hội tụ về **một** nghiệm nằm trong đoạn đó chứ không tìm tất cả các nghiệm.
3. Không. Thuật toán chia đôi vẫn thu hẹp đoạn về $0{,}5$ — nơi $f$ nhảy dấu mà không hề bằng $0$. Vì vậy, kiểm tra **tính liên tục** trước khi chạy chia đôi là điều kiện bắt buộc.

</details>
</div>

## 5. Định lý Weierstrass và liên tục đều

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Weierstrass).** Nếu $f$ liên tục trên đoạn $[a,b]$ thì $f$ bị chặn và đạt giá trị lớn nhất, giá trị nhỏ nhất trên đoạn đó: tồn tại $x_1,x_2\in[a,b]$ sao cho $f(x_1)\le f(x)\le f(x_2)$ với mọi $x\in[a,b]$.
</div>

Chứng minh cần định lý Bolzano–Weierstrass về dãy con hội tụ, nên để đến Chương 7. Ở đây, điều quan trọng nhất là hiểu **vì sao không thể bỏ bớt dù chỉ một giả thiết**:

- *Thiếu tính đóng (khoảng mở):* $f(x)=x$ liên tục trên $(0,1)$ nhưng không đạt max hay min (tiến sát $1$ và $0$ nhưng không chạm tới).
- *Thiếu tính bị chặn:* $f(x)=x$ liên tục trên $[0,\infty)$ nhưng không có max.
- *Thiếu tính liên tục:* $f(x)=\tfrac{1}{x}$ khi $x\in(0,1]$ và $f(0)=0$ xác định trên đoạn đóng $[0,1]$ nhưng không bị chặn.

Kết hợp Định lý 1 và Định lý 2: **ảnh của một đoạn đóng $[a,b]$ qua hàm liên tục là một đoạn đóng $[m,M]$**, với $m,M$ lần lượt là min và max của $f$ trên $[a, b]$.

### Liên tục đều

Trong định nghĩa liên tục tại điểm $a$, số $\delta$ được phép phụ thuộc cả $\varepsilon$ lẫn vị trí $a$. Với $f(x)=\tfrac{1}{x}$ trên $(0,1]$, càng gần $0$ đồ thị càng dốc đứng, nên $\delta$ phải thu nhỏ liên tục. **Liên tục đều** đòi hỏi một $\delta$ dùng chung cho mọi điểm trên tập $I$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Liên tục đều).** $f$ *liên tục đều* trên tập $I$ nếu

$$\forall\varepsilon>0\ \exists\delta>0\ \forall x,y\in I:\ \lvert x-y\rvert<\delta\Rightarrow\lvert f(x)-f(y)\rvert<\varepsilon .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phân biệt liên tục và liên tục đều).**

- $f(x)=x^2$ trên $[0,1]$: $\lvert x^2-y^2\rvert=\lvert x+y\rvert\,\lvert x-y\rvert\le2\lvert x-y\rvert$. Chọn $\delta=\tfrac{\varepsilon}{2}$ (không phụ thuộc điểm). Vậy $x^2$ liên tục đều trên $[0,1]$.
- $f(x)=\tfrac{1}{x}$ trên $(0,1]$: lấy $x=\tfrac{1}{n}$, $y=\tfrac{1}{n+1}$. Khi đó $\lvert x-y\rvert=\tfrac{1}{n(n+1)}\to0$ nhưng $\lvert f(x)-f(y)\rvert=1$. Với $\varepsilon=1$, không có $\delta$ nào dùng chung được cho mọi điểm. Vậy $\frac{1}{x}$ liên tục trên $(0, 1]$ nhưng **không** liên tục đều.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Cantor).** Hàm liên tục trên đoạn đóng $[a,b]$ thì liên tục đều trên đoạn đó.
</div>

Định lý Cantor được chứng minh ở Chương 7 và là lý do mọi hàm liên tục trên đoạn đóng đều khả tích Riemann (Chương 4).

### Minh hoạ tương tác

Hãy chọn hàm $\frac{1}{x}$ trong công cụ tương tác dưới đây để quan sát giá trị $\delta$ lớn nhất sụt về $0$ như thế nào khi $a$ tiến về $0$:

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta.html" title="Liên tục và liên tục đều" description="Chọn 1/x và xem δ lớn nhất sụt về 0 khi a tiến về 0 (đồ thị bên phải)." height="760px" %}

## 6. Ứng dụng

### Nhóm A – Khoa học tính toán: Chia đôi là thuật toán tìm nghiệm chắc chắn nhất
Hàm `bisect` trong các thư viện tính toán số (như `scipy.optimize.bisect`) cài đặt chính xác quy trình ở Thí nghiệm 1. Dù hội tụ chậm hơn phương pháp Newton (Chương 3), thuật toán chia đôi **luôn hội tụ** miễn là $f$ liên tục và đổi dấu ở hai đầu mút, nên thường dùng để khoanh vùng nghiệm an toàn trước khi tăng tốc bằng Newton.

### Nhóm B – Vật lý: Hai điểm đối xứng trên xích đạo có cùng nhiệt độ
Trên một đường tròn quanh Trái Đất (chẳng hạn đường xích đạo), luôn tồn tại hai điểm đối xứng xuyên tâm có **cùng nhiệt độ**. Thật vậy, gọi $T(\theta)$ là nhiệt độ ở góc $\theta$ (liên tục và tuần hoàn chu kỳ $2\pi$), và xét hiệu $g(\theta)=T(\theta)-T(\theta+\pi)$. Ta có $g(\pi)=T(\pi)-T(2\pi)=-g(0)$. Nếu $g(0)=0$ thì xong; nếu không, $g(0)$ và $g(\pi)$ trái dấu, nên theo Hệ quả 1 tồn tại $\theta\in(0,\pi)$ sao cho $g(\theta)=0$, tức $T(\theta)=T(\theta+\pi)$.

### Nhóm C – Kinh tế: Bảo đảm tồn tại phương án tối ưu
Một hàm lợi nhuận $\Pi(q)$ liên tục theo sản lượng $q\in[0,q_{\max}]$ chắc chắn đạt giá trị lớn nhất tại một mức sản lượng nào đó trên đoạn $[0, q_{\max}]$ (Định lý 2). Kết quả tồn tại này là cơ sở lý thuyết cần thiết trước khi dùng đạo hàm để xác định điểm tối ưu ở Chương 3.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Chứng minh $x^5-3x+1=0$ có nghiệm trong $(0,1)$.
2. Hàm $f(x)=\tfrac{1}{x^2}$ trên $[-1,1]\setminus\lbrace 0\rbrace$ có max không? Vì sao không mâu thuẫn với Định lý 2?

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $f(0)=1>0$, $f(1)=-1<0$, hàm đa thức liên tục trên $[0, 1]$ nên có nghiệm trong $(0, 1)$.
2. Không có max (không bị chặn). Miền xác định không phải một đoạn đóng và hàm không xác định tại $0$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Thực hiện $4$ bước chia đôi cho $\cos x=x$ trên $[0,1]$. Nghiệm nằm trong đoạn nào?
4. Chứng minh mọi đa thức bậc lẻ có ít nhất một nghiệm thực.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Các trung điểm: $0{,}5$ ($g>0$), $0{,}75$ ($g<0$), $0{,}625$ ($g>0$), $0{,}6875$ ($g>0$). Nghiệm nằm trong $[0{,}6875;\,0{,}75]$ (nghiệm đúng $\approx0{,}7391$).
4. Với hệ số bậc cao nhất $a_n>0$: $p(x)\to+\infty$ khi $x\to+\infty$ và $\to-\infty$ khi $x\to-\infty$. Chọn $b$ đủ lớn với $p(b)>0$, $a$ đủ nhỏ với $p(a)<0$, dùng Hệ quả 1 trên $[a, b]$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Cho $f:[0,1]\to[0,1]$ liên tục. Chứng minh có $c$ với $f(c)=c$ (điểm bất động).
6. Chứng minh $f(x)=\sqrt x$ liên tục đều trên $[0,\infty)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Xét $g(x)=f(x)-x$: $g(0)=f(0)\ge0$, $g(1)=f(1)-1\le0$. Nếu một trong hai bằng $0$ thì xong; nếu trái dấu thì dùng Hệ quả 1.
6. Chứng minh $\lvert\sqrt x-\sqrt y\rvert\le\sqrt{\lvert x-y\rvert}$ (bình phương hai vế, giả sử $x\ge y$). Với mọi $\varepsilon>0$, chọn $\delta=\varepsilon^2$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Cho hàm $f(x) = x^2$ trên toàn trục số $\mathbb{R}$. Hàm này liên tục tại mọi điểm và không có tiệm cận đứng. Liệu $f(x) = x^2$ có **liên tục đều** trên $\mathbb{R}$ không? Giải thích vì sao điều này không mâu thuẫn với Định lý Cantor.
8. *(Phản biện Weierstrass)* Một hàm $f$ liên tục trên $[0, 1]$ nhưng chỉ nhận giá trị trên khoảng mở $(0, 1)$, chẳng hạn liệu có tồn tại hàm liên tục $f: [0, 1] \to (0, 1)$ mà tập giá trị $f([0, 1])$ đúng bằng $(0, 1)$ không?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. **Không** liên tục đều trên $\mathbb{R}$. Lấy $x_n = n + \frac{1}{n}$ và $y_n = n$: $\lvert x_n - y_n\rvert = \frac{1}{n} \to 0$, nhưng $\lvert x_n^2 - y_n^2\rvert = 2 + \frac{1}{n^2} > 2$. Không mâu thuẫn Định lý Cantor vì $\mathbb{R}$ **không phải là đoạn đóng bị chặn**.
8. **Không tồn tại.** Theo Định lý 1 và 2, ảnh của đoạn đóng $[0, 1]$ qua hàm liên tục bắt buộc là một đoạn đóng $[m, M]$ (chứa cả $m$ và $M$), không bao giờ là khoảng mở $(0, 1)$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Bài toán người leo núi)* Một người leo núi khởi hành lúc $7\text{h}00$ sáng từ chân núi lên đỉnh núi và tới đỉnh lúc $17\text{h}00$ chiều (có thể dừng nghỉ, đi nhanh chậm tuỳ ý). Ngày hôm sau, người đó xuất phát lúc $7\text{h}00$ sáng từ đỉnh núi đi xuống theo đúng con đường cũ và về tới chân núi lúc $17\text{h}00$ chiều. Hãy dùng Định lý giá trị trung gian chứng minh rằng: tồn tại ít nhất một thời điểm trong ngày mà ở cả hai ngày người đó ở **cùng một độ cao**.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Gọi $h_1(t)$ và $h_2(t)$ là độ cao lúc $t \in [7, 17]$ ở ngày đi lên và ngày đi xuống (đều là hàm liên tục theo thời gian $t$). Xét $d(t) = h_1(t) - h_2(t)$: lúc $t = 7$, $d(7) = 0 - H < 0$; lúc $t = 17$, $d(17) = H - 0 > 0$. Theo Định lý giá trị trung gian, tồn tại $t^* \in (7, 17)$ sao cho $h_1(t^*) = h_2(t^*)$.
{: start="9"}

</details>

## Bài tập tổng hợp Demidovich (Chương 1)

Tuyển chọn $10$ bài tập Giới hạn và Liên tục kinh điển từ Demidovich (Chương 1, §3–§5):

1. Tính $\lim_{x\to\infty}\dfrac{(2x-3)^{20}(3x+2)^{30}}{(2x+1)^{50}}$.
2. Tính $\lim_{x\to 2}\dfrac{x^3 - 8}{x^2 - 4}$.
3. Tính $\lim_{x\to\infty}\left(\sqrt{x^2 + ax} - \sqrt{x^2 + bx}\right)$.
4. Tính $\lim_{x\to 0}\dfrac{\sqrt{1 + \tan x} - \sqrt{1 + \sin x}}{x^3}$.
5. Tính $\lim_{x\to 0}\dfrac{1 - \cos x\sqrt{\cos 2x}}{x^2}$.
6. Tính $\lim_{x\to\infty}\left(\dfrac{x^2 + 1}{x^2 - 1}\right)^{x^2}$.
7. Tính $\lim_{x\to 0}\dfrac{a^x - b^x}{x}$ ($a, b > 0$).
8. Tìm $a$ để hàm $f(x) = \begin{cases} \dfrac{\sin 3x}{x}, & x \ne 0 \\\\ a, & x = 0 \end{cases}$ liên tục tại $x = 0$.
9. Phân loại điểm gián đoạn của $f(x) = \dfrac{1}{1 + e^{1/x}}$ tại $x = 0$.
10. Chứng minh phương trình $x^5 - 3x = 1$ có ít nhất một nghiệm thực trong $(1, 2)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 1)</summary>

1. Hệ số bậc cao nhất: $\left(\tfrac{3}{2}\right)^{30}$.
2. $\lim_{x\to 2}\dfrac{(x-2)(x^2+2x+4)}{(x-2)(x+2)} = \dfrac{12}{4} = 3$.
3. Nhân lượng liên hợp: $\dfrac{(a-b)x}{\sqrt{x^2+ax}+\sqrt{x^2+bx}} \to \dfrac{a-b}{2}$.
4. $\dfrac{\tan x - \sin x}{x^3(\sqrt{1+\tan x}+\sqrt{1+\sin x})} \sim \dfrac{x^3/2}{2x^3} = \dfrac{1}{4}$.
5. $\ln(\cos x\sqrt{\cos 2x}) \sim -\tfrac{x^2}{2} - \tfrac{1}{2}(2x^2) = -\tfrac{3}{2}x^2 \implies \dfrac{3}{2}$.
6. $\left(1 + \dfrac{2}{x^2-1}\right)^{x^2} \to e^2$.
7. $\ln a - \ln b = \ln\dfrac{a}{b}$.
8. $a = \lim_{x\to 0}\dfrac{\sin 3x}{x} = 3$.
9. $\lim_{x\to 0^+} f(x) = 0$, $\lim_{x\to 0^-} f(x) = 1$: gián đoạn loại I (bước nhảy $1$).
10. $g(1) = -3 < 0$, $g(2) = 25 > 0$, $g$ liên tục nên có nghiệm trong $(1, 2)$ theo định lý Bolzano–Cauchy.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định lý giá trị trung gian:** Hàm liên tục trên $[a,b]$ nhận mọi giá trị giữa $f(a)$ và $f(b)$ (chứng minh dựa vào tính đầy đủ $\sup$ của $\mathbb{R}$). Nếu $f(a)f(b)<0$ thì có nghiệm trong $(a,b)$; chia đôi $n$ bước cho sai số $\le (b-a)2^{-n}$.
- **Định lý Weierstrass:** Hàm liên tục trên đoạn đóng, bị chặn $[a,b]$ đạt cả max và min. Thiếu một trong ba giả thiết đều có phản ví dụ.
- **Liên tục đều & Cantor:** Liên tục đều đòi hỏi một $\delta$ dùng chung cho mọi điểm ($\tfrac{1}{x}$ trên $(0,1]$ không liên tục đều); mọi hàm liên tục trên đoạn đóng $[a,b]$ đều liên tục đều.
</div>
