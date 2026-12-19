---
layout: post
title: "Khả vi và vi phân toàn phần"
chapter: '10'
order: 4
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Định nghĩa khả vi của hàm hai biến; khả vi mạnh hơn có đạo hàm riêng; đạo hàm riêng liên tục kéo theo khả vi; vi phân toàn phần, xấp xỉ tuyến tính và lan truyền sai số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích vì sao có đạo hàm riêng (thậm chí liên tục) vẫn chưa đủ để đồ thị "trơn" theo mọi hướng;
- phát biểu định nghĩa khả vi của hàm hai biến và điều kiện đủ $C^1$;
- dùng vi phân toàn phần $df=f_x\,dx+f_y\,dy$ để tính xấp xỉ tuyến tính và ước lượng lan truyền sai số đo;
- hiểu vai trò của tính khả vi trong đảm bảo thuật toán gradient descent làm giảm hàm mất mát.

</div>

## 1. Bài toán mở đầu: Hai lát cắt phẳng có đảm bảo cả mặt phẳng áp sát?

Ở bài 10_03, ta dựng mặt phẳng tiếp xúc từ hai đường tiếp tuyến của hai lát cắt dọc trục $Ox$ và $Oy$. Nhưng xét hàm:

$$f(x, y) = \sqrt{\lvert xy\rvert}.$$

- Trên cả hai trục $Ox$ ($y=0$) và $Oy$ ($x=0$), hàm luôn bằng $0$, nên $f_x(0,0) = f_y(0,0) = 0$ và $f$ liên tục tại gốc. Mặt phẳng tiếp xúc ứng viên ở đây là mặt phẳng ngang $z = 0$.
- Tuy nhiên, dọc theo đường chéo $y = x$, hàm rút gọn thành $f(x, x) = \lvert x\rvert$, tạo thành một góc nhọn tại $x = 0$. Mặt phẳng $z = 0$ không thể tiếp xúc với đồ thị dọc theo hướng này.

**Câu hỏi:** Điều kiện chính xác nào đảm bảo mặt cong $z = f(x, y)$ thực sự được xấp xỉ tốt bởi mặt phẳng tiếp xúc theo **mọi** hướng, chứ không chỉ hai hướng trục?

## 2. Trực giác hình học: Phóng to tại một điểm

![So sánh hàm khả vi toàn phần với hàm chỉ có đạo hàm riêng]({{ site.baseurl }}/img/chapter10/10_04_differentiability_error.svg)
*Hàm khả vi toàn phần có mặt phẳng tiếp xúc áp sát theo mọi hướng (trái), khác với hàm chỉ mượt trên hai trục nhưng gãy góc theo hướng chéo (phải).*

Trong giải tích một biến, hàm khả vi là hàm mà khi phóng to đồ thị quanh điểm $x = a$, đường cong duỗi thẳng dần thành tiếp tuyến với sai số nhỏ hơn hẳn khoảng cách $\lvert h\rvert$ (tức $o(h)$).

Ở hàm hai biến, mặt cong $z = f(x, y)$ **khả vi** tại $(a, b)$ nếu khi phóng to quanh $(a, b, f(a, b))$, mặt cong duỗi phẳng dần thành một mặt phẳng với sai số nhỏ hơn hẳn khoảng cách $r = \sqrt{h^2+k^2}$ từ $(a+h, b+k)$ tới $(a, b)$.

### Video ngắn: Khả vi và vi phân toàn phần

{% include reel.html src="calc-1004-differentiability-total-diff.mp4" caption="Phân biệt tồn tại đạo hàm riêng và tính khả vi, phóng to tại điểm khả vi để thấy mặt phẳng tiếp xúc, điều kiện đủ C¹ và ứng dụng vi phân toàn phần tính lan truyền sai số (video có lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-1004-total-differential-approx.mp4" caption="Vi phân toàn phần dz = f_x dx + f_y dy, tính sai số tương đối dV/V và phản ví dụ kinh điển có đạo hàm riêng nhưng không khả vi (video chuyên sâu có lời, ~3 phút 4 giây)." %}

## 3. Định nghĩa và các định lý chính

<div class="textbook-definition" markdown="1">
**Định nghĩa.** $f$ **khả vi** tại $(a,b)$ nếu tồn tại các số $A$, $B$ sao cho

$$f(a+h,b+k)=f(a,b)+Ah+Bk+\varepsilon(h,k)\sqrt{h^2+k^2},\qquad\varepsilon(h,k)\to 0\text{ khi }(h,k)\to(0,0).$$

