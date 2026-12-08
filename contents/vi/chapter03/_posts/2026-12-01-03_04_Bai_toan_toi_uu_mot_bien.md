---
layout: post
title: "Bài toán tối ưu một biến"
chapter: '03'
order: 4
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Lập hàm mục tiêu từ đề bài, tìm max và min kể cả ở biên: rào đất, lon nước tốn ít vật liệu nhất, định luật khúc xạ Snell, lợi nhuận và bình phương tối thiểu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chuyển một bài toán thực tế thành bài toán tìm max, min của một hàm một biến trên một miền xác định rõ;
- tìm nghiệm tối ưu và kiểm tra nó là max hay min toàn cục, kể cả ở biên;
- suy ra định luật khúc xạ Snell từ nguyên lý thời gian ngắn nhất;
- giải bài toán bình phương tối thiểu một tham số, bước đầu của hồi quy tuyến tính.

</div>

## Vì sao cần bài này

Một lon nước ngọt chứa 330 ml. Nhà sản xuất muốn dùng ít nhôm nhất. Lon thấp và to, hay cao và mảnh? Đây là bài toán: trong mọi hình trụ có thể tích 330 cm³, tìm hình có diện tích toàn phần nhỏ nhất. Hầu hết bài toán "tốt nhất" trong kỹ thuật và kinh tế đi theo cùng một quy trình.

## Quy trình

1. Đặt biến, ghi đơn vị. Viết đại lượng cần tối ưu theo các biến.
2. Dùng ràng buộc để đưa về một biến. Xác định miền của biến (thường là một khoảng hoặc đoạn).
3. Tìm điểm tới hạn. Nếu miền là đoạn, so sánh với giá trị ở hai đầu.
4. Chứng minh đó là max hoặc min toàn cục: so sánh giá trị, hoặc dùng dấu $f\'$, hoặc hàm lồi (bài 03_02).
5. Trả lời câu hỏi ban đầu, có đơn vị, kiểm tra tính hợp lý.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Một điểm tới hạn duy nhất).** Cho $f$ khả vi trên khoảng $I$ và có đúng một điểm tới hạn $c$ trong $I$. Nếu $c$ là cực tiểu địa phương thì $c$ là cực tiểu toàn cục trên $I$ (tương tự cho cực đại).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử có $d\in I$, chẳng hạn $d>c$, với $f(d)<f(c)$. Vì $c$ là cực tiểu địa phương, có $\delta>0$ để $f(x)\ge f(c)$ trên $[c,c+\delta]$. Trên $[c,d]$, $f$ đạt max tại một điểm $e$, và $f(e)\ge f(c)>f(d)$ nên $e\ne d$. Nếu $e\in(c,d)$ thì theo Fermat $f\'(e)=0$: một điểm tới hạn thứ hai. Nếu $e=c$ thì $f\le f(c)$ trên $[c,d]$, kết hợp với trên ta có $f$ hằng trên $[c,c+\delta]$, nên mọi điểm của $(c,c+\delta)$ đều là điểm tới hạn. Cả hai trường hợp đều mâu thuẫn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Rào đất ven sông).** Có 100 m lưới để rào một mảnh đất hình chữ nhật dọc bờ sông (cạnh giáp sông không cần rào). Diện tích lớn nhất bao nhiêu?

Gọi $x$ là cạnh vuông góc với sông. Cạnh song song dài $100-2x$. Diện tích $A(x)=x(100-2x)$, $x\in[0,50]$. $A\'(x)=100-4x=0$ tại $x=25$. $A(0)=A(50)=0$, $A(25)=1250$. Diện tích lớn nhất $1250$ m², với kích thước $25\times50$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Lon nước).** Hình trụ bán kính $r$, chiều cao $h$, thể tích $V=\pi r^2h=330$. Diện tích toàn phần

$$S=2\pi r^2+2\pi rh=2\pi r^2+\frac{2V}r,\qquad r>0 .$$

$S\'(r)=4\pi r-\dfrac{2V}{r^2}=0$ khi $r^3=\dfrac V{2\pi}$, tức $r=\left(\tfrac{330}{2\pi}\right)^{1/3}\approx3{,}745$ cm. Khi đó $h=\dfrac V{\pi r^2}=2r\approx7{,}49$ cm và $S\approx264{,}4$ cm². $S\'\'=4\pi+\dfrac{4V}{r^3}>0$ nên $S$ lồi trên $(0,\infty)$, đây là min toàn cục.

Kết luận: lon tốn ít vật liệu nhất có chiều cao bằng đường kính. Với $r=3{,}3$ cm, gần cỡ lon thật, $S\approx268{,}4$ cm², chỉ hơn tối ưu 1,5%. Lon thật cao hơn vì nắp và đáy làm dày hơn thân, và vì lon mảnh dễ cầm.
</div>

