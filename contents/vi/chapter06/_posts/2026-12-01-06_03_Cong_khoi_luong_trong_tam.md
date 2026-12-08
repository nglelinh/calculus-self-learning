---
layout: post
title: "Công, khối lượng và trọng tâm"
chapter: '06'
order: 3
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Biến bài toán cộng nhiều phần nhỏ thành tích phân: công của lực biến thiên, công bơm nước, khối lượng thanh không đồng chất, trọng tâm và định lý Pappus."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính công của lực biến thiên, công kéo dây cáp và công bơm chất lỏng;
- tính khối lượng và khối tâm của thanh có mật độ thay đổi;
- tính trọng tâm của miền phẳng và dùng định lý Pappus để tính thể tích;
- liên hệ khối tâm với kỳ vọng trong xác suất và tâm cụm trong học máy.

</div>

## Vì sao cần bài này

Công bằng lực nhân quãng đường khi lực không đổi. Khi kéo lò xo, lực tăng dần; khi bơm nước ra khỏi bồn, mỗi lớp nước phải nâng một độ cao khác nhau. Cách làm vẫn như bài 06_01: chia thành phần nhỏ mà trên đó đại lượng gần như không đổi, rồi tích phân.

## Công

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Công của lực biến thiên).** Lực $F(x)$ liên tục tác dụng dọc trục $x$ từ $a$ đến $b$ sinh công

$$W=\int_a^bF(x)\,dx .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lò xo).** Lực 10 N kéo lò xo giãn 5 cm. Theo định luật Hooke $F=kx$, nên $k=\tfrac{10}{0.05}=200$ N/m. Công để kéo từ độ giãn 5 cm đến 15 cm:

$$W=\int_{0.05}^{0.15}200x\,dx=100\,(0.15^2-0.05^2)=2\ \text{J}.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kéo dây cáp).** Dây cáp dài 20 m, nặng 2 kg/m, treo thẳng từ nóc nhà. Kéo toàn bộ dây lên nóc. Đoạn dây nhỏ dài $dy$ ở cách nóc $y$ mét có trọng lượng $2\cdot9.8\,dy$ và phải nâng $y$ mét:

$$W=\int_0^{20}19.6\,y\,dy=19.6\cdot200=3920\ \text{J}.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bơm nước).** Bồn trụ bán kính 1 m, cao 3 m, đầy nước ($\rho=1000$ kg/m³). Bơm hết nước qua miệng bồn. Lớp nước dày $dy$ ở độ cao $y$ có khối lượng $\rho\pi\cdot1^2\,dy$ và phải nâng $3-y$ mét:

$$W=\int_0^3\rho g\pi(3-y)\,dy=1000\cdot9.8\cdot\pi\cdot4.5\approx1.39\cdot10^5\ \text{J}.$$

</div>

## Khối lượng và khối tâm

Thanh nằm trên $[a,b]$ với mật độ (kg/m) $\rho(x)$. Đoạn nhỏ $dx$ có khối lượng $\rho(x)\,dx$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Khối lượng, khối tâm của thanh).**

$$m=\int_a^b\rho(x)\,dx,\qquad\bar x=\frac1m\int_a^bx\,\rho(x)\,dx .$$

</div>

$\bar x$ là điểm mà thanh cân bằng: tổng mômen $\int(x-\bar x)\rho(x)\,dx$ bằng 0.

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Thanh trên $[0,2]$ với $\rho=1+x^2$. $m=\int_0^2(1+x^2)\,dx=\tfrac{14}3$, $\int_0^2x(1+x^2)\,dx=2+4=6$, nên $\bar x=\tfrac{6}{14/3}=\tfrac97\approx1.29$, lệch về phía đầu nặng hơn.
</div>

## Trọng tâm miền phẳng và định lý Pappus

Với tấm phẳng đồng chất chiếm miền dưới $y=f(x)\ge0$, $a\le x\le b$, diện tích $A$: dải hẹp tại $x$ có diện tích $f\,dx$ và trọng tâm ở độ cao $f/2$. Do đó

