---
layout: post
title: "Hàm liên tục và các loại gián đoạn"
chapter: '01'
order: 5
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Liên tục tại một điểm, liên tục một phía, tính liên tục của tổng, tích, hàm hợp và hàm sơ cấp; phân loại điểm gián đoạn khử được, loại một và loại hai."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích được *vì sao* tính liên tục đòi hỏi giá trị thực tế $f(a)$ phải khớp đúng với giá trị giới hạn $\lim_{x\to a}f(x)$;
- kiểm tra hàm có liên tục tại một điểm bằng ba điều kiện và bằng ngôn ngữ $\varepsilon$–$\delta$;
- dùng tính liên tục của hàm sơ cấp và hàm hợp để đưa giới hạn vào trong hàm;
- tìm tham số để hàm cho bởi nhiều công thức liên tục tại điểm ghép nối;
- phân loại chính xác điểm gián đoạn: khử được, loại một (bước nhảy), và loại hai.

</div>

## 1. Bài toán mở đầu: Biểu giá điện bậc thang

Giả sử giá điện tính theo bậc thang: $50\text{ kWh}$ đầu giá $2000\text{ đ/kWh}$, phần vượt quá $50\text{ kWh}$ giá $2100\text{ đ/kWh}$ (số liệu minh hoạ). Tổng tiền điện theo số điện tiêu thụ $x$ (kWh) là:

$$
T(x)=\begin{cases}2000x, & 0\le x\le50,\\ 100\,000+2100(x-50), & x>50.\end{cases}
$$

Dùng $49{,}9\text{ kWh}$ hay $50{,}1\text{ kWh}$ thì tiền điện chỉ chênh nhau vài trăm đồng: đồ thị $T(x)$ gấp khúc nhẹ nhưng không bị đứt lìa — ta nói $T$ **liên tục** tại $x = 50$.

Ngược lại, hãy nhìn vào **giá biên** (giá của kWh tiếp theo): trước mức $50\text{ kWh}$ nó bằng $2000\text{ đ}$, vừa bước qua $50\text{ kWh}$ nó nhảy vọt lên $2100\text{ đ}$ — có một bước nhảy **gián đoạn**.

**Câu hỏi:** Ở bài 01_01, ta nhấn mạnh rằng giới hạn $\lim_{x\to a} f(x)$ không quan tâm đến $f(a)$. Nhưng trong đời sống và kỹ thuật, ta thường muốn *không có bất ngờ tại $x = a$*: thay đổi nhỏ ở đầu vào chỉ gây thay đổi nhỏ ở đầu ra. Làm sao phát biểu chặt chẽ tính chất "không đứt gãy" này và phân loại các kiểu đứt gãy có thể xảy ra?

## 2. Trực giác hình học: "Không đứt gãy" và sự ăn khớp tại điểm $a$

![Ba loại điểm gián đoạn]({{ site.baseurl }}/img/chapter01/01_05_discontinuities.svg)
*Ba dạng gián đoạn thường gặp: (1) khử được, (2) bước nhảy và (3) vô cực.*

Trực giác phổ thông thường ví hàm liên tục trên một khoảng như đường cong **"vẽ một nét không nhấc bút khỏi giấy"**. Hình ảnh này rất tốt cho các hàm sơ cấp thường gặp, nhưng để dùng được cho mọi hàm (kể cả những hàm dao động nhanh), ta cần liên kết nó với khái niệm giới hạn:

- $\lim_{x\to a} f(x)$ là độ cao mà đồ thị **hứa hẹn** sẽ tới khi đi từ hai phía lại gần $a$.
- $f(a)$ là độ cao **thực tế** của điểm nằm ngay tại $x = a$.

Hàm số liên tục tại $a$ đơn giản là khi **lời hứa khớp đúng với thực tế**: không có lỗ thủng, không có bước nhảy, không có tiệm cận đứng hay dao động hỗn loạn.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Liên tục).** Hàm $f$ *liên tục tại* $a$ nếu ba điều kiện cùng thoả:

1. $f(a)$ xác định;
2. $\lim_{x\to a}f(x)$ tồn tại;
3. $\lim_{x\to a}f(x)=f(a)$.

