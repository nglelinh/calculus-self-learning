---
layout: post
title: "Ngôn ngữ chứng minh trong giải tích"
chapter: '00'
order: 4
lang: vi
categories:
- chapter00
lesson_type: required
excerpt: "Lượng từ với mọi và tồn tại, cách phủ định câu nhiều lượng từ, phản đảo, phản chứng và quy nạp: chuẩn bị cho định nghĩa ε–δ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- đọc hiểu các mệnh đề nhiều lượng từ $\forall$ (với mọi), $\exists$ (tồn tại) và giải thích vì sao đổi thứ tự lượng từ làm đổi nghĩa;
- phủ định chính xác một mệnh đề có nhiều lượng từ lồng nhau mà không bị nhầm lẫn;
- lựa chọn và triển khai thành thạo các kỹ thuật chứng minh phản đảo, phản chứng và quy nạp toán học;
- tự viết một chứng minh hoàn chỉnh dạng "cho $\varepsilon>0$, chọn $\delta=\dots$" theo quy trình nháp ngược – viết xuôi.

</div>

## 1. Bài toán mở đầu: Đọc đúng bản thiết kế của một định nghĩa Giải tích

Hãy nhìn vào định nghĩa "dãy số $(a_n)$ hội tụ về $L$" sẽ gặp ở Chương 7 (và người anh em $\varepsilon$–$\delta$ của nó ở Chương 1):

$$\forall\varepsilon>0\ \ \exists N\ \ \forall n\ge N:\quad \lvert a_n-L\rvert<\varepsilon .$$

Trong kỹ thuật điều khiển, một bản đặc tả ổn định hệ thống cũng có cấu trúc y hệt: *"Với mọi sai số đầu ra cho phép $\varepsilon > 0$, tồn tại dung sai đầu vào $\delta > 0$ sao cho mọi sai lệch đầu vào nhỏ hơn $\delta$ đều giữ sai lệch đầu ra nhỏ hơn $\varepsilon$."*

**Câu hỏi:**
1. Dòng công thức trên có tới $3$ lượng từ liên tiếp ($\forall$, $\exists$, $\forall$). Nếu đổi chỗ $\forall\varepsilon$ và $\exists N$, ý nghĩa có thay đổi không?
2. Muốn chứng minh một dãy *không* hội tụ về $L$ (hoặc một hệ thống *không* ổn định), ta cần chứng minh điều ngược lại nào?
3. Trong thực hành, sinh viên mất điểm ở Chương 1 và Chương 7 chủ yếu không phải vì tính sai đạo hàm hay tích phân, mà vì đọc sai hoặc phủ định sai các câu nhiều lượng từ như vậy. Làm sao biến việc đọc, phủ định và chứng minh các câu này thành kỹ năng chắc chắn?

## 2. Trực giác trò chơi hai người: Lượng từ và thứ tự lượng từ

![Trò chơi hai người minh họa thứ tự lượng từ]({{ site.baseurl }}/img/chapter00/00_04_quantifier_game.svg)
*Sự khác biệt quyết định của thứ tự lượng từ: $\forall\varepsilon > 0, \exists\delta > 0$ (chọn $\delta$ phụ thuộc $\varepsilon$) so với $\exists\delta > 0, \forall\varepsilon > 0$ ($\delta$ cố định).*

Cách trực quan nhất để hiểu một câu nhiều lượng từ là tưởng tượng một **trò chơi thách đấu hai người** giữa **Đối thủ** (người chọn $\forall$) và **Bạn** (người chọn $\exists$):
- Mệnh đề $\forall x\ \exists y:\ y > x$ nghĩa là: Đối thủ đưa ra một số $x$ bất kỳ trước, rồi Bạn chọn $y$ sau sao cho $y > x$. Bạn **luôn thắng** vì chỉ cần đợi Đối thủ ra $x$ rồi chọn $y = x + 1$ ($y$ được phép phụ thuộc vào $x$).
- Mệnh đề $\exists y\ \forall x:\ y > x$ nghĩa là: Bạn phải chốt một số $y$ *cố định trước*, rồi Đối thủ mới chọn $x$ để phá. Bạn **luôn thua** vì Đối thủ chỉ việc chọn $x = y + 1$.

