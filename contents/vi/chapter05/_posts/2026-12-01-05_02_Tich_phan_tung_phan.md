---
layout: post
title: "Tích phân từng phần"
chapter: '05'
order: 2
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Công thức tích phân từng phần từ quy tắc đạo hàm của tích, cách chọn u, tích phân lặp và công thức truy hồi."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- giải thích được ý nghĩa hình học của tích phân từng phần qua diện tích hình chữ nhật trong mặt phẳng $(u,v)$;
- suy ra công thức $\int u\,dv=uv-\int v\,du$ từ quy tắc đạo hàm của tích;
- chọn $u$ và $dv$ hợp lý theo thứ tự ưu tiên LIATE (logarit, lượng giác ngược, đa thức, lượng giác, mũ);
- xử lý tích phân lặp, tích phân "quay vòng" như $\int e^x\sin x\,dx$ và lập công thức truy hồi như $\int_0^{\pi/2}\sin^n x\,dx$.

</div>

## 1. Bài toán mở đầu: Khi phép đổi biến bất lực

Trong một mạch điện xung, cường độ dòng điện chạy qua cảm biến sau $t$ giây là:

$$i(t) = t e^{-t}\text{ (A)}.$$

**Câu hỏi:** Tổng điện lượng chạy qua mạch trong giây đầu tiên là $Q = \displaystyle\int_0^1 t e^{-t}\,dt$.

Hãy thử áp dụng phép đổi biến ở bài 05_01: nếu đặt $u = -t$, tích phân vẫn có dạng $-u e^u$; nếu đặt $u = e^{-t}$, ta vẫn còn thừa $t = -\ln u$. Không có "hàm bên trong" nào có đạo hàm xuất hiện ở ngoài cả! Tương tự, các tích phân rất tự nhiên như $\int x\sin x\,dx$ hay $\int \ln x\,dx$ (viết thành $\int 1\cdot\ln x\,dx$) đều là **tích của hai họ hàm khác nhau** (đa thức, mũ, lượng giác, logarit).

Để xử lý chúng, ta cần một công cụ có thể **trao đổi vai trò** giữa các thừa số: lấy đạo hàm của thừa số này (để nó đơn giản đi) và bù lại bằng cách lấy nguyên hàm của thừa số kia. Đó chính là **tích phân từng phần**.

## 2. Trực giác hình học: Chia đôi hình chữ nhật

![Minh họa hình học tích phân từng phần]({{ site.baseurl }}/img/chapter05/05_02_integration_by_parts.svg)
*Hình chữ nhật trên mặt phẳng $(u, v)$ được tách thành hai phần diện tích $\int u\,dv$ và $\int v\,du$, cho trực tiếp công thức $uv - \int v\,du$.*

Trước khi nhớ công thức đại số, hãy nhìn tích phân từng phần như một bức tranh hình học thuần túy trong mặt phẳng $(u, v)$.

Giả sử $u(x)$ và $v(x)$ cùng tăng từ điểm $A\bigl(u(a), v(a)\bigr)$ đến điểm $B\bigl(u(b), v(b)\bigr)$, tạo thành một đường cong nối $A$ và $B$:
1. Hình chữ nhật lớn tạo bởi $(0,0)$ và $B$ có diện tích $u(b)v(b)$; hình chữ nhật nhỏ tạo bởi $(0,0)$ và $A$ có diện tích $u(a)v(a)$. Phần hình chữ nhật hình chữ L nằm giữa hai điểm $A$ và $B$ có diện tích:
   $$\text{Diện tích hình chữ L} = u(b)v(b) - u(a)v(a) = \Big[u(x)v(x)\Big]_a^b.$$
2. Đường cong $(u(x), v(x))$ chia đúng hình chữ L này thành **hai mảnh**:
   - Mảnh phía dưới đường cong (chiều cao $v$, đáy $du$): diện tích bằng $\displaystyle\int_a^b v\,du$.
   - Mảnh phía bên trái đường cong (chiều rộng $u$, chiều cao $dv$): diện tích bằng $\displaystyle\int_a^b u\,dv$.
