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

**Mục tiêu học tập.** Sau bài này, người học có thể:

- đọc $\lvert x-a\rvert<r$ là "khoảng cách từ $x$ đến $a$ nhỏ hơn $r$" và đổi qua lại với dạng khoảng $(a-r,\,a+r)$;
- giải bất phương trình và phương trình có trị tuyệt đối bằng cách chia trường hợp;
- phát biểu và chứng minh bất đẳng thức tam giác;
- tìm cận trên đúng (sup), cận dưới đúng (inf) của một tập số và kiểm tra bằng tiêu chuẩn ε.

</div>

## Vì sao cần bài này

Một nhà máy tiện trục có đường kính danh nghĩa 20 mm. Trục đạt chuẩn nếu đường kính $d$ lệch không quá 0,05 mm. Viết gọn: $\lvert d-20\rvert\le 0{,}05$, tức $19{,}95\le d\le 20{,}05$.

Cả khoá học dùng đúng kiểu câu này. Định nghĩa giới hạn ở chương 1 là "$\lvert f(x)-L\rvert<\varepsilon$ mỗi khi $\lvert x-a\rvert<\delta$". Nếu đọc nhanh được trị tuyệt đối như khoảng cách thì chương 1 dễ hơn nhiều.

## Số thực và giá trị tuyệt đối

Tập số thực $\mathbb{R}$ gồm các số hữu tỉ ($\tfrac{1}{2}$, $-3$, $0{,}75$) và vô tỉ ($\sqrt{2}$, $\pi$, $e$). Trên $\mathbb{R}$ có phép cộng, nhân và thứ tự $<$ như ở phổ thông. Hai quy tắc hay dùng:

- nếu $a<b$ thì $a+c<b+c$ với mọi $c$;
- nếu $a<b$ và $c>0$ thì $ac<bc$; nếu $c<0$ thì $ac>bc$ (đổi chiều).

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
**Nhận xét.** Dạng hay dùng trong giải tích là $\lvert x-z\rvert\le\lvert x-y\rvert+\lvert y-z\rvert$: đi từ $x$ đến $z$ qua $y$ không thể ngắn hơn đi thẳng. Đặt $a=x-y$, $b=y-z$ vào Định lý 2 là ra.
</div>

## Giải bất phương trình có trị tuyệt đối

Cách làm chung: tìm các điểm làm biểu thức trong trị tuyệt đối bằng 0, chia trục số thành các khoảng, bỏ dấu trị tuyệt đối trên từng khoảng.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải $\lvert 2x-3\rvert\le5$.

Theo Định lý 1: $-5\le 2x-3\le 5$. Cộng 3: $-2\le 2x\le 8$. Chia 2: $-1\le x\le 4$. Tập nghiệm $[-1,4]$.

Kiểm tra: $x=4$ cho $\lvert 5\rvert=5$ (đạt dấu bằng), $x=5$ cho $\lvert 7\rvert=7>5$ (loại).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Giải $\lvert x-1\rvert+\lvert x+2\rvert=5$.

Điểm chia: $x=1$ và $x=-2$.

- $x\ge1$: phương trình thành $(x-1)+(x+2)=5$, tức $2x+1=5$, $x=2$. Thoả $x\ge1$.
- $-2\le x<1$: thành $(1-x)+(x+2)=5$, tức $3=5$. Vô nghiệm.
- $x<-2$: thành $(1-x)+(-x-2)=5$, tức $-2x-1=5$, $x=-3$. Thoả $x<-2$.

Nghiệm: $x=-3$ hoặc $x=2$. Ý nghĩa hình học: tổng khoảng cách từ $x$ đến $1$ và đến $-2$ bằng 5, mà hai điểm này cách nhau 3, nên $x$ phải nằm ngoài đoạn $[-2,1]$ và cách mỗi đầu thêm 1.
</div>

## Cận trên đúng và cận dưới đúng

Tập $A=\lbrace 1-\tfrac1n \mid n=1,2,3,\dots\rbrace =\lbrace 0,\ \tfrac12,\ \tfrac23,\ \tfrac34,\dots\rbrace $ không có phần tử lớn nhất: phần tử nào cũng còn phần tử lớn hơn. Nhưng mọi phần tử đều nhỏ hơn 1, và 1 là "chặn trên sát nhất". Khái niệm sup mô tả đúng điều đó.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Cận trên, cận trên đúng).** Cho $A\subset\mathbb{R}$ khác rỗng.

- Số $M$ là *cận trên* của $A$ nếu $x\le M$ với mọi $x\in A$. Khi có cận trên, ta nói $A$ *bị chặn trên*.
- Số $s$ là *cận trên đúng* của $A$, ký hiệu $s=\sup A$, nếu $s$ là một cận trên và mọi cận trên $M$ đều thoả $s\le M$.

