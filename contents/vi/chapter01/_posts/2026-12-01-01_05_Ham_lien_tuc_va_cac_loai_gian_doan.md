---
layout: post
title: "Hàm liên tục và các loại gián đoạn"
chapter: '01'
order: 5
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Liên tục tại một điểm, liên tục một phía, tính liên tục của tổng, tích, hàm hợp và hàm sơ cấp; phân loại điểm gián đoạn khử được, loại một và loại hai."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra hàm có liên tục tại một điểm bằng ba điều kiện;
- dùng tính liên tục của hàm sơ cấp và hàm hợp để tính giới hạn bằng cách thay số;
- tìm tham số để hàm cho bởi nhiều công thức liên tục;
- phân loại điểm gián đoạn: khử được, loại một (bước nhảy), loại hai.

</div>

## Vì sao cần bài này

Giả sử giá điện tính bậc thang: 50 kWh đầu giá 2000 đ/kWh, phần vượt quá 50 kWh giá 2100 đ/kWh (số liệu minh hoạ). Tiền điện theo số kWh là

$$
T(x)=\begin{cases}2000x, & 0\le x\le50,\\ 100\,000+2100(x-50), & x>50.\end{cases}
$$

Dùng 49,9 kWh hay 50,1 kWh thì tiền điện chỉ chênh vài trăm đồng: $T$ không có bước nhảy, $T$ *liên tục*. Nhưng giá của kWh tiếp theo thì nhảy từ 2000 lên 2100 tại $x=50$. Phân biệt hai loại hành vi này là nội dung của bài.

## Liên tục tại một điểm

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Liên tục).** Hàm $f$ *liên tục tại* $a$ nếu ba điều kiện cùng thoả:

1. $f(a)$ xác định;
2. $\lim_{x\to a}f(x)$ tồn tại;
3. $\lim_{x\to a}f(x)=f(a)$.

Dạng ε–δ: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-f(a)\rvert<\varepsilon$. Hàm *liên tục phải* tại $a$ nếu $\lim_{x\to a^+}f(x)=f(a)$, *liên tục trái* nếu $\lim_{x\to a^-}f(x)=f(a)$. Hàm liên tục trên khoảng nếu liên tục tại mọi điểm của khoảng (tại đầu mút đoạn thì xét liên tục một phía).
</div>

So với định nghĩa giới hạn, chỉ khác ở chỗ $L$ được thay bằng $f(a)$ và không còn điều kiện $x\ne a$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phép toán với hàm liên tục).** Nếu $f,g$ liên tục tại $a$ thì $f\pm g$, $fg$ liên tục tại $a$, và $f/g$ liên tục tại $a$ nếu $g(a)\ne0$.
</div>

Định lý 1 suy ra ngay từ quy tắc tính giới hạn (bài 01_03).

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hàm hợp).** Nếu $g$ liên tục tại $a$ và $f$ liên tục tại $g(a)$ thì $f\circ g$ liên tục tại $a$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho $\varepsilon>0$. Vì $f$ liên tục tại $b=g(a)$, có $\eta>0$ để $\lvert y-b\rvert<\eta\Rightarrow\lvert f(y)-f(b)\rvert<\varepsilon$. Vì $g$ liên tục tại $a$, với chính $\eta$ đó có $\delta>0$ để $\lvert x-a\rvert<\delta\Rightarrow\lvert g(x)-b\rvert<\eta$. Ghép lại: $\lvert x-a\rvert<\delta\Rightarrow\lvert f(g(x))-f(g(a))\rvert<\varepsilon$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Mọi hàm sơ cấp liên tục tại mọi điểm thuộc miền xác định của nó.
</div>

Ta chấp nhận Định lý 3 không chứng minh đầy đủ: với $\sin$, dùng $\lvert\sin x-\sin a\rvert=2\left\lvert\cos\tfrac{x+a}2\sin\tfrac{x-a}2\right\rvert\le\lvert x-a\rvert$; với $e^x$ và $\ln$, dùng tính đơn điệu; các hàm còn lại có được bằng Định lý 1, 2 và việc hàm ngược của hàm liên tục đơn điệu cũng liên tục.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\lim_{x\to0}\sqrt{\dfrac{\sin x}{x}+3}$.

Hàm $u\mapsto\sqrt{u+3}$ liên tục tại $u=1$, và $\tfrac{\sin x}x\to1$. Theo lập luận của Định lý 2, giới hạn bằng $\sqrt{1+3}=2$. Đây là quy tắc "đưa giới hạn vào trong hàm liên tục" đã dùng ở bài 01_04 với $\ln$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tìm $a$ để hàm sau liên tục trên $\mathbb{R}$:

$$f(x)=\begin{cases}\dfrac{x^2-4}{x-2}, & x\ne2,\\ a, & x=2.\end{cases}$$

Với $x\ne2$, $f(x)=x+2$ liên tục. Tại $x=2$: $\lim_{x\to2}f(x)=4$. Cần $a=f(2)=4$.

Tương tự, tiền điện $T$ ở đầu bài liên tục tại $50$ vì $\lim_{x\to50^-}T=2000\cdot50=100\,000$ và $\lim_{x\to50^+}T=100\,000+0=100\,000=T(50)$.
</div>

## Phân loại điểm gián đoạn

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Các loại gián đoạn).** Giả sử $f$ không liên tục tại $a$ (nhưng xác định ở gần $a$).

- $a$ là điểm gián đoạn *khử được* nếu $\lim_{x\to a}f(x)$ tồn tại (hữu hạn) nhưng khác $f(a)$ hoặc $f(a)$ không xác định.
- $a$ là điểm gián đoạn *loại một* nếu hai giới hạn một phía tồn tại hữu hạn nhưng khác nhau. Hiệu $f(a^+)-f(a^-)$ là *bước nhảy*.
- Các trường hợp còn lại (ít nhất một giới hạn một phía không tồn tại hoặc vô hạn) là gián đoạn *loại hai*.
</div>

Một số sách gộp điểm khử được vào loại một, vì ở đó hai giới hạn một phía cũng tồn tại hữu hạn.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Phân loại điểm gián đoạn tại $x=0$.

1. $f(x)=\dfrac{\sin x}x$: giới hạn bằng 1, $f(0)$ không xác định. Khử được: đặt $f(0)=1$ thì hàm liên tục.
2. $f(x)=\dfrac{\lvert x\rvert}x$: $f(0^+)=1$, $f(0^-)=-1$. Loại một, bước nhảy 2.
3. $f(x)=\dfrac1x$: $f(0^+)=+\infty$. Loại hai.
4. $f(x)=\sin\dfrac1x$: không có giới hạn một phía nào (dao động). Loại hai.
5. $f(x)=\lfloor x\rfloor$ (phần nguyên) tại mọi số nguyên $n$: $f(n^-)=n-1$, $f(n^+)=n=f(n)$. Loại một, liên tục phải.
</div>

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta.html" title="Liên tục theo ε–δ" description="Chọn hàm bậc thang để thấy tại điểm gián đoạn không có δ nào." height="760px" %}

## Ứng dụng

**Kinh tế: biểu giá bậc thang.** Tiền điện $T(x)$ liên tục, nhưng giá biên (giá của kWh tiếp theo) có gián đoạn loại một tại 50 kWh, bước nhảy 100 đ/kWh. Ngược lại, nếu biểu giá tính *toàn bộ* lượng điện theo giá của bậc cao nhất đạt tới, thì $T$ nhảy từ $100\,000$ lên $50\cdot2100=105\,000$ ngay sau 50 kWh. Khi đó dùng thêm $0{,}1$ kWh làm tiền điện tăng gần 5000 đ. Tính liên tục của $T$ là thứ làm biểu giá bậc thang công bằng.

**Học máy: vì sao bỏ hàm bậc thang.** Mạng nơ-ron đầu tiên (perceptron) dùng hàm kích hoạt bậc thang $H(x)=1$ khi $x\ge0$, $0$ khi $x<0$, có gián đoạn loại một tại 0. Thuật toán huấn luyện bằng gradient cần thay đổi nhỏ của trọng số gây thay đổi nhỏ của đầu ra, nên người ta thay $H$ bằng sigmoid liên tục (bài 00_03).

## Bài tập

**Mức cơ bản.**

1. Hàm $f(x)=\dfrac{x^2-x}{x}$ gián đoạn ở đâu, thuộc loại nào?
2. Tìm $a$ để $f(x)=\begin{cases}ax+1, & x<1\\\\ x^2+2, & x\ge1\end{cases}$ liên tục tại 1.

<details markdown="1">
<summary>Đáp án</summary>

1. Tại $x=0$, khử được (giới hạn bằng $-1$).
2. $a+1=3$, $a=2$.

</details>

**Mức vận dụng.**

