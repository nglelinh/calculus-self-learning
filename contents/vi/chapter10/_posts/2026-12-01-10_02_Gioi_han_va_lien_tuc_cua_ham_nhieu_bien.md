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

- giải thích sự khác biệt căn bản giữa giới hạn một biến và giới hạn trên mặt phẳng $\mathbb{R}^2$;
- phát biểu định nghĩa $\varepsilon\text{–}\delta$ của giới hạn hàm hai biến;
- chứng minh giới hạn không tồn tại bằng cách chọn hai đường tiến khác nhau (kể cả đường cong);
- chứng minh giới hạn tồn tại bằng tọa độ cực và ước lượng đều theo góc $\theta$.

</div>

## 1. Bài toán mở đầu: Điều gì xảy ra tại gốc tọa độ?

Xét hàm số hai biến có vẻ rất hiền lành:

$$f(x, y) = \frac{xy}{x^2 + y^2}, \qquad (x, y) \ne (0, 0).$$

Trên hai trục tọa độ ($x = 0$ hoặc $y = 0$, trừ gốc), hàm luôn bằng $0$. Nếu một robot đi dọc trục $Ox$ hay $Oy$ tiến về gốc $(0,0)$, nó đo được giá trị $0$ ở mọi bước.

**Câu hỏi:** Liệu ta có thể kết luận $\lim_{(x,y)\to(0,0)} f(x,y) = 0$? Điều gì xảy ra nếu robot đi tiến về gốc theo đường chéo $y = x$, hoặc theo một đường xoắn ốc?

Ở hàm một biến $x \to a$, chỉ có **hai cửa** để đi vào điểm $a$ (từ trái và từ phải). Trên mặt phẳng $\mathbb{R}^2$, có **vô số đường** tiến về $(a, b)$: đường thẳng mọi hướng, parabol, xoắn ốc… Giới hạn chỉ tồn tại khi *mọi* cách tiến đến đều hội tụ về cùng một số.

## 2. Khám phá bằng thí nghiệm: Khi nào các đường tiến bất đồng?

![Giới hạn hai biến phụ thuộc đường đi tại (0, 0)]({{ site.baseurl }}/img/chapter10/10_02_2d_limit_paths.svg)
*Tiến về $(0, 0)$ theo trục $y = 0$ cho giới hạn $0$, nhưng theo đường $y = x$ lại cho $\frac{1}{2}$ — chứng tỏ giới hạn hai biến không tồn tại.*

Hãy thử tính giá trị của $f(x, y) = \dfrac{xy}{x^2 + y^2}$ dọc theo các tia $y = mx$ tiến về gốc:

$$f(x, mx) = \frac{x \cdot mx}{x^2 + m^2x^2} = \frac{m}{1 + m^2} \quad (x \ne 0).$$

| Đường tiến | $y = 0$ ($m=0$) | $y = x$ ($m=1$) | $y = -x$ ($m=-1$) | $y = 2x$ ($m=2$) |
|---|---|---|---|---|
| Giá trị của $f$ | $0$ | $\dfrac{1}{2}$ | $-\dfrac{1}{2}$ | $\dfrac{2}{5}$ |

Mỗi hướng tiến vào gốc lại thấy một "độ cao" khác nhau! Điều đáng ngạc nhiên hơn: ngay cả khi **mọi đường thẳng** đều cho cùng một giá trị, giới hạn vẫn có thể không tồn tại.

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Mọi đường thẳng chưa đủ).** Xét $g(x,y)=\dfrac{x^2y}{x^4+y^2}$ tại gốc $(0,0)$.
- Dọc mọi đường thẳng $y=mx$: $g(x,mx)=\dfrac{mx^3}{x^4+m^2x^2}=\dfrac{mx}{x^2+m^2}\to 0$; dọc trục $x=0$ cũng bằng $0$.
- Nhưng dọc parabol $y=x^2$: $g(x,x^2)=\dfrac{x^4}{2x^4}=\dfrac{1}{2}\ne 0$.

Vì sao parabol $y = x^2$ lại phát hiện được sự bất thường này? Vì mẫu $x^4 + y^2$ cân bằng hai số hạng đúng trên đường $y = \pm x^2$.
</div>

{% include interactive-frame.html path="interactives/chapter10/limit-two-paths.html" title="Tiến về gốc theo nhiều đường" description="So sánh giới hạn dọc đường thẳng, parabol và xoắn ốc." height="720px" %}

