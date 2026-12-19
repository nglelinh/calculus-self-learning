---
layout: post
title: "Số thực, bất đẳng thức, giá trị tuyệt đối"
chapter: '00'
order: 1
lang: vi
categories:
- chapter00
lesson_type: required
excerpt: "Giá trị tuyệt đối đo khoảng cách, bất đẳng thức tam giác, giải bất phương trình có trị tuyệt đối, cận trên đúng (sup) và cận dưới đúng (inf)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- diễn giải $\lvert x-a\rvert<r$ là "khoảng cách từ $x$ đến $a$ nhỏ hơn $r$" và chuyển đổi linh hoạt sang dạng khoảng $(a-r,\,a+r)$;
- giải phương trình, bất phương trình chứa trị tuyệt đối bằng trực giác khoảng cách hoặc phương pháp chia khoảng;
- phát biểu, chứng minh và vận dụng bất đẳng thức tam giác vào các ước lượng sai số trong giải tích;
- phân biệt giá trị lớn nhất ($\max$) với cận trên đúng ($\sup$), tìm $\sup$, $\inf$ của tập số và kiểm chứng bằng tiêu chuẩn $\varepsilon$.

</div>

## 1. Bài toán mở đầu: Tại sao cần ngôn ngữ khoảng cách và chặn trên sát nhất?

Hãy bắt đầu bằng một tình huống tại xưởng cơ khí chính xác. Một máy tiện sản xuất trục thép có đường kính danh nghĩa $20\text{ mm}$, dung sai cho phép là $\pm 0{,}05\text{ mm}$. Kỹ sư kiểm tra nhanh $5$ trục mẫu và ghi lại đường kính đo được:

| Mẫu trục | Trục 1 | Trục 2 | Trục 3 | Trục 4 | Trục 5 |
|---|---|---|---|---|---|
| Đường kính $d$ (mm) | $19{,}96$ | $20{,}04$ | $20{,}07$ | $19{,}95$ | $20{,}01$ |
| Độ lệch $\lvert d - 20\rvert$ (mm) | $0{,}04$ | $0{,}04$ | $0{,}07$ | $0{,}05$ | $0{,}01$ |

**Câu hỏi:**
1. Làm sao biểu diễn điều kiện "đạt chuẩn" của một trục bất kỳ chỉ bằng một bất đẳng thức gọn gàng, không cần tách thành hai điều kiện "không nhỏ hơn $19{,}95$" và "không lớn hơn $20{,}05$"?
2. Nếu ghép nối tiếp hai chi tiết mà mỗi chi tiết có sai số không vượt quá $0{,}05\text{ mm}$, sai số tổng cộng tối đa là bao nhiêu?
3. Giả sử ta cải tiến quy trình mài qua từng bước $n = 1, 2, 3, \dots$ sao cho đường kính đạt $d_n = 20 - \tfrac{0{,}1}{n}\text{ mm}$. Dãy đường kính này tiến sát đến $20\text{ mm}$ nhưng không bao giờ chạm đúng $20\text{ mm}$ — vậy con số $20$ đóng vai trò gì về mặt tập hợp khi tập các giá trị $\lbrace d_n\rbrace$ *không có phần tử lớn nhất*?

Trả lời ba câu hỏi này chính là nắm được ba phần chính của bài mở đầu: **giá trị tuyệt đối (khoảng cách)**, **bất đẳng thức tam giác (cộng dồn sai số)** và **cận trên đúng $\sup$ (chặn trên sát nhất)**. Toàn bộ môn Giải tích — từ định nghĩa giới hạn $\lvert f(x)-L\rvert<\varepsilon$ mỗi khi $\lvert x-a\rvert<\delta$ ở Chương 1 đến ước lượng sai số chuỗi ở Chương 8 — đều được viết bằng đúng ngôn ngữ này.

## 2. Trực giác hình học: Trị tuyệt đối là khoảng cách trên trục số