3. Phân loại điểm gián đoạn của $f(x)=\dfrac{1}{1+e^{1/x}}$ tại $x=0$.
4. Tìm $a,b$ để $f(x)=\begin{cases}x+a, & x<0\\\\ \cos x, & 0\le x\le\pi\\\\ bx, & x>\pi\end{cases}$ liên tục trên $\mathbb{R}$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $x\to0^+$: $e^{1/x}\to\infty$, $f\to0$. $x\to0^-$: $e^{1/x}\to0$, $f\to1$. Loại một, bước nhảy $-1$.
4. Tại 0: $a=1$. Tại $\pi$: $b\pi=-1$, $b=-\tfrac1\pi$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh hàm Dirichlet $D(x)=1$ khi $x$ hữu tỉ, $0$ khi $x$ vô tỉ, gián đoạn tại mọi điểm.
6. Chứng minh $g(x)=x\,D(x)$ chỉ liên tục tại đúng một điểm.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Mọi khoảng đều chứa cả số hữu tỉ và vô tỉ. Chọn $\varepsilon=\tfrac12$: mọi $\delta$ đều có $x$ trong $(a-\delta,a+\delta)$ với $\lvert D(x)-D(a)\rvert=1$.
6. Tại 0: $\lvert g(x)\rvert\le\lvert x\rvert$, chọn $\delta=\varepsilon$. Tại $a\ne0$: các điểm hữu tỉ gần $a$ cho giá trị gần $a$, các điểm vô tỉ cho 0, nên không có giới hạn.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm $a, b$ để hàm $f(x) = \begin{cases} \dfrac{\sin ax}{x}, & x < 0 \\ 2, & x = 0 \\ b\cos x + 1, & x > 0 \end{cases}$ liên tục tại $x = 0$.
8. Tìm và phân loại tất cả các điểm gián đoạn của hàm số $f(x) = \dfrac{x - 2}{x^2 - 4}$.
9. Phân loại điểm gián đoạn tại $x = 0$ của hàm số $f(x) = \arctan\dfrac{1}{x}$.
10. Cho $f(x) = x\left\lfloor\dfrac{1}{x}\right\rfloor$ với $x \ne 0$ ($\lfloor u\rfloor$ là phần nguyên của $u$). Tìm $\lim_{x\to 0} f(x)$ và cho biết có thể bổ sung giá trị $f(0)$ để $f$ liên tục tại $0$ không.
11. Hàm $f(x) = \sin\dfrac{1}{x}$ ($x \ne 0$), $f(0) = 0$ có điểm gián đoạn thuộc loại nào tại $x = 0$? Giải thích.
12. Chứng minh: nếu $f$ liên tục tại $a$ thì $\lvert f\rvert$ liên tục tại $a$. Cho phản ví dụ chứng tỏ điều ngược lại sai.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $\lim_{x\to 0^-} f(x) = a$, $f(0) = 2$, $\lim_{x\to 0^+} f(x) = b + 1$. Cần $a = 2$ và $b = 1$.
8. Tại $x = 2$: $\lim_{x\to 2} f(x) = \tfrac{1}{4}$ (gián đoạn khử được). Tại $x = -2$: $\lim_{x\to -2^\pm} f(x) = \mp\infty$ (gián đoạn loại hai).
9. $\lim_{x\to 0^+} f(x) = \tfrac{\pi}{2}$, $\lim_{x\to 0^-} f(x) = -\tfrac{\pi}{2}$: gián đoạn loại một (nhảy), bước nhảy bằng $\pi$.
10. Từ $\tfrac{1}{x} - 1 < \lfloor \tfrac{1}{x}\rfloor \le \tfrac{1}{x}$ suy ra $1 - x < f(x) \le 1$ (khi $x > 0$) và $1 \le f(x) < 1 - x$ (khi $x < 0$). Theo định lý kẹp, $\lim_{x\to 0} f(x) = 1$, nên đặt $f(0) = 1$ thì $f$ liên tục tại $0$.
11. Gián đoạn loại hai, vì cả hai giới hạn một phía khi $x \to 0^\pm$ đều không tồn tại (hàm dao động trong $[-1, 1]$).
12. $\big\lvert\lvert f(x)\rvert - \lvert f(a)\rvert\big\rvert \le \lvert f(x) - f(a)\rvert \to 0$. Ngược lại sai: xét $f(x) = 1$ ($x \ge 0$), $f(x) = -1$ ($x < 0$) thì $\lvert f\rvert \equiv 1$ liên tục tại $0$ nhưng $f$ gián đoạn tại $0$.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $f$ liên tục tại $a$: $f(a)$ xác định và $\lim_{x\to a}f(x)=f(a)$.
- Tổng, tích, thương (mẫu khác 0), hàm hợp của hàm liên tục là hàm liên tục. Hàm sơ cấp liên tục trên miền xác định, nên tính giới hạn bằng cách thay số.
- Gián đoạn khử được: có giới hạn nhưng khác $f(a)$. Loại một: hai giới hạn một phía hữu hạn và khác nhau. Loại hai: các trường hợp còn lại.
</div>
