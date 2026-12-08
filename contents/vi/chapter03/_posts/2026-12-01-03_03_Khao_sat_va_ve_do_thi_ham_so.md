---
layout: post
title: "Khảo sát và vẽ đồ thị hàm số"
chapter: '03'
order: 3
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Quy trình khảo sát đầy đủ: miền xác định, tiệm cận đứng, ngang, xiên, bảng biến thiên, lồi lõm, điểm uốn; áp dụng cho thế năng Lennard-Jones và đường cong logistic."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tìm tiệm cận xiên $y=ax+b$ bằng hai giới hạn;
- khảo sát đầy đủ một hàm và vẽ đồ thị đúng dáng mà không cần máy;
- đọc thông tin vật lý từ đồ thị: vị trí cân bằng, năng lượng liên kết, điểm tăng trưởng nhanh nhất.

</div>

## Vì sao cần bài này

Phần mềm vẽ đồ thị chỉ vẽ trong khung bạn chọn. Đồ thị của $f(x)=\dfrac{x^2}{x-1}$ trên $[-100,100]$ trông như hai đường thẳng; trên $[0{,}9;1{,}1]$ trông như hai cột thẳng đứng. Cả hai đều không cho thấy cực trị ở đâu. Khảo sát bằng đạo hàm cho biết trước những điểm quan trọng, để chọn khung nhìn đúng và hiểu đồ thị đang nói gì.

## Tiệm cận xiên

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tiệm cận xiên).** Đường thẳng $y=ax+b$ là *tiệm cận xiên* của đồ thị $f$ khi $x\to+\infty$ nếu $\lim_{x\to+\infty}\big(f(x)-ax-b\big)=0$. Tương tự với $x\to-\infty$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $y=ax+b$ là tiệm cận xiên khi $x\to+\infty$ khi và chỉ khi

$$a=\lim_{x\to+\infty}\frac{f(x)}x,\qquad b=\lim_{x\to+\infty}\big(f(x)-ax\big)$$

và cả hai giới hạn hữu hạn.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $f(x)-ax-b\to0$ thì chia cho $x$: $\dfrac{f(x)}x-a-\dfrac bx\to0$, nên $\dfrac{f(x)}x\to a$; và $f(x)-ax\to b$. Ngược lại, nếu hai giới hạn tồn tại thì $f(x)-ax-b\to b-b=0$.
</div>

## Quy trình khảo sát

1. Miền xác định, tính chẵn lẻ, tuần hoàn (nếu có), giao với các trục.
2. Tiệm cận đứng (tại điểm biên của miền xác định), tiệm cận ngang hoặc xiên.
3. $f\'$: khoảng tăng giảm, cực trị. Lập bảng biến thiên.
4. $f\'\'$: khoảng lồi lõm, điểm uốn.
5. Tính vài giá trị, vẽ tiệm cận trước, rồi vẽ đồ thị theo bảng.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Khảo sát $f(x)=\dfrac{x^2}{x-1}$.

*Miền xác định:* $x\ne1$. Giao trục: $(0,0)$.

*Tiệm cận:* $x\to1^\pm$ cho $f\to\pm\infty$, nên $x=1$ là tiệm cận đứng. Chia đa thức: $f(x)=x+1+\dfrac1{x-1}$, nên $y=x+1$ là tiệm cận xiên ở cả hai phía (Định lý 1 cho $a=1$, $b=1$).

*Đạo hàm:* $f\'(x)=1-\dfrac1{(x-1)^2}=\dfrac{x(x-2)}{(x-1)^2}$.

| $x$ | $(-\infty,0)$ | $0$ | $(0,1)$ | $1$ | $(1,2)$ | $2$ | $(2,\infty)$ |
|---|---|---|---|---|---|---|---|
| $f\'$ | $+$ | $0$ | $-$ | không xđ | $-$ | $0$ | $+$ |
| $f$ | tăng | CĐ $0$ | giảm | | giảm | CT $4$ | tăng |

*Lồi lõm:* $f\'\'(x)=\dfrac2{(x-1)^3}$: lõm khi $x<1$, lồi khi $x>1$. Không có điểm uốn ($x=1$ không thuộc miền xác định).