![Khoảng cách trị tuyệt đối x - a nhỏ hơn delta và cận trên đúng sup S]({{ site.baseurl }}/img/chapter00/00_01_abs_inequality_sup.svg)
*Khoảng cách $\lvert x - a\rvert < \delta$ trên trục số (trên) và minh họa $\inf S = 1$, $\sup S = 3 \notin S$ cho $S = [1, 3)$ (dưới).*

Tập số thực $\mathbb{R}$ gồm các số hữu tỉ ($\tfrac{1}{2}$, $-3$, $0{,}75$) và vô tỉ ($\sqrt{2}$, $\pi$, $e$), được hình dung như toàn bộ các điểm lấp đầy một đường thẳng liên tục (trục số). Trên $\mathbb{R}$ có hai quy tắc thứ tự cơ bản:
- nếu $a<b$ thì $a+c<b+c$ với mọi $c\in\mathbb{R}$ (tịnh tiến trục số giữ nguyên thứ tự);
- nếu $a<b$ và $c>0$ thì $ac<bc$; nếu $c<0$ thì $ac>bc$ (nhân số âm làm lật ngược trục số nên đổi chiều bất đẳng thức).

Trước khi viết công thức đại số, hãy nhìn $\lvert x-a\rvert$ dưới góc độ hình học: **$\lvert x-a\rvert$ chính là khoảng cách từ điểm $x$ đến điểm $a$ trên trục số**, bất kể $x$ nằm bên trái hay bên phải $a$. Vì thế, điều kiện $\lvert x-a\rvert < r$ ($r>0$) có nghĩa là: đứng tại tâm $a$, đi sang trái tối đa $r$ và đi sang phải tối đa $r$ — ta thu được đúng khoảng mở $(a-r,\, a+r)$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giá trị tuyệt đối).** Với $x\in\mathbb{R}$,

$$\lvert x\rvert=\begin{cases}x, & x\ge 0,\\ -x, & x<0.\end{cases}$$

Số $\lvert x-a\rvert$ là *khoảng cách* giữa $x$ và $a$ trên trục số.
</div>

Một số tính chất suy ra ngay từ định nghĩa: $\lvert x\rvert\ge0$; $\lvert x\rvert=0\iff x=0$; $\lvert xy\rvert=\lvert x\rvert\,\lvert y\rvert$; $\sqrt{x^2}=\lvert x\rvert$; $-\lvert x\rvert\le x\le\lvert x\rvert$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Trị tuyệt đối và khoảng).** Cho $r>0$. Khi đó

$$\lvert x-a\rvert<r \iff a-r<x<a+r,$$

và $\lvert x-a\rvert>r \iff x<a-r$ hoặc $x>a+r$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $x\ge a$ thì $\lvert x-a\rvert=x-a$, nên $\lvert x-a\rvert<r\iff x<a+r$; kết hợp với $x\ge a>a-r$ ta được $a-r<x<a+r$. Nếu $x<a$ thì $\lvert x-a\rvert=a-x$, nên $\lvert x-a\rvert<r\iff x>a-r$; kết hợp với $x<a<a+r$ ta lại được $a-r<x<a+r$. Phần thứ hai chứng minh giống hệt: với $x\ge a$ điều kiện thành $x>a+r$, với $x<a$ điều kiện thành $x<a-r$.
</div>

### Video ngắn: Giá trị tuyệt đối, bất đẳng thức tam giác và cận trên đúng

{% include reel.html src="calc-0001-abs-inequality-sup.mp4" caption="Trực giác |x−a| < r là khoảng cách trên trục số, giải |x−1|+|x+2|=5, bất đẳng thức tam giác và tiêu chuẩn ε cho sup." %}

