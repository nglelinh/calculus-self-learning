---
layout: post
title: "Chuỗi số, chuỗi hình học và chuỗi điều hoà"
chapter: '07'
order: 2
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Tổng riêng và sự hội tụ của chuỗi, tổng của chuỗi hình học, chuỗi lồng nhau, điều kiện cần và sự phân kỳ của chuỗi điều hoà."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa tổng của chuỗi vô hạn thông qua giới hạn của dãy tổng riêng;
- nhận diện và tính tổng chính xác của chuỗi hình học và chuỗi lồng nhau (telescoping);
- vận dụng điều kiện cần $a_n\to 0$ để phát hiện nhanh chuỗi phân kỳ, đồng thời hiểu vì sao chiều ngược lại sai;
- chứng minh chuỗi điều hoà phân kỳ (lập luận nhóm của Oresme) và ước lượng tổng riêng $S_N \approx \ln N$;
- tính giá trị hiện tại của niên kim, tổng phần thưởng chiết khấu trong học tăng cường và quãng đường quả bóng nảy.

</div>

## 1. Bài toán mở đầu: Cộng vô hạn số dương có luôn ra vô cùng?

Hãy đặt mình vào ba tình huống thực tế sau:
1. **Vật lý:** Một quả bóng cao su được thả từ độ cao $2\text{ m}$. Mỗi lần chạm đất, nó nảy lên bằng $80\%$ độ cao trước đó — về mặt lý thuyết, nó nảy *vô số lần*. Liệu tổng quãng đường bóng đi được có phải là vô hạn?
2. **Tài chính:** Một quỹ học bổng cam kết chi trả $10$ triệu đồng vào cuối mỗi năm *mãi mãi* (trợ cấp vĩnh viễn), với lãi suất chiết khấu $8\%$/năm. Hôm nay ta cần bỏ vào quỹ bao nhiêu tiền để nuôi được lời hứa vô tận đó?
3. **Học máy (Reinforcement Learning):** Một tác tử nhận phần thưởng $r_k$ ở mỗi bước $k$, nhưng phần thưởng tương lai bị chiết khấu bởi hệ số $\gamma < 1$. Tổng phần thưởng chiết khấu $\sum_{k=0}^\infty \gamma^k r_k$ có hữu hạn không?

Cả ba bài toán đều yêu cầu ta cộng **vô hạn** số hạng. Trực giác thông thường dễ mách bảo rằng "cộng mãi những số dương thì tổng phải tăng ra vô cùng". Nhưng thực tế không đơn giản như vậy — có những tổng vô hạn hội tụ về một con số hữu hạn gọn gàng, trong khi có những tổng với số hạng tiến rất sát về $0$ lại vẫn phình to mãi không có trần!

## 2. Trực giác hình học: Chiếc bánh chia đôi vs. chồng khối nhô khỏi mép bàn

![Chuỗi hình học hội tụ so với chuỗi điều hòa phân kỳ]({{ site.baseurl }}/img/chapter07/07_02_geometric_harmonic_series.svg)
*Số hạng $(1/2)^{n-1}$ (xanh) giảm theo cấp số nhân cho tổng bằng $2$, trong khi $1/n$ (đỏ) giảm quá chậm khiến tổng tiến ra $\infty$.*

Để thấy rõ ranh giới đó, hãy xét hai bức tranh đối lập:

1. **Chia đôi hình vuông đơn vị (Chuỗi hình học):** Lấy một tờ giấy hình vuông diện tích $1$. Cắt một nửa ($\tfrac{1}{2}$), rồi cắt một nửa phần còn lại ($\tfrac{1}{4}$), rồi $\tfrac{1}{8}, \tfrac{1}{16}, \dots$ Dù cắt vô hạn lần, toàn bộ các mảnh ghép lại **không bao giờ vượt quá tờ giấy ban đầu**:

   $$\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \dots = 1.$$

