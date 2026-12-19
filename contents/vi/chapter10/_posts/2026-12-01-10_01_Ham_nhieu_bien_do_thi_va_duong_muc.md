---
layout: post
title: "Hàm nhiều biến, đồ thị và đường đồng mức"
chapter: '10'
order: 1
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Hàm hai và ba biến, miền xác định, đồ thị mặt, đường đồng mức và mặt đồng mức; đọc bản đồ đường đồng mức; hàm sản xuất Cobb–Douglas và bề mặt hàm mất mát."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tìm và mô tả hình học miền xác định của hàm hai, ba biến;
- liên hệ đồ thị $z=f(x,y)$ với bản đồ đường đồng mức $f(x,y)=c$;
- vẽ đường đồng mức của các hàm đơn giản và đọc hướng dốc, độ dốc từ khoảng cách giữa các đường;
- nhận ra mặt đồng mức của hàm ba biến và kết nối với đường đồng lượng, bề mặt hàm mất mát.

</div>

## 1. Bài toán mở đầu: Làm sao "nhìn" một hàm phụ thuộc nhiều biến?

Hãy tưởng tượng bạn đang quy hoạch một tuyến đường leo núi qua một vùng đồi phức tạp, hoặc đang huấn luyện một mô hình hồi quy tuyến tính phụ thuộc hai tham số $(w, b)$. Trong cả hai trường hợp, đại lượng cần quan tâm (độ cao $z = f(x, y)$ hoặc hàm mất mát $L(w, b)$) không còn phụ thuộc một biến $x$ duy nhất nữa.

- Nếu có $2$ biến đầu vào $(x, y)$, đồ thị là một **mặt cong** trong không gian $\mathbb{R}^3$ — nhìn từ góc này có thể bị che khuất phần khuất sau ngọn đồi.
- Nếu có $3$ biến đầu vào $(x, y, z)$ (như nhiệt độ $T(x, y, z)$ trong một căn phòng), đồ thị nằm trong không gian $\mathbb{R}^4$ mà mắt người không thể vẽ trực tiếp!

**Câu hỏi:** Làm thế nào biểu diễn một hàm hai biến trên mặt giấy phẳng $2\text{D}$ mà vẫn đọc được đỉnh, hõm, độ dốc; và làm thế nào hình dung được hàm ba biến?

## 2. Trực giác hình học: Lát cắt ngang và bản đồ địa hình

![Bản đồ đường đồng mức của f(x, y) = x^2 + 2y^2]({{ site.baseurl }}/img/chapter10/10_01_level_curves_contours.svg)
*Các đường đồng mức $x^2 + 2y^2 = c$ tạo thành họ elip đồng tâm; vùng đường đồng mức sít nhau cho biết hàm biến thiên dốc hơn.*

Câu trả lời đã được các nhà địa lý dùng từ hàng trăm năm trước: **bản đồ đường đồng mức**.

Thay vì vẽ cả ngọn núi $z = f(x, y)$ trong $3\text{D}$, ta cắt ngọn núi bằng các mặt phẳng ngang $z = c$ ở những độ cao cách đều nhau (ví dụ $c = 0, 10, 20, \dots$), rồi chiếu các giao tuyến xuống mặt phẳng $Oxy$:
- Ở nơi sườn núi **thoải**, muốn lên thêm $10\text{ m}$ độ cao phải đi ngang rất xa $\implies$ các đường đồng mức **thưa nhau**.
- Ở nơi sườn núi **dốc đứng**, chỉ cần bước ngang một đoạn ngắn độ cao đã tăng $10\text{ m}$ $\implies$ các đường đồng mức **nằm sát vào nhau**.
- Hai đường đồng mức ứng với hai độ cao khác nhau **không bao giờ cắt nhau** (tại một vị trí $(x, y)$ không thể có hai độ cao khác nhau cùng lúc).

## 3. Khám phá quy luật từ các mặt quen thuộc

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Từ hình học đến đường đồng mức).** Quan sát $3$ hàm sau và tự dự đoán hình dạng đường đồng mức trước khi xem phân tích:

1. **Nửa mặt cầu** $f(x,y) = \sqrt{9 - x^2 - y^2}$ trên miền $x^2 + y^2 \le 9$: đường đồng mức $f = c$ ($0 \le c \le 3$) là các đường tròn $x^2 + y^2 = 9 - c^2$.
   - Khi $c$ tăng đều ($0, 1, 2, 3$), bán kính $\sqrt{9 - c^2}$ giảm từ $3 \to \sqrt{8} \to \sqrt{5} \to 0$. Gần biên ($c$ nhỏ), bán kính đổi rất chậm $\implies$ các vòng tròn dày đặc ở rìa, phản ánh đúng mặt cầu dốc đứng gần xích đạo!
