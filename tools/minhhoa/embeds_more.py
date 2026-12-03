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
