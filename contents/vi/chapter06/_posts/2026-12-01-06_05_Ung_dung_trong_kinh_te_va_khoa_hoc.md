---
layout: post
title: "Ứng dụng trong kinh tế và khoa học"
chapter: '06'
order: 5
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Thặng dư tiêu dùng và thặng dư sản xuất, giá trị tương lai của dòng thu nhập, tổng lượng từ tốc độ thay đổi, lưu lượng máu và phương pháp pha loãng chất chỉ thị."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính điểm cân bằng thị trường, thặng dư tiêu dùng và thặng dư sản xuất;
- tính giá trị hiện tại và giá trị tương lai của một dòng thu nhập liên tục;
- tính tổng lượng thay đổi từ tốc độ thay đổi (điện lượng, lượng nước, dân số);
- lập tích phân cho lưu lượng chất lỏng trong ống và cho cung lượng tim.

</div>

## Vì sao cần bài này

Định lý cơ bản (bài 04_03) có một cách đọc rất thực tế: **tích phân của tốc độ thay đổi bằng tổng lượng thay đổi**,

$$\int_a^bF'(t)\,dt=F(b)-F(a).$$

Tốc độ có thể là chi phí biên, dòng tiền, cường độ dòng điện, lưu lượng nước, tốc độ sinh trưởng. Bài này tập hợp các ứng dụng hay gặp ngoài hình học và cơ học.

## Thặng dư tiêu dùng và thặng dư sản xuất

Hàm cầu $p=D(q)$ cho biết người mua sẵn sàng trả giá $p$ cho đơn vị thứ $q$; hàm cung $p=S(q)$ cho biết người bán chấp nhận giá $p$ cho đơn vị thứ $q$. Tại điểm cân bằng $(q^*,p^*)$, $D(q^*)=S(q^*)=p^*$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Thặng dư).**

$$CS=\int_0^{q^*}\bigl(D(q)-p^*\bigr)\,dq,\qquad PS=\int_0^{q^*}\bigl(p^*-S(q)\bigr)\,dq .$$

</div>

$CS$ là tổng khoản "tiết kiệm" của những người mua sẵn sàng trả nhiều hơn $p^*$; $PS$ là tổng khoản "lời thêm" của những người bán chấp nhận giá thấp hơn $p^*$. Trên đồ thị, đó là hai miền giữa đường cầu (cung) và đường ngang $p=p^*$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $D(q)=100-0.5q$, $S(q)=20+0.3q$ (nghìn đồng). Cân bằng: $100-0.5q=20+0.3q$, nên $q^*=100$, $p^*=50$.

$$CS=\int_0^{100}(50-0.5q)\,dq=5000-2500=2500,\qquad PS=\int_0^{100}(30-0.3q)\,dq=3000-1500=1500$$

(nghìn đồng). Tổng phúc lợi $4000$. Một mức thuế hay giá trần làm $q$ khác $q^*$ và làm giảm tổng này; phần giảm gọi là tổn thất vô ích.
</div>

## Dòng thu nhập liên tục

Một dòng tiền với tốc độ $R(t)$ (đồng/năm), lãi suất liên tục $r$. Khoản nhỏ $R(t)\,dt$ nhận tại thời điểm $t$ có giá trị hiện tại $R(t)e^{-rt}\,dt$ và giá trị tại thời điểm $T$ là $R(t)e^{r(T-t)}\,dt$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2.**

$$PV=\int_0^TR(t)e^{-rt}\,dt,\qquad FV=\int_0^TR(t)e^{r(T-t)}\,dt=e^{rT}PV .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Gửi đều 10 triệu đồng/năm trong 5 năm, lãi suất liên tục 6%:

$$FV=\int_0^510e^{0.06(5-t)}\,dt=\frac{10}{0.06}\left(e^{0.3}-1\right)\approx58.31\ \text{triệu đồng},$$

so với 50 triệu tiền gốc.
</div>

## Tổng lượng từ tốc độ