Đồ thị có hai nhánh: nhánh trái nằm dưới tiệm cận xiên, đạt đỉnh $(0,0)$; nhánh phải nằm trên, đáy tại $(2,4)$. Chú ý cực đại $0$ nhỏ hơn cực tiểu $4$: cực trị địa phương không so sánh được giữa hai nhánh.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Khảo sát $f(x)=xe^{-x^2/2}$.

Hàm lẻ, xác định trên $\mathbb{R}$, $f(x)\to0$ khi $x\to\pm\infty$ (tiệm cận ngang $y=0$).

$f\'(x)=(1-x^2)e^{-x^2/2}$: tăng trên $(-1,1)$, giảm ngoài đoạn đó. Cực đại $f(1)=e^{-1/2}\approx0{,}607$, cực tiểu $f(-1)\approx-0{,}607$.

$f\'\'(x)=(x^3-3x)e^{-x^2/2}=x(x^2-3)e^{-x^2/2}$: đổi dấu tại $0$, $\pm\sqrt3$. Ba điểm uốn: $(0,0)$ và $(\pm\sqrt3,\pm\sqrt3e^{-3/2})\approx(\pm1{,}732;\ \pm0{,}386)$.
</div>

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter03/curve-sketch.html" title="Bảng biến thiên và đồ thị" description="Kéo k để cực trị xuất hiện hay biến mất; bảng biến thiên cập nhật theo." height="760px" %}

## Ứng dụng

**Vật lý: thế năng Lennard-Jones.** Lực giữa hai nguyên tử khí hiếm được mô tả bởi thế năng $V(r)=4\varepsilon\left[\left(\tfrac\sigma r\right)^{12}-\left(\tfrac\sigma r\right)^6\right]$, $r>0$. Khảo sát nhanh: $V\to+\infty$ khi $r\to0^+$ (đẩy mạnh), $V\to0^-$ khi $r\to\infty$. $V\'(r)=\dfrac{4\varepsilon}{r}\left[-12\left(\tfrac\sigma r\right)^{12}+6\left(\tfrac\sigma r\right)^6\right]=0$ khi $\left(\tfrac\sigma r\right)^6=\tfrac12$, tức $r^*=2^{1/6}\sigma\approx1{,}122\sigma$. Tại đó $V(r^*)=4\varepsilon\left(\tfrac14-\tfrac12\right)=-\varepsilon$. Đồ thị cho ngay khoảng cách cân bằng $r^*$ và năng lượng liên kết $\varepsilon$.

**Kinh tế: đường cong logistic.** Số người dùng một sản phẩm mới thường theo $P(t)=\dfrac{K}{1+Ae^{-rt}}$. Ta có $P\'=rP\left(1-\tfrac PK\right)>0$ và $P\'\'=rP\'\left(1-\tfrac{2P}K\right)$. Điểm uốn tại $P=\tfrac K2$: khi đạt một nửa thị trường, tốc độ tăng lớn nhất, sau đó chậm dần. Doanh nghiệp dùng điểm uốn để đoán quy mô thị trường $K$ từ dữ liệu nửa đầu.

## Bài tập

**Mức cơ bản.**

1. Tìm các tiệm cận của $f(x)=\dfrac{2x^2+3x}{x+1}$.
2. Lập bảng biến thiên của $f(x)=x^3-3x+2$.

<details markdown="1">
<summary>Đáp án</summary>

1. Tiệm cận đứng $x=-1$; $f=2x+1-\dfrac1{x+1}$, tiệm cận xiên $y=2x+1$.
2. $f\'=3(x^2-1)$. Tăng trên $(-\infty,-1)$, giảm trên $(-1,1)$, tăng trên $(1,\infty)$. CĐ $f(-1)=4$, CT $f(1)=0$.

</details>

**Mức vận dụng.**

3. Khảo sát $f(x)=\dfrac{\ln x}{x}$.
4. Tìm tiệm cận xiên của $f(x)=\sqrt{x^2+2x}$ khi $x\to+\infty$ và $x\to-\infty$.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. Miền $x>0$. $x\to0^+$: $f\to-\infty$ (tiệm cận đứng $x=0$). $x\to\infty$: $f\to0$. $f\'=\dfrac{1-\ln x}{x^2}$: CĐ $\tfrac1e$ tại $x=e$. $f\'\'=\dfrac{2\ln x-3}{x^3}$: điểm uốn tại $x=e^{3/2}$.
4. $x\to+\infty$: $y=x+1$. $x\to-\infty$: $a=\lim\tfrac{f}{x}=-1$, $b=\lim(f+x)=-1$, nên $y=-x-1$.
{: start="3"}