Trong định nghĩa $\varepsilon$–$\delta$ ($\forall\varepsilon>0\ \exists\delta>0\dots$), thứ tự $\forall\varepsilon$ đứng trước $\exists\delta$ có nghĩa là **Đối thủ ra đề bài sai số $\varepsilon$ trước, rồi Bạn mới chọn $\delta$ phụ thuộc vào $\varepsilon$** (như $\delta = \varepsilon/3$ hoặc $\delta = \min(1, \varepsilon/5)$).

### Video ngắn: Ngôn ngữ chứng minh, lượng từ và kỹ thuật nháp ngược ε–δ

{% include reel.html src="calc-0004-quantifiers-proofs.mp4" caption="Trò chơi hai người giải thích thứ tự ∀ và ∃, phủ định lượng từ, phản đảo, phản chứng, quy nạp và quy trình nháp ngược – viết xuôi." %}

{% include reel.html src="calc-0004-quantifiers-proof-toolkit.mp4" caption="Chuyên sâu: Phủ định lượng từ, chứng minh phản đảo, phản chứng và phản ví dụ (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Định nghĩa và định lý chuẩn xác: Lượng từ, phủ định, phản đảo và quy nạp

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Lượng từ).** Cho $P(x)$ là một mệnh đề phụ thuộc biến $x$ thuộc tập $X$.

- $\forall x\in X:\ P(x)$ nghĩa là $P(x)$ đúng với mọi $x$ trong $X$.
- $\exists x\in X:\ P(x)$ nghĩa là có ít nhất một $x$ trong $X$ làm $P(x)$ đúng.
</div>

### Phủ định mệnh đề nhiều lượng từ

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Quy tắc phủ định).**

$$\neg\big(\forall x:\ P(x)\big)\iff \exists x:\ \neg P(x),\qquad \neg\big(\exists x:\ P(x)\big)\iff \forall x:\ \neg P(x).$$

Ngoài ra $\neg(P\wedge Q)\iff\neg P\vee\neg Q$, $\neg(P\vee Q)\iff\neg P\wedge\neg Q$, và $\neg(P\Rightarrow Q)\iff P\wedge\neg Q$.
</div>

Quy tắc thực hành rất gọn: đi từ trái sang phải, đổi mỗi $\forall$ thành $\exists$, mỗi $\exists$ thành $\forall$, rồi phủ định phần kết luận cuối cùng (chú ý phủ định của $<$ là $\ge$, và phủ định của $P\Rightarrow Q$ là "$P$ đúng nhưng $Q$ sai").

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Phủ định câu "dãy $a_n$ hội tụ về $L$":

$$\exists\varepsilon>0\ \ \forall N\ \ \exists n\ge N:\quad \lvert a_n-L\rvert\ge\varepsilon .$$

Đọc thành lời: có một sai số $\varepsilon$ sao cho dù đi xa đến đâu, vẫn còn một số hạng lệch khỏi $L$ ít nhất $\varepsilon$.

Áp dụng: dãy $a_n=(-1)^n$ không hội tụ về $1$. Chọn $\varepsilon=1$. Cho $N$ bất kỳ, lấy $n$ lẻ, $n\ge N$. Khi đó $\lvert a_n-1\rvert=\lvert-1-1\rvert=2\ge1$.
</div>

### Phản đảo và phản chứng

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Phản đảo).** $P\Rightarrow Q$ tương đương với $\neg Q\Rightarrow\neg P$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $P\Rightarrow Q$ chỉ sai khi $P$ đúng và $Q$ sai. $\neg Q\Rightarrow\neg P$ chỉ sai khi $\neg Q$ đúng và $\neg P$ sai, tức cũng khi $Q$ sai và $P$ đúng. Hai mệnh đề sai trong đúng cùng một trường hợp, nên tương đương.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phản đảo).** Chứng minh: với số nguyên $n$, nếu $n^2$ chẵn thì $n$ chẵn.

