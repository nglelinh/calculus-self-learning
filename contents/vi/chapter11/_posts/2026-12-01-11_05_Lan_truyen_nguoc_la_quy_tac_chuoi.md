---
layout: post
title: "Lan truyền ngược là quy tắc chuỗi"
chapter: '11'
order: 5
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Đồ thị tính toán, lan truyền xuôi và ngược, chứng minh công thức cộng gradient qua các nhánh; gradient của nơ-ron logistic và của một mạng hai lớp tính bằng tay; kiểm tra gradient bằng sai phân."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu bài học.** Sau bài này bạn có thể:

- giải thích sự khác biệt về chi phí giữa tính đạo hàm theo chiều xuôi và chiều ngược (backpropagation);
- vẽ đồ thị tính toán của một biểu thức và thực hiện lượt xuôi, lượt ngược;
- chứng minh quy tắc "cộng gradient qua các nhánh" từ quy tắc chuỗi nhiều biến;
- tính tay gradient của nơ-ron logistic, mạng hai lớp và kiểm tra lại bằng sai phân trung tâm.

</div>

## 1. Bài toán mở đầu: Làm sao tính gradient cho hàng triệu tham số cùng lúc?

Một mạng nơ-ron hiện đại có hàm mất mát $L(w_1, w_2, \dots, w_N)$ với $N$ có thể lên tới hàng triệu hoặc hàng tỷ tham số. Để chạy gradient descent, ở **mỗi bước** ta cần tính toàn bộ $N$ đạo hàm riêng $\dfrac{\partial L}{\partial w_1}, \dots, \dfrac{\partial L}{\partial w_N}$.

Nếu tính theo kiểu thông thường (cho từng $w_i$ nhích một lượng nhỏ $\varepsilon$, hoặc chạy quy tắc chuỗi theo chiều xuôi cho từng $w_i$), ta phải chạy qua mạng tới **$N$ lần** cho mỗi bước cập nhật.

**Câu hỏi:** Tại sao các thư viện như PyTorch hay JAX chỉ cần **một lượt xuôi và một lượt ngược** là thu được toàn bộ $N$ đạo hàm riêng cùng lúc? Cơ sở toán học của thuật toán **lan truyền ngược (backpropagation)** là gì?

## 2. Trực giác: Đồ thị tính toán và sự tái sử dụng phép tính

![Đồ thị tính toán minh họa lan truyền ngược là quy tắc chuỗi]({{ site.baseurl }}/img/chapter11/11_05_backprop_comp_graph.svg)
*Lượt xuôi (xanh) tính các giá trị trung gian; lượt ngược (đỏ) nhân dần các đạo hàm cục bộ theo đúng quy tắc chuỗi để thu toàn bộ gradient.*

Mọi biểu thức phức tạp đều có thể tách thành chuỗi các phép toán sơ cấp (cộng, nhân, $\exp$, $\text{ReLU}$, …) biểu diễn trên một **đồ thị tính toán không chu trình**:
- **Lượt xuôi (Forward pass):** tính giá trị từng nút từ đầu vào đến đầu ra $L$, lưu lại các giá trị trung gian.
- **Lượt ngược (Backward pass):** bắt đầu từ đầu ra với $\bar L = \dfrac{\partial L}{\partial L} = 1$, đi ngược về đầu vào để tính **adjoint** $\bar v = \dfrac{\partial L}{\partial v}$ cho mọi nút $v$.

Điểm chính là: các tầng phía sau được tính $\bar w$ **trước** rồi lưu lại; mọi tham số ở tầng trước đều dùng chung các $\bar w$ đó mà không phải tính lại từ đầu.

{% include interactive-frame.html path="interactives/chapter11/computation-graph.html" title="Đồ thị tính toán: lượt xuôi và lượt ngược" description="Bấm từng bước để tính giá trị rồi adjoint của mỗi nút." height="720px" %}

### Video ngắn: Lan truyền ngược là quy tắc chuỗi

{% include reel.html src="calc-1105-backprop-chain-rule.mp4" caption="Đồ thị tính toán lượt xuôi và lượt ngược truyền gradient qua quy tắc chuỗi giúp tính đạo hàm hàng triệu trọng số mạng nơ-ron chỉ trong một lượt, kèm ví dụ tính tay và gradcheck (video có lời, khoảng 3 phút 5 giây)." %}