$$\bar x=\frac1A\int_a^bx\,f(x)\,dx,\qquad\bar y=\frac1A\int_a^b\frac{f(x)^2}2\,dx .$$

<div class="textbook-example" markdown="1">
**Ví dụ 5.** Miền dưới $y=x^2$, $0\le x\le1$: $A=\tfrac13$, $\bar x=3\int_0^1x^3\,dx=\tfrac34$, $\bar y=3\int_0^1\tfrac{x^4}2\,dx=\tfrac3{10}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Pappus).** Quay một miền phẳng diện tích $A$ quanh một trục nằm trong mặt phẳng và không cắt miền, thể tích vật thể bằng $A$ nhân quãng đường trọng tâm đi được:

$$V=2\pi\bar r\,A,$$

với $\bar r$ là khoảng cách từ trọng tâm đến trục.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (quay quanh trục $x$, miền dưới $y=f$).** Theo phương pháp đĩa, $V=\pi\int_a^bf^2\,dx=2\pi\int_a^b\tfrac{f^2}2\,dx=2\pi\bar yA$.
</div>

Kiểm tra với ví dụ 5: $2\pi\cdot\tfrac3{10}\cdot\tfrac13=\tfrac\pi5=\pi\int_0^1x^4\,dx$. Với hình xuyến (bài 06_01, bài tập 5): $V=2\pi R\cdot\pi r^2$, không cần tích phân.

{% include interactive-frame.html path="interactives/chapter06/centroid.html" title="Trọng tâm và định lý Pappus" description="Kéo điểm tựa tìm chỗ cân bằng; kéo trục quay để kiểm tra Pappus." height="760px" %}

## Ứng dụng

**Xây dựng: áp lực lên đập.** Áp suất ở độ sâu $y$ là $\rho gy$. Tấm chắn hình chữ nhật rộng 10 m, ngập sâu 5 m chịu lực $F=\int_0^5\rho g\,y\cdot10\,dy=1000\cdot9.8\cdot10\cdot12.5\approx1.23\cdot10^6$ N. Lực tăng theo bình phương độ sâu, nên chân đập phải dày hơn đỉnh.

**Xác suất: khối tâm là kỳ vọng.** Nếu $\rho$ là mật độ xác suất ($m=1$), khối tâm $\bar x=\int x\rho(x)\,dx$ chính là kỳ vọng $E[X]$. Mômen quán tính $\int(x-\bar x)^2\rho\,dx$ chính là phương sai.

**Học máy: tâm cụm.** Trong thuật toán k-means, tâm của mỗi cụm là trung bình (khối tâm) của các điểm trong cụm, bản rời rạc của $\bar x=\tfrac1m\int x\rho$.

## Bài tập

**Cơ bản.**

1. Lực 6 N kéo lò xo giãn 3 cm. Tính công kéo lò xo từ trạng thái tự nhiên đến khi giãn 10 cm.
2. Thanh trên $[0,3]$ có mật độ $\rho=3-x$. Tính khối lượng và khối tâm.

<details markdown="1">
<summary>Đáp án</summary>

1. $k=200$ N/m, $W=\int_0^{0.1}200x\,dx=1$ J.
2. $m=\tfrac92$, $\int_0^3x(3-x)\,dx=\tfrac92$, nên $\bar x=1$.

</details>

**Trung bình.**

3. Tìm trọng tâm tam giác dưới $y=x$, $0\le x\le1$.
4. Bát hình bán cầu bán kính $R$ đầy nước. Tính công bơm hết nước qua miệng bát.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $A=\tfrac12$, $\bar x=2\int_0^1x^2\,dx=\tfrac23$, $\bar y=2\int_0^1\tfrac{x^2}2\,dx=\tfrac13$.
4. Ở độ sâu $s$ dưới miệng, lớp nước có bán kính $\sqrt{R^2-s^2}$, nâng $s$ mét: $W=\rho g\pi\int_0^R(R^2-s^2)s\,ds=\dfrac{\rho g\pi R^4}4$.
{: start="3"}

</details>

**Nâng cao.**