Chứng minh phản đảo: nếu $n$ lẻ thì $n^2$ lẻ. Viết $n=2k+1$, ta có $n^2=4k^2+4k+1=2(2k^2+2k)+1$, là số lẻ.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** $\sqrt2$ là số vô tỉ.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phản chứng. Giả sử $\sqrt2=\tfrac pq$ với $p,q$ nguyên dương, phân số tối giản. Bình phương: $p^2=2q^2$, nên $p^2$ chẵn, theo Ví dụ 2 thì $p$ chẵn, $p=2m$. Thay vào: $4m^2=2q^2$, tức $q^2=2m^2$, nên $q$ cũng chẵn. Cả $p$ và $q$ chẵn, trái với giả thiết tối giản.
</div>

### Quy nạp toán học

Để chứng minh $P(n)$ đúng với mọi $n\ge n_0$: kiểm tra $P(n_0)$ (bước cơ sở), rồi chứng minh $P(n)\Rightarrow P(n+1)$ với mọi $n\ge n_0$ (bước quy nạp).

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Bất đẳng thức Bernoulli).** Với $x\ge-1$ và mọi số nguyên $n\ge1$,

$$(1+x)^n\ge1+nx .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $n=1$ hai vế bằng nhau. Giả sử $(1+x)^n\ge1+nx$. Vì $1+x\ge0$, nhân hai vế với $1+x$ không đổi chiều:

$$(1+x)^{n+1}\ge(1+nx)(1+x)=1+(n+1)x+nx^2\ge1+(n+1)x .$$

Vậy bất đẳng thức đúng với $n+1$.
</div>

Bất đẳng thức Bernoulli sẽ dùng ở Chương 7 để chứng minh $q^n\to0$ khi $0<q<1$ và dãy $(1+1/n)^n$ tăng.

## 4. Bản chất toán học: Tại sao chứng minh $\varepsilon$–$\delta$ lại phải "nháp ngược, viết xuôi"?

Một người mới học Giải tích thường thắc mắc: *"Tại sao trong sách giải lại bỗng dưng đặt $\delta = \varepsilon/3$ hay $\delta = \min(1, \varepsilon/5)$ như thể đoán trúng từ trên trời rơi xuống?"*

Bí mật nằm ở sự tách biệt giữa **quá trình tìm kiếm (nháp)** và **quá trình trình bày (bài viết)**:
1. **Nháp (đi ngược từ đích):** Ta xuất phát từ bất đẳng thức đầu ra $\lvert f(x) - L\rvert < \varepsilon$ rồi biến đổi đại số để xem điều kiện nào trên $\lvert x - a\rvert$ là *đủ* để kéo theo nó. Từ đó ta tìm ra công thức cho $\delta$.
2. **Bài viết (đi xuôi từ giả thiết):** Khi trình bày chứng minh logic, ta phải bắt đầu bằng "Cho $\varepsilon > 0$ bất kỳ. Đặt $\delta = \dots$", rồi giả sử $\lvert x - a\rvert < \delta$ và suy xuôi ra $\lvert f(x) - L\rvert < \varepsilon$.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Chứng minh: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-2\rvert<\delta\Rightarrow\lvert 3x-6\rvert<\varepsilon$.

*Nháp.* Ta cần $\lvert3x-6\rvert=3\lvert x-2\rvert<\varepsilon$, tức $\lvert x-2\rvert<\varepsilon/3$. Vậy chọn $\delta=\varepsilon/3$.

*Bài viết.* Cho $\varepsilon>0$. Đặt $\delta=\varepsilon/3>0$. Nếu $\lvert x-2\rvert<\delta$ thì $\lvert3x-6\rvert=3\lvert x-2\rvert<3\delta=\varepsilon$.