{% include reel.html src="calc-0001-abs-triangle-sup.mp4" caption="Chuyên sâu: Trị tuyệt đối đo khoảng cách |x − a| < δ, bất đẳng thức tam giác và ngược, mẹo chèn trung gian, max vs sup/inf, tiên đề đầy đủ của ℝ và tính chất Archimedes (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Bản chất toán học: Bất đẳng thức tam giác và kỹ thuật chia khoảng

Tại sao $\lvert a+b\rvert \le \lvert a\rvert + \lvert b\rvert$ lại mang tên *bất đẳng thức tam giác* và xuất hiện ở khắp mọi nơi trong giải tích?

Về mặt trực giác, nếu bạn đi từ vị trí $x$ đến $z$ nhưng ghé qua một điểm trung gian $y$, tổng quãng đường $\lvert x-y\rvert + \lvert y-z\rvert$ không bao giờ ngắn hơn việc đi thẳng $\lvert x-z\rvert$. Trong mặt phẳng hay không gian nhiều chiều, ba điểm $x, y, z$ tạo thành một tam giác và tổng độ dài hai cạnh luôn không nhỏ hơn cạnh thứ ba; trên trục số thực 1 chiều, tam giác bị "ép dẹt" xuống đường thẳng:
- nếu $a$ và $b$ **cùng dấu** (đi cùng một hướng), hai đoạn cộng nối tiếp nhau nên $\lvert a+b\rvert = \lvert a\rvert + \lvert b\rvert$;
- nếu $a$ và $b$ **trái dấu** (đi ngược chiều rồi quay lại), chúng triệt tiêu bớt lẫn nhau nên $\lvert a+b\rvert < \lvert a\rvert + \lvert b\rvert$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Bất đẳng thức tam giác).** Với mọi $a,b\in\mathbb{R}$,

$$\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta có $-\lvert a\rvert\le a\le\lvert a\rvert$ và $-\lvert b\rvert\le b\le\lvert b\rvert$. Cộng hai bất đẳng thức:

$$-(\lvert a\rvert+\lvert b\rvert)\le a+b\le\lvert a\rvert+\lvert b\rvert .$$

Theo Định lý 1 (dạng $\le$), điều này nghĩa là $\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Nhận xét.** Dạng hay dùng nhất trong giải tích là $\lvert x-z\rvert\le\lvert x-y\rvert+\lvert y-z\rvert$: muốn chứng minh $x$ gần $z$, ta chỉ cần chứng minh $x$ gần $y$ và $y$ gần $z$ (chèn điểm trung gian $y$). Chỉ cần đặt $a=x-y$, $b=y-z$ vào Định lý 2 là thu được ngay.
</div>

Khi giải phương trình hoặc bất phương trình có nhiều dấu trị tuyệt đối, ta không thể áp dụng trực tiếp Định lý 1. Bản chất của **phương pháp chia khoảng** là: tìm các mốc làm biểu thức bên trong trị tuyệt đối bằng $0$ (đây là những điểm mà dấu có thể đổi), chia trục số thành các khoảng nhỏ; trên từng khoảng, dấu của mọi biểu thức đã cố định nên ta phá được dấu trị tuyệt đối thành đa thức thông thường.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải $\lvert 2x-3\rvert\le5$.

Theo Định lý 1: $-5\le 2x-3\le 5$. Cộng $3$: $-2\le 2x\le 8$. Chia $2$: $-1\le x\le 4$. Tập nghiệm $[-1,4]$.

Kiểm tra: $x=4$ cho $\lvert 5\rvert=5$ (đạt dấu bằng), $x=5$ cho $\lvert 7\rvert=7>5$ (loại).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Giải $\lvert x-1\rvert+\lvert x+2\rvert=5$.

Điểm chia: $x=1$ và $x=-2$.

- $x\ge1$: phương trình thành $(x-1)+(x+2)=5$, tức $2x+1=5$, $x=2$. Thoả $x\ge1$.
- $-2\le x<1$: thành $(1-x)+(x+2)=5$, tức $3=5$. Vô nghiệm.
- $x<-2$: thành $(1-x)+(-x-2)=5$, tức $-2x-1=5$, $x=-3$. Thoả $x<-2$.

