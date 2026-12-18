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

**Mục tiêu học tập.** Sau bài này bạn có thể:

- giải thích được *vì sao* cần khảo sát hàm số bằng giải tích trước khi vẽ bằng phần mềm;
- tìm tiệm cận đứng, ngang và tiệm cận xiên $y = ax + b$ bằng hai giới hạn hoặc phép chia đa thức;
- thực hiện quy trình khảo sát đầy đủ một hàm số (bảng biến thiên, lồi lõm, điểm uốn) và phác họa đúng dáng đồ thị mà không cần máy tính;
- đọc được thông tin khoa học từ đồ thị: vị trí cân bằng, năng lượng liên kết (thế năng Lennard-Jones) và điểm tăng trưởng nhanh nhất (đường cong logistic).

</div>

## 1. Bài toán mở đầu: Bẫy khung nhìn của phần mềm vẽ đồ thị

Phần mềm vẽ đồ thị rất mạnh, nhưng nó chỉ vẽ trong đúng khung nhìn mà bạn chọn. Hãy thử nhìn đồ thị hàm $f(x) = \dfrac{x^2}{x-1}$ ở hai khung khác nhau:

| Khung nhìn | Hình ảnh hiển thị trên màn hình | Điều gì bị che khuất? |
|---|---|---|
| $[-100, 100] \times [-100, 100]$ | Trông giống hệt hai tia thẳng dính nhau | Hoàn toàn không thấy cực đại $(0,0)$, cực tiểu $(2,4)$ và khe tiệm cận đứng $x=1$ |
| $[0{,}9;\ 1{,}1] \times [-50, 50]$ | Trông như hai cột dựng đứng sát nhau | Không thấy tiệm cận xiên $y = x + 1$ và hai điểm cực trị |

**Câu hỏi:** Nếu máy tính có thể bị "mù" trước cấu trúc đồ thị khi chọn sai tỷ lệ, làm thế nào để ta biết trước mọi điểm đặc biệt (tiệm cận, đỉnh, đáy, điểm uốn) để chọn khung nhìn — hoặc tự tay vẽ chính xác dáng đồ thị?

Câu trả lời là **khảo sát hàm số**: dùng giới hạn, $f'$ và $f''$ để dựng "bộ khung xương" hoàn chỉnh của đồ thị trước khi đặt bút vẽ.

## 2. Trực giác hình học: Bốn lớp thông tin của một đồ thị

![Khảo sát đồ thị y = x + 1/x với tiệm cận đứng và tiệm cận xiên]({{ site.baseurl }}/img/chapter03/03_03_curve_sketching.svg)
*Đồ thị $f(x) = x + \frac{1}{x}$ kết hợp tiệm cận đứng $x = 0$, tiệm cận xiên $y = x$ và hai điểm cực trị $(1,2)$, $(-1,-2)$.*

Để hiểu toàn bộ hình dáng của $y = f(x)$, ta bóc tách đồ thị theo 4 lớp thông tin từ thô đến tinh:

1. **Khung biên và hành vi ở vô cực (Tiệm cận):** Những đường thẳng đóng vai trò "bức tường" không vượt qua (tiệm cận đứng) hoặc "đường ray dẫn hướng" mà đồ thị áp sát dần khi $x \to \pm\infty$ (tiệm cận ngang, tiệm cận xiên).
2. **Chiều lên xuống và đỉnh/đáy (Dấu $f'$):** Bảng biến thiên tóm tắt toàn bộ các khoảng tăng, giảm và vị trí các cực trị.
3. **Độ cong và điểm chuyển hướng (Dấu $f''$):** Cùng là đi lên, đồ thị có thể cong lên như cái bát ($f'' > 0$) hay cong xuống như mái vòm ($f'' < 0$), và chuyển nét tại các điểm uốn.
4. **Đối xứng và điểm tựa (Chẵn/lẻ, giao trục):** Hàm chẵn đối xứng qua trục $Oy$, hàm lẻ đối xứng qua gốc $O$, giúp giảm một nửa khối lượng khảo sát.


### Video ngắn: Khảo sát hàm số và tiệm cận đồ thị

{% include reel.html src="calc-0303-curve-sketching-asymptotes.mp4" caption="Khảo sát hàm số, tiệm cận đứng, tiệm cận xiên và điểm uốn." %}

{% include reel.html src="calc-0303-asymptotes-checklist.mp4" subtitle="calc-0303-asymptotes-checklist.vtt" caption="Quy trình chuẩn khảo sát hàm số, phân biệt tiệm cận đứng với lỗ hổng 0/0, tìm tiệm cận xiên bằng chia đa thức và 2 cái bẫy kinh điển (video có lời thuyết minh, khoảng 3 phút)." %}

## 3. Định nghĩa, Định lý và Quy trình chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tiệm cận xiên).** Đường thẳng $y = ax + b$ được gọi là *tiệm cận xiên* (slant asymptote) của đồ thị $f$ khi $x \to +\infty$ nếu:

$$\lim_{x \to +\infty} \big(f(x) - ax - b\big) = 0.$$

Tương tự cho trường hợp $x \to -\infty$. (Khi $a = 0$, ta thu được tiệm cận ngang $y = b$.)
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức tìm tiệm cận xiên).** Đường thẳng $y = ax + b$ là tiệm cận xiên của đồ thị $f$ khi $x \to +\infty$ khi và chỉ khi hai giới hạn sau tồn tại hữu hạn:

