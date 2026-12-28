/* Dữ liệu song ngữ VI/EN cho 17 chương và 15 chủ đề Giải tích across 4 cấp độ */
window.EXPLORE_CHAPTERS = {
  "00": { vi: "Chuẩn bị: số thực, hàm số và ngôn ngữ chứng minh", en: "Preliminaries: real numbers, functions and the language of proofs" },
  "01": { vi: "Giới hạn và liên tục", en: "Limits and continuity" },
  "02": { vi: "Đạo hàm", en: "Derivatives" },
  "03": { vi: "Ứng dụng của đạo hàm", en: "Applications of the derivative" },
  "04": { vi: "Tích phân xác định", en: "The definite integral" },
  "05": { vi: "Kỹ thuật tích phân và tích phân suy rộng", en: "Integration techniques and improper integrals" },
  "06": { vi: "Ứng dụng của tích phân", en: "Applications of the integral" },
  "07": { vi: "Dãy số và chuỗi số", en: "Sequences and series" },
  "08": { vi: "Chuỗi lũy thừa và khai triển Taylor", en: "Power series and Taylor expansions" },
  "09": { vi: "Vector, đường cong và mặt trong không gian", en: "Vectors, curves and surfaces in space" },
  "10": { vi: "Hàm nhiều biến: giới hạn và đạo hàm riêng", en: "Functions of several variables: limits and partial derivatives" },
  "11": { vi: "Quy tắc chuỗi, gradient và hàm ẩn", en: "The chain rule, the gradient and implicit functions" },
  "12": { vi: "Cực trị của hàm nhiều biến", en: "Extrema of functions of several variables" },
  "13": { vi: "Tích phân bội", en: "Multiple integrals" },
  "14": { vi: "Trường vector và tích phân đường", en: "Vector fields and line integrals" },
  "15": { vi: "Tích phân mặt và các định lý Green, Stokes, Gauss", en: "Surface integrals and the theorems of Green, Stokes and Gauss" },
  "16": { vi: "Đề thi tổng hợp", en: "Exam Problems" }
};

