---
layout: post
title: "Dãy số và giới hạn của dãy"
chapter: '07'
order: 1
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Định nghĩa giới hạn của dãy, các quy tắc tính, định lý dãy đơn điệu bị chặn và dãy truy hồi."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích trực giác $\varepsilon$–$N$ của giới hạn dãy và áp dụng định nghĩa cho các ví dụ đơn giản;
- tính giới hạn dãy bằng các quy tắc đại số, nguyên lý kẹp và liên kết giới hạn hàm số;
- dùng định lý dãy đơn điệu bị chặn để chứng minh dãy truy hồi hội tụ trước khi giải phương trình điểm bất động;
- phân tích điều kiện hội tụ của lãi kép, quả bóng nảy và thuật toán gradient descent trên hàm bậc hai.

</div>

## 1. Bài toán mở đầu: Một dãy số có thực sự "dừng lại" không?

Hãy bắt đầu bằng một bài toán tính toán cổ điển: làm thế nào máy tính tìm giá trị $\sqrt{2}$ khi chỉ biết cộng, trừ, nhân, chia? Phương pháp Babylon (cũng là phương pháp Newton cho $x^2 - 2 = 0$) bắt đầu từ dự đoán thô $a_1 = 1$ rồi lặp lại quy tắc cập nhật:

$$a_{n+1} = \frac{1}{2}\left(a_n + \frac{2}{a_n}\right) = \frac{a_n}{2} + \frac{1}{a_n}.$$

Hãy quan sát $5$ giá trị đầu tiên của dãy:

| Bước $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $a_n$ | $1.000000$ | $1.500000$ | $1.416667$ | $1.414216$ | $1.414214$ |
| Sai số $\lvert a_n - \sqrt{2}\rvert$ | $4.14 \cdot 10^{-1}$ | $8.58 \cdot 10^{-2}$ | $2.45 \cdot 10^{-3}$ | $2.12 \cdot 10^{-6}$ | $1.59 \cdot 10^{-12}$ |

Chỉ sau $4$ bước lặp, sai số đã nhỏ hơn $10^{-11}$! Không chỉ thuật toán tìm căn, mà phương pháp Newton (bài 03_05), thuật toán gradient descent trong học máy, hay số tiền lãi kép theo từng kỳ đều sinh ra một **dãy số** $a_1, a_2, a_3, \dots$

Hai câu hỏi tự nhiên lập tức nảy sinh:
1. Làm sao **chứng minh chắc chắn** dãy thực sự tiến tới một giá trị cố định $L$ (chứ không bất ngờ trôi dạt hay dao động khi $n$ cực lớn)?
2. Nếu ta chỉ biết quy luật truy hồi $a_{n+1} = g(a_n)$ mà chưa biết trước giới hạn $L$, làm thế nào biết được giới hạn có tồn tại hay không?

Và sang các bài sau, ngay cả khái niệm tổng vô hạn (chuỗi số) cũng được định nghĩa thông qua giới hạn của dãy các tổng riêng.

## 2. Trực giác hình học: Ống $\varepsilon$ và cuộc chơi "thách thức – đáp trả"

![Dãy đơn điệu tăng và bị chặn trên hội tụ về L]({{ site.baseurl }}/img/chapter07/07_01_monotone_bounded_seq.svg)
*Dãy số tăng $a_n$ bị chặn trên bởi $L = \sup\{a_n\}$ buộc phải tiến vào mọi dải $\varepsilon$ quanh $L$.*

Hãy hình dung các số hạng $a_1, a_2, a_3, \dots$ là các điểm nhảy trên trục số thực, còn $L$ là điểm đích.

Nói $a_n \to L$ **không** có nghĩa là $a_n$ phải chạm tới $L$, cũng **không** có nghĩa là mọi số hạng đều gần $L$. Ý tưởng chính xác là một cuộc chơi giữa hai người:
- **Người thách thức** chọn một "ống dung sai" hẹp tùy ý quanh $L$ có bán kính $\varepsilon > 0$, tức khoảng $(L - \varepsilon, L + \varepsilon)$.
- **Bạn** phải chỉ ra một ngưỡng chỉ số $N$ sao cho **kể từ $n > N$ trở đi**, toàn bộ phần đuôi $a_{N+1}, a_{N+2}, \dots$ đều bị nhốt gọn trong ống $(L - \varepsilon, L + \varepsilon)$.

