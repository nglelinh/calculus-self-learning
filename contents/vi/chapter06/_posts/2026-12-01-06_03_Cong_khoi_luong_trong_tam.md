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

- thiết lập tích phân tính công của lực biến thiên, công kéo dây cáp và công bơm chất lỏng ra khỏi bồn;
- tính khối lượng và khối tâm của thanh có mật độ tuyến tính thay đổi;
- xác định trọng tâm của miền phẳng và vận dụng định lý Pappus để tính nhanh thể tích vật thể tròn xoay;
- nhận ra mối liên hệ giữa khối tâm với kỳ vọng trong xác suất và tâm cụm trong học máy.

</div>

## 1. Bài toán mở đầu: Khi lực và quãng đường cùng thay đổi

Ở vật lý phổ thông, công cơ học được tính đơn giản bằng công thức $W = F \cdot d$ (lực nhân quãng đường). Nhưng thực tế hiếm khi chiều chuộng ta bằng một lực không đổi:
- Khi kéo giãn một lò xo, lực đàn hồi $F(x) = kx$ tăng tỷ lệ thuận với độ giãn $x$.
- Khi kéo một sợi dây cáp nặng dài $20\text{ m}$ từ nóc nhà lên, phần dây càng ngắn thì lực kéo càng nhẹ dần.
- Khi bơm hết nước ra khỏi một bồn trụ sâu $3\text{ m}$, lớp nước trên mặt chỉ cần nâng gần $0\text{ m}$, trong khi lớp nước dưới đáy phải nâng đủ $3\text{ m}$.

Ta không thể lấy một con số $F$ hay $d$ duy nhất để nhân với nhau. Chiến lược chung vẫn là tư duy phần tử nhỏ: **chia quá trình hoặc vật thể thành những mảnh đủ nhỏ để trên mỗi mảnh, lực và độ cao nâng coi như không đổi**, tính công (hoặc khối lượng, mômen) cho mảnh đó rồi lấy tích phân.

## 2. Trực giác vật lý và hình học

![Thanh có khối lượng riêng biến thiên và trọng tâm]({{ site.baseurl }}/img/chapter06/06_03_work_mass_centroid.svg)
*Thanh có khối lượng riêng $\rho(x)$ tăng dần sang phải nên điểm cân bằng (trọng tâm $\bar{x}$) lệch về phía nặng hơn.*

1. **Công của lực biến thiên:** Chia đoạn dịch chuyển $[a, b]$ thành các bước nhỏ $dx$. Trên bước $dx$, lực gần như bằng hằng số $F(x)$, sinh công nhỏ $dW = F(x)\,dx$.
2. **Công bơm nước / kéo dây:** Chia cột nước hoặc sợi dây thành các lớp mỏng (đoạn nhỏ). Mỗi lớp ở vị trí $y$ có trọng lượng $dF$ và phải di chuyển một quãng đường riêng $h(y)$, nên công nhỏ là $dW = h(y)\,dF$.
3. **Khối tâm là điểm thăng bằng:** Tưởng tượng đặt một thanh dài trên lưỡi dao tại điểm $\bar x$. Mỗi đoạn nhỏ $dx$ tại vị trí $x$ có khối lượng $dm = \rho(x)\,dx$ và tạo ra một mômen xoay $(x - \bar x)\,dm$. Thanh cân bằng khi tổng mômen hai bên triệt tiêu nhau.
4. **Định lý Pappus:** Khi quay một miền phẳng quanh một trục, các điểm xa trục đi quãng đường dài hơn các điểm gần trục. Nhưng tổng hợp lại, thể tích quét được đúng bằng diện tích miền phẳng nhân với quãng đường mà *trọng tâm* của nó đi được.


### Video ngắn: Công, khối lượng, trọng tâm và định lý Pappus

{% include reel.html src="calc-0603-work-mass-centroid.mp4" caption="Công cơ học biến thiên, bơm nước, khối lượng không đồng chất và định lý Pappus." %}

{% include reel.html src="calc-0603-work-centroid-pappus.mp4" subtitle="calc-0603-work-centroid-pappus.vtt" caption="Tư duy cắt lát vi phân cho công bơm nước, khối lượng thanh không đồng chất, trọng tâm bản phẳng và Định lý Pappus cho hình xuyến (video có lời thuyết minh, khoảng 3 phút)." %}

