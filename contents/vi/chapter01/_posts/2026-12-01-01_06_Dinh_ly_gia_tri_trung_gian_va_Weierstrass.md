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

- phát biểu và chứng minh định lý giá trị trung gian bằng cận trên đúng;
- dùng định lý để chứng minh một phương trình có nghiệm và khoanh vùng nghiệm bằng phương pháp chia đôi;
- phát biểu định lý Weierstrass và chỉ ra vì sao cần giả thiết đoạn đóng, bị chặn;
- phân biệt liên tục và liên tục đều qua ví dụ $x^2$ trên $[0,1]$ và $\tfrac1x$ trên $(0,1]$.

</div>

## Vì sao cần bài này

Phương trình $x^3+x-1=0$ không có công thức nghiệm dễ nhớ. Nhưng $f(0)=-1<0$ và $f(1)=1>0$. Đồ thị của một hàm liên tục đi từ dưới trục hoành lên trên trục hoành thì phải cắt trục hoành ở đâu đó. Định lý giá trị trung gian biến ý trực giác này thành một khẳng định chắc chắn, và cho luôn một thuật toán tìm nghiệm với độ chính xác tuỳ ý.

## Định lý giá trị trung gian

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Giá trị trung gian).** Cho $f$ liên tục trên $[a,b]$ và $y$ là số nằm giữa $f(a)$ và $f(b)$. Khi đó tồn tại $c\in[a,b]$ sao cho $f(c)=y$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét trường hợp $f(a)<y<f(b)$ (các trường hợp khác tương tự hoặc hiển nhiên). Đặt $S=\lbrace x\in[a,b]\mid f(x)<y\rbrace $. Tập $S$ khác rỗng (chứa $a$) và bị chặn trên bởi $b$, nên theo tính đầy đủ của $\mathbb{R}$ có $c=\sup S\in[a,b]$.

- Giả sử $f(c)<y$. Khi đó $c\ne b$. Do $f$ liên tục tại $c$, có $\delta>0$ để $f(x)<y$ với mọi $x\in[c,c+\delta)\cap[a,b]$. Những điểm này thuộc $S$ và lớn hơn $c$, trái với $c=\sup S$.
- Giả sử $f(c)>y$. Khi đó $c\ne a$. Do liên tục, có $\delta>0$ để $f(x)>y$ với mọi $x\in(c-\delta,c]$. Vậy không điểm nào của $S$ nằm trong $(c-\delta,c]$, và mọi điểm của $S$ đều $\le c$, nên $c-\delta$ là một cận trên của $S$, nhỏ hơn $c$. Mâu thuẫn.

Vậy $f(c)=y$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1 (Bolzano).** Nếu $f$ liên tục trên $[a,b]$ và $f(a)f(b)<0$ thì phương trình $f(x)=0$ có nghiệm trong $(a,b)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phương pháp chia đôi).** Khoanh vùng nghiệm của $f(x)=x^3+x-1$ trên $[0,1]$.

Mỗi bước lấy trung điểm $c$, giữ nửa đoạn mà $f$ đổi dấu.

| bước | đoạn | $c$ | $f(c)$ |
|---|---|---|---|
| 1 | $[0;\,1]$ | 0,5 | $-0{,}375$ |
| 2 | $[0{,}5;\,1]$ | 0,75 | $0{,}171875$ |
| 3 | $[0{,}5;\,0{,}75]$ | 0,625 | $-0{,}130859$ |
| 4 | $[0{,}625;\,0{,}75]$ | 0,6875 | $0{,}012451$ |
| 5 | $[0{,}625;\,0{,}6875]$ | 0,65625 | $-0{,}061127$ |
| 6 | $[0{,}65625;\,0{,}6875]$ | 0,671875 | $-0{,}024830$ |

Sau 6 bước, nghiệm nằm trong $[0{,}671875;\,0{,}6875]$, độ dài $2^{-6}\approx0{,}0156$. Sau $n$ bước sai số không quá $2^{-n}$; muốn sai số dưới $10^{-6}$ cần $n=20$ bước. Nghiệm đúng là $x\approx0{,}682328$. Vì $f$ tăng ngặt nên đây là nghiệm duy nhất.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Chứng minh phương trình $\cos x=x$ có nghiệm trong $(0,1)$.