Chỉ được phép có **hữu hạn** số hạng đầu tiên nằm ngoài ống. Nếu bạn làm được điều đó với *mọi* $\varepsilon > 0$ (dù $\varepsilon = 10^{-3}$ hay $10^{-100}$), thì dãy thực sự hội tụ về $L$.

Ngược lại, dãy $a_n = (-1)^n$ nhảy qua lại giữa $-1$ và $1$ mãi mãi: nếu chọn ống bán kính $\varepsilon = 0.5$ quanh bất kỳ điểm $L$ nào, luôn có vô hạn số hạng nằm ngoài ống, nên dãy **phân kỳ**.

### Video ngắn: Dãy số và giới hạn qua ống Epsilon

{% include reel.html src="calc-0701-sequences-limits.mp4" caption="Định nghĩa giới hạn dãy qua ống epsilon quanh L, ba kiểu hành vi dãy, định lý kẹp và định lý Weierstrass cho dãy đơn điệu bị chặn (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0701-sequence-convergence-toolkit.mp4" caption="Chuyên sâu: Quy tắc giới hạn dãy và hàm liên tục, định lý kẹp, định lý đơn điệu bị chặn và bẫy điểm bất động giả khi giải dãy truy hồi (video có lời, khoảng 3 phút 6 giây)." %}

## 3. Khám phá quy luật: Thí nghiệm số với ba kiểu dãy

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét ba dãy số với các hành vi rất khác nhau:
- $a_n = \dfrac{n+1}{2n-1}$
- $b_n = \left(1 + \dfrac{1}{n}\right)^n$
- $c_n = (-1)^n + \dfrac{1}{n}$

| $n$ | $1$ | $2$ | $5$ | $10$ | $100$ | $1000$ |
|---|---|---|---|---|---|---|
| $a_n$ | $2.0000$ | $1.0000$ | $0.6667$ | $0.5789$ | $0.5075$ | $0.5008$ |
| $b_n$ | $2.0000$ | $2.2500$ | $2.4883$ | $2.5937$ | $2.7048$ | $2.7169$ |
| $c_n$ | $0.0000$ | $1.5000$ | $-0.8000$ | $1.1000$ | $1.0100$ | $1.0010$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Dãy $a_n$ tiến về giá trị nào? Từ chỉ số $n$ nào trở đi thì $\lvert a_n - 0.5\rvert < 0.01$?
2. Dãy $b_n$ tăng hay giảm? Nó có tăng mãi ra $\infty$ không?
3. Với $c_n$, ở $n=100$ và $n=1000$ đều gần $1$, vậy $c_n$ có hội tụ về $1$ không?
4. Dãy $b_n$ có cần biết trước số $e \approx 2.71828$ để khẳng định nó hội tụ không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. $a_n \to 0.5$. Vì $\left\lvert \dfrac{n+1}{2n-1} - \dfrac{1}{2}\right\rvert = \dfrac{3}{2(2n-1)} < 0.01 \iff 2n-1 > 150 \iff n \ge 76$.
2. $b_n$ tăng ngặt nhưng bị chặn trên (luôn nhỏ hơn $3$), tiến về hằng số $e \approx 2.71828$.
3. **Không!** Vì $100$ và $1000$ đều là số chẵn nên $c_{100}, c_{1000}$ gần $1$, nhưng với $n = 1001$ (lẻ) thì $c_{1001} \approx -0.999$. Dãy tiếp tục dao động giữa $-1$ và $1$ nên phân kỳ.
4. **Không cần!** Chỉ cần biết $b_n$ tăng và bị chặn trên là đủ khẳng định dãy hội tụ (Định lý 2 bên dưới).

</details>
</div>

## 4. Định nghĩa và các định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn của dãy).** Dãy $(a_n)$ có giới hạn $L$, viết $\lim_{n\to\infty}a_n=L$ hay $a_n\to L$, nếu với mọi $\varepsilon>0$ tồn tại số $N$ sao cho $\lvert a_n-L\rvert<\varepsilon$ với mọi $n>N$. Dãy có giới hạn hữu hạn gọi là **hội tụ**, ngược lại gọi là **phân kỳ**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Chứng minh bằng định nghĩa $\dfrac{n+1}{2n-1}\to\dfrac{1}{2}$.

Ta có $\left\lvert\dfrac{n+1}{2n-1}-\dfrac{1}{2}\right\rvert=\dfrac{3}{2(2n-1)}$. Muốn biểu thức này nhỏ hơn $\varepsilon$ chỉ cần $2n-1>\dfrac{3}{2\varepsilon}$, nên chọn $N=\dfrac{3}{4\varepsilon}+\dfrac{1}{2}$. Khi $n>N$, bất đẳng thức $\lvert a_n - \tfrac{1}{2}\rvert < \varepsilon$ luôn đúng.
</div>