Nghiệm: $x=-3$ hoặc $x=2$. Ý nghĩa hình học: tổng khoảng cách từ $x$ đến $1$ và đến $-2$ bằng $5$, mà hai điểm này cách nhau $3$, nên $x$ phải nằm ngoài đoạn $[-2,1]$ và cách mỗi đầu thêm $1$.
</div>

## 4. Cận trên đúng, cận dưới đúng và tính đầy đủ của $\mathbb{R}$

Trong đại số sơ cấp ta quen dùng giá trị lớn nhất ($\max$) và giá trị nhỏ nhất ($\min$). Tuy nhiên, nhiều tập hợp trong giải tích lại không có phần tử lớn nhất! Chẳng hạn, tập $A=\lbrace 1-\tfrac1n \mid n=1,2,3,\dots\rbrace =\lbrace 0,\ \tfrac12,\ \tfrac23,\ \tfrac34,\dots\rbrace$ bị chặn bởi $1$ (mọi phần tử đều nhỏ hơn $1$), nhưng phần tử nào của $A$ cũng còn phần tử lớn hơn nó. Số $1$ đóng vai trò "rào chắn sát nhất" ở phía trên — khái niệm cận trên đúng ($\sup$) mô tả chính xác vai trò đó.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Cận trên, cận trên đúng).** Cho $A\subset\mathbb{R}$ khác rỗng.

- Số $M$ là *cận trên* của $A$ nếu $x\le M$ với mọi $x\in A$. Khi có cận trên, ta nói $A$ *bị chặn trên*.
- Số $s$ là *cận trên đúng* của $A$, ký hiệu $s=\sup A$, nếu $s$ là một cận trên và mọi cận trên $M$ đều thoả $s\le M$.

Cận dưới và cận dưới đúng $\inf A$ định nghĩa tương tự, đổi chiều bất đẳng thức.
</div>

<div class="textbook-theorem" markdown="1">
**Tiên đề về cận trên đúng (tính đầy đủ của $\mathbb{R}$).** Mọi tập con khác rỗng, bị chặn trên của $\mathbb{R}$ đều có cận trên đúng trong $\mathbb{R}$.
</div>

**Tại sao tiên đề này quan trọng đến vậy?** Tập số hữu tỉ $\mathbb{Q}$ *không* có tính chất này: tập $\lbrace q\in\mathbb{Q}\mid q^2<2\rbrace$ bị chặn trên bởi $2$, nhưng "cận trên sát nhất" của nó là $\sqrt2\notin\mathbb{Q}$ — tức trục số hữu tỉ bị "thủng lỗ" tại $\sqrt{2}$. Tính đầy đủ của $\mathbb{R}$ đảm bảo trục số thực không có lỗ thủng, và mọi định lý chính của Giải tích 1 (định lý giá trị trung gian, định lý Weierstrass, sự hội tụ của dãy đơn điệu bị chặn) đều đứng trên nền tảng này.

Làm thế nào chứng minh một số $s$ là $\sup A$ mà không phải kiểm tra vô hạn cận trên $M$ khác? Ý tưởng rất trực giác: nếu $s$ là cận trên *sát nhất*, thì chỉ cần lùi vào trong một khoảng $\varepsilon > 0$ nhỏ tùy ý (tới $s-\varepsilon$), lập tức phải chạm vào ít nhất một phần tử của $A$ (nếu không thì $s-\varepsilon$ đã là cận trên nhỏ hơn $s$ rồi!).

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Tiêu chuẩn $\varepsilon$ cho $\sup$).** Cho $s$ là một cận trên của $A$. Khi đó $s=\sup A$ khi và chỉ khi với mọi $\varepsilon>0$ tồn tại $x\in A$ sao cho $x>s-\varepsilon$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** ($\Rightarrow$) Cho $\varepsilon>0$. Số $s-\varepsilon<s$ nên không phải cận trên (vì $s$ là cận trên nhỏ nhất). Vậy có $x\in A$ với $x>s-\varepsilon$.

