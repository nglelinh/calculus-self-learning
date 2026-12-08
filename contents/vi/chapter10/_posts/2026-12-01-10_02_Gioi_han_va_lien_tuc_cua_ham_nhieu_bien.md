---
layout: post
title: "Giới hạn và liên tục của hàm nhiều biến"
chapter: '10'
order: 2
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Định nghĩa ε-δ của giới hạn hàm hai biến; chứng minh giới hạn không tồn tại bằng hai đường tiến khác nhau; dùng toạ độ cực và nguyên lý kẹp; hàm liên tục."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- phát biểu định nghĩa giới hạn của hàm hai biến;
- chứng minh một giới hạn không tồn tại bằng cách tiến theo hai đường khác nhau;
- chứng minh một giới hạn tồn tại bằng toạ độ cực và nguyên lý kẹp;
- nhận ra các hàm liên tục và tính giới hạn bằng cách thay giá trị.

</div>

## Vì sao cần bài này

Với hàm một biến, $x$ chỉ tiến đến $a$ từ hai phía. Trong mặt phẳng, $(x,y)$ có thể tiến đến $(a,b)$ theo vô số đường: thẳng, cong, xoắn ốc. Giới hạn chỉ tồn tại khi **mọi** đường cho cùng kết quả. Hiểu điều này là bước chuẩn bị cho khái niệm khả vi ở bài 10_04, nơi có những hàm có đạo hàm riêng nhưng thậm chí không liên tục.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Ta nói $\displaystyle\lim_{(x,y)\to(a,b)}f(x,y)=L$ nếu với mọi $\varepsilon>0$ có $\delta>0$ sao cho

$$0<\sqrt{(x-a)^2+(y-b)^2}<\delta\ \Rightarrow\ |f(x,y)-L|<\varepsilon$$

(với $(x,y)$ thuộc miền xác định). $f$ **liên tục** tại $(a,b)$ nếu $\lim_{(x,y)\to(a,b)}f(x,y)=f(a,b)$.
</div>

Định nghĩa giống hệt một biến, chỉ thay $\vert x-a\vert $ bằng khoảng cách trong mặt phẳng. Các quy tắc tổng, tích, thương (mẫu khác 0) và hợp vẫn đúng với cùng chứng minh. Do đó **đa thức liên tục khắp nơi, phân thức liên tục ở nơi mẫu khác 0**, và hợp của hàm liên tục là liên tục: $e^{xy}$, $\sin(x^2+y)$, $\ln(1+x^2+y^2)$ liên tục trên $\mathbb R^2$.

## Hai đường cho hai giới hạn khác nhau

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f(x,y)\to L_1$ khi $(x,y)\to(a,b)$ dọc theo một đường cong $C_1$ và $f(x,y)\to L_2$ dọc theo $C_2$ với $L_1\ne L_2$, thì $\lim_{(x,y)\to(a,b)}f(x,y)$ không tồn tại.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử giới hạn bằng $L$. Lấy $\varepsilon=\tfrac{\vert L_1-L_2\vert }3>0$ và $\delta$ tương ứng. Các điểm của $C_1$ và $C_2$ đủ gần $(a,b)$ nằm trong hình tròn bán kính $\delta$, nên giá trị của $f$ tại đó cách $L$ ít hơn $\varepsilon$. Cho tiến đến $(a,b)$ dọc mỗi đường: $\vert L_1-L\vert \le\varepsilon$ và $\vert L_2-L\vert \le\varepsilon$. Do đó $\vert L_1-L_2\vert \le2\varepsilon=\tfrac23\vert L_1-L_2\vert $, mâu thuẫn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f(x,y)=\dfrac{xy}{x^2+y^2}$ tại gốc. Dọc đường $y=mx$: $f=\dfrac{mx^2}{(1+m^2)x^2}=\dfrac m{1+m^2}$. Với $m=0$ giới hạn là 0, với $m=1$ là $\tfrac12$. Vậy giới hạn không tồn tại.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Mọi đường thẳng chưa đủ).** $f(x,y)=\dfrac{x^2y}{x^4+y^2}$. Dọc $y=mx$: $f=\dfrac{mx^3}{x^4+m^2x^2}=\dfrac{mx}{x^2+m^2}\to0$; dọc trục $x=0$ cũng bằng 0. Nhưng dọc parabol $y=x^2$: $f=\dfrac{x^4}{2x^4}=\tfrac12$. Giới hạn không tồn tại, dù mọi đường thẳng cho 0.
</div>