$$a = \lim_{x \to +\infty} \frac{f(x)}{x}, \qquad b = \lim_{x \to +\infty} \big(f(x) - ax\big).$$

Tương tự khi $x \to -\infty$.
</div>

**Quy trình khảo sát và vẽ đồ thị 5 bước:**
1. **Miền xác định và tính chất tổng quát:** Tìm tập xác định, xét tính chẵn lẻ, tuần hoàn (nếu có), tìm giao điểm với các trục tọa độ.
2. **Tiệm cận:** Tìm tiệm cận đứng (tại các điểm biên hoặc điểm gián đoạn loại 2 của miền xác định), tiệm cận ngang hoặc tiệm cận xiên khi $x \to \pm\infty$.
3. **Chiều biến thiên và cực trị ($f'$):** Tính $f'$, tìm điểm tới hạn, lập **bảng biến thiên** ghi rõ dấu $f'$, chiều mũi tên, cực trị và giới hạn ở các đầu mút/tiệm cận.
4. **Độ lồi lõm và điểm uốn ($f''$):** Tính $f''$, xét dấu để xác định khoảng lồi ($f'' > 0$), khoảng lõm ($f'' < 0$) và điểm uốn.
5. **Vẽ đồ thị:** Chấm vài điểm đặc biệt, vẽ các đường tiệm cận nét đứt trước, rồi uốn nét đồ thị bám theo bảng biến thiên và độ lồi lõm.

## 4. Bản chất toán học và chứng minh ("Tại sao lại thế?")

<div class="textbook-proof" markdown="1">
**Chứng minh Định lý 1.**
- *(Chiều thuận)* Nếu $\lim_{x \to +\infty} \big(f(x) - ax - b\big) = 0$, chia biểu thức trong dấu $\lim$ cho $x$ (vì $\frac{1}{x} \to 0$):
  $$\lim_{x \to +\infty} \left(\frac{f(x)}{x} - a - \frac{b}{x}\right) = 0 \implies \lim_{x \to +\infty} \frac{f(x)}{x} = a.$$
  Và hiển nhiên $\lim_{x \to +\infty} \big(f(x) - ax\big) = \lim_{x \to +\infty} \big[(f(x) - ax - b) + b\big] = b$.
- *(Chiều đảo)* Ngược lại, nếu $a = \lim_{x \to +\infty} \frac{f(x)}{x}$ và $b = \lim_{x \to +\infty} (f(x) - ax)$ hữu hạn thì $\lim_{x \to +\infty} (f(x) - ax - b) = b - b = 0$.
</div>

**Điểm cần lưu ý:**
- **Hai phía $\pm\infty$ có thể có hai tiệm cận khác nhau:** Với hàm phân thức hữu tỉ, tiệm cận xiên ở $+\infty$ và $-\infty$ là một. Nhưng với hàm chứa căn như $f(x) = \sqrt{x^2 + 2x}$, khi $x \to +\infty$ ta có $\sqrt{x^2} = x$ cho tiệm cận $y = x + 1$, còn khi $x \to -\infty$ thì $\sqrt{x^2} = -x$ lại cho tiệm cận $y = -x - 1$!
- **Cực đại địa phương có thể nhỏ hơn cực tiểu địa phương:** Ở các hàm có tiệm cận đứng chia đồ thị thành hai nhánh rời nhau (như $\frac{x^2}{x-1}$), đỉnh của nhánh trái có thể nằm thấp hơn hẳn đáy của nhánh phải.
- **Đồ thị *có thể* cắt tiệm cận ngang hoặc xiên:** Tiệm cận chỉ mô tả hành vi khi $x \to \pm\infty$, không cấm đồ thị cắt qua nó ở vùng hữu hạn (ví dụ $y = \frac{\sin x}{x}$ cắt tiệm cận ngang $y = 0$ vô số lần!).

## 5. Ví dụ minh họa và thí nghiệm khám phá

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hàm phân thức có tiệm cận xiên).** Khảo sát $f(x) = \dfrac{x^2}{x-1}$.

