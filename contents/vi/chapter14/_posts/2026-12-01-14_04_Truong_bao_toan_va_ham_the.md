---
layout: post
title: "Trường bảo toàn và hàm thế"
chapter: '14'
order: 4
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Định lý cơ bản cho tích phân đường, sự tương đương giữa bảo toàn, độc lập đường đi và hàm thế có chứng minh, phép thử curl bằng 0 và phản ví dụ trên mặt phẳng bỏ gốc; vận tốc thoát của Trái Đất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- áp dụng định lý cơ bản cho tích phân đường $\int_C\nabla f\cdot dr=f(B)-f(A)$;
- chứng minh sự tương đương giữa trường bảo toàn, tích phân độc lập đường đi và tích phân vòng kín bằng $0$;
- dùng phép thử $\operatorname{curl}F=0$ ($P_y=Q_x$) và dựng hàm thế $f$;
- nhận diện bẫy tôpô khi miền có lỗ (phản ví dụ trường xoáy quanh gốc).

</div>

## 1. Bài toán mở đầu: Bí mật của định luật bảo toàn năng lượng

Ở bài 14_03, công của trọng lực khi đi từ độ cao $h_1$ lên $h_2$ luôn là $-mg(h_2-h_1)$ bất kể bạn leo cầu thang xoắn ốc hay đi cáp treo thẳng đứng. Ngược lại, công của $F=(x^2, xy)$ từ $(0,0)$ đến $(1,1)$ lại phụ thuộc hoàn toàn vào con đường bạn chọn!

**Câu hỏi:** Điều kiện toán học nào biến một tích phân đường phức tạp thành một phép trừ đơn giản $f(B) - f(A)$ chỉ phụ thuộc hai đầu mút? Và nếu một trường thỏa mãn $P_y = Q_x$ ở mọi nơi, liệu nó có *chắc chắn* bảo toàn không?

## 2. Định lý cơ bản và Sự tương đương

![Trường bảo toàn không phụ thuộc đường đi từ A đến B]({{ site.baseurl }}/img/chapter14/14_04_conservative_field_potential.svg)
*Với trường bảo toàn $\mathbf{F} = \nabla f$, tích phân đường từ $A$ đến $B$ dọc theo $C_1$ hay $C_2$ đều bằng $f(B) - f(A)$.*

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý cơ bản của tích phân đường).** Nếu $f$ có các đạo hàm riêng liên tục và $C$ là đường trơn từng khúc nối $A$ tới $B$ thì

$$\int_C \nabla f\cdot dr = f(B) - f(A).$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo quy tắc chuỗi, $\tfrac{d}{dt}f(r(t))=\nabla f(r(t))\cdot r\'(t)$. Áp dụng định lý cơ bản của giải tích một biến trên $[a,b]$ cho $\int_a^b \tfrac{d}{dt}f(r(t))\,dt = f(r(b))-f(r(a)) = f(B)-f(A)$. Với đường gấp khúc nhiều đoạn, cộng các đoạn lại thì giá trị tại các điểm nối trung gian tự triệt tiêu.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Trường $F$ trên miền mở liên thông $D$ gọi là **bảo toàn** nếu $F=\nabla f$ với một hàm $f$ nào đó (gọi là **hàm thế**).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Ba điều kiện tương đương).** Với $F$ liên tục trên miền mở liên thông $D$, ba khẳng định sau tương đương:

1. $F$ bảo toàn ($F=\nabla f$).
2. $\int_C F\cdot dr$ độc lập với đường đi (chỉ phụ thuộc $A, B$).
3. $\oint_C F\cdot dr=0$ với mọi đường kín $C$ trong $D$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1)$\Rightarrow$(2) chính là Định lý 1. (2)$\Leftrightarrow$(3): một đường kín tách thành hai đường $C_1$ đi từ $A$ tới $B$ và $-C_2$ quay về, nên $\oint = \int_{C_1} - \int_{C_2}$, bằng $0$ khi và chỉ khi $\int_{C_1} = \int_{C_2}$.

(2)$\Rightarrow$(1): Cố định một điểm gốc $A\in D$ và định nghĩa $f(X)=\int_A^X F\cdot dr$ theo đường bất kỳ trong $D$ (hàm xác định tốt nhờ (2)). Với $X=(x,y)$ và $h$ đủ nhỏ, đi từ $A$ tới $X$ rồi nối thêm đoạn ngang tới $(x+h,y)$ (nằm trong $D$ vì $D$ mở):

$$\frac{f(x+h,y)-f(x,y)}{h}=\frac1h\int_0^h P(x+s,y)\,ds\to P(x,y)$$

nhờ định lý cơ bản và tính liên tục của $P$. Vậy $f_x=P$; tương tự với đoạn dọc cho $f_y=Q$.
</div>

### Video ngắn: Trường bảo toàn và hàm thế