Các quy tắc tính giới hạn tổng, hiệu, tích, thương và nguyên lý kẹp (bài 01_03, 01_04) đều đúng cho dãy với cùng cách chứng minh. Thêm một liên kết rất tiện lợi với giải tích hàm liên tục:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Liên kết với giới hạn hàm số).** Nếu $\lim_{x\to\infty}f(x)=L$ và $a_n=f(n)$ thì $a_n\to L$. Ngoài ra, nếu $a_n\to L$ và hàm $g$ liên tục tại $L$ thì $g(a_n)\to g(L)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Các giới hạn chuẩn).**

- $r^n\to0$ nếu $\lvert r\rvert<1$; $r^n\to\infty$ nếu $r>1$; $(-1)^n$ phân kỳ (dao động giữa $\pm1$).
- $\dfrac{\ln n}{n}\to0$: áp dụng quy tắc L'Hôpital cho hàm liên tục $\lim_{x\to\infty}\dfrac{\ln x}{x}=\lim_{x\to\infty}\dfrac{1/x}{1}=0$.
- $n^{1/n}=e^{\ln n/n}\to e^0=1$ (dùng tính liên tục của hàm $e^x$).
- $\left(1+\dfrac{r}{n}\right)^n\to e^r$: vì $n\ln(1+\tfrac{r}{n})\to r$ (bài 01_04).
</div>

Khi không có công thức tường minh $a_n = f(n)$ (đặc biệt là các dãy truy hồi), công cụ mạnh nhất là tính đơn điệu và bị chặn:

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dãy đơn điệu bị chặn).** Dãy tăng ($a_n \le a_{n+1}$) và bị chặn trên ($a_n \le M$) thì hội tụ, và giới hạn bằng $\sup_n a_n$. Tương tự, dãy giảm và bị chặn dưới thì hội tụ (về $\inf_n a_n$).
</div>

## 5. Chứng minh và bản chất toán học: Tại sao đơn điệu + bị chặn lại đủ?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2.** Tập $\lbrace a_n\rbrace$ bị chặn trên nên theo tiên đề đầy đủ của số thực (bài 00_01), nó có cận trên đúng $L=\sup a_n$. Cho trước $\varepsilon>0$ bất kỳ. Vì $L-\varepsilon$ nhỏ hơn cận trên đúng $L$, nên $L-\varepsilon$ không thể là cận trên; do đó tồn tại chỉ số $N$ sao cho $a_N>L-\varepsilon$. Vì dãy tăng, với mọi $n>N$ ta có:

$$L-\varepsilon<a_N\le a_n\le L,$$

tức là $\lvert a_n-L\rvert<\varepsilon$. Vậy $a_n \to L$.
</div>

**Điểm cần lưu ý ("Tại sao lại thế?"):**
1. **Vai trò của tiên đề đầy đủ $\mathbb{R}$:** Nếu ta chỉ sống trong tập số hữu tỷ $\mathbb{Q}$, dãy xấp xỉ $\sqrt{2}$ ở mục 1 vẫn tăng/giảm và bị chặn, nhưng lại *không* có giới hạn trong $\mathbb{Q}$! Định lý 2 đúng chính xác là nhờ tập số thực $\mathbb{R}$ "không có lỗ hổng".
2. **Chiến lược cho dãy truy hồi $a_{n+1} = g(a_n)$:** Nếu $g$ liên tục và ta biết $a_n \to L$, thì lấy giới hạn hai vế ta được $L = g(L)$ (giới hạn là **điểm bất động** của $g$). Định lý 2 cho ta phép chứng minh $L$ *tồn tại* mà không cần đoán trước $L$.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Căn lồng nhau).** Xét $a_1=\sqrt{2}$, $a_{n+1}=\sqrt{2+a_n}$, tức là dãy $\sqrt{2},\ \sqrt{2+\sqrt{2}},\ \sqrt{2+\sqrt{2+\sqrt{2}}},\dots$

- **Bị chặn trên bởi $2$:** $a_1=\sqrt{2}<2$. Nếu $a_n<2$ thì $a_{n+1}=\sqrt{2+a_n}<\sqrt{4}=2$. Theo quy nạp, $a_n<2$ với mọi $n$.
- **Tăng ngặt:** $a_{n+1}^2-a_n^2=2+a_n-a_n^2=(2-a_n)(1+a_n)>0$ (vì $0 < a_n < 2$). Do $a_n > 0$, suy ra $a_{n+1} > a_n$.