2. **Quả đồi elip** $f(x,y) = 100 - x^2 - 2y^2$: đường đồng mức là họ elip $x^2 + 2y^2 = 100 - c$ đồng tâm quanh đỉnh $(0, 0)$ có độ cao $100$.
3. **Yên ngựa** $g(x,y) = x^2 - y^2$: đường đồng mức là các hyperbol $x^2 - y^2 = c$; riêng tại $c = 0$ là cặp đường thẳng $y = \pm x$ cắt nhau tại điểm yên ngựa $(0, 0)$ (nơi đi dọc trục $Ox$ thì lên dốc, đi dọc trục $Oy$ thì xuống dốc).
</div>

{% include interactive-frame.html path="interactives/chapter10/level-curves.html" title="Đồ thị và đường mức" description="Mặt z = f(x, y), mặt phẳng z = c và các đường mức tương ứng." height="700px" %}

## 4. Định nghĩa và tính chất cơ bản

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **hàm hai biến** $f:D\to\mathbb R$ với $D\subset\mathbb R^2$ gán cho mỗi điểm $(x,y)\in D$ một số thực $f(x,y)$. Tập $D$ là **miền xác định**. **Đồ thị** của $f$ là mặt $\lbrace (x,y,z):z=f(x,y)\rbrace $ trong $\mathbb R^3$. **Đường đồng mức** ứng với giá trị $c$ là tập $\lbrace (x,y)\in D:f(x,y)=c\rbrace $ trong mặt phẳng.

Tương tự, với hàm ba biến $f(x,y,z)$, tập $\lbrace (x,y,z):f(x,y,z)=c\rbrace$ trong $\mathbb{R}^3$ gọi là **mặt đồng mức**.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Độ dốc của hàm tuyến tính).** Với hàm tuyến tính $f(x,y)=ax+by$ ($a,b$ không đồng thời bằng $0$), các đường đồng mức là các đường thẳng song song, vuông góc với vector $(a,b)$, và hai đường đồng mức $f=c$, $f=c+1$ cách nhau $\dfrac1{\sqrt{a^2+b^2}}$.
</div>

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh Mệnh đề 1.** Đường $ax+by=c$ là đường thẳng có vector pháp tuyến $(a,b)$. Lấy một điểm $P(x_P, y_P)$ trên đường $f=c$ (tức $ax_P + by_P = c$). Theo công thức khoảng cách từ điểm đến đường thẳng (bài 09_02), khoảng cách từ $P$ đến đường $ax+by=c+1$ là:

$$\frac{\lvert ax_P+by_P-(c+1)\rvert}{\sqrt{a^2+b^2}} = \frac{\lvert c-(c+1)\rvert}{\sqrt{a^2+b^2}} = \frac{1}{\sqrt{a^2+b^2}}.$$
</div>

**Bản chất:** Mệnh đề 1 cho thấy $f$ tăng nhanh nhất theo hướng $(a, b)$ — vuông góc với đường đồng mức — với tốc độ $\sqrt{a^2+b^2}$ mỗi đơn vị độ dài. Chương 11 sẽ khái quát kết quả này cho mọi hàm trơn qua vector **gradient** $\nabla f$, luôn vuông góc với đường đồng mức tại mọi điểm.

Đối với **hàm ba biến** $f(x,y,z)$, dù không vẽ được đồ thị trong $\mathbb{R}^4$, mặt đồng mức $f(x,y,z)=c$ đóng vai trò tương tự đường đồng mức:
- $f(x,y,z) = x^2+y^2+z^2$ có mặt đồng mức là các mặt cầu đồng tâm.
- $f(x,y,z) = x^2+y^2-z^2$ có mặt đồng mức là hyperboloid một tầng ($c>0$), mặt nón ($c=0$), hyperboloid hai tầng ($c<0$).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mặt đẳng nhiệt).** Nhiệt độ quanh một nguồn nhiệt điểm tại gốc là $T(x,y,z)=\dfrac{100}{1+x^2+y^2+z^2}$. Mặt đẳng nhiệt $T=20$ là mặt cầu $x^2+y^2+z^2=4$, bán kính $2$.
</div>

## 6. Video minh họa

