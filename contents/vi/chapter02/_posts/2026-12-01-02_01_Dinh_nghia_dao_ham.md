---
layout: post
title: "Định nghĩa đạo hàm"
chapter: '02'
order: 1
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Đạo hàm là giới hạn của tỉ số sai phân: hệ số góc tiếp tuyến và tốc độ biến thiên tức thời; tính đạo hàm bằng định nghĩa; khả vi kéo theo liên tục."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính đạo hàm của $x^2$, $\tfrac1x$, $\sqrt x$ trực tiếp từ định nghĩa;
- viết phương trình tiếp tuyến của đồ thị tại một điểm;
- giải thích đạo hàm là tốc độ biến thiên tức thời trong vật lý và kinh tế;
- chứng minh hàm khả vi thì liên tục, và chỉ ra hàm liên tục nhưng không khả vi.

</div>

## Vì sao cần bài này

Bài 01_01 đã tính vận tốc tức thời của viên bi rơi: lấy vận tốc trung bình trên $[2,2+h]$ rồi cho $h\to0$, được 19,6 m/s. Cùng một phép tính cho ta hệ số góc của tiếp tuyến với đồ thị, chi phí biên của nhà máy, tốc độ phản ứng hoá học. Đạo hàm là tên chung của phép tính này.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đạo hàm).** Cho $f$ xác định trên một khoảng mở chứa $a$. Nếu giới hạn

$$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}$$

tồn tại (hữu hạn) thì ta nói $f$ *khả vi* tại $a$ và gọi $f\'(a)$ là *đạo hàm* của $f$ tại $a$. Tỉ số $\dfrac{f(a+h)-f(a)}h$ gọi là *tỉ số sai phân*. Nếu giới hạn chỉ lấy khi $h\to0^+$ (hoặc $h\to0^-$) thì ta có *đạo hàm phải* $f\'_+(a)$ (hoặc *đạo hàm trái* $f\'_-(a)$).
</div>

Viết $x=a+h$ ta được dạng tương đương $f\'(a)=\lim_{x\to a}\dfrac{f(x)-f(a)}{x-a}$. Ký hiệu khác: $\dfrac{df}{dx}(a)$, $\dfrac{dy}{dx}\Big\vert_{x=a}$.

**Ý nghĩa hình học.** Tỉ số sai phân là hệ số góc của cát tuyến qua $(a,f(a))$ và $(a+h,f(a+h))$. Khi $h\to0$, cát tuyến quay về *tiếp tuyến*, có phương trình

$$y=f(a)+f'(a)(x-a).$$

**Ý nghĩa vật lý.** Nếu $s(t)$ là vị trí thì $s\'(t)$ là vận tốc tức thời.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính đạo hàm của $f(x)=x^2$ tại điểm $x$ bất kỳ.