### Video ngắn: Giới hạn và liên tục của hàm nhiều biến

{% include reel.html src="calc-1002-multivar-limits-cont.mp4" caption="Vô số đường tiến về gốc tọa độ trên ℝ², bác bỏ giới hạn bằng đường thẳng y = kx, cạm bẫy đường cong y = x² và cách chứng minh tồn tại giới hạn bằng tọa độ cực r → 0 (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-1002-polar-squeeze-limits.mp4" caption="Chuyên sâu: Định nghĩa ε–δ trên ℝ², phá bẫy đường thẳng bằng parabol x = y² và chứng minh giới hạn bằng tọa độ cực kết hợp nguyên lý kẹp đều theo θ (video có lời, khoảng 3 phút 4 giây)." %}

## 3. Định nghĩa và định lý nền tảng

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Ta nói $\displaystyle\lim_{(x,y)\to(a,b)}f(x,y)=L$ nếu với mọi $\varepsilon>0$ có $\delta>0$ sao cho

$$0<\sqrt{(x-a)^2+(y-b)^2}<\delta\ \Rightarrow\ |f(x,y)-L|<\varepsilon$$

(với $(x,y)$ thuộc miền xác định). Hàm $f$ **liên tục** tại $(a,b)$ nếu $\lim_{(x,y)\to(a,b)}f(x,y)=f(a,b)$.
</div>

Trực giác của định nghĩa này: lấy hình tròn nhỏ bán kính $\delta$ quanh $(a, b)$, **mọi** điểm trong hình tròn (trừ tâm) đều phải cho giá trị nằm trong $(L - \varepsilon, L + \varepsilon)$, không phân biệt nằm trên đường thẳng hay đường cong nào. Các quy tắc tổng, tích, thương (mẫu khác $0$) và hợp vẫn giữ nguyên: **đa thức liên tục khắp nơi, phân thức liên tục ở nơi mẫu khác $0$**.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn hai đường).** Nếu $f(x,y)\to L_1$ khi $(x,y)\to(a,b)$ dọc theo đường cong $C_1$ và $f(x,y)\to L_2$ dọc theo $C_2$ với $L_1\ne L_2$, thì $\lim_{(x,y)\to(a,b)}f(x,y)$ không tồn tại.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử giới hạn tồn tại và bằng $L$. Chọn $\varepsilon=\tfrac{\lvert L_1-L_2\rvert}{3}>0$, tồn tại $\delta>0$ tương ứng. Các điểm trên $C_1$ và $C_2$ đủ gần $(a,b)$ nằm trong hình tròn bán kính $\delta$, nên giá trị của $f$ tại đó cách $L$ nhỏ hơn $\varepsilon$. Cho tiến về $(a,b)$ dọc từng đường được $\lvert L_1-L\rvert\le\varepsilon$ và $\lvert L_2-L\rvert\le\varepsilon$, suy ra $\lvert L_1-L_2\rvert\le 2\varepsilon=\tfrac23\lvert L_1-L_2\rvert$, mâu thuẫn.
</div>

## 4. Phương pháp chứng minh giới hạn tồn tại: Tọa độ cực và nguyên lý kẹp

Định lý 1 chỉ dùng để bác bỏ giới hạn. Để **chứng minh giới hạn tồn tại**, ta phải kiểm soát tất cả các hướng cùng lúc. Cách chuẩn mực nhất là đặt $x = a + r\cos\theta$, $y = b + r\sin\theta$ với $r = \sqrt{(x-a)^2+(y-b)^2} \to 0^+$.

Nếu tìm được hàm $g(r)$ **không phụ thuộc $\theta$** sao cho $\lvert f(x,y)-L\rvert \le g(r)$ và $\lim_{r\to 0^+} g(r) = 0$, thì theo nguyên lý kẹp $\lim_{(x,y)\to(a,b)} f(x,y) = L$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2y}{x^2+y^2}$.
Trong tọa độ cực: $\left\lvert\dfrac{r^3\cos^2\theta\sin\theta}{r^2}\right\rvert = r\lvert\cos^2\theta\sin\theta\rvert \le r \to 0$ (độc lập với $\theta$). Vậy giới hạn bằng $0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $\displaystyle\lim_{(x,y)\to(0,0)}\frac{\sin(x^2+y^2)}{x^2+y^2}=\lim_{t\to 0^+}\frac{\sin t}{t}=1$ với $t = r^2 = x^2+y^2$: hàm chỉ phụ thuộc bán kính $r$, nên quy về giới hạn một biến.
</div>

