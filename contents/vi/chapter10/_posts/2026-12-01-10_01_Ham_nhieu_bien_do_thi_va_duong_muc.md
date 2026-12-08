---
layout: post
title: "Hàm nhiều biến, đồ thị và đường mức"
chapter: '10'
order: 1
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Hàm hai và ba biến, miền xác định, đồ thị mặt, đường mức và mặt mức; đọc bản đồ đường mức; hàm sản xuất Cobb–Douglas và bề mặt hàm mất mát."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tìm miền xác định của hàm hai, ba biến;
- liên hệ đồ thị $z=f(x,y)$ với bản đồ đường mức $f(x,y)=c$;
- vẽ đường mức của các hàm đơn giản và đọc độ dốc từ khoảng cách giữa các đường;
- nhận ra mặt mức của hàm ba biến.

</div>

## Vì sao cần bài này

Hầu hết đại lượng thực tế phụ thuộc nhiều biến: nhiệt độ phụ thuộc vị trí và thời gian, sản lượng phụ thuộc vốn và lao động, hàm mất mát của mạng nơ-ron phụ thuộc hàng triệu tham số. Trước khi lấy đạo hàm, ta cần cách **nhìn** các hàm này. Bản đồ địa hình với các đường đồng mức là công cụ trực quan tốt nhất.

## Hàm nhiều biến

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **hàm hai biến** $f:D\to\mathbb R$ với $D\subset\mathbb R^2$ gán cho mỗi điểm $(x,y)\in D$ một số $f(x,y)$. $D$ là **miền xác định**. **Đồ thị** của $f$ là mặt $\lbrace (x,y,z):z=f(x,y)\rbrace $ trong $\mathbb R^3$. **Đường mức** ứng với giá trị $c$ là tập $\lbrace (x,y):f(x,y)=c\rbrace $ trong mặt phẳng.
</div>

Đường mức là hình chiếu xuống mặt phẳng $Oxy$ của giao giữa đồ thị và mặt phẳng ngang $z=c$, đúng phương pháp lát cắt của bài 09_05.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f(x,y)=\sqrt{9-x^2-y^2}$: miền xác định là hình tròn $x^2+y^2\le9$; đồ thị là nửa trên mặt cầu bán kính 3; đường mức $f=c$ ($0\le c\le3$) là đường tròn bán kính $\sqrt{9-c^2}$. Các đường tròn dày lên gần biên, nơi mặt cầu dốc đứng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $f(x,y)=100-x^2-2y^2$ (một "quả đồi"): đường mức $f=c$ là elip $x^2+2y^2=100-c$, đỉnh ở gốc với độ cao 100. $g(x,y)=x^2-y^2$ (yên ngựa): đường mức là các hyperbol $x^2-y^2=c$, và với $c=0$ là cặp đường thẳng $y=\pm x$ cắt nhau tại điểm yên ngựa.
</div>

## Đọc bản đồ đường mức

Trên bản đồ vẽ các đường mức cách đều về giá trị ($c,c+h,c+2h,\dots$), các đường càng **dày** thì hàm càng **dốc**. Hai đường mức với hai giá trị khác nhau không bao giờ cắt nhau (mỗi điểm chỉ có một giá trị của $f$).

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Với hàm tuyến tính $f(x,y)=ax+by$ ($a,b$ không đồng thời bằng 0), các đường mức là các đường thẳng song song, vuông góc với vectơ $(a,b)$, và hai đường mức $f=c$, $f=c+1$ cách nhau $\dfrac1{\sqrt{a^2+b^2}}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đường $ax+by=c$ là đường thẳng có pháp tuyến $(a,b)$. Lấy điểm $P$ trên đường $f=c$; theo công thức khoảng cách (bài 09_02, trong mặt phẳng), khoảng cách từ $P$ đến đường $ax+by=c+1$ là $\tfrac{\vert ax_P+by_P-(c+1)\vert }{\sqrt{a^2+b^2}}=\tfrac{1}{\sqrt{a^2+b^2}}$.
</div>

Như vậy hàm tăng nhanh nhất theo hướng $(a,b)$, với tốc độ $\sqrt{a^2+b^2}$ mỗi đơn vị độ dài. Chương 11 sẽ thấy với hàm bất kỳ, hướng này là **gradient**, luôn vuông góc với đường mức.