$$\frac{(x+h)^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h\ \xrightarrow{h\to0}\ 2x .$$

Vậy $(x^2)\'=2x$. Tiếp tuyến tại $(3,9)$: $y=9+6(x-3)=6x-9$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.**

- $f(x)=\dfrac1x$, $x\ne0$: $\dfrac{\frac1{x+h}-\frac1x}{h}=\dfrac{-h}{h\,x(x+h)}=\dfrac{-1}{x(x+h)}\to-\dfrac1{x^2}$.
- $f(x)=\sqrt x$, $x>0$: nhân liên hợp, $\dfrac{\sqrt{x+h}-\sqrt x}{h}=\dfrac{1}{\sqrt{x+h}+\sqrt x}\to\dfrac1{2\sqrt x}$.

Cả ba kết quả $x^2$, $x^{-1}$, $x^{1/2}$ đều khớp với công thức $(x^n)\'=nx^{n-1}$ sẽ chứng minh ở bài sau.
</div>

## Khả vi và liên tục

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f$ khả vi tại $a$ thì $f$ liên tục tại $a$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $h\ne0$, $f(a+h)-f(a)=\dfrac{f(a+h)-f(a)}h\cdot h$. Khi $h\to0$, thừa số đầu tiến tới $f\'(a)$, thừa số sau tiến tới $0$. Theo quy tắc tích, $f(a+h)-f(a)\to f\'(a)\cdot0=0$, tức $\lim_{h\to0}f(a+h)=f(a)$.
</div>

Chiều ngược lại sai.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $f(x)=\lvert x\rvert$ liên tục tại 0 nhưng không khả vi tại 0. Tỉ số sai phân là $\dfrac{\lvert h\rvert}h$, bằng $1$ khi $h>0$ và $-1$ khi $h<0$. Vậy $f\'_+(0)=1\ne f\'_-(0)=-1$. Đồ thị có một "góc" tại gốc toạ độ, không có tiếp tuyến duy nhất.
</div>

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter02/derivative-tangent.html" title="Cát tuyến, tiếp tuyến và đồ thị f′" description="Kéo h về 0 để cát tuyến thành tiếp tuyến; đồ thị dưới là f′." height="800px" %}

## Video ngắn

{% include reel.html src="secant-to-tangent.mp4" caption="Cát tuyến quay về tiếp tuyến khi h → 0, cùng lúc với đồng hồ tốc độ của một xe chạy s = 1.5t²; tính giới hạn bằng đại số ((6h + 1.5h²)/h = 6 + 1.5h → 6), xe phanh s = 12t − 1.5t² với tiếp tuyến nằm ngang khi dừng, góc nhọn s = 6 + 6|t − 2| không có đạo hàm, và bảng số cùng mẹo hiệu đối xứng (video không lời, khoảng 3 phút 11 giây)." %}

## Ứng dụng

**Kinh tế: chi phí biên.** Chi phí sản xuất $q$ sản phẩm là $C(q)=0{,}01q^2+5q+100$ (nghìn đồng). Chi phí biên $C\'(q)=0{,}02q+5$. Tại $q=100$: $C\'(100)=7$. Chi phí thật để làm thêm sản phẩm thứ 101 là $C(101)-C(100)=7{,}01$. Đạo hàm cho một xấp xỉ rất sát mà không phải tính hai giá trị.

**Học máy: đạo hàm số.** Khi không có công thức, người ta xấp xỉ $f\'(a)$ bằng sai phân. Với $f(x)=e^x$, $a=0$, $h=0{,}1$ (đạo hàm đúng bằng 1):

- sai phân tiến $\dfrac{f(h)-f(0)}h\approx1{,}05171$, sai số khoảng $0{,}05$, cỡ $h$;
- sai phân trung tâm $\dfrac{f(h)-f(-h)}{2h}\approx1{,}001668$, sai số khoảng $0{,}0017$, cỡ $h^2$.

Thư viện học sâu dùng sai phân trung tâm để kiểm tra lại gradient tính bằng lan truyền ngược (gradient checking).

## Bài tập

**Mức cơ bản.**

1. Dùng định nghĩa tính đạo hàm của $f(x)=3x^2-x$.
2. Viết phương trình tiếp tuyến của $y=x^3$ tại $x=1$ (dùng $(x^3)\'=3x^2$).

<details markdown="1">
<summary>Đáp án</summary>

1. $\dfrac{3(x+h)^2-(x+h)-3x^2+x}{h}=6x+3h-1\to6x-1$.
2. $y=1+3(x-1)=3x-2$.

</details>

**Mức vận dụng.**

3. Dùng định nghĩa tính đạo hàm của $f(x)=\dfrac1{x+2}$.
4. Hàm $f(x)=x\lvert x\rvert$ có khả vi tại 0 không?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $-\dfrac1{(x+2)^2}$.
4. Có: $\dfrac{h\lvert h\rvert}{h}=\lvert h\rvert\to0$, nên $f\'(0)=0$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Cho $f(x)=x^2\sin\tfrac1x$ khi $x\ne0$, $f(0)=0$. Chứng minh $f\'(0)=0$, nhưng $f\'$ không liên tục tại 0.
6. Chứng minh: nếu $f$ khả vi tại $a$ thì $\lim_{h\to0}\dfrac{f(a+h)-f(a-h)}{2h}=f\'(a)$. Điều ngược lại có đúng không?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\dfrac{f(h)}h=h\sin\tfrac1h\to0$ (kẹp). Với $x\ne0$: $f\'(x)=2x\sin\tfrac1x-\cos\tfrac1x$, số hạng $\cos\tfrac1x$ không có giới hạn.
6. Tách thành trung bình của $\dfrac{f(a+h)-f(a)}h$ và $\dfrac{f(a-h)-f(a)}{-h}$. Ngược lại sai: $\lvert x\rvert$ tại 0 cho giới hạn 0 nhưng không khả vi.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Dùng định nghĩa đạo hàm tính $f\'(x)$ của $f(x) = \sqrt{2x + 1}$ với $x > -\dfrac{1}{2}$.
8. Xét tính liên tục và khả vi tại $x = 0$ của $f(x) = \lvert x\rvert(x - 1)$.
9. Tìm $a, b$ để hàm $f(x) = \begin{cases} x^2 + 1, & x \le 1 \\ ax + b, & x > 1 \end{cases}$ khả vi tại $x = 1$.
10. Tìm góc giữa hai đường cong $y = x^2$ và $y = x^3$ tại các giao điểm của chúng.
11. Cho $f(x) = \lvert x\rvert^3$. Chứng minh $f$ khả vi trên toàn $\mathbb{R}$, tìm $f\'(x)$ và tính $f\'\'(0)$.
12. Chứng minh từ định nghĩa: nếu $f$ là hàm chẵn khả vi trên $\mathbb{R}$ thì $f\'$ là hàm lẻ; nếu $f$ là hàm lẻ khả vi trên $\mathbb{R}$ thì $f\'$ là hàm chẵn.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\dfrac{\sqrt{2(x+h)+1} - \sqrt{2x+1}}{h} = \dfrac{2}{\sqrt{2(x+h)+1} + \sqrt{2x+1}} \to \dfrac{1}{\sqrt{2x+1}}$.
8. Hàm liên tục tại $0$ vì $f(0) = 0$. Tuy nhiên $f\'_+(0) = \lim_{h\to 0^+}(h - 1) = -1$ và $f\'_-(0) = \lim_{h\to 0^-}(1 - h) = 1$, nên $f$ không khả vi tại $0$.
9. Liên tục tại $1$: $a + b = 2$. Đạo hàm hai phía bằng nhau: $f\'_-(1) = 2 = a = f\'_+(1)$, suy ra $a = 2, b = 0$.
10. Giao điểm $(0, 0)$ và $(1, 1)$. Tại $(0, 0)$ hai tiếp tuyến đều có hệ số góc $0$ nên góc bằng $0$. Tại $(1, 1)$ các hệ số góc là $2$ và $3$, nên $\tan\theta = \left\lvert\dfrac{3 - 2}{1 + 6}\right\rvert = \dfrac{1}{7}$, góc $\theta = \arctan\dfrac{1}{7}$.
11. $f\'(x) = 3x^2$ khi $x > 0$, $-3x^2$ khi $x < 0$, và $f\'(0) = \lim_{h\to 0}\tfrac{\lvert h\rvert^3}{h} = 0$, tức $f\'(x) = 3x\lvert x\rvert$. Tiếp tục $f\'\'(0) = \lim_{h\to 0}\tfrac{3h\lvert h\rvert}{h} = 0$.
12. Nếu $f(-x) = f(x)$ thì $f\'(-x) = \lim_{h\to 0}\dfrac{f(-x+h)-f(-x)}{h} = \lim_{h\to 0}\dfrac{f(x-h)-f(x)}{h} = -f\'(x)$. Tương tự cho hàm lẻ.
{: start="7"}

</details>

## Góc bài tập Demidovich: Góc giữa hai đường cong

Theo Demidovich (Chương 2, §4, bài 621–623), **góc giữa hai đường cong** $y = f(x)$ và $y = g(x)$ tại giao điểm $(x_0, y_0)$ là góc giữa hai tiếp tuyến của chúng, xác định bởi:
$$\tan\theta = \left\lvert\frac{f'(x_0) - g'(x_0)}{1 + f'(x_0)g'(x_0)}\right\rvert.$$

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich (bài 622).** Tìm góc cắt nhau tại gốc toạ độ giữa $y = \sin x$ và $y = \sin 2x$.

Tại $x_0 = 0$: $k_1 = (\sin x)'\big|_{0} = 1$ và $k_2 = (\sin 2x)'\big|_{0} = 2$. Do đó:
$$\tan\theta = \left\lvert\frac{2 - 1}{1 + 2\cdot 1}\right\rvert = \frac{1}{3} \implies \theta = \arctan\frac{1}{3} \approx 18{,}43^\circ.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $f\'(a)=\lim_{h\to0}\dfrac{f(a+h)-f(a)}h$: hệ số góc tiếp tuyến, tốc độ biến thiên tức thời.
- Tiếp tuyến: $y=f(a)+f\'(a)(x-a)$.
- Đã có: $(x^2)\'=2x$, $\left(\tfrac1x\right)\'=-\tfrac1{x^2}$, $(\sqrt x)\'=\tfrac1{2\sqrt x}$.
- Khả vi kéo theo liên tục; $\lvert x\rvert$ cho thấy chiều ngược lại sai.
</div>
