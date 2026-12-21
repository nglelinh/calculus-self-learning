---
layout: post
title: "Công thức Taylor và phần dư"
chapter: '08'
order: 1
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Đa thức Taylor bậc n, phần dư dạng Lagrange và dạng Peano, ước lượng sai số khi xấp xỉ hàm bằng đa thức."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được *vì sao* đa thức Taylor là phép xấp xỉ đa thức tốt nhất tại một điểm;
- viết đa thức Taylor bậc $n$ (và Maclaurin) của một hàm số tại tâm $a$;
- phát biểu và chứng minh công thức Taylor với phần dư dạng Lagrange;
- ước lượng sai số khi xấp xỉ, chọn bậc $n$ đủ để đạt độ chính xác cho trước, và dùng phần dư dạng Peano để tính giới hạn.

</div>

## 1. Bài toán mở đầu: Máy tính "tính" $\sin x$ và $e^x$ bằng cách nào?

Xét bài toán lập trình cho một bộ vi điều khiển nhỏ (như trên cảm biến hoặc tàu thăm dò) chỉ có bộ xử lý thực hiện nhanh bốn phép toán cơ bản $+, -, \times, /$. Cảm biến cần tính $\sin(0.5)$ hoặc $\sqrt{1.1}$ với sai số nhỏ hơn $10^{-5}$. Bộ vi điều khiển không thể lưu một bảng tra vô hạn mọi giá trị của $\sin x$.

Ở bài 02_04, ta đã dùng **xấp xỉ tuyến tính** (tiếp tuyến):

$$f(x) \approx f(a) + f'(a)(x - a).$$

Đường thẳng tiếp tuyến khớp giá trị và độ dốc tại $a$, nhưng khi $x$ rời xa $a$ một chút, đường cong uốn lượn khiến đường thẳng lệch đi rất nhanh.

**Câu hỏi:**
1. Làm thế nào "uốn" đường thẳng thành một đa thức bậc cao hơn để bám sát đồ thị $f(x)$ hơn, mà vẫn chỉ dùng phép cộng và nhân?
2. Quan trọng hơn: khi thay $f(x)$ bằng một đa thức bậc $n$, **ta sai bao nhiêu**, và làm sao chắc chắn sai số nằm dưới ngưỡng cho trước (chẳng hạn $10^{-5}$)?

Công thức Taylor trả lời trọn vẹn cả hai câu hỏi đó.

{% include living-textbook.html src="living_textbook_calc_taylor.mp4" caption="Đa thức Taylor quanh gốc tọa độ: khi lần lượt bổ sung các số hạng bậc 1, 3, 5 và 7, đường cong đa thức uốn lượn ôm sát lấy đồ thị sin x trên khoảng ngày càng rộng (Living Math Textbook, thuyết minh tiếng Việt)." %}

## 2. Trực giác hình học: Khớp từ vị trí, độ dốc đến độ cong

![Đa thức Taylor T1, T3, T5 xấp xỉ sin x]({{ site.baseurl }}/img/chapter08/08_01_taylor_polynomials.svg)
*Khi bậc đa thức Taylor tăng ($T_1 \to T_3 \to T_5$), đường cong đa thức ôm sát $\sin x$ trên khoảng ngày càng rộng quanh $0$.*

Để một đa thức $T_n(x)$ bậc không quá $n$ xấp xỉ tốt nhất đồ thị $y = f(x)$ gần điểm $x = a$, ta yêu cầu $T_n(x)$ và $f(x)$ trùng khớp tại $x = a$ đến nhiều cấp đạo hàm nhất có thể:

1. **Bậc $0$ (Hằng số):** Khớp *vị trí* $T_0(a) = f(a) \implies T_0(x) = f(a)$. Đồ thị là đường nằm ngang.
2. **Bậc $1$ (Tiếp tuyến):** Khớp thêm *độ dốc* $T_1'(a) = f'(a) \implies T_1(x) = f(a) + f'(a)(x-a)$.
3. **Bậc $2$ (Parabol mật tiếp):** Khớp thêm *độ cong* $T_2''(a) = f''(a)$. Vì đạo hàm cấp $2$ của $(x-a)^2$ là $2!$, ta phải chia cho $2!$: $T_2(x) = f(a) + f'(a)(x-a) + \dfrac{f''(a)}{2!}(x-a)^2$.
4. **Bậc $n$ (Đa thức Taylor):** Tiếp tục khớp mọi đạo hàm đến cấp $n$ tại $a$: $T_n^{(k)}(a) = f^{(k)}(a)$ với mọi $k = 0, 1, \dots, n$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đa thức Taylor và phần dư).** Cho hàm $f$ có đạo hàm đến cấp $n$ tại $a$. **Đa thức Taylor bậc $n$** của $f$ tại tâm $a$ là

$$T_n(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x-a)^k = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \cdots + \frac{f^{(n)}(a)}{n!}(x-a)^n.$$

Khi $a = 0$, ta gọi là **đa thức Maclaurin**. Hiệu $R_n(x) = f(x) - T_n(x)$ được gọi là **phần dư** (sai số của phép xấp xỉ).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
- Với $f(x) = e^x$ tại $a = 0$: mọi đạo hàm đều bằng $e^x$, nên $f^{(k)}(0) = 1$ với mọi $k$. Do đó $T_n(x) = 1 + x + \dfrac{x^2}{2!} + \cdots + \dfrac{x^n}{n!}$.
- Với $f(x) = \sin x$ tại $a = 0$: dãy đạo hàm tại $0$ lặp lại chu kỳ $0, 1, 0, -1$, nên các số hạng bậc chẵn biến mất: $T_5(x) = x - \dfrac{x^3}{6} + \dfrac{x^5}{120}$ (và $T_6(x) = T_5(x)$).
</div>

### Video ngắn: Công thức Taylor và phần dư Lagrange, Peano

{% include reel.html src="calc-0801-taylor-formula-remainder.mp4" caption="Đa thức Taylor bám sát sin x qua các bậc, ý nghĩa hệ số chia k giai thừa, chặn sai số phần dư Lagrange và ứng dụng phần dư Peano tính giới hạn 0/0 (video có lời, khoảng 3 phút 1 giây)." %}

{% include reel.html src="calc-0801-taylor-remainder.mp4" caption="Đào sâu phần dư Lagrange của công thức Taylor: ý nghĩa điểm trung gian ξ, mẹo chặn trên đạo hàm bằng M, ví dụ ước lượng sin(0.1) và e với tốc độ hội tụ của (n + 1)! (video có lời, 3 phút 4 giây)." %}

## 3. Bản chất toán học: Tại sao hệ số có $k!$ và phần dư dạng Lagrange

Tại sao hệ số bắt buộc phải là $\dfrac{f^{(k)}(a)}{k!}$? Nếu viết một đa thức bất kỳ quanh tâm $a$ dưới dạng $P(x) = \sum_{j=0}^n c_j (x-a)^j$, khi lấy đạo hàm cấp $k$ rồi thay $x = a$:
- Mọi số hạng $j < k$ đều đã bị đạo hàm triệt tiêu thành $0$.
- Mọi số hạng $j > k$ đều vẫn còn thừa $(x-a)^{j-k}$, nên bằng $0$ tại $x = a$.
- Duy nhất số hạng $j = k$ còn lại là $c_k \cdot k!$.

Ép $P^{(k)}(a) = f^{(k)}(a)$ cho ngay $c_k = \dfrac{f^{(k)}(a)}{k!}$. Nói cách khác, $T_n(x)$ là **đa thức bậc $\le n$ duy nhất** khớp với $f$ đến đạo hàm cấp $n$ tại $a$.

| Bậc đa thức | Khớp tại $a$ | Hình ảnh hình học | Độ chính xác khi $x \to a$ |
|---|---|---|---|
| $T_0(x)$ | Giá trị $f(a)$ | Đường nằm ngang | Sai số cỡ $\lvert x-a\rvert$ |
| $T_1(x)$ | Giá trị và độ dốc $f'(a)$ | Đường tiếp tuyến | Sai số cỡ $\lvert x-a\rvert^2$ |
| $T_2(x)$ | Thêm độ cong $f''(a)$ | Parabol ôm sát đường cong | Sai số cỡ $\lvert x-a\rvert^3$ |
| $T_n(x)$ | Đạo hàm đến cấp $n$ | Đa thức bậc $n$ mật tiếp | Sai số cỡ $\lvert x-a\rvert^{n+1}$ |

