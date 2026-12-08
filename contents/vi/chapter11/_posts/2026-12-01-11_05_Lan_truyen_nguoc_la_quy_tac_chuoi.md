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

- vẽ đồ thị tính toán của một biểu thức và chạy lượt xuôi, lượt ngược;
- chứng minh quy tắc "cộng gradient qua các nhánh" từ quy tắc chuỗi;
- tính tay gradient của một nơ-ron logistic và một mạng hai lớp nhỏ;
- kiểm tra gradient bằng sai phân trung tâm.

</div>

## Vì sao cần bài này

Mọi mạng nơ-ron được huấn luyện bằng gradient descent, và gradient được tính bằng thuật toán **lan truyền ngược** (backpropagation). Thuật toán này không có gì mới ngoài quy tắc chuỗi (bài 11_01), được sắp xếp khéo để tính toàn bộ gradient với chi phí cỡ một lần tính hàm.

## Đồ thị tính toán

Một biểu thức được tách thành các phép toán sơ cấp; mỗi nút là một biến trung gian, mỗi cạnh $v\to w$ nghĩa là $w$ được tính trực tiếp từ $v$. **Lượt xuôi** tính giá trị các nút theo thứ tự. **Lượt ngược** tính $\bar v=\partial L/\partial v$ (gọi là *adjoint* của $v$) từ nút cuối về đầu, bắt đầu với $\bar L=1$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Trong đồ thị tính toán không có chu trình với đầu ra $L$, với mọi nút $v\ne L$:

$$\bar v=\sum_{w:\ v\to w}\bar w\,\frac{\partial w}{\partial v},$$

trong đó $\partial w/\partial v$ là đạo hàm riêng *cục bộ* của phép toán tạo ra $w$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xem $L$ là hàm của $v$ qua các nút con $w_1,\dots,w_k$ của $v$: thay đổi $v$ (giữ nguyên các nút không phụ thuộc $v$) chỉ ảnh hưởng tới $L$ thông qua $w_1,\dots,w_k$. Quy tắc chuỗi nhiều biến trung gian (bài 11_01) cho $\dfrac{\partial L}{\partial v}=\sum_i\dfrac{\partial L}{\partial w_i}\dfrac{\partial w_i}{\partial v}$. Duyệt các nút theo thứ tự tôpô ngược thì mọi $\bar w_i$ đã được tính trước $\bar v$, nên công thức tính được tất cả adjoint (quy nạp theo thứ tự đó).
</div>

Mỗi cạnh chỉ được dùng một lần ở lượt ngược, nên chi phí lượt ngược cùng bậc với lượt xuôi, bất kể có bao nhiêu tham số. Nếu tính từng đạo hàm riêng theo chiều xuôi (forward mode) thì cần một lượt cho mỗi tham số.

{% include interactive-frame.html path="interactives/chapter11/computation-graph.html" title="Đồ thị tính toán: lượt xuôi và lượt ngược" description="Bấm từng bước để tính giá trị rồi adjoint của mỗi nút." height="720px" %}

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $f=(x+y)z$ tại $(x,y,z)=(-2,5,-4)$. Lượt xuôi: $q=x+y=3$, $f=qz=-12$. Lượt ngược: $\bar f=1$; $\bar z=q=3$; $\bar q=z=-4$; $\bar x=\bar q\cdot1=-4$, $\bar y=-4$. Phép cộng "chia đều" gradient, phép nhân "đổi chéo" giá trị.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nơ-ron logistic).** $z=wx+b$, $a=\sigma(z)=\dfrac1{1+e^{-z}}$, $L=-[y\ln a+(1-y)\ln(1-a)]$. Vì $\sigma\'=\sigma(1-\sigma)$,

$$\bar z=\Big(-\frac ya+\frac{1-y}{1-a}\Big)a(1-a)=a-y,\qquad\bar w=(a-y)x,\qquad\bar b=a-y.$$

Với $x=2$, $w=0.5$, $b=-0.5$, $y=1$: $z=0.5$, $a\approx0.6225$, $L\approx0.4741$, $\bar w\approx-0.7551$, $\bar b\approx-0.3775$. Gradient âm nên gradient descent tăng $w$ và $b$, đẩy $a$ về phía 1.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Mạng hai lớp tính tay).** Đầu vào $x=(1,2)$, lớp ẩn $h=\operatorname{ReLU}(W x)$ với $W=\begin{pmatrix}1&-1\\\\0.5&0.5\end{pmatrix}$, đầu ra $\hat y=v\cdot h$ với $v=(2,1)$, mất mát $L=\tfrac12(\hat y-y)^2$, $y=1$.

*Lượt xuôi:* $Wx=(-1,1.5)$, $h=(0,1.5)$, $\hat y=1.5$, $L=0.125$.

*Lượt ngược:* $\bar{\hat y}=\hat y-y=0.5$; $\bar v=0.5\,h=(0,0.75)$; $\bar h=0.5\,v=(1,0.5)$; qua ReLU (đạo hàm 0 nếu đầu vào âm, 1 nếu dương): $\overline{Wx}=(0,0.5)$; cuối cùng $\bar W=\overline{Wx}\,x^\top=\begin{pmatrix}0&0\\\\0.5&1\end{pmatrix}$.

Hàng đầu của $\bar W$ bằng 0 vì nơ-ron thứ nhất "tắt" (ReLU của số âm): không có tín hiệu nào chảy ngược qua nó.
</div>

