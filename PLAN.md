# Kế hoạch khoá Giải tích 1 và 2

Repo: `nglelinh/calculus-self-learning`. Site: `https://nglelinh.github.io/calculus-self-learning/`.
Trạng thái: mới có khung (Jekyll, hai ngôn ngữ). Chưa có bài học nào. Tệp này là kế hoạch, chưa phải nội dung.

## 1. Mục tiêu và điều kiện đầu vào

**Đối tượng.** Sinh viên năm nhất, năm hai khối kỹ thuật và công nghệ (mức IUH). Học theo hai học phần: Giải tích 1 (chương 0–8) và Giải tích 2 (chương 9–15).

**Mục tiêu.** Học xong, người học:
1. Tính được giới hạn, đạo hàm, tích phân (xác định, bất định, suy rộng), tổng chuỗi và khai triển Taylor của các hàm thường gặp.
2. Đọc và tự viết được chứng minh giải tích ở mức ε–δ cho các kết quả cơ bản (giới hạn, liên tục, định lý giá trị trung bình, hội tụ chuỗi).
3. Tính đạo hàm riêng, gradient, ma trận Jacobi; tìm cực trị tự do và có ràng buộc (nhân tử Lagrange).
4. Tính tích phân bội với đổi biến, tích phân đường, tích phân mặt, và dùng đúng các định lý Green, Stokes, Gauss.
5. Dùng các công cụ đó trong bài toán vật lý, kinh tế và học máy (gradient descent, hồi quy, kỳ vọng).

**Điều kiện đầu vào.** Đại số và lượng giác phổ thông, phương trình và bất phương trình, đồ thị hàm số cơ bản. Chương 0 ôn lại những phần cần dùng.
Từ chương 9 trở đi cần biết vectơ, ma trận và định thức. Phần này nằm trong khoá Đại số tuyến tính (`linear-algebra-self-learning`, đang lập kế hoạch); chương 9 nhắc lại tối thiểu để học độc lập.

**Chuẩn một bài học** (theo các khoá hiện có):
- Mỗi bài có hai bản: `contents/vi/chapterXX/_posts/` và `contents/en/chapterXX/_posts/`. Tên tệp `YYYY-MM-DD-XX_YY_Ten_bai.md`.
- Khung bài: mục tiêu → kiến thức cần nhớ → ví dụ tính tay từng bước → minh hoạ/video → bài tập → tóm tắt.
- Khối định nghĩa, định lý, bổ đề, chứng minh dùng `textbook-definition|theorem|lemma|proof` (chứng minh tự thêm ∎). Các khối này đã có sẵn trong `public/css/content-boxes.css`.
- Tiêu đề mục dùng `##` (mục con `###`), không gõ số; site tự đánh số, không kèm số bài.
- Công thức trong dòng dùng `$…$`, công thức riêng dòng dùng `$$…$$` với dòng trống trước và sau, trong khối HTML dùng `$…$`. Chạy `tools/fix_math.sh` trước khi build. Trong công thức dùng `\vert` hoặc `\lvert…\rvert` thay cho `|`, tập hợp viết `\{x \mid …\}`.
- Công cụ tương tác ghi nhãn "Minh hoạ", xây theo skill `course-explainer` (Svelte + D3, thư mục `explainers/`, bundle commit vào `public/js/explainers/`).
- Reel làm theo skill `course-manim-reel` và `course-manim-voice`, phong cách bút phát sáng. Reel chỉ render trên máy Mac của Linh.

## 2. Danh sách chương và bài

Tổng: 16 chương, 86 bài (Giải tích 1: chương 0–8, 48 bài; Giải tích 2: chương 9–15, 38 bài). Mã bài viết `chương_bài`.

| Chương | Tên | Số bài |
|---|---|---|
| 0 | Chuẩn bị: số thực, hàm số và ngôn ngữ chứng minh | 4 |
| 1 | Giới hạn và liên tục | 6 |
| 2 | Đạo hàm | 6 |
| 3 | Ứng dụng của đạo hàm | 5 |
| 4 | Tích phân xác định | 5 |
| 5 | Kỹ thuật tích phân và tích phân suy rộng | 6 |
| 6 | Ứng dụng của tích phân | 5 |
| 7 | Dãy số và chuỗi số | 5 |
| 8 | Chuỗi lũy thừa và khai triển Taylor | 6 |
| 9 | Vectơ, đường cong và mặt trong không gian | 6 |
| 10 | Hàm nhiều biến: giới hạn và đạo hàm riêng | 5 |
| 11 | Quy tắc chuỗi, gradient và hàm ẩn | 5 |
| 12 | Cực trị của hàm nhiều biến | 5 |
| 13 | Tích phân bội | 6 |
| 14 | Trường vectơ và tích phân đường | 5 |
| 15 | Tích phân mặt và các định lý Green, Stokes, Gauss | 6 |

Ở mỗi chương dưới đây, "Minh hoạ" lấy từ `~/teaching/interactive_math` ghi rõ tên tệp (xem mục 4). Phần "Xây mới" là Minh hoạ chưa có.

### Chương 0. Chuẩn bị: số thực, hàm số và ngôn ngữ chứng minh

| Bài | Mục tiêu |
|---|---|
| 00_01 Số thực, bất đẳng thức, giá trị tuyệt đối | Giải được bất phương trình có trị tuyệt đối; hiểu cận trên đúng (sup) và cận dưới đúng (inf). |
| 00_02 Hàm số và đồ thị | Phân biệt miền xác định, miền giá trị, hàm hợp, hàm ngược; biến đổi đồ thị bằng phép dịch và co giãn. |
| 00_03 Các hàm sơ cấp | Nắm tính chất và đồ thị của đa thức, mũ, logarit, lượng giác, lượng giác ngược, hyperbolic. |
| 00_04 Ngôn ngữ chứng minh trong giải tích | Đọc và phủ định được câu có ∀, ∃; dùng quy nạp, phản chứng để chuẩn bị cho ε–δ. |

- **Reel:** (1) `graph-transform`: một đồ thị sin được dịch, co, hợp với hàm khác; mỗi phép biến đổi là một "nút" sáng điều khiển đường cong. (2) `unit-circle-trig`: điểm chạy trên đường tròn đơn vị sinh ra đồ thị sin và cos.
- **Minh hoạ:** xây mới `graph-transform` (kéo thanh trượt a, b, c, d trong $y=a f(bx+c)+d$).
- **Bài tập, ứng dụng:** mô hình hoá nhiệt độ ngày đêm bằng $A\sin(\omega t+\varphi)+B$; hàm sigmoid, ReLU trong học máy là những hàm sơ cấp nào.
- **Liên kết:** Toán rời rạc (quy nạp, lượng từ, `discrete-mathematics-for-computer-science-iuh` chương 3).

