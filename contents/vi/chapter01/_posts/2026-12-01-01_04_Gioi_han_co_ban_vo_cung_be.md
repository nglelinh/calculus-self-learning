---
layout: post
title: "Giới hạn cơ bản, vô cùng bé và vô cùng lớn"
chapter: '01'
order: 4
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Chứng minh sin x / x tiến tới 1, giới hạn (1 + 1/x)^x = e, vô cùng bé tương đương, ký hiệu o và O, và cách thay tương đương khi tính giới hạn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích được *vì sao* các kỹ thuật đại số ở bài 01_03 không xử lý được dạng $\frac{\sin x}{x}$ hay $1^\infty$;
- chứng minh $\lim_{x\to0}\dfrac{\sin x}{x}=1$ bằng hình học đường tròn đơn vị và định lý kẹp;
- vận dụng giới hạn $\lim_{x\to\infty}\left(1+\tfrac{1}{x}\right)^x=e$ cho các dạng vô định $1^\infty$;
- so sánh tốc độ hội tụ của hai vô cùng bé bằng ký hiệu $\sim$, $o$, $O$;
- thay vô cùng bé tương đương đúng quy tắc trong tích và thương, và giải thích được *tại sao* không được thay tuỳ tiện trong tổng, hiệu.

</div>

## 1. Bài toán mở đầu: Dao động con lắc đơn và phép xấp xỉ góc nhỏ

Phương trình chuyển động của con lắc đơn có chiều dài $L$ là $\theta\'\'=-\tfrac{g}{L}\sin\theta$. Trong vật lý phổ thông, để giải được phương trình này và suy ra chu kỳ dao động điều hoà $T = 2\pi\sqrt{L/g}$, người ta thay thẳng $\sin\theta$ bằng $\theta$.

Phép thay đó chính xác đến mức nào? Với $\theta=10^\circ\approx0{,}17453\text{ rad}$, ta có $\sin\theta\approx0{,}17365$ — sai lệch chỉ khoảng $0{,}5\%$.

Tương tự, trong tài chính, nếu gửi $1$ đồng với lãi suất năm $r = 10\%$ và ghép lãi $n$ lần mỗi năm, số tiền cuối năm là $\left(1 + \frac{0{,}1}{n}\right)^n$. Khi $n$ tăng lên hàng triệu lần (ghép lãi liên tục), dạng $1^\infty$ xuất hiện: cơ số $1 + \frac{0{,}1}{n} \to 1$ còn số mũ $n \to \infty$.

**Câu hỏi:** Ở bài 01_03, ta khử $\frac{0}{0}$ bằng phân tích nhân tử hoặc nhân liên hợp. Nhưng $\dfrac{\sin\theta}{\theta}$ không phải đa thức cũng chẳng có căn thức, còn $\left(1+\frac{r}{n}\right)^n$ là dạng $1^\infty$. Làm thế nào giải quyết hai giới hạn nền tảng này và biến chúng thành công cụ tính nhanh cho hàng loạt giới hạn siêu việt khác?

## 2. Trực giác hình học: Đường tròn đơn vị và tốc độ tiến về 0

![So sánh sin x < x < tan x trên đường tròn đơn vị]({{ site.baseurl }}/img/chapter01/01_04_sinx_over_x.svg)
*So sánh hình học $\sin x < x < \tan x$ trên đường tròn đơn vị (trái) và đồ thị $\frac{\sin x}{x} \to 1$ khi $x \to 0$ (phải).*

1. **Hình học của $\frac{\sin x}{x}$:** Hãy nhìn lên đường tròn đơn vị tâm $O$, bán kính $1$. Với một góc nhọn $x$ rất nhỏ, cung tròn $AP$ có độ dài $x$, đoạn thẳng đứng $PH$ (chiều cao) có độ dài $\sin x$, và đoạn tiếp tuyến $AT$ có độ dài $\tan x$. Khi góc $x$ khép sát về $0$, cung tròn $x$ gần như thẳng đứng và trùng khít với dây cung $\sin x$ — đó là lý do tỉ số $\frac{\sin x}{x}$ tiến sát về $1$. Về diện tích, tam giác $OAP$ luôn nằm lọt trong hình quạt $OAP$, và hình quạt lại nằm lọt trong tam giác $OAT$.
2. **Trực giác "tốc độ tiến về $0$":** Khi $x \to 0$, cả $x$, $\sin x$, $x^2$, và $1 - \cos x$ đều tiến về $0$ (ta gọi là các **vô cùng bé**). Tuy nhiên, tốc độ về $0$ của chúng khác nhau: $\sin x$ về $0$ *cùng nhịp* với $x$, trong khi $1 - \cos x$ về $0$ *nhanh hơn hẳn* (cùng nhịp với $\frac{x^2}{2}$).

