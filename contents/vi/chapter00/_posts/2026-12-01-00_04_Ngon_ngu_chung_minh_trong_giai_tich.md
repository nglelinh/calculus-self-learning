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

**Mục tiêu học tập.** Sau bài này, người học có thể:

- đọc và viết câu có lượng từ $\forall$ (với mọi), $\exists$ (tồn tại), và hiểu thứ tự lượng từ thay đổi ý nghĩa;
- phủ định một câu có nhiều lượng từ một cách máy móc, không sai;
- chứng minh bằng phản đảo, phản chứng và quy nạp;
- viết một chứng minh ngắn dạng "cho $\varepsilon>0$, chọn $\delta=\dots$".

</div>

## Vì sao cần bài này

Câu sau là định nghĩa "dãy $a_n$ hội tụ về $L$" ở chương 7:

$$\forall\varepsilon>0\ \ \exists N\ \ \forall n\ge N:\quad \lvert a_n-L\rvert<\varepsilon .$$

Nó có ba lượng từ liên tiếp. Muốn chứng minh một dãy *không* hội tụ, ta phải phủ định đúng câu này. Sinh viên mất điểm ở chương 1 và chương 7 chủ yếu vì đọc sai hoặc phủ định sai những câu như vậy, không phải vì tính toán.

## Lượng từ và thứ tự lượng từ

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Lượng từ).** Cho $P(x)$ là một mệnh đề phụ thuộc biến $x$ thuộc tập $X$.

- $\forall x\in X:\ P(x)$ nghĩa là $P(x)$ đúng với mọi $x$ trong $X$.
- $\exists x\in X:\ P(x)$ nghĩa là có ít nhất một $x$ trong $X$ làm $P(x)$ đúng.
</div>

Thứ tự lượng từ quan trọng. So sánh hai câu với $x,y\in\mathbb{R}$:

- $\forall x\ \exists y:\ y>x$. Đúng: cho $x$, chọn $y=x+1$. Ở đây $y$ được phép phụ thuộc $x$.
- $\exists y\ \forall x:\ y>x$. Sai: không có số thực nào lớn hơn mọi số thực.

Trong định nghĩa ε–δ, câu "$\forall\varepsilon\ \exists\delta$" cho phép $\delta$ phụ thuộc $\varepsilon$. Đó là lý do ta thường viết $\delta=\varepsilon/3$ hay $\delta=\min(1,\varepsilon/5)$.

## Phủ định

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Quy tắc phủ định).**

$$\neg\big(\forall x:\ P(x)\big)\iff \exists x:\ \neg P(x),\qquad \neg\big(\exists x:\ P(x)\big)\iff \forall x:\ \neg P(x).$$

Ngoài ra $\neg(P\wedge Q)\iff\neg P\vee\neg Q$, $\neg(P\vee Q)\iff\neg P\wedge\neg Q$, và $\neg(P\Rightarrow Q)\iff P\wedge\neg Q$.
</div>

Quy tắc thực hành: đi từ trái sang phải, đổi mỗi $\forall$ thành $\exists$, mỗi $\exists$ thành $\forall$, rồi phủ định phần cuối. Phủ định của $<$ là $\ge$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Phủ định câu "dãy $a_n$ hội tụ về $L$":

$$\exists\varepsilon>0\ \ \forall N\ \ \exists n\ge N:\quad \lvert a_n-L\rvert\ge\varepsilon .$$

Đọc thành lời: có một sai số $\varepsilon$ sao cho dù đi xa đến đâu, vẫn còn một số hạng lệch khỏi $L$ ít nhất $\varepsilon$.

Áp dụng: dãy $a_n=(-1)^n$ không hội tụ về 1. Chọn $\varepsilon=1$. Cho $N$ bất kỳ, lấy $n$ lẻ, $n\ge N$. Khi đó $\lvert a_n-1\rvert=\lvert-1-1\rvert=2\ge1$.
</div>

## Phản đảo và phản chứng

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

## Quy nạp toán học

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

Bất đẳng thức Bernoulli sẽ dùng ở chương 7 để chứng minh $q^n\to0$ khi $0<q<1$ và dãy $(1+1/n)^n$ tăng.

## Chứng minh dạng ε–δ đầu tiên

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Chứng minh: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-2\rvert<\delta\Rightarrow\lvert 3x-6\rvert<\varepsilon$.

*Nháp.* Ta cần $\lvert3x-6\rvert=3\lvert x-2\rvert<\varepsilon$, tức $\lvert x-2\rvert<\varepsilon/3$. Vậy chọn $\delta=\varepsilon/3$.

