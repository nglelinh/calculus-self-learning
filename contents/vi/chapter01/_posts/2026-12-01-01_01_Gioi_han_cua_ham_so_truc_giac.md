---
layout: post
title: "Giới hạn của hàm số: trực giác"
chapter: '01'
order: 1
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Ước lượng giới hạn bằng bảng số và đồ thị; giới hạn mô tả giá trị hàm gần a, không phải giá trị tại a."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích được *vì sao* cần khái niệm giới hạn khi phân tích tốc độ biến thiên tức thời và các điểm bất định $0/0$;
- ước lượng $\lim_{x\to a}f(x)$ bằng bảng giá trị lấy từ cả hai phía của $a$ và bằng đồ thị;
- giải thích vì sao giới hạn tại $a$ không phụ thuộc giá trị $f(a)$, thậm chí khi $f(a)$ không xác định;
- nhận ra ba tình huống giới hạn không tồn tại: hai phía khác nhau, tiến ra vô cực, dao động;
- nhận biết khi nào bảng số trên máy tính đánh lừa người học do dao động nhanh hoặc lỗi triệt tiêu dấu phẩy động.

</div>

## 1. Bài toán mở đầu: Tại sao cần khái niệm giới hạn?

Hãy bắt đầu bằng một tình huống vật lý quen thuộc. Một viên bi rơi tự do đi được quãng đường $s(t) = 4{,}9t^2$ mét sau $t$ giây. Ta muốn biết **vận tốc tức thời** của viên bi tại đúng thời điểm $t = 2\text{ s}$.

Nếu tính theo công thức vận tốc trung bình từ $t = 2$ đến $t = 2 + h$, ta thu được:

$$
v_{\text{tb}}(h) = \frac{s(2+h)-s(2)}{h}=\frac{4{,}9(4+4h+h^2)-19{,}6}{h}=19{,}6+4{,}9h \quad (h \ne 0).
$$

**Câu hỏi:** Tại sao ta không thể thay thẳng $h = 0$ để lấy vận tốc tức thời, nhưng vẫn biết chắc chắn vận tốc lúc $t = 2$ phải là $19{,}6\text{ m/s}$?

Nếu đặt $h = 0$ ngay từ đầu, biểu thức $\dfrac{s(2)-s(2)}{0} = \dfrac{0}{0}$ hoàn toàn vô nghĩa. Nhưng hãy quan sát bảng giá trị khi cho $h$ tiến sát $0$ từ cả hai phía (trước và sau $t = 2$):

| $h$ (s) | $-0{,}1$ | $-0{,}01$ | $-0{,}001$ | $0{,}001$ | $0{,}01$ | $0{,}1$ |
|---|---|---|---|---|---|---|
| $v_{\text{tb}}(h)$ (m/s) | $19{,}11$ | $19{,}551$ | $19{,}5951$ | $19{,}6049$ | $19{,}649$ | $20{,}09$ |

Khi $\lvert h\rvert$ càng nhỏ, vận tốc trung bình càng ép sát vào $19{,}6$. Ta nói vận tốc *tức thời* tại $t=2$ là $19{,}6\text{ m/s}$, và viết $\lim_{h\to0}(19{,}6+4{,}9h)=19{,}6$.

Trong khoa học và kỹ thuật, ta liên tục gặp những câu hỏi mà phép thay số trực tiếp thất bại vì ba lý do:
- **Tốc độ biến thiên tức thời:** mọi đại lượng tức thời (vận tốc, gia tốc, cường độ dòng điện, độ dốc tiếp tuyến) đều sinh ra dạng $\frac{0}{0}$ nếu cố thay khoảng thời gian bằng $0$ (Chương 2).
- **Điểm "lỗ thủng" hoặc điểm biên:** công thức vật lý hay hàm kinh tế không xác định tại một điểm cô lập, nhưng hành vi ngay sát điểm đó vẫn hoàn toàn ổn định.
- **Quá trình vô hạn:** tính diện tích hình cong bằng cách chia vô hạn dải hẹp (Chương 4) hay cộng vô hạn số hạng (Chương 7) đều đòi hỏi ngôn ngữ "tiến tới" thay vì "bằng đúng".