3. Cộng hai mảnh lại ta được toàn bộ hình chữ L:
   $$\int_a^b u\,dv + \int_a^b v\,du = \Big[u(x)v(x)\Big]_a^b \implies \int_a^b u\,dv = \Big[u(x)v(x)\Big]_a^b - \int_a^b v\,du.$$

{% include reel.html src="integration-by-parts-picture.mp4" caption="Tích phân từng phần bằng hình: trong mặt phẳng (u, v), diện tích ∫u dv cộng ∫v du bằng hiệu hai hình chữ nhật uv; ví dụ ∫x cos x, ∫x²eˣ (dùng hai lần), vòng lặp ∫eˣ sin x, chọn u theo LIATE và ∫ln x (video không lời, khoảng 3 phút 6 giây)." %}

{% include reel.html src="calc-0502-ibp-area-split.mp4" caption="Tích phân từng phần: từ quy tắc tích d(uv) = u dv + v du đến bức tranh chia đôi hình chữ L trên mặt phẳng (u, v) (∫u dv + ∫v du = u₂v₂ − u₁v₁), ví dụ ∫x·cos x dx kèm đối chiếu cách chọn ngược sai lầm, mẹo ∫ln x dx đặt dv = 1·dx và thứ tự ưu tiên chọn u theo LIATE (có lời đọc tiếng Việt, khoảng 3 phút 4 giây)." %}

## 3. Khám phá quy luật chọn $u$ và $dv$

<div class="textbook-example" markdown="1">
**Thí nghiệm khám phá.** Công thức $\int u\,dv = uv - \int v\,du$ chỉ có ích nếu tích phân mới $\int v\,du$ **dễ hơn** tích phân ban đầu $\int u\,dv$. Ta thử cả hai cách chọn trên $\int x e^x\,dx$ và $\int \ln x\,dx$:

| Tích phân | Cách chọn A | Tích phân mới $\int v\,du$ | Cách chọn B | Tích phân mới $\int v\,du$ |
|---|---|---|---|---|
| $\int x e^x\,dx$ | $u = x$, $dv = e^x\,dx$ | $\int e^x\,dx$ (tính được ngay!) | $u = e^x$, $dv = x\,dx$ | $\int \dfrac{x^2}{2}e^x\,dx$ (bậc $x$ tăng lên!) |
| $\int \ln x\,dx$ | $u = \ln x$, $dv = dx$ | $\int x\cdot\dfrac{1}{x}\,dx = \int 1\,dx$ | $u = 1$, $dv = \ln x\,dx$ | Không biết $\int \ln x\,dx$ để tìm $v$! |

Hãy trả lời $3$ câu hỏi khám phá sau:
1. Vì sao ở $\int x e^x\,dx$, chọn $u = x$ thành công còn $u = e^x$ lại làm bài toán tệ hơn?
2. Trong $\int \ln x\,dx$ và $\int \arctan x\,dx$, chỉ có *một* hàm dưới dấu tích phân. Tại sao việc xem $dv = dx$ lại giải quyết được bài toán?
3. Nếu gặp tích phân chứa đồng thời hai loại hàm (ví dụ logarit và đa thức, hoặc đa thức và lượng giác), hàm nào nên đặt làm $u$ để đạo hàm làm nó biến mất hoặc mất tính siêu việt?

<details markdown="1">
<summary>Gợi ý phân tích khám phá</summary>