*Bài viết.* Cho $\varepsilon>0$. Đặt $\delta=\varepsilon/3>0$. Nếu $\lvert x-2\rvert<\delta$ thì $\lvert3x-6\rvert=3\lvert x-2\rvert<3\delta=\varepsilon$.

Với số cụ thể: $\varepsilon=0{,}03$ cho $\delta=0{,}01$. Lấy $x=2{,}009$: $\lvert3x-6\rvert=0{,}027<0{,}03$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Nhận xét.** Một chứng minh ε–δ luôn có hai phần: nháp (đi ngược từ điều cần chứng minh để tìm $\delta$) và bài viết (đi xuôi từ $\delta$ đã chọn). Người đọc chỉ cần thấy bài viết, nhưng người viết phải làm nháp trước.
</div>

## Ứng dụng

**Học máy: một phản ví dụ đủ bác bỏ câu "với mọi".** Câu "gradient descent làm hàm mất mát giảm với mọi tốc độ học $\eta>0$" có dạng $\forall\eta$. Muốn bác bỏ chỉ cần một $\eta$.

Lấy $f(x)=x^2$. Bước lặp $x_{k+1}=x_k-\eta f\'(x_k)=x_k-2\eta x_k=(1-2\eta)x_k$. Với $\eta=1{,}5$, hệ số là $-2$: từ $x_0=1$ ta được $-2,\ 4,\ -8,\dots$ và $f(x_k)=4^k$ tăng mãi. Câu đúng phải có điều kiện: với $0<\eta<1$ thì $\lvert1-2\eta\rvert<1$ và $x_k\to0$.

**Kỹ thuật: đặc tả dung sai.** "Với mọi sai số đầu ra cho phép $\varepsilon$, tồn tại dung sai đầu vào $\delta$" là cách một kỹ sư nói rằng hệ thống ổn định. Nếu đầu ra là $y=3x$ thì dung sai đầu vào phải nhỏ gấp 3 lần dung sai đầu ra, đúng như Ví dụ 3.

## Bài tập

**Mức cơ bản.**

1. Phủ định câu: "Mọi sinh viên trong lớp đều có ít nhất một bài đạt điểm 10."
2. Câu $\forall x\in\mathbb{R}\ \exists y\in\mathbb{R}:\ x+y=0$ đúng hay sai? Còn $\exists y\ \forall x:\ x+y=0$?

<details markdown="1">
<summary>Đáp án</summary>

1. Có một sinh viên trong lớp không có bài nào đạt điểm 10.
2. Câu thứ nhất đúng (chọn $y=-x$). Câu thứ hai sai.

</details>

**Mức vận dụng.**

3. Viết phủ định của: $\forall\varepsilon>0\ \exists\delta>0\ \forall x:\ \lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$.
4. Chứng minh bằng quy nạp: $1+2+\dots+n=\dfrac{n(n+1)}2$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\exists\varepsilon>0\ \forall\delta>0\ \exists x:\ \lvert x-a\rvert<\delta$ và $\lvert f(x)-L\rvert\ge\varepsilon$.
4. Cơ sở $n=1$ đúng. Bước quy nạp: $\dfrac{n(n+1)}2+(n+1)=\dfrac{(n+1)(n+2)}2$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh $\sqrt3$ là số vô tỉ.
6. Chứng minh: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-1\rvert<\delta\Rightarrow\lvert x^2-1\rvert<\varepsilon$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Làm như Định lý 2, dùng: nếu $3\mid p^2$ thì $3\mid p$ (xét $p=3k+1$, $p=3k+2$).
6. $\lvert x^2-1\rvert=\lvert x-1\rvert\,\lvert x+1\rvert$. Nếu $\lvert x-1\rvert<1$ thì $0<x<2$ nên $\lvert x+1\rvert<3$. Chọn $\delta=\min(1,\varepsilon/3)$.
{: start="5"}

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
- $\forall x\ \exists y$ cho phép $y$ phụ thuộc $x$; đổi thứ tự lượng từ có thể đổi nghĩa.
- Phủ định: đổi $\forall\leftrightarrow\exists$ từ trái sang phải, phủ định phần cuối; $\neg(P\Rightarrow Q)$ là $P\wedge\neg Q$.
- Phản đảo: chứng minh $\neg Q\Rightarrow\neg P$. Phản chứng: giả sử điều ngược lại rồi dẫn đến mâu thuẫn.
- Quy nạp: bước cơ sở và bước $P(n)\Rightarrow P(n+1)$. Bất đẳng thức Bernoulli $(1+x)^n\ge1+nx$.
- Chứng minh ε–δ: làm nháp để tìm $\delta$, rồi viết xuôi.
</div>