Đặt $g(x)=\cos x-x$, liên tục. $g(0)=1>0$, $g(1)=\cos1-1\approx-0{,}4597<0$. Theo Hệ quả 1 có nghiệm.
</div>

## Định lý Weierstrass

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Weierstrass).** Nếu $f$ liên tục trên đoạn $[a,b]$ thì $f$ bị chặn và đạt giá trị lớn nhất, giá trị nhỏ nhất trên đoạn đó: có $x_1,x_2\in[a,b]$ với $f(x_1)\le f(x)\le f(x_2)$ với mọi $x\in[a,b]$.
</div>

Chứng minh cần định lý Bolzano–Weierstrass về dãy con hội tụ, nên để đến chương 7. Ở đây quan trọng hơn là thấy mỗi giả thiết đều cần:

- *Khoảng mở:* $f(x)=x$ trên $(0,1)$ liên tục nhưng không đạt max hay min.
- *Không bị chặn:* $f(x)=x$ trên $[0,\infty)$ không có max.
- *Không liên tục:* $f(x)=\tfrac1x$ khi $x\in(0,1]$, $f(0)=0$: xác định trên $[0,1]$ nhưng không bị chặn.

Kết hợp hai định lý: ảnh của đoạn $[a,b]$ qua hàm liên tục là đoạn $[m,M]$, với $m,M$ là min và max.

## Liên tục đều

Trong định nghĩa liên tục tại $a$, số $\delta$ được phép phụ thuộc cả $\varepsilon$ và $a$. Với $f(x)=\tfrac1x$ trên $(0,1]$, càng gần 0 đồ thị càng dốc, nên $\delta$ phải càng nhỏ. Liên tục đều đòi một $\delta$ dùng chung cho mọi điểm.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Liên tục đều).** $f$ *liên tục đều* trên tập $I$ nếu

$$\forall\varepsilon>0\ \exists\delta>0\ \forall x,y\in I:\ \lvert x-y\rvert<\delta\Rightarrow\lvert f(x)-f(y)\rvert<\varepsilon .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.**

- $f(x)=x^2$ trên $[0,1]$: $\lvert x^2-y^2\rvert=\lvert x+y\rvert\,\lvert x-y\rvert\le2\lvert x-y\rvert$. Chọn $\delta=\tfrac\varepsilon2$, không phụ thuộc điểm. Liên tục đều.
- $f(x)=\tfrac1x$ trên $(0,1]$: lấy $x=\tfrac1n$, $y=\tfrac1{n+1}$. Khi đó $\lvert x-y\rvert=\tfrac1{n(n+1)}\to0$ nhưng $\lvert f(x)-f(y)\rvert=1$. Với $\varepsilon=1$, không $\delta$ nào dùng được cho mọi điểm. Liên tục nhưng không liên tục đều.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Cantor).** Hàm liên tục trên đoạn $[a,b]$ thì liên tục đều trên đoạn đó.
</div>

Định lý Cantor được chứng minh ở chương 7 và là lý do hàm liên tục trên đoạn thì khả tích (chương 4).

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta.html" title="Liên tục và liên tục đều" description="Chọn 1/x và xem δ lớn nhất sụt về 0 khi a tiến về 0 (đồ thị bên phải)." height="760px" %}

## Ứng dụng

**Tính toán: chia đôi là thuật toán tìm nghiệm chắc chắn nhất.** Hàm `bisect` trong các thư viện số (ví dụ `scipy.optimize.bisect`) làm đúng như Ví dụ 1. Nó chậm hơn phương pháp Newton (chương 3) nhưng luôn hội tụ khi $f$ liên tục và đổi dấu, nên thường dùng để khoanh vùng trước.