## 3. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Công của lực biến thiên).** Lực $F(x)$ liên tục tác dụng dọc theo trục $Ox$ từ vị trí $x = a$ đến $x = b$ sinh công:

$$W = \int_a^b F(x)\,dx.$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Khối lượng, khối tâm của thanh và trọng tâm miền phẳng).**

- Thanh nằm trên $[a, b]$ với mật độ tuyến tính (kg/m) $\rho(x)$ có tổng khối lượng $m$ và khối tâm $\bar x$:
  $$m = \int_a^b \rho(x)\,dx, \qquad \bar x = \frac{1}{m}\int_a^b x\,\rho(x)\,dx.$$
- Tấm phẳng đồng chất chiếm miền dưới $y = f(x) \ge 0$ trên $[a, b]$ với diện tích $A = \int_a^b f(x)\,dx$ có tọa độ trọng tâm $(\bar x, \bar y)$:
  $$\bar x = \frac{1}{A}\int_a^b x\,f(x)\,dx, \qquad \bar y = \frac{1}{A}\int_a^b \frac{f(x)^2}{2}\,dx.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Pappus).** Quay một miền phẳng có diện tích $A$ quanh một trục nằm trong mặt phẳng và không cắt phần trong của miền, thể tích vật thể tạo thành bằng $A$ nhân quãng đường trọng tâm đi được:

$$V = 2\pi \bar r\,A,$$

trong đó $\bar r$ là khoảng cách từ trọng tâm đến trục quay.
</div>

## 4. Chứng minh và bản chất toán học: "Tại sao lại thế?"

### Tại sao $\bar x$ là điểm cân bằng và $\bar y$ lại có $\tfrac{1}{2}f(x)^2$?

<div class="textbook-proof" markdown="1">
**Giải thích cân bằng mômen.** Điều kiện cân bằng của thanh tại $\bar x$ là tổng mômen quanh $\bar x$ bằng $0$:

$$\int_a^b (x - \bar x)\rho(x)\,dx = 0 \iff \int_a^b x\rho(x)\,dx = \bar x \int_a^b \rho(x)\,dx \iff \bar x = \frac{1}{m}\int_a^b x\rho(x)\,dx.$$

Với tấm phẳng dưới $y = f(x)$, dải thẳng đứng tại $x$ gần như một hình chữ nhật đồng chất có chiều cao $f(x)$, diện tích $dA = f(x)\,dx$, nên trọng tâm của riêng dải này nằm ở chính giữa độ cao của nó, tức $y_{\text{dải}} = \tfrac{f(x)}{2}$. Do đó mômen của dải đối với trục $Ox$ là $y_{\text{dải}}\,dA = \tfrac{f(x)^2}{2}\,dx$.
</div>

### Chứng minh Định lý Pappus

<div class="textbook-proof" markdown="1">
**Chứng minh (quay miền dưới $y = f(x)$ quanh trục $Ox$).** Theo phương pháp đĩa ở bài 06_01, thể tích vật thể là:

$$V = \pi \int_a^b f(x)^2\,dx = 2\pi \int_a^b \frac{f(x)^2}{2}\,dx = 2\pi \bar y\,A.$$
</div>

**Điểm cần lưu ý:** Trọng tâm là một khái niệm *hình học trung bình*, không nhất thiết phải nằm bên trong vật thể! Ví dụ, trọng tâm của một chiếc nhẫn tròn hoặc một chữ C nằm ở khoảng trống ở giữa. Tuy nhiên, định lý Pappus vẫn đúng tuyệt đối miễn là trục quay không cắt qua miền phẳng.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lò xo).** Lực $10\text{ N}$ kéo lò xo giãn $5\text{ cm}$. Theo định luật Hooke $F=kx$, ta có $k=\tfrac{10}{0.05}=200\text{ N/m}$. Công để kéo lò xo từ độ giãn $5\text{ cm}$ đến $15\text{ cm}$ là:

$$W=\int_{0.05}^{0.15}200x\,dx=100\,(0.15^2-0.05^2)=2\ \text{J}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kéo dây cáp).** Dây cáp dài $20\text{ m}$, nặng $2\text{ kg/m}$, treo thẳng từ nóc nhà. Kéo toàn bộ dây lên nóc. Đoạn dây nhỏ dài $dy$ ở cách nóc $y$ mét có trọng lượng $2\cdot 9.8\,dy$ và phải nâng $y$ mét:

$$W=\int_0^{20}19.6\,y\,dy=19.6\cdot 200=3920\ \text{J}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bơm nước).** Bồn trụ bán kính $1\text{ m}$, cao $3\text{ m}$, đầy nước ($\rho=1000\text{ kg/m}^3$). Bơm hết nước qua miệng bồn. Lớp nước dày $dy$ ở độ cao $y$ có khối lượng $\rho\pi\cdot 1^2\,dy$ và phải nâng $3-y$ mét:

$$W=\int_0^3\rho g\pi(3-y)\,dy=1000\cdot 9.8\cdot\pi\cdot 4.5\approx 1.39\cdot 10^5\ \text{J}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Khối tâm thanh không đồng chất).** Thanh trên $[0,2]$ với $\rho(x)=1+x^2$. Ta có $m=\int_0^2(1+x^2)\,dx=\tfrac{14}{3}$ và $\int_0^2x(1+x^2)\,dx=2+4=6$, nên $\bar x=\tfrac{6}{14/3}=\tfrac{9}{7}\approx 1.29$, lệch về phía đầu nặng hơn ($x=2$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5 (Trọng tâm và kiểm tra Pappus).** Miền dưới $y=x^2$, $0\le x\le 1$:

$$A=\int_0^1 x^2\,dx=\tfrac{1}{3}, \qquad \bar x=3\int_0^1 x^3\,dx=\tfrac{3}{4}, \qquad \bar y=3\int_0^1\tfrac{x^4}{2}\,dx=\tfrac{3}{10}.$$

Kiểm tra Pappus khi quay quanh trục $Ox$: $V = 2\pi\cdot\tfrac{3}{10}\cdot\tfrac{1}{3}=\tfrac{\pi}{5}$, khớp với phương pháp đĩa $\pi\int_0^1 x^4\,dx = \tfrac{\pi}{5}$. Tương tự với hình xuyến (bài 06_01, bài tập 7): $V = 2\pi R\cdot \pi r^2 = 2\pi^2 Rr^2$, không cần tính tích phân nào!
</div>

{% include interactive-frame.html path="interactives/chapter06/centroid.html" title="Trọng tâm và định lý Pappus" description="Kéo điểm tựa tìm chỗ cân bằng; kéo trục quay để kiểm tra Pappus." height="760px" %}

## 5. Khám phá quy luật: Công bơm nước và trọng tâm khối nước

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét hai bồn chứa đầy nước có cùng bán kính miệng $R = 1\text{ m}$ và cùng chiều cao $H = 3\text{ m}$:
- **Bồn trụ:** thể tích $V_1 = \pi R^2 H = 3\pi\text{ m}^3$, trọng tâm khối nước cách miệng $\bar s_1 = \tfrac{H}{2} = 1.5\text{ m}$.
- **Bồn nón ngược (đỉnh ở dưới):** thể tích $V_2 = \tfrac{1}{3}\pi R^2 H = \pi\text{ m}^3$, trọng tâm khối nước cách miệng $\bar s_2 = \tfrac{H}{4} = 0.75\text{ m}$.

Ta so sánh tích $\rho g V \bar s$ (công nâng *toàn bộ khối nước đặt tại trọng tâm* lên miệng bồn) với công bơm nước tính trực tiếp bằng tích phân $W = \int_0^H \rho g s\,A(s)\,ds$ (trong đó $s$ là độ sâu dưới miệng bồn):

| Hình dạng bồn | Thể tích $V$ ($\text{m}^3$) | Độ sâu trọng tâm $\bar s$ (m) | Công tích phân $\int_0^H \rho g s\,A(s)\,ds$ | Giá trị $\rho g V \bar s$ |
|---|---|---|---|---|
| Bồn trụ | $3\pi$ | $1.50$ | $4.5\pi\rho g$ | $4.5\pi\rho g$ |
| Bồn nón ngược | $\pi$ | $0.75$ | $0.75\pi\rho g$ | $0.75\pi\rho g$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Tại sao hai cột cuối cùng luôn cho kết quả bằng nhau tuyệt đối?
2. Nếu biết trước thể tích $V$ và độ sâu trọng tâm $\bar s$ của một bồn hình bán cầu, bạn có thể tính ngay công bơm hết nước mà không cần lập tích phân không?
3. Với bài toán kéo sợi dây cáp dài $20\text{ m}$ (Ví dụ 2), quy tắc "nâng trọng tâm" cho kết quả thế nào?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì theo định nghĩa trọng tâm theo chiều sâu $s$, $\bar s = \tfrac{1}{V}\int_0^H s\,A(s)\,ds \implies \int_0^H s\,A(s)\,ds = V\bar s$. Nhân cả hai vế với $\rho g$ cho $W = \rho g V \bar s$.
2. Hoàn toàn được! Nửa hình cầu bán kính $R$ có $V = \tfrac{2}{3}\pi R^3$ và $\bar s = \tfrac{3R}{8}$ (xem bài tập 7 bài 06_03 hoặc bài 06_05), nên $W = \rho g \cdot \tfrac{2}{3}\pi R^3 \cdot \tfrac{3R}{8} = \tfrac{\rho g\pi R^4}{4}$ — khớp với bài tập 4 dưới đây!
3. Tổng khối lượng dây là $20\cdot 2 = 40\text{ kg}$, trọng tâm nằm ở chính giữa dây (cách nóc $\bar y = 10\text{ m}$), nên $W = m g \bar y = 40 \cdot 9.8 \cdot 10 = 3920\text{ J}$.

</details>
</div>

## 6. Ứng dụng

### Nhóm A – Xây dựng và Cơ khí

- **Áp lực thủy tĩnh lên đập nước:** Áp suất nước ở độ sâu $y$ là $p = \rho g y$. Một tấm chắn hình chữ nhật rộng $10\text{ m}$, ngập sâu $5\text{ m}$ chịu tổng lực:
  $$F = \int_0^5 \rho g y \cdot 10\,dy = 1000\cdot 9.8\cdot 10\cdot 12.5 \approx 1.23\cdot 10^6\text{ N}.$$
  Vì áp suất tăng tuyến tính theo độ sâu, tổng lực tăng theo **bình phương** độ sâu — đó là lý do chân đập thủy điện luôn được xây dày hơn đỉnh đập rất nhiều.

### Nhóm B – Xác suất và Học máy

- **Xác suất (Kỳ vọng và Phương sai):** Nếu hàm mật độ $\rho(x)$ là một phân phối xác suất (tổng khối lượng $m = \int_{-\infty}^\infty \rho(x)\,dx = 1$), thì khối tâm $\bar x = \int_{-\infty}^\infty x\,\rho(x)\,dx$ chính là **kỳ vọng $E[X]$**, còn mômen quán tính quanh khối tâm $\int_{-\infty}^\infty (x - \bar x)^2\rho(x)\,dx$ chính là **phương sai $\text{Var}(X)$**.
- **Học máy (Tâm cụm trong thuật toán $k$-means):** Trong phân cụm dữ liệu, tâm (*centroid*) của mỗi cụm là trung bình cộng tọa độ các điểm dữ liệu trong cụm đó — chính là phiên bản rời rạc của công thức khối tâm $\bar x = \tfrac{1}{m}\int x\rho(x)\,dx$.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Lực $6\text{ N}$ kéo lò xo giãn $3\text{ cm}$. Tính công kéo lò xo từ trạng thái tự nhiên đến khi giãn $10\text{ cm}$.
2. Thanh trên $[0,3]$ có mật độ $\rho(x)=3-x$. Tính khối lượng và khối tâm.
3. Tìm trọng tâm tam giác dưới $y=x$, $0\le x\le 1$.
4. Bát hình bán cầu bán kính $R$ đầy nước. Tính công bơm hết nước qua miệng bát.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $k=200\text{ N/m}$, $W=\int_0^{0.1}200x\,dx=1\text{ J}$.
2. $m=\tfrac{9}{2}$, $\int_0^3x(3-x)\,dx=\tfrac{9}{2}$, nên $\bar x=1$.
3. $A=\tfrac{1}{2}$, $\bar x=2\int_0^1x^2\,dx=\tfrac{2}{3}$, $\bar y=2\int_0^1\tfrac{x^2}{2}\,dx=\tfrac{1}{3}$.
4. Ở độ sâu $s$ dưới miệng, lớp nước có bán kính $\sqrt{R^2-s^2}$, nâng $s$ mét: $W=\rho g\pi\int_0^R(R^2-s^2)s\,ds=\dfrac{\rho g\pi R^4}{4}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

5. Một bồn nước hình trụ đặt thẳng đứng, đầy nước, có chiều cao $H$. Hỏi lượng công để bơm **nửa trên** của bồn bằng bao nhiêu phần trăm tổng lượng công để bơm **cả bồn**? (Gợi ý: dùng tư duy trọng tâm thay vì tính hết tích phân nếu có thể.)
{: start="5"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

5. Nửa trên chứa $\tfrac{1}{2}$ lượng nước, trọng tâm ở độ sâu $\tfrac{H}{4}$; cả bồn chứa $1$ phần lượng nước, trọng tâm ở độ sâu $\tfrac{H}{2}$. Do đó tỷ lệ công là $\dfrac{\frac{1}{2}\cdot\frac{H}{4}}{1\cdot\frac{H}{2}} = \dfrac{1}{4} = 25\%$. Nửa dưới nặng việc gấp $3$ lần nửa trên!

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

6. *(Bài tập nâng cao)* Chứng minh trọng tâm nửa hình tròn bán kính $R$ (phần $y\ge 0$) có $\bar y=\dfrac{4R}{3\pi}$, rồi dùng định lý Pappus để suy ra thể tích hình cầu.
7. *(Bài tập nâng cao)* Dùng định lý Pappus tính thể tích vật thể tạo bởi quay hình vuông cạnh $2$, tâm $(5,0)$, cạnh song song với các trục, quanh trục $Oy$.
{: start="6"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

6. $A=\tfrac{\pi R^2}{2}$, $\int_{-R}^R\tfrac{R^2-x^2}{2}\,dx=\tfrac{2R^3}{3}$, nên $\bar y=\tfrac{4R}{3\pi}$. Quay quanh trục $Ox$: $V=2\pi\cdot\tfrac{4R}{3\pi}\cdot\tfrac{\pi R^2}{2}=\tfrac{4}{3}\pi R^3$.
7. $A=4$, $\bar r=5$: $V=2\pi\cdot 5\cdot 4=40\pi$.
{: start="6"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

8. *(Tư duy phản biện)* Một bạn áp dụng định lý Pappus để tính thể tích hình cầu bằng cách quay **cả hình tròn** $x^2 + y^2 \le R^2$ quanh trục $Ox$: trọng tâm là $(0,0)$ nằm ngay trên trục quay ($\bar r = 0$), nên bạn đó kết luận $V = 2\pi \cdot 0 \cdot \pi R^2 = 0$! Sai lầm nằm ở giả thiết nào của Định lý Pappus?
{: start="8"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

8. Định lý Pappus yêu cầu trục quay **không cắt phần trong của miền**. Trục $Ox$ đi xuyên qua giữa hình tròn, khiến nửa trên và nửa dưới quét đè lên cùng một vùng không gian (về mặt đại số có dấu trái ngược nhau nên triệt tiêu nhau thành $0$). Muốn tính thể tích hình cầu bằng Pappus, chỉ được quay *nửa hình tròn* $y \ge 0$ quanh trục $Ox$.

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm: Định lý Pappus thứ hai cho diện tích mặt)* Không chỉ cho thể tích, Pappus còn chứng minh: khi quay một **đường cong phẳng** độ dài $L$ quanh trục không cắt nó, diện tích mặt tròn xoay bằng $S = 2\pi\bar r L$. Hãy dùng định lý này để suy ra ngay trọng tâm của nửa đường tròn mảnh $x^2+y^2=R^2$ ($y \ge 0$) từ diện tích mặt cầu $4\pi R^2$.
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Quay nửa đường tròn dài $L = \pi R$ quanh trục $Ox$ tạo ra mặt cầu diện tích $S = 4\pi R^2$. Từ $S = 2\pi\bar y L \implies 4\pi R^2 = 2\pi\bar y(\pi R) \implies \bar y = \dfrac{2R}{\pi}$ (khớp với bài tập 14 bên dưới!).

</details>

**Bài tập bổ sung (phong cách Demidovich).**

10. Một sợi dây xích dài $10\text{ m}$ có khối lượng riêng tuyến tính $4\text{ kg/m}$ treo thẳng đứng từ mép mái nhà. Tính công kéo toàn bộ dây xích lên mái (lấy $g=9.8\text{ m/s}^2$).
11. Một bể hình nón ngược đỉnh hướng xuống, bán kính miệng $R=3\text{ m}$, chiều cao $H=6\text{ m}$, chứa đầy nước ($\rho=1000\text{ kg/m}^3$). Tính công bơm toàn bộ nước lên miệng bể.
12. Tính khối lượng và khối tâm của thanh nằm trên $[0,\pi]$ có mật độ $\rho(x)=1+\sin x$.
13. Tìm trọng tâm của miền phẳng đồng chất giới hạn bởi $y=x^2$ và $y=\sqrt{x}$ ($0\le x\le 1$).
14. Tìm trọng tâm của nửa đường tròn mảnh đồng chất $x^2+y^2=R^2$, $y\ge 0$.
15. Áp dụng định lý Pappus–Guldinus về diện tích mặt tròn xoay để tính diện tích mặt hình xuyến tạo bởi quay đường tròn $(x-R)^2+y^2=r^2$ ($0<r<R$) quanh trục $Oy$.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý (Demidovich)</summary>

10. $W=\int_0^{10} 4g\,x\,dx = 200g = 1960\text{ J}$.
11. Tại độ cao $y\in[0,6]$ từ đỉnh, bán kính $r=\dfrac{y}{2}$, quãng đường nâng $6-y$: $W=\rho g\pi\int_0^6\dfrac{y^2}{4}(6-y)\,dy = 27\pi\rho g \approx 8.31\times 10^5\text{ J}$.
12. $M=\int_0^\pi(1+\sin x)\,dx = \pi+2$; $\int_0^\pi x(1+\sin x)\,dx = \dfrac{\pi^2}{2}+\pi$. Vậy $\bar{x}=\dfrac{\pi^2+2\pi}{2(\pi+2)}$.
13. Diện tích $A=\dfrac{1}{3}$. $\bar{x}=3\int_0^1 x(\sqrt{x}-x^2)\,dx = \dfrac{9}{20}$; theo đối xứng qua $y=x$, $\bar{y}=\dfrac{9}{20}$.
14. $\bar{x}=0$. Độ dài $L=\pi R$, $\bar{y}=\dfrac{1}{\pi R}\int_0^\pi (R\sin t)R\,dt = \dfrac{2R}{\pi}$.
15. Chu vi $L=2\pi r$, trọng tâm $(R,0)$ đi quãng đường $2\pi R$, nên $S=(2\pi r)(2\pi R)=4\pi^2 Rr$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Công cơ học:** $W = \int_a^b F(x)\,dx$. Với bài toán bơm nước hay kéo dây, công bằng tích phân (trọng lượng lớp mỏng) $\times$ (độ cao phải nâng), và luôn bằng công nâng toàn bộ khối lượng tập trung tại trọng tâm.
- **Khối tâm thanh:** $m = \int_a^b \rho(x)\,dx$, $\bar x = \tfrac{1}{m}\int_a^b x\rho(x)\,dx$.
- **Trọng tâm miền dưới $y=f(x)$:** $\bar x = \tfrac{1}{A}\int_a^b x f(x)\,dx$, $\bar y = \tfrac{1}{A}\int_a^b \tfrac{f(x)^2}{2}\,dx$.
- **Định lý Pappus:** $V = 2\pi\bar r A$ (trục quay không cắt phần trong của miền).
- **Liên kết liên ngành:** Khối tâm của mật độ xác suất là kỳ vọng $E[X]$, mômen quán tính quanh khối tâm là phương sai $\text{Var}(X)$.
</div>
