---
layout: post
title: "Giá trị lớn nhất, nhỏ nhất trên miền đóng"
chapter: '12'
order: 2
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Định lý Weierstrass trên tập đóng bị chặn có chứng minh, quy trình điểm tới hạn bên trong và trên biên; nhiệt độ trên đĩa kim loại và hộp không nắp có diện tích nhỏ nhất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- phân biệt bài toán cực trị *địa phương* bên trong miền với bài toán GTLN/GTNN *toàn cục* trên miền đóng bị chặn;
- phát biểu và chứng minh định lý Weierstrass cho hàm hai biến;
- thực hiện quy trình $3$ bước tìm GTLN, GTNN trên miền đa giác hoặc đĩa tròn;
- xử lý bài toán tối ưu thực tế trên miền không đóng bằng lập luận hành vi ở biên/vô cực.

</div>

## 1. Bài toán mở đầu: Điểm nóng nhất trên đĩa kim loại không nằm ở chỗ bằng phẳng

Một tấm kim loại hình tròn $x^2 + y^2 \le 1$ được nung nóng với phân bố nhiệt độ $T(x, y) = x^2 + 2y^2 - x$.

Nếu bạn chỉ giải $\nabla T = (2x - 1, 4y) = 0$, bạn tìm được đúng **một** điểm tới hạn bên trong đĩa là $(1/2, 0)$ với nhiệt độ $T = -1/4$. Nhưng tại rìa đĩa $(-1, 0)$, nhiệt độ đã là $T = 2 > -1/4$! Rõ ràng điểm nóng nhất trên tấm kim loại **nằm trên biên** — nơi $\nabla T \ne 0$, giống như điểm cao nhất của một con đường dốc bị chặn lại bởi hàng rào ở rìa.

**Câu hỏi:** Khi nào một hàm nhiều biến chắc chắn đạt được giá trị lớn nhất và nhỏ nhất toàn cục trên miền $D$, và quy trình hệ thống nào đảm bảo ta không bỏ sót bất kỳ ứng viên nào?

## 2. Trực giác và Định lý Weierstrass

![Cực trị toàn cục trên miền đóng gồm điểm dừng bên trong và trên biên]({{ site.baseurl }}/img/chapter12/12_02_global_extrema_domain.svg)
*Để tìm giá trị lớn nhất, nhỏ nhất trên miền đóng $D$, cần xét cả các điểm dừng $\nabla f = 0$ bên trong lẫn các ứng viên trên biên $\partial D$.*

Ở hàm một biến trên đoạn đóng $[a, b]$, ta tìm cực trị tại $f'(x) = 0$ bên trong $(a, b)$ rồi so sánh với hai đầu mút $x = a, x = b$. Trên mặt phẳng $\mathbb{R}^2$, vai trò của đoạn $[a, b]$ là một tập $D$ vừa **đóng** (chứa trọn đường biên) vừa **bị chặn** (nằm gọn trong một hình tròn hữu hạn).

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Weierstrass trên $\mathbb{R}^2$).** Mọi hàm $f$ liên tục trên tập đóng, bị chặn $D \subset \mathbb{R}^2$ đều đạt giá trị lớn nhất và giá trị nhỏ nhất trên $D$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta dùng định lý Bolzano–Weierstrass hai chiều: mọi dãy bị chặn trong $\mathbb R^2$ có một dãy con hội tụ (trích dãy con hội tụ theo tọa độ $x$, rồi từ đó trích tiếp dãy con hội tụ theo $y$).

- *$f$ bị chặn trên:* Nếu không, với mỗi $n$ có $p_n\in D$ sao cho $f(p_n)>n$. Lấy dãy con hội tụ $p_{n_k}\to p$; do $D$ đóng nên $p\in D$. Tính liên tục kéo theo $f(p_{n_k})\to f(p)$ hữu hạn, mâu thuẫn với $f(p_{n_k}) > n_k \to \infty$.
- *Đạt giá trị lớn nhất:* Đặt $M=\sup_D f$ và chọn dãy $p_n\in D$ với $f(p_n)>M-1/n$. Trích dãy con hội tụ $p_{n_k}\to p\in D$; khi đó $f(p)=\lim f(p_{n_k})=M$. Áp dụng cho $-f$ thu được giá trị nhỏ nhất.
</div>

### Video ngắn: Giá trị lớn nhất và nhỏ nhất trên miền đóng bị chặn

{% include reel.html src="calc-1202-extrema-closed-domain.mp4" caption="Định lý Weierstrass trên miền đóng bị chặn và quy trình 3 bước vàng quét điểm dừng bên trong, đường biên và các đỉnh góc để tìm cực trị toàn cục (video có lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-1202-closed-domain-boundary.mp4" caption="Đào sâu bài toán Max & Min trên miền đóng bị chặn: quét đủ 3 vùng (điểm dừng bên trong, từng cạnh biên, đỉnh góc) với ví dụ hình chữ nhật D = [0, 3] × [0, 2] và lý do không cần Hessian để chốt cực trị toàn cục (video có lời, 3 phút 4 giây)." %}

