---
layout: post
title: "One-variable optimisation problems"
chapter: '03'
order: 4
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Building the objective function from a word problem and finding maxima and minima including at the boundary: fencing, the can that uses least material, Snell's law, profit and least squares."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- turn a practical problem into finding the maximum or minimum of a one-variable function on a clearly stated domain;
- find the optimal solution and prove that it is a *global* extremum (including when the optimum lies on the boundary);
- derive Snell's law of refraction from Fermat's principle of least time;
- solve a one-parameter least squares problem — the first building block of linear regression.

</div>

## 1. Opening Problem: The $330\text{ ml}$ Can Using the Least Aluminium

A beverage manufacturer needs to design a cylindrical can with an exact volume of $V = 330\text{ ml} = 330\text{ cm}^3$. To save on aluminium costs, the total surface area $S$ of the can (two circular ends plus the cylindrical wall) must be **minimised**.

Should the can be short and wide, or tall and slim? Let us test a few values of the radius $r$ (with $h = \frac{330}{\pi r^2}$):

| Radius $r$ (cm) | $2.5$ | $3.0$ | $3.5$ | $3.745$ | $4.0$ | $4.5$ |
|---|---|---|---|---|---|---|
| Height $h$ (cm) | $16.81$ | $11.67$ | $8.58$ | $7.49$ | $6.57$ | $5.19$ |
| Aluminium area $S(r)$ ($\text{cm}^2$) | $303.3$ | $276.5$ | $265.6$ | $264.4$ | $265.5$ | $273.9$ |

**Questions:** From the table, $S(r)$ decreases and then increases, hitting a bottom somewhere around $r \approx 3.7\text{ cm}$. How do we find the exact optimal dimensions, and how can we be **certain** that no other $r$ (very small or very large) gives a smaller surface area?

Almost every "best", "cheapest", or "fastest" problem in engineering, physics, and economics follows the same analytic workflow.

## 2. Geometric Intuition and Modelling: Reducing Reality to One Variable

![Surface area optimization for a 330 ml can]({{ site.baseurl }}/img/chapter03/03_04_optimization_can.svg)
*Can surface area $A(r) = 2\pi r^2 + \frac{660}{r}$ attains its minimum when height equals diameter ($h = 2r$).*

Why does a one-variable function have an optimal point? Keep these four core intuitions in mind:

1. **Trade-off:** In the can problem, the surface area consists of two opposing parts: the area of the two ends $2\pi r^2$ (which grows as $r$ increases) and the wall area $\frac{2V}{r}$ (which shrinks as $r$ increases). The minimum sits right at the balance point between these two competing trends.
2. **Using constraints to eliminate variables:** Real-world problems often involve 2–3 variables ($r$ and $h$), but they always come with a constraint equation (such as $\pi r^2 h = 330$). The constraint reduces everything to a **single variable**.
3. **Practical domain:** Geometric dimensions are non-negative, or bounded by available materials. Thus the objective function always lives on a closed interval $[a, b]$ or an open interval $(0, \infty)$ — and endpoints must always be checked.
4. **Flatness around the bottom:** At a smooth optimum ($S'(r^*) = 0$), the tangent line is horizontal. Consequently, nudging the radius slightly (say by $10\%$) increases the surface area by very little (on the order of $(\Delta r)^2 \sim 1\%$). This explains why engineers can adjust product proportions with almost no loss in optimality.

## 3. Procedure and Precise Theorems

**The 5-step procedure for one-variable optimisation:**
1. **Name variables with units:** Sketch a diagram (if applicable), label the variables, and write the quantity to optimise (the objective function).
2. **Eliminate variables and state the domain:** Use the constraint equation to express the objective in terms of a single variable, and state its valid domain clearly.
3. **Find critical points:** Solve $f'(x) = 0$ or find where $f'(x)$ does not exist inside that domain.
4. **Verify global optimality:**
   - If the domain is a closed interval $[a, b]$: evaluate and compare $f$ at all critical points and at both endpoints $a, b$.
   - If the domain is an open or half-open interval: use the sign of $f'$ (Theorem 1 below), or check convexity $f'' \ge 0$ (lesson 03_02).
5. **Conclude:** Answer the original question directly, with units, and verify that the result makes physical sense.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (A single critical point).** Let $f$ be differentiable on an interval $I$ and have **exactly one** critical point $c$ in $I$. If $c$ is a local minimum, then $c$ is the **global minimum** on $I$ (and similarly for a local maximum).
</div>

## 4. Mathematical Essence and Proofs ("Why Does It Work?")

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Suppose for contradiction that there exists $d \in I$ (say $d > c$) such that $f(d) < f(c)$.

Since $c$ is a local minimum, there exists $\delta > 0$ such that $f(x) \ge f(c)$ for all $x \in [c, c+\delta]$ (with $c + \delta < d$). Consider the continuous function $f$ on the closed interval $[c, d]$: by the Weierstrass theorem, $f$ attains its maximum at some point $e \in [c, d]$, and:

$$f(e) \ge f(c) > f(d) \implies e \ne d.$$

- If $e \in (c, d)$: by Fermat's theorem, $f'(e) = 0$, so $e \ne c$ is a second critical point in $I$ — contradicting the assumption that $c$ is unique.
- If $e = c$: then $f(x) \le f(c)$ on all of $[c, d]$. Combined with $f(x) \ge f(c)$ on $[c, c+\delta]$, this forces $f(x) = f(c)$ (constant) on $[c, c+\delta]$. Then every point in $(c, c+\delta)$ has $f' = 0$, again contradicting the uniqueness of $c$!

Hence no $d \in I$ can satisfy $f(d) < f(c)$, so $c$ is the global minimum on $I$.
</div>

**Subtle points to remember:**
- **Local $\ne$ Global:** Finding $f'(c) = 0$ and $f''(c) > 0$ only guarantees that $c$ is a minimum *in a small neighbourhood*. If the domain is $(0, \infty)$ and the function has multiple critical points (or asymptotes), you **must** build a variation table or use Theorem 1 / convexity to establish global optimality.
- **Second-order sensitivity near the optimum:** By the second-order Taylor approximation at an optimal point $f'(x^*) = 0$, we have $\Delta f = f(x^* + \Delta x) - f(x^*) \approx \frac{1}{2}f''(x^*)(\Delta x)^2$. The change in the objective is proportional only to the *square* of the deviation in the variable!

## 5. Worked Examples and Exploratory Experiments

<div class="textbook-example" markdown="1">
**Example 1 (Fencing along a river).** You have $100\text{ m}$ of fencing to enclose a rectangular plot along a straight river (the side along the river needs no fence). What is the largest possible area?

Let $x$ (m) be the side perpendicular to the river. The side parallel to the river has length $100 - 2x$. The area to maximise is:

$$A(x) = x(100 - 2x), \qquad x \in [0, 50].$$

We have $A'(x) = 100 - 4x = 0 \iff x = 25$. Comparing values at the critical point and both endpoints: $A(0) = A(50) = 0$, $A(25) = 1250$. Thus the maximum area is $1250\text{ m}^2$ with dimensions $25\text{ m} \times 50\text{ m}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (The $330\text{ ml}$ can).** A cylinder of radius $r$ and height $h$ has volume $V = \pi r^2 h = 330\text{ cm}^3$. Substituting $h = \dfrac{V}{\pi r^2}$, the total surface area is:

$$S(r) = 2\pi r^2 + 2\pi rh = 2\pi r^2 + \frac{2V}{r}, \qquad r > 0.$$

Solving $S'(r) = 4\pi r - \dfrac{2V}{r^2} = 0 \iff r^3 = \dfrac{V}{2\pi}$ gives $r^* = \left(\dfrac{330}{2\pi}\right)^{1/3} \approx 3.745\text{ cm}$. Then $h^* = \dfrac{V}{\pi (r^*)^2} = 2r^* \approx 7.49\text{ cm}$ and $S_{\min} \approx 264.4\text{ cm}^2$. Since $S''(r) = 4\pi + \dfrac{4V}{r^3} > 0$ on $(0, \infty)$, $S$ is convex and this is definitely the global minimum.

Conclusion: the can using the least aluminium has **height equal to diameter** ($h = 2r$). For a real can with $r = 3.3\text{ cm}$, $S \approx 268.4\text{ cm}^2$, only $1.5\%$ above the optimum. Real cans are taller because the lid and base are thicker than the wall to withstand pressure, and a slimmer can is easier to hold.
</div>

<div class="textbook-example" markdown="1">
**Exploratory Experiment (Sensitivity near the optimum).** Check how much the aluminium area increases when the radius $r$ deviates from the optimal $r^* \approx 3.745\text{ cm}$ of a $330\text{ ml}$ can:

| Scenario | Radius $r$ (cm) | Deviation $\frac{r - r^*}{r^*}$ | Surface area $S(r)$ ($\text{cm}^2$) | Increase $\frac{S(r) - S_{\min}}{S_{\min}}$ |
|---|---|---|---|---|
| Theoretical optimum | $3.745$ | $0\%$ | $264.4$ | $0\%$ |
| $-10\%$ deviation | $3.371$ | $-10\%$ | $267.2$ | $+1.06\%$ |
| $+10\%$ deviation | $4.120$ | $+10\%$ | $266.9$ | $+0.95\%$ |
| Standard $330\text{ ml}$ can | $3.300$ | $-11.9\%$ | $268.4$ | $+1.51\%$ |

Answer these three exploratory questions:
1. Why does a $\pm 10\%$ error in the radius increase the aluminium area by only about $1\%$?
2. If the lid and base are $k$ times as thick as the wall, what replaces the condition $h = 2r$ (see Exercise 5)?
3. If we remove the top lid (making an open-top cylindrical cup), will the optimal height be $r$ or $2r$?

<details markdown="1">
<summary>Experiment Analysis Hints</summary>

1. Because at $r^*$, $S'(r^*) = 0$: the first-order error vanishes, so the increase is proportional to $(\Delta r)^2$, and $(0.1)^2 = 0.01 = 1\%$.
2. When the lid and base are $k$ times as thick as the wall, material usage is proportional to $2k\pi r^2 + \frac{2V}{r}$, which is minimised when $h = 2kr$ (thicker lids $\implies$ smaller radius and taller can!).
3. Open-top cup: $S = \pi r^2 + \frac{2V}{r}$, so $S' = 2\pi r - \frac{2V}{r^2} = 0 \implies V = \pi r^3 \implies h = r$ (height equals radius).

</details>
</div>

## Short video

{% include reel.html src="optimal-can.mp4" caption="The most economical can: a cylinder of volume 330 cm³ with changing radius; the surface area is smallest when the height equals the diameter, where A′(r) = 0; A'' > 0 confirming the minimum, lids costing twice as much giving h = 4r, changing the volume while h = 2r stays, comparison with a cube and a sphere, and the flat bottom: a 10% error in the radius costs only about 1% more (silent video, about 3 minutes 12 seconds)." %}

## 6. Applications

From minimising travel time in physics to maximising profit and fitting data in machine learning, the exact same derivative toolkit solves them all.

### Group A – Physics: Snell's Law from Fermat's Principle

Light travels from point $A$ (height $a$ above water) to point $B$ (depth $b$ below water), separated horizontally by $d$; its speed is $v_1$ in air and $v_2$ in water. By Fermat's principle, the ray follows the path of **least time**. If the ray hits the water surface at horizontal coordinate $x$, the total travel time is:

$$T(x) = \frac{\sqrt{a^2 + x^2}}{v_1} + \frac{\sqrt{b^2 + (d-x)^2}}{v_2}.$$

Differentiating with respect to $x$:

$$T'(x) = \frac{x}{v_1\sqrt{a^2 + x^2}} - \frac{d-x}{v_2\sqrt{b^2 + (d-x)^2}} = \frac{\sin\theta_1}{v_1} - \frac{\sin\theta_2}{v_2},$$

where $\theta_1, \theta_2$ are the angles of incidence and refraction relative to the normal. Setting $T'(x) = 0$ immediately gives $\dfrac{\sin\theta_1}{v_1} = \dfrac{\sin\theta_2}{v_2}$ — **Snell's law**! Moreover, both terms in $T(x)$ have positive second derivatives, so $T(x)$ is convex and the stationary point is the unique global minimum.

### Group B – Economics: Optimal Pricing

Market demand is $p = 100 - 0.5q$ (thousand VND), and production cost is $C(q) = 20q + 500$. Profit as a function of output $q$ is:

$$P(q) = (100 - 0.5q)q - 20q - 500 = 80q - 0.5q^2 - 500.$$

Solving $P'(q) = 80 - q = 0 \implies q = 80$, which gives optimal price $p = 60$ thousand VND and maximum profit $P(80) = 2700$. Since $P''(q) = -1 < 0$, this is the global maximum.

### Group C – Machine Learning: One-Parameter Least Squares

Find the slope $w$ so that the line $y = wx$ best fits the dataset $(1, 2), (2, 3), (3, 7)$ in the sense of minimising the sum of squared errors $L(w) = \sum_{i} (y_i - w x_i)^2$. Solving $L'(w) = -2\sum_i x_i(y_i - wx_i) = 0$ yields the closed-form formula:

$$w = \frac{\sum x_i y_i}{\sum x_i^2} = \frac{1\cdot 2 + 2\cdot 3 + 3\cdot 7}{1^2 + 2^2 + 3^2} = \frac{29}{14} \approx 2.071.$$

Since $L''(w) = 2\sum x_i^2 > 0$, $L$ is strictly convex, so this is the unique global minimum. Multivariable linear regression (Chapter 12) does the exact same thing using gradients.

## 7. Exercises and Extensions

The exercises are structured across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory, followed by a Demidovich synthesis set.

**Tier 1 – Computational.**

1. Two positive numbers add up to $20$. What is their largest possible product?
2. Find the point on the parabola $y = x^2$ closest to $(0, 2)$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $x(20 - x)$ is largest when $x = 10$: product $100$.
2. Minimise $D(x) = x^2 + (x^2 - 2)^2$: $D' = 2x(2x^2 - 3) = 0$, $x = \pm\sqrt{3/2}$. Points $(\pm\sqrt{1.5},\ 1.5)$, distance $\tfrac{\sqrt{7}}{2} \approx 1.32$.

</details>

**Tier 2 – Conceptual.**

3. From a $12\text{ cm}$ square card, cut four squares of side $x$ from the corners and fold into an open-top box. Find $x$ to maximise the volume.
4. A window consists of a rectangle topped by a semicircle, with total perimeter $6\text{ m}$. Find the radius that maximises the window's area.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $V = x(12 - 2x)^2$, $x \in [0, 6]$. $V' = (12 - 2x)(12 - 6x) = 0$ at $x = 2$. $V_{\max} = 128\text{ cm}^3$.
4. Width $2r$, rectangular height $h$: $2r + 2h + \pi r = 6$. $A = 2rh + \tfrac{1}{2}\pi r^2 = r(6 - 2r - \pi r) + \tfrac{1}{2}\pi r^2$. $A' = 6 - 4r - \pi r = 0$, $r = \tfrac{6}{4 + \pi} \approx 0.84\text{ m}$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Prove that for a cylindrical can of volume $V$ whose lid and base are $k$ times as thick as the wall, total material is minimised when $h = 2kr$.
6. Generalise least squares: find $b$ minimising $\sum (y_i - b)^2$. What happens with $\sum \lvert y_i - b\rvert$?
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. Material is proportional to $M = 2k\pi r^2 + 2\pi rh = 2k\pi r^2 + \tfrac{2V}{r}$. Setting $M' = 0$ gives $r^3 = \tfrac{V}{2k\pi}$, i.e. $\pi r^2 h = V = 2k\pi r^3$, hence $h = 2kr$.
6. $b = \bar{y}$ (the arithmetic mean). For absolute values, the derivative (where it exists) equals the number of $y_i < b$ minus the number of $y_i > b$; the minimum is attained at the **median**.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Method selection)* How does the step of verifying global optimality differ when optimising on a closed interval $[a, b]$ versus on an open interval $(0, \infty)$?
8. *(Critical evaluation)* A student solves the river-fencing problem (Example 1) by setting $A'(x) = 0 \implies x = 25$, checking $A''(25) = -4 < 0$, and immediately concluding $A(25)$ is the maximum without checking the domain $[0, 50]$. In what kind of problem can this shortcut fail badly? Give an example of an optimisation problem whose real-world optimum lies at a **boundary endpoint** rather than at a stationary point $f'(x) = 0$.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. On $[a, b]$, you only need to list critical points in $(a, b)$, compute $f(a), f(b)$, and compare values directly (checking $f''$ is not even required). On $(0, \infty)$, there are no endpoints to evaluate, so you must use a variation table, Theorem 1 (unique critical point), or convexity ($f'' \ge 0$) to rule out the function dropping lower toward infinity.
8. Ignoring the boundary is dangerous whenever the stationary point falls *outside* the valid domain or the optimum lies at an endpoint. For example, in the shore-to-island cable problem (Exercise 12 below), if land cable is nearly as expensive as underwater cable (say $480$ vs. $500$ million VND/km) and the distance $AC = 5\text{ km}$ is short, the analytic root of $C'(x) = 0$ can exceed $5\text{ km}$ ($x > 5$, outside $[0, 5]$) — in that case, the optimal route is to lay the cable straight from $A$ to $B$ (the endpoint $x = 5$)!
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* If we fit a general line $y = wx + b$ (two parameters $w, b$) to data by minimising the least-squares loss $L(w, b) = \sum_{i=1}^n (y_i - wx_i - b)^2$, how can we optimise *both* $w$ and $b$ simultaneously? Hint: fix $w$ and find the optimal $b$ using Exercise 6, then substitute back to obtain a one-variable optimisation problem in $w$!
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. For fixed $w$, the $b$ that minimises $\sum (y_i - wx_i - b)^2$ is the mean: $b^*(w) = \bar{y} - w\bar{x}$. Substituting into $L(w, b^*(w)) = \sum \big[(y_i - \bar{y}) - w(x_i - \bar{x})\big]^2$ reduces the problem to a one-variable fit through the origin after centering by the means, immediately yielding $w^* = \dfrac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$!
{: start="9"}