{% include reel.html src="calc-1105-backprop-gradcheck-deep.mp4" caption="Chuyên sâu: Ba cổng gradient (+, ×, max), quy tắc cộng nhánh đa biến, đạo hàm nơ-ron sigmoid dùng lại đầu ra cache và kiểm tra gradient số bằng sai phân trung tâm float64 (video có lời, khoảng 3 phút 3 giây)." %}

## 3. Định lý chính và Chứng minh

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Lan truyền ngược trên đồ thị tính toán).** Trong đồ thị tính toán không có chu trình với đầu ra vô hướng $L$, với mọi nút $v\ne L$:

$$\bar v=\sum_{w:\ v\to w}\bar w\,\frac{\partial w}{\partial v},$$

trong đó $\partial w/\partial v$ là đạo hàm riêng *cục bộ* của phép toán tạo ra $w$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xem $L$ là hàm của nút $v$ thông qua tất cả các nút con trực tiếp $w_1,\dots,w_k$ mà $v$ trỏ tới: mọi thay đổi ở $v$ (giữ nguyên các nhánh độc lập) chỉ truyền tới $L$ qua $w_1,\dots,w_k$. Theo quy tắc chuỗi nhiều biến trung gian (bài 11_01):

$$\frac{\partial L}{\partial v}=\sum_{i=1}^k\frac{\partial L}{\partial w_i}\frac{\partial w_i}{\partial v}.$$

Duyệt các nút theo thứ tự tôpô ngược (từ $L$ về đầu vào), tại thời điểm tính $\bar v$ thì toàn bộ $\bar w_i$ đã được tính sẵn. Quy nạp theo thứ tự tôpô ngược khẳng định công thức tính đúng mọi adjoint chỉ trong đúng một lượt qua mỗi cạnh.
</div>

**So sánh chi phí:**
- **Forward mode:** mỗi lượt tính được $1$ cột của Jacobian $\implies$ cần $N$ lượt để có đủ $\nabla L$ cho $N$ tham số.
- **Reverse mode (Backprop):** mỗi lượt ngược tính được $1$ hàng của Jacobian; vì đầu ra $L$ chỉ có **$1$ chiều** ($\mathbb{R}^N \to \mathbb{R}$), **chỉ cần $1$ lượt ngược duy nhất** để thu được toàn bộ $N$ đạo hàm riêng.

## 4. Thí nghiệm tính tay từng bước

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Biểu thức đại số).** Tính $\nabla f$ cho $f=(x+y)z$ tại $(x,y,z)=(-2,5,-4)$.
- *Lượt xuôi:* $q=x+y=3$, $f=qz=-12$.
- *Lượt ngược:* $\bar f=1$; $\bar z=q=3$; $\bar q=z=-4$; $\bar x=\bar q\cdot 1=-4$, $\bar y=\bar q\cdot 1=-4$.
Nhận xét trực giác: nút cộng `$+$` chia đều gradient ra các nhánh; nút nhân `$\times$` đổi chéo giá trị của hai nhánh.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nơ-ron logistic + cross-entropy).** $z=wx+b$, $a=\sigma(z)=\dfrac1{1+e^{-z}}$, $L=-[y\ln a+(1-y)\ln(1-a)]$. Vì $\sigma'=\sigma(1-\sigma)$:

$$\bar z=\Big(-\frac ya+\frac{1-y}{1-a}\Big)a(1-a)=a-y,\qquad\bar w=(a-y)x,\qquad\bar b=a-y.$$