Với số cụ thể: $\varepsilon=0{,}03$ cho $\delta=0{,}01$. Lấy $x=2{,}009$: $\lvert3x-6\rvert=0{,}027<0{,}03$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Nhận xét.** Người đọc chỉ thấy phần *bài viết đi xuôi*, nhưng người chứng minh luôn phải làm phần *nháp đi ngược* trước. Đừng bao giờ cố thuộc lòng công thức $\delta$ — hãy làm nháp từ bất đẳng thức $\lvert f(x) - L\rvert < \varepsilon$.
</div>

## 5. Thí nghiệm số và khám phá

<div class="textbook-example" markdown="1">
**Thí nghiệm 1.** Ta kiểm nghiệm trực tiếp trò chơi $\varepsilon$–$\delta$ cho mệnh đề $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-2\rvert<\delta \implies \lvert 3x-6\rvert<\varepsilon$ (với quy tắc chọn $\delta = \varepsilon/3$):

| Lượt Đối thủ chọn $\varepsilon$ | Bạn chọn $\delta = \varepsilon/3$ | Giá trị thử $x$ thỏa $\lvert x-2\rvert < \delta$ | Sai số đầu ra $\lvert 3x-6\rvert$ | Đạt chuẩn $< \varepsilon$? |
|---|---|---|---|---|
| $0{,}3$ | $0{,}1$ | $2{,}08$ | $0{,}24$ | Có ($0{,}24 < 0{,}3$) |
| $0{,}03$ | $0{,}01$ | $2{,}009$ | $0{,}027$ | Có ($0{,}027 < 0{,}03$) |
| $0{,}001$ | $0{,}00033\dots$ | $1{,}9998$ | $0{,}0006$ | Có ($0{,}0006 < 0{,}001$) |

Hãy tự trả lời $4$ câu hỏi khám phá sau từ bảng trên:
1. Nếu bạn chọn cố định $\delta = 0{,}01$ cho mọi lượt thay vì $\delta = \varepsilon/3$, ở dòng nào trong bảng bạn sẽ "thua" (tức tồn tại $x$ thỏa $\lvert x-2\rvert < 0{,}01$ nhưng $\lvert 3x-6\rvert \ge \varepsilon$)?
2. Nếu chọn $\delta = \varepsilon/6$ (nhỏ hơn một nửa so với $\varepsilon/3$), chứng minh có còn đúng không?
3. Tại sao không thể chọn $\delta$ bằng đúng $0$?
4. Với câu "dãy $a_n = (-1)^n$ hội tụ về $1$", tại sao Đối thủ chỉ cần chọn một số $\varepsilon = 1$ duy nhất là đủ thắng Bạn ở mọi $N$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Ở dòng 3 ($\varepsilon = 0{,}001$): nếu giữ $\delta = 0{,}01$, Đối thủ lấy $x = 2{,}005$ (thỏa $\lvert x-2\rvert = 0{,}005 < 0{,}01$) nhưng $\lvert 3x-6\rvert = 0{,}015 \ge 0{,}001$. Vì thế $\delta$ **phải** phụ thuộc vào $\varepsilon$.
2. Vẫn đúng! Vì nếu $\lvert x-2\rvert < \varepsilon/6$ thì $\lvert 3x-6\rvert < \varepsilon/2 < \varepsilon$. Trong chứng minh $\varepsilon$–$\delta$, $\delta$ không cần là số lớn nhất có thể, chỉ cần đủ nhỏ là được.
3. Nếu $\delta = 0$ thì điều kiện $0 < \lvert x-2\rvert < \delta$ trở thành rỗng, không kiểm soát được các điểm lân cận quanh $2$.
4. Vì trong mệnh đề phủ định $\exists\varepsilon>0\ \forall N\ \exists n\ge N:\ \lvert a_n-1\rvert \ge \varepsilon$, lượng từ đầu tiên là $\exists\varepsilon$, nên chỉ cần tìm ra *một* giá trị $\varepsilon = 1$ phản ví dụ là đủ bác bỏ sự hội tụ.