## 3. Hai giới hạn cơ bản: $\dfrac{\sin x}{x}$ và số $e$

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $\displaystyle\lim_{x\to0}\frac{\sin x}{x}=1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét $0<x<\tfrac{\pi}{2}$ trên đường tròn đơn vị tâm $O$, $A=(1,0)$, $P=(\cos x,\sin x)$, và $T=(1,\tan x)$ là giao của tia $OP$ với tiếp tuyến tại $A$. So sánh ba diện tích: tam giác $OAP$ nằm trong hình quạt $OAP$, hình quạt nằm trong tam giác $OAT$. Do đó

$$\frac{\sin x}{2}<\frac{x}{2}<\frac{\tan x}{2} .$$

Chia các vế cho $\tfrac{\sin x}{2}>0$ rồi nghịch đảo: $\cos x<\dfrac{\sin x}{x}<1$. Khi $x\to0^+$, $\cos x\to1$, nên theo định lý kẹp $\tfrac{\sin x}{x}\to1$. Vì $\tfrac{\sin(-x)}{-x}=\tfrac{\sin x}{x}$ (hàm chẵn) nên giới hạn trái cũng bằng $1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $\lim_{x\to0}\dfrac{\sin 3x}{x}=\lim_{x\to0}3\cdot\dfrac{\sin 3x}{3x}=3$.
- $\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\lim_{x\to0}\dfrac{2\sin^2(x/2)}{x^2}=\lim_{x\to0}\dfrac{1}{2}\left(\dfrac{\sin(x/2)}{x/2}\right)^2=\dfrac{1}{2}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Số $e$).** $\displaystyle\lim_{x\to\infty}\left(1+\frac{1}{x}\right)^x=e\approx2{,}71828$, và tương đương $\displaystyle\lim_{t\to0}(1+t)^{1/t}=e$.
</div>

Chương 7 chứng minh dãy $\left(1+\tfrac{1}{n}\right)^n$ tăng và bị chặn trên (dùng bất đẳng thức Bernoulli), nên hội tụ; giới hạn đó được *định nghĩa* là hằng số $e$. Ở đây ta dùng kết quả này.

Hệ quả quan trọng (dùng tính liên tục của $\ln$ và $e^x$, bài 01_05):

$$
\lim_{x\to0}\frac{\ln(1+x)}{x}=\lim_{x\to0}\ln(1+x)^{1/x}=\ln e=1,\qquad \lim_{x\to0}\frac{e^x-1}{x}=1 .
$$

Giới hạn thứ hai suy ra ngay bằng cách đặt $t=e^x-1$: khi đó $x=\ln(1+t)$ và $\dfrac{e^x-1}{x}=\dfrac{t}{\ln(1+t)}\to1$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $\lim_{x\to\infty}\left(1+\dfrac{2}{x}\right)^x$.

Đặt $u=x/2$: $\left(1+\tfrac{2}{x}\right)^x=\left[\left(1+\tfrac{1}{u}\right)^u\right]^2\to e^2\approx7{,}389$. Tổng quát: $\left(1+\tfrac{a}{x}\right)^x\to e^a$.
</div>

## 4. Vô cùng bé, ký hiệu $o, O$ và bản chất phép thay tương đương

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** Hàm $\alpha(x)$ là *vô cùng bé* (VCB) khi $x\to a$ nếu $\lim_{x\to a}\alpha(x)=0$; là *vô cùng lớn* nếu $\lvert\alpha(x)\rvert\to\infty$. Với hai VCB $\alpha,\beta$ khi $x\to a$:

- $\alpha\sim\beta$ (*tương đương*) nếu $\lim_{x\to a}\dfrac{\alpha}{\beta}=1$;
- $\alpha=o(\beta)$ ($\alpha$ là VCB *bậc cao hơn* $\beta$) nếu $\lim_{x\to a}\dfrac{\alpha}{\beta}=0$;
- $\alpha=O(\beta)$ nếu $\left\lvert\dfrac{\alpha}{\beta}\right\rvert$ bị chặn gần $a$.
</div>