### Chương 1. Giới hạn và liên tục

| Bài | Mục tiêu |
|---|---|
| 01_01 Giới hạn của hàm số: trực giác | Ước lượng giới hạn bằng bảng số và đồ thị; hiểu "tiến tới" khác với "bằng". |
| 01_02 Định nghĩa ε–δ | Chứng minh được $\lim_{x\to a} f(x)=L$ cho hàm tuyến tính và bậc hai bằng cách chọn δ theo ε. |
| 01_03 Quy tắc tính giới hạn, giới hạn một phía và ở vô cực | Dùng quy tắc tổng, tích, thương, kẹp; tính giới hạn một phía và tiệm cận. |
| 01_04 Giới hạn cơ bản, vô cùng bé và vô cùng lớn | Chứng minh $\sin x/x\to1$ và $(1+1/x)^x\to e$; so sánh bậc bằng ký hiệu $o$, $O$, tương đương. |
| 01_05 Hàm liên tục và các loại gián đoạn | Xét tính liên tục tại điểm; phân loại gián đoạn loại một, loại hai, khử được. |
| 01_06 Định lý giá trị trung gian và định lý Weierstrass | Dùng hai định lý để chứng minh phương trình có nghiệm và hàm đạt max, min trên đoạn đóng; giới thiệu liên tục đều. |

- **Reel:** (1) `epsilon-delta-game`: người chơi đưa ra dải ε quanh L, đối thủ đáp lại bằng δ; dải ε co dần, δ co theo. (2) `squeeze-sinx-over-x`: kẹp $\sin x/x$ giữa hai diện tích trên đường tròn đơn vị.
- **Minh hoạ dùng lại:** `calculus/continuity_uniform_continuity_demo.html` (ε–δ, điểm thử $x_0$), `real-analysis/continuity_differentiability.html` (ε–δ, tìm δ tối ưu). Xây mới: `limit-table` (bảng số tiến tới $a$ từ hai phía, cho 01_01).
- **Bài tập, ứng dụng:** độ chính xác của cảm biến (ε là sai số cho phép, δ là dung sai đầu vào); lỗi làm tròn khi trừ hai số gần nhau; tìm nghiệm bằng chia đôi (bisection) từ định lý giá trị trung gian.
- **Liên kết:** Tối ưu (hàm liên tục trên tập compact có cực trị), Toán rời rạc (quy tắc phủ định lượng từ).

### Chương 2. Đạo hàm

| Bài | Mục tiêu |
|---|---|
| 02_01 Định nghĩa đạo hàm | Tính đạo hàm bằng định nghĩa; hiểu là hệ số góc tiếp tuyến và tốc độ biến thiên tức thời. |
| 02_02 Quy tắc tính đạo hàm | Dùng quy tắc tổng, tích, thương, hàm hợp để đạo hàm hàm sơ cấp. |
| 02_03 Đạo hàm của hàm ngược, hàm ẩn, hàm cho bởi tham số | Tính $y'$ của hàm ngược, hàm ẩn và đường cong tham số; đạo hàm logarit. |
| 02_04 Đạo hàm cấp cao, vi phân và xấp xỉ tuyến tính | Dùng $f(x+h)\approx f(x)+f'(x)h$ ước lượng giá trị và sai số. |
| 02_05 Các định lý giá trị trung bình | Phát biểu và chứng minh Fermat, Rolle, Lagrange; dùng Lagrange để chứng minh bất đẳng thức. |
| 02_06 Quy tắc L'Hôpital và dạng vô định | Khử các dạng $0/0$, $\infty/\infty$, $0\cdot\infty$, $1^\infty$; biết khi nào không được dùng. |

