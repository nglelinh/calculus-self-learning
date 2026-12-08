---
layout: post
title: "Hàm lồi, lõm và điểm uốn"
chapter: '03'
order: 2
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Định nghĩa hàm lồi bằng dây cung, dấu hiệu f'' ≥ 0, điểm uốn, bất đẳng thức Jensen và hệ quả AM–GM; hàm mất mát lồi và tâm lý ngại rủi ro."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định nghĩa hàm lồi, lõm bằng dây cung;
- chứng minh $f\'\'\ge0$ trên khoảng thì $f$ lồi, và dùng nó để tìm khoảng lồi, lõm, điểm uốn;
- phát biểu bất đẳng thức Jensen và suy ra bất đẳng thức AM–GM;
- giải thích vì sao hàm mất mát lồi dễ tối ưu và vì sao hàm lõm mô tả người ngại rủi ro.

</div>

## Vì sao cần bài này

Một người có 100 triệu đồng được mời chơi: tung đồng xu, sấp thì còn 50 triệu, ngửa thì có 150 triệu. Kỳ vọng vẫn là 100 triệu, nhưng đa số từ chối. Kinh tế học giải thích bằng *độ thoả dụng* $u(w)=\ln w$, một hàm lõm: mất 50 triệu đau hơn được 50 triệu sướng. Độ cong của đồ thị, đo bằng $f\'\'$, là nội dung của bài này.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm lồi, hàm lõm).** Hàm $f$ *lồi* trên khoảng $I$ nếu với mọi $x,y\in I$ và $t\in[0,1]$,

$$f\big(tx+(1-t)y\big)\le t f(x)+(1-t)f(y).$$

Nghĩa là dây cung nối hai điểm trên đồ thị nằm phía trên đồ thị. $f$ *lõm* nếu $-f$ lồi (bất đẳng thức đổi chiều).
</div>

Lưu ý thuật ngữ: một số sách phổ thông gọi ngược lại (lồi là "lồi lên"). Trong khoá này, *lồi* theo nghĩa của Định nghĩa 1, giống tối ưu hoá và học máy: $x^2$, $e^x$ là hàm lồi.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Cho $f$ khả vi hai lần trên khoảng $I$. Nếu $f\'\'\ge0$ trên $I$ thì $f$ lồi; nếu $f\'\'\le0$ thì $f$ lõm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Lấy $x<z<y$ trong $I$, $z=tx+(1-t)y$. Theo Lagrange, có $\xi_1\in(x,z)$, $\xi_2\in(z,y)$ với

$$\frac{f(z)-f(x)}{z-x}=f'(\xi_1),\qquad\frac{f(y)-f(z)}{y-z}=f'(\xi_2).$$

Vì $f\'\'\ge0$ nên $f\'$ tăng, $f\'(\xi_1)\le f\'(\xi_2)$. Bất đẳng thức hệ số góc $\dfrac{f(z)-f(x)}{z-x}\le\dfrac{f(y)-f(z)}{y-z}$, sau khi nhân chéo với $z-x=(1-t)(y-x)$ và $y-z=t(y-x)$, thành $f(z)\le tf(x)+(1-t)f(y)$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Điểm uốn).** Điểm $c$ mà $f$ liên tục tại đó và đổi từ lồi sang lõm (hoặc ngược lại) khi qua $c$ là *điểm uốn*. Nếu $f\'\'(c)$ tồn tại tại điểm uốn thì $f\'\'(c)=0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f(x)=x^4-4x^3$. $f\'\'(x)=12x^2-24x=12x(x-2)$.

| $x$ | $(-\infty,0)$ | $(0,2)$ | $(2,\infty)$ |
|---|---|---|---|
| $f\'\'$ | $+$ | $-$ | $+$ |
| $f$ | lồi | lõm | lồi |

Điểm uốn $(0,0)$ và $(2,-16)$. Chú ý $f\'\'(c)=0$ chưa đủ: $x^4$ có $f\'\'(0)=0$ nhưng lồi trên cả $\mathbb{R}$, không có điểm uốn.
</div>

## Bất đẳng thức Jensen

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Jensen).** Nếu $f$ lồi trên $I$, $x_1,\dots,x_n\in I$ và $\lambda_i\ge0$ với $\lambda_1+\dots+\lambda_n=1$, thì