{% include reel.html src="surface-and-level-curves.mp4" caption="Mặt z = f(x, y) bị mặt phẳng ngang cắt, đường mức in xuống bản đồ; camera nâng lên nhìn từ trên xuống, rồi yên ngựa; mặt nón với các vòng tròn cách đều (độ dốc không đổi), mặt phẳng nghiêng với đường mức là các đường thẳng song song, mặt khay trứng nhiều đỉnh, hõm và yên ngựa, và hướng lên dốc nhất luôn vuông góc với đường mức (video không lời, khoảng 3 phút 6 giây)." %}

{% include reel.html src="calc-1001-contour-cobbdouglas-loss.mp4" caption="Chuyên sâu: Miền xác định trên ℝ², đọc độ dốc và yên ngựa chữ X trên bản đồ đường đồng mức, hàm sản xuất Cobb–Douglas đẳng lượng và bề mặt hàm mất mát AI (video có lời, khoảng 3 phút 3 giây)." %}

## 7. Ứng dụng

**Kinh tế: hàm sản xuất Cobb–Douglas.** Sản lượng $Q(K,L)=AK^\alpha L^{1-\alpha}$ với vốn $K$, lao động $L$, $0<\alpha<1$. Các đường đồng mức $Q=c$ gọi là **đường đồng lượng**: mọi tổ hợp vốn và lao động nằm trên cùng một đường cho cùng sản lượng. Với $A=1$, $\alpha=0.3$: $Q(8,27)\approx18.74$, và $Q(16,54)\approx37.49$ (gấp đôi đầu vào thì sản lượng gấp đôi — lợi suất không đổi theo quy mô, vì $Q(tK,tL)=t^\alpha t^{1-\alpha}Q=tQ$).

**Học máy: bề mặt hàm mất mát.** Với hồi quy tuyến tính hai tham số, hàm mất mát bình phương $L(w,b)=\tfrac1n\sum(wx_i+b-y_i)^2$ là đa thức bậc hai theo $(w,b)$; các đường đồng mức là những **elip đồng tâm** quanh nghiệm tối ưu. Khi các đặc trưng có thang đo chênh lệch lớn, các elip này bị kéo dẹt, khiến thuật toán gradient descent đi zíc zắc chậm chạp — đó là lý do thực tế ta phải chuẩn hóa dữ liệu.

## 8. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm miền xác định của $f(x,y)=\ln(x-y)$ và $g(x,y)=\dfrac1{\sqrt{1-x^2-y^2}}$.
2. Mô tả đường đồng mức của $f(x,y)=y-x^2$ và $f(x,y)=xy$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Nửa mặt phẳng $y<x$; hình tròn mở $x^2+y^2<1$.
2. Các parabol $y=x^2+c$; các hyperbol $xy=c$ (với $c=0$ là hai trục toạ độ).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Vẽ phác các đường đồng mức $c=1,2,3$ của $f(x,y)=\lvert x\rvert +\lvert y\rvert $. Đồ thị của hàm này có hình dạng gì?
4. Với $Q=K^{0.3}L^{0.7}$, viết phương trình đường đồng lượng $Q=10$ dưới dạng $K$ theo $L$. Vì sao các đường đồng lượng không bao giờ cắt nhau?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Các hình vuông xoay $45^\circ$ với đỉnh $(\pm c,0)$, $(0,\pm c)$. Đồ thị là hình chóp vuông ngược (đỉnh ở gốc).
4. $K=10^{1/0.3}L^{-7/3}\approx2154\,L^{-7/3}$. Chúng không cắt nhau vì mỗi cặp $(K, L)$ chỉ cho một mức sản lượng duy nhất.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh rằng nếu $f(tx,ty)=f(x,y)$ với mọi $t>0$ (hàm thuần nhất bậc $0$) thì mọi đường đồng mức là hợp của các tia xuất phát từ gốc.
6. Mô tả các mặt đồng mức của $f(x,y,z)=z-x^2-y^2$ và của $f(x,y,z)=\dfrac{x^2+y^2}{z^2}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Nếu $f(x_0,y_0)=c$ thì $f(tx_0,ty_0)=c$ với mọi $t>0$: cả tia qua $(x_0,y_0)$ nằm trên đường đồng mức.
6. Các paraboloid $z=x^2+y^2+c$ (tịnh tiến theo $Oz$). Các mặt nón $x^2+y^2=cz^2$ (bỏ đỉnh), $c>0$; với $c=0$ là trục $Oz$ bỏ gốc.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Hai hàm $f(x,y) = x^2 + y^2$ và $g(x,y) = \sqrt{x^2 + y^2}$ đều có đường đồng mức là các đường tròn đồng tâm tại gốc. Nếu vẽ các đường đồng mức ứng với $c = 1, 2, 3, 4$, khoảng cách giữa các vòng tròn của hai hàm khác nhau thế nào, và điều đó phản ánh sự khác nhau nào về độ dốc của hai mặt?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Với $g$, bán kính các đường tròn là $1, 2, 3, 4$ (cách đều nhau $\implies$ mặt nón có độ dốc không đổi). Với $f$, bán kính là $1, \sqrt{2}, \sqrt{3}, 2$ (càng ra xa càng sít lại $\implies$ mặt paraboloid càng ra xa gốc càng dốc đứng).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy thử vẽ đường đồng mức của hàm $f(x, y) = \sin x + \sin y$ trên $[-\pi, \pi]^2$. Vị trí các cực đại địa phương, cực tiểu địa phương và các điểm yên ngựa xuất hiện ở đâu trên bản đồ đường đồng mức?
{: start="8"}

