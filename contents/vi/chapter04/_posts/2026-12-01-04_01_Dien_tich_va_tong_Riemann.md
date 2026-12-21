---
layout: post
title: "Diện tích và tổng Riemann"
chapter: '04'
order: 1
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Xấp xỉ diện tích dưới đồ thị bằng các hình chữ nhật (tổng trái, phải, giữa) và quan sát tổng hội tụ khi số hình chữ nhật tăng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được *vì sao* bài toán cộng dồn đại lượng thay đổi dẫn tới khái niệm tổng Riemann và diện tích có dấu;
- chia đoạn $[a,b]$ và lập tổng Riemann trái, phải, giữa của một hàm số;
- tính tổng Riemann bằng công thức tổng $\sum i$, $\sum i^2$ và lấy giới hạn khi $n\to\infty$;
- chặn diện tích của hàm đơn điệu giữa tổng trái và tổng phải, và chọn $n$ để đạt độ chính xác cho trước;
- tính xấp xỉ quãng đường từ bảng vận tốc và tổng chi phí từ chi phí biên.

</div>

## 1. Bài toán mở đầu: Đo quãng đường khi vận tốc thay đổi

Đồng hồ tốc độ của một ô tô được ghi lại mỗi $10$ giây trong $50$ giây đầu tiên:

| $t$ (s) | 0 | 10 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|
| $v$ (m/s) | 0 | 6 | 10 | 13 | 15 | 16 |

**Câu hỏi:** Xe đi được bao xa trong $50$ giây?

Nếu vận tốc không đổi, quãng đường đơn giản là $\text{vận tốc} \times \text{thời gian}$. Nhưng ở đây vận tốc tăng dần từ $0$ lên $16\text{ m/s}$, nên không thể nhân một con số cố định với $50$.

Phương pháp giải quyết gồm ba bước:
1. Chia $50$ giây thành $5$ khoảng nhỏ dài $\Delta t = 10\text{ s}$.
2. Trên mỗi khoảng, coi vận tốc gần như không đổi rồi lấy một giá trị đại diện (chẳng hạn vận tốc ở đầu khoảng hoặc cuối khoảng).
3. Cộng các quãng đường nhỏ lại.

Đạo hàm trả lời câu hỏi *"tại một thời điểm, đại lượng thay đổi nhanh bao nhiêu?"*. Tích phân trả lời câu hỏi ngược lại: **"sau một khoảng thời gian, đại lượng đó cộng dồn được bao nhiêu?"**.

{% include living-textbook.html src="living_textbook_calc_riemann.mp4" caption="Tổng Riemann và diện tích: khi số đoạn chia n tăng từ 4 lên 64 rồi tiến ra vô cùng, sai số bậc thang biến mất và tổng diện tích hội tụ về tích phân xác định (Living Math Textbook, thuyết minh tiếng Việt)." %}

## 2. Trực giác hình học: Từ hình chữ nhật đến diện tích dưới đường cong

![Tổng Riemann cho f(x) = x^2 trên [0, 1]]({{ site.baseurl }}/img/chapter04/04_01_riemann_sums.svg)
*Xấp xỉ diện tích dưới $y = x^2$ trên $[0, 1]$ bằng $6$ hình chữ nhật trung điểm; khi $n \to \infty$, tổng hội tụ về $\frac{1}{3}$.*

Trên đồ thị vận tốc theo thời gian $v(t)$, mỗi tích "$\text{vận tốc} \times \text{thời gian}$" chính là **diện tích của một hình chữ nhật** có chiều rộng $\Delta t$ và chiều cao là vận tốc đại diện. Do đó, tổng quãng đường xấp xỉ tổng diện tích các hình chữ nhật, và quãng đường thật chính là **diện tích nằm dưới đường cong** $v(t)$.