1. Đạo hàm của $x$ là $1$ (bậc giảm từ $1$ xuống $0$), còn nguyên hàm của $e^x$ vẫn là $e^x$. Chọn ngược lại sẽ lấy nguyên hàm của $x$ thành $\frac{x^2}{2}$, làm bậc đa thức tăng lên.
2. Đạo hàm của $\ln x$ là $\frac{1}{x}$ và của $\arctan x$ là $\frac{1}{1+x^2}$ — đều là **hàm đại số** (phân thức hữu tỉ)! Khi ghép với $v = x$, $\int v\,du$ trở thành tích phân hữu tỉ sơ cấp.
3. Quy tắc nhớ nhanh **LIATE** (ưu tiên chọn $u$ từ trái sang phải): **L**ogarit ($\ln x$) $\to$ **I**nverse trig (lượng giác ngược: $\arctan x, \arcsin x$) $\to$ **A**lgebraic (đa thức $x^n$) $\to$ **T**rigonometric ($\sin x, \cos x$) $\to$ **E**xponential ($e^x$).

</details>
</div>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chiến lược chọn $u$ và $dv$ – Quy tắc LIATE).** Khi phân tích tích phân $\int f(x)g(x)\,dx$ thành $\int u\,dv$, ta ưu tiên chọn $u$ là thành phần đơn giản đi khi lấy đạo hàm (hoặc chuyển từ hàm siêu việt sang hàm đại số) theo thứ tự ưu tiên:

1. **L** – Hàm logarit ($\ln x$, $\log_a x$),
2. **I** – Hàm lượng giác ngược ($\arcsin x$, $\arccos x$, $\arctan x$),
3. **A** – Đa thức / hàm lũy thừa ($x^n$),
4. **T** – Hàm lượng giác ($\sin x$, $\cos x$),
5. **E** – Hàm mũ ($e^x$, $a^x$).

Phần còn lại (kèm $dx$) được gán cho $dv$, với điều kiện ta tìm được nguyên hàm $v = \int dv$ một cách thuận lợi.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tích phân từng phần).** Cho $u,v$ có đạo hàm liên tục trên $[a, b]$. Khi đó

$$\int u\,dv=uv-\int v\,du,\qquad \int_a^b u(x)v'(x)\,dx=\Big[u(x)v(x)\Big]_a^b-\int_a^b v(x)u'(x)\,dx .$$

</div>

## 5. Chứng minh và bản chất toán học

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo quy tắc đạo hàm của tích (bài 02_02):

$$(uv)' = u'v + uv'.$$

Suy ra $uv$ là một nguyên hàm của $u'v + uv'$. Lấy tích phân bất định hai vế:

$$uv = \int u'v\,dx + \int uv'\,dx \implies \int u\,dv = uv - \int v\,du.$$

Với tích phân xác định, áp dụng định lý Newton–Leibniz cho $(uv)'$ trên $[a,b]$:

$$\int_a^b \bigl(u'(x)v(x) + u(x)v'(x)\bigr)\,dx = \Big[u(x)v(x)\Big]_a^b,$$

chuyển $\int_a^b v(x)u'(x)\,dx$ sang vế phải ta thu được công thức cần chứng minh.
</div>

**Bản chất toán học:** Nếu phép đổi biến là quy tắc chuỗi đọc ngược, thì tích phân từng phần là **quy tắc đạo hàm của tích đọc ngược**. Nó không trực tiếp tính ra nguyên hàm, mà **chuyển toán tử đạo hàm** từ thừa số $v$ sang thừa số $u$ (và đổi dấu).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cơ bản).**

- $\int xe^x\,dx$: đặt $u=x$, $dv=e^x\,dx$, nên $du=dx$, $v=e^x$. Được $xe^x-\int e^x\,dx=(x-1)e^x+C$.
- $\int\ln x\,dx$: đặt $u=\ln x$, $dv=dx$, nên $du=\tfrac{dx}{x}$, $v=x$. Được $x\ln x-\int 1\,dx=x\ln x-x+C$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Lặp hai lần).** Tính $\int x^2\sin x\,dx$.
- Lần 1: $u=x^2$, $dv=\sin x\,dx \implies du=2x\,dx$, $v=-\cos x$:
  $$\int x^2\sin x\,dx=-x^2\cos x+\int 2x\cos x\,dx .$$
- Lần 2: $u=2x$, $dv=\cos x\,dx \implies du=2\,dx$, $v=\sin x$:
  $$\int 2x\cos x\,dx=2x\sin x-\int 2\sin x\,dx=2x\sin x+2\cos x.$$