Theo Định lý 2, dãy hội tụ về một giới hạn $L > 0$. Lấy giới hạn hai vế phương trình truy hồi: $L=\sqrt{2+L} \implies L^2-L-2=0 \implies L=2$ (loại $L=-1$). Kiểm tra bằng số: $a_7\approx 1.99985$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cảnh báo: Phải chứng minh hội tụ trước khi giải $L = g(L)$!** Với dãy $a_{n+1}=2a_n$, $a_1=1$, nếu vội vàng giải phương trình điểm bất động $L=2L$ ta sẽ ra $L=0$, nhưng thực tế dãy là $1,2,4,8,\dots \to \infty$. Phương trình $L = g(L)$ chỉ cho giá trị của giới hạn **với điều kiện giới hạn đó tồn tại**.
</div>

## 6. Ứng dụng

### Nhóm A – Tài chính và Vật lý (Quá trình lặp rời rạc)

- **Kinh tế: Lãi kép và giới hạn ghép lãi liên tục.** Gửi $100$ triệu đồng với lãi suất danh nghĩa $8\%$/năm, ghép lãi $n$ lần mỗi năm: sau một năm số tiền nhận được là $100\left(1+\tfrac{0.08}{n}\right)^n$ triệu. Ghép hằng tháng ($n=12$): $108.30$ triệu. Khi $n\to\infty$ (ghép lãi liên tục): $100e^{0.08}\approx 108.33$ triệu. Việc ghép lãi dày hơn nữa không thể làm tiền tăng vô hạn mà bị chặn bởi giới hạn chuẩn $e^r$ (chênh lệch giữa hằng tháng và liên tục chỉ khoảng $29$ nghìn đồng).
- **Vật lý: Quả bóng nảy.** Thả bóng từ độ cao $2\text{ m}$, mỗi lần nảy lên bằng $80\%$ độ cao trước: độ cao sau lần nảy thứ $n$ là $h_n=2\cdot 0.8^n\to 0$. Tuy độ cao tiến về $0$, muốn tính *tổng quãng đường* bóng đi được ta phải cộng vô hạn số hạng $h_n$ — đó là bài toán chuỗi hình học ở bài 07_02.

### Nhóm B – Học máy và Tối ưu hóa

- **Khi nào gradient descent hội tụ?** Xét bài toán tối ưu hàm bậc hai $f(x)=\tfrac{a}{2}x^2$ ($a>0$, cực tiểu tại $x=0$). Thuật toán gradient descent với tốc độ học (learning rate) $\eta > 0$ cập nhật:

  $$x_{n+1} = x_n - \eta f'(x_n) = (1-\eta a)x_n \implies x_n = (1-\eta a)^n x_0.$$

  Đây là một dãy cấp số nhân công bội $r = 1 - \eta a$. Dãy hội tụ về $0$ khi và chỉ khi $\lvert 1-\eta a\rvert < 1$, tức là:

  $$0 < \eta < \frac{2}{a}.$$

  Chẳng hạn với $a=2$, nếu chọn $\eta = 0.5$ thì $r = 0$ (tới đích ngay sau $1$ bước); nếu chọn $\eta = 0.9$ thì $x_n = (-0.8)^n x_0$ (dao động tắt dần về $0$); nhưng nếu chọn $\eta = 1.1 > \tfrac{2}{2}=1$ thì $x_n = (-1.2)^n x_0$ (dao động và nổ tung ra vô cùng!). Đây là lý do toán học khiến "tốc độ học quá lớn" làm hàm mất mát phân kỳ khi huấn luyện mạng nơ-ron.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**, kèm phần bài tập bổ sung theo phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\lim\dfrac{3n^2+1}{n^2-n}$ và $\lim\dfrac{(-1)^n}{n}$.