- *Miền xác định:* $x \ne 1$. Giao trục: $(0, 0)$.
- *Tiệm cận:* Khi $x \to 1^\pm$ thì $f(x) \to \pm\infty$, nên $x = 1$ là tiệm cận đứng. Chia đa thức:
  $$f(x) = x + 1 + \frac{1}{x-1},$$
  suy ra $\lim_{x \to \pm\infty} \big(f(x) - (x+1)\big) = 0$: đường thẳng $y = x + 1$ là tiệm cận xiên ở cả hai phía (Định lý 1 cũng cho $a = 1$, $b = 1$).
- *Đạo hàm & Bảng biến thiên:* $f'(x) = 1 - \dfrac{1}{(x-1)^2} = \dfrac{x(x-2)}{(x-1)^2}$.

| $x$ | $(-\infty,0)$ | $0$ | $(0,1)$ | $1$ | $(1,2)$ | $2$ | $(2,\infty)$ |
|---|---|---|---|---|---|---|---|
| $f'$ | $+$ | $0$ | $-$ | không xđ | $-$ | $0$ | $+$ |
| $f$ | tăng | CĐ $0$ | giảm | | giảm | CT $4$ | tăng |

- *Lồi lõm:* $f''(x) = \dfrac{2}{(x-1)^3}$: lõm khi $x < 1$, lồi khi $x > 1$. Không có điểm uốn vì $x = 1$ không thuộc miền xác định.

Đồ thị gồm hai nhánh: nhánh trái nằm dưới tiệm cận xiên, đạt đỉnh $(0, 0)$; nhánh phải nằm trên tiệm cận xiên, chạm đáy $(2, 4)$. Chú ý cực đại $0$ nhỏ hơn cực tiểu $4$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hàm mũ dạng chuông lệch).** Khảo sát $f(x) = x e^{-x^2/2}$.

- Hàm lẻ, xác định trên $\mathbb{R}$, giao trục tại $(0, 0)$. Khi $x \to \pm\infty$, $f(x) \to 0$ (tiệm cận ngang $y = 0$).
- $f'(x) = (1 - x^2)e^{-x^2/2}$: tăng trên $(-1, 1)$, giảm trên $(-\infty, -1)$ và $(1, \infty)$. Cực đại $f(1) = e^{-1/2} \approx 0{,}607$, cực tiểu $f(-1) \approx -0{,}607$.
- $f''(x) = (x^3 - 3x)e^{-x^2/2} = x(x^2 - 3)e^{-x^2/2}$ đổi dấu tại $0, \pm\sqrt{3}$, cho ba điểm uốn: $(0, 0)$ và $(\pm\sqrt{3},\ \pm\sqrt{3}e^{-3/2}) \approx (\pm 1{,}732;\ \pm 0{,}386)$.
</div>

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá (Biến thiên theo tham số).** Xét họ hàm số $f_k(x) = x^3 - kx$ theo tham số $k \in \mathbb{R}$:

| Tham số $k$ | Nghiệm của $f'_k(x) = 3x^2 - k$ | Số cực trị | Điểm uốn | Hình dáng tổng quát |
|---|---|---|---|---|
| $k < 0$ | Không có nghiệm thực | $0$ | $(0, 0)$ | Luôn tăng ngặt, lượn qua điểm uốn |
| $k = 0$ | Nghiệm kép $x = 0$ | $0$ | $(0, 0)$ | Tăng ngặt, tiếp tuyến ngang tại $0$ |
| $k > 0$ | $x = \pm\sqrt{k/3}$ | $2$ (1 CĐ, 1 CT) | $(0, 0)$ | Có đỉnh và đáy, đối xứng qua $(0, 0)$ |