</details>
</div>

## 6. Ứng dụng

Tư duy lượng từ, phản chứng và ước lượng $\varepsilon$–$\delta$ xuất hiện trực tiếp trong thuật toán và kỹ thuật hệ thống.

### Nhóm A – Học máy và kiểm chứng thuật toán

- **Một phản ví dụ đủ bác bỏ câu "với mọi":** Giả sử có nhận định *"thuật toán gradient descent làm hàm mất mát giảm với mọi tốc độ học $\eta>0$"* (dạng $\forall\eta>0$). Để bác bỏ, theo Quy tắc phủ định ta chỉ cần chỉ ra **một** giá trị $\eta$ làm thuật toán phân kỳ.
  Lấy $f(x)=x^2$. Bước lặp $x_{k+1}=x_k-\eta f\'(x_k)=x_k-2\eta x_k=(1-2\eta)x_k$. Với $\eta=1{,}5$, hệ số là $-2$: từ $x_0=1$ ta được dãy $1, -2, 4, -8,\dots$ và $f(x_k)=4^k$ tăng mãi ra vô cực. Câu đúng phải thu hẹp điều kiện lượng từ: với $0<\eta<1$ thì $\lvert1-2\eta\rvert<1$ và $x_k\to0$.

### Nhóm B – Kỹ thuật hệ thống và đặc tả dung sai

- **Đặc tả dung sai đầu vào – đầu ra (bài toán mở đầu):** Câu *"Với mọi sai số đầu ra cho phép $\varepsilon$, tồn tại dung sai đầu vào $\delta$..."* chính xác là định nghĩa tính liên tục của hàm truyền hệ thống. Nếu bộ khuếch đại tuyến tính có đầu ra $y=3x$ quanh điểm làm việc $x=2$, thì như Ví dụ 3 đã chỉ ra, dung sai đầu vào $\delta$ phải nhỏ hơn ít nhất $3$ lần so với sai số đầu ra cho phép $\varepsilon$.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích – Chứng minh, So sánh – Phản biện, và Khám phá – Mở rộng.

**Tầng 1 – Tính toán (Computational).**