Các VCB tương đương cơ bản khi $x\to0$ suy ra trực tiếp từ Định lý 1 và Hệ quả Định lý 2:

| VCB khi $x \to 0$ | VCB tương đương |
|---|---|
| $\sin x$, $\tan x$, $\arcsin x$, $\arctan x$ | $x$ |
| $1-\cos x$ | $\tfrac{x^2}{2}$ |
| $\ln(1+x)$, $e^x-1$ | $x$ |
| $(1+x)^\alpha-1$ | $\alpha x$ |

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Thay tương đương trong tích và thương).** Nếu $\alpha\sim\alpha_1$ và $\beta\sim\beta_1$ khi $x\to a$, thì $\lim\dfrac{\alpha}{\beta}=\lim\dfrac{\alpha_1}{\beta_1}$ (nếu vế phải tồn tại).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $\dfrac{\alpha}{\beta}=\dfrac{\alpha}{\alpha_1}\cdot\dfrac{\alpha_1}{\beta_1}\cdot\dfrac{\beta_1}{\beta}$. Thừa số đầu và cuối tiến tới $1$, nên theo quy tắc tích, giới hạn bằng $\lim\dfrac{\alpha_1}{\beta_1}$.
</div>

**Bản chất toán học ("Tại sao không được thay tương đương trong hiệu?"):**
Theo định nghĩa, $\alpha \sim \beta$ tương đương với $\dfrac{\alpha - \beta}{\beta} \to 0$, tức là $\alpha = \beta + o(\beta)$ — sai khác giữa $\alpha$ và $\beta$ chỉ là phần dư bậc cao hơn.
- Trong **tích hoặc thương**, phần chính $\beta$ đóng vai trò nhân tử nên phần dư $o(\beta)$ bị lu mờ hoàn toàn.
- Nhưng trong **hiệu** $\alpha_1 - \alpha_2$ khi $\alpha_1 \sim x$ và $\alpha_2 \sim x$, hai phần chính $x - x$ triệt tiêu nhau bằng $0$, khiến toàn bộ giá trị giới hạn rơi hết vào phần dư $o(x)$ bị bỏ đi!

<div class="textbook-example" markdown="1">
**Ví dụ 3.**

- $\lim_{x\to0}\dfrac{\sin 3x}{\tan 5x}=\lim_{x\to0}\dfrac{3x}{5x}=\dfrac{3}{5}$.
- $\lim_{x\to0}\dfrac{1-\cos 4x}{x\sin x}=\lim_{x\to0}\dfrac{(4x)^2/2}{x\cdot x}=8$.
- $\lim_{x\to0}\dfrac{\ln(1+2x)}{e^{3x}-1}=\lim_{x\to0}\dfrac{2x}{3x}=\dfrac{2}{3}$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý: không thay tương đương trong hiệu.** Với $\lim_{x\to0}\dfrac{\tan x-\sin x}{x^3}$, nếu thay $\tan x\sim x$ và $\sin x\sim x$ thì tử bằng $0$, ra kết quả sai là $0$. Cách đúng là nhóm nhân tử chung: $\tan x-\sin x=\tan x\,(1-\cos x)\sim x\cdot\dfrac{x^2}{2}$, nên giới hạn bằng $\dfrac{1}{2}$. Máy tính với $x=0{,}01$ cho $0{,}500013$.
</div>

## 5. Thí nghiệm số và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (So sánh tốc độ về $0$ quanh $x = 0$).** Quan sát bảng giá trị các vô cùng bé sau khi $x$ tiến về $0$:

| $x$ | $\sin x$ | $1 - \cos x$ | $\dfrac{x^2}{2}$ | $\tan x - \sin x$ |
|---|---|---|---|---|
| $0{,}5$ | $0{,}479426$ | $0{,}122417$ | $0{,}125000$ | $0{,}066877$ |
| $0{,}1$ | $0{,}099833$ | $0{,}004996$ | $0{,}005000$ | $0{,}000501$ |
| $0{,}01$ | $0{,}0099998$ | $0{,}000050$ | $0{,}000050$ | $0{,}0000005$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Khi $x$ giảm $10$ lần (từ $0{,}1 \to 0{,}01$), $\sin x$ giảm khoảng bao nhiêu lần, còn $1 - \cos x$ và $\tan x - \sin x$ giảm khoảng bao nhiêu lần?
2. Tại sao $1 - \cos x$ gần $x^2/2$ đến mức tại $x = 0{,}01$ hai cột khớp nhau tới $6$ chữ số thập phân?
3. Nếu một hàm $f(x)$ thoả mãn $\lim_{x\to 0} \dfrac{f(x)}{x^3} = \dfrac{1}{2}$, có thể kết luận $f(x) \sim \dfrac{x^3}{2}$ và $f(x) = o(x^2)$ không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Khi $x$ giảm $10$ lần: $\sin x$ giảm $10$ lần (bậc $1$); $1 - \cos x$ giảm $10^2 = 100$ lần (bậc $2$); $\tan x - \sin x$ giảm $10^3 = 1000$ lần (bậc $3$, vì $\tan x - \sin x \sim \frac{x^3}{2}$).
2. Vì $1 - \cos x - \frac{x^2}{2} = o(x^2)$ (thực chất cỡ $-\frac{x^4}{24}$): tại $x = 0{,}01$, sai số chỉ cỡ $4\cdot 10^{-10}$, nhỏ hơn nhiều so với $5\cdot 10^{-5}$.
3. **Có!** $\lim_{x\to 0}\dfrac{f(x)}{x^3/2} = 1 \implies f(x) \sim \dfrac{x^3}{2}$. Đồng thời $\lim_{x\to 0}\dfrac{f(x)}{x^2} = \lim_{x\to 0}\dfrac{f(x)}{x^3}\cdot x = \dfrac{1}{2}\cdot 0 = 0 \implies f(x) = o(x^2)$.

</details>
</div>

## 6. Video ngắn

{% include reel.html src="squeeze-sinx-over-x.mp4" caption="Kẹp sin x / x: ba diện tích trên đường tròn đơn vị lồng nhau cho cos x < sin x / x < 1, cả hai đầu kẹp cùng về 1 khi x → 0; kẹp hàm dao động x · sin(1/x), dùng kết quả để có (1 − cos x)/x² → 1/2, kẹp ở vô cùng sin x / x → 0, sai số sin x ≈ x cỡ x³/6, và hệ quả tan x / x → 1 (video không lời, khoảng 3 phút 10 giây)." %}

{% include reel.html src="calc-0104-equivalent-infinitesimals.mp4" caption="Bổ sung đào sâu (có lời thuyết minh): 5 cặp vô cùng bé tương đương vàng khi x → 0, quy tắc thay an toàn trong tích/thương, cái bẫy triệt tiêu trong hiệu (tan x − sin x)/x³ và cách giữ khai triển bậc 3 để ra đúng 1/2 (khoảng 3 phút 4 giây)." %}

## 7. Ứng dụng

### Nhóm A – Vật lý: Xấp xỉ góc nhỏ
Trong bài toán con lắc đơn ở mục 1, $\sin\theta=\theta+o(\theta)$ khi $\theta\to0$. Với $\theta=0{,}1\text{ rad}$, $\theta-\sin\theta\approx0{,}000167$, sai số tương đối chỉ $0{,}17\%$. Chương 8 (khai triển Taylor) sẽ cho ước lượng chính xác hơn nữa: $\theta-\sin\theta\approx\theta^3/6$.

### Nhóm B – Kinh tế & Tài chính: Lãi kép liên tục
Gửi $1$ đồng với lãi suất năm $r$, ghép lãi $n$ lần mỗi năm, sau một năm thu được $\left(1+\tfrac{r}{n}\right)^n$. Khi $n\to\infty$, theo Ví dụ 2 số tiền tiến tới $e^r$. Với $r=10\%$:

| Ghép lãi | Hằng năm ($n=1$) | Hằng tháng ($n=12$) | Hằng ngày ($n=365$) | Liên tục ($n\to\infty$) |
|---|---|---|---|---|
| Số tiền | $1{,}1$ | $1{,}104713$ | $1{,}105156$ | $e^{0{,}1}\approx1{,}105171$ |

Ghép lãi càng dày thì số tiền càng lớn, nhưng lợi ích bị chặn trên bởi ngưỡng $e^r$ — đây chính là công thức nền tảng của định giá tài chính liên tục.