Đó chính là lý do ra đời của **giới hạn hàm số**.

## 2. Trực giác hình học: "Lỗ thủng" trên đồ thị và cách nhìn lân cận

![Giới hạn tại lỗ thủng trên đồ thị]({{ site.baseurl }}/img/chapter01/01_01_limit_hole.svg)
*Hàm $f(x) = \frac{x^2-1}{x-1}$ không xác định tại $x = 1$ (lỗ thủng tại $(1, 2)$), nhưng tiến về giới hạn $L = 2$ từ cả hai phía.*

Trước khi viết ký hiệu toán học, hãy hình dung đồ thị của hàm số $y = f(x)$ như một con đường trên mặt phẳng tọa độ.

Giả sử bạn đang đi bộ dọc theo đồ thị từ cả bên trái ($x < a$) lẫn bên phải ($x > a$) hướng về hoành độ $x = a$. Giới hạn $\lim_{x\to a} f(x) = L$ trả lời đúng một câu hỏi: **"Khi bước gần sát $x = a$, độ cao $y$ của bạn đang nhắm tới mức nào?"**

Điều thú vị nhất của trực giác này là: **câu trả lời không phụ thuộc vào việc tại đúng $x = a$ mặt đường có bị khoét một lỗ thủng, hay bị nhấc bổng lên một độ cao khác hay không.** Chỉ cần những điểm ngay sát hai bên $a$ đều hội tụ về cùng một độ cao $L$, thì giới hạn vẫn là $L$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn, dạng trực giác).** Cho $f$ xác định ở gần $a$ (có thể trừ chính điểm $a$). Ta viết

$$\lim_{x\to a}f(x)=L$$

nếu $f(x)$ gần $L$ tuỳ ý khi $x$ đủ gần $a$ và $x\ne a$.
</div>

Hai nguyên tắc cần khắc sâu ngay từ đầu:
- **Loại trừ $x = a$:** chỉ xét $x \ne a$, nên giá trị $f(a)$ (dù tồn tại hay không, dù bằng $2$ hay bằng $100$) hoàn toàn không ảnh hưởng đến giới hạn.
- **Hai phía đồng thuận:** $x$ tiến tới $a$ từ cả bên trái ($x < a$) và bên phải ($x > a$) phải cùng hướng về một giá trị $L$ duy nhất.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Ước lượng $\lim_{x\to1}\dfrac{x^2-1}{x-1}$.

Hàm không xác định tại $x=1$ (nếu thay $x=1$ được $\frac{0}{0}$). Bảng số ở hai phía của $1$:

| $x$ | $0{,}9$ | $0{,}99$ | $0{,}999$ | $1{,}001$ | $1{,}01$ | $1{,}1$ |
|---|---|---|---|---|---|---|
| $f(x)$ | $1{,}9$ | $1{,}99$ | $1{,}999$ | $2{,}001$ | $2{,}01$ | $2{,}1$ |

Giới hạn bằng $2$. Lý do hình học: với mọi $x \ne 1$, $\dfrac{x^2-1}{x-1}=\dfrac{(x-1)(x+1)}{x-1}=x+1$. Đồ thị là đường thẳng $y=x+1$ bị khoét một lỗ tròn tại $(1,2)$ — hai phía đường thẳng đều chĩa thẳng vào lỗ $(1, 2)$.
</div>

### Video ngắn: Giới hạn hàm số: trực giác lỗ thủng và vận tốc tức thời

{% include reel.html src="calc-0101-limit-intuition.mp4" caption="Thoát bẫy 0/0 khi tính vận tốc tức thời, lỗ thủng trên đồ thị, ba kiểu không tồn tại giới hạn và bẫy radian/dấu phẩy động." %}

