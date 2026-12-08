---
layout: post
title: "Các định lý giá trị trung bình"
chapter: '02'
order: 5
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Định lý Fermat, Rolle, Lagrange và Cauchy, cùng chứng minh; hệ quả về hàm hằng và hàm đơn điệu; dùng định lý Lagrange để chứng minh bất đẳng thức."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu và chứng minh các định lý Fermat, Rolle, Lagrange, Cauchy;
- tìm điểm $c$ trong định lý Lagrange cho một hàm cụ thể;
- suy ra: $f\'=0$ trên khoảng thì $f$ hằng, $f\'>0$ thì $f$ tăng;
- dùng định lý Lagrange để chứng minh bất đẳng thức như $\lvert\sin a-\sin b\rvert\le\lvert a-b\rvert$ và $\ln(1+x)<x$.

</div>

## Vì sao cần bài này

Một đoạn cao tốc dài 15 km có camera đo tốc độ trung bình ở hai đầu. Một xe đi hết đoạn đó trong 9 phút, tức vận tốc trung bình 100 km/h, trong khi giới hạn là 90 km/h. Tài xế cãi rằng lúc đi qua camera xe chỉ chạy 80 km/h. Định lý Lagrange khẳng định: nếu vị trí thay đổi liên tục và có vận tốc ở mọi thời điểm, thì chắc chắn có một thời điểm vận tốc tức thời bằng đúng 100 km/h. Xe đã vượt tốc độ ít nhất một lần.

## Định lý Fermat và Rolle

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Fermat).** Nếu $f$ đạt cực đại hoặc cực tiểu địa phương tại điểm trong $c$ và $f$ khả vi tại $c$ thì $f\'(c)=0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $f$ đạt cực đại địa phương tại $c$: $f(c+h)\le f(c)$ với $\lvert h\rvert$ nhỏ. Với $h>0$, $\dfrac{f(c+h)-f(c)}h\le0$, nên $f\'(c)=f\'_+(c)\le0$. Với $h<0$, tỉ số $\ge0$, nên $f\'(c)=f\'_-(c)\ge0$. Vậy $f\'(c)=0$. Cực tiểu làm tương tự.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Rolle).** Nếu $f$ liên tục trên $[a,b]$, khả vi trên $(a,b)$ và $f(a)=f(b)$ thì có $c\in(a,b)$ với $f\'(c)=0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo định lý Weierstrass (bài 01_06), $f$ đạt max $M$ và min $m$ trên $[a,b]$. Nếu $M=m$ thì $f$ hằng và $f\'=0$ khắp nơi. Nếu $M>m$ thì ít nhất một trong hai giá trị khác $f(a)=f(b)$, nên đạt tại một điểm trong $c\in(a,b)$. Theo Định lý 1, $f\'(c)=0$.
</div>

## Định lý Lagrange

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Lagrange, giá trị trung bình).** Nếu $f$ liên tục trên $[a,b]$ và khả vi trên $(a,b)$ thì có $c\in(a,b)$ sao cho

$$f'(c)=\frac{f(b)-f(a)}{b-a} .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Trừ đi dây cung: đặt $g(x)=f(x)-f(a)-\dfrac{f(b)-f(a)}{b-a}(x-a)$. Hàm $g$ liên tục trên $[a,b]$, khả vi trên $(a,b)$, và $g(a)=g(b)=0$. Theo Rolle có $c$ với $g\'(c)=0$, tức $f\'(c)=\dfrac{f(b)-f(a)}{b-a}$.
</div>

Hình học: có một điểm mà tiếp tuyến song song với dây cung nối hai đầu. Dạng hay dùng: $f(b)-f(a)=f\'(c)(b-a)$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $f(x)=x^3$ trên $[0,2]$: hệ số góc dây cung $\tfrac{8-0}{2}=4$. Giải $3c^2=4$: $c=\tfrac2{\sqrt3}\approx1{,}1547\in(0,2)$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1.** Cho $f$ khả vi trên khoảng $I$.

1. Nếu $f\'(x)=0$ với mọi $x\in I$ thì $f$ là hằng trên $I$.
2. Nếu $f\'(x)>0$ với mọi $x\in I$ thì $f$ tăng ngặt trên $I$ (tương tự $f\'<0$ thì giảm ngặt).
3. Nếu $\lvert f\'(x)\rvert\le K$ trên $I$ thì $\lvert f(x)-f(y)\rvert\le K\lvert x-y\rvert$ với mọi $x,y\in I$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $x<y$ trong $I$, Định lý 3 cho $f(y)-f(x)=f\'(c)(y-x)$ với $c\in(x,y)$. Nếu $f\'=0$ thì $f(y)=f(x)$. Nếu $f\'>0$ thì $f(y)>f(x)$. Nếu $\lvert f\'\rvert\le K$ thì $\lvert f(y)-f(x)\rvert\le K(y-x)$.
</div>