Dạng $\varepsilon$–$\delta$: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-f(a)\rvert<\varepsilon$. Hàm *liên tục phải* tại $a$ nếu $\lim_{x\to a^+}f(x)=f(a)$, *liên tục trái* nếu $\lim_{x\to a^-}f(x)=f(a)$. Hàm liên tục trên khoảng nếu liên tục tại mọi điểm của khoảng (tại đầu mút đoạn thì xét liên tục một phía).
</div>

So với định nghĩa giới hạn (bài 01_02), chỉ khác ở hai chỗ: $L$ được thay bằng $f(a)$ và bỏ điều kiện $x\ne a$ (vì tại $x = a$, $\lvert f(a) - f(a)\rvert = 0 < \varepsilon$ luôn đúng).

### Video ngắn: Hàm liên tục và phân loại ba kiểu điểm gián đoạn

{% include reel.html src="calc-0105-continuity-discontinuities.mp4" caption="Biểu giá điện bậc thang, đẩy dấu lim vào hàm liên tục, phân biệt gián đoạn khử được, loại một và loại hai." %}

{% include reel.html src="calc-0105-discontinuity-types.mp4" caption="Phân loại nhanh 3 kiểu gián đoạn (bỏ được, bước nhảy, vô cực), cách vá lỗ hổng và bài toán tìm tham số k để hàm chia nhánh liên tục (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 3. Tính chất bảo toàn liên tục và bản chất "đưa giới hạn vào trong hàm"

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phép toán với hàm liên tục).** Nếu $f,g$ liên tục tại $a$ thì $f\pm g$, $fg$ liên tục tại $a$, và $f/g$ liên tục tại $a$ nếu $g(a)\ne0$.
</div>

Định lý 1 suy ra ngay từ quy tắc tính giới hạn (bài 01_03).

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hàm hợp).** Nếu $g$ liên tục tại $a$ và $f$ liên tục tại $g(a)$ thì $f\circ g$ liên tục tại $a$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho $\varepsilon>0$. Vì $f$ liên tục tại $b=g(a)$, có $\eta>0$ để $\lvert y-b\rvert<\eta\Rightarrow\lvert f(y)-f(b)\rvert<\varepsilon$. Vì $g$ liên tục tại $a$, với chính $\eta$ đó có $\delta>0$ để $\lvert x-a\rvert<\delta\Rightarrow\lvert g(x)-b\rvert<\eta$. Ghép lại: $\lvert x-a\rvert<\delta\Rightarrow\lvert f(g(x))-f(g(a))\rvert<\varepsilon$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Mọi hàm sơ cấp liên tục tại mọi điểm thuộc miền xác định của nó.
</div>

Ta chấp nhận Định lý 3 không chứng minh đầy đủ: với $\sin$, dùng $\lvert\sin x-\sin a\rvert=2\left\lvert\cos\tfrac{x+a}{2}\sin\tfrac{x-a}{2}\right\rvert\le\lvert x-a\rvert$; với $e^x$ và $\ln$, dùng tính đơn điệu; các hàm còn lại có được bằng Định lý 1, 2 và việc hàm ngược của hàm liên tục đơn điệu cũng liên tục.

**Bản chất toán học ("Tại sao được đưa $\lim$ vào trong hàm liên tục?"):**
Nếu $f$ liên tục tại $L = \lim_{x\to a} g(x)$, thì chính lập luận của Định lý 2 cho thấy:

$$\lim_{x\to a} f\big(g(x)\big) = f\!\left(\lim_{x\to a} g(x)\right).$$

Nhờ quy tắc này, ta có thể "đẩy" ký hiệu $\lim$ xuyên qua các hàm liên tục như $\sqrt{\cdot}$, $\ln(\cdot)$, $\exp(\cdot)$, $\sin(\cdot)$ để tính giới hạn phức tạp chỉ trong một bước.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\lim_{x\to0}\sqrt{\dfrac{\sin x}{x}+3}$.