{% include reel.html src="calc-0101-limit-table-traps.mp4" caption="Chuyên sâu: Bẫy bảng số, làm tròn dấu phẩy động, lỗ thủng khả khử và tiệm cận đứng (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Bản chất toán học: Tại sao được phép "rút gọn rồi thay số"?

Ở Ví dụ 1, ta đã rút gọn thừa số $(x-1)$ ở tử và mẫu rồi thay $x = 1$ vào $x + 1$. Tại sao thao tác đó lại hợp lệ về mặt toán học khi hàm ban đầu thậm chí không xác định tại $x = 1$?

Câu trả lời nằm ở định lý sau:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Giới hạn chỉ phụ thuộc giá trị ở gần $a$).** Nếu $f(x)=g(x)$ với mọi $x\ne a$ trong một khoảng chứa $a$, và $\lim_{x\to a}g(x)=L$, thì $\lim_{x\to a}f(x)=L$.
</div>

**Giải thích bản chất:** Định nghĩa giới hạn chỉ quan tâm tới các điểm $x \ne a$ nằm trong một lân cận quanh $a$. Trên tập $x \ne a$, hai hàm $f(x) = \dfrac{x^2-1}{x-1}$ và $g(x) = x + 1$ cho *cùng một giá trị tại mọi điểm*. Vì vậy, nếu $g(x)$ tiến tới $2$ khi $x \to 1$, thì $f(x)$ bắt buộc cũng phải tiến tới $2$. Bài 01_02 sẽ chứng minh chặt chẽ điều này bằng ngôn ngữ $\varepsilon$–$\delta$.

### Ba kịch bản khiến giới hạn không tồn tại

Không phải lúc nào việc đi bộ từ hai phía về $x = a$ cũng hội tụ về một độ cao hữu hạn. Có đúng ba tình huống phổ biến làm $\lim_{x\to a} f(x)$ không tồn tại:

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Ba hàm sau không có giới hạn tại $0$:

1. **Hai phía tiến về hai mức khác nhau (bước nhảy):** $f(x)=\dfrac{\lvert x\rvert}{x}$ bằng $1$ khi $x>0$, bằng $-1$ khi $x<0$. Hai phía tiến tới hai số khác nhau nên không có giới hạn chung.
2. **Tăng hoặc giảm không bị chặn:** $f(x)=\dfrac{1}{x^2}$ lớn vô hạn khi $x\to0$ ($x=0{,}01$ cho $10\,000$). Ta viết $\lim_{x\to0}\tfrac{1}{x^2}=+\infty$, nhưng đó là cách ký hiệu "tăng vượt mọi ngưỡng", không phải một giới hạn hữu hạn.
3. **Dao động vô hạn không chịu dừng:** $f(x)=\sin\dfrac{\pi}{x}$. Tại $x=\tfrac{1}{n}$ hàm bằng $\sin(n\pi)=0$; tại $x=\tfrac{2}{4n+1}$ hàm bằng $\sin\left(\tfrac{(4n+1)\pi}{2}\right)=1$. Cả hai dãy điểm đều tiến tới $0$, nhưng giá trị hàm cứ nhảy qua lại giữa $0$ và $1$ mãi mãi.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý: bảng số có thể đánh lừa.** Với $f(x)=\sin\tfrac{\pi}{x}$, nếu chỉ thử $x=0{,}1;\ 0{,}01;\ 0{,}001$ thì mọi giá trị đều bằng $0$, và ta rất dễ đoán sai rằng giới hạn bằng $0$. Bảng số chỉ là công cụ gợi ý trực giác; kết luận chắc chắn phải dựa vào biến đổi đại số hoặc định nghĩa.
</div>

## 4. Thí nghiệm số và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét hàm $f(x) = \dfrac{\sin x}{x}$ ($x$ tính bằng radian) quanh $x = 0$. Ta lập bảng giá trị khi $x \to 0^+$:

| $x$ | $0{,}5$ | $0{,}1$ | $0{,}01$ | $0{,}001$ |
|---|---|---|---|---|
| $\dfrac{\sin x}{x}$ | $0{,}958851$ | $0{,}998334$ | $0{,}999983$ | $0{,}9999998$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Vì sao không cần lập thêm bảng cho phía $x < 0$?
2. Quan sát tốc độ tiến tới $1$: khi $x$ giảm $10$ lần (từ $0{,}1 \to 0{,}01 \to 0{,}001$), sai lệch $1 - \dfrac{\sin x}{x}$ giảm khoảng bao nhiêu lần?
3. Nếu quên chuyển máy tính sang chế độ **radian** mà để chế độ **độ (degree)**, giá trị tại $x = 0{,}001$ sẽ ra xấp xỉ bao nhiêu?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì $\sin(-x) = -\sin x$ nên $\dfrac{\sin(-x)}{-x} = \dfrac{\sin x}{x}$: đây là hàm chẵn, hai phía đối xứng cho giá trị giống hệt nhau.
2. Sai lệch lần lượt là $1{,}666\cdot 10^{-3} \to 1{,}667\cdot 10^{-5} \to 1{,}667\cdot 10^{-7}$: khi $x$ giảm $10$ lần, sai lệch giảm khoảng $100$ lần (tức tỷ lệ với $x^2$, sau này sẽ thấy $1 - \frac{\sin x}{x} \approx \frac{x^2}{6}$).
3. Ở chế độ độ, $\sin(x^\circ) = \sin\left(\frac{\pi x}{180}\right)$, nên tỷ số sẽ tiến tới $\frac{\pi}{180} \approx 0{,}017453$ chứ không phải $1$. Trong giải tích, các hàm lượng giác luôn dùng đơn vị radian.

</details>
</div>

Bảng số không phải chứng minh; bài 01_04 sẽ chứng minh chặt chẽ $\lim_{x\to0}\dfrac{\sin x}{x} = 1$ bằng định lý kẹp. Hãy dùng công cụ tương tác dưới đây để tự kiểm chứng trực giác với nhiều dạng hàm khác nhau:

{% include interactive-frame.html path="interactives/chapter01/limit-table.html" title="Bảng giá trị tiến tới a" description="Chọn hàm, xem giá trị f(x) khi x tiến tới a từ hai phía." height="640px" %}

## 5. Ứng dụng

### Nhóm A – Vật lý: Vận tốc tức thời và tốc độ biến thiên
Mọi bài toán đo tốc độ tức thời đều quy về giới hạn của tỷ số sai phân $\dfrac{s(t+h)-s(t)}{h}$ khi $h \to 0$. Như ở mục mở đầu, với $s(t) = 4{,}9t^2$, phép rút gọn $h \ne 0$ cho vận tốc tức thời tại $t = 2$ đúng bằng $19{,}6\text{ m/s}$ — mở đường trực tiếp cho khái niệm đạo hàm ở Chương 2.

### Nhóm B – Tính toán khoa học: Lỗi triệt tiêu dấu phẩy động
Ta biết (bài 01_04) $\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\tfrac{1}{2}$. Nhưng với số thực dấu phẩy động 64 bit trên máy tính, nếu thay trực tiếp $x = 10^{-8}$ vào công thức gốc, máy sẽ trả về $0$ thay vì $0{,}5$! Lý do là $\cos(10^{-8}) \approx 1 - 5\cdot 10^{-17}$ vượt quá độ chính xác khoảng $10^{-16}$ của 64 bit, nên máy làm tròn $\cos(10^{-8})$ thành đúng $1$, khiến tử số $1 - \cos x = 0$.

Cách khắc phục tự nhiên là biến đổi đại số trước khi tính: dùng $1-\cos x=2\sin^2\tfrac{x}{2}$ thì máy tính cho kết quả chính xác $0{,}5$. Bảng số trên máy tính chỉ đáng tin khi công thức tránh được việc trừ hai số gần bằng nhau.

## 6. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá & Mở rộng.

**Tầng 1 – Tính toán (Computational).**