($\Leftarrow$) Giả sử có cận trên $M<s$. Lấy $\varepsilon=s-M>0$, sẽ có $x\in A$ với $x>s-\varepsilon=M$, mâu thuẫn với việc $M$ là cận trên. Vậy mọi cận trên đều $\ge s$, tức $s=\sup A$.
</div>

## 5. Thí nghiệm số và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Xét tập $A = \lbrace x_n = 1 - \tfrac{1}{n} \mid n \in \mathbb{N}^*\rbrace$. Bảng dưới đây ghi giá trị của $x_n$ và khoảng cách đến $1$ khi $n$ tăng dần:

| $n$ | $1$ | $2$ | $10$ | $100$ | $1000$ | $1001$ |
|---|---|---|---|---|---|---|
| $x_n = 1 - \tfrac{1}{n}$ | $0$ | $0{,}5$ | $0{,}9$ | $0{,}99$ | $0{,}999$ | $0{,}999001$ |
| Khoảng cách $1 - x_n$ | $1$ | $0{,}5$ | $0{,}1$ | $0{,}01$ | $0{,}001$ | $0{,}000999$ |

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Có phần tử nào của $A$ lớn hơn hoặc bằng $1$ không?
2. Nếu ta đề xuất con số $0{,}999$ làm cận trên của $A$, giá trị nào trong bảng bác bỏ đề xuất đó?
3. Với ngưỡng $\varepsilon = 0{,}001$ bất kỳ (hoặc nhỏ hơn nữa), ta phải chọn $n$ từ bao nhiêu trở đi để $x_n > 1 - \varepsilon$?
4. Từ thí nghiệm này, $\sup A$ có nhất thiết phải nằm trong tập $A$ không?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Không: vì $\tfrac{1}{n} > 0$ với mọi $n \ge 1$ nên $x_n < 1$ luôn đúng. Do đó $1$ là một cận trên của $A$.
2. Tại $n = 1001$, ta có $x_{1001} = 0{,}999001 > 0{,}999$, nên $0{,}999$ không thể là cận trên của $A$.
3. Muốn $1 - \tfrac{1}{n} > 1 - \varepsilon \iff \tfrac{1}{n} < \varepsilon \iff n > \tfrac{1}{\varepsilon}$. Với $\varepsilon = 0{,}001$, chỉ cần chọn $n \ge 1001$.
4. **Không.** Số $1 = \sup A$ nhưng $1 \notin A$. Ngược lại, $0 = \inf A$ lại thuộc $A$ (tại $n=1$).

</details>
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Với $A=\lbrace 1-\tfrac1n\mid n\ge1\rbrace$, chứng minh $\sup A=1$ và $\inf A=0$.

- $1$ là cận trên vì $1-\tfrac1n<1$.
- Cho $\varepsilon>0$. Chọn số nguyên $n>\tfrac1\varepsilon$, khi đó $\tfrac1n<\varepsilon$ nên $1-\tfrac1n>1-\varepsilon$. Theo Bổ đề 1, $\sup A=1$. Số $1$ không thuộc $A$: $\sup$ không nhất thiết đạt được.
- $0=1-\tfrac11\in A$ và mọi phần tử đều $\ge0$, nên $\inf A=0$, và lần này $\inf$ đạt được (là phần tử nhỏ nhất).

Ví dụ số: với $\varepsilon=0{,}001$, chọn $n=1001$ thì $1-\tfrac1{1001}\approx0{,}999001>0{,}999$.
</div>

## 6. Ứng dụng

Ngôn ngữ khoảng cách, bất đẳng thức tam giác và cận trên xuất hiện trực tiếp trong cả kỹ thuật phần cứng lẫn khoa học dữ liệu.

### Nhóm A – Kỹ thuật đo lường và dung sai