## 8. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá & Mở rộng.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\lim_{x\to0}\dfrac{\tan 2x}{x}$.
2. Tính $\lim_{x\to\infty}\left(1-\dfrac{3}{x}\right)^x$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $2$.
2. $e^{-3}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\lim_{x\to0}\dfrac{\sqrt{1+x}-1}{\sin x}$.
4. Tính $\lim_{x\to0}(1+\sin x)^{1/x}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\sqrt{1+x}-1\sim\tfrac{x}{2}$, $\sin x\sim x$, nên giới hạn bằng $\tfrac{1}{2}$.
4. $\ln$ của biểu thức là $\dfrac{\ln(1+\sin x)}{x}\sim\dfrac{\sin x}{x}\to1$, nên giới hạn bằng $e$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Tính $\lim_{x\to0}\dfrac{x-\sin x}{x^3}$ bằng cách dùng $\sin x=3\sin\tfrac{x}{3}-4\sin^3\tfrac{x}{3}$. (Đáp số sẽ được kiểm tra lại bằng Taylor ở Chương 8.)
6. Chứng minh: nếu $\alpha\sim\beta$ khi $x\to a$ thì $\alpha-\beta=o(\beta)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Chấp nhận giới hạn $L$ tồn tại. Viết $x-\sin x=3\left(\tfrac{x}{3}-\sin\tfrac{x}{3}\right)+4\sin^3\tfrac{x}{3}$ rồi chia cho $x^3$: số hạng đầu tiến tới $\tfrac{L}{9}$, số hạng sau tiến tới $\tfrac{4}{27}$. Vậy $L=\tfrac{L}{9}+\tfrac{4}{27}$, tức $L=\tfrac{1}{6}$.
6. $\dfrac{\alpha-\beta}{\beta}=\dfrac{\alpha}{\beta}-1\to0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một bạn tính $\lim_{x\to 0}\dfrac{e^x - 1 - x}{x^2}$ bằng cách thay $e^x - 1 \sim x$, suy ra tử số là $x - x = 0$, kết luận giới hạn bằng $0$. Lập luận này sai ở đâu? (Biết giá trị đúng là $\frac{1}{2}$.)
8. *(So sánh tốc độ)* Khi $x \to 0^+$, hãy sắp xếp các VCB sau theo thứ tự *tiến về $0$ từ chậm đến nhanh*: $\sqrt{x}$, $\sin x$, $1 - \cos x$, $x\ln(1+x^2)$. Giải thích bằng ký hiệu $o(\cdot)$.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Sai ở chỗ thay VCB tương đương $e^x - 1 \sim x$ vào trong **hiệu** $(e^x - 1) - x$: hai phần chính $x$ triệt tiêu nhau làm mất hết thông tin về số hạng bậc hai $\frac{x^2}{2}$ trong $e^x - 1 = x + \frac{x^2}{2} + o(x^2)$.
8. Thứ tự từ chậm đến nhanh: $\sqrt{x}$ (bậc $1/2$), $\sin x$ (bậc $1$), $1 - \cos x$ (bậc $2$), $x\ln(1+x^2)$ (bậc $3$). Ta có $x\ln(1+x^2) = o(1-\cos x)$, $1-\cos x = o(\sin x)$, và $\sin x = o(\sqrt{x})$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Khám phá)* Không dùng quy tắc L'Hôpital hay Taylor, dựa vào bài tập 5 ($x - \sin x \sim \frac{x^3}{6}$), hãy thử tính $\lim_{x\to 0}\dfrac{\sin x - x\cos x}{x^3}$.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Viết $\sin x - x\cos x = (\sin x - x) + x(1 - \cos x)$. Chia cho $x^3$: số hạng đầu $\dfrac{\sin x - x}{x^3} \to -\dfrac{1}{6}$, số hạng sau $\dfrac{1 - \cos x}{x^2} \to \dfrac{1}{2}$. Cộng lại được $-\dfrac{1}{6} + \dfrac{1}{2} = \dfrac{1}{3}$. (Ở đây ta tách tổng hai biểu thức *đều có giới hạn hữu hạn*, hoàn toàn hợp lệ!)
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tính $\lim_{x\to 0}\dfrac{1 - \cos 4x}{x\sin 2x}$.
8. Tính $\lim_{x\to 0}\dfrac{\ln(1 + 3x^2)}{e^{2x^2} - 1}$.
9. Tính $\lim_{x\to +\infty}\left(\dfrac{x + 2}{x - 1}\right)^{2x + 1}$.
10. Tính $\lim_{x\to 0}\dfrac{\sqrt[3]{1 + x} - \sqrt{1 - x}}{x}$.
11. Tính $\lim_{x\to 0}\dfrac{\tan x - \sin x}{x^3}$.
12. So sánh bậc vô cùng bé của $f(x) = \sqrt{1 + x^2} - 1$ và $g(x) = 1 - \cos x$ khi $x \to 0$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $1 - \cos 4x \sim \tfrac{(4x)^2}{2} = 8x^2$ và $x\sin 2x \sim 2x^2$, nên giới hạn bằng $4$.
8. $\ln(1 + 3x^2) \sim 3x^2$ và $e^{2x^2} - 1 \sim 2x^2$, nên giới hạn bằng $\dfrac{3}{2}$.
9. Viết $\dfrac{x+2}{x-1} = 1 + \dfrac{3}{x-1}$. Số mũ nhân phần dư là $(2x+1)\dfrac{3}{x-1} \to 6$, nên giới hạn bằng $e^6$.
10. Thêm bớt $1$: $\dfrac{\sqrt[3]{1+x} - 1}{x} + \dfrac{1 - \sqrt{1-x}}{x} \to \dfrac{1}{3} + \dfrac{1}{2} = \dfrac{5}{6}$.
11. $\tan x - \sin x = \tan x(1 - \cos x) \sim x \cdot \dfrac{x^2}{2} = \dfrac{x^3}{2}$, nên giới hạn bằng $\dfrac{1}{2}$.
12. $f(x) = \dfrac{x^2}{\sqrt{1 + x^2} + 1} \sim \dfrac{x^2}{2}$ và $g(x) \sim \dfrac{x^2}{2}$, suy ra $\lim_{x\to 0}\dfrac{f(x)}{g(x)} = 1$: hai vô cùng bé tương đương ($f \sim g$), cùng bậc $2$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Dạng $1^\infty$ và khử căn bậc $n$