<div class="textbook-example" markdown="1">
**Ví dụ 3.**

- **Lượng nước.** Nước chảy vào bồn với lưu lượng $2+\sin t$ (lít/phút). Trong $\pi$ phút đầu, lượng nước vào là $\int_0^\pi(2+\sin t)\,dt=2\pi+2\approx8.28$ lít.
- **Điện lượng.** $Q=\int_{t_1}^{t_2}i(t)\,dt$ (bài 05_02).
- **Dân số.** Nếu tốc độ sinh là $b(t)$ và tốc độ tử là $d(t)$ (người/năm), thay đổi dân số trên $[0,T]$ là $\int_0^T\bigl(b(t)-d(t)\bigr)\,dt$.
</div>

## Ứng dụng trong y sinh và học máy

**Lưu lượng máu (định luật Poiseuille).** Trong mạch máu bán kính $R$, dài $\ell$, chênh áp $P$, độ nhớt $\eta$, vận tốc máu ở khoảng cách $r$ đến tâm là $v(r)=\dfrac{P}{4\eta\ell}(R^2-r^2)$. Vành khuyên bán kính $r$, dày $dr$ có diện tích $2\pi r\,dr$, nên lưu lượng

$$F=\int_0^Rv(r)\,2\pi r\,dr=\frac{\pi P}{2\eta\ell}\int_0^R(R^2r-r^3)\,dr=\frac{\pi PR^4}{8\eta\ell}.$$

Lưu lượng tỉ lệ với $R^4$: mạch hẹp đi 10% thì lưu lượng giảm khoảng 34%.

**Cung lượng tim (pha loãng chất chỉ thị).** Tiêm $A$ mg chất chỉ thị vào tĩnh mạch, đo nồng độ $c(t)$ ở động mạch. Lưu lượng tim $F$ (lít/giây) thoả $A=F\int_0^Tc(t)\,dt$. Với $A=3$ mg và $c(t)=\tfrac{t(10-t)}5$ mg/L trên $[0,10]$ giây: $\int_0^{10}c\,dt=\tfrac{100}3$, nên $F=\tfrac{3}{100/3}=0.09$ L/s, tức 5.4 L/phút, trong khoảng bình thường của người trưởng thành lúc nghỉ.

**Học máy: integrated gradients.** Để giải thích dự đoán $F(x)$ của một mô hình, phương pháp integrated gradients so sánh với một điểm gốc $x\'$ và tích phân đạo hàm dọc đoạn thẳng nối chúng: với một biến, $\text{IG}=(x-x\')\int_0^1F\'\bigl(x\'+\alpha(x-x\')\bigr)\,d\alpha=F(x)-F(x\')$ (đổi biến và định lý cơ bản). Tính chất "tổng các đóng góp bằng thay đổi của đầu ra" chính là định lý cơ bản.

## Bài tập

**Cơ bản.**

1. Cầu $D(q)=50-q^2$, giá thị trường $p^*=25$. Tính thặng dư tiêu dùng.
2. Cầu $D(q)=120-2q$, cung $S(q)=3q$. Tìm điểm cân bằng, $CS$ và $PS$.

<details markdown="1">
<summary>Đáp án</summary>

1. $q^*=5$; $CS=\int_0^5(25-q^2)\,dq=125-\tfrac{125}3=\tfrac{250}3\approx83.3$.
2. $q^*=24$, $p^*=72$. $CS=\tfrac12\cdot24\cdot48=576$, $PS=\tfrac12\cdot24\cdot72=864$.

</details>

**Trung bình.**

3. Một nhà máy thải chất ô nhiễm với tốc độ $r(t)=50e^{-0.1t}$ (tấn/năm). Tính tổng lượng thải trong 10 năm đầu, và tổng lượng nếu kéo dài mãi mãi.
4. Một dòng thu nhập $R(t)=20e^{0.03t}$ (triệu đồng/năm) trong 10 năm, lãi suất liên tục 8%. Tính giá trị hiện tại.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\int_0^{10}50e^{-0.1t}\,dt=500(1-e^{-1})\approx316$ tấn; mãi mãi: $500$ tấn.
4. $PV=\int_0^{10}20e^{-0.05t}\,dt=400(1-e^{-0.5})\approx157.4$ triệu đồng.
{: start="3"}