- **Kiểm định trục tiện (bài toán mở đầu):** Điều kiện trục mẫu đạt chuẩn ở mục 1 viết gọn là $\lvert d - 20\rvert \le 0{,}05$. Trong $5$ mẫu đã đo, Trục 3 có $\lvert 20{,}07 - 20\rvert = 0{,}07 > 0{,}05$ nên bị loại, bốn trục còn lại đạt chuẩn (Trục 4 nằm đúng trên biên). Nếu mài theo dãy $d_n = 20 - \tfrac{0{,}1}{n}$, thì $20 = \sup \lbrace d_n \rbrace$ chính là kích thước đích mà quy trình tiệm cận tới.
- **Dung sai mắc nối tiếp:** Một điện trở ghi $100\,\Omega\pm5\%$ có giá trị thật $R$ thoả $\lvert R-100\rvert\le5$. Hai điện trở như vậy mắc nối tiếp cho điện trở tương đương $R_1+R_2$. Theo bất đẳng thức tam giác,

$$\lvert (R_1+R_2)-200\rvert\le\lvert R_1-100\rvert+\lvert R_2-100\rvert\le 10 .$$

Sai số tuyệt đối cộng dồn thành $10\,\Omega$, còn sai số tương đối vẫn giữ nguyên là $10/200=5\%$.

### Nhóm B – Học máy và tối ưu hóa