Biểu thức tuyến tính $df=A\,dx+B\,dy$ (với $dx=h$, $dy=k$) gọi là **vi phân toàn phần**.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Điều kiện cần).** Nếu $f$ khả vi tại $(a,b)$ thì $f$ liên tục tại $(a,b)$, các đạo hàm riêng tồn tại, và $A=f_x(a,b)$, $B=f_y(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho $(h,k)\to(0,0)$ trong định nghĩa: vế phải dần về $f(a,b)$, nên $f$ liên tục. Lấy $k=0$: $\tfrac{f(a+h,b)-f(a,b)}{h}=A+\varepsilon(h,0)\tfrac{\lvert h\rvert}{h}\to A$, nên $f_x(a,b)=A$. Tương tự $f_y(a,b)=B$.
</div>

Hệ quả: $\tfrac{xy}{x^2+y^2}$ không khả vi tại gốc vì không liên tục; $\sqrt{\lvert xy\rvert}$ cũng không khả vi tại gốc vì dọc $y=x$, $\tfrac{\lvert x\rvert - 0}{\sqrt{2}\lvert x\rvert} = \tfrac{1}{\sqrt{2}} \not\to 0$.

Việc kiểm tra định nghĩa trực tiếp đôi khi khá dài. Định lý sau cho ta tiêu chuẩn thực hành hữu hiệu:

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Điều kiện đủ $C^1$).** Nếu $f_x$, $f_y$ tồn tại trong một lân cận của $(a,b)$ và **liên tục** tại $(a,b)$, thì $f$ khả vi tại $(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tách số gia thành hai bước, mỗi bước chỉ thay đổi đúng một biến:

$$f(a+h,b+k)-f(a,b)=\big[f(a+h,b+k)-f(a,b+k)\big]+\big[f(a,b+k)-f(a,b)\big].$$

Áp dụng định lý Lagrange cho từng hàm một biến, tồn tại $\theta_1,\theta_2\in(0,1)$ để vế phải bằng $f_x(a+\theta_1h,b+k)\,h+f_y(a,b+\theta_2k)\,k$. Sai số so với $f_x(a,b)h+f_y(a,b)k$ là:

$$\big[f_x(a+\theta_1h,b+k)-f_x(a,b)\big]h+\big[f_y(a,b+\theta_2k)-f_y(a,b)\big]k.$$

Chia cho $\sqrt{h^2+k^2}$, dùng bất đẳng thức $\lvert h\rvert,\lvert k\rvert\le\sqrt{h^2+k^2}$, rồi dùng tính liên tục của $f_x, f_y$ tại $(a,b)$: thương dần về $0$ khi $(h,k)\to(0,0)$.
</div>

Nhờ Định lý 2, mọi hàm sơ cấp (đa thức, $e^{xy}$, $\sin(x+y^2)$, …) đều khả vi tại mọi điểm mà đạo hàm riêng của chúng liên tục.

## 4. Tính toán: Xấp xỉ tuyến tính và Lan truyền sai số

Khi $f$ khả vi, mặt phẳng tiếp xúc xấp xỉ tốt giá trị hàm quanh $(a, b)$:

$$f(a+\Delta x,b+\Delta y)\approx f(a,b)+f_x(a,b)\,\Delta x+f_y(a,b)\,\Delta y .$$

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Xấp xỉ số).** Tính gần đúng $\sqrt{3.02^2+3.97^2}$. Xét $f(x,y)=\sqrt{x^2+y^2}$ tại $(3,4)$: $f=5$, $f_x=\tfrac35$, $f_y=\tfrac45$. Với $\Delta x = 0.02$, $\Delta y = -0.03$:

$$f(3.02, 3.97) \approx 5+\tfrac35(0.02)+\tfrac45(-0.03)=4.988$$

(giá trị đúng $4.98812$).
</div>

Trong thực nghiệm, nếu $x, y$ có sai số đo $\lvert\Delta x\rvert, \lvert\Delta y\rvert$, sai số tối đa của $f$ xấp xỉ bởi $\lvert f_x\rvert\lvert\Delta x\rvert+\lvert f_y\rvert\lvert\Delta y\rvert$. Riêng với hàm dạng tích lũy thừa $f=Cx^my^n$, lấy logarit rồi vi phân cho $\dfrac{df}{f}=m\dfrac{dx}{x}+n\dfrac{dy}{y}$: **sai số tương đối cộng lại theo trọng số là số mũ**.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Lan truyền sai số).** Thể tích hình trụ $V=\pi r^2h$ với $r$ sai $1\%$, $h$ sai $1\%$: $\left\lvert\tfrac{dV}{V}\right\rvert\le 2(1\%)+1\%=3\%$. Bán kính ảnh hưởng gấp đôi chiều cao nên đáng được đo kỹ hơn.
</div>

## 5. Ứng dụng