{% include interactive-frame.html path="interactives/chapter10/limit-two-paths.html" title="Tiến về gốc theo nhiều đường" description="So sánh giới hạn dọc đường thẳng, parabol và xoắn ốc." height="720px" %}

## Chứng minh giới hạn tồn tại: toạ độ cực

Đặt $x=a+r\cos\theta$, $y=b+r\sin\theta$. Nếu $\vert f(x,y)-L\vert \le g(r)$ với $g(r)\to0$ **không phụ thuộc $\theta$**, thì $f\to L$ (nguyên lý kẹp).

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2y}{x^2+y^2}$. Trong toạ độ cực: $\dfrac{r^3\cos^2\theta\sin\theta}{r^2}=r\cos^2\theta\sin\theta$, có trị tuyệt đối $\le r\to0$. Giới hạn bằng 0.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** $\displaystyle\lim_{(x,y)\to(0,0)}\frac{\sin(x^2+y^2)}{x^2+y^2}=\lim_{t\to0^+}\frac{\sin t}t=1$ với $t=x^2+y^2$: hàm chỉ phụ thuộc $r$, nên quy về giới hạn một biến.
</div>

Cảnh báo: với ví dụ 2, toạ độ cực cho $\dfrac{r\cos^2\theta\sin\theta}{r^2\cos^4\theta+\sin^2\theta}$; khi $\theta$ thay đổi theo $r$ (dọc parabol), biểu thức không dần về 0. Ước lượng phải đều theo $\theta$.

## Ứng dụng

**Vật lý: thế năng của điện tích điểm.** Thế $V=\dfrac{kq}{\sqrt{x^2+y^2+z^2}}$ liên tục ở mọi nơi trừ gốc, nơi nó tiến ra vô cùng theo mọi hướng. Ngược lại, hàm $\tfrac{xy}{x^2+y^2}$ ở ví dụ 1 bị chặn nhưng vẫn không có giới hạn: giá trị phụ thuộc hướng tiến đến. Đây là kiểu "gián đoạn theo hướng" thường gặp khi chia hai đại lượng cùng dần về 0.

**Học máy: hàm mất mát liên tục.** Các thuật toán tối ưu giả thiết hàm mất mát liên tục theo tham số: thay đổi nhỏ tham số thì mất mát thay đổi nhỏ. Độ chính xác (tỉ lệ đoán đúng) là hàm bậc thang, không liên tục, nên người ta tối ưu cross-entropy, một hàm liên tục (và khả vi) thay thế.

## Bài tập

**Cơ bản.**

1. Tính $\displaystyle\lim_{(x,y)\to(1,2)}\frac{x^2+y}{x+y^2}$ và $\displaystyle\lim_{(x,y)\to(0,0)}e^{-x^2-y^2}\cos(xy)$.
2. Chứng minh $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2-y^2}{x^2+y^2}$ không tồn tại.

<details markdown="1">
<summary>Đáp án</summary>

1. $\tfrac35$; $1$ (các hàm liên tục, thay giá trị).
2. Dọc trục $Ox$: 1; dọc trục $Oy$: $-1$.

</details>

**Trung bình.**

3. Tính $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^3+y^3}{x^2+y^2}$.
4. Xét $\displaystyle\lim_{(x,y)\to(0,0)}\frac{xy^2}{x^2+y^4}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Toạ độ cực: $r(\cos^3\theta+\sin^3\theta)$, trị tuyệt đối $\le2r\to0$. Giới hạn 0.
4. Dọc đường thẳng: 0. Dọc $x=y^2$: $\tfrac{y^4}{2y^4}=\tfrac12$. Không tồn tại.
{: start="3"}

</details>

**Nâng cao.**