Bây giờ ta trả lời câu hỏi định lượng: **Phần dư $R_n(x) = f(x) - T_n(x)$ bằng bao nhiêu?**

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức Taylor với phần dư Lagrange).** Nếu $f$ có đạo hàm đến cấp $n+1$ trên một khoảng chứa $a$ và $x$, thì tồn tại một điểm $c$ nằm giữa $a$ và $x$ sao cho

$$f(x) = T_n(x) + \frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cố định $x \ne a$ và xét hai hàm theo biến $t$ nằm giữa $a$ và $x$:

$$\varphi(t) = f(x) - \sum_{k=0}^n \frac{f^{(k)}(t)}{k!}(x-t)^k, \qquad \psi(t) = (x-t)^{n+1}.$$

Ta có $\varphi(x) = 0$, $\varphi(a) = R_n(x)$, $\psi(x) = 0$, $\psi(a) = (x-a)^{n+1}$. Khi lấy đạo hàm $\varphi(t)$ theo $t$ (dùng quy tắc tích trên từng số hạng), các số hạng triệt tiêu nhau từng cặp thành tổng lồng (telescoping), chỉ còn lại số hạng cuối cùng:

$$\varphi'(t) = -\frac{f^{(n+1)}(t)}{n!}(x-t)^n, \qquad \text{trong khi} \qquad \psi'(t) = -(n+1)(x-t)^n.$$

Áp dụng định lý giá trị trung bình Cauchy (bài 02_05) cho $\varphi$ và $\psi$ trên đoạn giữa $a$ và $x$, tồn tại $c$ nằm giữa $a$ và $x$ sao cho

$$\frac{\varphi(a) - \varphi(x)}{\psi(a) - \psi(x)} = \frac{\varphi'(c)}{\psi'(c)} = \frac{f^{(n+1)}(c)}{(n+1)!},$$

suy ra $R_n(x) = \varphi(a) = \dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$.
</div>

**Điểm cần lưu ý:**
- Với $n = 0$, Định lý 1 chính là **định lý giá trị trung bình Lagrange**: $f(x) - f(a) = f'(c)(x-a)$. Như vậy, công thức Taylor tổng quát hóa định lý Lagrange lên bậc cao.
- Trong thực hành, ta thường không biết chính xác $c$, nhưng chỉ cần chặn được đạo hàm cấp $n+1$: nếu $\lvert f^{(n+1)}(t)\rvert \le M$ với mọi $t$ giữa $a$ và $x$ thì

$$\lvert R_n(x)\rvert \le \frac{M}{(n+1)!}\lvert x-a\rvert^{n+1}.$$

## 4. Phần dư dạng Peano và ứng dụng tính giới hạn

Khi chỉ quan tâm hành vi *tiệm cận* khi $x$ tiến rất gần $a$ (như khi tính giới hạn dạng vô định $\frac{0}{0}$), ta không cần giá trị $c$ cụ thể mà chỉ cần biết phần dư tắt nhanh hơn $(x-a)^n$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Phần dư dạng Peano).** Nếu $f$ có đạo hàm đến cấp $n$ tại $a$ (hoặc liên tục đến cấp $n$ gần $a$), thì

$$f(x) = T_n(x) + o\big((x-a)^n\big) \quad \text{khi } x \to a,$$

nghĩa là $\displaystyle\lim_{x\to a}\frac{R_n(x)}{(x-a)^n} = 0$.
</div>

Khi $f$ có đạo hàm cấp $n+1$ bị chặn quanh $a$, điều này suy ra ngay từ Định lý 1 vì $\dfrac{\lvert R_n(x)\rvert}{\lvert x-a\rvert^n} \le \dfrac{M}{(n+1)!}\lvert x-a\rvert \to 0$. Dạng Peano giúp tính giới hạn nhanh chóng, thay thế cho nhiều bước dùng quy tắc L'Hôpital liên tiếp:

$$\lim_{x\to 0}\frac{\sin x - x}{x^3} = \lim_{x\to 0}\frac{\left(x - \tfrac{x^3}{6} + o(x^3)\right) - x}{x^3} = \lim_{x\to 0}\left(-\frac{1}{6} + \frac{o(x^3)}{x^3}\right) = -\frac{1}{6}.$$

## 5. Thí nghiệm số và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét hai bài toán: (a) tính $\sin(0.5) \approx 0.4794255386$ và (b) tính $\sin(2.0) \approx 0.9092974268$ bằng đa thức Maclaurin $T_n(x)$ với $n = 1, 3, 5, 7$:

| Bậc $n$ | $T_n(0.5)$ | Sai số thực tại $0.5$ | Chặn Lagrange tại $0.5$ | $T_n(2.0)$ | Sai số thực tại $2.0$ |
|---|---|---|---|---|---|
| $1$ | $0.50000000$ | $2.06\times 10^{-2}$ | $2.08\times 10^{-2}$ | $2.00000000$ | $1.09$ |
| $3$ | $0.47916667$ | $2.59\times 10^{-4}$ | $2.60\times 10^{-4}$ | $0.66666667$ | $2.43\times 10^{-1}$ |
| $5$ | $0.47942708$ | $1.54\times 10^{-6}$ | $1.55\times 10^{-6}$ | $0.93333333$ | $2.40\times 10^{-2}$ |
| $7$ | $0.47942553$ | $4.7\times 10^{-9}$ | $4.8\times 10^{-9}$ | $0.90793651$ | $1.36\times 10^{-3}$ |

*(Chặn Lagrange ở đây tận dụng $T_n = T_{n+1}$ với $n$ lẻ của hàm lẻ $\sin x$, nên dùng bậc $n+2$.)*

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Tại $x = 0.5$, mỗi lần tăng bậc thêm $2$, sai số giảm khoảng bao nhiêu lần? Tại sao?
2. So sánh tốc độ giảm sai số giữa $x = 0.5$ và $x = 2.0$. Điều gì quyết định tốc độ hội tụ này?
3. Vì sao sai số thực tế và chặn Lagrange tại $x = 0.5$ lại gần nhau đến vậy?
4. Muốn tính $\sin(100)$ chính xác đến $10^{-6}$, ta có nên dùng trực tiếp $T_n(100)$ quanh $a = 0$ không? Nếu không, nên làm gì?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Sai số giảm khoảng $100$ đến $300$ lần mỗi bước: tỷ số hai chặn liên tiếp là $\dfrac{0.5^2}{(n+2)(n+3)}$, vừa có $0.25$ vừa có tích hai số nguyên tăng dần ở mẫu.
2. Tại $x = 2.0$, $x^n$ tăng theo cấp số nhân trước khi $(n+1)!$ thắng thế, nên ở $n = 7$ sai số vẫn còn $1.36\times 10^{-3}$ (gấp gần $300{,}000$ lần so với tại $x = 0.5$).
3. Vì tại $x = 0.5$, $\cos c$ gần với $\cos 0 = 1$ (sai khác dưới $13\%$), nên chặn $\lvert \sin^{(n+2)}(c)\rvert \le 1$ rất sát với giá trị thực.
4. Không nên dùng trực tiếp $T_n(100)$ vì $100^n / n!$ ban đầu tăng rất lớn trước khi giảm (gây tràn số và triệt tiêu thảm họa ở bài 08_06). Thay vào đó, ta dùng tính tuần hoàn đưa $100$ về khoảng nhỏ $[-\pi/4, \pi/4]$ trước rồi mới dùng đa thức Taylor.