**Cảnh báo quan trọng:** Với hàm $g(x,y) = \dfrac{x^2y}{x^4+y^2}$ ở Thí nghiệm 1, tọa độ cực cho $\dfrac{r\cos^2\theta\sin\theta}{r^2\cos^4\theta+\sin^2\theta}$. Nếu cố định $\theta$, biểu thức tiến về $0$; nhưng nếu cho $\theta \to 0$ cùng lúc với $r \to 0$ (dọc parabol $y=x^2$), mẫu nhỏ đi cùng tốc độ với tử nên không bị chặn đều theo $\theta$. Ước lượng kẹp **bắt buộc phải đúng với mọi $\theta$ cùng lúc**.

## 5. Ứng dụng

**Vật lý: thế năng của điện tích điểm.** Thế năng $V(x,y,z)=\dfrac{kq}{\sqrt{x^2+y^2+z^2}}$ liên tục mọi nơi trừ gốc, nơi nó tiến ra $+\infty$ đồng đều theo mọi hướng. Ngược lại, hàm $\tfrac{xy}{x^2+y^2}$ bị chặn trên $[-1/2, 1/2]$ nhưng không có giới hạn tại gốc: giá trị phụ thuộc góc tiếp cận (gián đoạn theo hướng, thường xuất hiện ở các đại lượng lưỡng cực).

**Học máy: hàm mất mát liên tục.** Các thuật toán tối ưu đòi hỏi hàm mất mát liên tục (thay đổi nhỏ tham số dẫn đến thay đổi nhỏ mất mát). Tỷ lệ phân loại sai (0–1 loss) là hàm bậc thang gián đoạn, nên người ta tối ưu hàm **cross-entropy** — một hàm liên tục và khả vi thay thế.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tính $\displaystyle\lim_{(x,y)\to(1,2)}\frac{x^2+y}{x+y^2}$ và $\displaystyle\lim_{(x,y)\to(0,0)}e^{-x^2-y^2}\cos(xy)$.
2. Chứng minh $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2-y^2}{x^2+y^2}$ không tồn tại.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\tfrac35$; $1$ (các hàm liên tục, thay giá trị).
2. Dọc trục $Ox$: $1$; dọc trục $Oy$: $-1$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^3+y^3}{x^2+y^2}$ bằng tọa độ cực và giải thích vì sao ước lượng của bạn hợp lệ với mọi $\theta$.
4. Xét $\displaystyle\lim_{(x,y)\to(0,0)}\frac{xy^2}{x^2+y^4}$. Đường thẳng cho kết quả bao nhiêu, và cần chọn đường cong nào để kiểm tra?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $r(\cos^3\theta+\sin^3\theta)$, trị tuyệt đối $\le 2r \to 0$ với mọi $\theta$, nên giới hạn bằng $0$.
4. Dọc đường thẳng cho $0$. Dọc parabol $x=y^2$ cho $\tfrac{y^4}{2y^4}=\tfrac12$, nên giới hạn không tồn tại.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Với giá trị nào của $p>0$ thì $\displaystyle\lim_{(x,y)\to(0,0)}\frac{\lvert x\rvert^p\lvert y\rvert^p}{x^2+y^2}$ tồn tại?
6. Cho $f(x,y)=\dfrac{xy}{x^2+y^2}$, $f(0,0)=0$. Chứng minh $f(x,0)$ và $f(0,y)$ là các hàm một biến liên tục tại $0$, nhưng $f$ không liên tục tại gốc.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Tọa độ cực: $r^{2p-2}\lvert\cos\theta\sin\theta\rvert^p$. Khi $p>1$, biểu thức bị chặn bởi $r^{2p-2}\to 0$. Khi $p\le 1$, dọc $y=x$ giá trị là $\tfrac{\lvert x\rvert^{2p}}{2x^2}$ bằng $\tfrac12$ ($p=1$) hoặc $\to\infty$ ($p<1$): không tồn tại.
6. $f(x,0)=0$ và $f(0,y)=0$ với mọi giá trị. Nhưng dọc $y=x$, $f=\tfrac12\ne f(0,0)$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Một sinh viên viết: *"Đặt $x = r\cos\theta, y = r\sin\theta$ vào $\dfrac{x^2y}{x^4+y^2}$, với mỗi $\theta$ cố định biểu thức đều tiến về $0$ khi $r \to 0$, suy ra giới hạn bằng $0$."* Lập luận này sai ở điểm nào?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Sai ở chỗ cố định $\theta$ chỉ kiểm tra các tia thẳng đi vào gốc. Khi $(x,y) \to (0,0)$ theo một đường cong tiếp xúc với trục $Ox$ (như $y=x^2$), góc $\theta$ cũng biến thiên về $0$ theo $r$, làm mẫu số nhỏ nhanh ngang tử số.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy thử tự thiết kế một hàm $f(x, y)$ sao cho giới hạn khi $(x, y) \to (0, 0)$ bằng $0$ dọc theo *mọi* đường cong dạng $y = kx^p$ với $p = 1$ và $p = 2$, nhưng vẫn **không tồn tại** giới hạn bội (gợi ý: cân bằng $x^6$ và $y^2$ ở mẫu).
{: start="8"}