Thử số với $x=2$, $w=0.5$, $b=-0.5$, $y=1$: $z=0.5$, $a\approx 0.6225$, $L\approx 0.4741$, $\bar w\approx -0.7551$, $\bar b\approx -0.3775$. Gradient âm nên gradient descent sẽ tăng $w$ và $b$, đẩy xác suất dự đoán $a$ tiến về $1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Mạng hai lớp tính tay).** Đầu vào $x=(1,2)$, lớp ẩn $h=\operatorname{ReLU}(W x)$ với $W=\begin{pmatrix}1&-1\\0.5&0.5\end{pmatrix}$, đầu ra $\hat y=v\cdot h$ với $v=(2,1)$, mất mát $L=\tfrac12(\hat y-y)^2$, $y=1$.
- *Lượt xuôi:* $Wx=(-1,1.5)$, $h=(0,1.5)$, $\hat y=1.5$, $L=0.125$.
- *Lượt ngược:* $\bar{\hat y}=\hat y-y=0.5$; $\bar v=0.5\,h=(0,0.75)$; $\bar h=0.5\,v=(1,0.5)$; qua ReLU (đạo hàm $0$ nếu đầu vào âm, $1$ nếu dương): $\overline{Wx}=(0,0.5)$; cuối cùng $\bar W=\overline{Wx}\,x^\top=\begin{pmatrix}0&0\\0.5&1\end{pmatrix}$.

Hàng đầu của $\bar W$ bằng $0$ vì nơ-ron thứ nhất bị "tắt" ($\text{ReLU}(-1) = 0$), chặn hoàn toàn tín hiệu gradient chảy ngược qua nó.
</div>

## 5. Ứng dụng: Kiểm tra gradient bằng sai phân

Khi tự cài đặt lượt ngược cho một phép toán mới, ta luôn kiểm tra lại bằng công thức **sai phân trung tâm** (bài 08_06):

$$\frac{\partial L}{\partial \theta_i} \approx \frac{L(\theta+\varepsilon e_i)-L(\theta-\varepsilon e_i)}{2\varepsilon},$$

có sai số $O(\varepsilon^2)$. Với Ví dụ 3, chọn $\varepsilon=10^{-6}$ cho $\bar W$ và $\bar v$ khớp với lượt ngược tới $10^{-10}$. Các framework như PyTorch hay JAX cài sẵn đạo hàm cục bộ cho từng phép toán sơ cấp và ghép chúng tự động bằng đúng Định lý 1.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Chạy lượt xuôi và ngược cho $f=(x+2y)^2$ tại $(1,1)$.
2. Tính $\partial L/\partial w$ và $\partial L/\partial b$ cho $\hat y=wx+b$, $L=(\hat y-y)^2$ với $x=3$, $w=1$, $b=0$, $y=2$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. $q=3$, $f=9$; $\bar q=2q=6$; $\bar x=6$, $\bar y=12$.
2. $\hat y=3$, $L=1$, $\bar{\hat y}=2(\hat y-y)=2$, $\bar w=2x=6$, $\bar b=2$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chứng minh $\sigma'(z)=\sigma(z)(1-\sigma(z))$.
4. Tính $f'(3)$ cho $f=x\cdot x+x$ bằng đồ thị tính toán, trong đó nút $x$ có ba cạnh đi ra.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\sigma'=\dfrac{e^{-z}}{(1+e^{-z})^2}=\sigma\cdot\dfrac{e^{-z}}{1+e^{-z}}=\sigma(1-\sigma)$.
4. Ba nhánh đóng góp $x+x+1$, tổng $2x+1=7$, khớp với đạo hàm $x^2+x$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Softmax $p_i=e^{z_i}/\sum_je^{z_j}$, mất mát $L=-\sum_ky_k\ln p_k$ với $\sum_ky_k=1$. Chứng minh $\partial L/\partial z_i=p_i-y_i$.
6. Một mạng có $n$ tham số đầu vào và hàm mất mát $1$ đầu ra thực. So sánh số lượt cần thiết cho forward mode và reverse mode để tính toàn bộ gradient; khi nào forward mode có lợi hơn?
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\ln p_k=z_k-\ln\sum_je^{z_j}$ nên $\partial\ln p_k/\partial z_i=\delta_{ki}-p_i$; do đó $\partial L/\partial z_i=-\sum_ky_k(\delta_{ki}-p_i)=p_i-y_i$.
6. Forward mode cần $n$ lượt, reverse mode chỉ cần $1$ lượt xuôi + $1$ lượt ngược. Forward mode có lợi khi số đầu vào ít hơn nhiều so với số đầu ra (ví dụ $\mathbb{R}^1 \to \mathbb{R}^m$).
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. Tại sao trong thực tế người ta không dùng thẳng công thức sai phân trung tâm để huấn luyện mạng nơ-ron mà chỉ dùng nó để *kiểm tra* bộ lan truyền ngược trên mạng nhỏ?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Sai phân trung tâm cần tới $2N$ lần chạy lượt xuôi cho $N$ tham số (quá chậm với $N = 10^6$), ngoài ra còn chịu sai số làm tròn dấu phẩy động khi $\varepsilon$ quá nhỏ. Reverse mode vừa chính xác giải tích vừa chỉ tốn $O(1)$ lượt.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Trong Ví dụ 3, nếu thay ReLU bằng $\text{LeakyReLU}(z) = \max(0.01z, z)$, điều gì thay đổi ở hàng đầu của $\bar W$, và vì sao điều này giúp tránh hiện tượng "nơ-ron chết" (dying ReLU)?
{: start="8"}