## Ứng dụng: kiểm tra gradient

Khi tự viết lượt ngược, ta so sánh với sai phân trung tâm $\dfrac{L(\theta+\varepsilon e_i)-L(\theta-\varepsilon e_i)}{2\varepsilon}$, sai số $O(\varepsilon^2)$ (bài 08_06). Với ví dụ 3, $\varepsilon=10^{-6}$ cho $\bar W$ và $\bar v$ khớp tới khoảng $10^{-10}$. Các thư viện như PyTorch, JAX cài sẵn lượt ngược cho từng phép toán sơ cấp và ghép chúng bằng đúng định lý 1.

## Bài tập

**Cơ bản.**

1. Chạy lượt xuôi và ngược cho $f=(x+2y)^2$ tại $(1,1)$.
2. Tính $\partial L/\partial w$ và $\partial L/\partial b$ cho $\hat y=wx+b$, $L=(\hat y-y)^2$ với $x=3$, $w=1$, $b=0$, $y=2$.

<details markdown="1">
<summary>Đáp án</summary>

1. $q=3$, $f=9$; $\bar q=2q=6$; $\bar x=6$, $\bar y=12$.
2. $\hat y=3$, $L=1$, $\bar{\hat y}=2(\hat y-y)=2$, $\bar w=2x=6$, $\bar b=2$.

</details>

**Trung bình.**

3. Chứng minh $\sigma\'(z)=\sigma(z)(1-\sigma(z))$.
4. Tính $f\'(3)$ cho $f=x\cdot x+x$ bằng đồ thị tính toán, trong đó nút $x$ có ba cạnh đi ra.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\sigma\'=\dfrac{e^{-z}}{(1+e^{-z})^2}=\sigma\cdot\dfrac{e^{-z}}{1+e^{-z}}=\sigma(1-\sigma)$.
4. Ba nhánh đóng góp $x+x+1$, tổng $2x+1=7$, đúng như định lý 1 dự đoán.
{: start="3"}

</details>

**Nâng cao.**

5. Softmax $p_i=e^{z_i}/\sum_je^{z_j}$, mất mát $L=-\sum_ky_k\ln p_k$ với $\sum_ky_k=1$. Chứng minh $\partial L/\partial z_i=p_i-y_i$.
6. Một mạng có $n$ tham số và hàm mất mát một số thực. So sánh số lượt cần cho forward mode và reverse mode để tính toàn bộ gradient; khi nào forward mode có lợi?
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. $\ln p_k=z_k-\ln\sum_je^{z_j}$ nên $\partial\ln p_k/\partial z_i=\delta_{ki}-p_i$; do đó $\partial L/\partial z_i=-\sum_ky_k(\delta_{ki}-p_i)=p_i-y_i$.
6. Forward mode cần $n$ lượt, reverse mode cần một lượt xuôi và một lượt ngược. Forward mode có lợi khi số đầu vào ít hơn số đầu ra (Jacobian "cao và hẹp").
{: start="5"}

</details>

## Bài tập tổng hợp Demidovich (Chương 11)

Tuyển chọn $10$ bài tập Quy tắc chuỗi, Gradient, Hàm ẩn và Taylor nhiều biến từ Demidovich (Chương 6, §5–§10):

1. Cho $z = u^2 + v^2$ với $u = x + y$, $v = x - y$. Tính $\dfrac{\partial z}{\partial x}$ và $\dfrac{\partial z}{\partial y}$.
2. Cho $z = e^{xy}$ với $x = \cos t$, $y = \sin t$. Tính $\dfrac{dz}{dt}$.
3. Tính gradient $\nabla f(1, 2, -1)$ của $f(x, y, z) = x^2 y + y z^3$.
4. Tính đạo hàm có hướng của $f(x, y) = x^2 - y^2$ tại $(3, 4)$ theo hướng $\vec{v} = (3, 4)$.
5. Tìm hướng tăng nhanh nhất của $f(x, y) = \ln(x^2 + y^2)$ tại $(1, 1)$.
6. Tính $y'(x)$ từ phương trình hàm ẩn $x e^y + y e^x - 1 = 0$.
7. Tính $\dfrac{\partial z}{\partial x}$ và $\dfrac{\partial z}{\partial y}$ từ phương trình $x^2 + y^2 + z^2 = 3xyz$.
8. Tính ma trận Jacobi của phép biến đổi toạ độ cực $x = r\cos\varphi$, $y = r\sin\varphi$.
9. Khai triển Taylor bậc $2$ của $f(x, y) = e^x \cos y$ quanh $(0, 0)$.
10. Chứng minh hàm $z = f(x - at)$ thoả phương trình truyền sóng một chiều $\dfrac{\partial z}{\partial t} + a\dfrac{\partial z}{\partial x} = 0$.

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
- Lan truyền ngược: tính adjoint $\bar v=\sum\bar w\,\partial w/\partial v$ theo thứ tự tôpô ngược.
- Đây chính là quy tắc chuỗi; chi phí cùng bậc với một lần tính hàm.
- Cộng chia đều gradient, nhân đổi chéo giá trị, ReLU tắt thì chặn gradient.
- Nơ-ron logistic với cross-entropy: $\bar z=a-y$; luôn kiểm tra bằng sai phân trung tâm.
</div>
