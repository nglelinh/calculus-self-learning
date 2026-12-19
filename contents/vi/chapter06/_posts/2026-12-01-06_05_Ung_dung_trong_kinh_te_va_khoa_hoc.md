---
layout: post
title: "Ứng dụng trong kinh tế và khoa học"
chapter: '06'
order: 5
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Thặng dư tiêu dùng và thặng dư sản xuất, giá trị tương lai của dòng thu nhập, tổng lượng từ tốc độ thay đổi, lưu lượng máu và phương pháp pha loãng chất chỉ thị."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- tính điểm cân bằng thị trường, thặng dư tiêu dùng ($CS$) và thặng dư sản xuất ($PS$);
- tính giá trị hiện tại ($PV$) và giá trị tương lai ($FV$) của một dòng thu nhập liên tục;
- tính tổng lượng thay đổi từ tốc độ thay đổi (điện lượng, lượng nước, dân số, lượng phát thải);
- thiết lập tích phân cho lưu lượng chất lỏng trong ống (định luật Poiseuille), cung lượng tim và hiểu ý tưởng *integrated gradients* trong học máy.

</div>

## 1. Bài toán mở đầu: Ba câu hỏi từ ba thế giới khác nhau

Hãy quan sát ba bài toán thực tế sau:

1. **Kinh tế:** Tại một thị trường nông sản, giá cân bằng là $50$ nghìn/kg. Có những khách hàng sẵn sàng trả tới $100$ nghìn/kg nếu khan hiếm, trong khi người cuối cùng chỉ trả đúng $50$ nghìn/kg. Tổng khoản "tiền tiết kiệm được" của toàn bộ người mua là bao nhiêu?
2. **Tài chính:** Bạn gửi tiết kiệm đều đặn $10$ triệu đồng/năm liên tục trong $5$ năm với lãi suất gộp liên tục $6\%$/năm. Sau $5$ năm bạn nhận được bao nhiêu tiền (gốc lẫn lãi)?
3. **Y sinh:** Để đo cung lượng tim mà không phẫu thuật, bác sĩ tiêm $3\text{ mg}$ chất chỉ thị vào tĩnh mạch rồi đo nồng độ chất đó trong động mạch suốt $10$ giây. Làm sao từ đường cong nồng độ tính được lưu lượng máu qua tim?

Thoạt nhìn, kinh tế, tài chính và y học chẳng liên quan gì đến nhau. Nhưng tất cả đều giải bằng một nguyên lý duy nhất của Định lý cơ bản Giải tích (bài 04_03): **tích phân của tốc độ thay đổi (hoặc giá trị biên) bằng tổng lượng tích lũy**.

## 2. Trực giác kinh tế và vật lý

![Thặng dư tiêu dùng và thặng dư sản xuất]({{ site.baseurl }}/img/chapter06/06_05_consumer_producer_surplus.svg)
*Tại điểm cân bằng thị trường $(Q^*, P^*)$, diện tích xanh dương là thặng dư tiêu dùng ($\text{CS}$) và diện tích xanh lá là thặng dư sản xuất ($\text{PS}$).*

1. **Thặng dư trên đường cung – cầu:** Hàm cầu $p = D(q)$ cho biết giá tối đa người mua chấp nhận cho đơn vị hàng thứ $q$; hàm cung $p = S(q)$ cho biết giá tối thiểu người bán chấp nhận. Với mỗi lượng nhỏ $dq$ giao dịch ở mức giá thị trường $p^*$, người mua tiết kiệm được $\bigl(D(q) - p^*\bigr)\,dq$ và người bán lời thêm $\bigl(p^* - S(q)\bigr)\,dq$. Cộng tất cả từ $0$ đến lượng cân bằng $q^*$ cho diện tích hai miền kẹp giữa đường cầu (cung) và đường giá $p = p^*$.
2. **Dòng tiền và chiết khấu liên tục:** Một khoản tiền nhỏ $R(t)\,dt$ nhận tại thời điểm $t$ không có cùng giá trị với hôm nay vì tiền sinh lãi theo hàm mũ. Để quy về thời điểm $t = 0$, ta chiết khấu bằng cách nhân $e^{-rt}$; để đẩy về thời điểm cuối $T$, ta nhân $e^{r(T-t)}$.
3. **Lưu lượng chất lỏng qua tiết diện tròn:** Máu chảy trong mạch máu bị ma sát với thành mạch nên ở sát thành vận tốc bằng $0$, còn ở tâm mạch vận tốc lớn nhất. Ta chia tiết diện tròn bán kính $R$ thành vô số **vành khuyên đồng tâm** bán kính $r$, độ dày $dr$, có diện tích $2\pi r\,dr$. Trên mỗi vành khuyên mỏng đó, vận tốc $v(r)$ coi như không đổi, nên lưu lượng qua vành khuyên là $v(r)\cdot 2\pi r\,dr$.

