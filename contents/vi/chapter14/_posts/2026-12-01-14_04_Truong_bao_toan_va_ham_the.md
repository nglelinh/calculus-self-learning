---
layout: post
title: "Trường bảo toàn và hàm thế"
chapter: '14'
order: 4
owner: Nguyen Le Linh
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Định lý cơ bản cho tích phân đường, sự tương đương giữa bảo toàn, độc lập đường đi và hàm thế có chứng minh, phép thử curl bằng 0 và phản ví dụ trên mặt phẳng bỏ gốc; vận tốc thoát của Trái Đất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- dùng định lý cơ bản $\int_C\nabla f\cdot dr=f(B)-f(A)$;
- chứng minh trường độc lập đường đi thì có hàm thế;
- kiểm tra $P_y=Q_x$ và tìm hàm thế bằng tích phân từng phần biến;
- nhận ra vai trò của miền (phản ví dụ trường xoáy quanh gốc).

</div>

## Vì sao cần bài này

Ví dụ 3 của bài 14_03 cho thấy công của trọng lực chỉ phụ thuộc điểm đầu và điểm cuối. Trường như vậy gọi là bảo toàn, và nó có "thế năng". Nhận ra trường bảo toàn giúp tính tích phân đường chỉ bằng một phép trừ, và là cơ sở của định luật bảo toàn năng lượng.

## Định lý cơ bản

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $f$ có đạo hàm riêng liên tục và $C$ là đường trơn từng khúc từ $A$ tới $B$ thì

$$\int_C\nabla f\cdot dr=f(B)-f(A).$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo quy tắc chuỗi, $\tfrac{d}{dt}f(r(t))=\nabla f(r(t))\cdot r\'(t)$. Vậy $\int_a^b\nabla f(r(t))\cdot r\'(t)\,dt=f(r(b))-f(r(a))$ theo định lý cơ bản của giải tích. Với đường trơn từng khúc, cộng các khúc thì các giá trị trung gian triệt tiêu.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Trường $F$ trên miền mở liên thông $D$ là **bảo toàn** nếu $F=\nabla f$ với một hàm $f$ nào đó, gọi là **hàm thế** (trong vật lý thế năng thường là $-f$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Với $F$ liên tục trên miền mở liên thông $D$, ba điều sau tương đương:

1. $F$ bảo toàn;
2. $\int_CF\cdot dr$ chỉ phụ thuộc điểm đầu và điểm cuối của $C$;
3. $\oint_CF\cdot dr=0$ với mọi đường kín $C$ trong $D$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1)⇒(2) là định lý 1. (2)⇔(3): một đường kín là hai đường $C_1$ từ $A$ tới $B$ và $-C_2$ quay về; $\oint=\int_{C_1}-\int_{C_2}$, bằng 0 khi và chỉ khi hai tích phân bằng nhau.

(2)⇒(1): cố định $A\in D$ và đặt $f(X)=\int_A^XF\cdot dr$ theo đường bất kỳ trong $D$ (định nghĩa tốt nhờ (2)). Với $X=(x,y)$ và $h$ nhỏ, đi tới $X$ rồi theo đoạn ngang tới $(x+h,y)$ (nằm trong $D$ vì $D$ mở):

$$\frac{f(x+h,y)-f(x,y)}h=\frac1h\int_0^hP(x+s,y)\,ds\to P(x,y),$$

theo định lý cơ bản của giải tích và tính liên tục của $P$. Vậy $f_x=P$; tương tự với đoạn dọc, $f_y=Q$.
</div>

## Phép thử curl