Hãy tự trả lời 3 câu hỏi khám phá sau (và kiểm chứng trên mô phỏng bên dưới):
1. Khi kéo $k$ tăng từ giá trị âm qua $0$ sang dương, cặp cực đại – cực tiểu "nảy sinh" từ điểm nào?
2. Khoảng cách theo phương ngang giữa cực đại và cực tiểu thay đổi thế nào khi $k$ tăng gấp $4$ lần?
3. Điểm uốn $(0, 0)$ có dịch chuyển khi $k$ thay đổi không? Vì sao?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Chúng tách ra từ chính điểm uốn $(0, 0)$ tại ngưỡng $k = 0$ (hiện tượng *rẽ nhánh* — bifurcation).
2. Hoành độ là $\pm\sqrt{k/3}$, nên khi $k$ tăng $4$ lần, khoảng cách giữa hai cực trị tăng $2$ lần.
3. Không dịch chuyển: $f''_k(x) = 6x$ không phụ thuộc $k$, nên điểm uốn luôn cố định tại $(0, 0)$.

</details>
</div>

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter03/curve-sketch.html" title="Bảng biến thiên và đồ thị" description="Kéo k để cực trị xuất hiện hay biến mất; bảng biến thiên cập nhật theo." height="760px" %}

## 6. Ứng dụng

Khảo sát hàm số không chỉ để vẽ hình đẹp — trong khoa học, từng điểm đặc biệt trên đồ thị mang một ý nghĩa vật lý hoặc kinh tế cụ thể.

### Nhóm A – Vật lý và Hóa học: Thế năng Lennard-Jones

Lực tương tác giữa hai nguyên tử khí hiếm cách nhau một khoảng $r > 0$ được mô tả bởi thế năng Lennard-Jones:

$$V(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right], \qquad r > 0.$$

Khảo sát nhanh:
- Khi $r \to 0^+$: số hạng $r^{-12}$ thắng thế, $V(r) \to +\infty$ (hai nguyên tử đẩy nhau cực mạnh khi ép quá sát).
- Khi $r \to \infty$: $V(r) \to 0^-$ (tiệm cận ngang $V = 0$, lực hút yếu dần về $0$).
- Đạo hàm: $V'(r) = \dfrac{4\varepsilon}{r}\left[-12\left(\dfrac{\sigma}{r}\right)^{12} + 6\left(\dfrac{\sigma}{r}\right)^6\right] = 0 \iff \left(\dfrac{\sigma}{r}\right)^6 = \dfrac{1}{2}$, tức $r^* = 2^{1/6}\sigma \approx 1{,}122\sigma$.
- Giá trị cực tiểu: $V(r^*) = 4\varepsilon\left(\frac{1}{4} - \frac{1}{2}\right) = -\varepsilon$.

Như vậy, chỉ cần đọc đồ thị: **hoành độ cực tiểu $r^*$ chính là khoảng cách cân bằng** giữa hai nguyên tử, còn **độ sâu của đáy $-\varepsilon$ chính là năng lượng liên kết** cần thiết để tách chúng ra!

### Nhóm B – Kinh tế và Sinh học: Đường cong tăng trưởng logistic

Số người dùng một sản phẩm mới (hoặc kích thước quần thể trong môi trường hữu hạn) thường tuân theo đường cong logistic:

$$P(t) = \frac{K}{1 + A e^{-rt}}, \qquad K, A, r > 0.$$

Lấy đạo hàm theo thời gian $t$, ta có $P' = rP\left(1 - \dfrac{P}{K}\right) > 0$ (hàm luôn tăng và có tiệm cận ngang $P = K$, tức sức chứa tối đa của thị trường) và:

$$P'' = r P'\left(1 - \frac{2P}{K}\right).$$

Điểm uốn xảy ra tại $P = \dfrac{K}{2}$: khi sản phẩm chiếm được **một nửa thị trường**, tốc độ tăng trưởng $P'$ đạt cực đại, sau đó tăng chậm dần lại. Trong thực tế, các doanh nghiệp theo dõi dấu hiệu vượt qua điểm uốn từ dữ liệu nửa đầu để dự báo quy mô thị trường bão hòa $K$.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích & Chứng minh, So sánh & Phản biện, và Khám phá & Mở rộng, tiếp nối bởi mức tổng hợp Demidovich.

**Tầng 1 – Tính toán (Computational).**