1. Phủ định câu: "Mọi sinh viên trong lớp đều có ít nhất một bài đạt điểm 10."
2. Câu $\forall x\in\mathbb{R}\ \exists y\in\mathbb{R}:\ x+y=0$ đúng hay sai? Còn $\exists y\ \forall x:\ x+y=0$?

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Có một sinh viên trong lớp không có bài nào đạt điểm 10.
2. Câu thứ nhất đúng (chọn $y=-x$). Câu thứ hai sai.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Viết phủ định của: $\forall\varepsilon>0\ \exists\delta>0\ \forall x:\ \lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$.
4. Chứng minh bằng quy nạp: $1+2+\dots+n=\dfrac{n(n+1)}2$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\exists\varepsilon>0\ \forall\delta>0\ \exists x:\ \lvert x-a\rvert<\delta$ và $\lvert f(x)-L\rvert\ge\varepsilon$.
4. Cơ sở $n=1$ đúng. Bước quy nạp: $\dfrac{n(n+1)}2+(n+1)=\dfrac{(n+1)(n+2)}2$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh $\sqrt3$ là số vô tỉ.
6. Chứng minh: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-1\rvert<\delta\Rightarrow\lvert x^2-1\rvert<\varepsilon$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Làm như Định lý 2, dùng: nếu $3\mid p^2$ thì $3\mid p$ (xét $p=3k+1$, $p=3k+2$).
6. $\lvert x^2-1\rvert=\lvert x-1\rvert\,\lvert x+1\rvert$. Nếu $\lvert x-1\rvert<1$ thì $0<x<2$ nên $\lvert x+1\rvert<3$. Chọn $\delta=\min(1,\varepsilon/3)$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi nào nên dùng chứng minh **phản đảo** ($\neg Q \Rightarrow \neg P$) và khi nào nên dùng chứng minh **phản chứng** (giả sử $P \wedge \neg Q$ rồi tìm mâu thuẫn)? Hãy so sánh qua hai ví dụ: "nếu $n^2$ chẵn thì $n$ chẵn" và "$\sqrt{2}$ là số vô tỉ".
8. *(Tư duy phản biện)* Trong bài toán 6 ($\lvert x-1\rvert < \delta \Rightarrow \lvert x^2 - 1\rvert < \varepsilon$), một bạn làm nháp: "$\lvert x^2 - 1\rvert = \lvert x-1\rvert\lvert x+1\rvert < \varepsilon \implies \lvert x-1\rvert < \dfrac{\varepsilon}{\lvert x+1\rvert}$", rồi kết luận: "Chọn $\delta = \dfrac{\varepsilon}{\lvert x+1\rvert}$." Cách chọn $\delta$ này sai ở đâu?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Dùng **phản đảo** khi mệnh đề cần chứng minh có dạng $P \Rightarrow Q$ rõ ràng và giả thiết phủ định $\neg Q$ cho công thức đại số trực tiếp để suy ra $\neg P$ (như $n$ lẻ $\implies n^2$ lẻ). Dùng **phản chứng** khi kết luận không ở dạng kéo theo tự nhiên (như $\sqrt{2}$ vô tỉ) hoặc cần huy động thêm một mâu thuẫn bất kỳ từ hệ quả của việc giả sử điều ngược lại.
8. Sai vì lượng từ là $\forall\varepsilon>0\ \exists\delta>0\ \forall x$, tức $\delta$ chỉ được phép phụ thuộc vào $\varepsilon$ (và tâm $a=1$), **không được phụ thuộc vào biến $x$**! Ta phải chặn trên $\lvert x+1\rvert$ bằng một hằng số (như $3$ khi khống chế thêm $\lvert x-1\rvert < 1$).
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm — Nghịch lý chứng minh quy nạp bị thiếu bước cơ sở)* Xét mệnh đề sai hiển nhiên: *"Mọi số tự nhiên $n \ge 1$ đều bằng $n + 1$."* Một bạn viết bước quy nạp: *"Giả sử $P(n)$ đúng, tức $n = n+1$. Cộng $1$ vào hai vế được $n+1 = n+2$, tức $P(n+1)$ đúng!"* Bước quy nạp này hoàn toàn hợp lệ về mặt logic, vậy tại sao mệnh đề vẫn sai? Ngoài ra, hãy tìm hiểu thêm lỗi sai kinh điển trong bài toán *"Mọi con ngựa đều cùng màu"* (lỗi ở bước chuyển từ $n=1$ sang $n=2$).
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Bước quy nạp $P(n) \Rightarrow P(n+1)$ đúng (vì tiền đề $P(n)$ luôn sai nên phép kéo theo đúng hình thức), nhưng thiếu **bước cơ sở** $P(1)$ ($1 = 2$ là sai), nên domino không bao giờ đổ. Trong bài toán "mọi con ngựa cùng màu", bước quy nạp lấy giao của hai tập hợp cỡ $n-1$ lại có phần giao **rỗng** khi $n = 2$, nên phép bắc cầu từ $n=1$ sang $n=2$ bị đứt gãy.
{: start="9"}

</details>

## Bài tập tổng hợp Demidovich (Chương 0)

Tuyển chọn $10$ bài tập nhập môn Giải tích từ B. P. Demidovich (*Problems in Mathematical Analysis*, Chương 1, §1–§2):

