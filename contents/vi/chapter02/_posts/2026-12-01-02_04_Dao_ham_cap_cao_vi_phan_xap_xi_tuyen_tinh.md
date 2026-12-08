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

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính đạo hàm cấp hai, cấp $n$ của các hàm thường gặp và dùng công thức Leibniz cho tích;
- phát biểu và chứng minh: khả vi tại $a$ tương đương với $f(a+h)=f(a)+Ah+o(h)$;
- dùng xấp xỉ tuyến tính để tính gần đúng và ước lượng sai số;
- dùng vi phân để lan truyền sai số đo trong vật lý.

</div>

## Vì sao cần bài này

Đo bán kính một quả cầu được $r=10$ cm, sai số $\pm0{,}05$ cm. Thể tích $V=\tfrac43\pi r^3\approx4189$ cm³ sai bao nhiêu? Tính $V(10{,}05)-V(10)$ cũng được, nhưng nếu công thức phức tạp hơn và có nhiều đại lượng đo thì không thực tế. Vi phân cho câu trả lời trong một dòng: $dV=4\pi r^2\,dr\approx62{,}8$ cm³, tức khoảng $1{,}5\%$.

## Đạo hàm cấp cao

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** Nếu $f\'$ khả vi thì đạo hàm của nó là *đạo hàm cấp hai* $f\'\'=(f\')\'$. Tổng quát, $f^{(n)}=(f^{(n-1)})\'$. Ký hiệu Leibniz: $\dfrac{d^ny}{dx^n}$.
</div>

Trong vật lý, $s\'\'$ là gia tốc. Trong hình học (chương 3), dấu của $f\'\'$ cho biết đồ thị lồi hay lõm.

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $(\sin x)^{(n)}=\sin\left(x+\tfrac{n\pi}2\right)$: mỗi lần đạo hàm, đồ thị dịch trái $\tfrac\pi2$. Kiểm tra $n=1$: $\sin(x+\tfrac\pi2)=\cos x$.
- $\left(\dfrac1{1+x}\right)^{(n)}=\dfrac{(-1)^nn!}{(1+x)^{n+1}}$. Kiểm tra $n=2$: $\left(-\tfrac1{(1+x)^2}\right)\'=\tfrac{2}{(1+x)^3}$.
- $(e^{ax})^{(n)}=a^ne^{ax}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức Leibniz).** Nếu $u,v$ có đạo hàm đến cấp $n$ thì

$$(uv)^{(n)}=\sum_{k=0}^n\binom nk u^{(k)}v^{(n-k)} .$$

</div>

Chứng minh bằng quy nạp theo $n$, giống chứng minh nhị thức Newton, dùng $\binom nk+\binom n{k-1}=\binom{n+1}k$.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tính $(x^2e^x)^{(10)}$. Với $u=x^2$ chỉ có ba đạo hàm khác 0: $u=x^2$, $u\'=2x$, $u\'\'=2$. Vậy

$$(x^2e^x)^{(10)}=x^2e^x+10\cdot2x\,e^x+45\cdot2\,e^x=(x^2+20x+90)e^x .$$

</div>

## Xấp xỉ tuyến tính và vi phân

<div class="textbook-theorem" markdown="1">
**Định lý 2.** $f$ khả vi tại $a$ khi và chỉ khi có số $A$ sao cho

$$f(a+h)=f(a)+Ah+o(h)\quad(h\to0),$$

và khi đó $A=f\'(a)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $f$ khả vi, đặt $r(h)=f(a+h)-f(a)-f\'(a)h$. Khi đó $\dfrac{r(h)}h=\dfrac{f(a+h)-f(a)}h-f\'(a)\to0$, tức $r(h)=o(h)$. Ngược lại, nếu $f(a+h)=f(a)+Ah+r(h)$ với $r(h)/h\to0$ thì $\dfrac{f(a+h)-f(a)}h=A+\dfrac{r(h)}h\to A$, nên $f\'(a)=A$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Vi phân, xấp xỉ tuyến tính).** *Vi phân* của $f$ tại $x$ ứng với số gia $dx$ là $dy=f\'(x)\,dx$. Hàm $L(x)=f(a)+f\'(a)(x-a)$ là *xấp xỉ tuyến tính* của $f$ tại $a$; đồ thị của nó là tiếp tuyến.
</div>