Khi chia đoạn $[a, b]$ thành $n$ mảnh bằng nhau có bề rộng $\Delta x = \dfrac{b-a}{n}$, với các điểm chia $x_i = a + i\Delta x$, ta có ba cách chọn chiều cao của mỗi hình chữ nhật trên mảnh $[x_{i-1}, x_i]$:

1. **Tổng trái ($L_n$):** Lấy chiều cao tại đầu mút trái $f(x_{i-1})$. Nếu hàm tăng, các hình chữ nhật nằm hoàn toàn *bên dưới* đường cong.
2. **Tổng phải ($R_n$):** Lấy chiều cao tại đầu mút phải $f(x_i)$. Nếu hàm tăng, các hình chữ nhật trùm ra *bên trên* đường cong.
3. **Tổng giữa ($M_n$):** Lấy chiều cao tại trung điểm $\dfrac{x_{i-1}+x_i}{2}$. Phần nhô ra ở một nửa mảnh sẽ tự bù một phần cho phần hụt ở nửa còn lại.

*Lưu ý về dấu:* Nếu $f \ge 0$, mỗi số hạng $f(\xi_i)\Delta x_i$ là diện tích hình chữ nhật thực thụ. Nếu $f$ có chỗ âm (nằm dưới trục hoành), số hạng đó mang dấu âm: tổng Riemann đo **diện tích có dấu** (phần trên trục cộng vào, phần dưới trục trừ đi).

{% include interactive-frame.html path="interactives/chapter04/riemann-sum.html" title="Tổng Riemann" description="Chọn hàm, số đoạn n và kiểu điểm mẫu; so tổng với tích phân đúng." height="720px" %}

## 3. Khám phá quy luật: Thí nghiệm hội tụ và câu hỏi gợi mở

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Thí nghiệm với $y = x^2$ trên $[0, 1]$).** Trước tiên ta tính tay với $n = 4$: $\Delta x = 0.25$, các điểm chia là $0,\ 0.25,\ 0.5,\ 0.75,\ 1$.

- $L_4=0.25\,(0^2+0.25^2+0.5^2+0.75^2)=\dfrac{0+1+4+9}{64}=0.21875$.
- $R_4=0.25\,(0.25^2+0.5^2+0.75^2+1^2)=\dfrac{1+4+9+16}{64}=0.46875$.
- $M_4=0.25\,(0.125^2+0.375^2+0.625^2+0.875^2)=\dfrac{1+9+25+49}{256}=0.328125$.

Bây giờ tăng số đoạn chia $n$ và quan sát bảng số liệu:

| $n$ | $L_n$ | $R_n$ | $M_n$ |
|---|---|---|---|
| 4 | 0.21875 | 0.46875 | 0.328125 |
| 10 | 0.285 | 0.385 | 0.3325 |
| 100 | 0.32835 | 0.33835 | 0.333325 |

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Cả ba cột đang tiến về giá trị nào?
2. Với cùng $n$, vì sao luôn có $L_n < \dfrac{1}{3} < R_n$?
3. Khi $n$ tăng gấp $10$ lần (từ $10$ lên $100$), hiệu $R_n - L_n$ giảm đi bao nhiêu lần?
4. Tại sao $M_n$ lại bám sát giá trị đích hơn hẳn $L_n$ và $R_n$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Cả ba cột đều tiến về $\dfrac{1}{3} \approx 0.333333\dots$
2. Vì $f(x) = x^2$ **tăng** trên $[0, 1]$, giá trị tại đầu trái luôn nhỏ nhất trên từng đoạn con còn giá trị tại đầu phải luôn lớn nhất, nên diện tích thật bị kẹp chặt giữa $L_n$ và $R_n$.
3. Ở $n = 10$: $R_{10} - L_{10} = 0.1$; ở $n = 100$: $R_{100} - L_{100} = 0.01$. Hiệu giảm đúng $10$ lần, tỷ lệ nghịch với $n$.
4. Ở tổng giữa $M_n$, phần diện tích thừa và phần diện tích thiếu trên mỗi đoạn con gần như triệt tiêu lẫn nhau, khiến sai số giảm nhanh hơn nhiều.