</details>

**Mức nâng cao.**

5. Khảo sát $f(x)=x^x$ trên $(0,\infty)$, kể cả giới hạn khi $x\to0^+$.
6. Chứng minh đồ thị một đa thức bậc ba luôn có đúng một điểm uốn, và đồ thị đối xứng qua điểm đó.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $x^x\to1$ khi $x\to0^+$ (bài 02_06). CT tại $x=\tfrac1e$, giá trị $e^{-1/e}\approx0{,}692$. $f\'\'=x^x\left[(\ln x+1)^2+\tfrac1x\right]>0$: lồi trên toàn miền.
6. $f\'\'=6ax+2b$ có đúng một nghiệm $x_0=-\tfrac b{3a}$. Dịch gốc về $(x_0,f(x_0))$, đa thức mới không còn hạng tử bậc hai nên có dạng $aX^3+pX$, là hàm lẻ.
{: start="5"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

7. Tìm tất cả các tiệm cận của $f(x) = \dfrac{x^3}{x^2 - 1}$.
8. Tìm tất cả các tiệm cận của $f(x) = \sqrt{x^2 - 2x + 5}$.
9. Khảo sát tính đơn điệu, cực trị, tiệm cận và độ lồi của $f(x) = x + \dfrac{4}{x}$.
10. Khảo sát cực trị, tiệm cận và điểm uốn của $f(x) = x^2 e^{-x^2}$.
11. Tìm $m$ để tiệm cận xiên của đồ thị $y = \dfrac{x^2 + mx + 1}{x - 1}$ đi qua điểm $(2, 5)$.
12. Dựa vào khảo sát hàm $f(x) = x^3 - 3x$, biện luận theo $m$ số nghiệm thực của phương trình $x^3 - 3x = m$.
{: start="7"}

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

7. Tiệm cận đứng $x = 1$ và $x = -1$. Viết $f(x) = x + \dfrac{x}{x^2 - 1}$ cho tiệm cận xiên $y = x$ khi $x \to \pm\infty$.
8. Không có tiệm cận đứng. $f(x) = \sqrt{(x - 1)^2 + 4}$: tiệm cận xiên $y = x - 1$ khi $x \to +\infty$ và $y = -x + 1$ khi $x \to -\infty$.
9. Tiệm cận đứng $x = 0$, tiệm cận xiên $y = x$. $f\'(x) = 1 - \tfrac{4}{x^2}$: cực đại $-4$ tại $x = -2$, cực tiểu $4$ tại $x = 2$. $f\'\'(x) = \tfrac{8}{x^3}$: lõm trên $(-\infty, 0)$, lồi trên $(0, +\infty)$.
10. Hàm chẵn, tiệm cận ngang $y = 0$. $f\'(x) = 2x(1 - x^2)e^{-x^2}$: cực tiểu $0$ tại $0$, cực đại $e^{-1}$ tại $\pm 1$. $f\'\'(x) = 2(2x^4 - 5x^2 + 1)e^{-x^2}$ cho $4$ điểm uốn tại $x = \pm\sqrt{\tfrac{5 \pm \sqrt{17}}{4}}$.
11. Chia đa thức: $y = x + (m + 1) + \dfrac{m + 2}{x - 1}$, tiệm cận xiên $y = x + m + 1$. Đi qua $(2, 5)$ nên $5 = 2 + m + 1 \implies m = 2$.
12. Cực đại $f(-1) = 2$, cực tiểu $f(1) = -2$. Nếu $\lvert m\rvert > 2$: $1$ nghiệm; $\lvert m\rvert = 2$: $2$ nghiệm; $\lvert m\rvert < 2$: $3$ nghiệm.
{: start="7"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tiệm cận xiên: $a=\lim\tfrac{f(x)}x$, $b=\lim(f(x)-ax)$.
- Quy trình: miền xác định và tiệm cận, rồi $f\'$ (bảng biến thiên), rồi $f\'\'$ (lồi lõm, điểm uốn), cuối cùng vẽ.
- Đồ thị cho đọc trực tiếp các đại lượng ý nghĩa: điểm cân bằng là cực tiểu thế năng, điểm tăng nhanh nhất là điểm uốn.
</div>