**Vật lý: đo gia tốc trọng trường bằng con lắc.** Từ $g=\dfrac{4\pi^2L}{T^2}$, đo $L=1.000$ m (sai $0.5\%$) và $T=2.007$ s (sai $0.5\%$) được $g\approx9.80$ m/s². Sai số tương đối $\tfrac{dL}{L}+2\tfrac{dT}{T}\le 0.5\%+1\%=1.5\%$ ($\approx \pm0.15$ m/s²). Muốn giảm sai số hiệu quả nhất, thí nghiệm vật lý luôn đo thời gian $20$ dao động rồi chia $20$ để giảm sai số của $T$.

**Học máy: vì sao gradient descent làm giảm mất mát.** Nhờ tính khả vi, với bước nhỏ $\Delta w$:

$$L(w+\Delta w)\approx L(w)+L_{w_1}\Delta w_1+L_{w_2}\Delta w_2.$$

Chọn $\Delta w_i=-\eta L_{w_i}$ thu được $\Delta L\approx-\eta\left(L_{w_1}^2+L_{w_2}^2\right)\le 0$. Tính khả vi là nền tảng bảo đảm bước đi ngược gradient chắc chắn làm giảm hàm mất mát khi bước $\eta$ đủ nhỏ (với hàm có nếp gấp như ReLU tại $0$, các thư viện dùng dưới vi phân).

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Tìm vi phân toàn phần của $f=x^2y^3$ và $f=e^x\cos y$.
2. Dùng xấp xỉ tuyến tính tính gần đúng $1.98^2\cdot1.01^3$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $2xy^3dx+3x^2y^2dy$; $e^x\cos y\,dx-e^x\sin y\,dy$.
2. Tại $(2,1)$: $f=4$, $df=4(-0.02)+12(0.01)=0.04$, nên $\approx4.04$; giá trị thật $4.0392$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Hình chữ nhật có các cạnh đo được $30$ cm và $40$ cm, mỗi cạnh sai tối đa $0.1$ cm. Ước lượng sai số của diện tích và của đường chéo.
4. Điện trở tương đương của hai điện trở song song là $R=\dfrac{R_1R_2}{R_1+R_2}$. Với $R_1=100\ \Omega$, $R_2=400\ \Omega$, mỗi cái sai $1\%$, ước lượng sai số của $R$. Điện trở nào đóng góp nhiều sai số hơn?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $dA=40(0.1)+30(0.1)=7$ cm². Đường chéo $d=50$: $dd=\tfrac{30(0.1)+40(0.1)}{50}=0.14$ cm.
4. $R=80$. $R_{R_1}=\tfrac{R_2^2}{(R_1+R_2)^2}=0.64$, $R_{R_2}=\tfrac{R_1^2}{(R_1+R_2)^2}=0.04$. $dR\le0.64(1)+0.04(4)=0.8\ \Omega$ ($1\%$). $R_1$ đóng góp $0.64\ \Omega$, gấp $4$ lần $R_2$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh trực tiếp từ định nghĩa rằng $f=x^2+y^2$ khả vi tại mọi điểm.
6. Cho $f(x,y)=\dfrac{x^2y}{x^2+y^2}$, $f(0,0)=0$. Chứng minh $f$ liên tục, có đạo hàm riêng tại gốc, nhưng không khả vi tại gốc.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $f(a+h,b+k)-f(a,b)-2ah-2bk=h^2+k^2$, và $\tfrac{h^2+k^2}{\sqrt{h^2+k^2}}=\sqrt{h^2+k^2}\to 0$.
6. Liên tục: $\lvert f\rvert\le\lvert y\rvert\to 0$. $f_x(0,0)=f_y(0,0)=0$ (trên hai trục $f=0$). Dọc $y=x$: $f=\tfrac x2$, nhưng xấp xỉ tuyến tính là $0$, tỷ số với $\sqrt2\lvert x\rvert$ là $\tfrac1{2\sqrt2}\not\to 0$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Định lý 2 nói: nếu $f_x, f_y$ liên tục tại $(a,b)$ thì $f$ khả vi tại $(a,b)$. Điều ngược lại có đúng không: nếu $f$ khả vi tại $(a,b)$ thì $f_x, f_y$ có nhất thiết phải liên tục tại $(a,b)$ không? (Gợi ý: xem bài 12 Demidovich bên dưới.)
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Không nhất thiết. Hàm $(x^2+y^2)\sin\tfrac{1}{\sqrt{x^2+y^2}}$ khả vi tại $(0,0)$ nhưng các đạo hàm riêng dao động không ngừng, không liên tục tại gốc. Khả vi nằm *giữa* "có đạo hàm riêng" và "đạo hàm riêng liên tục".
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy tóm tắt sơ đồ quan hệ kéo theo (mũi tên một chiều hay hai chiều) giữa $4$ tính chất của hàm hai biến tại một điểm: *(1) Liên tục*, *(2) Tồn tại $f_x, f_y$*, *(3) Khả vi*, *(4) $f_x, f_y$ liên tục ($C^1$)*, kèm theo một phản ví dụ cho mỗi mũi tên không đảo ngược được.
{: start="8"}