Cận dưới và cận dưới đúng $\inf A$ định nghĩa tương tự, đổi chiều bất đẳng thức.
</div>

<div class="textbook-theorem" markdown="1">
**Tiên đề về cận trên đúng (tính đầy đủ của $\mathbb{R}$).** Mọi tập con khác rỗng, bị chặn trên của $\mathbb{R}$ đều có cận trên đúng trong $\mathbb{R}$.
</div>

Tập số hữu tỉ $\mathbb{Q}$ không có tính chất này: tập $\lbrace q\in\mathbb{Q}\mid q^2<2\rbrace $ bị chặn trên nhưng "cận trên đúng" của nó là $\sqrt2\notin\mathbb{Q}$. Mọi định lý lớn của Giải tích 1 (giá trị trung gian, Weierstrass, hội tụ dãy đơn điệu) đều dựa vào tiên đề này.

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Tiêu chuẩn ε cho sup).** Cho $s$ là một cận trên của $A$. Khi đó $s=\sup A$ khi và chỉ khi với mọi $\varepsilon>0$ tồn tại $x\in A$ sao cho $x>s-\varepsilon$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** ($\Rightarrow$) Cho $\varepsilon>0$. Số $s-\varepsilon<s$ nên không phải cận trên (vì $s$ là cận trên nhỏ nhất). Vậy có $x\in A$ với $x>s-\varepsilon$.

($\Leftarrow$) Giả sử có cận trên $M<s$. Lấy $\varepsilon=s-M>0$, sẽ có $x\in A$ với $x>s-\varepsilon=M$, mâu thuẫn với việc $M$ là cận trên. Vậy mọi cận trên đều $\ge s$, tức $s=\sup A$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Với $A=\lbrace 1-\tfrac1n\mid n\ge1\rbrace $, chứng minh $\sup A=1$ và $\inf A=0$.

- $1$ là cận trên vì $1-\tfrac1n<1$.
- Cho $\varepsilon>0$. Chọn số nguyên $n>\tfrac1\varepsilon$, khi đó $\tfrac1n<\varepsilon$ nên $1-\tfrac1n>1-\varepsilon$. Theo Bổ đề 1, $\sup A=1$. Số 1 không thuộc $A$: sup không nhất thiết đạt được.
- $0=1-\tfrac11\in A$ và mọi phần tử đều $\ge0$, nên $\inf A=0$, và lần này inf đạt được (là phần tử nhỏ nhất).

Ví dụ số: với $\varepsilon=0{,}001$, chọn $n=1001$ thì $1-\tfrac1{1001}\approx0{,}999001>0{,}999$.
</div>

## Ứng dụng

**Dung sai trong kỹ thuật.** Một điện trở ghi $100\,\Omega\pm5\%$ có giá trị thật $R$ thoả $\lvert R-100\rvert\le5$. Hai điện trở như vậy mắc nối tiếp cho $R_1+R_2$. Theo bất đẳng thức tam giác,

$$\lvert (R_1+R_2)-200\rvert\le\lvert R_1-100\rvert+\lvert R_2-100\rvert\le 10 .$$

Sai số tuyệt đối cộng dồn, sai số tương đối vẫn là $10/200=5\%$.

**Học máy: cắt gradient (gradient clipping).** Khi huấn luyện mạng nơ-ron, người ta thường thay gradient $g$ bằng $\operatorname{clip}(g)=\max(-c,\min(g,c))$ để luôn có $\lvert\operatorname{clip}(g)\rvert\le c$. Với $c=1$: $g=3{,}2$ thành $1$; $g=-0{,}4$ giữ nguyên.

## Bài tập

**Mức cơ bản.**

1. Giải $\lvert x+4\rvert<3$.
2. Viết tập $\lbrace x\mid \lvert x-7\rvert\le 0{,}5\rbrace $ dưới dạng đoạn.

<details markdown="1">
<summary>Đáp án</summary>

1. $-3<x+4<3$, tức $-7<x<-1$.
2. $[6{,}5;\ 7{,}5]$.

</details>

**Mức vận dụng.**