- **Cắt gradient (gradient clipping):** Khi huấn luyện mạng nơ-ron sâu, gradient có thể bùng nổ làm hỏng trọng số. Người ta thay gradient $g$ bằng $\operatorname{clip}(g)=\max(-c,\min(g,c))$ để ép luôn thoả $\lvert\operatorname{clip}(g)\rvert\le c$. Với ngưỡng $c=1$: $g=3{,}2$ bị cắt về $1$; $g=-0{,}4$ giữ nguyên vì đã nằm trong $[-1, 1]$.
- **Chặn sai số xấp xỉ ($\sup$-norm):** Khi đánh giá độ lệch tối đa giữa hàm dự đoán $\hat{f}(x)$ và hàm thật $f(x)$ trên một miền $D$, người ta dùng chuẩn đều $\sup_{x\in D}\lvert \hat{f}(x) - f(x)\rvert$ — tức cận trên đúng của toàn bộ sai số tại mọi điểm $x$.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích – Chứng minh, So sánh – Phản biện, và Khám phá – Mở rộng, kèm tuyển tập bài tập tổng hợp Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Giải $\lvert x+4\rvert<3$.
2. Viết tập $\lbrace x\mid \lvert x-7\rvert\le 0{,}5\rbrace$ dưới dạng đoạn.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $-3<x+4<3$, tức $-7<x<-1$.
2. $[6{,}5;\ 7{,}5]$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Giải $\lvert x-2\rvert>\lvert x+1\rvert$.
4. Tìm $\sup$ và $\inf$ của $B=\lbrace \tfrac{n}{n+1}\mid n\ge1\rbrace$. Chúng có thuộc $B$ không?
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Hai vế không âm nên bình phương được: $x^2-4x+4>x^2+2x+1$, tức $-6x>-3$, $x<\tfrac12$. (Hình học: $x$ gần $-1$ hơn gần $2$, tức nằm bên trái trung điểm $\tfrac12$.)
4. $\inf B=\tfrac12\in B$ (khi $n=1$), $\sup B=1\notin B$. Với $\varepsilon>0$ chọn $n>\tfrac1\varepsilon$, vì $1-\tfrac{n}{n+1}=\tfrac1{n+1}<\varepsilon$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $\big\lvert\lvert a\rvert-\lvert b\rvert\big\rvert\le\lvert a-b\rvert$.
6. Cho $A,B$ khác rỗng, bị chặn trên, và $A+B=\lbrace a+b\mid a\in A,\ b\in B\rbrace$. Chứng minh $\sup(A+B)=\sup A+\sup B$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Viết $a=(a-b)+b$, dùng Định lý 2: $\lvert a\rvert-\lvert b\rvert\le\lvert a-b\rvert$. Đổi vai $a,b$ được $\lvert b\rvert-\lvert a\rvert\le\lvert a-b\rvert$.
6. $\sup A+\sup B$ là cận trên của $A+B$. Cho $\varepsilon>0$, lấy $a>\sup A-\varepsilon/2$, $b>\sup B-\varepsilon/2$ thì $a+b>\sup A+\sup B-\varepsilon$; dùng Bổ đề 1.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi nào $\sup A$ trùng với $\max A$, và khi nào $\sup A$ tồn tại mà $\max A$ không tồn tại? Hãy cho ví dụ minh họa cho cả hai trường hợp.
8. *(Tư duy phản biện)* Một bạn viết: "Vì $\lvert a+b\rvert \le \lvert a\rvert + \lvert b\rvert$, nên thay $b$ bởi $-b$ ta cũng có $\lvert a-b\rvert \le \lvert a\rvert - \lvert b\rvert$." Lập luận này sai ở đâu? Hãy sửa lại cho đúng và nêu một phản ví dụ số cụ thể.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. $\sup A = \max A$ khi và chỉ khi $\sup A \in A$ (ví dụ $A = [0, 1]$ có $\sup A = \max A = 1$). Khi $\sup A \notin A$ thì $\max A$ không tồn tại (ví dụ $A = (0, 1)$ hoặc $A = \lbrace 1 - \tfrac{1}{n}\rbrace$ có $\sup A = 1$ nhưng không có $\max$).
8. Sai vì $\lvert -b\rvert = \lvert b\rvert$, chứ không phải $-\lvert b\rvert$. Thay $b$ bằng $-b$ vào $\lvert a+b\rvert \le \lvert a\rvert + \lvert b\rvert$ chỉ cho $\lvert a-b\rvert \le \lvert a\rvert + \lvert b\rvert$. Phản ví dụ: $a = 1, b = -2$ cho $\lvert 1 - (-2)\rvert = 3$, trong khi $\lvert 1\rvert - \lvert -2\rvert = -1$. Dạng đúng ở chiều ngược là $\lvert a-b\rvert \ge \big\lvert\lvert a\rvert - \lvert b\rvert\big\rvert$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm — Tính chất Archimedes)* Sử dụng Tiên đề về cận trên đúng của $\mathbb{R}$, hãy chứng minh rằng tập số tự nhiên $\mathbb{N}$ không bị chặn trên, tức là với mọi $x \in \mathbb{R}$, luôn tồn tại $n \in \mathbb{N}$ sao cho $n > x$. Từ đó suy ra vì sao với mọi $\varepsilon > 0$ luôn chọn được $n \in \mathbb{N}^*$ sao cho $\tfrac{1}{n} < \varepsilon$ (điều ta đã dùng ở Ví dụ 3).
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Giả sử phản chứng $\mathbb{N}$ bị chặn trên. Theo Tiên đề về cận trên đúng, tồn tại $s = \sup\mathbb{N}$. Áp dụng Bổ đề 1 với $\varepsilon = 1$, tồn tại $n \in \mathbb{N}$ sao cho $n > s - 1 \implies n + 1 > s$. Nhưng $n + 1 \in \mathbb{N}$, mâu thuẫn với việc $s$ là cận trên của $\mathbb{N}$. Với $\varepsilon > 0$, áp dụng kết quả cho $x = \tfrac{1}{\varepsilon}$ ta có $n > \tfrac{1}{\varepsilon} \iff \tfrac{1}{n} < \varepsilon$.
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