$$f\Big(\sum_{i=1}^n\lambda_ix_i\Big)\le\sum_{i=1}^n\lambda_if(x_i).$$

Với $f$ lõm, bất đẳng thức đổi chiều.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Quy nạp theo $n$. Với $n=2$ là Định nghĩa 1. Giả sử đúng với $n$, xét $n+1$ điểm với $\lambda_{n+1}<1$. Đặt $s=1-\lambda_{n+1}=\lambda_1+\dots+\lambda_n$ và $y=\sum_{i\le n}\tfrac{\lambda_i}{s}x_i\in I$. Khi đó $\sum_{i\le n+1}\lambda_ix_i=sy+\lambda_{n+1}x_{n+1}$, và

$$f(sy+\lambda_{n+1}x_{n+1})\le sf(y)+\lambda_{n+1}f(x_{n+1})\le s\sum_{i\le n}\tfrac{\lambda_i}{s}f(x_i)+\lambda_{n+1}f(x_{n+1}).$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (AM–GM).** $\ln$ lõm vì $(\ln x)\'\'=-\tfrac1{x^2}<0$. Theo Jensen với $\lambda_i=\tfrac1n$:

$$\ln\frac{x_1+\dots+x_n}n\ge\frac{\ln x_1+\dots+\ln x_n}n=\ln\sqrt[n]{x_1\cdots x_n}.$$

Vì $\ln$ tăng: $\dfrac{x_1+\dots+x_n}n\ge\sqrt[n]{x_1\cdots x_n}$. Với $2,8$: trung bình cộng $5\ge$ trung bình nhân $4$.
</div>

## Video ngắn

{% include reel.html src="convexity-chord-jensen.mp4" caption="Dây cung nằm trên đồ thị là hàm lồi: dấu của f″, điểm uốn của x³ − 3x² + 2, x⁴ không có điểm uốn, tiếp tuyến dưới đồ thị, Jensen và AM–GM, người ngại rủi ro và hàm mất mát lồi (video không lời, 3 phút 16 giây)." %}

## Ứng dụng

**Kinh tế: ngại rủi ro.** Với $u(w)=\ln w$, trò chơi đầu bài cho độ thoả dụng kỳ vọng $\tfrac12\ln50+\tfrac12\ln150=\ln\sqrt{7500}\approx\ln86{,}6$, nhỏ hơn $\ln100$. Theo Jensen, điều này đúng với mọi hàm lõm. Người chơi coi trò chơi tương đương với chắc chắn có 86,6 triệu, nên sẵn sàng trả tới 13,4 triệu phí bảo hiểm để tránh rủi ro.

**Học máy: hàm mất mát lồi.** Hàm mất mát bình phương $L(w)=\sum_i(y_i-wx_i)^2$ có $L\'\'=2\sum x_i^2\ge0$, nên lồi. Với hàm lồi khả vi, mọi điểm có $L\'=0$ đều là cực tiểu toàn cục (bài tập 6). Đó là lý do hồi quy tuyến tính và hồi quy logistic luôn có lời giải tốt nhất tìm được bằng gradient descent, còn mạng nơ-ron sâu (không lồi) thì không có bảo đảm này.

## Bài tập

**Mức cơ bản.**

1. Tìm khoảng lồi, lõm và điểm uốn của $f(x)=x^3-6x^2+5$.
2. Hàm $f(x)=e^{-x^2}$ lồi trên khoảng nào?

<details markdown="1">
<summary>Đáp án</summary>

1. $f\'\'=6x-12$. Lõm trên $(-\infty,2)$, lồi trên $(2,\infty)$, điểm uốn $(2,-11)$.
2. $f\'\'=(4x^2-2)e^{-x^2}\ge0$ khi $\lvert x\rvert\ge\tfrac1{\sqrt2}$. Lồi trên $(-\infty,-\tfrac1{\sqrt2})$ và $(\tfrac1{\sqrt2},\infty)$.

</details>

**Mức vận dụng.**