## Video ngắn

{% include reel.html src="optimal-can.mp4" caption="Lon nước tiết kiệm nhất: lon trụ thể tích 330 cm³, đổi bán kính; diện tích nhỏ nhất khi chiều cao bằng đường kính, lúc đó A′(r) = 0; A'' > 0 xác nhận cực tiểu, nắp đắt gấp đôi cho h = 4r, đổi thể tích mà h = 2r vẫn giữ, so với hộp lập phương và quả cầu, và đáy phẳng: lệch bán kính 10% chỉ tốn thêm khoảng 1% (video không lời, khoảng 3 phút 12 giây)." %}

## Ứng dụng

**Vật lý: định luật Snell từ nguyên lý Fermat.** Ánh sáng đi từ điểm $A$ (cao $a$ trên mặt nước) đến điểm $B$ (sâu $b$ dưới mặt nước), hai điểm cách nhau $d$ theo phương ngang; vận tốc trong không khí $v_1$, trong nước $v_2$. Nếu tia cắt mặt nước tại hoành độ $x$, thời gian đi là

$$T(x)=\frac{\sqrt{a^2+x^2}}{v_1}+\frac{\sqrt{b^2+(d-x)^2}}{v_2} .$$

$T\'(x)=\dfrac{x}{v_1\sqrt{a^2+x^2}}-\dfrac{d-x}{v_2\sqrt{b^2+(d-x)^2}}=\dfrac{\sin\theta_1}{v_1}-\dfrac{\sin\theta_2}{v_2}$, với $\theta_1,\theta_2$ là góc tới và góc khúc xạ. $T\'=0$ cho $\dfrac{\sin\theta_1}{v_1}=\dfrac{\sin\theta_2}{v_2}$: định luật Snell. Cả hai số hạng của $T$ đều lồi, nên điểm dừng là min toàn cục.

**Kinh tế: giá bán tối ưu.** Cầu $p=100-0{,}5q$ (nghìn đồng), chi phí $C=20q+500$. Lợi nhuận $P(q)=(100-0{,}5q)q-20q-500=80q-0{,}5q^2-500$, $P\'=80-q=0$ tại $q=80$, giá $p=60$, lợi nhuận $2700$. $P\'\'=-1<0$ nên là max.

**Học máy: bình phương tối thiểu một tham số.** Tìm $w$ để đường $y=wx$ khớp nhất với dữ liệu $(1,2),(2,3),(3,7)$ theo nghĩa cực tiểu $L(w)=\sum(y_i-wx_i)^2$. $L\'(w)=-2\sum x_i(y_i-wx_i)=0$ cho

$$w=\frac{\sum x_iy_i}{\sum x_i^2}=\frac{2+6+21}{1+4+9}=\frac{29}{14}\approx2{,}071 .$$

$L\'\'=2\sum x_i^2>0$, nên đây là min toàn cục. Hồi quy tuyến tính nhiều biến (chương 12) làm đúng việc này với gradient.

## Bài tập

**Mức cơ bản.**

1. Hai số dương có tổng 20. Tích lớn nhất bằng bao nhiêu?
2. Tìm điểm trên parabol $y=x^2$ gần điểm $(0,2)$ nhất.

<details markdown="1">
<summary>Đáp án</summary>

1. $x(20-x)$ lớn nhất khi $x=10$: tích $100$.
2. Cực tiểu $D(x)=x^2+(x^2-2)^2$: $D\'=2x(2x^2-3)=0$, $x=\pm\sqrt{3/2}$. Điểm $(\pm\sqrt{1{,}5};\ 1{,}5)$, khoảng cách $\tfrac{\sqrt7}2\approx1{,}32$.

</details>

**Mức vận dụng.**