Hàm $u\mapsto\sqrt{u+3}$ liên tục tại $u=1$, và $\tfrac{\sin x}{x}\to1$. Theo lập luận trên, giới hạn bằng $\sqrt{1+3}=2$. Đây cũng là quy tắc đã dùng ở bài 01_04 với $\ln$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tìm $a$ để hàm sau liên tục trên $\mathbb{R}$:

$$f(x)=\begin{cases}\dfrac{x^2-4}{x-2}, & x\ne2,\\ a, & x=2.\end{cases}$$

Với $x\ne2$, $f(x)=x+2$ liên tục. Tại $x=2$: $\lim_{x\to2}f(x)=4$. Cần $a=f(2)=4$.

Tương tự, tiền điện $T$ ở đầu bài liên tục tại $50$ vì $\lim_{x\to50^-}T=2000\cdot50=100\,000$ và $\lim_{x\to50^+}T=100\,000+0=100\,000=T(50)$.
</div>

## 4. Khám phá và phân loại các điểm gián đoạn

Khi một hàm không liên tục tại $a$, mức độ "hỏng" của nó không giống nhau: có chỗ chỉ bị thủng một chấm nhỏ (vá lại được ngay), có chỗ đứt gãy thành hai bậc, lại có chỗ vỡ tan tành ra vô cực.

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Nhận diện các kiểu đứt gãy tại $x = 0$).** Quan sát hành vi của $4$ hàm số sau quanh điểm $x = 0$:

| Hàm số | $\lim_{x\to 0^-} f(x)$ | $\lim_{x\to 0^+} f(x)$ | $f(0)$ | Có thể "vá" bằng cách đổi $f(0)$? |
|---|---|---|---|---|
| $f_1(x) = \dfrac{\sin x}{x}$ | $1$ | $1$ | Không xác định | ? |
| $f_2(x) = \dfrac{\lvert x\rvert}{x}$ | $-1$ | $1$ | Không xác định | ? |
| $f_3(x) = \dfrac{1}{1 + e^{1/x}}$ | $1$ | $0$ | Không xác định | ? |
| $f_4(x) = \sin\dfrac{1}{x}$ | Không tồn tại | Không tồn tại | Không xác định | ? |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Hàm nào chỉ cần gán thêm một giá trị $f(0)$ hợp lý là trở thành hàm liên tục?
2. Hai hàm $f_2$ và $f_3$ có điểm chung gì dù hình dạng đồ thị khác nhau?
3. Vì sao dù chọn $f_4(0)$ bằng bất kỳ số nào, $f_4$ vẫn không thể liên tục tại $0$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Chỉ có $f_1(x) = \frac{\sin x}{x}$: hai phía cùng tiến tới $1$, nên chỉ cần đặt $f_1(0) = 1$ là "vá" xong lỗ thủng!
2. Cả $f_2$ và $f_3$ đều có **hai giới hạn một phía tồn tại hữu hạn nhưng khác nhau** (đều tạo bước nhảy hữu hạn tại $0$, không thể vá bằng một điểm).
3. Vì hai giới hạn một phía của $f_4$ thậm chí không tồn tại (dao động mãi trong $[-1, 1]$), nên không có giá trị $f_4(0)$ nào khớp được với lân cận.

</details>
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Các loại gián đoạn).** Giả sử $f$ không liên tục tại $a$ (nhưng xác định ở gần $a$).

- $a$ là điểm gián đoạn *khử được* nếu $\lim_{x\to a}f(x)$ tồn tại (hữu hạn) nhưng khác $f(a)$ hoặc $f(a)$ không xác định.
- $a$ là điểm gián đoạn *loại một* nếu hai giới hạn một phía tồn tại hữu hạn nhưng khác nhau. Hiệu $f(a^+)-f(a^-)$ là *bước nhảy*.
- Các trường hợp còn lại (ít nhất một giới hạn một phía không tồn tại hoặc vô hạn) là gián đoạn *loại hai*.
</div>

Một số sách gộp điểm khử được vào loại một, vì ở đó hai giới hạn một phía cũng tồn tại hữu hạn.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Phân loại điểm gián đoạn tại $x=0$ (và tại số nguyên $n$ với hàm phần nguyên).