Hệ quả 1.1 là lý do hai nguyên hàm của cùng một hàm chỉ khác nhau một hằng số (chương 4).

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bất đẳng thức).**

- $\lvert\sin a-\sin b\rvert\le\lvert a-b\rvert$: vì $\lvert(\sin)\'\rvert=\lvert\cos\rvert\le1$, theo Hệ quả 1.3.
- Với $x>0$: $\dfrac x{1+x}<\ln(1+x)<x$. Áp dụng Lagrange cho $\ln$ trên $[1,1+x]$: $\ln(1+x)-\ln1=\dfrac1c\cdot x$ với $1<c<1+x$. Vì $\dfrac1{1+x}<\dfrac1c<1$, ta được bất đẳng thức. Với $x=0{,}5$: $0{,}333<0{,}405<0{,}5$.
- $e^x\ge1+x$ với mọi $x$: với $x>0$, $e^x-1=e^cx>x$; với $x<0$, $e^x-1=e^cx$ với $c\in(x,0)$, $e^c<1$ và $x<0$ nên $e^cx>x$.
</div>

## Định lý Cauchy

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Cauchy).** Nếu $f,g$ liên tục trên $[a,b]$, khả vi trên $(a,b)$, và $g\'(x)\ne0$ trên $(a,b)$, thì có $c\in(a,b)$ với