1. Tìm các tiệm cận của $f(x) = \dfrac{2x^2 + 3x}{x + 1}$.
2. Lập bảng biến thiên của $f(x) = x^3 - 3x + 2$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Tiệm cận đứng $x = -1$; chia đa thức $f(x) = 2x + 1 - \dfrac{1}{x+1}$, tiệm cận xiên $y = 2x + 1$.
2. $f'(x) = 3(x^2 - 1)$. Tăng trên $(-\infty, -1)$, giảm trên $(-1, 1)$, tăng trên $(1, \infty)$. CĐ $f(-1) = 4$, CT $f(1) = 0$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Khảo sát $f(x) = \dfrac{\ln x}{x}$.
4. Tìm tiệm cận xiên của $f(x) = \sqrt{x^2 + 2x}$ khi $x \to +\infty$ và khi $x \to -\infty$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Miền xác định $x > 0$. Khi $x \to 0^+$: $f \to -\infty$ (tiệm cận đứng $x = 0$). Khi $x \to \infty$: $f \to 0$ (tiệm cận ngang $y = 0$). $f'(x) = \dfrac{1 - \ln x}{x^2}$: CĐ $\tfrac{1}{e}$ tại $x = e$. $f''(x) = \dfrac{2\ln x - 3}{x^3}$: điểm uốn tại $x = e^{3/2}$.
4. Khi $x \to +\infty$: $y = x + 1$. Khi $x \to -\infty$: $a = \lim\tfrac{f(x)}{x} = -1$, $b = \lim(f(x) + x) = -1$, nên $y = -x - 1$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Khảo sát $f(x) = x^x$ trên $(0, \infty)$, kể cả giới hạn khi $x \to 0^+$.
6. Chứng minh đồ thị một đa thức bậc ba $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$) luôn có đúng một điểm uốn, và đồ thị đối xứng qua điểm đó.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $x^x \to 1$ khi $x \to 0^+$ (bài 02_06). CT tại $x = \tfrac{1}{e}$, giá trị $e^{-1/e} \approx 0{,}692$. $f''(x) = x^x\left[(\ln x + 1)^2 + \tfrac{1}{x}\right] > 0$: lồi trên toàn miền.
6. $f''(x) = 6ax + 2b$ có đúng một nghiệm $x_0 = -\tfrac{b}{3a}$ và đổi dấu qua đó. Dịch gốc tọa độ về $(x_0, f(x_0))$ bằng $X = x - x_0$, đa thức mới không còn hạng tử bậc hai nên có dạng $aX^3 + pX$, là hàm lẻ $\implies$ đối xứng qua $(x_0, f(x_0))$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Khi tìm tiệm cận xiên của hàm phân thức hữu tỉ bậc tử lớn hơn bậc mẫu đúng $1$ (như $\frac{x^3}{x^2-1}$), cách nào nhanh hơn: dùng công thức giới hạn $a, b$ của Định lý 1 hay dùng phép chia đa thức? Khi nào *bắt buộc* phải dùng công thức giới hạn?
8. *(Tư duy phản biện)* Có ý kiến cho rằng: *"Đồ thị hàm số có thể tiệm cận với đường tiệm cận của nó ở vô cực, nhưng không bao giờ được phép cắt đường tiệm cận."* Phát biểu này đúng với loại tiệm cận nào và sai với loại tiệm cận nào? Hãy nêu ví dụ minh họa.
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Với phân thức hữu tỉ, **chia đa thức** nhanh hơn hẳn vì đọc ra ngay $ax + b$ và cả phần dư cho biết đồ thị nằm trên hay dưới tiệm cận. Với các hàm vô tỉ hoặc siêu việt (như $\sqrt{x^2+2x}$, $x + e^{-x}$, $x\arctan x$), không chia đa thức được nên **bắt buộc** dùng hai giới hạn của Định lý 1.
8. Với **tiệm cận đứng** $x = x_0$, nếu $x_0$ không thuộc miền xác định (hàm phân thức, logarit) thì đồ thị không cắt. Nhưng với **tiệm cận ngang hoặc xiên**, đồ thị hoàn toàn có thể cắt tiệm cận tại hữu hạn điểm — thậm chí vô số điểm, như $y = \dfrac{\sin x}{x}$ cắt tiệm cận ngang $y = 0$ tại $x = k\pi$ ($k \in \mathbb{Z}\setminus\{0\}$), hoặc $y = x + \dfrac{x}{x^2+1}$ cắt tiệm cận xiên $y = x$ tại $(0, 0)$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm)* Trong bảng biến thiên truyền thống, ta chỉ khảo sát được các hàm dạng tường minh $y = f(x)$. Hãy tìm hiểu cách khảo sát **đường cong tham số** $(x(t), y(t))$ (ví dụ đường Cycloid $x(t) = t - \sin t,\ y(t) = 1 - \cos t$): dấu của $x'(t)$ và $y'(t)$ cho biết chiều chuyển động sang trái/phải và lên/xuống như thế nào, và khi $x'(t) = y'(t) = 0$ (điểm dừng) thì hình dáng đồ thị có thể xuất hiện mũi nhọn (cusp) ra sao?
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Độ dốc tiếp tuyến là $\dfrac{dy}{dx} = \dfrac{y'(t)}{x'(t)}$. Khi $x'(t) > 0$, điểm chạy sang phải; khi $y'(t) > 0$, điểm chạy lên. Tại $t = 2k\pi$ của đường Cycloid, cả $x'(t) = 1 - \cos t = 0$ và $y'(t) = \sin t = 0$ tạo nên các **mũi nhọn** hướng xuống chạm trục hoành.
{: start="9"}