</details>
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính $e$).** Với $f(x) = e^x$ tại $a = 0$, $x = 1$, $n = 7$: $T_7(1) = 1 + 1 + \tfrac{1}{2} + \cdots + \tfrac{1}{5040} = 2.718254$. Vì $e^c \le e < 3$ với $c \in (0, 1)$, sai số không quá $\tfrac{3}{8!} = 7.4 \times 10^{-5}$. Thực tế $e - T_7(1) = 2.8 \times 10^{-5}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính $\sin 0.5$).** Dùng $T_5 = T_6$ và $\lvert \sin^{(7)}(c)\rvert \le 1$: $\sin 0.5 \approx 0.5 - \tfrac{0.125}{6} + \tfrac{0.03125}{120} = 0.4794271$, với sai số không quá $\tfrac{0.5^7}{7!} = 1.55 \times 10^{-6}$. Giá trị thật $0.4794255$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính $\sqrt{1.1}$).** Với $f(x) = \sqrt{1+x}$: $f'(0) = \tfrac{1}{2}$, $f''(0) = -\tfrac{1}{4}$, nên $T_2(x) = 1 + \tfrac{x}{2} - \tfrac{x^2}{8}$ và $\sqrt{1.1} \approx 1.04875$. Ta có $f'''(c) = \tfrac{3}{8}(1+c)^{-5/2} \le \tfrac{3}{8}$ với $c > 0$, nên $\lvert R_2(0.1)\rvert \le \tfrac{3/8}{6}(0.1)^3 = 6.25 \times 10^{-5}$. Giá trị thật $1.0488088$, sai số $5.9 \times 10^{-5}$.
</div>

{% include interactive-frame.html path="interactives/chapter08/taylor-polynomial.html" title="Đa thức Taylor và phần dư" description="Chọn hàm, tâm a và bậc n; đoạn đỏ là phần dư tại x." height="720px" %}

## 6. Ứng dụng

Từ cơ học cổ điển đến tối ưu hóa hiện đại trong học máy, xấp xỉ Taylor bậc một và bậc hai đóng vai trò liên kết biến các phương trình phi tuyến phức tạp thành bài toán đại số giải được ngay.

### Nhóm A – Vật lý: Tuyến tính hóa con lắc nhỏ

Phương trình chuyển động của con lắc đơn chiều dài $L$ là $\theta'' = -\tfrac{g}{L}\sin\theta$, một phương trình vi phân phi tuyến không giải được bằng hàm sơ cấp. Với dao động góc nhỏ quanh vị trí cân bằng $\theta = 0$, khai triển Taylor bậc $1$ cho $\sin\theta \approx \theta$, đưa phương trình về dao động điều hòa tuyến tính $\theta'' = -\tfrac{g}{L}\theta$ có chu kỳ $2\pi\sqrt{L/g}$.

Định lý 1 cho phép kiểm soát ngay độ tin cậy của mô hình: sai số tuyệt đối $\lvert \sin\theta - \theta\rvert \le \tfrac{\lvert\theta\rvert^3}{6}$. Với $\theta = 0.2\text{ rad}$ (khoảng $11.5^\circ$), sai số tương đối dưới $0.7\%$.

### Nhóm B – Học máy: Xấp xỉ bậc hai và phương pháp Newton

Khi huấn luyện mô hình với hàm mất mát $L(w)$ quanh trọng số hiện tại $w$, ta xấp xỉ:

$$L(w+h) \approx L(w) + L'(w)h + \frac{1}{2}L''(w)h^2.$$