</details>
</div>

## 4. Định nghĩa và Định lý chuẩn xác

Từ trực giác chia nhỏ hình chữ nhật và quan sát hội tụ ở trên, ta phát biểu định nghĩa tổng quát cho phân hoạch và tổng Riemann (không nhất thiết các đoạn con phải dài bằng nhau).

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân hoạch, tổng Riemann).** Một phân hoạch của $[a,b]$ là dãy điểm $a=x_0<x_1<\dots<x_n=b$. Đặt $\Delta x_i=x_i-x_{i-1}$. Chọn điểm mẫu $\xi_i\in[x_{i-1},x_i]$. Tổng

$$S=\sum_{i=1}^n f(\xi_i)\,\Delta x_i$$

gọi là tổng Riemann của $f$ ứng với phân hoạch và các điểm mẫu đó.
</div>

Với phân hoạch đều: $\Delta x=\dfrac{b-a}n$, $x_i=a+i\Delta x$. Ba cách chọn điểm mẫu hay gặp là:
- tổng trái $L_n$: $\xi_i=x_{i-1}$;
- tổng phải $R_n$: $\xi_i=x_i$;
- tổng giữa $M_n$: $\xi_i=\dfrac{x_{i-1}+x_i}2$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Chặn trên và chặn dưới cho hàm đơn điệu).** Giả sử $f$ tăng trên $[a,b]$ và $A$ là diện tích có dấu dưới đồ thị. Với phân hoạch đều $n$ đoạn,

$$L_n\le A\le R_n,\qquad R_n-L_n=\frac{\bigl(f(b)-f(a)\bigr)(b-a)}n .$$

Với $f$ giảm, đổi vai trò $L_n$ và $R_n$.
</div>

## 5. Chứng minh và bản chất toán học: Tại sao lại thế?

### Tại sao $R_n - L_n$ lại gọn như vậy?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.** Trên $[x_{i-1},x_i]$ ta có $f(x_{i-1})\le f(x)\le f(x_i)$, nên vùng dưới đồ thị trên đoạn này chứa hình chữ nhật cao $f(x_{i-1})$ và nằm trong hình chữ nhật cao $f(x_i)$. Cộng lại trên cả $n$ đoạn được $L_n\le A\le R_n$.

Xét hiệu:
$$R_n-L_n=\Delta x\sum_{i=1}^n\bigl(f(x_i)-f(x_{i-1})\bigr)=\Delta x\,\bigl(f(x_n)-f(x_0)\bigr)=\frac{b-a}n\bigl(f(b)-f(a)\bigr).$$
Mọi số hạng trung gian $f(x_1), f(x_2), \dots, f(x_{n-1})$ đều tự triệt tiêu nhau từng đôi một (tổng lồng nhau — telescoping sum).
</div>

**Ý nghĩa hình học:** Hiệu $R_n - L_n$ chính là tổng diện tích của các "ô sai số" nằm kẹp giữa các bậc thang dưới và bậc thang trên. Khi trượt ngang toàn bộ các ô sai số này về cùng một cột dọc bên phải, chúng xếp khít thành **một hình chữ nhật duy nhất** có bề rộng $\Delta x = \dfrac{b-a}{n}$ và chiều cao $f(b) - f(a)$.

Hệ quả: với hàm đơn điệu, sai số của $L_n$ hay $R_n$ không quá $\dfrac{\lvert f(b)-f(a)\rvert(b-a)}n$, giảm như $1/n$.

### Tính giới hạn chính xác bằng công thức tổng

Để biến xấp xỉ thành kết quả chính xác khi $n \to \infty$, ta cần hai công thức tổng cơ bản (chứng minh bằng quy nạp, bài 00_04):