5. Chứng minh trọng tâm nửa hình tròn bán kính $R$ (phần $y\ge0$) có $\bar y=\dfrac{4R}{3\pi}$, rồi dùng Pappus để suy ra thể tích hình cầu.
6. Dùng Pappus tính thể tích vật thể tạo bởi quay hình vuông cạnh 2, tâm $(5,0)$, cạnh song song với các trục, quanh trục $y$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $A=\tfrac{\pi R^2}2$, $\int_{-R}^R\tfrac{R^2-x^2}2\,dx=\tfrac{2R^3}3$, nên $\bar y=\tfrac{4R}{3\pi}$. Quay quanh trục $x$: $V=2\pi\cdot\tfrac{4R}{3\pi}\cdot\tfrac{\pi R^2}2=\tfrac43\pi R^3$.
6. $A=4$, $\bar r=5$: $V=2\pi\cdot5\cdot4=40\pi$.
{: start="5"}

</details>

**Bài tập bổ sung (phong cách Demidovich).**

7. Một sợi dây xích dài $10\text{ m}$ có khối lượng riêng tuyến tính $4\text{ kg/m}$ treo thẳng đứng từ mép mái nhà. Tính công kéo toàn bộ dây xích lên mái (lấy $g=9.8\text{ m/s}^2$).
8. Một bể hình nón ngược đỉnh hướng xuống, bán kính miệng $R=3\text{ m}$, chiều cao $H=6\text{ m}$, chứa đầy nước ($\rho=1000\text{ kg/m}^3$). Tính công bơm toàn bộ nước lên miệng bể.
9. Tính khối lượng và khối tâm của thanh nằm trên $[0,\pi]$ có mật độ $\rho(x)=1+\sin x$.
10. Tìm trọng tâm của miền phẳng đồng chất giới hạn bởi $y=x^2$ và $y=\sqrt{x}$ ($0\le x\le 1$).
11. Tìm trọng tâm của nửa đường tròn mảnh đồng chất $x^2+y^2=R^2$, $y\ge 0$.
12. Áp dụng định lý Pappus–Guldinus về diện tích mặt tròn xoay để tính diện tích mặt hình xuyến tạo bởi quay đường tròn $(x-R)^2+y^2=r^2$ ($0<r<R$) quanh trục $Oy$.
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. $W=\int_0^{10} 4g\,x\,dx = 200g = 1960\text{ J}$.
8. Tại độ cao $y\in[0,6]$ từ đỉnh, bán kính $r=\dfrac{y}{2}$, quãng đường nâng $6-y$: $W=\rho g\pi\int_0^6\dfrac{y^2}{4}(6-y)\,dy = 27\pi\rho g \approx 8.31\times 10^5\text{ J}$.
9. $M=\int_0^\pi(1+\sin x)\,dx = \pi+2$; $\int_0^\pi x(1+\sin x)\,dx = \dfrac{\pi^2}{2}+\pi$. Vậy $\bar{x}=\dfrac{\pi^2+2\pi}{2(\pi+2)}$.
10. Diện tích $A=\dfrac{1}{3}$. $\bar{x}=3\int_0^1 x(\sqrt{x}-x^2)\,dx = \dfrac{9}{20}$; theo đối xứng qua $y=x$, $\bar{y}=\dfrac{9}{20}$.
11. $\bar{x}=0$. Độ dài $L=\pi R$, $\bar{y}=\dfrac{1}{\pi R}\int_0^\pi (R\sin t)R\,dt = \dfrac{2R}{\pi}$.
12. Chu vi $L=2\pi r$, trọng tâm $(R,0)$ đi quãng đường $2\pi R$, nên $S=(2\pi r)(2\pi R)=4\pi^2 Rr$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Công: $W=\int F(x)\,dx$. Bơm chất lỏng: tích phân (trọng lượng lớp mỏng) × (độ cao phải nâng).
- Thanh: $m=\int\rho$, $\bar x=\tfrac1m\int x\rho$.
- Miền dưới $y=f$: $\bar x=\tfrac1A\int xf$, $\bar y=\tfrac1A\int\tfrac{f^2}2$.
- Pappus: $V=2\pi\bar rA$.
- Khối tâm của mật độ xác suất là kỳ vọng; mômen quán tính là phương sai.
</div>