### Video ngắn: Ứng dụng tích phân trong kinh tế và khoa học

{% include reel.html src="calc-0605-economics-science-apps.mp4" caption="Thặng dư tiêu dùng và thặng dư sản xuất dưới góc nhìn tích phân, dòng tiền liên tục và định luật Poiseuille lưu lượng ống mạch tỷ lệ với lũy thừa bậc bốn của bán kính (video có lời, khoảng 3 phút 2 giây)." %}

{% include reel.html src="calc-0605-surplus-poiseuille.mp4" caption="Chuyên sâu: Thặng dư tiêu dùng và sản xuất, dòng chảy tầng parabol, định luật Poiseuille bậc bốn của bán kính và đo cung lượng tim bằng tích phân (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Khám phá quy luật: Tác động lũy thừa bậc $4$ trong định luật Poiseuille

<div class="textbook-example" markdown="1">
**Thí nghiệm 1 (Mạch máu hẹp đi ảnh hưởng thế nào?).** Theo định luật Poiseuille (sẽ chứng minh ở mục 5), lưu lượng máu $F$ qua một mạch máu tỷ lệ thuận với **lũy thừa bậc bốn** của bán kính mạch ($F \propto R^4$) khi giữ nguyên chênh áp $P$:

| Độ hẹp bán kính mạch | Bán kính còn lại $R/R_0$ | Lưu lượng còn lại $(R/R_0)^4$ | Độ giảm lưu lượng | Chênh áp cần tăng để giữ nguyên lưu lượng |
|---|---|---|---|---|
| $0\%$ (bình thường) | $1.00$ | $100.0\%$ | $0\%$ | $1.00\times$ |
| $10\%$ | $0.90$ | $65.6\%$ | $-34.4\%$ | $1.52\times$ |
| $20\%$ | $0.80$ | $41.0\%$ | $-59.0\%$ | $2.44\times$ |
| $30\%$ | $0.70$ | $24.0\%$ | $-76.0\%$ | $4.17\times$ |
| $50\%$ | $0.50$ | $6.25\%$ | $-93.75\%$ | $16.00\times$ |

Hãy tự trả lời $3$ câu hỏi khám phá sau:
1. Tại sao bán kính mạch chỉ giảm một nửa ($50\%$) mà lưu lượng máu lại sụt giảm tới gần $94\%$?
2. Để giữ lưu lượng máu nuôi cơ thể không đổi khi mạch hẹp $30\%$, tim phải tăng áp lực lên gấp mấy lần?
3. Lũy thừa $R^4$ đến từ đâu trong tích phân theo các vành khuyên $2\pi r\,dr$?

<details markdown="1">
<summary>Gợi ý phân tích thí nghiệm</summary>

1. Vì $0.5^4 = \tfrac{1}{16} = 0.0625$: hẹp bán kính làm giảm diện tích tiết diện theo $R^2$, *đồng thời* ma sát thành mạch tăng lên khiến vận tốc trung bình cũng giảm theo $R^2$ nữa!
2. Tim phải bơm mạnh gấp $1 / 0.2401 \approx 4.17$ lần — giải thích vì sao xơ vữa động mạch là nguyên nhân hàng đầu gây tăng huyết áp và suy tim.
3. Diện tích vành khuyên đóng góp một bậc $r\,dr$ (khi tích phân cho $R^2$), còn phân bố vận tốc parabol $v(r) \propto (R^2 - r^2)$ đóng góp thêm bậc $R^2$ nữa, tổng cộng thành $R^4$.

</details>
</div>

## 4. Định nghĩa và Định lý chuẩn xác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Thặng dư tiêu dùng và Thặng dư sản xuất).** Cho hàm cầu $p = D(q)$ và hàm cung $p = S(q)$ cắt nhau tại điểm cân bằng thị trường $(q^*, p^*)$ (với $D(q^*) = S(q^*) = p^*$). Khi đó:

$$CS = \int_0^{q^*} \bigl(D(q) - p^*\bigr)\,dq, \qquad PS = \int_0^{q^*} \bigl(p^* - S(q)\bigr)\,dq.$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Giá trị hiện tại và tương lai của dòng thu nhập).** Với dòng tiền liên tục có tốc độ $R(t)$ (đồng/năm) trong $[0, T]$ và lãi suất liên tục $r$:

$$PV = \int_0^T R(t)e^{-rt}\,dt, \qquad FV = \int_0^T R(t)e^{r(T-t)}\,dt = e^{rT}PV.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tổng lượng tích lũy & Định luật Poiseuille).**
- **Tổng lượng từ tốc độ:** $\int_a^b F'(t)\,dt = F(b) - F(a)$.
- **Định luật Poiseuille:** Trong ống trụ bán kính $R$, dài $\ell$, chênh áp $P$, độ nhớt $\eta$, với phân bố vận tốc tầng $v(r) = \dfrac{P}{4\eta\ell}(R^2 - r^2)$, lưu lượng thể tích qua ống là:
  $$F = \frac{\pi P R^4}{8\eta\ell}.$$
</div>

## 5. Chứng minh và bản chất toán học: "Tại sao lại thế?"

<div class="textbook-proof" markdown="1">
**Chứng minh định luật Poiseuille và công thức cung lượng tim.**

1. **Lưu lượng máu:** Vành khuyên bán kính $r$, dày $dr$ có diện tích $2\pi r\,dr$. Tổng lưu lượng qua toàn bộ tiết diện là:
   $$F = \int_0^R v(r)\,2\pi r\,dr = \frac{\pi P}{2\eta\ell}\int_0^R (R^2 r - r^3)\,dr = \frac{\pi P}{2\eta\ell}\left[\frac{R^4}{2} - \frac{R^4}{4}\right] = \frac{\pi P R^4}{8\eta\ell}.$$
2. **Cung lượng tim (bảo toàn khối lượng):** Trong khoảng thời gian ngắn $dt$, thể tích máu đi qua động mạch là $F\,dt$. Nếu nồng độ chất chỉ thị lúc đó là $c(t)$, lượng chất chỉ thị đi qua là $dm = F\cdot c(t)\,dt$. Cộng dồn từ $t = 0$ đến $t = T$ (lúc chất chỉ thị đã đi qua hết), tổng lượng chất chỉ thị phải bằng đúng liều $A$ đã tiêm:
   $$A = \int_0^T F\,c(t)\,dt = F\int_0^T c(t)\,dt \implies F = \frac{A}{\int_0^T c(t)\,dt}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cân bằng thị trường).** Cho $D(q)=100-0.5q$, $S(q)=20+0.3q$ (nghìn đồng). Cân bằng: $100-0.5q=20+0.3q \implies q^*=100$, $p^*=50$.

$$CS=\int_0^{100}(50-0.5q)\,dq=5000-2500=2500, \qquad PS=\int_0^{100}(30-0.3q)\,dq=3000-1500=1500$$