$$\sum_{i=1}^n i=\frac{n(n+1)}2,\qquad \sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}6 .$$

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính chính xác diện tích dưới $y=x^2$ trên $[0,1]$).**

Với phân hoạch đều $x_i=i/n$ và $\Delta x = 1/n$:

$$R_n=\sum_{i=1}^n\left(\frac in\right)^2\frac1n=\frac1{n^3}\cdot\frac{n(n+1)(2n+1)}6=\frac{(n+1)(2n+1)}{6n^2}\ \longrightarrow\ \frac26=\frac13 .$$

Tương tự $L_n=\dfrac{(n-1)(2n-1)}{6n^2}\to\dfrac13$. Vì $L_n \le A \le R_n$ với mọi $n$, theo nguyên lý kẹp ta kết luận diện tích bằng đúng $\dfrac13$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Quãng đường từ bảng vận tốc ở bài toán mở đầu).**

Với $\Delta t=10$:
- $L_5=10(0+6+10+13+15)=440\text{ m}$,
- $R_5=10(6+10+13+15+16)=600\text{ m}$.

Xe tăng tốc suốt $50$ giây (giả sử $v(t)$ tăng), nên theo Định lý 1, quãng đường thật nằm chắc chắn trong khoảng $[440\text{ m}, 600\text{ m}]$. Trung bình cộng hai tổng cho ước lượng $520\text{ m}$ (đây chính là quy tắc hình thang ở bài 04_05).
</div>

## Video ngắn

{% include reel.html src="riemann-sums.mp4" caption="Tổng Riemann trái, phải, giữa của x² trên [0, 2] với n từ 4 tới 2048, hội tụ về 8/3; quy tắc hình thang và Simpson (hai sai số triệt tiêu), tính đúng giới hạn 8/3 bằng tổng bình phương, diện tích có dấu với f(x) = x² − 1, và điểm lấy mẫu bất kỳ vẫn bị kẹp giữa tổng trái và tổng phải (video không lời, khoảng 3 phút 8 giây)." %}

{% include reel.html src="calc-0401-riemann-left-right-mid.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): So sánh tổng Riemann trái, phải và điểm giữa trên x² đoạn [0, 2], hiệu lồng nhau Rₙ − Lₙ = 8/n, làm mịn n → ∞ hội tụ về 8/3 và ý nghĩa diện tích có dấu của tích phân xác định (khoảng 3 phút 4 giây)." %}

## 6. Ứng dụng

Mọi bài toán thực tế có dạng *"tích lũy một tốc độ biến thiên trên một khoảng"* đều dẫn về tổng Riemann. Ta chia thành hai nhóm quen thuộc:

### Nhóm A – Khoa học tự nhiên & Kỹ thuật (Vật lý)

Như ở Ví dụ 3, quãng đường là "diện tích" dưới đồ thị vận tốc theo thời gian. Cùng cấu trúc tư duy đó:
- **Điện lượng** chạy qua dây dẫn là diện tích dưới đồ thị cường độ dòng điện $I(t)$ theo thời gian.
- **Công cơ học** sinh ra khi lực biến thiên $F(x)$ kéo vật dịch chuyển là diện tích dưới đồ thị $F(x)$ theo quãng đường.

### Nhóm B – Kinh tế & Học máy

- **Kinh tế (Tổng chi phí từ chi phí biên):** Chi phí biên của một xưởng là $C'(q)=50-0.2q$ (nghìn đồng/sản phẩm) với $0\le q\le100$. Chi phí tăng thêm khi sản xuất từ $0$ đến $100$ sản phẩm xấp xỉ bằng tổng giữa với $n=4$, $\Delta q=25$: các điểm giữa $12.5,\ 37.5,\ 62.5,\ 87.5$ cho

  $$M_4=25\,(47.5+42.5+37.5+32.5)=4000\ \text{nghìn đồng}.$$

  Với hàm bậc nhất, tổng giữa cho **đúng tuyệt đối** giá trị thật (bài tập 5).