2. Tính $\lim\dfrac{n}{2^n}$ và $\lim\left(1+\dfrac{2}{n}\right)^n$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $3$; $0$ (kẹp giữa $\pm\tfrac{1}{n}$).
2. $0$ (dùng L'Hôpital cho $x/2^x$); $e^2$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Cho $a_1=0$, $a_{n+1}=\sqrt{6+a_n}$. Chứng minh dãy hội tụ và tìm giới hạn.
4. Chứng minh bằng định nghĩa $\varepsilon$–$N$: $\dfrac{1}{n^2}\to 0$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Quy nạp: $0\le a_n<3$ và dãy tăng vì $a_{n+1}^2 - a_n^2 = 6+a_n-a_n^2=(3-a_n)(2+a_n)>0$. Theo Định lý 2 dãy hội tụ, giới hạn thoả $L^2=6+L$, chọn $L=3$.
4. Với $\varepsilon>0$ cho trước, chọn $N=1/\sqrt{\varepsilon}$; khi $n>N$ thì $\tfrac{1}{n^2}<\varepsilon$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Dãy Fibonacci $F_1=F_2=1$, $F_{n+2}=F_{n+1}+F_n$. Giả sử $r_n=F_{n+1}/F_n$ hội tụ, chứng minh giới hạn là tỷ lệ vàng $\varphi=\tfrac{1+\sqrt{5}}{2}$.
6. Cho $a_1=1$, $a_{n+1}=\dfrac{a_n}{2}+\dfrac{1}{a_n}$ (phương pháp Newton cho $x^2=2$). Chứng minh $a_n\ge\sqrt{2}$ với mọi $n\ge 2$, dãy giảm kể từ $n=2$, và suy ra $a_n\to\sqrt{2}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Chia hai vế $F_{n+2}=F_{n+1}+F_n$ cho $F_{n+1}$ được $r_{n+1}=1+\tfrac{1}{r_n}$. Lấy giới hạn: $L=1+\tfrac{1}{L}$, giải $L^2-L-1=0$ với $L>0$ cho $L=\varphi$.
6. Theo bất đẳng thức AM–GM: $\tfrac{a}{2}+\tfrac{1}{a}\ge 2\sqrt{\tfrac{1}{2}}=\sqrt{2}$ với mọi $a>0$. Khi $a_n\ge\sqrt{2}$ thì $a_{n+1}-a_n=\tfrac{2-a_n^2}{2a_n}\le 0$. Dãy giảm và bị chặn dưới bởi $\sqrt{2}$ nên hội tụ; giới hạn thoả $L=\tfrac{L}{2}+\tfrac{1}{L} \implies L=\sqrt{2}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy tốc độ)* Sắp xếp các dãy sau theo thứ tự tiến về $0$ từ chậm nhất đến nhanh nhất khi $n\to\infty$: $\dfrac{1}{\ln n}$, $\dfrac{1}{n}$, $\dfrac{n}{2^n}$, $\dfrac{1}{n!}$. Giải thích ngắn gọn.
8. *(Tư duy phản biện)* Hai khẳng định sau đúng hay sai? Nếu sai, hãy đưa ra phản ví dụ:
   - (a) "Mọi dãy bị chặn đều hội tụ."
   - (b) "Nếu $\lim_{n\to\infty}(a_{n+1} - a_n) = 0$ thì dãy $(a_n)$ hội tụ."
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Từ chậm nhất đến nhanh nhất: $\dfrac{1}{\ln n} \gg \dfrac{1}{n} \gg \dfrac{n}{2^n} \gg \dfrac{1}{n!}$ (logarit tăng chậm nhất, rồi đến đa thức, hàm mũ, và giai thừa tăng nhanh nhất nên nghịch đảo giảm nhanh nhất).
8. Cả hai đều **sai**:
   - (a) $a_n = (-1)^n$ bị chặn trong $[-1, 1]$ nhưng phân kỳ.
   - (b) $a_n = \sqrt{n}$ có $a_{n+1}-a_n = \dfrac{1}{\sqrt{n+1}+\sqrt{n}} \to 0$, nhưng $a_n \to \infty$ (phản ví dụ kinh điển khác là $a_n = \ln n$ hoặc tổng điều hòa $H_n$).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu khái niệm **dãy Cauchy** (với mọi $\varepsilon > 0$, tồn tại $N$ sao cho $\lvert a_m - a_n\rvert < \varepsilon$ với mọi $m, n > N$). Tại sao trong $\mathbb{R}$, mọi dãy Cauchy đều hội tụ (không cần biết trước giới hạn $L$)? Ngoài ra, hãy thử kiểm tra trên bảng số liệu ở mục 1 xem sai số của thuật toán Newton $a_{n+1} = \tfrac{1}{2}(a_n + 2/a_n)$ giảm theo quy luật *bình phương* ($e_{n+1} \approx C e_n^2$ — hội tụ bậc hai) như thế nào.
{: start="9"}

**Bài tập bổ sung (phong cách Demidovich).**