{% include reel.html src="calc-1404-conservative-fields.mp4" caption="Định lý cơ bản cho tích phân đường, tính không phụ thuộc đường đi của trường bảo toàn F = ∇f, phép thử Curl và bẫy lỗ hổng tôpô (video có lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-1404-potential-function.mp4" caption="Đào sâu trường bảo toàn và cách dựng hàm thế φ(x, y): phép thử chéo ∂Q/∂x = ∂P/∂y trên miền đơn liên, quy trình 3 bước nhớ + h(y), tính tích phân đường bằng φ(B) − φ(A) và bẫy lỗ hổng tại gốc tọa độ (video có lời, 3 phút 4 giây)." %}

## 3. Phép thử Curl và Bẫy "lỗ hổng" trên miền

Nhờ định lý Schwarz ($f_{xy}=f_{yx}$), điều kiện **cần** để $F=(P,Q)$ bảo toàn là $P_y = Q_x$ (hay $\operatorname{curl}F=0$ trong $\mathbb{R}^3$). Nhưng điều kiện này **chỉ đủ khi miền $D$ không có lỗ** (đơn liên — bài 14_05 sẽ chứng minh bằng định lý Green).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm hàm thế).** Xét $F=(2xy+1,\ x^2+3y^2)$ trên $\mathbb{R}^2$ (không có lỗ).
- Kiểm tra: $P_y=2x=Q_x$ (thỏa mãn).
- Tích phân $P$ theo $x$: $f(x,y) = x^2y+x+g(y)$.
- Đạo hàm theo $y$ rồi đối chiếu $Q$: $f_y = x^2+g\'(y) = x^2+3y^2 \implies g\'(y)=3y^2 \implies g(y)=y^3$.
Vậy $f=x^2y+x+y^3$, và công từ $(0,0)$ tới $(1,2)$ là $f(1,2)-f(0,0)=2+1+8=11$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phản ví dụ trên mặt phẳng bỏ gốc).** Xét $F=\Big(\dfrac{-y}{x^2+y^2},\dfrac{x}{x^2+y^2}\Big)$ trên $\mathbb{R}^2\setminus\lbrace(0,0)\rbrace$.
- Tính trực tiếp: $Q_x=P_y=\dfrac{y^2-x^2}{(x^2+y^2)^2}$ mọi nơi khác gốc!
- Nhưng dọc đường tròn đơn vị $r=(\cos t,\sin t)$: $F=(-\sin t,\cos t)$ và $F\cdot r\'=1 \implies \oint F\cdot dr = 2\pi \ne 0$!
*Tại sao?* Về địa phương $F = \nabla \theta$ (góc cực), nhưng mỗi khi đi một vòng quanh cái "lỗ" ở gốc $(0,0)$, góc $\theta$ lại tăng thêm $2\pi$ nên $\theta$ không thể là một hàm đơn trị trên cả miền bỏ gốc!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Vận tốc thoát khỏi Trái Đất).** Lực hấp dẫn $F=-GMm\,\dfrac{r}{\lVert r\rVert^3}=\nabla\Big(\dfrac{GMm}{\lVert r\rVert}\Big)$ là trường bảo toàn. Công cần thắng trọng lực từ mặt đất ($\lVert r\rVert=R$) ra vô cùng là $\dfrac{GMm}{R}$. Cân bằng với động năng ban đầu $\tfrac12 mv^2=\dfrac{GMm}{R}$ cho $v=\sqrt{2GM/R}\approx 11.2\text{ km/s}$.
</div>

## 4. Ứng dụng: Bảo toàn năng lượng và Gradient Flow

Nếu $F=-\nabla V$ và theo định luật Newton $m\ddot r=F$, thì đạo hàm tổng cơ năng là:

$$\frac{d}{dt}\Big(\frac12 m\lVert\dot r\rVert^2+V(r)\Big)=m\dot r\cdot\ddot r+\nabla V\cdot\dot r=\dot r\cdot(F-F)=0.$$

Động năng cộng thế năng luôn bảo toàn! Trong học máy, dòng gradient liên tục $\dot w = -\nabla L(w)$ cũng làm $L$ giảm ngặt ($\tfrac{d}{dt}L=-\lVert\nabla L\rVert^2 \le 0$), nên quỹ đạo huấn luyện không bao giờ quay vòng.