3. Giải $\lvert x-2\rvert>\lvert x+1\rvert$.
4. Tìm $\sup$ và $\inf$ của $B=\lbrace \tfrac{n}{n+1}\mid n\ge1\rbrace $. Chúng có thuộc $B$ không?
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Hai vế không âm nên bình phương được: $x^2-4x+4>x^2+2x+1$, tức $-6x>-3$, $x<\tfrac12$. (Hình học: $x$ gần $-1$ hơn gần $2$, tức nằm bên trái trung điểm $\tfrac12$.)
4. $\inf B=\tfrac12\in B$ (khi $n=1$), $\sup B=1\notin B$. Với $\varepsilon>0$ chọn $n>\tfrac1\varepsilon$, vì $1-\tfrac{n}{n+1}=\tfrac1{n+1}<\varepsilon$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh $\big\lvert\lvert a\rvert-\lvert b\rvert\big\rvert\le\lvert a-b\rvert$.
6. Cho $A,B$ khác rỗng, bị chặn trên, và $A+B=\lbrace a+b\mid a\in A,\ b\in B\rbrace $. Chứng minh $\sup(A+B)=\sup A+\sup B$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Viết $a=(a-b)+b$, dùng Định lý 2: $\lvert a\rvert-\lvert b\rvert\le\lvert a-b\rvert$. Đổi vai $a,b$ được $\lvert b\rvert-\lvert a\rvert\le\lvert a-b\rvert$.
6. $\sup A+\sup B$ là cận trên của $A+B$. Cho $\varepsilon>0$, lấy $a>\sup A-\varepsilon/2$, $b>\sup B-\varepsilon/2$ thì $a+b>\sup A+\sup B-\varepsilon$; dùng Bổ đề 1.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Giải bất phương trình $\lvert x^2 - 5x + 6\rvert \le x + 1$.
8. Giải bất phương trình $\lvert x - 1\rvert + \lvert x - 3\rvert > 4$.
9. Tìm $\sup A$ và $\inf A$ của tập $A = \lbrace \dfrac{(-1)^n}{n} + \dfrac{1 - (-1)^n}{2} \mid n \in \mathbb{N}^*\rbrace $.
10. Tìm $\sup B$ và $\inf B$ của tập $B = \lbrace \dfrac{m}{m + n} \mid m, n \in \mathbb{N}^*\rbrace $.
11. Chứng minh rằng với mọi $a, b \in \mathbb{R}$, ta có $\lvert a + b\rvert + \lvert a - b\rvert \ge \lvert a\rvert + \lvert b\rvert$.
12. Cho $A \subset \mathbb{R}$ khác rỗng, bị chặn và $c < 0$. Đặt $cA = \lbrace ca \mid a \in A\rbrace $. Chứng minh $\sup(cA) = c\inf A$ và $\inf(cA) = c\sup A$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Điều kiện $x \ge -1$. Bất phương trình tương đương $-(x+1) \le x^2 - 5x + 6 \le x + 1$. Vế trái $x^2 - 4x + 7 \ge 0$ luôn đúng; vế phải $x^2 - 6x + 5 \le 0 \iff 1 \le x \le 5$. Tập nghiệm $[1, 5]$.
8. Chia khoảng tại $1$ và $3$: với $x \ge 3$ được $2x - 4 > 4 \iff x > 4$; với $1 \le x < 3$ được $2 > 4$ (vô nghiệm); với $x < 1$ được $4 - 2x > 4 \iff x < 0$. Tập nghiệm $(-\infty, 0) \cup (4, +\infty)$.
9. Với $n = 2k$ chẵn, phần tử là $\tfrac{1}{2k} \in (0, \tfrac{1}{2}]$; với $n = 2k-1$ lẻ, phần tử là $1 - \tfrac{1}{2k-1} \in [0, 1)$. Do đó $\inf A = 0 \in A$ (tại $n=1$) và $\sup A = 1 \notin A$.
10. Mọi phần tử đều nằm trong $(0, 1)$. Cố định $m=1$ cho $n \to \infty$ suy ra $\inf B = 0 \notin B$; cố định $n=1$ cho $m \to \infty$ suy ra $\sup B = 1 \notin B$.
11. Theo bất đẳng thức tam giác, $\lvert a+b\rvert + \lvert a-b\rvert \ge \lvert (a+b)+(a-b)\rvert = 2\lvert a\rvert$ và tương tự $\ge \lvert (a+b)-(a-b)\rvert = 2\lvert b\rvert$. Cộng hai bất đẳng thức rồi chia $2$ được điều phải chứng minh.
12. Vì $a \ge \inf A$ với mọi $a \in A$ và $c < 0$, ta có $ca \le c\inf A$, nên $c\inf A$ là một cận trên của $cA$. Với $\varepsilon > 0$, tồn tại $a \in A$ sao cho $a < \inf A + \tfrac{\varepsilon}{\lvert c\rvert}$, suy ra $ca > c\inf A - \varepsilon$. Vậy $\sup(cA) = c\inf A$; chứng minh cho $\inf(cA)$ tương tự.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\lvert x-a\rvert$ là khoảng cách; $\lvert x-a\rvert<r\iff a-r<x<a+r$.
- Bất đẳng thức tam giác $\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert$ là công cụ ước lượng chính của cả khoá.
- Giải phương trình, bất phương trình có trị tuyệt đối: chia khoảng tại các điểm làm biểu thức bằng 0.
- $\sup A$ là cận trên nhỏ nhất; kiểm tra bằng tiêu chuẩn ε. Tính đầy đủ của $\mathbb{R}$ bảo đảm sup tồn tại cho mọi tập khác rỗng bị chặn trên.
</div>