**Bổ sung (phong cách Demidovich).**

9. Tìm vi phân toàn phần $df$ của $f(x, y, z) = x\sin(yz) + \ln(x^2 + y^2)$.
10. Dùng vi phân toàn phần tính gần đúng $\sqrt{(3.02)^2 + (3.97)^2}$.
11. Dùng vi phân toàn phần tính gần đúng $\arctan\dfrac{1.02}{0.99}$.
12. Thể tích hình trụ $V = \pi r^2 h$ được tính từ bán kính $r = 10$ cm (sai số tối đa $0.05$ cm) và chiều cao $h = 20$ cm (sai số tối đa $0.1$ cm). Ước lượng sai số tương đối và sai số tuyệt đối tối đa của $V$.
13. Xét tính khả vi tại $(0, 0)$ của hàm $f(x, y) = \sqrt[3]{x^3 + y^3}$.
14. Chứng minh hàm $f(x, y) = (x^2 + y^2)\sin\dfrac{1}{\sqrt{x^2 + y^2}}$ ($f(0, 0) = 0$) khả vi tại $(0, 0)$, mặc dù các đạo hàm riêng $f_x, f_y$ không liên tục tại $(0, 0)$.
{: start="9"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

9. $df = \left(\sin(yz) + \frac{2x}{x^2+y^2}\right)dx + \left(xz\cos(yz) + \frac{2y}{x^2+y^2}\right)dy + xy\cos(yz)\,dz$.
10. $f(3, 4) = 5$, $df = \frac{3(0.02) + 4(-0.03)}{5} = -0.012 \implies \approx 4.988$.
11. Xét $f(x, y) = \arctan\frac{x}{y}$ tại $(1, 1)$ với $dx = 0.02$, $dy = -0.01$: $df = 0.015 \implies \approx \frac{\pi}{4} + 0.015 \approx 0.8004$.
12. $\left\lvert\frac{dV}{V}\right\rvert \le 2\frac{0.05}{10} + \frac{0.1}{20} = 1.5\%$; với $V = 2000\pi$, $\lvert dV\rvert \le 30\pi \approx 94.25\text{ cm}^3$.
13. $f_x(0,0) = f_y(0,0) = 1$. Dọc $k = h > 0$: $\frac{\sqrt[3]{2} - 2}{\sqrt{2}} \not\to 0 \implies$ không khả vi tại $(0, 0)$.
14. $f_x(0,0) = f_y(0,0) = 0$, và $\frac{\lvert f(h,k)\rvert}{\sqrt{h^2+k^2}} \le \sqrt{h^2+k^2} \to 0 \implies$ khả vi tại $(0, 0)$. Nhưng với $r > 0$, $f_x = 2x\sin\frac{1}{r} - \frac{x}{r}\cos\frac{1}{r}$ không có giới hạn khi $(x, y) \to (0, 0)$.
{: start="9"}

</details>

## Góc bài tập Demidovich: Định lý Euler về hàm thuần nhất

Trong Demidovich (Chương 6, §5), hàm $f(x, y)$ gọi là **thuần nhất bậc $k$** nếu $f(tx, ty) = t^k f(x, y)$ với mọi $t > 0$. Lấy đạo hàm hai vế theo $t$ tại $t = 1$ thu được **đồng nhất thức Euler**:

$$x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} = k\,f(x, y).$$

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Cho $u(x, y) = \arctan\dfrac{x + y}{x - y}$. Nhận thấy $u(tx, ty) = t^0 u(x, y)$ (thuần nhất bậc $k = 0$), nên theo định lý Euler:

$$x u_x + y u_y = 0 \cdot u = 0.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Khả vi:** $f(a+h,b+k)=f(a,b)+f_xh+f_yk+o\left(\sqrt{h^2+k^2}\right)$ — mặt phẳng tiếp xúc áp sát theo mọi hướng.
- Khả vi $\implies$ liên tục và có $f_x, f_y$; điều ngược lại sai (ví dụ $\sqrt{\lvert xy\rvert}$).
- Đạo hàm riêng liên tục ($C^1$) $\implies$ khả vi.
- Vi phân toàn phần $df=f_xdx+f_ydy$ dùng cho xấp xỉ tuyến tính và phân tích lan truyền sai số.
</div>