Vậy $\displaystyle\int x^2\sin x\,dx=-x^2\cos x+2x\sin x+2\cos x+C$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tích phân quay vòng).** Tính $I=\int e^x\sin x\,dx$.

Từng phần lần 1 với $u=\sin x$, $dv=e^x\,dx$: $I=e^x\sin x-\int e^x\cos x\,dx$.

Từng phần lần 2 với $u=\cos x$, $dv=e^x\,dx$: $\int e^x\cos x\,dx=e^x\cos x+I$.

Thay vào biểu thức của $I$ ta được phương trình bậc nhất theo $I$: $I=e^x\sin x-e^x\cos x-I$, nên

$$I=\frac{e^x(\sin x-\cos x)}{2}+C .$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Công thức truy hồi).** Đặt $I_n=\int_0^{\pi/2}\sin^n x\,dx$. Với $n\ge 2$, tách $\sin^n x = \sin^{n-1}x \cdot \sin x$, chọn $u=\sin^{n-1}x$, $dv=\sin x\,dx$:

$$I_n=\Big[-\sin^{n-1}x\cos x\Big]_0^{\pi/2}+(n-1)\int_0^{\pi/2}\sin^{n-2}x\cos^2 x\,dx=(n-1)(I_{n-2}-I_n),$$

dùng $\cos^2 x=1-\sin^2 x$. Suy ra công thức truy hồi $I_n=\dfrac{n-1}{n}I_{n-2}$. Với $I_0=\tfrac{\pi}{2}$, $I_1=1$: ta tính ngay được $I_4=\tfrac{3}{4}\cdot\tfrac{1}{2}\cdot\tfrac{\pi}{2}=\tfrac{3\pi}{16}$, $I_5=\tfrac{4}{5}\cdot\tfrac{2}{3}\cdot 1=\tfrac{8}{15}$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.** (1) Trong tích phân quay vòng (Ví dụ 3), nếu lần 1 chọn $u=\sin x$ (lượng giác) mà lần 2 lại đổi sang chọn $u=e^x$ (mũ), ta sẽ nhận được đồng nhất thức vô ích $I = I$. Hãy giữ nhất quán họ hàm làm $u$! (2) Khi giải phương trình $I = \dots - I$ cho tích phân bất định, đừng quên cộng hằng số $+C$ vào kết quả cuối cùng. (3) Đôi khi chọn $v = \int dv$ có thêm hằng số thuận tiện (ví dụ với $\int x\arctan x\,dx$, chọn $v = \frac{x^2+1}{2}$ thay vì $\frac{x^2}{2}$) sẽ giúp triệt tiêu mẫu số $1+x^2$ ngay lập tức!
</div>

## 6. Ứng dụng

Tích phân từng phần là công cụ không thể thiếu khi tính các mô-men (tích của $x$ với một hàm mật độ hoặc dòng chảy) trong vật lý, tài chính và xác suất.

### Nhóm A – Vật lý và Kỹ thuật

**Điện lượng từ dòng điện xung.** Quay lại bài toán mở đầu với $i(t)=te^{-t}$ (A). Điện lượng chạy qua trong giây đầu là:

$$Q=\int_0^1 te^{-t}\,dt=\Big[-(t+1)e^{-t}\Big]_0^1=1-\frac{2}{e}\approx 0.264\text{ C}.$$

*(Từng phần với $u=t$, $dv=e^{-t}\,dt$ cho nguyên hàm $-(t+1)e^{-t}$.)*

### Nhóm B – Kinh tế, Xác suất và Học máy

- **Kinh tế (Dòng tiền tăng dần):** Một dự án có dòng tiền tăng tuyến tính $R(t)=t$ (triệu đồng/năm) trong $T=10$ năm, lãi suất liên tục $r=0.08$. Từng phần với $u=t$, $dv=e^{-rt}\,dt$:
  $$PV=\int_0^{10}te^{-rt}\,dt=\frac{1-e^{-rT}(1+rT)}{r^2}=\frac{1-1.8e^{-0.8}}{0.0064}\approx 29.88\ \text{triệu đồng}.$$