## Bài tập tổng hợp Demidovich (Chương 11)

Tuyển chọn $10$ bài tập Quy tắc chuỗi, Gradient, Hàm ẩn và Taylor nhiều biến từ Demidovich (Chương 6, §5–§10):

1. Cho $z = u^2 + v^2$ với $u = x + y$, $v = x - y$. Tính $\dfrac{\partial z}{\partial x}$ và $\dfrac{\partial z}{\partial y}$.
2. Cho $z = e^{xy}$ với $x = \cos t$, $y = \sin t$. Tính $\dfrac{dz}{dt}$.
3. Tính gradient $\nabla f(1, 2, -1)$ của $f(x, y, z) = x^2 y + y z^3$.
4. Tính đạo hàm có hướng của $f(x, y) = x^2 - y^2$ tại $(3, 4)$ theo hướng $\vec{v} = (3, 4)$.
5. Tìm hướng tăng nhanh nhất của $f(x, y) = \ln(x^2 + y^2)$ tại $(1, 1)$.
6. Tính $y'(x)$ từ phương trình hàm ẩn $x e^y + y e^x - 1 = 0$.
7. Tính $\dfrac{\partial z}{\partial x}$ và $\dfrac{\partial z}{\partial y}$ từ phương trình $x^2 + y^2 + z^2 = 3xyz$.
8. Tính ma trận Jacobi của phép biến đổi tọa độ cực $x = r\cos\varphi$, $y = r\sin\varphi$.
9. Khai triển Taylor bậc $2$ của $f(x, y) = e^x \cos y$ quanh $(0, 0)$.
10. Chứng minh hàm $z = f(x - at)$ thỏa phương trình truyền sóng một chiều $\dfrac{\partial z}{\partial t} + a\dfrac{\partial z}{\partial x} = 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Demidovich Ch. 11)</summary>

1. $z_x = 4x$, $z_y = 4y$ (vì $z = 2x^2 + 2y^2$).
2. $e^{\cos t \sin t}(\cos^2 t - \sin^2 t) = e^{\frac{1}{2}\sin 2t}\cos 2t$.
3. $\nabla f = (2xy, x^2 + z^3, 3yz^2)\big|_{(1,2,-1)} = (4, 0, 6)$.
4. $\nabla f(3, 4) = (6, -8)$, $\vec{u} = (\tfrac{3}{5}, \tfrac{4}{5}) \implies D_{\vec{u}}f = \dfrac{18 - 32}{5} = -\dfrac{14}{5}$.
5. $\nabla f(1, 1) = (1, 1)$.
6. $y' = -\dfrac{e^y + y e^x}{x e^y + e^x}$.
7. $z_x = \dfrac{3yz - 2x}{2z - 3xy}$, $z_y = \dfrac{3xz - 2y}{2z - 3xy}$.
8. $\det J = r$.
9. $1 + x + \dfrac{x^2 - y^2}{2}$.
10. $z_t = -a f'(x-at)$, $z_x = f'(x-at) \implies z_t + a z_x = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Lan truyền ngược:** tính adjoint $\bar v=\sum\bar w\,\partial w/\partial v$ theo thứ tự tôpô ngược từ đầu ra về đầu vào.
- Bản chất toán học chính là **quy tắc chuỗi**, với chi phí chỉ ngang một lượt tính hàm bất kể số tham số.
- Phép cộng chia đều gradient, phép nhân đổi chéo giá trị, ReLU âm chặn đứng gradient.
- Luôn kiểm chứng bộ lan truyền ngược bằng sai phân trung tâm.
</div>