1. $f(x)=\dfrac{\sin x}{x}$: giới hạn bằng $1$, $f(0)$ không xác định. Khử được: đặt $f(0)=1$ thì hàm liên tục.
2. $f(x)=\dfrac{\lvert x\rvert}{x}$: $f(0^+)=1$, $f(0^-)=-1$. Loại một, bước nhảy $2$.
3. $f(x)=\dfrac{1}{x}$: $f(0^+)=+\infty$. Loại hai.
4. $f(x)=\sin\dfrac{1}{x}$: không có giới hạn một phía nào (dao động). Loại hai.
5. $f(x)=\lfloor x\rfloor$ (phần nguyên) tại mọi số nguyên $n$: $f(n^-)=n-1$, $f(n^+)=n=f(n)$. Loại một, liên tục phải.
</div>

## 5. Minh hoạ tương tác

Hãy chọn hàm bậc thang hoặc hàm có lỗ thủng trong công cụ $\varepsilon$–$\delta$ dưới đây để trực tiếp thấy tại sao không tồn tại $\delta > 0$ tại điểm gián đoạn:

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta.html" title="Liên tục theo ε–δ" description="Chọn hàm bậc thang để thấy tại điểm gián đoạn không có δ nào." height="760px" %}

## 6. Ứng dụng

### Nhóm A – Kinh tế: Tính công bằng của biểu giá bậc thang
Tiền điện $T(x)$ ở mục 1 liên tục tại $x = 50$, nhưng giá biên (giá của kWh tiếp theo) có gián đoạn loại một tại $50\text{ kWh}$ với bước nhảy $100\text{ đ/kWh}$. Ngược lại, nếu một biểu giá tính *toàn bộ* lượng điện tiêu thụ theo giá của bậc cao nhất đạt tới, thì $T(x)$ sẽ nhảy từ $100\,000\text{ đ}$ lên $50\cdot2100=105\,000\text{ đ}$ ngay khi vừa vượt $50\text{ kWh}$. Khi đó dùng thêm $0{,}1\text{ kWh}$ làm tiền điện tăng vọt gần $5000\text{ đ}$! Tính liên tục của $T(x)$ chính là điều kiện toán học bảo đảm biểu giá bậc thang công bằng.

### Nhóm B – Học máy: Vì sao phải bỏ hàm kích hoạt bậc thang?
Mạng nơ-ron nhân tạo đầu tiên (perceptron) dùng hàm kích hoạt bậc thang $H(x)=1$ khi $x\ge0$ và $0$ khi $x<0$, có gián đoạn loại một tại $0$. Thuật toán huấn luyện bằng hạ gradient (gradient descent) đòi hỏi một thay đổi nhỏ ở trọng số phải tạo ra thay đổi nhỏ ở đầu ra (tức là cần tính liên tục và trơn), nên các mô hình hiện đại thay $H$ bằng hàm sigmoid liên tục (bài 00_03) hoặc ReLU liên tục.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá & Mở rộng.

**Tầng 1 – Tính toán (Computational).**