- **Học máy và Xác suất (Kỳ vọng phân phối mũ):** Kỳ vọng của phân phối mũ với tham số tần suất $\lambda > 0$ là $E[X]=\int_0^\infty t\lambda e^{-\lambda t}\,dt$. Từng phần với $u=t$, $dv=\lambda e^{-\lambda t}\,dt$ cho $\int_0^b t\lambda e^{-\lambda t}\,dt=\dfrac{1}{\lambda}-\Bigl(b+\dfrac{1}{\lambda}\Bigr)e^{-\lambda b}$, và khi $b\to\infty$ được $E[X]=\dfrac{1}{\lambda}$ (tích phân suy rộng, bài 05_05). Thời gian chờ trung bình bằng nghịch đảo của tần suất xuất hiện sự kiện.

## 7. Bài tập và mở rộng

Hệ thống bài tập được sắp xếp theo **5 tầng năng lực toán học**: Tính toán, Hiểu bản chất, Phân tích, So sánh – Phản biện, và Khám phá.

**Tầng 1 – Tính toán (Computational).**

1. Tính $\int x\cos x\,dx$ và $\int\arctan x\,dx$.
2. Tính $\int_1^e x\ln x\,dx$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $x\sin x+\cos x+C$; $x\arctan x-\tfrac{1}{2}\ln(1+x^2)+C$.
2. Đặt $u=\ln x$, $v=\tfrac{x^2}{2}$: $\Big[\tfrac{x^2}{2}\ln x-\tfrac{x^2}{4}\Big]_1^e=\dfrac{e^2+1}{4}\approx 2.097$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Tính $\int e^{2x}\cos x\,dx$.
4. Tính $\int(\ln x)^2\,dx$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. Quay vòng như ví dụ 3: $\dfrac{e^{2x}(2\cos x+\sin x)}{5}+C$.
4. Đặt $u=(\ln x)^2$, $dv=dx$, rồi dùng ví dụ 1: $x(\ln x)^2-2x\ln x+2x+C$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Với $J_n=\int_0^1 x^n e^x\,dx$, chứng minh $J_n=e-nJ_{n-1}$ và tính $J_3$.
6. Dùng $I_{2n+1}\le I_{2n}\le I_{2n-1}$ (vì $0\le\sin x\le 1$ trên $[0,\pi/2]$) và ví dụ 4 để chứng minh công thức Wallis $\dfrac{\pi}{2}=\displaystyle\lim_{n\to\infty}\frac{2\cdot 2\cdot 4\cdot 4\cdots 2n\cdot 2n}{1\cdot 3\cdot 3\cdot 5\cdots(2n-1)(2n+1)}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. Đặt $u=x^n$, $dv=e^x\,dx$. $J_0=e-1$, $J_1=1$, $J_2=e-2$, $J_3=6-2e\approx 0.563$.
6. Chia bất đẳng thức cho $I_{2n+1}$: $1\le\dfrac{I_{2n}}{I_{2n+1}}\le\dfrac{I_{2n-1}}{I_{2n+1}}=\dfrac{2n+1}{2n}\to 1$. Viết $I_{2n}$, $I_{2n+1}$ dưới dạng tích từ công thức truy hồi sẽ thu được công thức Wallis.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. *(Tư duy lựa chọn)* Xét hai tích phân trông rất giống nhau: $A = \int x e^{x^2}\,dx$ và $B = \int x^2 e^{x^2}\,dx$ (hoặc $C = \int x e^x\,dx$). Với mỗi tích phân, nên dùng **đổi biến**, **từng phần**, hay **cả hai** (hoặc không có nguyên hàm sơ cấp)?
8. *(Tư duy phản biện)* Một học sinh tính $I = \int \dfrac{1}{x}\,dx$ bằng tích phân từng phần với $u = \dfrac{1}{x}$, $dv = dx$:
   $$I = \frac{1}{x}\cdot x - \int x\left(-\frac{1}{x^2}\right)dx = 1 + I \implies 0 = 1.$$
   Phép biến đổi trên sai ở đâu?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. $A = \int x e^{x^2}\,dx$ dùng **đổi biến** $u = x^2$ (ra $\frac{1}{2}e^{x^2}+C$). $C = \int x e^x\,dx$ dùng **từng phần** ($u=x, dv=e^x\,dx$). Còn $B = \int x^2 e^{x^2}\,dx = \frac{1}{2}\int x \cdot (2x e^{x^2}\,dx)$ nếu từng phần một bước sẽ ra $\frac{1}{2}x e^{x^2} - \frac{1}{2}\int e^{x^2}\,dx$, dẫn tới $\int e^{x^2}\,dx$ không có nguyên hàm sơ cấp!