- **Gradient Descent** chỉ dùng xấp xỉ bậc $1$ ($L(w) + L'(w)h$), không biết độ cong nên phải dò tốc độ học $\eta$.
- **Phương pháp Newton** (bài 03_05) cực tiểu hóa ngay đa thức bậc $2$ theo $h$ bằng cách giải $L'(w) + L''(w)h = 0$, cho bước nhảy tối ưu $h = -\dfrac{L'(w)}{L''(w)}$. Độ cong $L''(w)$ tự động điều chỉnh kích thước bước đi.

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Viết $T_3$ của $\ln(1+x)$ tại $0$.
2. Viết $T_4$ của $\cos x$ tại $0$, và $T_2$ của $\tfrac{1}{x}$ tại $a = 1$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $x - \tfrac{x^2}{2} + \tfrac{x^3}{3}$.
2. $1 - \tfrac{x^2}{2} + \tfrac{x^4}{24}$; $1 - (x-1) + (x-1)^2$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Cần bậc $n$ nhỏ nhất bằng bao nhiêu để $T_n(0.1)$ xấp xỉ $e^{0.1}$ với sai số dưới $10^{-6}$?
4. Tính $\displaystyle\lim_{x\to 0}\frac{e^x-1-x}{x^2}$ và $\displaystyle\lim_{x\to 0}\frac{1-\cos x}{x^2}$ bằng khai triển Taylor.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Sai số $\le \tfrac{e^{0.1}(0.1)^{n+1}}{(n+1)!}$. Với $n = 3$: $4.6 \times 10^{-6}$, chưa đủ; với $n = 4$: $9.2 \times 10^{-8}$. Vậy $n = 4$.
4. $\tfrac{1}{2}$ và $\tfrac{1}{2}$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $\cos x \ge 1 - \tfrac{x^2}{2}$ với mọi $x$.
6. Chứng minh $e$ là số vô tỷ. Gợi ý: giả sử $e = \tfrac{p}{q}$, nhân $e = T_q(1) + R_q(1)$ với $q!$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đặt $g(x) = \cos x - 1 + \tfrac{x^2}{2}$. Ta có $g(0) = 0$, $g'(x) = x - \sin x \ge 0$ khi $x \ge 0$; $g$ chẵn.
6. $q!\,e$ và $q!\,T_q(1)$ là số nguyên, nên $q!\,R_q(1) = q!\tfrac{e^c}{(q+1)!} = \tfrac{e^c}{q+1}$ là số nguyên. Nhưng $0 < \tfrac{e^c}{q+1} < \tfrac{3}{q+1} < 1$ khi $q \ge 2$ (và $e$ không là số nguyên). Mâu thuẫn.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi nào ta cần dùng phần dư **Lagrange**, và khi nào phần dư **Peano** là đủ (và tiện hơn)?
8. *(Tư duy phản biện)* Một bạn khẳng định: *"Với mọi hàm khả vi vô hạn lần $f$, đa thức Taylor $T_n(x)$ có bậc $n$ càng lớn thì xấp xỉ $f(x)$ càng chính xác tại mọi điểm $x$."* Khẳng định này đúng hay sai? Hãy nêu ít nhất một phản ví dụ.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Dùng **Lagrange** khi cần một cận sai số bằng số cụ thể tại một điểm $x \ne a$ (ví dụ chọn $n$ để sai số $< 10^{-6}$). Dùng **Peano** khi chỉ xét $x \to a$ (tính giới hạn hoặc khảo sát cực trị địa phương), vì Peano không cần tính đạo hàm cấp $n+1$ trên cả đoạn.
8. **Sai.** Thứ nhất, nếu $x$ nằm ngoài bán kính hội tụ (ví dụ $f(x) = \frac{1}{1+x^2}$ tại $a = 0$ với $x = 2$), $T_n(2)$ tăng vọt ra vô cùng khi $n \to \infty$ (bài 08_02). Thứ hai, ngay cả khi $T_n(x)$ hội tụ, nó có thể hội tụ về giá trị khác $f(x)$, như hàm $f(x) = e^{-1/x^2}$ ($f(0)=0$) có mọi đạo hàm tại $0$ bằng $0$ nên $T_n(x) \equiv 0$ với mọi $n$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Đa thức Taylor tối ưu hóa độ khớp tại **một điểm** $a$, nên sai số rất nhỏ gần $a$ nhưng tăng lớn ở hai đầu đoạn $[a-h, a+h]$. Hãy tìm hiểu về **đa thức xấp xỉ đều (minimax)** và **đa thức Chebyshev**: bằng cách phân bố các nút nội suy dày hơn ở gần hai đầu mút, làm thế nào chúng giảm được sai số cực đại trên cả đoạn so với đa thức Taylor cùng bậc?
{: start="9"}

**Bổ sung (phong cách Demidovich).**