**Bổ sung (phong cách Demidovich).**

9. Tính $\displaystyle\lim_{(x,y)\to(0,0)} \frac{x^3 + y^3}{x^2 + y^2}$.
10. Chứng minh $\displaystyle\lim_{(x,y)\to(0,0)} \frac{xy^2}{x^2 + y^4}$ không tồn tại (dù giới hạn dọc theo mọi đường thẳng qua gốc đều bằng $0$).
11. Tính $\displaystyle\lim_{(x,y)\to(0,0)} \frac{\sin(x^2 + y^2)}{x^2 + y^2}$ và $\displaystyle\lim_{(x,y)\to(0,0)} (x^2 + y^2)\ln(x^2 + y^2)$.
12. Xét tính liên tục tại $(0, 0)$ của $f(x, y) = \begin{cases} \dfrac{x^2 y^2}{x^2 y^2 + (x - y)^2}, & (x, y) \ne (0, 0) \\ 0, & (x, y) = (0, 0). \end{cases}$
13. Tính hai giới hạn lặp $\displaystyle\lim_{x\to 0}\!\left(\lim_{y\to 0} \frac{x - y}{x + y}\right)$ và $\displaystyle\lim_{y\to 0}\!\left(\lim_{x\to 0} \frac{x - y}{x + y}\right)$; suy ra gì về giới hạn bội khi $(x, y) \to (0, 0)$?
14. Chứng minh hàm $f(x, y) = \dfrac{x^2 y}{x^4 + y^2}$ ($f(0, 0) = 0$) liên tục theo từng biến riêng lẻ tại $(0, 0)$ nhưng không liên tục theo cặp biến $(x, y)$ tại $(0, 0)$.
{: start="9"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

9. Tọa độ cực: $\frac{r^3(\cos^3\theta + \sin^3\theta)}{r^2} = r(\cos^3\theta + \sin^3\theta)$, trị tuyệt đối $\le 2r \to 0$. Giới hạn bằng $0$.
10. Dọc theo $y = kx$: $\frac{k^2 x}{1 + k^4 x^2} \to 0$. Dọc $x = y^2$: $\frac{y^4}{y^4 + y^4} = \frac{1}{2} \ne 0$. Không tồn tại.
11. Đặt $u = x^2 + y^2 \to 0^+$: giới hạn thứ nhất là $1$; giới hạn thứ hai là $\lim_{u\to 0^+} u\ln u = 0$.
12. Dọc $x = 0$: $f(0, y) = 0$. Dọc $y = x$: $f(x, x) = 1$. Gián đoạn tại $(0, 0)$.
13. Giới hạn lặp thứ nhất bằng $1$, thứ hai bằng $-1$. Khác nhau $\implies$ giới hạn bội không tồn tại.
14. Khi $x = 0$ hoặc $y = 0$ thì $f \equiv 0$, nên liên tục theo từng biến. Dọc $y = x^2$ ($x \ne 0$), $f(x, x^2) = \frac{1}{2} \ne 0 \implies$ gián đoạn tại $(0, 0)$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\lim_{(x,y)\to(a,b)}f=L$: $f$ gần $L$ trong cả hình tròn nhỏ quanh $(a,b)$, bất kể đường tiến.
- Bác bỏ giới hạn: chỉ cần $2$ đường (thẳng hoặc cong) cho $2$ kết quả khác nhau; thử mọi đường thẳng vẫn chưa đủ.
- Chứng minh tồn tại: dùng tọa độ cực sao cho $\lvert f-L\rvert\le g(r)\to 0$ **đều theo $\theta$**.
- Đa thức, phân thức (mẫu khác $0$) và hợp của chúng liên tục trên miền xác định.
</div>