8. Ký hiệu $\int \frac{1}{x}\,dx$ biểu thị **họ** các nguyên hàm sai khác nhau một hằng số $C$, chứ không phải một số thực duy nhất. Đẳng thức đúng phải là $F(x) = 1 + G(x)$ với hai hằng số có thể chênh nhau $1$, nên không thể trừ $I$ ở cả hai vế để suy ra $0=1$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Phương pháp bảng – Tabular Integration)* Khi tính $\int x^4 e^{2x}\,dx$, phải từng phần $4$ lần liên tiếp. Hãy tìm hiểu **phương pháp lập bảng** (cột trái lấy đạo hàm liên tiếp $x^4 \to 4x^3 \to \dots \to 0$, cột phải lấy nguyên hàm liên tiếp $e^{2x} \to \frac{1}{2}e^{2x} \to \dots$, nhân chéo đan dấu $+, -, +, -, +$) và kiểm tra lại kết quả của Ví dụ 2 ($\int x^2\sin x\,dx$) bằng bảng chỉ trong $10$ giây!
10. *(Liên kết giải tích nhiều biến)* Định lý tích phân từng phần 1 chiều $\int_a^b u\,dv = [uv]_a^b - \int_a^b v\,du$ là phiên bản đơn giản nhất của định lý nổi tiếng nào trong giải tích vector (Chương 14–15)?
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. Với $\int x^2\sin x\,dx$: cột đạo hàm là $x^2, 2x, 2, 0$; cột nguyên hàm là $\sin x, -\cos x, -\sin x, \cos x$. Nhân chéo đan dấu: $+x^2(-\cos x) - 2x(-\sin x) + 2(\cos x) = -x^2\cos x + 2x\sin x + 2\cos x + C$, khớp hoàn toàn Ví dụ 2!
10. Tổng quát hóa lên nhiều chiều chính là **Công thức tích phân từng phần theo định lý phân kỳ (Divergence Theorem / Green's identity)** (Chương 15): chuyển đạo hàm từ một hàm sang hàm kia và xuất hiện tích phân trên biên $\partial \Omega$ (tương ứng với giá trị tại hai đầu mút $a, b$).
{: start="9"}

</details>

### Bài tập bổ sung (phong cách Demidovich)

7. Tính $\displaystyle\int x^2 e^{-x}\,dx$ và $\displaystyle\int x\arctan x\,dx$.
8. Tính $\displaystyle\int \arcsin x\,dx$ và $\displaystyle\int \ln(x^2+1)\,dx$.
9. Tính $\displaystyle\int \sin(\ln x)\,dx$ ($x>0$).
10. Thiết lập công thức truy hồi cho $I_n = \displaystyle\int \frac{dx}{(x^2+1)^n}$ ($n\ge 1$) bằng tích phân từng phần, rồi áp dụng tính $I_2$.
11. Tính $\displaystyle\int_0^1 x^3\sqrt{1-x^2}\,dx$.
12. Cho $f$ có đạo hàm cấp hai liên tục trên $[a,b]$. Chứng minh:
$$\int_a^b (x-a)(b-x)f''(x)\,dx = (b-a)\big(f(a)+f(b)\big) - 2\int_a^b f(x)\,dx.$$
{: start="7"}

<details markdown="1">
<summary>Đáp án và gợi ý</summary>

7. (a) $-(x^2+2x+2)e^{-x}+C$. (b) Đặt $u=\arctan x$, $dv=x\,dx$ (chọn $v=\frac{x^2+1}{2}$): $\dfrac{x^2+1}{2}\arctan x - \dfrac{x}{2} + C$.
8. (a) $x\arcsin x + \sqrt{1-x^2} + C$. (b) $x\ln(x^2+1) - 2x + 2\arctan x + C$.
9. Tích phân từng phần hai lần (dạng vòng lặp): $\dfrac{x}{2}\big(\sin(\ln x)-\cos(\ln x)\big) + C$.
10. Với $u=\dfrac{1}{(x^2+1)^n}$, $dv=dx$: $I_n = \dfrac{x}{(x^2+1)^n} + 2n(I_n - I_{n+1})$, suy ra $I_{n+1} = \dfrac{x}{2n(x^2+1)^n} + \dfrac{2n-1}{2n}I_n$. Với $n=1$: $I_2 = \dfrac{x}{2(x^2+1)} + \dfrac{1}{2}\arctan x + C$.
11. Đặt $u=x^2$, $dv=x\sqrt{1-x^2}\,dx$: $\left[-\dfrac{x^2}{3}(1-x^2)^{3/2}\right]_0^1 + \dfrac{2}{3}\int_0^1 x(1-x^2)^{3/2}\,dx = \dfrac{2}{15}$.
12. Từng phần lần 1 với $u=(x-a)(b-x)$, $dv=f''(x)\,dx$ (số hạng biên bằng $0$): thu được $\int_a^b(2x-a-b)f'(x)\,dx$. Từng phần lần 2 với $u=2x-a-b$, $dv=f'(x)\,dx$ cho $(b-a)(f(a)+f(b)) - 2\int_a^b f(x)\,dx$.
{: start="7"}

</details>

## Góc bài tập Demidovich: Công thức truy hồi cho $\int \tan^m x\,dx$

Demidovich (Chương 4, §7, Ví dụ 5 & §11) thường hạ bậc $\tan^m x$ bằng đồng nhất thức $\tan^2 x = \sec^2 x - 1$ (không cần tích phân từng phần), hoặc dùng từng phần để lập công thức truy hồi cho $I_n = \int \dfrac{dx}{(x^2 + a^2)^n}$.

<div class="textbook-example" markdown="1">
**Ví dụ Demidovich.** Tính $\int \tan^5 x\,dx$.

Tách $\tan^5 x = \tan^3 x(\sec^2 x - 1)$:
$$\int \tan^5 x\,dx = \int \tan^3 x\,d(\tan x) - \int \tan x(\sec^2 x - 1)\,dx = \frac{\tan^4 x}{4} - \frac{\tan^2 x}{2} - \ln\lvert\cos x\rvert + C.$$
</div>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bản chất:** $\int u\,dv=uv-\int v\,du$ là quy tắc đạo hàm của tích đọc ngược; về hình học, diện tích $\int u\,dv + \int v\,du$ ghép vừa khít thành hiệu hai hình chữ nhật $[uv]_a^b$.
- **Quy tắc chọn $u$ (LIATE):** Ưu tiên logarit, lượng giác ngược, đa thức rồi mới đến lượng giác, mũ; phần $dv$ phải lấy nguyên hàm được.
- **Ba mẫu hình chính:** (1) Đa thức nhân mũ/lượng giác $\to$ lặp từng phần (hoặc lập bảng); (2) Mũ nhân lượng giác $\to$ từng phần 2 lần rồi giải phương trình theo $I$; (3) Lũy thừa cao $\to$ lập công thức truy hồi giảm số mũ ($I_n = \frac{n-1}{n}I_{n-2}$).
</div>