window.EXPLORE_NODES = {
  "calculus-map": {
    id: "calculus-map",
    level: 1,
    parent: null,
    scene: "calculus-map",
    children: ["limits-continuity", "derivatives", "integrals-series", "multivariable"],
    rel: ["stokes-unification"],
    chapters: ["00", "01", "02", "04", "15", "16"],
    title: {
      vi: "Toàn cảnh Giải tích — Sự biến thiên & Tích lũy",
      en: "The Calculus Universe — Change & Accumulation"
    },
    lead: {
      vi: "Bản đồ 4 trụ cột nối liền Giải tích 1 và Giải tích 2 — từ ranh giới vô hạn (ε–δ) đến phép đối ngẫu vĩ đại ∫∂Ω ω = ∫Ω dω.",
      en: "A 4-pillar map connecting Calculus I and II — from the ε–δ gateway of infinity to the grand duality ∫∂Ω ω = ∫Ω dω."
    },
    what: {
      vi: "Giải tích là ngôn ngữ toán học mô tả thế giới đang chuyển động liên tục. Nó xoay quanh hai phép toán ngược nhau: Đạo hàm (phóng đại cục bộ để đo tốc độ biến thiên tức thời) và Tích phân (cộng dồn vô hạn mảnh nhỏ để khôi phục đại lượng toàn cục), được đặt trên nền móng chặt chẽ của Giới hạn.",
      en: "Calculus is the mathematical language of continuous change. It revolves around two inverse operations: Differentiation (zooming in locally to measure instantaneous rate of change) and Integration (summing infinitely many tiny pieces to recover a global quantity), both built on the rigorous foundation of Limits."
    },
    how: {
      vi: "Mọi kỹ thuật trong 16 chương đều đi theo một vòng tuần hoàn: cắt nhỏ bài toán cong thành các phần tử tuyến tính (vi phân dx, dA, dV), cộng dồn chúng lại qua giới hạn (tích phân / chuỗi), rồi khai thác định lý đối ngẫu (FTC, Green, Stokes, Gauss) để chuyển phép tính trên miền Ω về đường biên ∂Ω.",
      en: "Every technique across all 16 chapters follows one cycle: slice a curved problem into linear micro-pieces (differentials dx, dA, dV), accumulate them via limits (integrals or series), and exploit boundary duality (FTC, Green, Stokes, Gauss) to convert interior sums over Ω into boundary evaluations on ∂Ω."
    },
    why: {
      vi: "Không có Giải tích, ta không thể viết phương trình chuyển động Newton, sóng điện từ Maxwell, phương trình truyền nhiệt, hay huấn luyện mạng nơ-ron bằng hạ gradient và lan truyền ngược.",
      en: "Without Calculus, we could not formulate Newton's laws of motion, Maxwell's electromagnetic waves, heat diffusion, or train neural networks via gradient descent and backpropagation."
    },
    specs: [
      [{ vi: "Phạm vi khóa học", en: "Course scope" }, { vi: "16 chương · 86 bài giảng song ngữ (Giải tích 1 & 2)", en: "16 chapters · 86 bilingual lessons (Calculus I & II)" }],
      [{ vi: "Nền tảng logic", en: "Logical foundation" }, { vi: "Tính đầy đủ của ℝ (tiên đề sup) & giới hạn ε–δ", en: "Completeness of ℝ (supremum axiom) & ε–δ limits" }],
      [{ vi: "Phép toán đối ngẫu", en: "Dual operations" }, { vi: "Vi phân $\\frac{d}{dx}$ (cục bộ) $\\rightleftarrows$ Tích phân $\\int$ (toàn cục)", en: "Differentiation $\\frac{d}{dx}$ (local) $\\rightleftarrows$ Integration $\\int$ (global)" }],
      [{ vi: "Đỉnh cao hợp nhất", en: "Grand unification" }, { vi: "$\\int_{\\partial\\Omega} \\omega = \\int_{\\Omega} d\\omega$ (FTC, Green, Stokes, Gauss)", en: "$\\int_{\\partial\\Omega} \\omega = \\int_{\\Omega} d\\omega$ (FTC, Green, Stokes, Gauss)" }]
    ],
    fact: {
      vi: "Hãy bấm vào từng trụ cột trên sơ đồ (có dấu ↗) để phóng sâu xuống cấp cơ chế hình học, hoặc chạy nút '▶ Chạy mô phỏng' để xem dòng chảy tư tưởng xuyên suốt 16 chương.",
      en: "Click any pillar with ↗ to zoom into its geometric mechanisms, or press '▶ Animate' to trace the conceptual flow across all 16 chapters."
    }
  },

  "limits-continuity": {
    id: "limits-continuity",
    level: 2,
    parent: "calculus-map",
    scene: "limits-continuity",
    children: ["epsilon-delta"],
    rel: ["derivatives", "integrals-series"],
    chapters: ["00", "01"],
    title: {
      vi: "Giới hạn & Tính liên tục — Cánh cổng vào Vô hạn",
      en: "Limits & Continuity — Gateway to the Infinite"
    },
    lead: {
      vi: "Biến khái niệm mơ hồ 'tiến rất gần' thành trò chơi sai số ε–δ chặt chẽ, bảo đảm mọi đạo hàm, tích phân và chuỗi đều có nghĩa.",
      en: "Turns the vague notion of 'getting arbitrarily close' into a rigorous ε–δ tolerance game that makes derivatives, integrals, and series well-defined."
    },
    what: {
      vi: "Giới hạn lim(x→a) f(x) = L mô tả giá trị mà f(x) bị ép phải tiến tới khi x lại gần a, bất kể chuyện gì xảy ra tại đúng điểm x = a. Khi giá trị giới hạn khớp đúng với f(a), hàm số liên tục — đồ thị không đứt gãy, không có lỗ hổng hay bước nhảy.",
      en: "The limit lim(x→a) f(x) = L captures the value f(x) is forced toward as x approaches a, regardless of what happens at x = a itself. When this limit equals f(a), the function is continuous — no holes, jumps, or breaks."
    },
    how: {
      vi: "Trên trục số thực ℝ đầy đủ (mọi tập bị chặn trên đều có cận trên đúng sup), tính liên tục trên đoạn đóng [a, b] kéo theo hai định lý trụ cột: Định lý Giá trị Trung gian (IVT — đường cong liên tục nối âm với dương chắc chắn cắt trục hoành) và Định lý Weierstrass (luôn đạt max và min toàn cục).",
      en: "On the complete real line ℝ (every bounded-above set has a supremum), continuity on a closed interval [a, b] yields two cornerstones: the Intermediate Value Theorem (IVT — a continuous curve from negative to positive must cross zero) and the Extreme Value Theorem (global max and min are guaranteed)."
    },
    why: {
      vi: "Nếu thiếu tính đầy đủ của ℝ (ví dụ chỉ làm việc trên số hữu tỉ ℚ), hàm f(x) = x² − 2 đổi dấu từ âm sang dương nhưng không bao giờ cắt trục hoành vì √2 ∉ ℚ. Giới hạn và liên tục là lớp nền ngăn mọi nghịch lý của vô hạn.",
      en: "Without completeness of ℝ (working only over rationals ℚ), f(x) = x² − 2 changes sign without ever hitting zero because √2 ∉ ℚ. Limits and continuity prevent every paradox of the infinite."
    },
    specs: [
      [{ vi: "Định nghĩa ε–δ", en: "ε–δ definition" }, "$\\forall \\varepsilon > 0,\; \\exists \\delta > 0 : 0 < |x - a| < \\delta \\Rightarrow |f(x) - L| < \\varepsilon$"],
      [{ vi: "Liên tục tại a", en: "Continuity at a" }, "$\\lim_{x \\to a} f(x) = f(a)$"],
      [{ vi: "Định lý Giá trị Trung gian", en: "Intermediate Value Thm" }, { vi: "$f$ liên tục trên $[a,b]$, $f(a)f(b) < 0 \\Rightarrow \\exists c \\in (a,b) : f(c) = 0$", en: "$f$ continuous on $[a,b]$, $f(a)f(b) < 0 \\Rightarrow \\exists c \\in (a,b) : f(c) = 0$" }],
      [{ vi: "Định lý Weierstrass", en: "Extreme Value Thm" }, { vi: "f liên tục trên đoạn đóng [a,b] ⇒ đạt GTLN và GTNN", en: "f continuous on closed [a,b] ⇒ attains global max & min" }]
    ],
    fact: {
      vi: "Thuật toán tìm nghiệm chia đôi (Bisection Method) trong giải tích số chính là phiên bản tính toán trực tiếp của Định lý Giá trị Trung gian, giảm sai số đi một nửa sau mỗi bước lặp.",
      en: "The Bisection Method in numerical analysis is the direct algorithmic twin of the Intermediate Value Theorem, halving the bracket error on every iteration."
    }
  },

  "epsilon-delta": {
    id: "epsilon-delta",
    level: 3,
    parent: "limits-continuity",
    scene: "epsilon-delta",
    children: [],
    rel: ["tangent-slope", "riemann-ftc"],
    chapters: ["00", "01"],
    title: {
      vi: "Trò chơi sai số ε–δ — Bẫy đường cong trong dải hẹp",
      en: "The ε–δ Tolerance Game — Trapping a Curve in a Band"
    },
    lead: {
      vi: "Đối thủ chọn bất kỳ dung sai đầu ra ε > 0 nào; bạn thắng nếu luôn tìm được cửa sổ đầu vào δ > 0 giữ trọn f(x) trong dải (L−ε, L+ε).",
      en: "An adversary picks any output tolerance ε > 0; you win if you can always supply an input window δ > 0 keeping f(x) strictly inside (L−ε, L+ε)."
    },
    what: {
      vi: "Định nghĩa Cauchy–Weierstrass loại bỏ hoàn toàn động từ 'tiến tới' theo thời gian và thay bằng một mệnh đề logic tĩnh: với mọi bán kính đích ε > 0 trên trục tung, tồn tại bán kính nguồn δ > 0 trên trục hoành sao cho mọi x ≠ a trong (a−δ, a+δ) đều rơi vào (L−ε, L+ε).",
      en: "The Cauchy–Weierstrass definition removes all informal 'approaching over time' language and replaces it with a static logical guarantee: for every vertical target band ε > 0, there exists a horizontal window δ > 0 so every x ≠ a in (a−δ, a+δ) lands inside (L−ε, L+ε)."
    },
    how: {
      vi: "Hãy tưởng tượng dải ngang màu xanh (L−ε, L+ε) co hẹp dần quanh L. Khi ε giảm một nửa, ta co dải dọc (a−δ, a+δ) nhỏ lại tương ứng. Nếu đường cong có bước nhảy (gián đoạn), khi ε nhỏ hơn nửa độ cao bước nhảy, không tồn tại δ nào bẫy được cả hai nhánh cùng lúc!",
      en: "Picture the horizontal band (L−ε, L+ε) squeezing tighter around L. As ε shrinks, you shrink the vertical corridor (a−δ, a+δ) to match. If the curve has a jump discontinuity, once ε is smaller than half the jump height, no δ > 0 can trap both sides at once!"
    },
    why: {
      vi: "Mọi chứng minh chặt chẽ về quy tắc đạo hàm, tính khả tích Riemann, sự hội tụ đều của chuỗi hàm và tính liên tục trong không gian mê-tric/tô-pô đều chỉ là biến thể của trò chơi ε–δ này.",
      en: "Every rigorous proof of differentiation rules, Riemann integrability, uniform convergence of series, and continuity in metric or topological spaces is a direct generalization of this ε–δ game."
    },
    specs: [
      [{ vi: "Thứ tự lượng từ", en: "Quantifier order" }, { vi: "$\\forall \\varepsilon > 0$ đứng trước $\\exists \\delta > 0$ ($\\delta$ phụ thuộc $\\varepsilon$ và $a$)", en: "$\\forall \\varepsilon > 0$ comes before $\\exists \\delta > 0$ ($\\delta$ depends on $\\varepsilon$ and $a$)" }],
      [{ vi: "Loại trừ tâm", en: "Punctured neighborhood" }, { vi: "$0 < |x - a| < \\delta$ (không yêu cầu $f(a) = L$)", en: "$0 < |x - a| < \\delta$ (does not require $f(a) = L$)" }],
      [{ vi: "Liên tục đều", en: "Uniform continuity" }, { vi: "δ chỉ phụ thuộc ε, dùng chung cho mọi a ∈ D", en: "δ depends only on ε, uniform across all a ∈ D" }],
      [{ vi: "Ví dụ chuẩn", en: "Canonical example" }, { vi: "$f(x) = 2x + 1 \\Rightarrow \\delta = \\varepsilon / 2$", en: "$f(x) = 2x + 1 \\Rightarrow \\delta = \\varepsilon / 2$" }]
    ],
    fact: {
      vi: "Chỉ cần đảo ngược thứ tự lượng từ (∃δ trước ∀ε) thì mệnh đề trở thành 'f là hàm hằng cục bộ' — một sai lầm kinh điển cho thấy tại sao thứ tự lượng từ trong Giải tích lại sống còn.",
      en: "Swapping the quantifiers (∃δ before ∀ε) turns the statement into 'f is locally constant' — a classic illustration of why quantifier order is sacred in analysis."
    }
  },

  "derivatives": {
    id: "derivatives",
    level: 2,
    parent: "calculus-map",
    scene: "derivatives",
    children: ["tangent-slope", "optimization-1d"],
    rel: ["limits-continuity", "integrals-series", "gradient-tangent"],
    chapters: ["02", "03"],
    title: {
      vi: "Đạo hàm & Tối ưu — Kính hiển vi tuyến tính",
      en: "Derivatives & Optimization — The Linear Microscope"
    },
    lead: {
      vi: "Phóng đại một đường cong trơn tại một điểm: nó duỗi thẳng thành tiếp tuyến, hé lộ vận tốc tức thời, độ cong và điểm cực trị.",
      en: "Zoom infinitely close to a smooth curve at a point: it flattens into its tangent line, revealing instantaneous velocity, curvature, and extrema."
    },
    what: {
      vi: "Đạo hàm f'(x₀) là hệ số góc của tiếp tuyến tốt nhất xấp xỉ f(x) quanh x₀: f(x₀ + h) ≈ f(x₀) + f'(x₀)·h. Nó đo độ nhạy của đầu ra khi đầu vào dịch chuyển một lượng vô cùng nhỏ.",
      en: "The derivative f'(x₀) is the slope of the best linear approximation to f(x) near x₀: f(x₀ + h) ≈ f(x₀) + f'(x₀)·h. It measures output sensitivity to an infinitesimal input perturbation."
    },
    how: {
      vi: "Đạo hàm bậc nhất f'(x) cho biết hướng tăng/giảm và vị trí điểm dừng (f' = 0). Đạo hàm bậc hai f''(x) đo tốc độ đổi dốc — tức độ lồi/lõm (f'' > 0 là đáy chảo cục tiểu, f'' < 0 là đỉnh vòm cực đại). Kết hợp với Định lý Giá trị Trung bình (MVT), thông tin cục bộ của f' kiểm soát hành vi toàn cục của f.",
      en: "The first derivative f'(x) reveals increase/decrease and stationary points (f' = 0). The second derivative f''(x) measures how fast the slope turns — convexity (f'' > 0 is a bowl/minimum, f'' < 0 is a dome/maximum). Via the Mean Value Theorem (MVT), local bounds on f' control global behavior of f."
    },
    why: {
      vi: "Từ việc tìm kích thước hộp tiết kiệm vật liệu nhất, tính vận tốc thoát vũ trụ, đến phép lặp Newton–Raphson hội tụ bậc hai tìm nghiệm phương trình — tất cả đều dựa trên ý tưởng thay đường cong bằng tiếp tuyến cục bộ.",
      en: "From minimizing material cost in engineering design, to escape velocity, to quadratically convergent Newton–Raphson root finding — all rest on replacing a curve locally with its tangent line."
    },
    specs: [
      [{ vi: "Định nghĩa giới hạn", en: "Limit definition" }, "$f'(x_0) = \\lim_{h \\to 0} \\dfrac{f(x_0 + h) - f(x_0)}{h}$"],
      [{ vi: "Xấp xỉ tuyến tính", en: "Linearization" }, "$f(x_0 + \\Delta x) = f(x_0) + f'(x_0)\\Delta x + o(\\Delta x)$"],
      [{ vi: "Quy tắc chuỗi", en: "Chain rule" }, "$(f \\circ g)'(x) = f'(g(x)) \\cdot g'(x)$"],
      [{ vi: "Định lý MVT", en: "Mean Value Theorem" }, "$\\exists c \\in (a,b) : f'(c) = \\dfrac{f(b) - f(a)}{b - a}$"]
    ],
    fact: {
      vi: "Mọi hàm khả vi đều liên tục, nhưng ngược lại không đúng: hàm |x| liên tục tại 0 nhưng có góc nhọn không có tiếp tuyến duy nhất, còn hàm Weierstrass liên tục ở mọi nơi nhưng không khả vi tại bất kỳ điểm nào!",
      en: "Every differentiable function is continuous, but not conversely: |x| has a sharp corner at 0, and the Weierstrass function is continuous everywhere yet differentiable nowhere!"
    }
  },

  "tangent-slope": {
    id: "tangent-slope",
    level: 3,
    parent: "derivatives",
    scene: "tangent-slope",
    children: [],
    rel: ["epsilon-delta", "optimization-1d", "gradient-tangent"],
    chapters: ["02"],
    title: {
      vi: "Cát tuyến → Tiếp tuyến — Giới hạn của tỷ số sai phân",
      en: "Secant → Tangent — Limit of the Difference Quotient"
    },
    lead: {
      vi: "Trượt điểm Q(x₀+h, f(x₀+h)) tiến sát P(x₀, f(x₀)): đường cát tuyến xoay mượt về vị trí giới hạn duy nhất là tiếp tuyến tại P.",
      en: "Slide Q(x₀+h, f(x₀+h)) toward P(x₀, f(x₀)): the secant line pivots smoothly into the unique limiting tangent line at P."
    },
    what: {
      vi: "Trên một khoảng hữu hạn h > 0, tỷ số [f(x₀+h) − f(x₀)] / h là tốc độ biến thiên trung bình — độ dốc đường cát tuyến nối P và Q. Khi h → 0, độ dốc cát tuyến hội tụ về tốc độ tức thời f'(x₀).",
      en: "Over a finite step h > 0, [f(x₀+h) − f(x₀)] / h is the average rate of change — the slope of the secant line joining P and Q. As h → 0, this slope converges to the instantaneous rate f'(x₀)."
    },
    how: {
      vi: "Trong mô phỏng bên trái, ta bắt đầu với h = 2.0 (cát tuyến cắt ngang đường cong), thu hẹp dần h = 1.0 → 0.4 → 0.0. Khi khoảng cách h biến mất, phần tử vi phân dy = f'(x₀)·dx trùng khít với đường cong đến bậc một, chỉ còn lại sai số bậc hai O(h²).",
      en: "In the interactive plot, h shrinks from 2.0 → 1.0 → 0.4 → 0.0. As the gap vanishes, the differential dy = f'(x₀)·dx kisses the curve to first order, leaving only a quadratic error O(h²)."
    },
    why: {
      vi: "Cách nhìn 'tiếp tuyến = phóng đại tuyến tính' mở đường tự nhiên để tổng quát hóa lên không gian nhiều chiều: đạo hàm không chỉ là một con số mà là ánh xạ tuyến tính tốt nhất (Gradient và Ma trận Jacobi).",
      en: "Viewing the derivative as the best local linear map generalizes effortlessly to higher dimensions: in ℝⁿ, the derivative becomes the Gradient vector and Jacobian matrix."
    },
    specs: [
      [{ vi: "Độ dốc cát tuyến", en: "Secant slope" }, "$m_{\\text{sec}}(h) = \\dfrac{f(x_0 + h) - f(x_0)}{h}$"],
      [{ vi: "Độ dốc tiếp tuyến", en: "Tangent slope" }, "$m_{\\text{tan}} = f'(x_0) = \\lim_{h \\to 0} m_{\\text{sec}}(h)$"],
      [{ vi: "Phương trình tiếp tuyến", en: "Tangent line eq." }, "$y = f(x_0) + f'(x_0)(x - x_0)$"],
      [{ vi: "Sai số xấp xỉ", en: "Approximation error" }, "$f(x_0 + h) - L(x_0 + h) = \\tfrac{1}{2} f''(\\xi) h^2 = O(h^2)$"]
    ],
    fact: {
      vi: "Trong tính toán số (Numerical Differentiation), dùng sai phân trung tâm [f(x+h) − f(x−h)] / (2h) giúp triệt tiêu sai số bậc nhất và đạt độ chính xác O(h²) thay vì O(h).",
      en: "In numerical computing, the central difference [f(x+h) − f(x−h)] / (2h) cancels first-order error and achieves O(h²) accuracy instead of O(h)."
    }
  },

  "optimization-1d": {
    id: "optimization-1d",
    level: 3,
    parent: "derivatives",
    scene: "optimization-1d",
    children: [],
    rel: ["tangent-slope", "hessian-lagrange"],
    chapters: ["03"],
    title: {
      vi: "Cực trị, MVT & Độ cong — Đọc hình dáng đồ thị từ f' và f''",
      en: "Extrema, MVT & Curvature — Reading Shape from f' and f''"
    },
    lead: {
      vi: "Định lý Fermat định vị điểm dừng f' = 0, đạo hàm bậc hai f'' phân loại đỉnh/đáy/điểm uốn, còn MVT nối độ dốc trung bình với tiếp tuyến song song.",
      en: "Fermat's theorem locates stationary points f' = 0, the second derivative f'' classifies peaks/valleys/inflections, and MVT matches average slope to a parallel tangent."
    },
    what: {
      vi: "Định lý Giá trị Trung bình (Lagrange MVT) khẳng định: trên mọi cung trơn nối A(a, f(a)) và B(b, f(b)), luôn có ít nhất một điểm c mà tiếp tuyến song song với dây cung AB. Khi f(a) = f(b), đó là Định lý Rolle — chắc chắn có một đỉnh hoặc đáy với tiếp tuyến nằm ngang f'(c) = 0.",
      en: "Lagrange's Mean Value Theorem states that on any smooth arc from A(a, f(a)) to B(b, f(b)), there is at least one point c whose tangent is parallel to chord AB. When f(a) = f(b), this reduces to Rolle's Theorem — a horizontal tangent f'(c) = 0 must exist."
    },
    how: {
      vi: "Để tìm cực trị toàn cục trên [a, b], ta chỉ cần kiểm tra tập hữu hạn các 'ứng cử viên': điểm dừng (f'(x) = 0), điểm không khả vi, và hai đầu mút a, b. Dấu của f''(x) xác định độ cong: f'' < 0 là bề lõm hướng xuống (cực đại), f'' > 0 là bề lồi hướng lên (cực tiểu), f'' đổi dấu là điểm uốn.",
      en: "To find global extrema on [a, b], check only the finite candidate set: stationary points (f' = 0), corners/cusps, and endpoints a, b. The sign of f'' determines curvature: f'' < 0 is concave down (local max), f'' > 0 is concave up (local min), and a sign change marks an inflection point."
    },
    why: {
      vi: "MVT là 'cỗ máy chứng minh' đằng sau hầu hết các định lý lớn: chứng minh f' > 0 ⇒ hàm đồng biến, quy tắc L'Hôpital khử dạng vô định 0/0, công thức sai số Taylor và Định lý cơ bản của giải tích.",
      en: "MVT is the proof engine behind calculus: it proves f' > 0 implies monotonicity, justifies L'Hôpital's rule for 0/0 forms, yields Taylor's remainder formula, and underpins the Fundamental Theorem of Calculus."
    },
    specs: [
      [{ vi: "Điều kiện cần Fermat", en: "Fermat's condition" }, { vi: "Cực trị nội điểm khả vi $\\Rightarrow f'(c) = 0$", en: "Interior smooth extremum $\\Rightarrow f'(c) = 0$" }],
      [{ vi: "Kiểm tra bậc hai", en: "Second derivative test" }, { vi: "$f'(c)=0, f''(c)>0 \\Rightarrow$ cực tiểu; $f''(c)<0 \\Rightarrow$ cực đại", en: "$f'(c)=0, f''(c)>0 \\Rightarrow$ local min; $f''(c)<0 \\Rightarrow$ local max" }],
      [{ vi: "Quy tắc L'Hôpital", en: "L'Hôpital's rule" }, "$\\lim \\dfrac{f(x)}{g(x)} = \\lim \\dfrac{f'(x)}{g'(x)}$ ($0/0,\; \\infty/\\infty$)"],
      [{ vi: "Lặp Newton–Raphson", en: "Newton–Raphson step" }, "$x_{k+1} = x_k - \\dfrac{f(x_k)}{f'(x_k)}$"]
    ],
    fact: {
      vi: "Nếu bạn lái xe 120 km hết đúng 2 giờ (vận tốc trung bình 60 km/h), Định lý Giá trị Trung bình đảm bảo có ít nhất một khoảnh khắc đồng hồ tốc độ chỉ đúng 60 km/h — dù bạn tăng tốc hay phanh thế nào đi nữa.",
      en: "If you drive 120 km in exactly 2 hours (average speed 60 km/h), the Mean Value Theorem guarantees that at least once your speedometer read exactly 60 km/h."
    }
  },

  "integrals-series": {
    id: "integrals-series",
    level: 2,
    parent: "calculus-map",
    scene: "integrals-series",
    children: ["riemann-ftc", "taylor-fourier"],
    rel: ["derivatives", "multiple-jacobian", "stokes-unification"],
    chapters: ["04", "05", "06", "07", "08"],
    title: {
      vi: "Tích phân & Chuỗi vô hạn — Nghệ thuật Tích lũy",
      en: "Integrals & Infinite Series — The Art of Accumulation"
    },
    lead: {
      vi: "Cộng dồn liên tục (tích phân ∫) và cộng dồn rời rạc (chuỗi ∑) — hai mặt của cùng một ý tưởng tái tạo toàn thể từ vô hạn phần tử nhỏ.",
      en: "Continuous summation (integrals ∫) and discrete summation (series ∑) — two faces of the same idea of rebuilding the whole from infinitely many small pieces."
    },
    what: {
      vi: "Tích phân xác định ∫_a^b f(x) dx cộng dồn vô hạn dải diện tích có chiều rộng dx → 0, trong khi chuỗi vô hạn ∑ a_n cộng dồn vô hạn số hạng rời rạc. Khi các số hạng là lũy thừa (x − a)^n hoặc sóng sin(nx), chuỗi biến hàm siêu việt phức tạp thành đa thức hoặc phổ tần số dễ tính.",
      en: "The definite integral ∫_a^b f(x) dx accumulates infinitely many strips of width dx → 0, while an infinite series ∑ a_n sums infinitely many discrete terms. When terms are powers (x − a)^n or harmonics sin(nx), series represent transcendental functions as computable polynomials or frequency spectra."
    },
    how: {
      vi: "Định lý cơ bản của giải tích (FTC) phá bỏ gánh nặng tính giới hạn tổng Riemann bằng cách chỉ ra: diện tích tích lũy chính là hiệu nguyên hàm F(b) − F(a). Với các tích phân không có nguyên hàm sơ cấp (như e^(−x²)), ta khai triển thành chuỗi Taylor rồi tích phân từng số hạng.",
      en: "The Fundamental Theorem of Calculus (FTC) bypasses brute-force Riemann limits by showing accumulated area equals antiderivative change F(b) − F(a). For integrals with no elementary antiderivative (like e^(−x²)), we expand in a Taylor series and integrate term by term."
    },
    why: {
      vi: "Tích phân tính diện tích, thể tích tròn xoay, độ dài cung, xác suất (hàm mật độ Gauss), công cơ học; còn chuỗi Taylor và Fourier là xương sống của máy tính bỏ túi, nén ảnh JPEG/âm thanh MP3 và giải phương trình đạo hàm riêng.",
      en: "Integrals compute areas, volumes of revolution, arc length, Gaussian probabilities, and mechanical work; Taylor and Fourier series power scientific calculators, JPEG/MP3 compression, and PDE solvers."
    },
    specs: [
      [{ vi: "Tích phân Riemann", en: "Riemann integral" }, "$\\int_a^b f(x)\\,dx = \\lim_{\\|P\\| \\to 0} \\sum f(x_i^*)\\Delta x_i$"],
      [{ vi: "Định lý cơ bản (FTC)", en: "Fundamental Thm (FTC)" }, "$\\dfrac{d}{dx}\\int_a^x f(t)\\,dt = f(x);\\quad \\int_a^b F'(x)\\,dx = F(b) - F(a)$"],
      [{ vi: "Tích phân Gauss", en: "Gaussian integral" }, "$\\int_{-\\infty}^{\\infty} e^{-x^2}\\,dx = \\sqrt{\\pi}$"],
      [{ vi: "Chuỗi Taylor", en: "Taylor series" }, "$f(x) = \\sum_{n=0}^{\\infty} \\dfrac{f^{(n)}(a)}{n!}(x - a)^n$"]
    ],
    fact: {
      vi: "Tiêu chuẩn tích phân (Integral Test) nối trực tiếp chuỗi rời rạc với tích phân suy rộng: chuỗi điều hòa ∑ 1/n phân kỳ đúng bằng tốc độ tăng của ∫ 1/x dx = ln x, còn ∑ 1/n² hội tụ về π²/6!",
      en: "The Integral Test links discrete series directly to improper integrals: the harmonic series ∑ 1/n diverges like ∫ 1/x dx = ln x, whereas ∑ 1/n² converges to π²/6!"
    }
  },

  "riemann-ftc": {
    id: "riemann-ftc",
    level: 3,
    parent: "integrals-series",
    scene: "riemann-ftc",
    children: [],
    rel: ["tangent-slope", "taylor-fourier", "multiple-jacobian", "stokes-unification"],
    chapters: ["04", "05", "06"],
    title: {
      vi: "Tổng Riemann & Định lý Cơ bản (FTC)",
      en: "Riemann Sums & Fundamental Theorem of Calculus"
    },
    lead: {
      vi: "Chia mịn miền [a, b] thành n hình chữ nhật ngày càng hẹp: tổng diện tích hội tụ về tích phân, và tốc độ tăng diện tích A'(x) đúng bằng chiều cao f(x).",
      en: "Subdivide [a, b] into n ever-thinner rectangles: their total area converges to the integral, and the rate of area growth A'(x) equals the height f(x)."
    },
    what: {
      vi: "Tổng Riemann xấp xỉ diện tích có dấu dưới đường cong f(x) bằng các cột chữ nhật cao f(x_i*) và rộng Δx = (b−a)/n. Định lý Cơ bản (FTC) kết nối bất ngờ hai bài toán tưởng như tách biệt: bài toán tiếp tuyến (đạo hàm) và bài toán diện tích (tích phân).",
      en: "A Riemann sum approximates signed area under f(x) using rectangles of height f(x_i*) and width Δx = (b−a)/n. The Fundamental Theorem (FTC) reveals that the tangent problem and the area problem are exact inverses."
    },
    how: {
      vi: "Khi biên phải x nhích thêm một đoạn nhỏ h, diện tích A(x) = ∫_a^x f(t) dt tăng thêm một dải mảnh có diện tích xấp xỉ f(x)·h. Do đó [A(x+h) − A(x)] / h → f(x), tức A'(x) = f(x)! Nhờ vậy, cộng dồn vô số biến thiên nhỏ ∫_a^b F'(x) dx triệt tiêu ở mọi điểm trung gian và chỉ còn F(b) − F(a).",
      en: "When the right edge x nudges by h, area A(x) = ∫_a^x f(t) dt gains a thin strip of area ≈ f(x)·h. Thus [A(x+h) − A(x)] / h → f(x), proving A'(x) = f(x)! Consequently, summing infinitesimal changes ∫_a^b F'(x) dx telescopes to F(b) − F(a)."
    },
    why: {
      vi: "Công thức Newton–Leibniz F(b) − F(a) chính là trường hợp 1 chiều của Công thức Stokes tổng quát ∫_Ω dω = ∫_∂Ω ω: miền Ω là đoạn [a, b], còn biên ∂Ω chỉ gồm hai đầu mút {b} − {a}.",
      en: "Newton–Leibniz F(b) − F(a) is literally the 1D special case of Generalized Stokes ∫_Ω dω = ∫_∂Ω ω: the domain Ω is the interval [a, b], and its oriented boundary ∂Ω is simply {b} − {a}."
    },
    specs: [
      [{ vi: "Tổng Riemann trái/giữa", en: "Left/Midpoint sum" }, "$S_n = \\sum_{i=1}^n f(x_i^*)\\Delta x,\\quad \\Delta x = \\dfrac{b-a}{n}$"],
      [{ vi: "FTC Phần 1", en: "FTC Part 1" }, "$A(x) = \\int_a^x f(t)\\,dt \\Rightarrow A'(x) = f(x)$"],
      [{ vi: "FTC Phần 2", en: "FTC Part 2" }, "$\\int_a^b f(x)\\,dx = F(b) - F(a)$ ($F' = f$)"],
      [{ vi: "Kỹ thuật tích phân", en: "Core techniques" }, { vi: "Đổi biến (u-sub), Từng phần (IBP), Phân thức, Suy rộng", en: "u-substitution, Integration by parts, Partial fractions, Improper" }]
    ],
    fact: {
      vi: "Nếu dùng quy tắc hình thang hoặc Simpson (xấp xỉ bằng parabol thay vì hình chữ nhật), sai số giảm cực nhanh theo O(1/n²) và O(1/n⁴) thay vì O(1/n) của tổng Riemann trái/phải.",
      en: "Replacing rectangles with trapezoids or parabolas (Simpson's rule) slashes numerical integration error to O(1/n²) and O(1/n⁴) instead of O(1/n)."
    }
  },

  "taylor-fourier": {
    id: "taylor-fourier",
    level: 3,
    parent: "integrals-series",
    scene: "taylor-fourier",
    children: [],
    rel: ["riemann-ftc", "tangent-slope"],
    chapters: ["07", "08"],
    title: {
      vi: "Chuỗi Taylor & Fourier — Giải phẫu hàm bằng đa thức và sóng",
      en: "Taylor & Fourier Series — Dissecting Functions into Polynomials & Waves"
    },
    lead: {
      vi: "Khớp dần đạo hàm bậc 1, 2, 3, ..., n tại một điểm để đa thức Taylor ôm sát đường cong như làn da thứ hai — và mở rộng sang phổ sóng tuần hoàn Fourier.",
      en: "Match derivatives of order 1, 2, 3, ..., n at a point so Taylor polynomials hug the curve like a second skin — and extend to periodic Fourier harmonics."
    },
    what: {
      vi: "Đa thức Taylor bậc n là mở rộng tự nhiên của tiếp tuyến: tiếp tuyến chỉ khớp f(a) và f'(a); đa thức Taylor khớp luôn độ cong f''(a), độ xoắn f'''(a),... giúp xấp xỉ cực chuẩn các hàm siêu việt như sin(x), cos(x), e^x, ln(1+x) trong bán kính hội tụ R.",
      en: "The degree-n Taylor polynomial generalizes the tangent line: while a tangent matches f(a) and f'(a), Taylor matches curvature f''(a), third derivative f'''(a), and beyond — approximating sin(x), cos(x), e^x, ln(1+x) to arbitrary precision inside radius of convergence R."
    },
    how: {
      vi: "Trong hoạt ảnh bên trái cho sin(x), P₁(x) = x chỉ tốt rất gần 0; thêm −x³/6 (P₃) kéo vùng bám rộng ra tới ±1.5; thêm +x⁵/120 (P₅) và −x⁷/5040 (P₇) ôm gần trọn cả một chu kỳ sóng! Phần dư Lagrange R_n(x) = f^(n+1)(ξ)·x^(n+1)/(n+1)! cho chặn sai số chính xác.",
      en: "In the animation for sin(x), P₁(x) = x works only near 0; adding −x³/6 (P₃) extends the fit past ±1.5; adding +x⁵/120 (P₅) and −x⁷/5040 (P₇) hugs nearly a full wave cycle! The Lagrange remainder R_n(x) = f^(n+1)(ξ)·x^(n+1)/(n+1)! gives an exact error bound."
    },
    why: {
      vi: "CPU không có mạch phần cứng riêng cho 'sin(x)' — nó tính bằng đa thức xấp xỉ! Trong vật lý, dao động nhỏ sin θ ≈ θ tạo nên con lắc điều hòa; trong tối ưu hóa, xấp xỉ Taylor bậc hai tạo ra phương pháp Newton và ma trận Hessian.",
      en: "CPUs evaluate sin(x) and e^x using polynomial approximations! In physics, sin θ ≈ θ yields harmonic oscillators; in optimization, second-order Taylor expansion defines Newton's method and the Hessian matrix."
    },
    specs: [
      [{ vi: "Khai triển sin(x)", en: "sin(x) expansion" }, "$x - \\dfrac{x^3}{3!} + \\dfrac{x^5}{5!} - \\dfrac{x^7}{7!} + \\cdots\\quad (R = \\infty)$"],
      [{ vi: "Khai triển e^x", en: "e^x expansion" }, "$1 + x + \\dfrac{x^2}{2!} + \\dfrac{x^3}{3!} + \\cdots\\quad (R = \\infty)$"],
      [{ vi: "Bán kính hội tụ R", en: "Radius of convergence" }, "$\\dfrac{1}{R} = \\limsup_{n\\to\\infty} |a_n|^{1/n}$ (Cauchy–Hadamard)"],
      [{ vi: "Công thức Euler", en: "Euler's formula" }, "$e^{i\\theta} = \\cos\\theta + i\\sin\\theta$ (Taylor $\\leftrightarrow$ Fourier)"]
    ],
    fact: {
      vi: "Cẩn thận: tồn tại hàm trơn vô hạn C^∞ (như e^(−1/x²) tại x = 0) có mọi đạo hàm tại 0 đều bằng 0 nên chuỗi Taylor bằng 0 đồng nhất, khác hẳn chính hàm số đó!",
      en: "Subtlety: there exist infinitely smooth C^∞ functions (like e^(−1/x²) at x = 0) whose derivatives at 0 are all zero, so their Taylor series is identically 0 and fails to equal the function!"
    }
  },

  "multivariable": {
    id: "multivariable",
    level: 2,
    parent: "calculus-map",
    scene: "multivariable",
    children: ["gradient-tangent", "hessian-lagrange", "multiple-jacobian", "vector-stokes"],
    rel: ["derivatives", "integrals-series", "stokes-unification"],
    chapters: ["09", "10", "11", "12", "13", "14", "15"],
    title: {
      vi: "Giải tích Nhiều biến & Vector — Không gian ℝⁿ",
      en: "Multivariable & Vector Calculus — Into ℝⁿ Space"
    },
    lead: {
      vi: "Đưa đạo hàm và tích phân lên mặt cong, không gian 3 chiều và trường vector: Gradient, Hessian, Nhân tử Lagrange, Jacobian và bộ ba Green–Stokes–Gauss.",
      en: "Lifts derivatives and integrals onto surfaces, 3D volumes, and vector fields: Gradient, Hessian, Lagrange Multipliers, Jacobians, and Green–Stokes–Gauss."
    },
    what: {
      vi: "Khi hàm phụ thuộc vào nhiều biến z = f(x, y) hoặc ánh xạ giữa các không gian vector F : ℝⁿ → ℝᵐ, một số đạo hàm đơn lẻ không còn đủ. Đạo hàm trở thành vector Gradient ∇f hoặc ma trận Jacobi J, độ cong trở thành ma trận Hessian H, còn tích phân mở rộng thành tích phân bội, đường và mặt.",
      en: "When a function depends on several variables z = f(x, y) or maps ℝⁿ → ℝᵐ, a single derivative number is no longer enough. The derivative becomes the Gradient vector ∇f or Jacobian matrix J, curvature becomes the Hessian matrix H, and integrals expand into multiple, line, and surface integrals."
    },
    how: {
      vi: "Từ Chương 09 đến 15, ta leo qua bốn bậc thang hình học: (1) Đạo hàm riêng, mặt phẳng tiếp xúc và quy tắc chuỗi; (2) Tối ưu không ràng buộc (Hessian) và có ràng buộc (Lagrange); (3) Tích phân bội và hệ số co giãn thể tích |det J|; (4) Trường vector (div, curl) và các định lý biên Green–Stokes–Gauss.",
      en: "Across Chapters 09–15, we climb four geometric tiers: (1) Partial derivatives, tangent planes, and chain rule; (2) Unconstrained (Hessian) and constrained (Lagrange) optimization; (3) Multiple integrals and volume scaling |det J|; (4) Vector fields (div, curl) and boundary theorems Green–Stokes–Gauss."
    },
    why: {
      vi: "Đây là ngôn ngữ trực tiếp của học sâu (lan truyền ngược trên hàng tỷ trọng số), cơ học chất lưu (Navier–Stokes), điện từ học (4 phương trình Maxwell) và đồ họa máy tính 3D.",
      en: "This is the native language of deep learning (backpropagation over billions of weights), fluid dynamics (Navier–Stokes), electromagnetism (Maxwell's equations), and 3D computer graphics."
    },
    specs: [
      [{ vi: "Gradient", en: "Gradient" }, "$\\nabla f = (\\partial_{x_1} f, \\dots, \\partial_{x_n} f)$"],
      [{ vi: "Ma trận Hessian", en: "Hessian matrix" }, "$H_{ij} = \\dfrac{\\partial^2 f}{\\partial x_i \\partial x_j}$"],
      [{ vi: "Định thức Jacobian", en: "Jacobian determinant" }, "$dV = \\left|\\det \\dfrac{\\partial(x,y,z)}{\\partial(u,v,w)}\\right| du\\,dv\\,dw$"],
      [{ vi: "Toán tử Vector", en: "Vector operators" }, "$\\operatorname{div}\\mathbf{F} = \\nabla\\cdot\\mathbf{F},\\quad \\operatorname{curl}\\mathbf{F} = \\nabla\\times\\mathbf{F}$"]
    ],
    fact: {
      vi: "Trong không gian ℝⁿ, sự tồn tại của mọi đạo hàm riêng chưa đủ để đảm bảo hàm khả vi (hay thậm chí liên tục)! Khả vi toàn phần yêu cầu tồn tại một siêu phẳng tiếp xúc xấp xỉ tốt theo mọi hướng đồng thời.",
      en: "In ℝⁿ, having all partial derivatives exist does NOT guarantee differentiability (or even continuity)! Total differentiability requires a single tangent hyperplane approximating the function from every direction at once."
    }
  },

  "gradient-tangent": {
    id: "gradient-tangent",
    level: 3,
    parent: "multivariable",
    scene: "gradient-tangent",
    children: [],
    rel: ["tangent-slope", "hessian-lagrange"],
    chapters: ["09", "10", "11"],
    title: {
      vi: "Gradient ∇f & Quy tắc chuỗi — La bàn dốc nhất trên bản đồ địa hình",
      en: "Gradient ∇f & Chain Rule — Steepest-Ascent Compass on Contour Maps"
    },
    lead: {
      vi: "Vector Gradient ∇f luôn vuông góc với đường đồng mức và chỉ đúng hướng hàm tăng nhanh nhất — nền tảng của thuật toán Hạ Gradient và Lan truyền ngược.",
      en: "The Gradient vector ∇f is always orthogonal to level curves and points strictly uphill — powering Gradient Descent and Backpropagation."
    },
    what: {
      vi: "Đạo hàm theo hướng đơn vị u là tích vô hướng D_u f = ∇f · u = ‖∇f‖ cos θ. Do đó f tăng nhanh nhất khi u cùng chiều ∇f (θ = 0), giảm nhanh nhất khi đi ngược −∇f (θ = π), và không đổi dọc theo đường đồng mức (θ = π/2).",
      en: "The directional derivative along unit vector u is D_u f = ∇f · u = ‖∇f‖ cos θ. Thus f increases fastest along ∇f (θ = 0), decreases fastest along −∇f (θ = π), and stays constant along level curves (θ = π/2)."
    },
    how: {
      vi: "Quan sát bản đồ đường đồng mức bên trái: các đường tròn đồng tâm là mức cao f(x, y) = c. Tại mỗi điểm, mũi tên ∇f chĩa vuông góc ra ngoài (leo dốc nhanh nhất), còn bước lặp Hạ Gradient x_{k+1} = x_k − η∇f đi ngược mũi tên để trượt thẳng xuống đáy thung lũng.",
      en: "On the contour map, concentric curves mark constant elevation f(x, y) = c. At every point, ∇f points orthogonally uphill, while Gradient Descent x_{k+1} = x_k − η∇f steps directly opposite to glide down into the valley."
    },
    why: {
      vi: "Khi ghép nhiều hàm thành đồ thị tính toán (mạng nơ-ron), Quy tắc chuỗi nhiều biến nhân liên tiếp các ma trận Jacobi từ đầu ra ngược về đầu vào — đó chính là thuật toán Backpropagation trong AI hiện đại.",
      en: "When composing layers in a neural network, the multivariable chain rule multiplies Jacobians backward from loss to weights — literally the Backpropagation algorithm of modern AI."
    },
    specs: [
      [{ vi: "Đạo hàm theo hướng", en: "Directional derivative" }, "$D_{\\mathbf{u}} f(p) = \\nabla f(p) \\cdot \\mathbf{u}$"],
      [{ vi: "Mặt phẳng tiếp xúc", en: "Tangent plane" }, "$z = f(a,b) + f_x(a,b)(x-a) + f_y(a,b)(y-b)$"],
      [{ vi: "Quy tắc chuỗi", en: "Multivariable chain rule" }, "$\\dfrac{d}{dt} f(\\mathbf{r}(t)) = \\nabla f(\\mathbf{r}(t)) \\cdot \\mathbf{r}'(t)$"],
      [{ vi: "Hạ Gradient", en: "Gradient Descent" }, "$\\theta_{k+1} = \\theta_k - \\eta \\nabla L(\\theta_k)$"]
    ],
    fact: {
      vi: "Nếu bạn đứng trên sườn núi và bước dọc theo đường đồng mức (vuông góc với ∇f), độ cao không đổi; muốn xuống núi nhanh nhất trong một bước ngắn, hãy đi theo hướng −∇f.",
      en: "Walking along a contour line (perpendicular to ∇f) keeps elevation constant; to lose altitude fastest in a short step, walk strictly along −∇f."
    }
  },

  "hessian-lagrange": {
    id: "hessian-lagrange",
    level: 3,
    parent: "multivariable",
    scene: "hessian-lagrange",
    children: [],
    rel: ["optimization-1d", "gradient-tangent"],
    chapters: ["12"],
    title: {
      vi: "Ma trận Hessian & Nhân tử Lagrange — Tối ưu hóa nhiều chiều",
      en: "Hessian Matrix & Lagrange Multipliers — Multivariable Optimization"
    },
    lead: {
      vi: "Khi tối ưu có ràng buộc g(x, y) = c, điểm tối ưu xuất hiện đúng lúc đường đồng mức f tiếp xúc với đường ràng buộc g: hai gradient song song ∇f = λ∇g.",
      en: "Under a constraint g(x, y) = c, the optimum occurs precisely where a level curve of f kisses the constraint curve g: their gradients align, ∇f = λ∇g."
    },
    what: {
      vi: "Với tối ưu tự do, ta giải ∇f = 0 rồi dùng ma trận đạo hàm bậc hai Hessian H để phân biệt cực tiểu (xác định dương), cực đại (xác định âm) và điểm yên ngựa (hai trị riêng trái dấu). Với tối ưu có ràng buộc g(x, y) = c, phương pháp Nhân tử Lagrange tìm điểm tiếp xúc nơi không thể trượt dọc g để tăng/giảm f thêm nữa.",
      en: "For unconstrained extrema, solve ∇f = 0 and inspect the Hessian matrix H to distinguish minima (positive definite), maxima (negative definite), and saddle points (mixed eigenvalues). Under constraint g(x, y) = c, Lagrange's method finds the tangency point where sliding along g can no longer improve f."
    },
    how: {
      vi: "Trong hoạt ảnh bên trái, đường đồng mức của f(x, y) = x² + y² (hình tròn) nở rộng dần từ gốc tọa độ. Khi còn cắt ngang đường thẳng ràng buộc g(x, y) = c, ta vẫn trượt được dọc g để giảm f. Ngay khoảnh khắc đường tròn vừa chạm tiếp tuyến với g, ta đạt cực tiểu và ∇f song song với ∇g!",
      en: "In the animation, circular level curves of f(x, y) = x² + y² expand from the origin. Whenever a circle crosses constraint line g(x, y) = c, you can still slide along g to shrink f. At the exact moment of tangency, ∇f aligns with ∇g and the constrained minimum is reached!"
    },
    why: {
      vi: "Nhân tử Lagrange λ có ý nghĩa kinh tế/kỹ thuật cực mạnh: nó là 'giá bóng' (shadow price) — tốc độ thay đổi giá trị tối ưu f* khi ta nới lỏng ngân sách ràng buộc c thêm một đơn vị (∂f*/∂c = λ).",
      en: "The multiplier λ carries a deep economic and physical meaning: it is the shadow price — the sensitivity of the optimal value f* when the constraint budget c relaxes by one unit (∂f*/∂c = λ)."
    },
    specs: [
      [{ vi: "Phương trình Lagrange", en: "Lagrange condition" }, "$\\nabla f(x^*) = \\lambda \\nabla g(x^*),\\quad g(x^*) = c$"],
      [{ vi: "Tiêu chuẩn Hessian 2D", en: "2D Hessian test" }, "$D = f_{xx} f_{yy} - (f_{xy})^2$ ($D>0$: cực trị, $D<0$: yên ngựa)"],
      [{ vi: "Ý nghĩa λ", en: "Meaning of λ" }, "$\\lambda = \\dfrac{df^*}{dc}$ (độ nhạy theo ràng buộc)"],
      [{ vi: "Tổng quát hóa", en: "Generalization" }, { vi: "Điều kiện KKT cho bất đẳng thức g(x) ≤ c", en: "KKT conditions for inequality constraints g(x) ≤ c" }]
    ],
    fact: {
      vi: "Trong không gian nhiều triệu chiều của mạng nơ-ron sâu, hầu hết các điểm dừng ∇L = 0 không phải cực tiểu cục bộ mà là điểm yên ngựa (saddle points) có cả trị riêng dương lẫn âm của Hessian!",
      en: "In the million-dimensional loss landscapes of deep neural networks, most stationary points ∇L = 0 are not local minima but saddle points with mixed Hessian eigenvalues!"
    }
  },

  "multiple-jacobian": {
    id: "multiple-jacobian",
    level: 3,
    parent: "multivariable",
    scene: "multiple-jacobian",
    children: [],
    rel: ["riemann-ftc", "vector-stokes"],
    chapters: ["13"],
    title: {
      vi: "Tích phân bội & Định thức Jacobian — Hệ số co giãn diện tích/thể tích",
      en: "Multiple Integrals & Jacobian Determinant — Local Area/Volume Scaling"
    },
    lead: {
      vi: "Đổi từ tọa độ Descartes (x, y) sang tọa độ cực (r, θ): một ô chữ nhật đều dr·dθ bị uốn và kéo giãn thành hình quạt có diện tích r·dr·dθ — chính là |det J|.",
      en: "Switching from Cartesian (x, y) to polar (r, θ) warps a uniform rectangle dr·dθ into a curved sector of area r·dr·dθ — captured exactly by |det J|."
    },
    what: {
      vi: "Tích phân kép ∬_D f(x, y) dA và tích phân bội ba ∭_E f dV tính thể tích, khối lượng, tâm khối lượng hay xác suất nhiều biến. Định lý Fubini cho phép tách chúng thành các tích phân lặp tuần tự; còn Định lý Đổi biến cho phép biến miền cong phức tạp thành hình chữ nhật đơn giản.",
      en: "Double integrals ∬_D f dA and triple integrals ∭_E f dV compute volume, mass, center of mass, and joint probabilities. Fubini's theorem turns them into iterated 1D integrals, while Change of Variables straightens curved domains into simple boxes."
    },
    how: {
      vi: "Khi áp dụng phép biến đổi T(u, v) = (x, y), một ô vuông nhỏ du×dv biến thành một hình bình hành cong có hai cạnh là (∂T/∂u)du và (∂T/∂v)dv. Diện tích hình bình hành đó chính là giá trị tuyệt đối của định thức ma trận Jacobi: dA = |det J(u, v)| du dv.",
      en: "Under a map T(u, v) = (x, y), a tiny du×dv box becomes an infinitesimal parallelogram spanned by (∂T/∂u)du and (∂T/∂v)dv. Its area is precisely the absolute Jacobian determinant: dA = |det J(u, v)| du dv."
    },
    why: {
      vi: "Nhờ tọa độ cực (dA = r dr dθ), ta tính được tích phân Gauss kinh điển ∫ e^(−x²) dx = √π chỉ trong 3 dòng! Trong học máy sinh (Normalizing Flows), |det J| là công thức chuyển đổi mật độ xác suất giữa không gian ẩn và dữ liệu.",
      en: "Polar coordinates (dA = r dr dθ) evaluate the famous Gaussian integral ∫ e^(−x²) dx = √π in three lines! In generative AI (Normalizing Flows), |det J| governs exact probability density transformation."
    },
    specs: [
      [{ vi: "Tọa độ cực (2D)", en: "Polar (2D)" }, "$x = r\\cos\\theta,\; y = r\\sin\\theta \\Rightarrow dA = r\\,dr\\,d\\theta$"],
      [{ vi: "Tọa độ trụ (3D)", en: "Cylindrical (3D)" }, "$dV = r\\,dr\\,d\\theta\\,dz$"],
      [{ vi: "Tọa độ cầu (3D)", en: "Spherical (3D)" }, "$dV = \\rho^2 \\sin\\varphi\\,d\\rho\\,d\\varphi\\,d\\theta$"],
      [{ vi: "Công thức tổng quát", en: "General formula" }, "$\\iint_R f(x,y)\\,dx\\,dy = \\iint_S f(T(u,v))\\,|\\det J|\\,du\\,dv$"]
    ],
    fact: {
      vi: "Ở gần gốc tọa độ (r → 0), yếu tố Jacobian r làm diện tích mảnh quạt co về 0; ở xa gốc (r lớn), cùng một góc dθ quét ra cung dài hơn r·dθ — đó là lý do trực quan vì sao không thể viết dA = dr dθ.",
      en: "Near the origin (r → 0), the Jacobian factor r shrinks sector area to zero; farther out, the same angle dθ sweeps a wider arc r·dθ — explaining visually why dA ≠ dr dθ."
    }
  },

  "vector-stokes": {
    id: "vector-stokes",
    level: 3,
    parent: "multivariable",
    scene: "vector-stokes",
    children: ["stokes-unification"],
    rel: ["multiple-jacobian", "riemann-ftc"],
    chapters: ["14", "15"],
    title: {
      vi: "Trường Vector: Độ phân kỳ (Div), Độ xoáy (Curl) & Bộ ba Định lý",
      en: "Vector Fields: Divergence, Curl & Green–Stokes–Gauss"
    },
    lead: {
      vi: "Đo công dọc đường cong (tích phân đường) và thông lượng qua mặt cong (tích phân mặt) bằng hai toán tử vi phân địa phương: div F và curl F.",
      en: "Measure work along curves (line integrals) and flux across surfaces (surface integrals) via two local differential operators: div F and curl F."
    },
    what: {
      vi: "Trường vector F(x, y, z) gắn một mũi tên (vận tốc dòng chảy, lực điện/từ) tại mỗi điểm trong không gian. Độ phân kỳ div F = ∇·F đo mức độ chất lưu 'phun ra' (nguồn > 0) hay 'hút vào' (rò < 0) tại một điểm; Độ xoáy curl F = ∇×F đo tốc độ và trục quay của một bánh xe guồng siêu nhỏ đặt trong dòng chảy.",
      en: "A vector field F(x, y, z) attaches an arrow (fluid velocity, electric/magnetic force) to every point in space. Divergence div F = ∇·F measures local expansion (source > 0) or compression (sink < 0); Curl ∇×F measures the microscopic spin of a tiny paddlewheel placed in the flow."
    },
    how: {
      vi: "Định lý Green (2D) và Định lý Stokes (mặt cong 3D) nối tổng độ xoáy vi mô bên trong miền với lưu thông (circulation) dọc đường biên kín. Định lý Phân kỳ Gauss nối tổng nguồn/rò bên trong thể tích V với tổng thông lượng (flux) xuyên qua mặt kín ∂V.",
      en: "Green's Theorem (2D) and Stokes' Theorem (3D surface) equate total microscopic curl inside a region to macroscopic circulation around its boundary loop. Gauss's Divergence Theorem equates total interior source/sink inside volume V to net flux escaping through closed surface ∂V."
    },
    why: {
      vi: "Toàn bộ điện từ học cổ điển (4 phương trình Maxwell), khí động lực học (lực nâng cánh máy bay qua lưu thông Kutta–Joukowski) và định luật bảo toàn năng lượng/khối lượng đều được viết trực tiếp bằng div, curl, Stokes và Gauss.",
      en: "All of classical electromagnetism (Maxwell's 4 equations), aerodynamics (lift via circulation), and conservation laws of mass and energy are written directly in terms of div, curl, Stokes, and Gauss."
    },
    specs: [
      [{ vi: "Định lý Green (2D)", en: "Green's Thm (2D)" }, "$\\oint_{\\partial D} (P\\,dx + Q\\,dy) = \\iint_D \\left(\\dfrac{\\partial Q}{\\partial x} - \\dfrac{\\partial P}{\\partial y}\\right) dA$"],
      [{ vi: "Định lý Stokes (3D)", en: "Stokes' Thm (3D)" }, "$\\oint_{\\partial S} \\mathbf{F}\\cdot d\\mathbf{r} = \\iint_S (\\nabla \\times \\mathbf{F})\\cdot d\\mathbf{S}$"],
      [{ vi: "Định lý Gauss (3D)", en: "Gauss Divergence" }, "$\\iint_{\\partial V} \\mathbf{F}\\cdot d\\mathbf{S} = \\iiint_V (\\nabla \\cdot \\mathbf{F})\\,dV$"],
      [{ vi: "Trường bảo toàn", en: "Conservative field" }, "$\\mathbf{F} = \\nabla\\varphi \\Rightarrow \\nabla \\times \\mathbf{F} = \\mathbf{0}$"]
    ],
    fact: {
      vi: "Bấm vào khối 'Hợp nhất Stokes ↗' ngay trên sơ đồ để phóng sâu lên Cấp 4 — xem cách mọi vòng xoáy bên trong tự triệt tiêu ở vách ngăn chung chỉ còn lại đường biên ngoài cùng!",
      en: "Click 'Stokes Unification ↗' in the diagram to zoom to Level 4 — watch interior micro-loops cancel pairwise on shared edges, leaving only the outer boundary!"
    }
  },

  "stokes-unification": {
    id: "stokes-unification",
    level: 4,
    parent: "vector-stokes",
    scene: "stokes-unification",
    children: [],
    rel: ["calculus-map", "riemann-ftc", "vector-stokes"],
    chapters: ["04", "14", "15", "16"],
    title: {
      vi: "Công thức Stokes Tổng quát — Một Phương trình cho Mọi Định lý",
      en: "Generalized Stokes' Theorem — One Formula to Rule Them All"
    },
    lead: {
      vi: "∫_∂Ω ω = ∫_Ω dω — Đỉnh cao của Giải tích: mọi biến thiên ở vách ngăn nội miền đều ngược chiều và tự triệt tiêu, chỉ còn lại đường biên ngoài cùng ∂Ω.",
      en: "∫_∂Ω ω = ∫_Ω dω — The summit of Calculus: all interior variations along shared walls point in opposite directions and cancel out, leaving only the outer boundary ∂Ω."
    },
    what: {
      vi: "Công thức Stokes tổng quát trên đa tạp định hướng Ω gom bốn định lý tưởng chừng khác nhau — Newton–Leibniz (FTC, 1D), Green (2D), Stokes cổ điển (mặt 3D) và Phân kỳ Gauss (khối 3D) — thành đúng một đẳng thức cô đọng duy nhất bằng ngôn ngữ dạng vi phân ω và đạo hàm ngoài dω.",
      en: "The Generalized Stokes Theorem on an oriented manifold Ω unifies four seemingly separate theorems — Fundamental Theorem of Calculus (1D), Green (2D), classical Stokes (3D surface), and Gauss Divergence (3D volume) — into a single concise equation using differential forms ω and exterior derivative dω."
    },
    how: {
      vi: "Hãy chạy mô phỏng 4 bước bên trái: chia miền Ω thành lưới các ô nhỏ. Mỗi ô có vòng định hướng ngược chiều kim đồng hồ đo vi phân cục bộ dω. Trên mọi cạnh chung giữa hai ô kề nhau, hai mũi tên đi ngược chiều nhau nên tổng bằng 0! Chỉ các cạnh nằm sát mép ngoài cùng không có ô hàng xóm mới sống sót — hợp thành tích phân biên ∫_∂Ω ω.",
      en: "Run the 4-step animation: tile Ω into micro-cells, each carrying a counterclockwise loop measuring local dω. On every shared interior wall between adjacent cells, opposite arrows cancel to zero! Only the outer boundary edges lack a neighbor to cancel them — surviving as the boundary integral ∫_∂Ω ω."
    },
    why: {
      vi: "Kết hợp với tính chất 'biên của một biên bằng rỗng' (∂(∂Ω) = ∅) và đối ngẫu d(dω) = 0 (tức curl(∇f) = 0 và div(curl F) = 0), Công thức Stokes mở thẳng cánh cửa sang Hình học Vi phân và Tô-pô đại số (đối đồng điều de Rham).",
      en: "Paired with 'the boundary of a boundary is empty' (∂(∂Ω) = ∅) and its dual d(dω) = 0 (encoding curl(∇f) = 0 and div(curl F) = 0), Stokes' Theorem opens the door straight into Differential Geometry and de Rham Cohomology."
    },
    specs: [
      [{ vi: "1D · Newton–Leibniz", en: "1D · FTC" }, "$\\int_a^b f'(x)\\,dx = f(b) - f(a)\\quad (\\Omega = [a,b])$"],
      [{ vi: "2D · Định lý Green", en: "2D · Green" }, "$\\iint_D (Q_x - P_y)\\,dA = \\oint_{\\partial D} P\\,dx + Q\\,dy$"],
      [{ vi: "2D trong ℝ³ · Stokes", en: "Surface · Stokes" }, "$\\iint_S (\\nabla \\times \\mathbf{F})\\cdot d\\mathbf{S} = \\oint_{\\partial S} \\mathbf{F}\\cdot d\\mathbf{r}$"],
      [{ vi: "3D · Gauss Divergence", en: "3D · Gauss" }, "$\\iiint_V (\\nabla\\cdot\\mathbf{F})\\,dV = \\iint_{\\partial V} \\mathbf{F}\\cdot d\\mathbf{S}$"]
    ],
    fact: {
      vi: "Đạo hàm ngoài thỏa mãn d² = 0 ở mọi chiều: ở bậc 0→1→2 nó là curl(grad f) = 0; ở bậc 1→2→3 nó là div(curl F) = 0. Tất cả đều là bóng chiếu của một sự thật hình học duy nhất: biên của một miền kín không có biên!",
      en: "The exterior derivative satisfies d² = 0 in every dimension: at 0→1→2 it says curl(grad f) = 0; at 1→2→3 it says div(curl F) = 0. Both are shadows of one geometric truth: the boundary of a boundary is empty!"
    }
  }
};