## 3. Quy trình 3 bước và Thí nghiệm minh họa

1. **Bước 1 (Bên trong miền):** Giải $\nabla f = 0$ để tìm các điểm tới hạn nằm hẳn bên trong $D$ (cùng các điểm không khả vi nếu có).
2. **Bước 2 (Trên biên $\partial D$):** Tham số hóa từng đoạn biên (hoặc thay phương trình biên vào $f$) để đưa về bài toán GTLN/GTNN của **hàm một biến** trên đoạn đóng.
3. **Bước 3 (So sánh):** Tổng hợp mọi giá trị ứng viên từ Bước 1 và Bước 2; số lớn nhất là GTLN, số nhỏ nhất là GTNN.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Miền hình chữ nhật).** Tìm GTLN, GTNN của $f=x^2-2xy+2y$ trên $[0,3]\times[0,2]$.
- *Bên trong:* $\nabla f=(2x-2y,\,-2x+2)=0 \implies (1,1)$, $f(1,1)=1$.
- *Bốn cạnh biên:*
  - $y=0, x\in[0,3]$: $f=x^2\in[0,9]$.
  - $x=3, y\in[0,2]$: $f=9-4y\in[1,9]$.
  - $y=2, x\in[0,3]$: $f=(x-2)^2\in[0,4]$.
  - $x=0, y\in[0,2]$: $f=2y\in[0,4]$.
- *Kết luận:* Lớn nhất $9$ tại $(3,0)$, nhỏ nhất $0$ tại $(0,0)$ và $(2,2)$ — đều nằm trên biên!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Miền đĩa tròn).** $f=x^2+y^2-2x$ trên đĩa $x^2+y^2\le 4$.
- *Bên trong:* $\nabla f=(2x-2, 2y)=0 \implies (1,0)$, $f=-1$.
- *Biên $x^2+y^2=4$:* $f=4-2x$ với $x\in[-2,2]$, nhận giá trị từ $0$ đến $8$.
- *Kết luận:* Lớn nhất $8$ tại $(-2,0)$, nhỏ nhất $-1$ tại $(1,0)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Quay lại bài toán nhiệt độ mở đầu).** $T=x^2+2y^2-x$ trên đĩa $x^2+y^2\le 1$.
- *Bên trong:* $(1/2,0)$, $T=-1/4$.
- *Biên $y^2=1-x^2$:* $T=2-x^2-x$ với $x\in[-1,1]$; đạo hàm $-2x-1=0 \implies x=-1/2$, $T=9/4$; hai đầu mút $T(1)=0$, $T(-1)=2$.
- *Kết luận:* Nóng nhất $9/4$ tại $(-1/2,\pm\sqrt 3/2)$ trên biên, lạnh nhất $-1/4$ tại $(1/2,0)$ bên trong.
</div>

## 4. Ứng dụng: Tối ưu trên miền không đóng (Hộp không nắp)

Một hộp chữ nhật không nắp có thể tích $32$ cần diện tích vật liệu $S=xy+2xz+2yz$ nhỏ nhất bằng bao nhiêu? Thế $z=32/(xy)$:

$$S(x,y)=xy+\frac{64}{y}+\frac{64}{x}, \qquad x,y>0.$$

Giải $\nabla S=0$ cho $y=64/x^2, x=64/y^2 \implies x=y=4$, $z=2$, $S=48$.

**Lưu ý chặt chẽ:** Miền $x,y>0$ **không đóng và không bị chặn**, nên Định lý Weierstrass không áp dụng trực tiếp! Ta phải kiểm tra hành vi ra biên và vô cực: khi $x\to 0^+$ hoặc $y\to 0^+$, số hạng $64/x$ hoặc $64/y \to +\infty$; khi $x\to\infty$ hoặc $y\to\infty$, $xy$ hoặc một trong hai số hạng kia lớn hơn mọi mức cố định (trừ khi biến kia tiến về $0$, cũng đẩy $S\to\infty$). Do đó giá trị nhỏ nhất buộc phải đạt trên một hình vuông đóng $[\varepsilon, R]^2$, tức tại điểm tới hạn duy nhất $(4,4)$.