- **Reel:** (1) `secant-to-tangent`: cát tuyến quay về tiếp tuyến khi $h\to0$, song song với đồng hồ tốc độ của một xe chạy trên đồ thị quãng đường. (2) `why-sin-prime-is-cos`: vận tốc của điểm chuyển động tròn đều cho ra $(\sin t)'=\cos t$. Tuỳ chọn: `mean-value-theorem` (một xe bắt buộc đạt vận tốc trung bình ở một lúc nào đó).
- **Minh hoạ dùng lại:** `calculus/differentiation.html` (tiếp tuyến, chia đôi màn hình $f$ và $f'$), `real-analysis/continuity_differentiability.html` (thương sai phân với bước $h$). Xây mới: `lhopital-limit` (hai đồ thị $f$, $g$ gần $a$ và tỉ số).
- **Bài tập, ứng dụng:** vận tốc, gia tốc (vật lý); chi phí biên, doanh thu biên (kinh tế); đạo hàm số bằng sai phân hữu hạn và sai số làm tròn (học máy, tính toán khoa học).
- **Liên kết:** Phương trình vi phân (chương 1: đạo hàm là tốc độ biến thiên), Tối ưu (điều kiện bậc nhất).

### Chương 3. Ứng dụng của đạo hàm

| Bài | Mục tiêu |
|---|---|
| 03_01 Tính đơn điệu và cực trị | Tìm khoảng tăng giảm và cực trị bằng dấu của $f'$ và $f''$. |
| 03_02 Hàm lồi, lõm và điểm uốn | Nhận biết lồi, lõm bằng $f''$; hiểu bất đẳng thức Jensen ở dạng đơn giản. |
| 03_03 Khảo sát và vẽ đồ thị hàm số | Khảo sát đầy đủ: tiệm cận, biến thiên, cực trị, uốn, bảng giá trị. |
| 03_04 Bài toán tối ưu một biến | Lập hàm mục tiêu từ đề bài thực tế và tìm max, min kể cả ở biên. |
| 03_05 Phương pháp Newton và tốc độ liên quan | Giải $f(x)=0$ bằng lặp Newton; giải bài toán các đại lượng cùng biến thiên theo thời gian. |

- **Reel:** (1) `newton-method`: tiếp tuyến cắt trục hoành, số chữ số đúng gấp đôi sau mỗi bước; so với chia đôi. (2) `optimal-can`: lon hình trụ có thể tích cố định, kéo bán kính để tìm diện tích nhỏ nhất, đồ thị đạo hàm bằng 0 đúng lúc đó.
- **Minh hoạ dùng lại:** `optimization/newtons_method_demo.html` (phần một chiều). Xây mới: `curve-sketch` (bảng biến thiên và đồ thị đồng bộ), `ladder-related-rates` (thang trượt).
- **Bài tập, ứng dụng:** tối ưu chi phí và lợi nhuận (kinh tế); đường đi nhanh nhất của ánh sáng (Fermat, định luật Snell); thang trượt, bồn nước (vật lý).
- **Liên kết:** Tối ưu (chương về Newton, điều kiện bậc hai, hàm lồi), Phương trình vi phân (chương số: Newton cho phương trình phi tuyến).

### Chương 4. Tích phân xác định

| Bài | Mục tiêu |
|---|---|
| 04_01 Diện tích và tổng Riemann | Tính xấp xỉ diện tích bằng tổng Riemann (trái, phải, giữa) và nhìn nó hội tụ khi $n\to\infty$. |
| 04_02 Tích phân xác định và tính chất | Định nghĩa tích phân; biết hàm liên tục khả tích; dùng tính tuyến tính, cộng khoảng, so sánh. |
| 04_03 Định lý cơ bản của giải tích | Hiểu và dùng hai phần của định lý: đạo hàm của $\int_a^x f$ và công thức Newton–Leibniz. |
| 04_04 Nguyên hàm và tích phân bất định | Tính nguyên hàm của các hàm cơ bản; kiểm tra bằng đạo hàm. |
| 04_05 Tích phân gần đúng | Dùng hình thang và Simpson; ước lượng sai số theo $n$. |

- **Reel:** (1) `riemann-sums`: tăng $n$ từ 4 đến vài nghìn, các hình chữ nhật mịn dần thành vùng tô; so sánh tổng trái, phải, giữa. (2) `fundamental-theorem`: một đồ thị vận tốc, diện tích tích luỹ vẽ thành đồ thị quãng đường, độ dốc của đồ thị này bằng chiều cao ban đầu.
- **Minh hoạ:** xây mới `riemann-sum` (hàm, $n$, kiểu điểm mẫu, sai số), `numerical-integration` (trái, giữa, hình thang, Simpson và log-log sai số). Chưa có tệp nào về tích phân trong `interactive_math`, nên cả hai đều xây mới.
- **Bài tập, ứng dụng:** quãng đường từ đồ thị vận tốc (vật lý); tổng chi phí từ chi phí biên (kinh tế); AUC của đường cong ROC bằng quy tắc hình thang (học máy).
- **Liên kết:** Xác suất (hàm mật độ, hàm phân phối là tích phân), Phương trình vi phân (tách biến dẫn đến nguyên hàm).

### Chương 5. Kỹ thuật tích phân và tích phân suy rộng

| Bài | Mục tiêu |
|---|---|
| 05_01 Đổi biến | Chọn phép đổi biến và đổi cận đúng; nhận ra khi nào đổi biến có lợi. |
| 05_02 Tích phân từng phần | Dùng công thức $\int u\,dv=uv-\int v\,du$, quy tắc chọn $u$, các tích phân lặp. |
| 05_03 Tích phân hàm hữu tỉ | Phân tích phân thức hữu tỉ thành các phân thức đơn giản rồi tích phân. |
| 05_04 Tích phân hàm lượng giác và hàm vô tỉ | Dùng các phép thế lượng giác và phép đổi biến $t=\tan(x/2)$. |
| 05_05 Tích phân suy rộng | Xét hội tụ tích phân suy rộng loại 1, loại 2 bằng định nghĩa và tiêu chuẩn so sánh. |
| 05_06 Tích phân Gauss và hàm Gamma | Tính $\int_0^\infty e^{-x^2}dx$ (nêu kết quả, chứng minh ở chương 13) và $\Gamma(n)=(n-1)!$. |

- **Reel:** (1) `integration-by-parts-picture`: công thức từng phần là hai hình chữ nhật chồng nhau trong mặt phẳng $(u,v)$. (2) `gabriel-horn`: sừng Gabriel có thể tích hữu hạn nhưng diện tích mặt vô hạn; tích phân suy rộng chạy tới vô cực.
- **Minh hoạ:** xây mới `improper-integral` (cắt tại $b$ và cho $b$ tiến ra vô cực, so sánh với $1/x^p$), `partial-fractions` (từng bước phân tích).
- **Bài tập, ứng dụng:** biến đổi Laplace và Fourier bắt đầu từ tích phân suy rộng; tích phân chuẩn hoá của phân phối chuẩn; năng lượng của tín hiệu.
- **Liên kết:** Phương trình vi phân (chương 3, biến đổi Laplace, dùng trực tiếp tích phân suy rộng và từng phần), Xác suất (chuẩn hoá phân phối chuẩn, hàm Gamma).

### Chương 6. Ứng dụng của tích phân

| Bài | Mục tiêu |
|---|---|
| 06_01 Diện tích hình phẳng và thể tích vật thể | Tính diện tích giữa hai đường cong; thể tích bằng phương pháp lát cắt, đĩa, vòng đệm, vỏ trụ. |
| 06_02 Độ dài cung và diện tích mặt tròn xoay | Dựng và tính $\int\sqrt{1+f'^2}\,dx$ và $2\pi\int f\sqrt{1+f'^2}\,dx$. |
| 06_03 Công, khối lượng, trọng tâm | Biến bài toán "tổng nhiều phần nhỏ" thành tích phân; tính công kéo cáp, bơm nước, trọng tâm. |
| 06_04 Giá trị trung bình và giá trị hiệu dụng | Dùng định lý giá trị trung bình cho tích phân; tính RMS của dòng điện xoay chiều. |
| 06_05 Ứng dụng trong kinh tế và khoa học | Tính thặng dư tiêu dùng, thặng dư sản xuất, điện lượng, lưu lượng từ tốc độ. |

- **Reel:** (1) `solids-of-revolution`: một đường cong quay quanh trục, dựng vật thể bằng các đĩa mỏng rồi so với vỏ trụ (phong cách 3D, camera quay). (2) `arc-length-polyline`: đường gấp khúc 4, 16, 64 đoạn dần thành độ dài cung, kèm đường cycloid.
- **Minh hoạ:** xây mới `solid-of-revolution` (đĩa và vỏ trụ, 3D), `centroid` (lát cắt có trọng lượng).
- **Bài tập, ứng dụng:** công kéo lò xo (định luật Hooke); thặng dư kinh tế; giá trị hiệu dụng của điện áp $220\ \text{V}$; thể tích bồn chứa tròn xoay.
- **Liên kết:** Xác suất (kỳ vọng, phương sai là tích phân trọng số), Phương trình vi phân (bài toán trộn dung dịch).

### Chương 7. Dãy số và chuỗi số

| Bài | Mục tiêu |
|---|---|
| 07_01 Dãy số và giới hạn của dãy | Dùng định nghĩa và định lý dãy đơn điệu bị chặn; nhận biết dãy truy hồi hội tụ. |
| 07_02 Chuỗi số, chuỗi hình học và chuỗi điều hoà | Tính tổng riêng; tổng chuỗi hình học; chứng minh chuỗi điều hoà phân kỳ. |
| 07_03 Các tiêu chuẩn hội tụ chuỗi số dương | Dùng tiêu chuẩn so sánh, tích phân, d'Alembert, Cauchy cho từng ví dụ và biết chọn tiêu chuẩn. |
| 07_04 Chuỗi đan dấu, hội tụ tuyệt đối và hội tụ có điều kiện | Dùng tiêu chuẩn Leibniz; phân biệt hai kiểu hội tụ; ước lượng sai số. |
| 07_05 Sắp xếp lại chuỗi và tích Cauchy (tuỳ chọn) | Thấy vì sao chuỗi hội tụ có điều kiện đổi tổng khi đổi thứ tự. |

- **Reel:** (1) `harmonic-stacking`: xếp các khối để nhô khỏi mép bàn, độ nhô là chuỗi điều hoà và lớn dần không giới hạn. (2) `riemann-rearrangement`: các số hạng của $1-\tfrac12+\tfrac13-\dots$ được sắp lại để tổng tiến tới bất kỳ giá trị người xem chọn.
- **Minh hoạ:** xây mới `series-tests` (nhập số hạng tổng quát, hiện tổng riêng, các tiêu chuẩn và kết luận), `rearrangement` (kéo thanh trượt đích, thuật toán chọn số hạng).
- **Bài tập, ứng dụng:** lãi kép, niên kim (kinh tế); số bước của thuật toán chia để trị bằng chuỗi hình học; chuỗi hình học trong chiết khấu phần thưởng của học tăng cường.
- **Liên kết:** Toán rời rạc (quy nạp, hệ thức truy hồi, chương 10), Xác suất (phân phối hình học, kỳ vọng của biến rời rạc).

### Chương 8. Chuỗi lũy thừa và khai triển Taylor

| Bài | Mục tiêu |
|---|---|
| 08_01 Công thức Taylor và phần dư | Viết đa thức Taylor bậc $n$ và đánh giá phần dư dạng Lagrange. |
| 08_02 Chuỗi lũy thừa và bán kính hội tụ | Tìm bán kính và khoảng hội tụ, xét hai đầu mút. |
| 08_03 Khai triển Maclaurin của các hàm sơ cấp | Khai triển $e^x,\sin x,\cos x,\ln(1+x),(1+x)^\alpha$ và dùng để tính giá trị. |
| 08_04 Đạo hàm và tích phân từng số hạng | Dùng chuỗi để tính tích phân không có nguyên hàm sơ cấp và tổng chuỗi số. |
| 08_05 Hội tụ đều và chuỗi Fourier (giới thiệu) | Phân biệt hội tụ từng điểm và đều; làm quen chuỗi Fourier của sóng vuông. |
| 08_06 Xấp xỉ trong tính toán | Hiểu máy tính tính $\sin$, $\exp$ ra sao; sai số làm tròn và sai số chặt cụt. |

- **Reel:** (1) `taylor-hugs-sine`: các đa thức bậc 1, 3, 5, … lần lượt "ôm" đồ thị sin, vùng khớp mở rộng; đa thức bậc cao bám xa hơn. (2) `euler-formula-series`: chuỗi $e^{ix}$ chia theo phần thực, phần ảo ra $\cos$, $\sin$ và điểm quay trên đường tròn.
- **Minh hoạ dùng lại:** `calculus/taylor_series.html` (hàm, bậc $n$; cần Việt hoá và bỏ phụ thuộc `polyfill.io`), `fourier-analysis/fourier_series_vs_transform.html` (số hài, sóng vuông; cũng cần bỏ `polyfill.io`), `complex-analysis/power_series_laurent.html` (chuỗi lũy thừa, Plotly). Xây mới: `radius-of-convergence`.
- **Bài tập, ứng dụng:** xấp xỉ $\sin x\approx x$ cho con lắc nhỏ (vật lý); xấp xỉ bậc hai của hàm mất mát (học máy); tính $\pi$ bằng chuỗi $\arctan$.
- **Liên kết:** Phương trình vi phân (chương 6 nghiệm chuỗi, chương 8 chuỗi Fourier), Tối ưu (khai triển bậc hai dẫn đến phương pháp Newton).

### Chương 9. Vectơ, đường cong và mặt trong không gian

| Bài | Mục tiêu |
|---|---|
| 09_01 Vectơ trong $\mathbb{R}^2$ và $\mathbb{R}^3$ | Tính tích vô hướng, tích có hướng, góc và hình chiếu. |
| 09_02 Đường thẳng và mặt phẳng | Viết phương trình tham số và tổng quát; tính khoảng cách điểm đến mặt phẳng. |
| 09_03 Đường cong tham số | Tính tiếp tuyến, độ dài cung của đường cong cho bởi tham số. |
| 09_04 Toạ độ cực, trụ, cầu | Chuyển đổi toạ độ và vẽ đường cong cực; tính diện tích trong toạ độ cực. |
| 09_05 Mặt bậc hai | Nhận dạng và vẽ ellipsoid, paraboloid, hyperboloid, nón qua các lát cắt. |
| 09_06 Chuyển động trong không gian | Tính vận tốc, gia tốc, thành phần tiếp tuyến và pháp tuyến, độ cong. |

- **Reel:** (1) `cross-product-right-hand`: tích có hướng và diện tích hình bình hành, vectơ vuông góc, bàn tay phải (3D). (2) `polar-grid-warp`: lưới Descartes biến dạng thành lưới cực, rồi cầu; vẽ hoa hồng $r=\cos k\theta$ bằng bút phát sáng.
- **Minh hoạ dùng lại:** `mechanics/kinematics_dynamics.html` (chuyển động, Chart.js) cho 09_06; `linear-algebra/vector_illustration.html` cho 09_01 (cần kiểm tra khi chuyển sang). Xây mới: `parametric-curve` (đường cong, tiếp tuyến, độ cong), `polar-curves`, `quadric-surfaces` (đổi hệ số, xem lát cắt).
- **Bài tập, ứng dụng:** quỹ đạo vệ tinh (vật lý), robot hai khớp (toạ độ cực và tham số), mô hình đồ hoạ 3D (mặt phẳng, pháp tuyến).
- **Liên kết:** Đại số tuyến tính (vectơ, tích có hướng, định thức), Phương trình vi phân (hệ phương trình là đường cong trong mặt phẳng pha).

### Chương 10. Hàm nhiều biến: giới hạn và đạo hàm riêng

| Bài | Mục tiêu |
|---|---|
| 10_01 Hàm nhiều biến, đồ thị và đường mức | Đọc đồ thị mặt và bản đồ đường mức; vẽ đường mức của các hàm đơn giản. |
| 10_02 Giới hạn và liên tục của hàm nhiều biến | Chứng minh giới hạn không tồn tại bằng hai đường tiến khác nhau; dùng toạ độ cực. |
| 10_03 Đạo hàm riêng và mặt phẳng tiếp xúc | Tính $f_x$, $f_y$ và viết phương trình mặt phẳng tiếp xúc. |
| 10_04 Khả vi và vi phân toàn phần | Hiểu khả vi mạnh hơn có đạo hàm riêng; dùng xấp xỉ tuyến tính $df=f_xdx+f_ydy$. |
| 10_05 Đạo hàm riêng cấp cao và định lý Schwarz | Tính $f_{xy}$, $f_{yx}$ và biết khi nào chúng bằng nhau. |

- **Reel:** (1) `surface-and-level-curves`: mặt $z=f(x,y)$ bị cắt bởi các mặt phẳng nằm ngang, đường mức chiếu xuống thành bản đồ (3D, camera quay, bóng chiếu trực giao). (2) `partial-derivatives-slices`: hai lát cắt $y=y_0$ và $x=x_0$ cùng một điểm cho hai đạo hàm riêng, ghép thành mặt phẳng tiếp xúc.
- **Minh hoạ dùng lại:** `calculus/level_curves.html` (đường mức, gradient, điểm tới hạn), `calculus/differentiation_multidimension.html` (mặt và mặt phẳng tiếp xúc, Three.js). Xây mới: `limit-two-paths` (đi theo nhiều đường tới gốc toạ độ).
- **Bài tập, ứng dụng:** hàm sản xuất Cobb–Douglas (kinh tế); phương trình nhiệt, phương trình sóng viết bằng đạo hàm riêng; hàm mất mát hai tham số trong học máy.
- **Liên kết:** Phương trình vi phân (chương PDE: nhiệt, sóng, Laplace), Tối ưu (hàm nhiều biến, đường mức), Đại số tuyến tính (xấp xỉ tuyến tính là ánh xạ tuyến tính).

### Chương 11. Quy tắc chuỗi, gradient và hàm ẩn

| Bài | Mục tiêu |
|---|---|
| 11_01 Quy tắc chuỗi và ma trận Jacobi | Tính đạo hàm hàm hợp nhiều biến; viết quy tắc chuỗi bằng nhân ma trận Jacobi. |
| 11_02 Đạo hàm theo hướng và gradient | Tính tốc độ biến thiên theo hướng bất kỳ; chứng minh gradient là hướng tăng nhanh nhất. |
| 11_03 Hàm ẩn | Tính đạo hàm của hàm ẩn $F(x,y)=0$ và hệ hàm ẩn. |
| 11_04 Công thức Taylor nhiều biến | Viết xấp xỉ bậc hai bằng gradient và Hessian. |
| 11_05 Lan truyền ngược là quy tắc chuỗi | Thấy backpropagation là quy tắc chuỗi trên đồ thị tính toán; tính gradient của một mạng nhỏ bằng tay. |

- **Reel:** (1) `gradient-steepest-ascent`: quả bóng trên mặt đồi, gradient là mũi tên vuông góc đường mức và hướng dốc nhất; xoay hướng để thấy đạo hàm theo hướng là $\nabla f\cdot u$. (2) `chain-rule-jacobian`: một lưới nhỏ đi qua hai phép biến đổi liên tiếp; Jacobian của hợp là tích hai Jacobian.
- **Minh hoạ dùng lại:** `calculus/gradient_illustration.html` (đường mức, gradient tại điểm), `optimization/gradient_descent_demo.html` (leo xuống theo gradient). Xây mới: `computation-graph` (lan truyền xuôi và ngược cho 2–3 nút).
- **Bài tập, ứng dụng:** gradient của hàm mất mát bình phương, logistic; nhiệt độ theo hướng đi (vật lý); độ nhạy của kết quả theo tham số.
- **Liên kết:** Tối ưu (gradient descent; chương này là nền của gần như toàn bộ khoá Tối ưu), Đại số tuyến tính (Jacobian, Hessian, ma trận), Học sâu (`deep-learning-self-learning`: backprop).

### Chương 12. Cực trị của hàm nhiều biến

| Bài | Mục tiêu |
|---|---|
| 12_01 Điểm tới hạn và kiểm tra Hessian | Phân loại cực tiểu, cực đại, điểm yên ngựa bằng Hessian và trị riêng. |
| 12_02 Giá trị lớn nhất, nhỏ nhất trên miền đóng | Tìm max, min trong miền bị chặn bằng điểm tới hạn và biên. |
| 12_03 Cực trị có điều kiện, nhân tử Lagrange | Giải bài toán một ràng buộc; hiểu $\nabla f=\lambda\nabla g$ qua đường mức. |
| 12_04 Bình phương tối thiểu và hồi quy tuyến tính | Dẫn phương trình chuẩn từ đạo hàm riêng; so sánh với nghiệm hình học. |
| 12_05 Nhiều ràng buộc và ý nghĩa của nhân tử | Dùng hai ràng buộc; hiểu $\lambda$ là giá bóng (shadow price). |

- **Reel:** (1) `saddle-point-hessian`: mặt yên ngựa, hai lát cắt cong ngược chiều, hai trị riêng của Hessian trái dấu (3D). (2) `lagrange-tangent-contours`: các đường mức của $f$ phồng lên cho đến khi vừa chạm đường ràng buộc, tại điểm tiếp xúc hai gradient song song.
- **Minh hoạ dùng lại:** `optimization/lagrangian_kkt_conditions.html` (Lagrange, KKT; không dùng `lagrangian_fixed.html` vì tệp này chỉ có 16 byte), `optimization/least_squares_problems.html`, `calculus/convex_functions_multivariable.html` (kiểm tra Hessian dương). Xây mới: `hessian-classifier` (kéo điểm, hiện ma trận và trị riêng).
- **Bài tập, ứng dụng:** hộp có thể tích lớn nhất trong diện tích cho trước; danh mục đầu tư hai tài sản (kinh tế); hồi quy tuyến tính và ridge (học máy).
- **Liên kết:** Tối ưu (đây là phần nhập môn của KKT, Lagrange, tính lồi), Đại số tuyến tính (trị riêng, bình phương tối thiểu), Xác suất (hồi quy, ước lượng hợp lý cực đại).

### Chương 13. Tích phân bội

| Bài | Mục tiêu |
|---|---|
| 13_01 Tích phân kép trên hình chữ nhật và định lý Fubini | Tính tích phân kép bằng hai tích phân lặp; hiểu thể tích dưới mặt. |
| 13_02 Tích phân kép trên miền tổng quát | Vẽ miền, xác định cận, đảo thứ tự lấy tích phân. |
| 13_03 Đổi biến và Jacobian | Dùng toạ độ cực và các phép đổi biến tuyến tính; hiểu $|J|$ là hệ số co giãn diện tích. |
| 13_04 Tích phân ba | Tính tích phân trên khối bằng các tích phân lặp; xác định cận từ hình vẽ. |
| 13_05 Toạ độ trụ và toạ độ cầu | Chọn toạ độ phù hợp với đối xứng của miền. |
| 13_06 Ứng dụng của tích phân bội | Tính khối lượng, trọng tâm, mômen quán tính, xác suất và kỳ vọng nhiều biến; chứng minh $\int e^{-x^2}dx=\sqrt\pi/2$. |

- **Reel:** (1) `fubini-slicing`: thể tích dưới mặt được cắt thành lát theo $x$ rồi theo $y$, hai cách cắt cho cùng kết quả. (2) `jacobian-area-scaling`: một ô lưới nhỏ bị phép đổi biến kéo giãn, định thức Jacobi là tỉ số diện tích; sau đó $e^{-x^2}$ qua toạ độ cực.
- **Minh hoạ dùng lại:** `linear-algebra/matrix_transformations.html` (phép biến đổi tuyến tính của lưới, cho Jacobian). Xây mới: `double-integral` (miền, cận, thứ tự), `change-of-variables` (lưới cực, lưới tuyến tính, hệ số $|J|$), `triple-integral-regions`.
- **Bài tập, ứng dụng:** khối lượng của tấm không đều, mômen quán tính của bánh xe (vật lý); xác suất của biến ngẫu nhiên hai chiều; chuẩn hoá phân phối chuẩn nhiều chiều.
- **Liên kết:** Xác suất (phân phối đồng thời, biên, kỳ vọng nhiều biến), Đại số tuyến tính (định thức là hệ số co giãn thể tích).

### Chương 14. Trường vectơ và tích phân đường

| Bài | Mục tiêu |
|---|---|
| 14_01 Trường vectơ, divergence và curl | Đọc trường vectơ, tính $\operatorname{div}$ và $\operatorname{curl}$ và hiểu ý nghĩa vật lý. |
| 14_02 Tích phân đường loại một | Tính khối lượng và độ dài của dây theo tham số. |
| 14_03 Tích phân đường loại hai | Tính công của lực dọc đường đi, chú ý hướng. |
| 14_04 Trường bảo toàn và hàm thế | Kiểm tra trường bảo toàn, tìm hàm thế, dùng định lý cơ bản cho tích phân đường. |
| 14_05 Định lý Green | Chuyển tích phân đường trên đường cong kín thành tích phân kép, dùng để tính diện tích. |

- **Reel:** (1) `field-flow-div-curl`: hạt trôi trong trường vectơ, một bánh xe nhỏ quay (curl) và một vòng chất lỏng co giãn (div). (2) `green-theorem-cancellation`: lưới các vòng tuần hoàn nhỏ, các cạnh trong triệt tiêu, chỉ còn vòng ngoài.
- **Minh hoạ dùng lại:** `calculus/vector_calculus_fields.html` (trường vectơ, đường dòng, divergence, thế). Xây mới: `line-integral-work` (kéo đường đi, so sánh công trong trường bảo toàn và không bảo toàn).
- **Bài tập, ứng dụng:** công của trọng lực và lực đàn hồi, lực không bảo toàn (ma sát); lưu thông của dòng chảy; diện tích bằng $\tfrac12\oint x\,dy-y\,dx$ (máy đo diện tích planimeter).
- **Liên kết:** Phương trình vi phân (hệ phương trình, trường hướng, phương trình vi phân toàn phần và đạo hàm riêng), Tối ưu (trường gradient là trường bảo toàn).

### Chương 15. Tích phân mặt và các định lý Green, Stokes, Gauss

| Bài | Mục tiêu |
|---|---|
| 15_01 Mặt tham số và diện tích mặt | Tham số hoá mặt cầu, trụ, đồ thị; tính diện tích bằng $\lVert r_u\times r_v\rVert$. |
| 15_02 Tích phân mặt loại một | Tính khối lượng, trọng tâm của mặt. |
| 15_03 Tích phân mặt loại hai và thông lượng | Tính thông lượng qua mặt có hướng. |
| 15_04 Định lý Stokes | Nối tích phân đường trên biên với thông lượng của curl; kiểm tra bằng một ví dụ cụ thể. |
| 15_05 Định lý Gauss (divergence) | Nối thông lượng qua mặt kín với tích phân ba của div. |
| 15_06 Tổng kết: một công thức cho mọi định lý | So sánh Newton–Leibniz, Green, Stokes, Gauss; nêu dạng $\int_{\partial\Omega}\omega=\int_\Omega d\omega$. |

- **Reel:** (1) `stokes-soap-film`: hai mặt khác nhau cùng căng trên một vòng dây; thông lượng của curl bằng nhau vì cùng biên (3D). (2) `gauss-source-flux`: nguồn đặt trong một mặt kín, mặt thay đổi hình dạng mà thông lượng ra không đổi; nguồn đặt ngoài cho tổng bằng 0.
- **Minh hoạ:** xây mới `surface-flux` (mặt, trường, các ô thông lượng), `stokes-vs-line` (so sánh hai vế bằng số). Tái dùng `calculus/vector_calculus_fields.html` cho phần ôn trường.
- **Bài tập, ứng dụng:** định luật Gauss trong điện trường; phương trình liên tục trong cơ học chất lưu; công thức Maxwell ở dạng tích phân; thông lượng nhiệt qua vỏ.
- **Liên kết:** Phương trình vi phân (PDE: Laplace, Poisson, nhiệt, sóng dùng định lý Green và Gauss), Hình học vi phân (`differential-geometry-self-learning`: dạng vi phân).

## 3. Reel đề xuất (tóm tắt)

Mỗi chương 1–2 reel, khoảng 3 phút, phong cách bút phát sáng, hoạt hình mô phỏng đi trước, công thức chỉ xuất hiện ngắn ở cuối. Lời dẫn tiếng Việt lưu trong `vo_scripts_<tên>.py` (6–10 đoạn). Tổng cộng 32 reel; nên làm trước 16 reel đánh dấu ★ (mỗi chương một reel quan trọng nhất).

| Chương | Reel | Ghi chú |
|---|---|---|
| 0 | `graph-transform`, `unit-circle-trig` ★ | 2D |
| 1 | `epsilon-delta-game` ★, `squeeze-sinx-over-x` | 2D |
| 2 | `secant-to-tangent` ★, `why-sin-prime-is-cos` | 2D |
| 3 | `newton-method` ★, `optimal-can` | 2D |
| 4 | `riemann-sums` ★, `fundamental-theorem` | 2D |
| 5 | `integration-by-parts-picture`, `gabriel-horn` ★ | Sừng Gabriel dùng 3D |
| 6 | `solids-of-revolution` ★, `arc-length-polyline` | 3D |
| 7 | `harmonic-stacking` ★, `riemann-rearrangement` | 2D |
| 8 | `taylor-hugs-sine` ★, `euler-formula-series` | 2D |
| 9 | `cross-product-right-hand`, `polar-grid-warp` ★ | 3D |
| 10 | `surface-and-level-curves` ★, `partial-derivatives-slices` | 3D |
| 11 | `gradient-steepest-ascent` ★, `chain-rule-jacobian` | 3D |
| 12 | `saddle-point-hessian`, `lagrange-tangent-contours` ★ | 3D |
| 13 | `fubini-slicing`, `jacobian-area-scaling` ★ | 3D |
| 14 | `field-flow-div-curl` ★, `green-theorem-cancellation` | 2D |
| 15 | `stokes-soap-film` ★, `gauss-source-flux` | 3D |

Ghi chú kỹ thuật cho reel: máy dựng không có LaTeX, dùng `Text` Arial, không dùng `MathTex`; lớp 3D tự chiếu `fx3d.py` lấy từ khoá Tô-pô; dùng `format=gbrp` trước bước blend của ffmpeg để tránh màu tím; crf 22–24.

## 4. Minh hoạ trong `~/teaching/interactive_math/calculus` và nơi dùng lại

Tất cả là trang HTML độc lập (có thanh điều hướng `site-nav` và MathJax riêng, nhiều trang trộn tiếng Anh và tiếng Việt). Để theo quy ước khoá học, mỗi cái cần được chuyển thành Minh hoạ trong `explainers/` (logic thuần + kiểm thử + giao diện, nhãn tiếng Việt). Trong giai đoạn đầu có thể nhúng bằng `<iframe>` để có hình ngay.

| Tệp | Nội dung | Dùng cho bài | Việc cần làm |
|---|---|---|---|
| `calculus/continuity_uniform_continuity_demo.html` | ε–δ, dải ε và khoảng δ, liên tục đều | 01_02, 01_05, 01_06 | Việt hoá nhãn, chuyển sang Svelte. |
| `calculus/differentiation.html` | Tiếp tuyến, đồ thị $f$ và $f'$, chia đôi màn hình (đã có tiếng Việt) | 02_01, 02_02 | Chuyển sang Svelte, giữ lựa chọn hàm. |
| `calculus/taylor_series.html` | Đa thức Taylor bậc $n$ cho $\sin$, $\cos$, $\exp$, $\ln$ | 08_01, 08_03 | Việt hoá; bỏ `polyfill.io`. |
| `calculus/differentiation_multidimension.html` | Mặt, điểm, mũi tên đạo hàm, Three.js 0.158 | 10_03, 10_04 | Kiểm tra tải được `three` qua CDN; thêm mặt phẳng tiếp xúc nếu chưa có. |
| `calculus/level_curves.html` | Đường mức, gradient, điểm tới hạn, mặt 3D (Three.js r128) | 10_01, 11_02, 12_01 | Việt hoá; gom thư viện 3D về một phiên bản. |
| `calculus/gradient_illustration.html` | Gradient, đường mức, trường gradient | 11_02 | Việt hoá, tách thành hai Minh hoạ nhỏ. |
| `calculus/convex_functions_multivariable.html` | Mặt lồi và không lồi, Three.js | 12_01 (Hessian), 03_02 (nhắc) | Việt hoá, thêm Hessian và trị riêng. |
| `calculus/vector_calculus_fields.html` | Trường vectơ, đường dòng, divergence, hàm thế | 14_01, 14_04, 15_04 | Việt hoá; thêm curl nếu thiếu. |
| `real-analysis/continuity_differentiability.html` | ε–δ cho liên tục, thương sai phân, bước $h$ | 01_02, 02_01 | Việt hoá một phần, đã có nhãn tiếng Việt. |
| `optimization/newtons_method_demo.html` | Newton, nhiều hàm | 03_05 | Chỉ dùng phần một chiều. |
| `optimization/gradient_descent_demo.html` | Gradient descent trên mặt | 11_02, 11_05 | Dùng phần mặt hai biến. |
| `optimization/lagrangian_kkt_conditions.html` | Lagrange, KKT | 12_03, 12_05 | Dùng bản `lagrangian_kkt_conditions.html`; `lagrangian_fixed.html` rỗng (16 byte). |
| `optimization/least_squares_problems.html` | Bình phương tối thiểu | 12_04 | Việt hoá, đã có tiêu đề tiếng Việt. |
| `fourier-analysis/fourier_series_vs_transform.html` | Sóng vuông, tam giác và số hài | 08_05 | Bỏ `polyfill.io`. |
| `complex-analysis/power_series_laurent.html` | Chuỗi lũy thừa (Plotly) | 08_02 | Kiểm tra giá trị trước khi dùng. |
| `mechanics/kinematics_dynamics.html` | Động học (Chart.js) | 09_06 | Dùng một phần. |
| `linear-algebra/matrix_transformations.html` | Phép biến đổi tuyến tính của lưới | 13_03 | Dùng để minh hoạ Jacobian. |

Chưa có Minh hoạ cho: tích phân (tổng Riemann, Simpson, suy rộng), chuỗi số, đường cong tham số, toạ độ cực, mặt bậc hai, tích phân bội, tích phân đường và mặt. Danh sách xây mới nằm ở từng chương ở trên.

Lưu ý khi chuyển: trang `taylor_series.html` và `fourier_series_vs_transform.html` còn tải `polyfill.io`, tên miền này từng bị dùng để chèn mã độc, nên phải bỏ. Các trang `level_curves.html` và `convex_functions_multivariable.html` dùng Three.js r128, `differentiation_multidimension.html` dùng 0.158; nên thống nhất một phiên bản.

## 5. Liên kết với các khoá khác của Linh

| Khoá | Liên kết |
|---|---|
| Tối ưu (`Optimization/convex-optimization-for-all.github.io`) | Chương 3 (cực trị một biến, Newton), 8 (Taylor bậc hai), 10–12 (gradient, Hessian, Lagrange) là nền cho toàn bộ khoá. Bài 12_03 là cầu nối sang KKT. |
| Phương trình vi phân (`differential-equation-self-learning`) | Chương 4–5 (tích phân, từng phần, suy rộng cho biến đổi Laplace), 7–8 (nghiệm chuỗi, Fourier), 10, 14, 15 (đạo hàm riêng, Green, Gauss cho các phương trình nhiệt, sóng, Laplace). Khoá này giả định học viên đã biết giải tích. |
| Xác suất và thống kê (`probability-and-statistics-self-learning`) | Chương 4–6 (hàm mật độ, kỳ vọng), 7 (chuỗi hình học), 13 (phân phối đồng thời, chuẩn hoá Gauss). |
| Đại số tuyến tính (`linear-algebra-self-learning`, đang lập kế hoạch) | Chương 9 (vectơ, định thức), 11 (Jacobian, Hessian), 12 (trị riêng, bình phương tối thiểu), 13 (Jacobian là định thức). Nên học song song từ chương 9. |
| Toán rời rạc (`discrete-mathematics-for-computer-science-iuh`) | Chương 0 và 7 (quy nạp, lượng từ, hệ thức truy hồi). |
| Học sâu (`deep-learning-self-learning`) | Bài 11_05 (backpropagation là quy tắc chuỗi), 12_04 (hồi quy), 08_06 (xấp xỉ). |
| Hình học vi phân, Tô-pô | Chương 9 (đường cong, mặt), 15 (định lý Stokes tổng quát). |

## 6. Thứ tự xây dựng đề xuất

1. **Giai đoạn 0: một bài mẫu hoàn chỉnh.** Làm trọn bài `01_02 Định nghĩa ε–δ` (hai ngôn ngữ, Minh hoạ ε–δ dùng lại, một reel `epsilon-delta-game`, bài tập). Dùng bài này để chốt khung bài, CSS, cách đặt tên tệp và cách nhúng Minh hoạ. Thêm `explainers/` từ skill `course-explainer`.
2. **Giai đoạn 1: Giải tích 1 phần đạo hàm (chương 0–3, 21 bài).** Đã có sẵn Minh hoạ cho chương 1, 2. Reel ★: `unit-circle-trig`, `epsilon-delta-game`, `secant-to-tangent`, `newton-method`.
3. **Giai đoạn 2: tích phân (chương 4–6, 16 bài).** Phải xây mới nhiều Minh hoạ (Riemann, suy rộng, tròn xoay). Reel ★: `riemann-sums`, `gabriel-horn`, `solids-of-revolution`. Sau giai đoạn này, khoá Phương trình vi phân có thể tham chiếu các chương 4–5.
4. **Giai đoạn 3: dãy, chuỗi và Taylor (chương 7–8, 11 bài).** Xong Giải tích 1. Reel ★: `harmonic-stacking`, `taylor-hugs-sine`.
5. **Giai đoạn 4: hàm nhiều biến (chương 9–12, 21 bài).** Chương 10–12 là phần mà khoá Tối ưu cần nhất, nên làm sớm hơn chương 13–15 nếu muốn dùng chung. Chương 9 chỉ làm sau khi chốt phạm vi khoá Đại số tuyến tính. Cần `fx3d.py` cho các reel 3D. Reel ★: `polar-grid-warp`, `surface-and-level-curves`, `gradient-steepest-ascent`, `lagrange-tangent-contours`.
6. **Giai đoạn 5: tích phân bội và giải tích vectơ (chương 13–15, 17 bài).** Nhiều hình 3D nhất, làm cuối. Reel ★: `jacobian-area-scaling`, `field-flow-div-curl`, `stokes-soap-film`.
7. **Giai đoạn 6: lồng tiếng và bản tiếng Anh.** Mỗi bài viết bản tiếng Việt trước, bản tiếng Anh ngay sau trong cùng đợt; lồng tiếng reel theo hạn mức (ElevenLabs, rồi Gemini).

Quy tắc chung: mỗi giai đoạn kết thúc bằng một lần `bundle exec jekyll build` sạch và một lượt kiểm tra khung hình các reel. Không đẩy dữ liệu sinh viên (`2026/`, bảng điểm) lên repo.

## 7. Việc còn mở

- Chốt tên chương và thứ tự với Linh trước khi tạo thư mục chương và `index.html` (hiện chỉ có chương 0).
- Xác nhận phạm vi: chuỗi Fourier và phương trình vi phân cấp một có nằm trong Giải tích 2 của IUH hay chỉ ở khoá Phương trình vi phân (kế hoạch này để ở khoá riêng).
- Quyết định nhúng Minh hoạ cũ bằng `<iframe>` trong giai đoạn đầu hay chuyển hẳn sang Svelte ngay.
- Cùng Linh chốt khung khoá Đại số tuyến tính để chương 9 không lặp nội dung.