2. **Chồng gạch nhô khỏi mép bàn (Chuỗi điều hoà):** Nếu xếp các viên gạch giống hệt nhau có chiều dài $1$ sao cho viên trên cùng nhô ra $\tfrac{1}{2}$, viên thứ hai nhô thêm $\tfrac{1}{4}$, viên thứ ba $\tfrac{1}{6}$, ..., viên thứ $n$ nhô thêm $\tfrac{1}{2n}$, thì tổng độ nhô ra khỏi mép bàn là $\tfrac{1}{2}\left(1 + \tfrac{1}{2} + \tfrac{1}{3} + \dots + \tfrac{1}{n}\right)$. Điều đáng kinh ngạc là độ nhô này **không có giới hạn**: bạn có thể cho chồng gạch vươn xa bao nhiêu tùy ý nếu có đủ gạch!
{: start="2"}

Sự khác biệt nằm ở cách cộng dồn các tổng hữu hạn: ta không bao giờ "cộng vô hạn số cùng lúc", mà quan sát **dãy các tổng riêng** $S_1, S_2, S_3, \dots$ khi cộng thêm từng số hạng một.

## 3. Khám phá quy luật: Thí nghiệm số với hai chuỗi kinh điển

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Ta so sánh tổng riêng $S_N = \sum_{n=1}^N a_n$ của hai chuỗi có số hạng đều tiến về $0$:
- Chuỗi A (hình học): $a_n = \left(\dfrac{1}{2}\right)^n$
- Chuỗi B (điều hoà): $a_n = \dfrac{1}{n}$

| Số hạng cộng $N$ | $1$ | $5$ | $10$ | $100$ | $1000$ | $10^6$ |
|---|---|---|---|---|---|---|
| Tổng riêng Chuỗi A | $0.5000$ | $0.9688$ | $0.9990$ | $1 - 2^{-100}$ | $\approx 1$ | $\approx 1$ |
| Tổng riêng Chuỗi B | $1.0000$ | $2.2833$ | $2.9290$ | $5.1874$ | $7.4855$ | $14.3927$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Tại sao Chuỗi A gần như "đóng băng" ở $1$ ngay từ $N = 10$, còn Chuỗi B vẫn nhích lên đều đặn?
2. Từ $N = 10$ lên $N = 100$ (gấp $10$ lần số hạng), tổng riêng Chuỗi B tăng thêm bao nhiêu? Từ $N = 100$ lên $N = 1000$ tăng thêm bao nhiêu?
3. Quy luật tăng thêm mỗi khi nhân $10$ lần $N$ gợi nhớ đến hàm số nào?
4. Nếu số hạng tổng quát $a_n \to 0$, ta có dám kết luận ngay chuỗi hội tụ không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Số hạng của Chuỗi A giảm theo cấp số nhân ($2^{-n}$), phần đuôi còn lại nhỏ không đáng kể. Số hạng $\tfrac{1}{n}$ của Chuỗi B giảm quá chậm nên phần đuôi vẫn tích lũy được đáng kể.
2. Từ $10 \to 100$: tăng $5.1874 - 2.9290 \approx 2.258$. Từ $100 \to 1000$: tăng $7.4855 - 5.1874 \approx 2.298$. Chú ý rằng $\ln(10) \approx 2.3026$!
3. Quy luật tăng cộng tính mỗi khi nhân $N$ chính là đặc trưng của hàm **logarit tự nhiên** $\ln N$. Thực tế $S_N \approx \ln N + 0.5772$, tăng mãi ra $\infty$ (dù rất chậm).
4. **Không!** $a_n \to 0$ chỉ là điều kiện *cần*, hoàn toàn không phải điều kiện *đủ*.

</details>
</div>

## 4. Định nghĩa và các định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chuỗi số và tổng riêng).** Với dãy $(a_n)$, **tổng riêng thứ $N$** là $S_N=a_1+a_2+\dots+a_N$. Chuỗi $\sum_{n=1}^\infty a_n$ **hội tụ** và có tổng $S$ nếu dãy tổng riêng $S_N\to S$; ngược lại chuỗi **phân kỳ**.
</div>