Định lý 2 nói: số gia thật $\Delta y=f(a+h)-f(a)$ và vi phân $dy=f\'(a)h$ chỉ khác nhau một VCB bậc cao hơn $h$. Chương 8 sẽ cho sai số cụ thể: nếu $f\'\'$ tồn tại thì sai số xấp xỉ $\tfrac12f\'\'(\xi)h^2$.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Tính gần đúng $\sqrt{4{,}1}$.

$f(x)=\sqrt x$, $a=4$, $h=0{,}1$, $f\'(4)=\tfrac14$. Vậy $\sqrt{4{,}1}\approx2+\tfrac{0{,}1}4=2{,}025$. Giá trị đúng $2{,}024846$, sai số $0{,}000154$. Dự đoán sai số: $\tfrac12\lvert f\'\'(4)\rvert h^2=\tfrac12\cdot\tfrac1{32}\cdot0{,}01\approx0{,}000156$, rất khớp.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Tính gần đúng $\sin31^\circ$.

$31^\circ=\tfrac\pi6+\tfrac{\pi}{180}$. Với $f=\sin$, $a=\tfrac\pi6$, $h=\tfrac\pi{180}\approx0{,}017453$: $\sin31^\circ\approx\tfrac12+\tfrac{\sqrt3}2\cdot0{,}017453\approx0{,}51511$. Giá trị đúng $0{,}51504$.
</div>

## Ứng dụng

**Vật lý: lan truyền sai số.** Với $V=\tfrac43\pi r^3$: $dV=4\pi r^2dr=4\pi\cdot100\cdot0{,}05\approx62{,}8$ cm³. Sai số tương đối $\dfrac{dV}V=3\dfrac{dr}r=3\cdot0{,}5\%=1{,}5\%$. Quy tắc chung: với $y=Cx^n$, sai số tương đối của $y$ gấp $\lvert n\rvert$ lần sai số tương đối của $x$. Khi đo $g$ bằng con lắc, $g=\tfrac{4\pi^2L}{T^2}$, sai số 1% của chu kỳ $T$ gây sai số 2% của $g$, nên phải đo $T$ cẩn thận hơn đo $L$.