(nghìn đồng). Tổng phúc lợi xã hội đạt $4000$ nghìn đồng. Một mức thuế hay giá trần làm lượng giao dịch $q$ lệch khỏi $q^*$ sẽ làm giảm tổng phúc lợi này; phần bị mất đi gọi là *tổn thất vô ích (deadweight loss)*.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dòng thu nhập liên tục).** Gửi đều $10$ triệu đồng/năm trong $5$ năm, lãi suất liên tục $6\%$:

$$FV=\int_0^5 10e^{0.06(5-t)}\,dt=\frac{10}{0.06}\left(e^{0.3}-1\right)\approx 58.31\ \text{triệu đồng},$$

so với $50$ triệu tiền gốc bỏ ra.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tổng lượng từ tốc độ).**
- **Lượng nước:** Nước chảy vào bồn với lưu lượng $2+\sin t$ (lít/phút). Trong $\pi$ phút đầu, lượng nước vào là $\int_0^\pi(2+\sin t)\,dt=2\pi+2\approx 8.28$ lít.
- **Điện lượng:** $Q=\int_{t_1}^{t_2}i(t)\,dt$ (bài 05_02).
- **Dân số:** Nếu tốc độ sinh là $b(t)$ và tốc độ tử là $d(t)$ (người/năm), thay đổi dân số trên $[0,T]$ là $\int_0^T\bigl(b(t)-d(t)\bigr)\,dt$.
</div>

## 6. Ứng dụng

### Nhóm A – Kinh tế và Tài chính

- **Phân tích chính sách giá & thuế:** Đường cầu $D(q)$ và cung $S(q)$ cho phép đo chính xác phúc lợi xã hội $CS + PS$ cũng như phần tổn thất vô ích khi áp thuế hoặc quy định giá trần/giá sàn.
- **Định giá tài sản và dòng tiền:** Công thức $PV = \int_0^T R(t)e^{-rt}\,dt$ là nền tảng liên tục của mô hình chiết khấu dòng tiền (*Discounted Cash Flow – DCF*) trong tài chính doanh nghiệp.

### Nhóm B – Y sinh học và Học máy

- **Cung lượng tim (pha loãng chất chỉ thị):** Tiêm $A=3\text{ mg}$ chất chỉ thị vào tĩnh mạch, đo nồng độ $c(t)=\tfrac{t(10-t)}{5}\text{ mg/L}$ ở động mạch trên $[0,10]$ giây. Ta có $\int_0^{10}c(t)\,dt=\tfrac{100}{3}$, nên lưu lượng tim:
  $$F = \frac{3}{100/3} = 0.09\ \text{L/s} = 5.4\ \text{L/phút},$$
  nằm đúng trong khoảng sinh lý bình thường của người trưởng thành lúc nghỉ.