Nếu $\sum a_n=A$ và $\sum b_n=B$ hội tụ thì $\sum(\alpha a_n+\beta b_n)=\alpha A+\beta B$ (suy ra từ quy tắc giới hạn cho tổng riêng). Ngoài ra, bỏ đi hoặc thêm vào hữu hạn số hạng đầu không làm thay đổi tính hội tụ của chuỗi (dù có thể làm đổi giá trị tổng).

Hai họ chuỗi cơ bản nhất mà ta có thể tính tổng tường minh bằng đại số là **chuỗi hình học** và **chuỗi lồng nhau**:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Chuỗi hình học).** Với $a\ne 0$, chuỗi $\sum_{n=0}^\infty ar^n$ hội tụ khi và chỉ khi $\lvert r\rvert < 1$, và khi đó:

$$\sum_{n=0}^\infty ar^n=\frac{a}{1-r}.$$

</div>

Khi gặp một chuỗi bất kỳ, phép thử đầu tiên và rẻ tiền nhất là kiểm tra xem số hạng tổng quát có dần về $0$ hay không:

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Điều kiện cần để chuỗi hội tụ).** Nếu $\sum a_n$ hội tụ thì $\lim_{n\to\infty} a_n = 0$. Tương đương (phản đảo): nếu $a_n\not\to 0$ thì chuỗi **phân kỳ**.
</div>

Tuy nhiên, ranh giới phân kỳ nổi tiếng nhất cho thấy $a_n \to 0$ là chưa đủ:

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Chuỗi điều hoà phân kỳ).** $\displaystyle\sum_{n=1}^\infty\frac{1}{n}=\infty$, mặc dù $\dfrac{1}{n}\to 0$.
</div>

## 5. Chứng minh và bản chất toán học: Tại sao lại thế?

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1 (Chuỗi hình học).** Với $r\ne 1$: viết $S_N=a+ar+\dots+ar^N$ và nhân $r$: $rS_N=ar+\dots+ar^{N+1}$. Trừ hai đẳng thức, mọi số hạng ở giữa tự triệt tiêu:

$$(1-r)S_N=a(1-r^{N+1}) \implies S_N=a\,\frac{1-r^{N+1}}{1-r}.$$

Khi $\lvert r\rvert < 1$, ta có $r^{N+1}\to 0$ nên $S_N\to\dfrac{a}{1-r}$. Khi $\lvert r\rvert \ge 1$, số hạng $ar^N$ không dần về $0$ nên chuỗi phân kỳ theo Định lý 2.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 2 (Điều kiện cần).** Nếu $S_N \to S$ (hữu hạn), thì $S_{N-1} \to S$. Do đó $a_N = S_N - S_{N-1} \to S - S = 0$.
</div>

**Tại sao $a_n \to 0$ vẫn có thể phân kỳ?** Định lý 2 chỉ nói rằng $a_n$ phải nhỏ dần về $0$ để tổng riêng ngừng nhảy vọt từng bước lớn. Nhưng nếu các bước nhảy nhỏ đi *quá chậm*, việc cộng dồn vô hạn bước nhỏ vẫn có thể đẩy tổng vượt mọi giới hạn! Chứng minh kinh điển của Nicole Oresme cho thấy rõ điều này bằng cách gom nhóm:

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 3 (Oresme, thế kỷ 14).** Gom các số hạng của chuỗi điều hoà thành từng nhóm có độ dài $1, 1, 2, 4, 8, \dots$ (lũy thừa của $2$):

$$1+\frac{1}{2}+\left(\frac{1}{3}+\frac{1}{4}\right)+\left(\frac{1}{5}+\frac{1}{6}+\frac{1}{7}+\frac{1}{8}\right)+\dots \ge 1+\frac{1}{2}+\frac{2}{4}+\frac{4}{8}+\dots$$

