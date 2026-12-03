EN = {
 'Mô hình một nơron: $u=w\\,x$, $z=u+b$, $a=\\sigma(z)=\\dfrac{1}{1+e^{-z}}$, mất mát $L=(a-y)^2$. <b>Lượt xuôi</b> tính giá trị từng nút từ trái sang phải (số đen). <b>Lượt ngược</b> đi từ $L$ về trái, tính adjoint $\\bar v=\\partial L/\\partial v$ (số đỏ) bằng quy tắc chuỗi: adjoint của một nút bằng adjoint của nút sau nhân đạo hàm cục bộ trên cạnh (ghi trên cạnh).':
  r'A one-neuron model: $u=w\,x$, $z=u+b$, $a=\sigma(z)=\dfrac{1}{1+e^{-z}}$, loss $L=(a-y)^2$. The <b>forward pass</b> computes each node from left to right (black numbers). The <b>backward pass</b> goes from $L$ back to the left, computing adjoints $\bar v=\partial L/\partial v$ (red numbers) by the chain rule: the adjoint of a node is the adjoint of the next node times the local derivative on the edge (written on the edge).',
 'Cuối cùng ta có $\\partial L/\\partial w$ và $\\partial L/\\partial b$, đúng thứ cần cho một bước gradient descent. Readout so sánh với đạo hàm tính bằng sai phân.':
  r'At the end we have $\partial L/\partial w$ and $\partial L/\partial b$, exactly what one gradient descent step needs. The readout compares them with finite-difference derivatives.',
 'Lan truyền ngược trên đồ thị tính toán': 'Backpropagation on a computation graph', 'nhãn y': 'label y', 'Lượt xuôi ▶': 'Forward ▶', '◀ Lượt ngược': '◀ Backward',
 'Lượt xuôi:': 'Forward:', '/4 nút': '/4 nodes', 'Lượt ngược:': 'Backward:', '/6 nút': '/6 nodes', 'Kiểm tra bằng sai phân: ∂L/∂w ≈': 'Finite-difference check: ∂L/∂w ≈',
}