{% include interactive-frame.html path="interactives/chapter10/level-curves.html" title="Đồ thị và đường mức" description="Mặt z = f(x, y), mặt phẳng z = c và các đường mức tương ứng." height="700px" %}

## Hàm ba biến và mặt mức

Với $f(x,y,z)$, đồ thị nằm trong $\mathbb R^4$ nên không vẽ được, nhưng các **mặt mức** $f(x,y,z)=c$ thì vẽ được. Ví dụ $f=x^2+y^2+z^2$ có mặt mức là các mặt cầu; $f=x^2+y^2-z^2$ có mặt mức là các hyperboloid một tầng ($c>0$), mặt nón ($c=0$), hyperboloid hai tầng ($c<0$).

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Nhiệt độ quanh một nguồn nhiệt điểm tại gốc: $T(x,y,z)=\dfrac{100}{1+x^2+y^2+z^2}$. Mặt đẳng nhiệt $T=20$ là mặt cầu $x^2+y^2+z^2=4$, bán kính 2.
</div>

## Video ngắn

{% include reel.html src="surface-and-level-curves.mp4" caption="Mặt z = f(x, y) bị mặt phẳng ngang cắt, đường mức in xuống bản đồ; camera nâng lên nhìn từ trên xuống, rồi yên ngựa; mặt nón với các vòng tròn cách đều (độ dốc không đổi), mặt phẳng nghiêng với đường mức là các đường thẳng song song, mặt khay trứng nhiều đỉnh, hõm và yên ngựa, và hướng lên dốc nhất luôn vuông góc với đường mức (video không lời, khoảng 3 phút 6 giây)." %}

## Ứng dụng

**Kinh tế: hàm sản xuất Cobb–Douglas.** Sản lượng $Q(K,L)=AK^\alpha L^{1-\alpha}$ với vốn $K$, lao động $L$, $0<\alpha<1$. Các đường mức $Q=c$ gọi là **đường đồng lượng**: mọi tổ hợp vốn và lao động cho cùng sản lượng. Với $A=1$, $\alpha=0.3$: $Q(8,27)\approx18.74$, và $Q(16,54)\approx37.49$, gấp đôi: nhân đôi cả hai đầu vào thì sản lượng gấp đôi (lợi suất không đổi theo quy mô), vì $Q(tK,tL)=t^\alpha t^{1-\alpha}Q=tQ$.

**Học máy: bề mặt hàm mất mát.** Với hồi quy tuyến tính hai tham số, hàm mất mát bình phương $L(w,b)=\tfrac1n\sum(wx_i+b-y_i)^2$ là đa thức bậc hai theo $(w,b)$; đường mức là các elip đồng tâm quanh nghiệm tối ưu. Elip càng dẹt, gradient descent càng đi zíc zắc. Vẽ đường mức là cách nhanh nhất để hiểu vì sao cần chuẩn hoá dữ liệu.

## Bài tập

**Cơ bản.**

1. Tìm miền xác định của $f(x,y)=\ln(x-y)$ và $g(x,y)=\dfrac1{\sqrt{1-x^2-y^2}}$.
2. Mô tả đường mức của $f(x,y)=y-x^2$ và $f(x,y)=xy$.

<details markdown="1">
<summary>Đáp án</summary>

1. Nửa mặt phẳng $y<x$; hình tròn mở $x^2+y^2<1$.
2. Các parabol $y=x^2+c$; các hyperbol $xy=c$ (với $c=0$ là hai trục toạ độ).

</details>

**Trung bình.**