Nếu $F=(P,Q)=\nabla f$ với $f$ có đạo hàm riêng cấp hai liên tục, thì theo định lý Schwarz $P_y=f_{xy}=f_{yx}=Q_x$. Trong không gian, điều kiện là $\operatorname{curl}F=0$ (bài 14_01). Điều kiện này **cần**, nhưng **chỉ đủ khi miền không có lỗ** (đơn liên); bài 14_05 chứng minh điều đó bằng định lý Green.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $F=(2xy+1,\ x^2+3y^2)$. $P_y=2x=Q_x$. Tích phân $P$ theo $x$: $f=x^2y+x+g(y)$; so $f_y=x^2+g\'(y)$ với $Q$: $g\'=3y^2$, $g=y^3$. Vậy $f=x^2y+x+y^3$ và mọi tích phân từ $(0,0)$ tới $(1,2)$ bằng $f(1,2)-f(0,0)=2+1+8=11$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phản ví dụ).** $F=\Big(\dfrac{-y}{x^2+y^2},\dfrac{x}{x^2+y^2}\Big)$ trên mặt phẳng bỏ gốc. Tính trực tiếp: $Q_x=P_y=\dfrac{y^2-x^2}{(x^2+y^2)^2}$. Nhưng trên đường tròn đơn vị $F=(-\sin t,\cos t)$ và $F\cdot r\'=1$, nên $\oint F\cdot dr=2\pi\ne0$: $F$ không bảo toàn. Ở địa phương $F=\nabla\theta$ (góc cực), nhưng $\theta$ tăng thêm $2\pi$ mỗi vòng quanh gốc nên không phải hàm đơn trị trên cả miền. Lỗ ở gốc là thủ phạm.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Vận tốc thoát).** Lực hấp dẫn $F=-GMm\,\dfrac{r}{\lVert r\rVert^3}=\nabla\Big(\dfrac{GMm}{\lVert r\rVert}\Big)$. Công từ mặt đất ($\lVert r\rVert=R$) ra vô cùng là $0-\dfrac{GMm}R$. Muốn thoát, động năng ban đầu phải bù được: $\tfrac12mv^2=\dfrac{GMm}R$, $v=\sqrt{2GM/R}$. Với $GM=3.986\times10^{14}\,\text{m}^3/\text{s}^2$ và $R=6.371\times10^6$ m: $v\approx11.2$ km/s.
</div>

## Ứng dụng: bảo toàn năng lượng

Nếu $F=-\nabla V$ và $m\ddot r=F$ thì $\tfrac{d}{dt}\big(\tfrac12m\lVert\dot r\rVert^2+V(r)\big)=m\dot r\cdot\ddot r+\nabla V\cdot\dot r=\dot r\cdot(F-F)=0$: động năng cộng thế năng không đổi. Trong học máy, trường $-\nabla L$ của gradient descent liên tục (gradient flow) là bảo toàn; $L$ giảm ngặt dọc đường đi ($\tfrac{d}{dt}L=-\lVert\nabla L\rVert^2$), nên quỹ đạo không thể quay vòng.

## Bài tập

**Cơ bản.**

1. $F=(3x^2y,\ x^3+2y)$ có bảo toàn không? Nếu có, tìm hàm thế.
2. Tính $\int_C e^x\cos y\,dx-e^x\sin y\,dy$ từ $(0,0)$ tới $(1,\pi)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $P_y=3x^2=Q_x$; $f=x^3y+y^2$.
2. $f=e^x\cos y$: $e\cdot(-1)-1=-e-1$.

</details>

**Trung bình.**

3. $F=(yz,\ xz,\ xy+2z)$. Tìm hàm thế và tính công từ $(0,0,0)$ tới $(1,1,2)$.
4. $F=(y,-x)$ có bảo toàn không? Kiểm tra bằng hai cách.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $f=xyz+z^2$; công $=2+4=6$.
4. Không: $P_y=1\ne Q_x=-1$; và $\oint$ trên đường tròn đơn vị bằng $-2\pi$ (bài 14_03, bài tập 3).
{: start="3"}

</details>

**Nâng cao.**

5. Trên nửa mặt phẳng $x>0$, chứng minh trường của ví dụ 2 bảo toàn và tìm hàm thế.
6. Chứng minh trực tiếp (không dùng Green): nếu $P_y=Q_x$ trên cả mặt phẳng thì $f(x,y)=\int_0^xP(s,0)\,ds+\int_0^yQ(x,t)\,dt$ là hàm thế.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $f=\arctan(y/x)$: $f_x=\tfrac{-y}{x^2+y^2}$, $f_y=\tfrac{x}{x^2+y^2}$.
6. $f_y=Q$ ngay. $f_x=P(x,0)+\int_0^yQ_x(x,t)\,dt=P(x,0)+\int_0^yP_y(x,t)\,dt=P(x,y)$ (đạo hàm dưới dấu tích phân, cần $Q_x$ liên tục).
{: start="5"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\int_C\nabla f\cdot dr=f(B)-f(A)$.
- Bảo toàn ⇔ độc lập đường đi ⇔ tích phân trên mọi vòng kín bằng 0.
- Điều kiện cần $P_y=Q_x$ ($\operatorname{curl}F=0$), đủ trên miền không có lỗ.
- Tìm hàm thế: tích phân $P$ theo $x$, rồi chỉnh hàm của $y$.
</div>
