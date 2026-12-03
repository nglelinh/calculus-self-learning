# More SPEC entries for embed.py (exec'd there).
U = ' (UI in Vietnamese).'
SPEC += [
 ('04_01', r'riemann-sum', 'interactives/chapter04/riemann-sum.html', 'Tổng Riemann', 'Riemann sums',
  'Chọn hàm, số đoạn n và kiểu điểm mẫu; so tổng với tích phân đúng.', 'Pick a function, n and the sample points; compare the sum with the exact integral' + U, '720px'),
 ('04_05', r'numerical-integration', 'interactives/chapter04/numerical-integration.html', 'So sánh các công thức gần đúng', 'Comparing the numerical rules',
  'Trái, giữa, hình thang, Simpson và sai số theo n trên thang log–log.', 'Left, midpoint, trapezoid and Simpson, with the error against n on log–log axes' + U, '680px'),
 ('05_03', r'partial-fractions', 'interactives/chapter05/partial-fractions.html', 'Phân tích thành phân thức đơn giản', 'Partial fraction decomposition',
  'Đổi tử số và các nghiệm của mẫu, xem từng bước tìm hệ số.', 'Change the numerator and the roots of the denominator and follow each step' + U, '760px'),
 ('05_05', r'improper-integral', 'interactives/chapter05/improper-integral.html', 'Tích phân suy rộng của 1/xᵖ', 'Improper integrals of 1/xᵖ',
  'Kéo cận ra xa và kéo p qua ngưỡng 1.', 'Push the limit outward and move p across 1' + U, '680px'),
 ('06_01', r'solid-of-revolution', 'interactives/chapter06/solid-of-revolution.html', 'Vật thể tròn xoay', 'Solids of revolution',
  'Dựng vật thể bằng đĩa hoặc vỏ trụ, tăng số lát để tổng gần thể tích đúng.', 'Build the solid from disks or shells and add slices until the sum approaches the volume' + U, '720px'),
 ('06_03', r'centroid', 'interactives/chapter06/centroid.html', 'Trọng tâm và định lý Pappus', 'Centroids and the theorem of Pappus',
  'Kéo điểm tựa tìm chỗ cân bằng; kéo trục quay để kiểm tra Pappus.', 'Drag the fulcrum to find the balance point; drag the axis to check Pappus' + U, '760px'),
 ('07_03', r'series-tests', 'interactives/chapter07/series-tests.html', 'Các tiêu chuẩn hội tụ', 'Convergence tests',
  'Tổng riêng, tỉ số, căn bậc n và so sánh với 1/nᵖ.', 'Partial sums, ratio, n-th root and comparison with 1/nᵖ' + U, '700px'),
 ('07_05', r'rearrangement', 'interactives/chapter07/rearrangement.html', 'Sắp xếp lại để được tổng L', 'Rearranging to reach a sum L',
  'Chọn L, thuật toán tham lam đưa tổng riêng về L.', 'Choose L; the greedy rearrangement drives the partial sums to L' + U, '700px'),
]
SPEC += [
 ('08_01', r'taylor_series', 'interactives/chapter08/taylor-polynomial.html', 'Đa thức Taylor và phần dư', 'Taylor polynomials and the remainder',
  'Chọn hàm, tâm a và bậc n; đoạn đỏ là phần dư tại x.', 'Pick a function, the centre a and the degree n; the red segment is the remainder at x' + U, '720px'),
 ('08_02', r'radius-of-convergence|power_series_laurent', 'interactives/chapter08/radius-of-convergence.html', 'Bán kính và khoảng hội tụ', 'Radius and interval of convergence',
  'Tăng N: trong khoảng hội tụ các tổng riêng dồn lại, ngoài khoảng thì bùng nổ.', 'Increase N: inside the interval the partial sums settle, outside they blow up' + U, '720px'),
 ('08_03', r'taylor_series', 'interactives/chapter08/taylor-polynomial.html', 'Đa thức Maclaurin của các hàm sơ cấp', 'Maclaurin polynomials of elementary functions',
  'Để a = 0, tăng bậc n và so sánh sin x, eˣ với ln(1 + x), arctan x.', 'Keep a = 0, raise n and compare sin x, eˣ with ln(1 + x), arctan x' + U, '720px'),
 ('08_05', r'fourier_series_vs_transform', 'interactives/chapter08/fourier-partial-sums.html', 'Tổng riêng Fourier và hiện tượng Gibbs', 'Fourier partial sums and the Gibbs phenomenon',
  'Tăng số hài; so sóng vuông (hội tụ không đều) với sóng tam giác (hội tụ đều).', 'Add harmonics; compare the square wave (not uniform) with the triangle wave (uniform)' + U, '720px'),
]
SPEC += [
 ('09_01', r'vector_illustration', 'interactives/chapter09/dot-cross.html', 'Tích vô hướng và tích có hướng', 'Dot and cross products',
  'Kéo hai vectơ; xem góc, hình chiếu và diện tích hình bình hành.', 'Drag the two vectors; watch the angle, the projection and the parallelogram area' + U, '720px'),
 ('09_03', r'parametric-curve', 'interactives/chapter09/parametric-curve.html', 'Đường cong tham số', 'Parametric curves',
  'Cho t chạy: vectơ tiếp tuyến, độ dài cung và đường tròn mật tiếp.', 'Let t run: tangent vector, arc length and osculating circle' + U, '720px'),
 ('09_04', r'polar-curves', 'interactives/chapter09/polar-curves.html', 'Đường cong cực và diện tích', 'Polar curves and area',
  'Vẽ dần r = f(θ) và cộng diện tích các hình quạt.', 'Trace r = f(θ) and add up the areas of the sectors' + U, '720px'),
 ('09_05', r'quadric-surfaces', 'interactives/chapter09/quadric-surfaces.html', 'Mặt bậc hai và lát cắt', 'Quadric surfaces and their traces',
  'Chọn loại mặt, kéo a, b, c và mặt phẳng z = k.', 'Pick a surface, drag a, b, c and the plane z = k' + U, '700px'),
 ('09_06', r'kinematics_dynamics', 'interactives/chapter09/motion-in-space.html', 'Vận tốc và gia tốc', 'Velocity and acceleration',
  'Gia tốc tách thành phần tiếp tuyến và pháp tuyến.', 'Acceleration split into tangential and normal parts' + U, '700px'),
]
SPEC += [
 ('10_01', r'level_curves', 'interactives/chapter10/level-curves.html', 'Đồ thị và đường mức', 'Graphs and level curves',
  'Mặt z = f(x, y), mặt phẳng z = c và các đường mức tương ứng.', 'The surface z = f(x, y), the plane z = c and the matching level curves' + U, '700px'),
 ('10_02', r'limit-two-paths', 'interactives/chapter10/limit-two-paths.html', 'Tiến về gốc theo nhiều đường', 'Approaching the origin along several paths',
  'So sánh giới hạn dọc đường thẳng, parabol và xoắn ốc.', 'Compare the limits along a line, a parabola and a spiral' + U, '720px'),
 ('10_03', r'differentiation_multidimension', 'interactives/chapter10/tangent-plane.html', 'Mặt phẳng tiếp xúc', 'The tangent plane',
  'Kéo (x₀, y₀); hai lát cắt cho f_x và f_y.', 'Move (x₀, y₀); the two slices give f_x and f_y' + U, '720px'),
 ('11_02', r'gradient_illustration', 'interactives/chapter11/gradient-directional.html', 'Đạo hàm theo hướng và gradient', 'Directional derivative and gradient',
  'Kéo điểm và xoay hướng u; D_u f lớn nhất theo hướng gradient.', 'Drag the point and turn u; D_u f peaks in the gradient direction' + U, '700px'),
 ('11_02', r'gradient_descent_demo', 'interactives/chapter11/gradient-descent.html', 'Đi xuống theo gradient', 'Gradient descent',
  'Đổi tốc độ học và điểm xuất phát, xem đường đi và giá trị f.', 'Change the learning rate and the start point; watch the path and f' + U, '700px'),
 ('11_05', r'computation-graph', 'interactives/chapter11/computation-graph.html', 'Đồ thị tính toán: lượt xuôi và lượt ngược', 'Computation graph: forward and backward passes',
  'Bấm từng bước để tính giá trị rồi adjoint của mỗi nút.', 'Step through the node values, then the adjoints' + U, '720px'),
]
SPEC += [
 ('12_01', r'hessian-classifier|convex_functions_multivariable', 'interactives/chapter12/hessian-classifier.html', 'Hessian và loại điểm tới hạn', 'The Hessian and the type of a critical point',
  'Kéo điểm, xem Hessian, hai trị riêng và màu theo loại; nền xanh lá phủ kín nghĩa là hàm lồi.', 'Drag the point to see the Hessian, its eigenvalues and the type; an all-green background means a convex function' + U, '720px'),
 ('12_03', r'lagrangian_kkt_conditions', 'interactives/chapter12/lagrange.html', 'Nhân tử Lagrange', 'Lagrange multipliers',
  'Đi dọc ràng buộc; tại cực trị ∇f song song với ∇g.', 'Move along the constraint; at an extremum ∇f is parallel to ∇g' + U, '700px'),
 ('12_04', r'least_squares_problems', 'interactives/chapter12/least-squares.html', 'Khớp đường thẳng bằng bình phương tối thiểu', 'Fitting a line by least squares',
  'Kéo điểm dữ liệu, chỉnh a, b và so với nghiệm tối ưu; thử thêm ridge.', 'Drag the data, tune a and b and compare with the optimum; try ridge too' + U, '720px'),
]
SPEC += [
 ('13_02', r'double-integral', 'interactives/chapter13/double-integral.html', 'Cận của tích phân kép và đổi thứ tự', 'Limits of a double integral and changing the order',
  'Kéo đường cắt dọc hoặc ngang để đọc cận trong; hai thứ tự cho cùng kết quả.', 'Move a vertical or horizontal cut to read the inner limits; both orders agree' + U, '700px'),
 ('13_03', r'matrix_transformations|change-of-variables', 'interactives/chapter13/change-of-variables.html', 'Lưới đổi biến và hệ số |J|', 'Change-of-variables grids and |J|',
  'Toạ độ cực, phép tuyến tính, (u² − v², 2uv): so diện tích ô ảnh với |J|·ΔuΔv.', 'Polar, linear and (u² − v², 2uv) maps: compare the image cell area with |J|·ΔuΔv' + U, '720px'),
 ('13_04', r'triple-integral-regions', 'interactives/chapter13/triple-integral-regions.html', 'Cận theo z và hình chiếu D', 'Limits in z and the shadow D',
  'Kéo điểm trong D; đường thẳng đứng cho cận trong theo z.', 'Drag a point in D; the vertical line gives the inner limits in z' + U, '740px'),
]
SPEC += [
 ('14_01', r'vector_calculus_fields', 'interactives/chapter14/vector-field.html', 'Trường vectơ, divergence và curl', 'Vector fields, divergence and curl',
  'Thả hạt để xem đường dòng; kéo vòng tròn nhỏ để đo div và curl.', 'Release particles to see streamlines; drag the small circle to measure div and curl' + U, '720px'),
 ('14_03', r'line-integral-work', 'interactives/chapter14/line-integral-work.html', 'Công dọc đường đi', 'Work along a path',
  'Uốn đường đi giữa A và B; so trường bảo toàn với không bảo toàn.', 'Bend the path from A to B; compare conservative and non-conservative fields' + U, '720px'),
 ('15_03', r'surface-flux', 'interactives/chapter15/surface-flux.html', 'Thông lượng qua mặt', 'Flux through a surface',
  'Các ô tô màu theo dấu F · n; tổng của chúng là thông lượng.', 'Cells coloured by the sign of F · n; their sum is the flux' + U, '720px'),
 ('15_04', r'stokes-vs-line', 'interactives/chapter15/stokes-vs-line.html', 'Hai vế của định lý Stokes', 'Both sides of Stokes\' theorem',
  'Đổi mặt bằng h và k; lưu số trên biên và thông lượng của curl vẫn bằng nhau.', 'Change the surface with h and k; the circulation and the curl flux stay equal' + U, '700px'),
]