3. Vẽ phác các đường mức $c=1,2,3$ của $f(x,y)=\vert x\vert +\vert y\vert $. Đồ thị có hình gì?
4. Với $Q=K^{0.3}L^{0.7}$, viết phương trình đường đồng lượng $Q=10$ dưới dạng $K$ theo $L$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Các hình vuông xoay $45^\circ$ với đỉnh $(\pm c,0)$, $(0,\pm c)$. Đồ thị là hình chóp vuông ngược (đỉnh ở gốc).
4. $K=10^{1/0.3}L^{-7/3}\approx2154\,L^{-7/3}$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh rằng nếu $f(tx,ty)=f(x,y)$ với mọi $t>0$ (hàm thuần nhất bậc 0) thì mọi đường mức là hợp của các tia từ gốc.
6. Mô tả các mặt mức của $f(x,y,z)=z-x^2-y^2$ và của $f(x,y,z)=\dfrac{x^2+y^2}{z^2}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Nếu $f(x_0,y_0)=c$ thì $f(tx_0,ty_0)=c$ với mọi $t>0$: cả tia qua $(x_0,y_0)$ nằm trên đường mức.
6. Các paraboloid $z=x^2+y^2+c$ (tịnh tiến theo $Oz$). Các mặt nón $x^2+y^2=cz^2$ (bỏ đỉnh), $c>0$; với $c=0$ là trục $Oz$ bỏ gốc.
{: start="5"}

</details>

**Bổ sung (phong cách Demidovich).**

7. Tìm và mô tả hình học miền xác định của $f(x, y) = \sqrt{4 - x^2 - y^2} + \ln(x^2 + y^2 - 1)$.
8. Tìm miền xác định của $f(x, y) = \arcsin\!\left(\dfrac{y}{x}\right)$ và $g(x, y) = \ln(y - x^2)$.
9. Mô tả các đường mức $f(x, y) = c$ của hàm $f(x, y) = \dfrac{x}{x^2 + y^2}$ với $c = 0$ và $c \ne 0$.
10. Mô tả các mặt mức $f(x, y, z) = c$ của $f(x, y, z) = x^2 + y^2 - z^2$ trong ba trường hợp $c > 0$, $c = 0$ và $c < 0$.
11. Tìm biểu thức $f(x, y)$ biết $f\!\left(\dfrac{x}{y},\, y - x\right) = x^2 - y^2$ (với $y \ne 0$, $x \ne y$).
12. Mô tả các đường mức $f(x, y) = c$ ($c \ge 0$) của hàm $f(x, y) = \min(\lvert x\rvert, \lvert y\rvert)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $1 < x^2 + y^2 \le 4$: hình vành khăn tâm $O$, bán kính trong $1$ (không lấy biên trong), bán kính ngoài $2$ (lấy biên ngoài).
8. Với $f$: $x \ne 0$ và $\lvert y\rvert \le \lvert x\rvert$ (hai góc đối đỉnh kẹp giữa $y = \pm x$, bỏ gốc $O$). Với $g$: $y > x^2$ (phần nằm phía trên parabol $y = x^2$).
9. Với $c = 0$: trục tung $x = 0$ bỏ gốc $(0, 0)$. Với $c \ne 0$: $\left(x - \frac{1}{2c}\right)^2 + y^2 = \frac{1}{4c^2}$, họ các đường tròn tiếp xúc trục $Oy$ tại $(0, 0)$ (bỏ gốc $(0, 0)$).
10. $c > 0$: hyperboloid một tầng; $c = 0$: mặt nón tròn xoay; $c < 0$: hyperboloid hai tầng.
11. Đặt $u = \frac{x}{y}$, $v = y - x \implies y = \frac{v}{1-u}$, $x = \frac{uv}{1-u}$. Khi đó $x^2 - y^2 = -v\cdot\frac{v(1+u)}{1-u} = \frac{v^2(u+1)}{u-1}$, nên $f(x, y) = \frac{y^2(x+1)}{x-1}$.
12. Với $c = 0$: hợp hai trục tọa độ $x = 0$ hoặc $y = 0$. Với $c > 0$: bốn góc vuông mở ra vô cực có đỉnh tại $(\pm c, \pm c)$ (gồm các đoạn/tia $\lvert x\rvert = c, \lvert y\rvert \ge c$ và $\lvert y\rvert = c, \lvert x\rvert \ge c$).
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hàm hai biến có đồ thị là mặt $z=f(x,y)$; đường mức $f=c$ là lát cắt ngang chiếu xuống.
- Đường mức cách đều về giá trị: càng dày thì càng dốc; chúng không cắt nhau.
- Hàm tuyến tính $ax+by$: đường mức song song, vuông góc với $(a,b)$, cách nhau $\tfrac1{\sqrt{a^2+b^2}}$.
- Hàm ba biến được hình dung bằng mặt mức; ví dụ đường đồng lượng, mặt đẳng nhiệt, bề mặt hàm mất mát.
</div>