Mỗi nhóm $\left(\tfrac{1}{2^{k-1}+1}+\dots+\tfrac{1}{2^k}\right)$ có đúng $2^{k-1}$ số hạng, mỗi số hạng đều $\ge \tfrac{1}{2^k}$, nên tổng cả nhóm luôn $\ge 2^{k-1}\cdot\tfrac{1}{2^k} = \tfrac{1}{2}$. Vì vậy:

$$S_{2^k} \ge 1 + \frac{k}{2} \to \infty.$$

Dãy tổng riêng $(S_N)$ tăng và không bị chặn trên, nên $S_N \to \infty$.
</div>

Chuỗi điều hoà phân kỳ cực kỳ chậm: $S_N\approx\ln N+0.5772$ (hằng số Euler–Mascheroni; bài 07_03 giải thích nguồn gốc số $\ln N$). Một triệu số hạng đầu chỉ cho $S_{10^6}\approx 14.39$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chuỗi hình học & chuỗi lồng nhau).**

- **Số thập phân vô hạn tuần hoàn:** $0.999\ldots=\dfrac{9}{10}+\dfrac{9}{100}+\dots=\dfrac{9/10}{1-1/10}=1$. Không phải "xấp xỉ $1$", mà bằng đúng $1$ theo định nghĩa giới hạn tổng riêng!
- **Chuỗi lồng nhau (telescoping):** Tính $\sum_{n=1}^\infty\dfrac{1}{n(n+1)}$. Phân tích $\dfrac{1}{n(n+1)}=\dfrac{1}{n}-\dfrac{1}{n+1}$, khi đó các số hạng giữa triệt tiêu lẫn nhau:

  $$S_N = \left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \dots + \left(\frac{1}{N} - \frac{1}{N+1}\right) = 1 - \frac{1}{N+1} \to 1.$$

</div>

## Video ngắn