1. Chứng minh bất đẳng thức $\lvert x + y\rvert \le \lvert x\rvert + \lvert y\rvert$ và suy ra $\lvert\lvert x\rvert - \lvert y\rvert\rvert \le \lvert x - y\rvert$.
2. Giải bất phương trình $\lvert 2x - 5\rvert < 3$.
3. Tìm tập xác định của hàm số $y = \sqrt{x^2 - 4} + \dfrac{1}{\ln(5 - x)}$.
4. Tìm tập giá trị của $y = \dfrac{x}{1 + x^2}$.
5. Xét tính chẵn, lẻ của $f(x) = \ln\dfrac{1 + x}{1 - x}$.
6. Tìm chu kỳ nhỏ nhất của $f(x) = \sin 3x + \cos\dfrac{x}{2}$.
7. Tìm hàm ngược của $y = \dfrac{e^x - e^{-x}}{2}$ (hàm $\sinh x$).
8. Chứng minh bằng quy nạp: $1^2 + 2^2 + \dots + n^2 = \dfrac{n(n+1)(2n+1)}{6}$.
9. Chứng minh bất đẳng thức Bernoulli: $(1 + x)^n \ge 1 + nx$ với mọi $x \ge -1$ và $n \in \mathbb{N}$.
10. Cho $f(x) = \dfrac{x - 1}{x + 1}$. Tính $f(f(x))$ và $f(f(f(f(x))))$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 0)</summary>

1. Bình phương hai vế dùng $xy \le \lvert xy\rvert$; sau đó thay $x = (x-y)+y$ và đổi vai trò $x, y$.
2. $-3 < 2x - 5 < 3 \iff 1 < x < 4$.
3. Cần $x^2 \ge 4$ và $5 - x > 0, 5 - x \ne 1$, nên $D = (-\infty, -2] \cup [2, 4) \cup (4, 5)$.
4. $\lvert y\rvert = \dfrac{\lvert x\rvert}{1+x^2} \le \dfrac{1}{2}$, nên $y \in \left[-\tfrac{1}{2}, \tfrac{1}{2}\right]$.
5. $f(-x) = \ln\dfrac{1-x}{1+x} = -f(x)$ trên $(-1, 1)$: hàm lẻ.
6. Chu kỳ $\sin 3x$ là $\tfrac{2\pi}{3}$, chu kỳ $\cos\tfrac{x}{2}$ là $4\pi \implies$ chu kỳ chung $T = 4\pi$.
7. $e^{2x} - 2ye^x - 1 = 0 \implies e^x = y + \sqrt{y^2 + 1} \implies x = \ln(y + \sqrt{y^2+1})$.
8. Kiểm tra $n=1$; bước quy nạp cộng $(k+1)^2$ vào $\tfrac{k(k+1)(2k+1)}{6}$.
9. Với $n=1$ đúng; nhân hai vế cho $(1+x) \ge 0$: $(1+x)^{k+1} \ge (1+kx)(1+x) = 1+(k+1)x+kx^2 \ge 1+(k+1)x$.
10. $f(f(x)) = -\dfrac{1}{x}$, nên $f^{(4)}(x) = f(f(-1/x)) = x$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Lượng từ & Thứ tự:** $\forall x\ \exists y$ cho phép $y$ phụ thuộc $x$; đổi thứ tự lượng từ làm đổi hoàn toàn nghĩa của mệnh đề.
- **Phủ định:** quét từ trái sang phải, đổi $\forall\leftrightarrow\exists$ và phủ định phần cuối; $\neg(P\Rightarrow Q)$ tương đương $P\wedge\neg Q$.
- **Kỹ thuật chứng minh:** phản đảo ($\neg Q\Rightarrow\neg P$), phản chứng (giả sử điều ngược lại rồi dẫn đến mâu thuẫn), và quy nạp (bước cơ sở + bước chuyển $P(n)\Rightarrow P(n+1)$).
- **Quy trình $\varepsilon$–$\delta$:** luôn nháp ngược từ $\lvert f(x)-L\rvert<\varepsilon$ để tìm $\delta$ chỉ phụ thuộc vào $\varepsilon$, rồi trình bày xuôi từ $\delta$ đã chọn.
</div>