</details>

**Synthesis Level (Demidovich style).**

10. Find the maximum area of a rectangle inscribed in a semicircle of radius $R$ (two vertices on the diameter, two on the semicircular arc).
11. Find the radius $r$ and height $h$ of the right circular cylinder of maximum volume inscribed in a sphere of radius $R$.
12. A cable runs from station $A$ on a straight shoreline to island $B$, which is $3\text{ km}$ offshore. The point $C$ on the shore closest to $B$ is $5\text{ km}$ from $A$. Laying cable costs $300$ million VND/km on land and $500$ million VND/km underwater. Choose a point $M$ on $AC$ at distance $x$ from $C$ to minimise the total cost.
13. Find the point on the curve $y = \sqrt{x}$ closest to $(4, 0)$.
14. Among all right circular cones of given slant height $l$, find the height $h$ that maximises the volume.
15. Let $a, b > 0$. Find the minimum value of $f(x) = \dfrac{a}{\sin x} + \dfrac{b}{\cos x}$ on $\left(0, \dfrac{\pi}{2}\right)$.
{: start="10"}

<details markdown="1">
<summary>Answers & Hints (Demidovich)</summary>

10. Let half the width be $x \in [0, R]$ and the height be $\sqrt{R^2 - x^2}$. Maximising $x^2(R^2 - x^2)$ gives $x = \tfrac{R}{\sqrt{2}}$, so the maximum area is $A_{\max} = R^2$.
11. $r^2 = R^2 - \tfrac{h^2}{4}$, $V(h) = \pi\left(R^2 - \tfrac{h^2}{4}\right)h$ for $h \in [0, 2R]$. $V'(h) = 0 \implies h = \dfrac{2R}{\sqrt{3}}$, $r = R\sqrt{\dfrac{2}{3}}$.
12. Total cost $C(x) = 300(5 - x) + 500\sqrt{x^2 + 9}$ for $x \in [0, 5]$. Solving $C'(x) = -300 + \tfrac{500x}{\sqrt{x^2+9}} = 0$ gives $x = \dfrac{9}{4} = 2.25\text{ km}$.
13. Minimise $D^2(x) = (x - 4)^2 + x = x^2 - 7x + 16$ ($x \ge 0$): $x = \dfrac{7}{2}$, giving the point $\left(\dfrac{7}{2},\, \sqrt{\dfrac{7}{2}}\right)$ and distance $\dfrac{\sqrt{15}}{2}$.
14. $V(h) = \tfrac{1}{3}\pi(l^2 - h^2)h$ ($0 \le h \le l$). $V'(h) = \tfrac{1}{3}\pi(l^2 - 3h^2) = 0 \implies h = \dfrac{l}{\sqrt{3}}$.
15. $f'(x) = -\tfrac{a\cos x}{\sin^2 x} + \tfrac{b\sin x}{\cos^2 x} = 0 \implies \tan x = (a/b)^{1/3}$. Then $\sin x = \tfrac{a^{1/3}}{\sqrt{a^{2/3}+b^{2/3}}}$ and $\cos x = \tfrac{b^{1/3}}{\sqrt{a^{2/3}+b^{2/3}}}$, yielding $f_{\min} = \left(a^{2/3} + b^{2/3}\right)^{3/2}$.
{: start="10"}

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **5-step procedure:** Name variables with units $\to$ Use constraints to reduce to one variable & state domain $\to$ Find critical points $\to$ Verify global extremum (compare endpoints or use Theorem 1 / convexity) $\to$ Answer with units.
- **Global guarantees:** A unique critical point that is a local minimum on an interval is the global minimum; for convex functions, every stationary point is a global minimum.
- **Classic results:** The optimal can has $h = 2r$; Snell's law is the condition $T'(x) = 0$; least squares gives $w = \sum x_i y_i / \sum x_i^2$.
</div>