- **Học máy (AUC của đường cong ROC):** Diện tích dưới đường cong ROC ($\text{AUC}$) đo chất lượng một bộ phân loại nhị phân. Vì đường cong chỉ biết tại một số ngưỡng rời rạc, $\text{AUC}$ được tính bằng một tổng kiểu Riemann (cụ thể là quy tắc hình thang, bài 04_05).

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $L_4$, $R_4$ cho $f(x)=x^3$ trên $[0,2]$. Diện tích thật bằng $4$; giá trị này có nằm giữa hai tổng không?
2. Tính $R_n$ cho $f(x)=x$ trên $[0,1]$ và lấy giới hạn khi $n\to\infty$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\Delta x=0.5$. $L_4=0.5(0+0.125+1+3.375)=2.25$, $R_4=0.5(0.125+1+3.375+8)=6.25$. Có: $2.25\le4\le6.25$, vì $x^3$ tăng.
2. $R_n=\dfrac1{n^2}\cdot\dfrac{n(n+1)}2=\dfrac{n+1}{2n}\to\dfrac12$ (diện tích tam giác).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Với $f(x)=x^2$ trên $[0,1]$, cần $n$ bao nhiêu để $R_n-L_n<0.01$?
4. Viết giới hạn $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac1n\sqrt{\frac in}$ dưới dạng diện tích dưới một đồ thị và đoán giá trị (sẽ tính được ở bài 04_03).
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $R_n-L_n=\dfrac{(1-0)(1-0)}n=\dfrac1n<0.01$ khi $n\ge101$.
4. Là $R_n$ của $f(x)=\sqrt x$ trên $[0,1]$. Giá trị $\tfrac23$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh với $f(x)=px+q$, tổng giữa $M_n$ bằng diện tích thật với mọi $n$.
6. Chứng minh $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac{n}{n^2+i^2}$ là diện tích dưới $y=\dfrac1{1+x^2}$ trên $[0,1]$. (Giá trị là $\pi/4$, bài 04_03.)
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Trên mỗi đoạn con, hình thang dưới đường thẳng có diện tích $\Delta x\cdot\dfrac{f(x_{i-1})+f(x_i)}2=\Delta x\,f(\text{điểm giữa})$ vì $f$ tuyến tính.
6. $\dfrac{n}{n^2+i^2}=\dfrac1n\cdot\dfrac1{1+(i/n)^2}$: đây là $R_n$ của $\dfrac1{1+x^2}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Có ý kiến cho rằng: *"Tổng trái $L_n$ luôn nhỏ hơn diện tích thật $A$, còn tổng phải $R_n$ luôn lớn hơn $A$."* Nhận định này đúng trong trường hợp nào và sai trong trường hợp nào? Hãy nêu ví dụ phản bác.
8. *(Tư duy phản biện)* Một bạn chia đoạn $[0, 1]$ thành $n$ mảnh **không đều**: mảnh đầu tiên luôn giữ cố định là $[0, 0.5]$, còn nửa $[0.5, 1]$ được chia đều thành $n-1$ mảnh nhỏ. Khi $n \to \infty$, số hình chữ nhật tiến ra vô cùng, vậy tổng Riemann trên phân hoạch này có tiến về diện tích thật dưới $y = x^2$ không? Tại sao?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Chỉ đúng khi $f$ **tăng** trên $[a, b]$. Nếu $f$ giảm (ví dụ $f(x) = 1 - x$ trên $[0, 1]$), vai trò đảo ngược: $R_n < A < L_n$. Nếu $f$ không đơn điệu (ví dụ $f(x) = \sin(\pi x)$ trên $[0, 1]$), không tổng nào đảm bảo luôn lớn hơn hay nhỏ hơn $A$.
8. **Không.** Dù $n \to \infty$, mảnh $[0, 0.5]$ vẫn có chiều rộng cố định $0.5$ không co về $0$, nên sai số hình chữ nhật trên mảnh này không biến mất. Điều này cho thấy điều kiện hội tụ phải là **bước chia lớn nhất $\max_i \Delta x_i \to 0$** (bài 04_02), chứ không chỉ là $n \to \infty$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu khái niệm **Tổng Darboux trên** $U(f, P)$ và **Tổng Darboux dưới** $L(f, P)$ (thay vì chọn điểm mẫu $\xi_i$ tùy ý, ta lấy $\sup$ và $\inf$ của $f$ trên từng đoạn con). Chứng minh rằng mọi tổng Riemann ứng với phân hoạch $P$ đều bị kẹp giữa $L(f, P)$ và $U(f, P)$. Điều này gợi ý gì cho cách định nghĩa tích phân tổng quát ở bài 04_02? (Xem [Tổng Darboux và tiêu chuẩn khả tích]({{ '/contents/vi/chapter04/04_02_Tich_phan_xac_dinh_va_tinh_chat/' | relative_url }}#tong-darboux) ở bài 04_02.)
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Với mọi $\xi_i \in [x_{i-1}, x_i]$, ta luôn có $\inf_{[x_{i-1},x_i]} f \le f(\xi_i) \le \sup_{[x_{i-1},x_i]} f$. Nhân với $\Delta x_i > 0$ và cộng lại thu được $L(f, P) \le S(f, P, \xi) \le U(f, P)$. Khi $U(f, P) - L(f, P) \to 0$, mọi tổng Riemann đều bị ép về cùng một giới hạn duy nhất.
{: start="9"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

10. Tính $\displaystyle\lim_{n\to\infty}\frac{1}{n^4}\sum_{i=1}^n i^3$ bằng cách đưa về tổng Riemann của $f(x)=x^3$ trên $[0,1]$.
11. Với $f(x)=e^x$ trên $[0,1]$ và phân hoạch đều $n$ đoạn, hãy viết công thức tường minh cho tổng phải $R_n$ (dùng tổng cấp số nhân) và tính $\displaystyle\lim_{n\to\infty} R_n$.
12. Biểu diễn giới hạn $\displaystyle\lim_{n\to\infty}\sum_{i=1}^{n-1}\frac{1}{\sqrt{n^2-i^2}}$ dưới dạng tích phân xác định trên $[0,1]$ và nêu ý nghĩa hình học.
13. Cho $f(x)=x^2$ trên $[0,1]$ với phân hoạch đều $n$ đoạn. Chứng minh $M_n < \dfrac{1}{3} < T_n$, trong đó $T_n=\dfrac{L_n+R_n}{2}$ là tổng hình thang, và tính hiệu $T_n - M_n$ theo $n$.
14. Tính $\displaystyle\lim_{n\to\infty}\frac{1}{n}\sum_{i=1}^n \sin\frac{i\pi}{n}$ bằng cách đưa về diện tích dưới đồ thị trên $[0,1]$.
15. Áp dụng tính đơn điệu của $f(x)=\dfrac{1}{1+x}$ trên $[0,1]$ để chứng minh bất đẳng thức:
$$\frac{1}{n+1}+\frac{1}{n+2}+\dots+\frac{1}{2n} < \ln 2 < \frac{1}{n}+\frac{1}{n+1}+\dots+\frac{1}{2n-1}.$$
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

10. Viết $\dfrac{1}{n^4}\sum_{i=1}^n i^3 = \dfrac{1}{n}\sum_{i=1}^n \left(\dfrac{i}{n}\right)^3 = R_n$. Khi $n\to\infty$, giới hạn bằng $\int_0^1 x^3\,dx = \dfrac{1}{4}$. (Kiểm tra trực tiếp bằng $\sum_{i=1}^n i^3 = \dfrac{n^2(n+1)^2}{4}$ cũng cho $\dfrac{1}{4}$.)
11. $\Delta x=\dfrac{1}{n}$, $R_n=\dfrac{1}{n}\sum_{i=1}^n e^{i/n}=\dfrac{1}{n}\cdot\dfrac{e^{1/n}(e-1)}{e^{1/n}-1}$. Khi $n\to\infty$, $n(e^{1/n}-1)\to 1$ và $e^{1/n}\to 1$, nên $R_n\to e-1$.
12. Rút $\dfrac{1}{n}$ ra ngoài: $\dfrac{1}{n}\sum_{i=1}^{n-1}\dfrac{1}{\sqrt{1-(i/n)^2}}\to \int_0^1 \dfrac{dx}{\sqrt{1-x^2}}=\dfrac{\pi}{2}$ (diện tích góc phần tư hình tròn đơn vị, hoặc $\arcsin 1$).
13. Ta có $T_n=\dfrac{1}{3}+\dfrac{1}{6n^2}$ và $M_n=\dfrac{1}{n}\sum_{i=1}^n\left(\dfrac{i-1/2}{n}\right)^2=\dfrac{1}{3}-\dfrac{1}{12n^2}$. Do đó $M_n < \dfrac{1}{3} < T_n$ và $T_n-M_n=\dfrac{1}{4n^2}$.
14. Tổng đã cho là $R_n$ của $f(x)=\sin(\pi x)$ trên $[0,1]$, nên giới hạn bằng $\int_0^1 \sin(\pi x)\,dx = \dfrac{2}{\pi}$.
15. Vì $f(x)=\dfrac{1}{1+x}$ giảm trên $[0,1]$, ta có $R_n < \int_0^1 \dfrac{dx}{1+x} = \ln 2 < L_n$, với $R_n = \sum_{i=1}^n \dfrac{1}{n+i}$ và $L_n = \sum_{i=0}^{n-1} \dfrac{1}{n+i}$.
{: start="10"}

</details>

## Góc bài tập Demidovich: Tính giới hạn dãy tổng qua tích phân xác định

Trong Demidovich (Chương 5, §2, bài 1520+), khi gặp giới hạn có dạng tổng $n$ số hạng, ta rút $\dfrac{1}{n}$ ra ngoài để đưa về tổng Riemann trên $[0, 1]$:
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n f\!\left(\frac{k}{n}\right) = \int_0^1 f(x)\,dx.$$

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Tính $\lim_{n\to\infty}\left(\dfrac{1}{n+1} + \dfrac{1}{n+2} + \dots + \dfrac{1}{2n}\right)$.

Chia tử và mẫu mỗi số hạng cho $n$:
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n \frac{1}{1 + \tfrac{k}{n}} = \int_0^1 \frac{dx}{1 + x} = \Big[\ln(1+x)\Big]_0^1 = \ln 2.$$
</div>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tư tưởng chính:** Đạo hàm đo tốc độ biến thiên tức thời; tổng Riemann $\sum f(\xi_i)\Delta x_i$ cộng dồn lượng biến thiên đó thành diện tích có dấu dưới đồ thị.
- **Ba quy tắc cơ bản:** Tổng trái $L_n$, tổng phải $R_n$ và tổng giữa $M_n$ ứng với ba cách chọn điểm mẫu; tổng giữa thường chính xác hơn nhờ triệt tiêu sai số trên từng nửa đoạn.
- **Hàm đơn điệu:** Diện tích thật bị kẹp giữa $L_n$ và $R_n$, khoảng cách hai tổng bằng $\dfrac{\lvert f(b)-f(a)\rvert(b-a)}{n}$ (giảm theo $O(n^{-1})$).
- **Tính giới hạn chính xác:** Kết hợp phân hoạch đều với các công thức tổng $\sum i$, $\sum i^2$ cho phép tìm giới hạn diện tích và tính các giới hạn dãy tổng kiểu Demidovich.
</div>