10. Khai triển đa thức $f(x) = x^3 - 2x^2 + 3x + 5$ theo lũy thừa của $(x - 2)$.
11. Viết đa thức Taylor bậc $n$ của $f(x) = \dfrac{1}{x}$ tại $a = 1$ và viết biểu thức phần dư Lagrange $R_n(x)$.
12. Dùng công thức Taylor tại $0$ của $(1 + x)^{1/3}$ để tính gần đúng $\sqrt[3]{1.03}$ với sai số nhỏ hơn $10^{-5}$.
13. Dùng phần dư Peano tính giới hạn $\displaystyle\lim_{x\to 0}\frac{\tan x - \sin x}{x^3}$.
14. Tính $\displaystyle\lim_{x\to 0}\frac{\ln(1+x) - x + \frac{x^2}{2}}{x^3}$ và $\displaystyle\lim_{x\to 0}\frac{e^x \sin x - x(1+x)}{x^3}$.
15. Chứng minh $x - \dfrac{x^3}{6} < \sin x < x$ với mọi $x > 0$ bằng công thức Taylor với phần dư Lagrange.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. $f(2) = 11$, $f'(2) = 7$, $f''(2) = 8$, $f'''(2) = 6$, nên $f(x) = 11 + 7(x-2) + 4(x-2)^2 + (x-2)^3$.
11. $f^{(k)}(1) = (-1)^k k!$, nên $T_n(x) = \sum_{k=0}^n (-1)^k (x-1)^k$ và $R_n(x) = \dfrac{(-1)^{n+1}}{c^{n+2}}(x-1)^{n+1}$ với $c$ nằm giữa $1$ và $x$.
12. $T_2(x) = 1 + \frac{1}{3}x - \frac{1}{9}x^2$. Tại $x = 0.03$: $T_2(0.03) = 1.0099$. Phần dư $\lvert R_2(0.03)\rvert = \frac{5}{81(1+c)^{8/3}}(0.03)^3 < 2 \times 10^{-6} < 10^{-5}$.
13. $\tan x = x + \frac{x^3}{3} + o(x^3)$, $\sin x = x - \frac{x^3}{6} + o(x^3) \implies \frac{\tan x - \sin x}{x^3} = \frac{1}{2} + o(1) \to \frac{1}{2}$.
14. Giới hạn thứ nhất: $\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} + o(x^3) \implies \frac{1}{3}$. Giới hạn thứ hai: $e^x\sin x = (1 + x + \frac{x^2}{2} + o(x^2))(x - \frac{x^3}{6} + o(x^3)) = x + x^2 + \frac{x^3}{3} + o(x^3) \implies \frac{1}{3}$.
15. Với $x \in (0, \pi)$: $\sin x = x - \frac{\sin c_1}{2}x^2 < x$ và $\sin x = x - \frac{x^3}{6} + \frac{\sin c_2}{24}x^4 > x - \frac{x^3}{6}$ (vì $c_1, c_2 \in (0, \pi)$ nên $\sin c_i > 0$). Với $x \ge \pi$, hiển nhiên $\sin x \le 1 < x$ và $x - \frac{x^3}{6} < -2 < \sin x$.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bản chất đa thức Taylor:** $T_n(x) = \sum_{k=0}^n \tfrac{f^{(k)}(a)}{k!}(x-a)^k$ là đa thức bậc $\le n$ duy nhất khớp $f$ đến đạo hàm cấp $n$ tại tâm $a$.
- **Phần dư Lagrange:** $R_n(x) = \tfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$, cho cận sai số định lượng $\lvert R_n(x)\rvert \le \tfrac{M\lvert x-a\rvert^{n+1}}{(n+1)!}$ để chọn bậc $n$ đạt độ chính xác mong muốn.
- **Phần dư Peano:** $R_n(x) = o\big((x-a)^n\big)$ khi $x \to a$, công cụ sắc bén để khử dạng vô định và tính giới hạn.
- **Ứng dụng:** Tuyến tính hóa con lắc nhỏ ($\sin\theta \approx \theta$), và xấp xỉ bậc hai tạo nên phương pháp tối ưu Newton.
</div>