3. Dùng Jensen cho $f(x)=x^2$ chứng minh $\left(\dfrac{a+b+c}3\right)^2\le\dfrac{a^2+b^2+c^2}3$.
4. Chứng minh hàm sigmoid $\sigma$ lồi trên $(-\infty,0)$ và lõm trên $(0,\infty)$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $x^2$ lồi; áp dụng Jensen với $\lambda_i=\tfrac13$.
4. $\sigma\'\'=\sigma(1-\sigma)(1-2\sigma)$. Dấu của $1-2\sigma$: dương khi $x<0$ ($\sigma<\tfrac12$), âm khi $x>0$. Điểm uốn $(0,\tfrac12)$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Chứng minh: hàm lồi khả vi nằm trên mọi tiếp tuyến của nó, $f(y)\ge f(x)+f\'(x)(y-x)$.
6. Suy ra từ bài 5: nếu $f$ lồi khả vi và $f\'(x^*)=0$ thì $x^*$ là cực tiểu toàn cục.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Từ định nghĩa: $\dfrac{f(x+t(y-x))-f(x)}{t}\le f(y)-f(x)$ với $t\in(0,1]$; cho $t\to0^+$.
6. Đặt $x=x^*$ vào bài 5: $f(y)\ge f(x^*)$ với mọi $y$.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm khoảng lồi, lõm và điểm uốn của hàm số $f(x) = \ln(x^2 + 1)$.
8. Tìm khoảng lồi, lõm và điểm uốn của hàm số $f(x) = x e^{-x}$.
9. Tìm $a, b$ để đồ thị hàm số $y = x^3 + ax^2 + bx$ có điểm uốn tại $(1, -2)$.
10. Dùng bất đẳng thức Jensen chứng minh $\sqrt{ab} \le \dfrac{a + b}{2}$ với $a, b > 0$.
11. Chứng minh với mọi $x, y \in \left(0, \dfrac{\pi}{2}\right)$, $\dfrac{\sin x + \sin y}{2} \le \sin\left(\dfrac{x + y}{2}\right)$.
12. Cho $f(x) = x^4 - 4x^3 + 6x^2$. Giải thích vì sao $f\'\'(x) = 0$ có nghiệm nhưng đồ thị $f$ không có điểm uốn.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. $f\'\'(x) = \dfrac{2(1 - x^2)}{(x^2 + 1)^2}$: lồi trên $(-1, 1)$, lõm trên $(-\infty, -1)$ và $(1, +\infty)$; điểm uốn $(-1, \ln 2)$ và $(1, \ln 2)$.
8. $f\'\'(x) = (x - 2)e^{-x}$: lõm trên $(-\infty, 2)$, lồi trên $(2, +\infty)$, điểm uốn $(2, 2e^{-2})$.
9. $y\'\'(1) = 6 + 2a = 0 \implies a = -3$. Điểm $(1, -2)$ thuộc đồ thị: $1 - 3 + b = -2 \implies b = 0$.
10. Hàm $f(x) = -\ln x$ lồi trên $(0, +\infty)$ vì $f\'\'(x) = \tfrac{1}{x^2} > 0$. Áp dụng Jensen với $\lambda_1 = \lambda_2 = \tfrac{1}{2}$: $-\ln\tfrac{a+b}{2} \le -\tfrac{\ln a + \ln b}{2} = -\ln\sqrt{ab}$.
11. Trên $(0, \tfrac{\pi}{2})$, $(\sin x)\'\' = -\sin x < 0$ nên $\sin x$ là hàm lõm; áp dụng bất đẳng thức Jensen cho hàm lõm.
12. $f\'\'(x) = 12(x - 1)^2 \ge 0$ với mọi $x \in \mathbb{R}$. Tại $x = 1$ đạo hàm cấp hai bằng $0$ nhưng không đổi dấu, nên không phải điểm uốn.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Lồi: dây cung nằm trên đồ thị. $f\'\'\ge0$ thì lồi, $f\'\'\le0$ thì lõm.
- Điểm uốn: nơi đổi chiều lồi lõm; tại đó $f\'\'=0$ nếu tồn tại, nhưng $f\'\'=0$ chưa đủ.
- Jensen: $f(\sum\lambda_ix_i)\le\sum\lambda_if(x_i)$ với $f$ lồi. Hệ quả: AM–GM từ tính lõm của $\ln$.
- Hàm lồi khả vi: điểm dừng là cực tiểu toàn cục, nền tảng của tối ưu lồi.
</div>