{% include reel.html src="harmonic-stacking.mp4" caption="Chồng khối nhô khỏi mép bàn: độ nhô bằng nửa tổng điều hoà, lớn mãi không có trần; so sánh với tích phân ∫ dx/x và hằng số Euler 0.5772, chuỗi 1/n² hội tụ về π²/6, chuỗi đan dấu về ln 2, bỏ mọi số có chữ số 9 thì hội tụ (≈ 22.92), và chỉ giữ 1/p nguyên tố thì vẫn phân kỳ như ln(ln n) (video không lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-0702-geometric-p-series.mp4" caption="Hình vuông vô hạn của chuỗi hình học và ranh giới p-chuỗi: chia đôi hình vuông đơn vị chứng minh ∑(1/2)ⁿ = 1, đối xứng 3 màu chứng minh ∑(1/4)ⁿ = 1/3, công thức tổng quát |r| < 1 so với |r| ≥ 1, và so sánh tích phân tại ngưỡng p = 1 (chuỗi điều hòa vượt ∫ dx/x = ln N → +∞ còn ∑ 1/n² chui gọn dưới 1/x² hội tụ về π²/6) (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

## 6. Ứng dụng

Từ công thức chuỗi hình học $\sum_{n=0}^\infty ar^n = \dfrac{a}{1-r}$, hàng loạt bài toán thực tế về chiết khấu và quá trình giảm dần theo tỷ lệ được giải quyết gọn ghẽ.

### Nhóm A – Kinh tế và Học máy (Chiết khấu theo thời gian)

- **Kinh tế: Niên kim và trợ cấp vĩnh viễn.** Nhận $P$ đồng vào cuối mỗi năm trong $n$ năm, lãi suất $i$ mỗi năm. Giá trị hiện tại là tổng hữu hạn của chuỗi hình học công bội $r = \tfrac{1}{1+i}$:

  $$PV=\sum_{k=1}^n\frac{P}{(1+i)^k}=P\,\frac{1-(1+i)^{-n}}{i}.$$

  Với $P=10$ triệu, $i=8\%$, $n=10$: $PV\approx 67.10$ triệu. Khi $n\to\infty$ (trợ cấp vĩnh viễn ở bài toán mở đầu): $PV=\tfrac{P}{i}=\tfrac{10}{0.08}=125$ triệu đồng.
- **Học máy: Chiết khấu trong học tăng cường (Reinforcement Learning).** Tổng phần thưởng chiết khấu là $G=\sum_{k=0}^\infty\gamma^k r_k$. Nếu mọi $\lvert r_k\rvert\le R$ và $0\le\gamma<1$ thì $\lvert G\rvert\le\dfrac{R}{1-\gamma}$. Với $\gamma=0.9$ và phần thưởng $1$ mỗi bước, $G=10$: đại lượng $\tfrac{1}{1-\gamma}$ thường được gọi là "tầm nhìn hiệu dụng" (effective horizon) của tác tử.

### Nhóm B – Tin học và Vật lý (Quá trình phân rã theo tỷ lệ)

- **Tin học: Thuật toán chia để trị.** Nếu mỗi tầng đệ quy chỉ phải xử lý trên một nửa kích thước dữ liệu của tầng trước (ví dụ tìm trung vị bằng quickselect trong trường hợp trung bình/tốt), tổng số phép toán là $n+\tfrac{n}{2}+\tfrac{n}{4}+\dots\le 2n$: độ phức tạp vẫn là tuyến tính $O(n)$ chứ không phải $O(n\log n)$.
- **Vật lý: Quả bóng nảy.** Quay lại bài toán mở đầu: thả bóng từ $2\text{ m}$, mỗi lần nảy cao bằng $80\%$ lần trước. Trừ lần rơi đầu tiên dài $2\text{ m}$, mỗi lần nảy tiếp theo bóng đi cả lên và xuống, nên tổng quãng đường là:

  $$S = 2 + 2\sum_{k=1}^\infty 2\cdot 0.8^k = 2 + 2\cdot\frac{1.6}{1 - 0.8} = 18\text{ m}.$$

  Bóng nảy vô số lần nhưng tổng quãng đường chỉ dài đúng $18\text{ m}$!

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**, kèm phần bài tập bổ sung theo phong cách Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\sum_{n=0}^\infty\left(\tfrac{2}{3}\right)^n$ và $\sum_{n=1}^\infty 3\left(-\tfrac{1}{2}\right)^n$.
2. Viết $0.272727\ldots$ dưới dạng phân số tối giản.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $\dfrac{1}{1-2/3} = 3$; $3\cdot\dfrac{-1/2}{1+1/2}=-1$.
2. $\dfrac{27}{100}\cdot\dfrac{1}{1-1/100}=\dfrac{27}{99}=\dfrac{3}{11}$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\sum_{n=1}^\infty\dfrac{1}{n^2+3n+2}$.
4. Chứng minh $\sum\dfrac{n}{n+1}$ và $\sum\ln\left(1+\dfrac{1}{n}\right)$ phân kỳ.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Tách $\dfrac{1}{(n+1)(n+2)}=\dfrac{1}{n+1}-\dfrac{1}{n+2}$, lồng nhau cho $S_N = \dfrac{1}{2} - \dfrac{1}{N+2} \to \dfrac{1}{2}$.
4. Với $\sum\tfrac{n}{n+1}$: $\tfrac{n}{n+1}\to 1\ne 0$ nên phân kỳ theo điều kiện cần. Với chuỗi thứ hai: dù $a_n = \ln(1+\tfrac{1}{n}) \to 0$, tổng riêng lồng nhau $S_N=\sum_{n=1}^N \bigl(\ln(n+1)-\ln n\bigr) = \ln(N+1)\to\infty$ nên phân kỳ.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Biến ngẫu nhiên hình học $X$ (số lần thử đến khi thành công lần đầu, xác suất thành công $p\in(0,1]$) có $P(X=k)=p(1-p)^{k-1}$. Chứng minh tổng các xác suất bằng $1$ và kỳ vọng $E[X]=\sum_{k\ge 1}kp(1-p)^{k-1}=\dfrac{1}{p}$.
6. Với $\lvert x\rvert < 1$, tính $\sum_{k=1}^\infty kx^k$, rồi suy ra $\sum_{k\ge 1}\dfrac{k}{2^k}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Chuỗi xác suất là chuỗi hình học công bội $q=1-p$: $\sum_{k\ge 1}pq^{k-1}=\dfrac{p}{1-q}=1$. Với $T=\sum_{k\ge 1} kq^{k-1}$, lấy $T-qT=\sum_{k\ge 0}q^k=\tfrac{1}{1-q}$, suy ra $T=\tfrac{1}{(1-q)^2}=\tfrac{1}{p^2}$ và $E[X]=pT=\tfrac{1}{p}$.
6. Cùng kỹ thuật nhân $x$ rồi trừ: $\sum_{k=1}^\infty kx^k=\dfrac{x}{(1-x)^2}$. Thay $x=\tfrac{1}{2}$ được tổng bằng $2$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy tốc độ)* Một sinh viên viết: "Vì $\lim_{n\to\infty}\dfrac{1}{\sqrt{n}} = 0$ nên chuỗi $\sum_{n=1}^\infty \dfrac{1}{\sqrt{n}}$ hội tụ". Hãy chỉ ra lỗi sai logic trong lập luận này và chứng minh chuỗi đó thực sự phân kỳ (gợi ý: so sánh với chuỗi điều hoà).
8. *(Tư duy phản biện)* Xét chuỗi $\sum_{n=1}^\infty \dfrac{1}{1000n}$. Vì nhân tử $1/1000$ rất nhỏ, liệu tổng riêng của nó có bị chặn không? Nếu muốn tổng riêng vượt quá $10$, cần khoảng bao nhiêu số hạng (ước lượng theo $S_N \approx \ln N$)?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Lỗi sai: nhầm lẫn giữa điều kiện *cần* ($a_n \to 0$) và điều kiện *đủ*. Hơn nữa $\dfrac{1}{\sqrt{n}} \ge \dfrac{1}{n}$ với mọi $n \ge 1$, nên tổng riêng của $\sum \dfrac{1}{\sqrt{n}}$ lớn hơn tổng riêng chuỗi điều hoà và tiến ra $\infty$.
8. Không bị chặn! Nhân một hằng số khác $0$ ($\tfrac{1}{1000}$) không làm đổi tính phân kỳ. Muốn $\tfrac{1}{1000} H_N > 10 \iff H_N > 10000 \iff \ln N \approx 10000$, cần khoảng $N \approx e^{10000}$ số hạng — con số lớn hơn số nguyên tử trong vũ trụ quan sát được, nhưng về mặt toán học chuỗi vẫn phân kỳ ra $\infty$!
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Tìm hiểu **chuỗi Kempner**: nếu lấy chuỗi điều hoà $\sum \tfrac{1}{n}$ nhưng **bỏ đi mọi số hạng có chứa chữ số $9$** ở mẫu số (như $\tfrac{1}{9}, \tfrac{1}{19}, \tfrac{1}{90}, \dots$), chuỗi còn lại bất ngờ **hội tụ** về khoảng $22.92$! Hãy thử giải thích vì sao chỉ cần bỏ đi một chữ số lại đủ làm thay đổi hoàn toàn tính hội tụ (gợi ý: đếm số các số có $k$ chữ số không chứa chữ số $9$: có $8 \cdot 9^{k-1}$ số, và mỗi số nghịch đảo đều $\le 10^{-(k-1)}$).
{: start="9"}