**Vật lý: hai điểm đối xứng có cùng nhiệt độ.** Trên một đường tròn quanh trái đất (ví dụ đường xích đạo), luôn có hai điểm đối xứng qua tâm có cùng nhiệt độ. Gọi $T(\theta)$ là nhiệt độ ở góc $\theta$, liên tục và tuần hoàn chu kỳ $2\pi$. Đặt $g(\theta)=T(\theta)-T(\theta+\pi)$. Khi đó $g(\pi)=T(\pi)-T(2\pi)=-g(0)$. Nếu $g(0)=0$ thì xong; nếu không, $g(0)$ và $g(\pi)$ trái dấu, theo Hệ quả 1 có $\theta$ với $g(\theta)=0$.

**Kinh tế: tối ưu có nghiệm.** Một hàm lợi nhuận liên tục theo sản lượng $q\in[0,q_{\max}]$ chắc chắn có mức sản lượng cho lợi nhuận lớn nhất (Định lý 2). Điều này cần thiết trước khi đi tìm nghiệm bằng đạo hàm ở chương 3.

## Bài tập

**Mức cơ bản.**

1. Chứng minh $x^5-3x+1=0$ có nghiệm trong $(0,1)$.
2. Hàm $f(x)=\tfrac1{x^2}$ trên $[-1,1]\setminus\lbrace 0\rbrace $ có max không? Vì sao không mâu thuẫn với Định lý 2?

<details markdown="1">
<summary>Đáp án</summary>

1. $f(0)=1>0$, $f(1)=-1<0$.
2. Không có max (không bị chặn). Miền không phải một đoạn và hàm không xác định tại 0.

</details>

**Mức vận dụng.**

3. Thực hiện 4 bước chia đôi cho $\cos x=x$ trên $[0,1]$. Nghiệm nằm trong đoạn nào?
4. Chứng minh mọi đa thức bậc lẻ có ít nhất một nghiệm thực.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Các trung điểm: 0,5 ($g>0$), 0,75 ($g<0$), 0,625 ($g>0$), 0,6875 ($g>0$). Nghiệm trong $[0{,}6875;\,0{,}75]$ (nghiệm đúng $\approx0{,}7391$).
4. Với $a_n>0$: $p(x)\to+\infty$ khi $x\to+\infty$ và $\to-\infty$ khi $x\to-\infty$. Chọn $b$ lớn với $p(b)>0$, $a$ nhỏ với $p(a)<0$, dùng Hệ quả 1.
{: start="3"}

</details>

**Mức nâng cao.**

5. Cho $f:[0,1]\to[0,1]$ liên tục. Chứng minh có $c$ với $f(c)=c$ (điểm bất động).
6. Chứng minh $f(x)=\sqrt x$ liên tục đều trên $[0,\infty)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Xét $g(x)=f(x)-x$: $g(0)=f(0)\ge0$, $g(1)=f(1)-1\le0$.
6. Chứng minh $\lvert\sqrt x-\sqrt y\rvert\le\sqrt{\lvert x-y\rvert}$ (bình phương hai vế, giả sử $x\ge y$). Chọn $\delta=\varepsilon^2$.
{: start="5"}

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
8. Tìm $a$ để hàm $f(x) = \begin{cases} \dfrac{\sin 3x}{x}, & x \ne 0 \\ a, & x = 0 \end{cases}$ liên tục tại $x = 0$.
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
- Định lý giá trị trung gian: hàm liên tục trên đoạn nhận mọi giá trị nằm giữa $f(a)$ và $f(b)$. Chứng minh dựa trên sup.
- Hệ quả: $f(a)f(b)<0$ thì có nghiệm trong $(a,b)$; chia đôi $n$ lần cho sai số $\le(b-a)2^{-n}$.
- Weierstrass: hàm liên tục trên đoạn đóng, bị chặn thì đạt max và min. Thiếu một giả thiết là có phản ví dụ.
- Liên tục đều: một $\delta$ chung cho mọi điểm. $\tfrac1x$ trên $(0,1]$ không liên tục đều; hàm liên tục trên đoạn thì liên tục đều (Cantor).
</div>