**Bổ sung (phong cách Demidovich).**

9. Tìm và mô tả hình học miền xác định của $f(x, y) = \sqrt{4 - x^2 - y^2} + \ln(x^2 + y^2 - 1)$.
10. Tìm miền xác định của $f(x, y) = \arcsin\!\left(\dfrac{y}{x}\right)$ và $g(x, y) = \ln(y - x^2)$.
11. Mô tả các đường đồng mức $f(x, y) = c$ của hàm $f(x, y) = \dfrac{x}{x^2 + y^2}$ với $c = 0$ và $c \ne 0$.
12. Mô tả các mặt đồng mức $f(x, y, z) = c$ của $f(x, y, z) = x^2 + y^2 - z^2$ trong ba trường hợp $c > 0$, $c = 0$ và $c < 0$.
13. Tìm biểu thức $f(x, y)$ biết $f\!\left(\dfrac{x}{y},\, y - x\right) = x^2 - y^2$ (với $y \ne 0$, $x \ne y$).
14. Mô tả các đường đồng mức $f(x, y) = c$ ($c \ge 0$) của hàm $f(x, y) = \min(\lvert x\rvert, \lvert y\rvert)$.
{: start="9"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

9. $1 < x^2 + y^2 \le 4$: hình vành khăn tâm $O$, bán kính trong $1$ (không lấy biên trong), bán kính ngoài $2$ (lấy biên ngoài).
10. Với $f$: $x \ne 0$ và $\lvert y\rvert \le \lvert x\rvert$ (hai góc đối đỉnh kẹp giữa $y = \pm x$, bỏ gốc $O$). Với $g$: $y > x^2$ (phần nằm phía trên parabol $y = x^2$).
11. Với $c = 0$: trục tung $x = 0$ bỏ gốc $(0, 0)$. Với $c \ne 0$: $\left(x - \frac{1}{2c}\right)^2 + y^2 = \frac{1}{4c^2}$, họ các đường tròn tiếp xúc trục $Oy$ tại $(0, 0)$ (bỏ gốc $(0, 0)$).
12. $c > 0$: hyperboloid một tầng; $c = 0$: mặt nón tròn xoay; $c < 0$: hyperboloid hai tầng.
13. Đặt $u = \frac{x}{y}$, $v = y - x \implies y = \frac{v}{1-u}$, $x = \frac{uv}{1-u}$. Khi đó $x^2 - y^2 = -v\cdot\frac{v(1+u)}{1-u} = \frac{v^2(u+1)}{u-1}$, nên $f(x, y) = \frac{y^2(x+1)}{x-1}$.
14. Với $c = 0$: hợp hai trục tọa độ $x = 0$ hoặc $y = 0$. Với $c > 0$: bốn góc vuông mở ra vô cực có đỉnh tại $(\pm c, \pm c)$ (gồm các đoạn/tia $\lvert x\rvert = c, \lvert y\rvert \ge c$ và $\lvert y\rvert = c, \lvert x\rvert \ge c$).
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hàm hai biến có đồ thị là mặt $z=f(x,y)$; đường đồng mức $f=c$ là giao tuyến với mặt phẳng ngang chiếu xuống $Oxy$.
- Đường đồng mức cách đều về giá trị: càng dày thì mặt càng dốc; các đường đồng mức khác giá trị không cắt nhau.
- Hàm tuyến tính $ax+by$: đường đồng mức song song, vuông góc với $(a,b)$, cách nhau $\tfrac1{\sqrt{a^2+b^2}}$.
- Hàm ba biến được hình dung qua mặt đồng mức $f(x,y,z)=c$; ứng dụng trong đường đồng lượng Cobb–Douglas và bề mặt hàm mất mát.
</div>