1. Hàm $f(x)=\dfrac{x^2-x}{x}$ gián đoạn ở đâu, thuộc loại nào?
2. Tìm $a$ để $f(x)=\begin{cases}ax+1, & x<1\\\\ x^2+2, & x\ge1\end{cases}$ liên tục tại $1$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Tại $x=0$, khử được (giới hạn bằng $-1$).
2. $a+1=3$, $a=2$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Phân loại điểm gián đoạn của $f(x)=\dfrac{1}{1+e^{1/x}}$ tại $x=0$.
4. Tìm $a,b$ để $f(x)=\begin{cases}x+a, & x<0\\\\ \cos x, & 0\le x\le\pi\\\\ bx, & x>\pi\end{cases}$ liên tục trên $\mathbb{R}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $x\to0^+$: $e^{1/x}\to\infty$, $f\to0$. $x\to0^-$: $e^{1/x}\to0$, $f\to1$. Loại một, bước nhảy $-1$.
4. Tại $0$: $a=1$. Tại $\pi$: $b\pi=-1$, $b=-\tfrac{1}{\pi}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh hàm Dirichlet $D(x)=1$ khi $x$ hữu tỉ, $0$ khi $x$ vô tỉ, gián đoạn tại mọi điểm.
6. Chứng minh $g(x)=x\,D(x)$ chỉ liên tục tại đúng một điểm.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Mọi khoảng đều chứa cả số hữu tỉ và vô tỉ. Chọn $\varepsilon=\tfrac{1}{2}$: mọi $\delta$ đều có $x$ trong $(a-\delta,a+\delta)$ với $\lvert D(x)-D(a)\rvert=1$.
6. Tại $0$: $\lvert g(x)\rvert\le\lvert x\rvert$, chọn $\delta=\varepsilon$. Tại $a\ne0$: các điểm hữu tỉ gần $a$ cho giá trị gần $a$, các điểm vô tỉ cho $0$, nên không có giới hạn.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một sinh viên phát biểu: *"Hàm số $f(x) = \dfrac{1}{x}$ bị gián đoạn tại $x = 0$, nên nó không phải là hàm liên tục trên miền xác định của nó."* Nhận định này đúng hay sai theo Định lý 3?
8. *(Phản biện hàm hợp)* Nếu $f$ và $g$ đều **gián đoạn** tại $0$, liệu hàm hợp $f(g(x))$ hay tổng $f(x) + g(x)$ có bắt buộc phải gián đoạn tại $0$ không? Hãy cho ví dụ minh hoạ.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. **Sai!** Miền xác định của $f(x) = \frac{1}{x}$ là $\mathbb{R}\setminus\lbrace 0\rbrace$, không chứa $x = 0$. Trên miền xác định $\mathbb{R}\setminus\lbrace 0\rbrace$, $f(x)$ liên tục tại mọi điểm (đúng như Định lý 3 khẳng định). Điểm $x = 0$ là điểm gián đoạn loại hai vì $f$ xác định ở lân cận $0$ nhưng không xác định tại $0$.
8. **Không bắt buộc!** Chẳng hạn lấy $f(x) = D(x)$ (hàm Dirichlet) và $g(x) = -D(x)$: cả hai đều gián đoạn tại mọi điểm, nhưng $f(x)+g(x) \equiv 0$ liên tục trên toàn $\mathbb{R}$. Tương tự, với $f(x) = \operatorname{sgn}(x)$ và $g(x) = x^2$ (liên tục) thì $f(g(x)) = 1$ với $x\ne 0$ và $0$ tại $0$ (vẫn gián đoạn khử được), còn nếu lấy $h(x) = \operatorname{sgn}(x)$ thì $h(h(x)) = \operatorname{sgn}(x)$ (vẫn gián đoạn), nhưng $f(x) = x^2$ không gián đoạn; lấy $f(x) = 1$ ($x \ne 0$), $f(0) = 0$ (gián đoạn tại $0$) và $g(x) = 1 + x^2$ ($g(0)=1$, nhưng nếu lấy $g(x)=1$ thì $g$ liên tục; lấy $g(x) = 1$ với $x\ne 0$ và $g(0)=2$ thì $f(g(x)) \equiv 1$ liên tục tại $0$!).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Hàm Thomae — "hạt mưa")* Xét hàm số $T(x) = 0$ nếu $x$ vô tỉ, và $T(p/q) = \dfrac{1}{q}$ nếu $x = p/q$ là phân số tối giản ($q > 0$, riêng $T(0) = 1$). Hãy khám phá xem $T(x)$ liên tục tại những điểm nào và gián đoạn tại những điểm nào trên $(0, 1)$!
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Kết quả gây kinh ngạc: $T(x)$ **gián đoạn tại mọi số hữu tỉ** (vì quanh $p/q$ luôn có số vô tỉ cho giá trị $0$), nhưng lại **liên tục tại mọi số vô tỉ**! Lý do: với mọi $\varepsilon > 0$, chỉ có *hữu hạn* phân số tối giản có mẫu $q \le 1/\varepsilon$ trong $(0, 1)$. Quanh một số vô tỉ $a$, ta luôn chọn được $\delta > 0$ đủ nhỏ sao cho khoảng $(a-\delta, a+\delta)$ tránh hết các phân số có mẫu nhỏ đó; mọi điểm còn lại đều có $T(x) < \varepsilon$.
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm $a, b$ để hàm $f(x) = \begin{cases} \dfrac{\sin ax}{x}, & x < 0 \\\\ 2, & x = 0 \\\\ b\cos x + 1, & x > 0 \end{cases}$ liên tục tại $x = 0$.
8. Tìm và phân loại tất cả các điểm gián đoạn của hàm số $f(x) = \dfrac{x - 2}{x^2 - 4}$.
9. Phân loại điểm gián đoạn tại $x = 0$ của hàm số $f(x) = \arctan\dfrac{1}{x}$.
10. Cho $f(x) = x\left\lfloor\dfrac{1}{x}\right\rfloor$ với $x \ne 0$ ($\lfloor u\rfloor$ là phần nguyên của $u$). Tìm $\lim_{x\to 0} f(x)$ và cho biết có thể bổ sung giá trị $f(0)$ để $f$ liên tục tại $0$ không.
11. Hàm $f(x) = \sin\dfrac{1}{x}$ ($x \ne 0$), $f(0) = 0$ có điểm gián đoạn thuộc loại nào tại $x = 0$? Giải thích.
12. Chứng minh: nếu $f$ liên tục tại $a$ thì $\lvert f\rvert$ liên tục tại $a$. Cho phản ví dụ chứng tỏ điều ngược lại sai.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\lim_{x\to 0^-} f(x) = a$, $f(0) = 2$, $\lim_{x\to 0^+} f(x) = b + 1$. Cần $a = 2$ và $b = 1$.
8. Tại $x = 2$: $\lim_{x\to 2} f(x) = \tfrac{1}{4}$ (gián đoạn khử được). Tại $x = -2$: $\lim_{x\to -2^\pm} f(x) = \mp\infty$ (gián đoạn loại hai).
9. $\lim_{x\to 0^+} f(x) = \tfrac{\pi}{2}$, $\lim_{x\to 0^-} f(x) = -\tfrac{\pi}{2}$: gián đoạn loại một (nhảy), bước nhảy bằng $\pi$.
10. Từ $\tfrac{1}{x} - 1 < \lfloor \tfrac{1}{x}\rfloor \le \tfrac{1}{x}$ suy ra $1 - x < f(x) \le 1$ (khi $x > 0$) và $1 \le f(x) < 1 - x$ (khi $x < 0$). Theo định lý kẹp, $\lim_{x\to 0} f(x) = 1$, nên đặt $f(0) = 1$ thì $f$ liên tục tại $0$.
11. Gián đoạn loại hai, vì cả hai giới hạn một phía khi $x \to 0^\pm$ đều không tồn tại (hàm dao động trong $[-1, 1]$).
12. $\big\lvert\lvert f(x)\rvert - \lvert f(a)\rvert\big\rvert \le \lvert f(x) - f(a)\rvert \to 0$. Ngược lại sai: xét $f(x) = 1$ ($x \ge 0$), $f(x) = -1$ ($x < 0$) thì $\lvert f\rvert \equiv 1$ liên tục tại $0$ nhưng $f$ gián đoạn tại $0$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Ba điều kiện liên tục tại $a$:** $f(a)$ xác định, $\lim_{x\to a}f(x)$ tồn tại, và $\lim_{x\to a}f(x)=f(a)$.
- **Bảo toàn liên tục:** Tổng, tích, thương (mẫu khác $0$), hàm hợp của hàm liên tục đều liên tục. Hàm sơ cấp liên tục trên miền xác định của nó, cho phép tính giới hạn bằng cách đưa $\lim$ vào trong hàm.
- **Ba loại gián đoạn:** *Khử được* (giới hạn tồn tại hữu hạn nhưng khác $f(a)$ hoặc thiếu $f(a)$); *Loại một* (hai giới hạn một phía hữu hạn và khác nhau, tạo bước nhảy); *Loại hai* (ít nhất một phía vô cực hoặc dao động không có giới hạn).
</div>