Trong tuyển tập kinh điển của B. P. Demidovich (*Problems in Mathematical Analysis*, Chương 1, §3), hai kỹ thuật giới hạn xuất hiện xuyên suốt là **công thức $1^\infty$ tổng quát** và **đặt ẩn phụ khử căn bậc cao**.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.**
1. Tính $L = \lim_{x\to\infty}\left(\dfrac{x+a}{x+b}\right)^x$. Viết $\dfrac{x+a}{x+b} = 1 + \dfrac{a-b}{x+b}$, suy ra:

   $$L = \exp\left(\lim_{x\to\infty} x \cdot \frac{a-b}{x+b}\right) = e^{a-b}.$$

2. Tính $\lim_{x\to 1}\dfrac{\sqrt[3]{x}-1}{\sqrt{x}-1}$. Đặt $x = t^6$ ($t \to 1$):
{: start="2"}

   $$\lim_{t\to 1}\frac{t^2 - 1}{t^3 - 1} = \lim_{t\to 1}\frac{(t-1)(t+1)}{(t-1)(t^2+t+1)} = \frac{2}{3}.$$

</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Giới hạn cơ bản:** $\dfrac{\sin x}{x}\to1$ (chứng minh bằng kẹp diện tích), $\left(1+\tfrac{1}{x}\right)^x\to e$, $\dfrac{\ln(1+x)}{x}\to1$, $\dfrac{e^x-1}{x}\to1$.
- **Bảng VCB tương đương ($x\to 0$):** $\sin x\sim\tan x\sim\ln(1+x)\sim e^x-1\sim x$, $1-\cos x\sim\tfrac{x^2}{2}$, $(1+x)^\alpha - 1 \sim \alpha x$.
- **Quy tắc thay thế an toàn:** Chỉ thay VCB tương đương trong **tích và thương**; tuyệt đối không thay tuỳ tiện trong tổng hoặc hiệu (vì phần chính có thể triệt tiêu).
- **Dạng $1^\infty$:** Viết cơ số thành $1 + \alpha(x)$ ($\alpha \to 0$), kết quả là $\exp\big(\lim \alpha(x)\cdot\text{số mũ}\big)$.
</div>