## 5. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. $F=(3x^2y,\ x^3+2y)$ có bảo toàn không? Nếu có, tìm hàm thế $f$.
2. Tính $\int_C e^x\cos y\,dx-e^x\sin y\,dy$ từ $(0,0)$ tới $(1,\pi)$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $P_y=3x^2=Q_x$; $f=x^3y+y^2$.
2. $f=e^x\cos y$: $e\cdot(-1)-1=-e-1$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. $F=(yz,\ xz,\ xy+2z)$. Tìm hàm thế và tính công từ $(0,0,0)$ tới $(1,1,2)$.
4. Trường $F=(y,-x)$ có bảo toàn không? Kiểm tra bằng hai cách (curl và vòng kín).
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $f=xyz+z^2$; công $=2+4=6$.
4. Không: $P_y=1\ne Q_x=-1$; và tích phân trên đường tròn đơn vị bằng $-2\pi \ne 0$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Trên nửa mặt phẳng $x>0$ (không chứa lỗ gốc!), chứng minh trường ở Ví dụ 2 là bảo toàn và tìm hàm thế tường minh.
6. Chứng minh trực tiếp (không dùng Green): nếu $P_y=Q_x$ liên tục trên cả $\mathbb{R}^2$ thì $f(x,y)=\int_0^x P(s,0)\,ds+\int_0^y Q(x,t)\,dt$ là một hàm thế của $F=(P,Q)$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $f=\arctan(y/x)$: $f_x=\tfrac{-y}{x^2+y^2}, f_y=\tfrac{x}{x^2+y^2}$.
6. $f_y=Q(x,y)$ ngay. Đạo hàm theo $x$ dưới dấu tích phân: $f_x=P(x,0)+\int_0^y Q_x(x,t)\,dt=P(x,0)+\int_0^y P_y(x,t)\,dt=P(x,y)$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Tại sao trường $F = \big(\frac{-y}{x^2+y^2}, \frac{x}{x^2+y^2}\big)$ trong $\mathbb{R}^2\setminus\lbrace 0\rbrace$ có $\operatorname{curl} = 0$ nhưng vẫn **không** bảo toàn, trong khi trường $G = \big(\frac{x}{x^2+y^2+z^2}, \frac{y}{x^2+y^2+z^2}, \frac{z}{x^2+y^2+z^2}\big)$ trong $\mathbb{R}^3\setminus\lbrace 0\rbrace$ (bài 9 Demidovich) cũng bị khoét một điểm tại gốc mà lại **bảo toàn**?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Trong $\mathbb{R}^2$, khoét $1$ điểm tạo ra một "lỗ" không thể co thắt vòng dây thòng lọng quanh gốc lại thành $1$ điểm ($\mathbb{R}^2\setminus\lbrace 0\rbrace$ không đơn liên). Trong $\mathbb{R}^3$, khoét $1$ điểm gốc thì mọi vòng dây kín vẫn trượt tránh qua gốc để co về $1$ điểm được ($\mathbb{R}^3\setminus\lbrace 0\rbrace$ vẫn **đơn liên**)!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy thử kiểm tra điều gì xảy ra với hàm thế $f(x, y) = \arctan(y/x)$ ở bài tập 5 nếu ta cố mở rộng nó đi hết một vòng tròn quanh gốc $(0, 0)$: giá trị của $\theta$ nhảy bước bao nhiêu khi vượt qua tia $Ox^-$?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Kiểm tra trường $F=(2xy+z^3,\ x^2+2y,\ 3xz^2)$ có bảo toàn trên $\mathbb R^3$ không; nếu có, tìm hàm thế $f$ và tính $\int_{(0,0,0)}^{(1,2,1)}F\cdot dr$.
10. Tìm các hằng số $a,b$ để $F=(ax^2y+y^3+1,\ x^3+bxy^2-2)$ là trường bảo toàn, rồi tìm hàm thế tương ứng.
11. Chứng minh trường $F=\left(\dfrac{x}{x^2+y^2+z^2},\ \dfrac{y}{x^2+y^2+z^2},\ \dfrac{z}{x^2+y^2+z^2}\right)$ bảo toàn trên $\mathbb R^3\setminus\lbrace 0\rbrace$ và tìm hàm thế.
12. Tính $\int_C\dfrac{x\,dx+y\,dy}{\sqrt{x^2+y^2}}$ dọc theo bất kỳ đường trơn nào nối $(3,4)$ với $(5,12)$ không đi qua gốc $(0,0)$.
13. Chứng minh: nếu $F=\nabla f$ bảo toàn và $C$ nằm trên một đường đồng mức $f(x,y)=c$ thì $\int_C F\cdot dr=0$. Giải thích ý nghĩa hình học.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. $f=x^2y+xz^3+y^2$; tích phân bằng $7$.
10. $a=3, b=3$; $f=x^3y+xy^3+x-2y$.
11. $f=\tfrac12\ln(x^2+y^2+z^2)$.
12. $f=\sqrt{x^2+y^2} \implies 13-5=8$.
13. $f(B)-f(A)=c-c=0$ (hình học: $\nabla f$ vuông góc đường đồng mức nên $F\cdot T=0$).
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định lý cơ bản:** $\int_C\nabla f\cdot dr=f(B)-f(A)$.
- **Tương đương:** bảo toàn $\iff$ độc lập đường đi $\iff$ tích phân mọi vòng kín bằng $0$.
- **Phép thử curl:** $P_y=Q_x$ ($\operatorname{curl}F=0$) là điều kiện cần, và đủ trên miền đơn liên (không có lỗ).
</div>