**Học máy: vì sao gradient descent đi xuống.** Theo xấp xỉ tuyến tính, $f(x-\eta f\'(x))\approx f(x)-\eta f\'(x)^2$. Nếu $f\'(x)\ne0$ và $\eta>0$ đủ nhỏ thì vế phải nhỏ hơn $f(x)$: mỗi bước làm hàm mất mát giảm. "Đủ nhỏ" là để phần $o(h)$ bị bỏ qua không lấn át, đúng như phản ví dụ $\eta=1{,}5$ ở bài 00_04.

## Bài tập

**Mức cơ bản.**

1. Tính $f\'\'$ của $f(x)=x\ln x$ và $f(x)=e^{-x^2}$.
2. Tính gần đúng $\sqrt[3]{8{,}06}$ và $\ln(1{,}02)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\tfrac1x$; $(4x^2-2)e^{-x^2}$.
2. $2+\tfrac{0{,}06}{12}=2{,}005$; $\ln(1{,}02)\approx0{,}02$ (đúng $0{,}0198$).

</details>

**Mức vận dụng.**

3. Tìm công thức $(\ln x)^{(n)}$.
4. Cạnh hình lập phương đo được 5 cm với sai số 0,1 mm. Ước lượng sai số tuyệt đối và tương đối của thể tích.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\dfrac{(-1)^{n-1}(n-1)!}{x^n}$.
4. $dV=3\cdot25\cdot0{,}01=0{,}75$ cm³; tương đối $3\cdot0{,}2\%=0{,}6\%$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Dùng công thức Leibniz tính $(x^3\sin x)^{(20)}$ tại $x=0$.
6. Chứng minh nếu $f\'\'$ liên tục gần $a$ thì $\lim_{h\to0}\dfrac{f(a+h)-2f(a)+f(a-h)}{h^2}=f\'\'(a)$. Công thức này dùng để tính đạo hàm cấp hai bằng số.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Chỉ số hạng $k=3$ khác 0 tại $x=0$: $\binom{20}{3}\cdot6\cdot(\sin)^{(17)}(0)=1140\cdot6\cdot\sin\tfrac{17\pi}2=6840$.
6. Dùng quy tắc L'Hôpital (bài 02_06) hai lần theo $h$, hoặc khai triển Taylor ở chương 8.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm công thức đạo hàm cấp $n$ của $y = \dfrac{1}{x^2 - 1}$.
8. Tìm công thức đạo hàm cấp $n$ ($n \ge 1$) của $y = \sin^2 x$.
9. Dùng công thức Leibniz tìm đạo hàm cấp $n$ của $y = (x^2 + 1)e^{2x}$.
10. Dùng vi phân tính gần đúng $\tan 46^\circ$ (lấy $\pi \approx 3{,}1416$).
11. Chu kỳ con lắc đơn là $T = 2\pi\sqrt{\dfrac{l}{g}}$. Nếu chiều dài $l$ tăng $2\%$ (giữ $g$ cố định), chu kỳ $T$ tăng xấp xỉ bao nhiêu phần trăm?
12. Cho $y = \arcsin x$ ($\lvert x\rvert < 1$). Chứng minh hệ thức $(1 - x^2)y\'\' - x y\' = 0$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Tách $y = \tfrac{1}{2}\left(\tfrac{1}{x-1} - \tfrac{1}{x+1}\right)$, suy ra $y^{(n)} = \dfrac{(-1)^n n!}{2}\left(\dfrac{1}{(x - 1)^{n+1}} - \dfrac{1}{(x + 1)^{n+1}}\right)$.
8. Dùng $\sin^2 x = \tfrac{1 - \cos 2x}{2}$: $y^{(n)} = -2^{n-1}\cos\left(2x + \dfrac{n\pi}{2}\right)$.
9. $y^{(n)} = (x^2+1)2^n e^{2x} + n(2x)2^{n-1}e^{2x} + \tfrac{n(n-1)}{2}\cdot 2\cdot 2^{n-2}e^{2x} = 2^{n-2}(4x^2 + 4nx + n^2 - n + 4)e^{2x}$.
10. Đặt $x_0 = \tfrac{\pi}{4}$, $\Delta x = \tfrac{\pi}{180}$. Vì $(\tan x)\'|_{x_0} = 2$, $\tan 46^\circ \approx 1 + 2\cdot\tfrac{\pi}{180} \approx 1{,}0349$.
11. Lấy vi phân logarit: $\dfrac{dT}{T} = \dfrac{1}{2}\dfrac{dl}{l} = \dfrac{1}{2}\cdot 2\% = 1\%$.
12. $y\' = (1-x^2)^{-1/2}$, $y\'\' = x(1-x^2)^{-3/2}$, nhân $(1-x^2)$ vào $y\'\'$ được $x(1-x^2)^{-1/2} = xy\'$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $f\'\'=(f\')\'$; $(\sin x)^{(n)}=\sin(x+\tfrac{n\pi}2)$; công thức Leibniz cho $(uv)^{(n)}$.
- Khả vi tại $a$ tương đương $f(a+h)=f(a)+f\'(a)h+o(h)$.
- Vi phân $dy=f\'(x)dx$; xấp xỉ $f(a+h)\approx f(a)+f\'(a)h$, sai số cỡ $\tfrac12f\'\'h^2$.
- Với $y=Cx^n$: sai số tương đối của $y$ bằng $\lvert n\rvert$ lần sai số tương đối của $x$.
</div>