</details>

**Nâng cao.**

5. Đường cong Lorenz $L(p)=p^2$. Tính hệ số Gini $G=1-2\int_0^1L$. Với $L(p)=p^k$, Gini bằng bao nhiêu và khi nào bằng 0?
6. Theo Poiseuille, cần tăng bán kính mạch bao nhiêu phần trăm để lưu lượng tăng gấp đôi (cùng chênh áp)?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $G=1-\tfrac23=\tfrac13$. Với $p^k$: $G=1-\tfrac2{k+1}=\tfrac{k-1}{k+1}$, bằng 0 khi $k=1$ (bình đẳng hoàn toàn).
6. $R^4$ gấp đôi nên $R$ tăng $2^{1/4}\approx1.189$ lần, tức khoảng 19%.
{: start="5"}

</details>

## Bài tập tổng hợp Demidovich (Chương 6)

Tuyển chọn $10$ bài tập Ứng dụng Hình học & Cơ học của Tích phân từ Demidovich (Chương 5, §7–§12):

1. Tính diện tích hình phẳng giới hạn bởi $y = x^2$ và $y = \sqrt{x}$.
2. Tính diện tích hình phẳng giới hạn bởi parabol $y^2 = 2x$ và đường thẳng $y = x - 4$.
3. Tính diện tích một nhịp của đường cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$.
4. Tính diện tích miền giới hạn bởi đường hình tim $r = a(1 + \cos\varphi)$.
5. Tính độ dài cung parabol $y = x^2$ từ $x = 0$ đến $x = 1$.
6. Tính độ dài toàn phần của đường astroid $x^{2/3} + y^{2/3} = a^{2/3}$.
7. Tính thể tích khối tròn xoay khi quay $y = \sin x$ ($0 \le x \le \pi$) quanh trục $Ox$.
8. Tính diện tích mặt cầu bán kính $R$ bằng cách quay nửa đường tròn quanh trục $Ox$.
9. Tìm trọng tâm của nửa hình tròn đồng chất bán kính $R$ nằm phía trên trục $Ox$.
10. Tính công cần thiết để bơm hết nước ra khỏi một bể hình nón ngược bán kính $R$, chiều cao $H$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 6)</summary>

1. $\int_0^1(\sqrt{x}-x^2)\,dx = \dfrac{1}{3}$.
2. Giao điểm $y = -2, y = 4$: $\int_{-2}^4(y+4 - y^2/2)\,dy = 18$.
3. $3\pi a^2$.
4. $\tfrac{1}{2}\int_0^{2\pi} a^2(1+\cos\varphi)^2\,d\varphi = \dfrac{3\pi a^2}{2}$.
5. $\int_0^1 \sqrt{1+4x^2}\,dx = \dfrac{\sqrt{5}}{2} + \dfrac{1}{4}\ln(2+\sqrt{5})$.
6. $6a$.
7. $\pi\int_0^\pi \sin^2 x\,dx = \dfrac{\pi^2}{2}$.
8. $4\pi R^2$.
9. $(0, \tfrac{4R}{3\pi})$.
10. $\tfrac{1}{12}\pi\rho g R^2 H^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tích phân của tốc độ thay đổi bằng tổng lượng thay đổi.
- $CS=\int_0^{q^*}(D-p^*)$, $PS=\int_0^{q^*}(p^*-S)$.
- Dòng tiền liên tục: $PV=\int Re^{-rt}\,dt$, $FV=e^{rT}PV$.
- Lưu lượng trong ống: tích phân vận tốc trên các vành khuyên $2\pi r\,dr$; Poiseuille cho $F\propto R^4$.
- Cung lượng tim: $F=A/\int c(t)\,dt$.
</div>