$$\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(c)}{g'(c)} .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $g(b)\ne g(a)$, vì nếu bằng thì Rolle cho $g\'$ bằng 0 ở đâu đó. Đặt $h(x)=\big(f(b)-f(a)\big)g(x)-\big(g(b)-g(a)\big)f(x)$. Tính trực tiếp $h(a)=f(b)g(a)-g(b)f(a)=h(b)$. Theo Rolle có $c$ với $h\'(c)=0$, tức $\big(f(b)-f(a)\big)g\'(c)=\big(g(b)-g(a)\big)f\'(c)$. Chia cho $g\'(c)\big(g(b)-g(a)\big)$.
</div>

Lagrange là trường hợp riêng $g(x)=x$. Cauchy là chìa khoá chứng minh quy tắc L'Hôpital ở bài sau.

## Video ngắn

{% include reel.html src="mean-value-theorem.mp4" caption="Định lý giá trị trung bình: xe đi 120 km hết 2 giờ, có lúc đồng hồ chỉ đúng 60 km/h, nơi tiếp tuyến song song với cát tuyến; với x² điểm c nằm chính giữa, |x| có góc nhọn nên định lý hỏng, ước lượng |sin b − sin a| ≤ |b − a| và tính nhẩm √101 (video không lời, khoảng 3 phút 5 giây)." %}

## Ứng dụng

**Giao thông: camera đo tốc độ trung bình.** Đã nêu ở đầu bài: vị trí $s(t)$ khả vi, $s(9\text{ phút})-s(0)=15$ km, nên có $c$ với $s\'(c)=\tfrac{15}{0{,}15}=100$ km/h.

**Học máy: hằng số Lipschitz từ đạo hàm.** Hệ quả 1.3 cho cách tính hằng số Lipschitz đã dùng ở bài 01_02: $K=\sup\lvert f\'\rvert$. Ví dụ $\lvert\sigma\'\rvert\le\tfrac14$, nên $\lvert\sigma(x)-\sigma(y)\rvert\le\tfrac14\lvert x-y\rvert$. Một mạng nhiều lớp có hằng số Lipschitz không quá tích các hằng số của từng lớp; kỹ thuật "spectral normalization" giữ tích này nhỏ để mạng ổn định.

## Bài tập

**Mức cơ bản.**

1. Tìm $c$ trong định lý Lagrange cho $f(x)=x^2-3x$ trên $[1,4]$.
2. Kiểm tra giả thiết định lý Rolle cho $f(x)=\lvert x\rvert$ trên $[-1,1]$. Kết luận có đúng không?

<details markdown="1">
<summary>Đáp án</summary>

1. Dây cung: $\tfrac{4-(-2)}{3}=2$. $2c-3=2$, $c=2{,}5$.
2. $f$ không khả vi tại 0; không có $c$ với $f\'(c)=0$. Giả thiết khả vi là cần.

</details>

**Mức vận dụng.**

3. Chứng minh $\lvert\arctan a-\arctan b\rvert\le\lvert a-b\rvert$.
4. Chứng minh phương trình $x^5+x-1=0$ có đúng một nghiệm thực.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\lvert(\arctan x)\'\rvert=\tfrac1{1+x^2}\le1$.
4. Có nghiệm theo định lý giá trị trung gian ($f(0)=-1$, $f(1)=1$). Nếu có hai nghiệm, Rolle cho $f\'(c)=5c^4+1=0$, vô lý.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh $\sqrt{1+x}<1+\dfrac x2$ với $x>0$.
6. Cho $f$ khả vi trên $\mathbb{R}$ với $f\'(x)=f(x)$ mọi $x$. Chứng minh $f(x)=Ce^x$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Lagrange cho $\sqrt t$ trên $[1,1+x]$: $\sqrt{1+x}-1=\dfrac{x}{2\sqrt c}<\dfrac x2$.
6. Xét $g(x)=f(x)e^{-x}$: $g\'=f\'e^{-x}-fe^{-x}=0$, nên $g$ hằng.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Kiểm tra các giả thiết của định lý Rolle cho $f(x) = \sqrt[3]{x^2} - 1$ trên $[-1, 1]$ và giải thích kết luận.
8. Dùng định lý Lagrange chứng minh $\dfrac{x}{1 + x} < \ln(1 + x) < x$ với mọi $x > 0$.
9. Chứng minh bất đẳng thức $\lvert \sin a - \sin b\rvert \le \lvert a - b\rvert$ với mọi $a, b \in \mathbb{R}$.
10. Tìm $c$ trong định lý Cauchy cho $f(x) = x^3$, $g(x) = x^2 + 1$ trên $[1, 2]$.
11. Chứng minh phương trình $e^x = 1 + 2x$ có đúng hai nghiệm thực.
12. Cho $f$ khả vi trên $\mathbb{R}$ với $\lvert f\'(x)\rvert \le M$ mọi $x \in \mathbb{R}$. Chứng minh $f$ thoả mãn điều kiện Lipschitz $\lvert f(x) - f(y)\rvert \le M\lvert x - y\rvert$ với mọi $x, y \in \mathbb{R}$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $f$ liên tục trên $[-1, 1]$ và $f(-1) = f(1) = 0$, nhưng $f\'(x) = \tfrac{2}{3x^{1/3}}$ không tồn tại tại $x = 0$, nên định lý Rolle không áp dụng được (thật vậy $f\'(x) \ne 0$ với mọi $x \ne 0$).
8. Áp dụng Lagrange cho $\ln t$ trên $[1, 1+x]$: $\ln(1+x) = \tfrac{x}{c}$ với $1 < c < 1+x$, suy ra $\tfrac{x}{1+x} < \tfrac{x}{c} < x$.
9. Nếu $a = b$ hiển nhiên; nếu $a \ne b$, theo Lagrange $\sin a - \sin b = (\cos c)(a - b)$, lấy trị tuyệt đối và dùng $\lvert\cos c\rvert \le 1$.
10. $\dfrac{f(2)-f(1)}{g(2)-g(1)} = \dfrac{7}{3}$ và $\dfrac{f\'(c)}{g\'(c)} = \dfrac{3c^2}{2c} = \dfrac{3c}{2}$, suy ra $c = \dfrac{14}{9} \in (1, 2)$.
11. Đặt $h(x) = e^x - 1 - 2x$. $h(0) = 0$; $h(1) = e - 3 < 0$, $h(2) = e^2 - 5 > 0$ nên có thêm ít nhất một nghiệm trong $(1, 2)$. Nếu có từ $3$ nghiệm trở lên, định lý Rolle suy ra $h\'(x) = e^x - 2 = 0$ có ít nhất $2$ nghiệm, vô lý.
12. Với $x \ne y$, theo Lagrange tồn tại $c$ giữa $x$ và $y$ sao cho $\lvert f(x) - f(y)\rvert = \lvert f\'(c)\rvert\,\lvert x - y\rvert \le M\lvert x - y\rvert$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Fermat: cực trị tại điểm trong và khả vi thì $f\'=0$.
- Rolle: $f(a)=f(b)$ thì có $c$ với $f\'(c)=0$. Lagrange: $f(b)-f(a)=f\'(c)(b-a)$. Cauchy: $\dfrac{f(b)-f(a)}{g(b)-g(a)}=\dfrac{f\'(c)}{g\'(c)}$.
- Hệ quả: $f\'=0$ thì hằng; $f\'>0$ thì tăng ngặt; $\lvert f\'\rvert\le K$ thì $\lvert f(x)-f(y)\rvert\le K\lvert x-y\rvert$.
- Chứng minh bất đẳng thức: áp dụng Lagrange rồi chặn $f\'(c)$.
</div>