3. Từ tấm bìa vuông cạnh 12 cm, cắt bốn hình vuông cạnh $x$ ở bốn góc rồi gấp thành hộp không nắp. Tìm $x$ để thể tích lớn nhất.
4. Một cửa sổ gồm hình chữ nhật và nửa hình tròn phía trên, chu vi 6 m. Tìm bán kính để cửa sổ có diện tích lớn nhất.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $V=x(12-2x)^2$, $x\in[0,6]$. $V\'=(12-2x)(12-6x)=0$ tại $x=2$. $V=128$ cm³.
4. Chiều rộng $2r$, chiều cao $h$: $2r+2h+\pi r=6$. $A=2rh+\tfrac12\pi r^2=r(6-2r-\pi r)+\tfrac12\pi r^2$. $A\'=6-4r-\pi r=0$, $r=\tfrac6{4+\pi}\approx0{,}84$ m.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh rằng với lon có thể tích $V$ mà nắp và đáy dày gấp $k$ lần thân, lượng vật liệu nhỏ nhất khi $h=2kr$.
6. Tổng quát hoá bài bình phương tối thiểu: tìm $b$ cực tiểu $\sum(y_i-b)^2$. Còn $\sum\lvert y_i-b\rvert$ thì sao?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Vật liệu tỉ lệ $M=2k\pi r^2+2\pi rh=2k\pi r^2+\tfrac{2V}r$. $M\'=0$ cho $r^3=\tfrac V{2k\pi}$, tức $\pi r^2h=V=2k\pi r^3$, $h=2kr$.
6. $b=\bar y$ (trung bình). Với trị tuyệt đối, đạo hàm (khi tồn tại) là số điểm $y_i<b$ trừ số điểm $y_i>b$; cực tiểu tại trung vị.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm diện tích lớn nhất của hình chữ nhật nội tiếp trong nửa đường tròn bán kính $R$ (hai đỉnh nằm trên đường kính, hai đỉnh trên nửa đường tròn).
8. Tìm bán kính $r$ và chiều cao $h$ của hình trụ có thể tích lớn nhất nội tiếp trong hình cầu bán kính $R$.
9. Đường dây nối từ trạm $A$ trên bờ biển thẳng đến đảo $B$ cách bờ $3\text{ km}$. Điểm $C$ trên bờ gần $B$ nhất cách $A$ $5\text{ km}$. Chi phí đi dây trên bờ là $300$ triệu đồng/km, dưới nước là $500$ triệu đồng/km. Chọn điểm $M$ trên $AC$ cách $C$ khoảng $x$ để tổng chi phí nhỏ nhất.
10. Tìm điểm trên đồ thị $y = \sqrt{x}$ gần điểm $(4, 0)$ nhất.
11. Trong các hình nón có đường sinh $l$ cho trước, tìm chiều cao $h$ để thể tích hình nón lớn nhất.
12. Cho $a, b > 0$. Tìm giá trị nhỏ nhất của $f(x) = \dfrac{a}{\sin x} + \dfrac{b}{\cos x}$ trên $\left(0, \dfrac{\pi}{2}\right)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Gọi nửa bề rộng là $x \in [0, R]$, chiều cao là $\sqrt{R^2 - x^2}$. Cực đại hoá $x^2(R^2 - x^2)$ được $x = \tfrac{R}{\sqrt{2}}$, diện tích lớn nhất $A_{\max} = R^2$.
8. $r^2 = R^2 - \tfrac{h^2}{4}$, $V(h) = \pi\left(R^2 - \tfrac{h^2}{4}\right)h$ với $h \in [0, 2R]$. $V\'(h) = 0 \implies h = \dfrac{2R}{\sqrt{3}}$, $r = R\sqrt{\dfrac{2}{3}}$.
9. Chi phí $C(x) = 300(5 - x) + 500\sqrt{x^2 + 9}$, $x \in [0, 5]$. Giải $C\'(x) = -300 + \tfrac{500x}{\sqrt{x^2+9}} = 0$ được $x = \dfrac{9}{4} = 2{,}25\text{ km}$.
10. Cực tiểu hoá $D^2(x) = (x - 4)^2 + x = x^2 - 7x + 16$ ($x \ge 0$): $x = \dfrac{7}{2}$, điểm $\left(\dfrac{7}{2},\, \sqrt{\dfrac{7}{2}}\right)$, khoảng cách $\dfrac{\sqrt{15}}{2}$.
11. $V(h) = \tfrac{1}{3}\pi(l^2 - h^2)h$ ($0 \le h \le l$). $V\'(h) = \tfrac{1}{3}\pi(l^2 - 3h^2) = 0 \implies h = \dfrac{l}{\sqrt{3}}$.
12. $f\'(x) = -\tfrac{a\cos x}{\sin^2 x} + \tfrac{b\sin x}{\cos^2 x} = 0 \implies \tan x = (a/b)^{1/3}$. Khi đó $\sin x = \tfrac{a^{1/3}}{\sqrt{a^{2/3}+b^{2/3}}}$, $\cos x = \tfrac{b^{1/3}}{\sqrt{a^{2/3}+b^{2/3}}}$, nên $f_{\min} = \left(a^{2/3} + b^{2/3}\right)^{3/2}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Quy trình: đặt biến, viết hàm mục tiêu, đưa về một biến bằng ràng buộc, xác định miền, tìm điểm tới hạn, so sánh với biên, trả lời có đơn vị.
- Một điểm tới hạn duy nhất là cực tiểu địa phương thì là cực tiểu toàn cục. Hàm lồi: điểm dừng là min toàn cục.
- Lon tối ưu có $h=2r$; định luật Snell là điều kiện $T\'=0$; bình phương tối thiểu cho $w=\sum x_iy_i/\sum x_i^2$.
</div>