**Bài tập bổ sung (phong cách Demidovich).**

10. Tính tổng chuỗi lồng nhau: $\displaystyle\sum_{n=1}^\infty \frac{1}{n(n+1)(n+2)}$.
11. Tính tổng các chuỗi: $\displaystyle\sum_{n=1}^\infty \frac{2^n + 3^n}{6^n}$ và $\displaystyle\sum_{n=1}^\infty \arctan\frac{1}{n^2+n+1}$.
12. Xét sự hội tụ của $\displaystyle\sum_{n=1}^\infty \frac{\sqrt{n+1}-\sqrt{n}}{\sqrt{n}}$ và $\displaystyle\sum_{n=1}^\infty \left(\sqrt{n+1}-\sqrt{n}\right)$.
13. Một quả bóng được thả từ độ cao $10\text{ m}$; mỗi lần chạm đất nảy lên bằng $\dfrac{3}{4}$ độ cao trước đó. Tính tổng quãng đường bóng đi được đến khi dừng hẳn.
14. (Định lý Olivier) Chứng minh rằng nếu $\sum a_n$ hội tụ với $a_n\ge 0$ đơn điệu giảm thì $\displaystyle\lim_{n\to\infty} n a_n = 0$.
15. Chứng minh chuỗi điều hoà tổng quát $\displaystyle\sum_{n=1}^\infty \frac{1}{an+b}$ ($a>0$, $b\ge 0$) phân kỳ bằng cách so sánh với $\sum \dfrac{1}{n}$.
{: start="10"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

10. $\dfrac{1}{n(n+1)(n+2)}=\dfrac{1}{2}\left(\dfrac{1}{n(n+1)}-\dfrac{1}{(n+1)(n+2)}\right)$, tổng riêng $S_N=\dfrac{1}{2}\left(\dfrac{1}{2}-\dfrac{1}{(N+1)(N+2)}\right)\to \dfrac{1}{4}$.
11. (a) Tách thành $\sum(1/3)^n + \sum(1/2)^n = \dfrac{1}{2}+1=\dfrac{3}{2}$. (b) Dùng $\arctan\dfrac{1}{n^2+n+1}=\arctan(n+1)-\arctan n$: tổng riêng là $\arctan(N+1)-\dfrac{\pi}{4}\to \dfrac{\pi}{4}$.
12. (a) $\dfrac{\sqrt{n+1}-\sqrt{n}}{\sqrt{n}}=\dfrac{1}{\sqrt{n}(\sqrt{n+1}+\sqrt{n})} \ge \dfrac{1}{2(n+1)}$, phân kỳ. (b) Tổng riêng $S_N=\sqrt{N+1}-1\to\infty$, phân kỳ dù số hạng tổng quát tiến về $0$.
13. $S = 10 + 2\cdot 10\sum_{k=1}^\infty \left(\dfrac{3}{4}\right)^k = 10 + 20\cdot 3 = 70\text{ m}$.
14. Vì $\sum a_n$ hội tụ nên $S_{2n}-S_n = a_{n+1}+\dots+a_{2n}\to 0$. Do $(a_k)$ giảm, $S_{2n}-S_n \ge n a_{2n}\ge 0$, suy ra $2n a_{2n}\to 0$ (và tương tự $(2n+1)a_{2n+1}\to 0$).
15. Với mọi $n\ge 1$, $\dfrac{1}{an+b}\ge \dfrac{1}{(a+b)n}$, nên chuỗi phân kỳ theo so sánh với chuỗi điều hoà.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bản chất của chuỗi:** $\sum a_n$ là giới hạn của dãy tổng riêng $S_N = a_1 + \dots + a_N$, không phải phép cộng vô hạn số cùng lúc.
- **Hai chuỗi tính được trực tiếp:** Chuỗi hình học $\sum_{n\ge 0}ar^n=\tfrac{a}{1-r}$ khi $\lvert r\rvert<1$ (phân kỳ khi $\lvert r\rvert\ge 1$); chuỗi lồng nhau viết $a_n=b_n-b_{n+1}$ để $S_N=b_1-b_{N+1}$.
- **Bẫy tư duy cần tránh:** $a_n \to 0$ chỉ là điều kiện *cần* (nếu $a_n\not\to 0$ thì phân kỳ ngay), không phải điều kiện *đủ*: chuỗi điều hoà $\sum \tfrac{1}{n}$ phân kỳ với $S_N \approx \ln N$.
- **Ứng dụng:** Niên kim/trợ cấp vĩnh viễn, chiết khấu phần thưởng trong học tăng cường, chia để trị và bài toán quả bóng nảy đều quy về chuỗi hình học.
</div>