## 5. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm GTLN, GTNN của $f=x+y$ trên hình vuông $[0,1]^2$.
2. Tìm GTLN, GTNN của $f=xy$ trên đĩa $x^2+y^2\le 2$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Không có điểm tới hạn bên trong; lớn nhất $2$ tại $(1,1)$, nhỏ nhất $0$ tại $(0,0)$.
2. Bên trong: $(0,0)$, $f=0$. Biên $x=\sqrt 2\cos t, y=\sqrt 2\sin t$: $f=\sin 2t$. Lớn nhất $1$ tại $\pm(1,1)$, nhỏ nhất $-1$ tại $\pm(1,-1)$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tìm GTLN, GTNN của $f=x^2+y^2-x-y$ trên tam giác $x,y\ge 0$, $x+y\le 2$.
4. Chứng minh trong mọi hộp chữ nhật có nắp với thể tích $V$ cố định, hình lập phương có diện tích toàn phần nhỏ nhất.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Bên trong $(1/2,1/2)$, $f=-1/2$. Cạnh $y=0$: $x^2-x\in[-1/4,2]$; cạnh $x=0$ tương tự; cạnh $x+y=2$: $2(x-1)^2\in[0,2]$. Lớn nhất $2$ tại $(2,0),(0,2)$; nhỏ nhất $-1/2$.
4. $S=2(xy+V/x+V/y)$; $\nabla S=0$ cho $x=y=z=V^{1/3}$; lập luận biên như ví dụ hộp không nắp.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Cho ví dụ hàm liên tục trên đĩa mở $x^2+y^2<1$ không đạt GTLN, và hàm liên tục trên tập đóng không bị chặn không đạt GTNN.
6. Chứng minh: nếu $f$ liên tục trên $\mathbb R^2$ và $f(p)\to +\infty$ khi $\lVert p\rVert\to\infty$ thì $f$ đạt GTNN toàn cục trên $\mathbb R^2$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $f=x$ trên đĩa mở (tiến tới $1$ nhưng không đạt); $f=e^{-x}$ trên nửa mặt phẳng $x\ge 0$ (tiến tới $0$ nhưng không đạt).
6. Chọn $R$ đủ lớn sao cho $f(p) > f(0)$ khi $\lVert p\rVert > R$. Trên đĩa đóng bán kính $R$, $f$ đạt GTNN (Định lý 1); giá trị đó $\le f(0)$ nên cũng là GTNN trên toàn $\mathbb{R}^2$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Trong bài toán tìm GTLN của hàm **tuyến tính** $f(x, y) = ax + by + c$ trên một miền đa giác đóng lồi, vì sao ta không bao giờ phải tìm điểm tới hạn bên trong hay giữa các cạnh mà chỉ cần kiểm tra các **đỉnh** của đa giác?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Vì $\nabla f = (a, b)$ khác $0$ mọi nơi (nếu $(a,b)\ne(0,0)$), và dọc theo mỗi đoạn thẳng biên thì $f$ là hàm tuyến tính một biến nên cực trị chỉ có thể nằm tại hai đầu mút (tức các đỉnh). Đây là nguyên lý cơ bản của Quy hoạch tuyến tính!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong Ví dụ 3, khi thay đường biên $y^2 = 1 - x^2$ vào $T = x^2 + 2y^2 - x$, ta thu được $T = 2 - x^2 - x$. Tại sao cần chú ý kiểm tra kỹ cả hai đầu mút $x = \pm 1$ và giới hạn $x \in [-1, 1]$? Nếu quên điều kiện $y^2 \ge 0$ thì điều gì có thể sai?
{: start="8"}

**Luyện tập thêm (phong cách Demidovich).**

9. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y)=x^2+2y^2-2x$ trên đĩa đóng $x^2+y^2\le 4$.
10. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y)=x^3+y^3-3xy$ trên hình vuông $[0,2]^2$.
11. Tìm giá trị lớn nhất và nhỏ nhất của $f(x,y)=xy(1-x-y)$ trên tam giác đóng $x\ge 0$, $y\ge 0$, $x+y\le 1$.
12. Trong các hình hộp chữ nhật có ba mặt nằm trên ba mặt phẳng tọa độ và một đỉnh nằm trên mặt phẳng $\dfrac xa+\dfrac yb+\dfrac zc=1$ ($a,b,c>0$), tìm thể tích lớn nhất.
13. Tìm khoảng cách ngắn nhất từ điểm $(0,0,c)$ đến mặt paraboloid $z=x^2+y^2$ theo tham số $c\in\mathbb R$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

9. Bên trong $(1,0)$, $f=-1$. Biên: $f=-x^2-2x+8$ trên $[-2,2]$ đạt cực đại $9$ tại $(-1,\pm\sqrt 3)$. GTLN $9$, GTNN $-1$.
10. Bên trong $(1,1)$, $f=-1$. Trên biên đạt cực đại $8$ tại $(2,0),(0,2)$. GTLN $8$, GTNN $-1$.
11. Trên $3$ cạnh đều có $f=0$. Bên trong $(1/3,1/3)$ có $f=1/27$. GTLN $1/27$, GTNN $0$.
12. $V=xyz$ đạt cực đại tại $x=a/3, y=b/3, z=c/3$, $V_{\max}=\dfrac{abc}{27}$.
13. $D(r)=r^2+(r^2-c)^2$ ($r\ge 0$): nếu $c\le \tfrac12$, khoảng cách nhỏ nhất $\lvert c\rvert$ tại $r=0$; nếu $c>\tfrac12$, khoảng cách $\sqrt{c-\tfrac14}$ tại $r^2=c-\tfrac12$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định lý Weierstrass:** hàm liên tục trên tập đóng, bị chặn luôn đạt GTLN và GTNN.
- **Quy trình $3$ bước:** điểm tới hạn bên trong $\to$ cực trị trên biên $\to$ so sánh tất cả.
- **Miền không đóng:** phải kiểm tra thêm giới hạn khi tiến ra biên hoặc vô cực.
</div>