- **Học máy (Integrated Gradients):** Để giải thích vì sao mô hình dự đoán ra giá trị $F(x)$, phương pháp *Integrated Gradients* (Sundararajan et al., 2017) so sánh đầu vào $x$ với một điểm gốc $x'$ (ví dụ ảnh đen hoàn toàn) bằng cách tích phân đạo hàm dọc theo đoạn thẳng nối $x'$ đến $x$. Với một biến:
  $$\text{IG} = (x-x')\int_0^1 F'\bigl(x'+\alpha(x-x')\bigr)\,d\alpha = F(x)-F(x')$$
  (nhờ phép đổi biến và Định lý cơ bản). Tính chất "tổng đóng góp của các đặc trưng bằng đúng chênh lệch đầu ra" chính là Định lý cơ bản của Giải tích!

## 7. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Cầu $D(q)=50-q^2$, giá thị trường $p^*=25$. Tính thặng dư tiêu dùng.
2. Cầu $D(q)=120-2q$, cung $S(q)=3q$. Tìm điểm cân bằng, $CS$ và $PS$.
3. Một nhà máy thải chất ô nhiễm với tốc độ $r(t)=50e^{-0.1t}$ (tấn/năm). Tính tổng lượng thải trong $10$ năm đầu, và tổng lượng nếu kéo dài mãi mãi.
4. Một dòng thu nhập $R(t)=20e^{0.03t}$ (triệu đồng/năm) trong $10$ năm, lãi suất liên tục $8\%$. Tính giá trị hiện tại.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $q^*=5$; $CS=\int_0^5(25-q^2)\,dq=125-\tfrac{125}{3}=\tfrac{250}{3}\approx 83.3$.
2. $q^*=24$, $p^*=72$. $CS=\tfrac{1}{2}\cdot 24\cdot 48=576$, $PS=\tfrac{1}{2}\cdot 24\cdot 72=864$.
3. $\int_0^{10}50e^{-0.1t}\,dt=500(1-e^{-1})\approx 316$ tấn; mãi mãi: $500$ tấn.
4. $PV=\int_0^{10}20e^{-0.05t}\,dt=400(1-e^{-0.5})\approx 157.4$ triệu đồng.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

5. Trong công thức giá trị hiện tại $PV = \int_0^T R(t)e^{-rt}\,dt$, nếu lãi suất $r$ tăng lên thì $PV$ tăng hay giảm? Giải thích ý nghĩa tài chính của sự thay đổi này.
{: start="5"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

5. Khi $r$ tăng, $e^{-rt}$ giảm tại mọi $t > 0$, nên $PV$ **giảm**. Về tài chính: lãi suất cao hơn nghĩa là tiền hiện tại sinh lời nhanh hơn, nên một khoản tiền thu được trong tương lai trở nên kém giá trị hơn khi quy về hôm nay.

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

6. *(Bài tập nâng cao)* Đường cong Lorenz $L(p)=p^2$. Tính hệ số Gini $G=1-2\int_0^1 L(p)\,dp$. Với $L(p)=p^k$ ($k \ge 1$), Gini bằng bao nhiêu và khi nào bằng $0$?
7. *(Bài tập nâng cao)* Theo định luật Poiseuille, cần tăng bán kính mạch bao nhiêu phần trăm để lưu lượng tăng gấp đôi (cùng chênh áp)?
{: start="6"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

6. $G=1-\tfrac{2}{3}=\tfrac{1}{3}$. Với $p^k$: $G=1-\tfrac{2}{k+1}=\tfrac{k-1}{k+1}$, bằng $0$ khi $k=1$ (bình đẳng thu nhập hoàn toàn).
7. $R^4$ gấp đôi nên $R$ tăng $2^{1/4}\approx 1.189$ lần, tức chỉ cần tăng bán kính khoảng $19\%$.
{: start="6"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

8. *(Tư duy phản biện)* Giả sử tại một thị trường đang cân bằng ở $(q^*, p^*)$ như Ví dụ 1 ($D(q)=100-0.5q$, $S(q)=20+0.3q$, $q^*=100$, $p^*=50$), nhà nước áp giá trần $p_{\text{max}} = 41$. Ở mức giá này, người bán chỉ chịu cung ứng $q = 70$ đơn vị. Hãy so sánh tổng phúc lợi $CS + PS$ mới (tích phân từ $0$ đến $70$) với mức $4000$ ban đầu để tính phần *tổn thất vô ích* (deadweight loss).
{: start="8"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

8. Ở $q = 70$, giá cầu là $D(70) = 65$ và giá cung là $S(70) = 41$. Khi $q$ giảm từ $100$ xuống $70$, phần tam giác phúc lợi bị mất nằm giữa $q = 70$ và $q = 100$ có đáy $(65 - 41) = 24$ và chiều cao $(100 - 70) = 30$, nên tổn thất vô ích là $\int_{70}^{100} \bigl(D(q) - S(q)\bigr)\,dq = \tfrac{1}{2}\cdot 24\cdot 30 = 360$ nghìn đồng.

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

9. *(Đọc thêm: Giá trị vĩnh viễn và Tích phân suy rộng)* Trong tài chính, một quỹ học bổng trao thưởng vĩnh viễn với dòng chi trả không đổi $R(t) = C$ (triệu đồng/năm) và lãi suất liên tục $r > 0$. Hãy dùng tích phân suy rộng $\int_0^\infty C e^{-rt}\,dt$ để tìm số tiền gốc $PV$ cần gửi vào quỹ ngay hôm nay. (Chú ý sự tương đồng với công thức cấp số nhân lùi vô hạn!)
{: start="9"}

<details markdown="1">
<summary>Gợi ý Tầng 5</summary>

9. $PV = \lim_{T\to\infty}\int_0^T C e^{-rt}\,dt = \dfrac{C}{r}$. Ví dụ, muốn cấp học bổng $100$ triệu/năm mãi mãi với lãi suất $5\%$/năm, chỉ cần quỹ gốc $100 / 0.05 = 2000$ triệu ($2$ tỷ đồng).

</details>

## Bài tập tổng hợp Demidovich (Chương 6)

Tuyển chọn $10$ bài tập Ứng dụng Hình học & Cơ học của Tích phân từ Demidovich (Chương 5, §7–§12):

1. Tính diện tích hình phẳng giới hạn bởi $y = x^2$ và $y = \sqrt{x}$.
2. Tính diện tích hình phẳng giới hạn bởi parabol $y^2 = 2x$ và đường thẳng $y = x - 4$.
3. Tính diện tích một nhịp của đường cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$.
4. Tính diện tích miền giới hạn bởi đường hình tim $r = a(1 + \cos\varphi)$.
5. Tính độ dài cung parabol $y = x^2$ từ $x = 0$ đến $x = 1$.
6. Tính độ dài toàn phần của đường astroid $x^{2/3} + y^{2/3} = a^{2/3}$.
7. Tính thể tích khối tròn xoay khi quay $y = \sin x$ ($0 \le x \le \pi$) quanh trục $Ox$.
8. Tính diện tích mặt cầu bán kính $R$ bằng cách quay nửa đường tròn quanh trục $Ox$.
9. Tìm trọng tâm của nửa hình tròn đồng chất bán kính $R$ nằm phía trên trục $Ox$.
10. Tính công cần thiết để bơm hết nước ra khỏi một bể hình nón ngược bán kính $R$, chiều cao $H$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 6)</summary>

1. $\int_0^1(\sqrt{x}-x^2)\,dx = \dfrac{1}{3}$.
2. Giao điểm $y = -2, y = 4$: $\int_{-2}^4(y+4 - y^2/2)\,dy = 18$.
3. $3\pi a^2$.
4. $\tfrac{1}{2}\int_0^{2\pi} a^2(1+\cos\varphi)^2\,d\varphi = \dfrac{3\pi a^2}{2}$.
5. $\int_0^1 \sqrt{1+4x^2}\,dx = \dfrac{\sqrt{5}}{2} + \dfrac{1}{4}\ln(2+\sqrt{5})$.
6. $6a$.
7. $\pi\int_0^\pi \sin^2 x\,dx = \dfrac{\pi^2}{2}$.
8. $4\pi R^2$.
9. $(0, \tfrac{4R}{3\pi})$.
10. $\tfrac{1}{12}\pi\rho g R^2 H^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Nguyên lý thống nhất:** Tích phân của tốc độ thay đổi (hoặc giá trị biên) bằng tổng lượng tích lũy.
- **Kinh tế & Tài chính:** $CS=\int_0^{q^*}(D(q)-p^*)\,dq$, $PS=\int_0^{q^*}(p^*-S(q))\,dq$; dòng tiền liên tục $PV=\int_0^T R(t)e^{-rt}\,dt$, $FV=e^{rT}PV$.
- **Y sinh học:** Lưu lượng trong ống tính qua các vành khuyên $2\pi r\,dr$, định luật Poiseuille cho $F \propto R^4$; cung lượng tim $F = A / \int_0^T c(t)\,dt$.
- **Học máy:** *Integrated gradients* dùng Định lý cơ bản của Giải tích để phân bổ đóng góp của từng đặc trưng sao cho tổng đóng góp bằng đúng $F(x) - F(x')$.
</div>