10. Tính $\displaystyle\lim_{n\to\infty}\left(\sqrt{n^2+3n+1}-\sqrt{n^2-n+2}\right)$ và $\displaystyle\lim_{n\to\infty}\sqrt[n]{3^n+5^n}$.
11. Tính $\displaystyle\lim_{n\to\infty}\left(\frac{n+3}{n-1}\right)^{2n+1}$.
12. Dùng định lý kẹp tính $\displaystyle\lim_{n\to\infty}\left(\frac{1}{\sqrt{n^2+1}}+\frac{1}{\sqrt{n^2+2}}+\dots+\frac{1}{\sqrt{n^2+n}}\right)$.
13. Cho $y_n = \left(1+\dfrac{1}{n}\right)^n$. Bằng khai triển nhị thức Newton, chứng minh $(y_n)$ tăng và bị chặn trên bởi $3$.
14. Cho $a_1 > 0$ và $a_{n+1} = \dfrac{a_n}{1+a_n}$ với mọi $n\ge 1$. Chứng minh $a_n\to 0$ (gợi ý: xét $b_n=\dfrac{1}{a_n}$).
15. (Định lý Stolz–Cesàro cho trung bình cộng) Giả sử $\displaystyle\lim_{n\to\infty} a_n = L$. Chứng minh $\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\dots+a_n}{n} = L$.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

10. (a) Nhân lượng liên hợp: $\dfrac{4n-1}{\sqrt{n^2+3n+1}+\sqrt{n^2-n+2}}\to \dfrac{4}{2}=2$. (b) Kẹp: $5\le \sqrt[n]{3^n+5^n}\le 5\sqrt[n]{2}\to 5$.
11. Viết $\left(1+\dfrac{4}{n-1}\right)^{2n+1} = \left[\left(1+\dfrac{4}{n-1}\right)^{(n-1)/4}\right]^{\frac{4(2n+1)}{n-1}} \to e^8$.
12. Ta có $\dfrac{n}{\sqrt{n^2+n}} \le S_n \le \dfrac{n}{\sqrt{n^2+1}}$. Hai biên đều tiến về $1$, nên $S_n\to 1$.
13. $y_n = 1+1+\sum_{k=2}^n \dfrac{1}{k!}\left(1-\dfrac{1}{n}\right)\cdots\left(1-\dfrac{k-1}{n}\right)$. Khi $n$ tăng, số số hạng tăng và mỗi thừa số tăng, nên $(y_n)$ tăng; hơn nữa $y_n \le 2+\sum_{k=2}^n \dfrac{1}{2^{k-1}} < 3$.
14. $b_{n+1}=\dfrac{1}{a_n}+1=b_n+1$, suy ra $b_n=\dfrac{1}{a_1}+n-1$, nên $a_n=\dfrac{1}{\frac{1}{a_1}+n-1}\to 0$.
15. Với mọi $\varepsilon>0$, chọn $N$ sao cho $\lvert a_k-L\rvert<\varepsilon/2$ với $k>N$. Khi đó $\left\lvert\dfrac{1}{n}\sum_{k=1}^n a_k - L\right\rvert \le \dfrac{1}{n}\sum_{k=1}^N\lvert a_k-L\rvert + \dfrac{\varepsilon}{2} < \varepsilon$ với $n$ đủ lớn.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bản chất giới hạn ($a_n\to L$):** Với mọi ống dung sai $\varepsilon > 0$ quanh $L$, chỉ có hữu hạn số hạng đầu nằm ngoài ống; toàn bộ phần đuôi từ chỉ số $N$ trở đi nằm gọn trong $(L-\varepsilon, L+\varepsilon)$.
- **Công cụ tính:** Các quy tắc đại số, nguyên lý kẹp và liên kết hàm liên tục ($f(x)\to L \implies f(n)\to L$). Các giới hạn chuẩn: $r^n\to 0$ ($\lvert r\rvert<1$), $\ln n/n\to 0$, $n^{1/n}\to 1$, $(1+r/n)^n\to e^r$.
- **Dãy truy hồi:** Dãy đơn điệu bị chặn luôn hội tụ (nhờ tính đầy đủ của $\mathbb{R}$). Luôn **chứng minh hội tụ trước**, rồi mới giải phương trình điểm bất động $L=g(L)$.
- **Ứng dụng:** Lãi kép liên tục ($e^r$) và điều kiện ổn định $0<\eta<2/a$ của gradient descent trên hàm bậc hai.
</div>