</details>

**Mức tổng hợp (phong cách Demidovich).**

10. Tìm tất cả các tiệm cận của $f(x) = \dfrac{x^3}{x^2 - 1}$.
11. Tìm tất cả các tiệm cận của $f(x) = \sqrt{x^2 - 2x + 5}$.
12. Khảo sát tính đơn điệu, cực trị, tiệm cận và độ lồi của $f(x) = x + \dfrac{4}{x}$.
13. Khảo sát cực trị, tiệm cận và điểm uốn của $f(x) = x^2 e^{-x^2}$.
14. Tìm $m$ để tiệm cận xiên của đồ thị $y = \dfrac{x^2 + mx + 1}{x - 1}$ đi qua điểm $(2, 5)$.
15. Dựa vào khảo sát hàm $f(x) = x^3 - 3x$, biện luận theo $m$ số nghiệm thực của phương trình $x^3 - 3x = m$.
{: start="10"}

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich)</summary>

10. Tiệm cận đứng $x = 1$ và $x = -1$. Viết $f(x) = x + \dfrac{x}{x^2 - 1}$ cho tiệm cận xiên $y = x$ khi $x \to \pm\infty$.
11. Không có tiệm cận đứng. $f(x) = \sqrt{(x - 1)^2 + 4}$: tiệm cận xiên $y = x - 1$ khi $x \to +\infty$ và $y = -x + 1$ khi $x \to -\infty$.
12. Tiệm cận đứng $x = 0$, tiệm cận xiên $y = x$. $f'(x) = 1 - \tfrac{4}{x^2}$: cực đại $-4$ tại $x = -2$, cực tiểu $4$ tại $x = 2$. $f''(x) = \tfrac{8}{x^3}$: lõm trên $(-\infty, 0)$, lồi trên $(0, +\infty)$.
13. Hàm chẵn, tiệm cận ngang $y = 0$. $f'(x) = 2x(1 - x^2)e^{-x^2}$: cực tiểu $0$ tại $0$, cực đại $e^{-1}$ tại $\pm 1$. $f''(x) = 2(2x^4 - 5x^2 + 1)e^{-x^2}$ cho $4$ điểm uốn tại $x = \pm\sqrt{\tfrac{5 \pm \sqrt{17}}{4}}$.
14. Chia đa thức: $y = x + (m + 1) + \dfrac{m + 2}{x - 1}$, tiệm cận xiên $y = x + m + 1$. Đi qua $(2, 5)$ nên $5 = 2 + m + 1 \implies m = 2$.
15. Cực đại $f(-1) = 2$, cực tiểu $f(1) = -2$. Nếu $\lvert m\rvert > 2$: $1$ nghiệm; $\lvert m\rvert = 2$: $2$ nghiệm; $\lvert m\rvert < 2$: $3$ nghiệm.
{: start="10"}

</details>

## 8. Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tiệm cận xiên:** $a = \lim_{x\to\pm\infty}\tfrac{f(x)}{x}$, $b = \lim_{x\to\pm\infty}(f(x) - ax)$; chú ý hai phía $+\infty$ và $-\infty$ có thể cho hai đường khác nhau (đặc biệt với hàm chứa căn).
- **Quy trình 5 bước:** Miền xác định & đối xứng $\to$ Tiệm cận $\to$ $f'$ & bảng biến thiên $\to$ $f''$ (lồi lõm, điểm uốn) $\to$ Vẽ đồ thị.
- **Đọc ý nghĩa từ đồ thị:** Điểm cân bằng là cực tiểu thế năng ($V' = 0$); điểm tăng trưởng nhanh nhất của quá trình logistic là điểm uốn ($P = K/2$).
</div>