10. Giải bất phương trình $\lvert x^2 - 5x + 6\rvert \le x + 1$.
11. Giải bất phương trình $\lvert x - 1\rvert + \lvert x - 3\rvert > 4$.
12. Tìm $\sup A$ và $\inf A$ của tập $A = \lbrace \dfrac{(-1)^n}{n} + \dfrac{1 - (-1)^n}{2} \mid n \in \mathbb{N}^*\rbrace$.
13. Tìm $\sup B$ và $\inf B$ của tập $B = \lbrace \dfrac{m}{m + n} \mid m, n \in \mathbb{N}^*\rbrace$.
14. Chứng minh rằng với mọi $a, b \in \mathbb{R}$, ta có $\lvert a + b\rvert + \lvert a - b\rvert \ge \lvert a\rvert + \lvert b\rvert$.
15. Cho $A \subset \mathbb{R}$ khác rỗng, bị chặn và $c < 0$. Đặt $cA = \lbrace ca \mid a \in A\rbrace$. Chứng minh $\sup(cA) = c\inf A$ và $\inf(cA) = c\sup A$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

10. Điều kiện $x \ge -1$. Bất phương trình tương đương $-(x+1) \le x^2 - 5x + 6 \le x + 1$. Vế trái $x^2 - 4x + 7 \ge 0$ luôn đúng; vế phải $x^2 - 6x + 5 \le 0 \iff 1 \le x \le 5$. Tập nghiệm $[1, 5]$.
11. Chia khoảng tại $1$ và $3$: với $x \ge 3$ được $2x - 4 > 4 \iff x > 4$; với $1 \le x < 3$ được $2 > 4$ (vô nghiệm); với $x < 1$ được $4 - 2x > 4 \iff x < 0$. Tập nghiệm $(-\infty, 0) \cup (4, +\infty)$.
12. Với $n = 2k$ chẵn, phần tử là $\tfrac{1}{2k} \in (0, \tfrac{1}{2}]$; với $n = 2k-1$ lẻ, phần tử là $1 - \tfrac{1}{2k-1} \in [0, 1)$. Do đó $\inf A = 0 \in A$ (tại $n=1$) và $\sup A = 1 \notin A$.
13. Mọi phần tử đều nằm trong $(0, 1)$. Cố định $m=1$ cho $n \to \infty$ suy ra $\inf B = 0 \notin B$; cố định $n=1$ cho $m \to \infty$ suy ra $\sup B = 1 \notin B$.
14. Theo bất đẳng thức tam giác, $\lvert a+b\rvert + \lvert a-b\rvert \ge \lvert (a+b)+(a-b)\rvert = 2\lvert a\rvert$ và tương tự $\ge \lvert (a+b)-(a-b)\rvert = 2\lvert b\rvert$. Cộng hai bất đẳng thức rồi chia $2$ được điều phải chứng minh.
15. Vì $a \ge \inf A$ với mọi $a \in A$ và $c < 0$, ta có $ca \le c\inf A$, nên $c\inf A$ là một cận trên của $cA$. Với $\varepsilon > 0$, tồn tại $a \in A$ sao cho $a < \inf A + \tfrac{\varepsilon}{\lvert c\rvert}$, suy ra $ca > c\inf A - \varepsilon$. Vậy $\sup(cA) = c\inf A$; chứng minh cho $\inf(cA)$ tương tự.
{: start="10"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Khoảng cách trên trục số:** $\lvert x-a\rvert$ là khoảng cách giữa $x$ và $a$; $\lvert x-a\rvert<r\iff a-r<x<a+r$.
- **Bất đẳng thức tam giác:** $\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert$ (và $\lvert x-z\rvert\le\lvert x-y\rvert+\lvert y-z\rvert$) là công cụ ước lượng sai số chính của cả khóa học.
- **Giải bất phương trình trị tuyệt đối:** chia trục số tại các điểm làm biểu thức trong trị tuyệt đối bằng $0$ để khử dấu trên từng khoảng.
- **Tính đầy đủ của $\mathbb{R}$:** $\sup A$ là cận trên nhỏ nhất (không nhất thiết thuộc $A$), kiểm tra bằng tiêu chuẩn $\varepsilon$, bảo đảm mọi tập bị chặn trên khác rỗng đều có cận trên đúng.
</div>