5. Với giá trị nào của $p>0$ thì $\displaystyle\lim_{(x,y)\to(0,0)}\frac{\vert x\vert ^p\vert y\vert ^p}{x^2+y^2}$ tồn tại?
6. Cho $f(x,y)=\dfrac{xy}{x^2+y^2}$, $f(0,0)=0$. Chứng minh $f(x,0)$ và $f(0,y)$ là các hàm một biến liên tục tại 0, nhưng $f$ không liên tục tại gốc.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Toạ độ cực: $r^{2p-2}\vert \cos\theta\sin\theta\vert ^p$. Khi $p>1$ giới hạn là 0. Khi $p\le1$, dọc $y=x$ giá trị là $\tfrac{\vert x\vert ^{2p}}{2x^2}$, bằng $\tfrac12$ khi $p=1$ và ra vô cùng khi $p<1$: không tồn tại.
6. $f(x,0)=0$ và $f(0,y)=0$ với mọi giá trị. Nhưng dọc $y=x$, $f=\tfrac12\ne f(0,0)$.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Tính $\displaystyle\lim_{(x,y)\to(0,0)} \frac{x^3 + y^3}{x^2 + y^2}$.
8. Chứng minh $\displaystyle\lim_{(x,y)\to(0,0)} \frac{xy^2}{x^2 + y^4}$ không tồn tại (dù giới hạn dọc theo mọi đường thẳng qua gốc đều bằng $0$).
9. Tính $\displaystyle\lim_{(x,y)\to(0,0)} \frac{\sin(x^2 + y^2)}{x^2 + y^2}$ và $\displaystyle\lim_{(x,y)\to(0,0)} (x^2 + y^2)\ln(x^2 + y^2)$.
10. Xét tính liên tục tại $(0, 0)$ của $f(x, y) = \begin{cases} \dfrac{x^2 y^2}{x^2 y^2 + (x - y)^2}, & (x, y) \ne (0, 0) \\ 0, & (x, y) = (0, 0). \end{cases}$
11. Tính hai giới hạn lặp $\displaystyle\lim_{x\to 0}\!\left(\lim_{y\to 0} \frac{x - y}{x + y}\right)$ và $\displaystyle\lim_{y\to 0}\!\left(\lim_{x\to 0} \frac{x - y}{x + y}\right)$; suy ra gì về giới hạn bội khi $(x, y) \to (0, 0)$?
12. Chứng minh hàm $f(x, y) = \dfrac{x^2 y}{x^4 + y^2}$ ($f(0, 0) = 0$) liên tục theo từng biến riêng lẻ tại $(0, 0)$ nhưng không liên tục theo cặp biến $(x, y)$ tại $(0, 0)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Chuyển sang tọa độ cực: $\frac{r^3(\cos^3\theta + \sin^3\theta)}{r^2} = r(\cos^3\theta + \sin^3\theta)$, có trị tuyệt đối $\le 2r \to 0$. Vậy giới hạn bằng $0$.
8. Dọc theo $y = kx$: $\frac{k^2 x}{1 + k^4 x^2} \to 0$. Nhưng dọc theo parabol $x = y^2$: $\frac{y^4}{y^4 + y^4} = \frac{1}{2} \ne 0$. Vậy giới hạn không tồn tại.
9. Đặt $u = x^2 + y^2 \to 0^+$: giới hạn thứ nhất là $\lim_{u\to 0^+}\frac{\sin u}{u} = 1$; giới hạn thứ hai là $\lim_{u\to 0^+} u\ln u = 0$.
10. Dọc theo $x = 0$: $f(0, y) = 0$. Dọc theo $y = x$: $f(x, x) = \frac{x^4}{x^4} = 1$. Do đó không tồn tại giới hạn, hàm gián đoạn tại $(0, 0)$.
11. Giới hạn lặp thứ nhất bằng $\lim_{x\to 0} 1 = 1$; giới hạn lặp thứ hai bằng $\lim_{y\to 0}(-1) = -1$. Hai giới hạn lặp khác nhau (và hai đường $y=0$, $x=0$ cho $1$ và $-1$) nên giới hạn bội không tồn tại.
12. Với $x = 0$ hoặc $y = 0$ thì $f \equiv 0$, nên liên tục theo từng biến tại $(0, 0)$. Nhưng dọc theo $y = x^2$ ($x \ne 0$), $f(x, x^2) = \frac{x^4}{2x^4} = \frac{1}{2} \ne 0$, nên hàm gián đoạn tại $(0, 0)$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\lim_{(x,y)\to(a,b)}f=L$: $f$ gần $L$ khi khoảng cách đến $(a,b)$ đủ nhỏ, theo mọi cách tiến đến.
- Hai đường cho hai giá trị khác nhau thì giới hạn không tồn tại; mọi đường thẳng cho cùng giá trị vẫn chưa đủ.
- Chứng minh tồn tại: toạ độ cực với ước lượng $\vert f-L\vert \le g(r)\to0$ không phụ thuộc $\theta$.
- Đa thức, phân thức (mẫu khác 0) và hợp của chúng liên tục.
</div>