1. Lập bảng với $x=\pm0{,}1;\ \pm0{,}01;\ \pm0{,}001$ để ước lượng $\lim_{x\to0}\dfrac{\sqrt{x+9}-3}{x}$.
2. Tính $\lim_{x\to3}\dfrac{x^2-9}{x-3}$ bằng cách rút gọn.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Với $x=0{,}001$ được $0{,}166662$. Giới hạn là $\tfrac{1}{6}\approx0{,}1667$. Nhân liên hợp: $\dfrac{\sqrt{x+9}-3}{x}=\dfrac{1}{\sqrt{x+9}+3}\to\dfrac{1}{6}$.
2. $x+3\to6$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Ước lượng $\lim_{x\to0}\dfrac{2^x-1}{x}$ bằng bảng số, và so sánh với $\ln 2$.
4. Cho $f(x)=x^2$ khi $x\ne2$ và $f(2)=10$. Tính $\lim_{x\to2}f(x)$ và $f(2)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $x=0{,}001$ cho $0{,}69339$; giới hạn là $\ln 2\approx0{,}69315$.
4. Giới hạn bằng $4$, còn $f(2)=10$. Giới hạn không quan tâm giá trị tại điểm.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng tỏ $\lim_{x\to0}\cos\dfrac{1}{x}$ không tồn tại bằng cách chọn hai dãy $x_n\to0$ cho hai giá trị khác nhau.
6. Bảng số với $x=10^{-1},\dots,10^{-6}$ cho $\dfrac{1-\cos x}{x^2}$ gần $0{,}5$. Vì sao với $x=10^{-9}$ máy tính lại cho $0$? Đề xuất cách tính ổn định.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $x_n=\tfrac{1}{2n\pi}$ cho $\cos=1$; $x_n=\tfrac{1}{(2n+1)\pi}$ cho $\cos=-1$.
6. $\cos(10^{-9})=1-5\cdot10^{-19}$, nhỏ hơn độ chính xác khoảng $10^{-16}$ của số 64 bit, nên bị làm tròn thành $1$. Dùng $\dfrac{2\sin^2(x/2)}{x^2}$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy phản biện)* Một bạn học sinh bấm máy tính hàm $f(x) = \sin(1000\pi x)$ tại các điểm $x = 0{,}1;\ 0{,}01;\ 0{,}001$ đều thấy kết quả bằng $0$, rồi kết luận $\lim_{x\to 0} \sin(1000\pi x) = 0$. Kết luận này đúng hay sai? Cách lập luận của bạn ấy có chỗ nào nguy hiểm?
8. *(So sánh hai khái niệm)* So sánh sự khác nhau giữa "$\lim_{x\to a} f(x)$ không tồn tại vì hai phía khác nhau" và "$\lim_{x\to a} f(x) = +\infty$". Có thể nói $+\infty$ là một số thực mà $f(x)$ tiến tới không?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Kết luận $\lim_{x\to 0}\sin(1000\pi x) = 0$ tình cờ **đúng** (vì $\lvert\sin(1000\pi x)\rvert \le \lvert 1000\pi x\rvert \to 0$), nhưng **lập luận từ bảng số là sai**! Các điểm $0{,}1;\ 0{,}01;\ 0{,}001$ vô tình rơi đúng vào bội của $\pi$ nên không hề kiểm tra được giá trị giữa các đỉnh sóng (ví dụ tại $x = 0{,}0005$ hàm bằng $1$!). Với $\sin(\pi/x)$ thì chính cách thử này dẫn đến kết luận sai hoàn toàn.
8. Hai phía khác nhau (như $\lvert x\rvert/x$) thì giá trị hàm bị chặn nhưng nhảy bậc tại $a$; còn $\lim_{x\to a} f(x) = +\infty$ mô tả hàm tăng vượt mọi số thực dương cho trước. $+\infty$ **không** phải là một số thực; đây chỉ là ký hiệu tiện lợi cho kiểu không tồn tại giới hạn hữu hạn do tăng vô hạn.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Khám phá)* Cho hàm Dirichlet thu gọn $f(x) = x$ nếu $x$ là số hữu tỷ và $f(x) = 0$ nếu $x$ là số vô tỷ. Hãy dự đoán $\lim_{x\to 0} f(x)$ và $\lim_{x\to 1} f(x)$ dựa trên trực giác lân cận (nhớ rằng mọi khoảng mở bất kỳ đều chứa cả số hữu tỷ lẫn số vô tỷ).
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Tại $x = 0$: cả hai nhánh hữu tỷ ($x$) và vô tỷ ($0$) đều ép sát về $0$, nên $\lim_{x\to 0} f(x) = 0$. Tại $x = 1$: các điểm hữu tỷ gần $1$ cho giá trị gần $1$, trong khi các điểm vô tỷ gần $1$ luôn cho giá trị $0$, nên $\lim_{x\to 1} f(x)$ không tồn tại!
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tính $\lim_{x\to 2}\dfrac{x^3 - 8}{x^2 - 4}$.
8. Tính $\lim_{x\to 0}\dfrac{\sqrt[3]{1 + x} - 1}{x}$ bằng cách nhân lượng liên hợp bậc ba.
9. Xét $f(x) = \dfrac{\lvert x - 3\rvert}{x - 3}$. Tính các giới hạn một phía khi $x \to 3^+$ và $x \to 3^-$, từ đó kết luận về $\lim_{x\to 3} f(x)$.
10. Cho $f(x) = \sin\dfrac{\pi}{x}$. Tìm hai dãy $x_n \to 0$ và $y_n \to 0$ sao cho $f(x_n) \to 0$ còn $f(y_n) \to 1$, suy ra $\lim_{x\to 0}\sin\dfrac{\pi}{x}$ không tồn tại.
11. Với $n \in \mathbb{N}^*$, tính $\lim_{x\to 1}\dfrac{x^n - 1}{x - 1}$ bằng phép phân tích đa thức.
12. Trong tính toán số, tại sao $g(x) = \sqrt{x^2 + 1} - x$ dễ mất chữ số có nghĩa khi $x = 10^9$? Viết lại $g(x)$ ở dạng ổn định và ước lượng $g(10^9)$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Rút gọn $(x - 2)$: $\lim_{x\to 2}\dfrac{x^2 + 2x + 4}{x + 2} = \dfrac{12}{4} = 3$.
8. Dùng $a - b = \dfrac{a^3 - b^3}{a^2 + ab + b^2}$: $\dfrac{1}{\sqrt[3]{(1+x)^2} + \sqrt[3]{1+x} + 1} \to \dfrac{1}{3}$.
9. Khi $x \to 3^+$ thì $f(x) = 1 \to 1$; khi $x \to 3^-$ thì $f(x) = -1 \to -1$. Hai giới hạn một phía khác nhau nên $\lim_{x\to 3} f(x)$ không tồn tại.
10. Chọn $x_n = \dfrac{1}{n} \to 0$ cho $\sin(n\pi) = 0$; chọn $y_n = \dfrac{2}{4n + 1} \to 0$ cho $\sin\left(2n\pi + \tfrac{\pi}{2}\right) = 1$.
11. Phân tích $x^n - 1 = (x - 1)(x^{n-1} + x^{n-2} + \dots + 1)$, rút gọn $(x-1)$ và cho $x \to 1$ được $n$.
12. Khi $x = 10^9$, $\sqrt{x^2 + 1}$ gần như bằng $x$ trong dấu phẩy động 64 bit nên phép trừ triệt tiêu chữ số có nghĩa. Nhân liên hợp: $g(x) = \dfrac{1}{\sqrt{x^2 + 1} + x}$, cho $g(10^9) \approx 5\cdot 10^{-10}$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Ý nghĩa trực giác:** $\lim_{x\to a}f(x)=L$ nghĩa là $f(x)$ tiến sát $L$ khi $x$ tiến sát $a$ từ cả hai phía ($x\ne a$); giá trị $f(a)$ không ảnh hưởng đến giới hạn.
- **Cơ sở rút gọn:** Hai hàm bằng nhau tại mọi $x \ne a$ gần $a$ có cùng giới hạn tại $a$ (Định lý 1), cho phép rút gọn dạng $0/0$ rồi thay số.
- **Ba trường hợp không tồn tại:** hai phía tiến về hai số khác nhau, hàm tăng/giảm vô hạn ($\pm\infty$), hoặc dao động không ngừng ($\sin(\pi/x)$).
- **Cảnh giác thực hành:** Bảng số chỉ gợi ý xu hướng; nó có thể sai do bước lấy mẫu trùng chu kỳ dao động hoặc lỗi triệt tiêu dấu phẩy động khi trừ hai số gần nhau.
</div>
