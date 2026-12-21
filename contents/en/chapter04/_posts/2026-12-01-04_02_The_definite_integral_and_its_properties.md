---
layout: post
title: "The definite integral and its properties"
chapter: '04'
order: 2
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The definite integral as a limit of Riemann sums, which functions are integrable, and the linearity, additivity, comparison and symmetry properties."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the definition of the definite integral as the limit of Riemann sums when the mesh size tends to $0$;
- distinguish integrable classes of functions (continuous, monotone, bounded with finitely many discontinuities) from bounded non-integrable functions;
- apply linearity, additivity over intervals, comparison, bounds, and symmetry to compute or estimate integrals;
- distinguish displacement from distance travelled in motion.

</div>

## 1. Opening Problem: Needing a Concept Independent of the Partition

In lesson 04_01, the Riemann sums of $y = x^2$ on $[0, 1]$ all approached $\dfrac{1}{3}$ for left, right, and midpoint rules on uniform partitions.

In real-world science and data, however, things are more complex:
- Measurement points are often **unevenly spaced**.
- Velocity $v(t) = t - 2$ can be **negative** when an object moves backward, then **positive** when it moves forward.
- A function may have jump discontinuities or isolated discontinuities.

**The question:** How do we define a single number for "signed area" that **does not depend on how we partition or choose sample points**? And how do we build fast rules of computation so we do not have to set up a Riemann sum and take a limit every single time?

## 2. Geometric Intuition: Partition Mesh and Signed Area

![Signed area and additivity of definite integral]({{ site.baseurl }}/img/chapter04/04_02_definite_integral_props.svg)
*Definite integral measures signed area—positive above the axis (green), negative below (red)—and splits additively at $c$.*

To ensure every Riemann sum converges to the same number regardless of whether the partition is uniform or uneven, we cannot merely require the number of pieces $n \to \infty$; we must require **the width of the widest subinterval to tend to $0$**:

$$\lVert P\rVert = \max_{1\le i\le n} \Delta x_i \to 0.$$

When $\lVert P\rVert$ is small, every rectangle becomes thin simultaneously across the entire interval $[a, b]$.

Geometrically, the definite integral $\int_a^b f(x)\,dx$ carries three key intuitions:
1. **Signed area:** Regions where the graph lies *above* the horizontal axis contribute positively; regions *below* contribute negatively.
2. **Bounding rectangles:** If $m \le f(x) \le M$ on $[a, b]$, the region under the graph always contains a rectangle of height $m$ and fits inside a rectangle of height $M$, so the area lies between $m(b-a)$ and $M(b-a)$.
3. **Symmetry across the $y$-axis or origin:** On a symmetric interval $[-a, a]$, the two halves of an odd function's graph cancel completely to $0$, whereas those of an even function double.

## 3. Discovering Patterns: When Do Riemann Sums Converge?

Compare the following three functions on $[0, 1]$ as $\lVert P\rVert \to 0$:

| Function | Graph feature | Riemann sums as $\lVert P\rVert \to 0$ | Integrable? |
|---|---|---|---|
| $f(x) = x^2$ | Continuous on $[0, 1]$ | Every partition and choice of $\xi_i$ converges to $\dfrac{1}{3}$ | Yes |
| $g(x) = \begin{cases} 1 & x = 0.5 \\ 0 & x \neq 0.5 \end{cases}$ | Discontinuous at exactly $1$ point | If $\xi_i = 0.5$, it adds at most $1\cdot \Delta x_i \le \lVert P\rVert \to 0$ | Yes (equals $0$) |
| $D(x) = \begin{cases} 1 & x \in \mathbb{Q} \\ 0 & x \notin \mathbb{Q} \end{cases}$ | Jumps between $0$ and $1$ densely everywhere | Choosing $\xi_i \in \mathbb{Q} \implies S = 1$; choosing $\xi_i \notin \mathbb{Q} \implies S = 0$ | **No** |

Answer these $3$ discovery questions:
1. Why does changing the value of a function at finitely many points (like $g(x)$) not change its integral?
2. What core feature prevents the Dirichlet function $D(x)$ from having a common limit, even though it is bounded ($0 \le D(x) \le 1$)?
3. Without computing Riemann sums, predict $\int_{-2}^2 (x^3 + 5)\,dx$ using symmetry intuition.

<details markdown="1">
<summary>Hints for analyzing the discovery questions</summary>

1. A single point of discontinuity belongs to at most $2$ subintervals of a partition. Their lengths are at most $\lVert P\rVert$, so the change in the Riemann sum is at most $2M\lVert P\rVert \to 0$.
2. In *every* arbitrarily small subinterval $[x_{i-1}, x_i]$, there are both rational and irrational numbers. No matter how fine the partition is, picking rational $\xi_i$ always gives $1$ while picking irrational $\xi_i$ always gives $0$: the two sums never approach each other.
3. Split into $\int_{-2}^2 x^3\,dx + \int_{-2}^2 5\,dx$. Since $x^3$ is odd on $[-2, 2]$, its negative and positive parts cancel to $0$; the remaining integral is a rectangle of width $4$ and height $5$, giving $20$.

</details>

## 4. Formal Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Definite integral).** For a partition $P$, let $\lVert P\rVert=\max_i\Delta x_i$ be the mesh (largest step) of $P$. A function $f$ defined on $[a,b]$ is (Riemann) integrable if there exists a number $I$ such that for every $\varepsilon>0$ there is $\delta>0$ so that every Riemann sum with $\lVert P\rVert<\delta$, regardless of the choice of sample points, satisfies $\left\lvert\sum f(\xi_i)\Delta x_i-I\right\rvert<\varepsilon$. Then

$$\int_a^b f(x)\,dx=I=\lim_{\lVert P\rVert\to0}\sum_{i=1}^n f(\xi_i)\,\Delta x_i .$$

</div>

The symbol $\int$ is an elongated S (sum), and $dx$ recalls $\Delta x$. The variable $x$ is a **dummy variable**: $\int_a^bf(x)\,dx=\int_a^bf(t)\,dt$.

Endpoint conventions: $\int_a^af(x)\,dx=0$ and $\int_b^af(x)\,dx=-\int_a^bf(x)\,dx$.

### Darboux sums and the integrability criterion
{: #darboux-sums}

Let $f \colon [a, b] \to \mathbb{R}$ be bounded and let $P = \{a = x_0 < x_1 < \dots < x_n = b\}$ be a partition of $[a, b]$. On each subinterval $[x_{i-1}, x_i]$, set

$$m_i = \inf_{[x_{i-1}, x_i]} f, \qquad M_i = \sup_{[x_{i-1}, x_i]} f .$$

<div class="textbook-definition" markdown="1">
**Definition 2 (Darboux sums).** The lower Darboux sum and the upper Darboux sum of $f$ for the partition $P$ are

$$L(f, P) = \sum_{i=1}^n m_i\,\Delta x_i, \qquad U(f, P) = \sum_{i=1}^n M_i\,\Delta x_i .$$
</div>

Since $m_i \le f(\xi_i) \le M_i$ for every sample point $\xi_i$, every Riemann sum for $P$ is trapped: $L(f, P) \le \sum f(\xi_i)\,\Delta x_i \le U(f, P)$.

A partition $P'$ is a **refinement** of $P$ if $P \subset P'$.

<div class="textbook-theorem" markdown="1">
**Monotonicity under refinement.** If $P'$ is a refinement of $P$, then

$$L(f, P) \le L(f, P') \le U(f, P') \le U(f, P).$$

Consequently $L(f, P_1) \le U(f, P_2)$ for any two partitions $P_1, P_2$.
</div>

Adding a point $c$ inside a subinterval $[x_{i-1}, x_i]$, the $\inf$ on each new subinterval is at least $m_i$ and the $\sup$ on each new subinterval is at most $M_i$, so the lower sum does not decrease and the upper sum does not increase; repeating this for each added point gives the inequality above. For any two partitions, $L(f, P_1) \le L(f, P_1 \cup P_2) \le U(f, P_1 \cup P_2) \le U(f, P_2)$.

The set of lower sums is bounded above (by every upper sum) and the set of upper sums is bounded below, so the **lower integral** and the **upper integral**

$$\underline{\int_a^b} f = \sup_P L(f, P), \qquad \overline{\int_a^b} f = \inf_P U(f, P)$$

exist, and always $\underline{\int_a^b} f \le \overline{\int_a^b} f$.

<div class="textbook-statement" markdown="1">
**Darboux integrability criterion.** A bounded function $f$ is integrable on $[a, b]$ if and only if for every $\varepsilon > 0$ there exists a partition $P$ of $[a, b]$ such that

$$U(f, P) - L(f, P) < \varepsilon .$$

This is equivalent to $\underline{\int_a^b} f = \overline{\int_a^b} f$, and then the common value equals $\int_a^b f(x)\,dx$.
</div>

<div class="textbook-example" markdown="1">
**Example (A step function with one discontinuity).** Consider on $[0, 2]$ the function

$$f(x) = \begin{cases} 1, & 0 \le x < 1, \\ 3, & 1 \le x \le 2. \end{cases}$$

Let $\varepsilon > 0$. Choose $h > 0$ with $h < 1$ and $4h < \varepsilon$, and take $P = \{0,\ 1 - h,\ 1 + h,\ 2\}$. On $[0, 1 - h]$ the function equals $1$, on $[1 + h, 2]$ it equals $3$, and on $[1 - h, 1 + h]$ one has $\inf f = 1$, $\sup f = 3$. Hence

$$U(f, P) - L(f, P) = (3 - 1)\cdot 2h = 4h < \varepsilon .$$

By the Darboux criterion, $f$ is integrable on $[0, 2]$, and $\int_0^2 f(x)\,dx = 1\cdot 1 + 3\cdot 1 = 4$.
</div>

For the Dirichlet function $D$ on $[0, 1]$, every subinterval has $\inf D = 0$ and $\sup D = 1$, so $U(D, P) - L(D, P) = 1$ for every partition $P$: the criterion fails and $D$ is not integrable.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Integrable functions).** On a closed interval $[a,b]$:

1. continuous functions are integrable;
2. monotone functions are integrable;
3. bounded functions with finitely many discontinuities are integrable, and changing values at finitely many points does not affect the integral.

Every integrable function is bounded.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**A bounded function that is not integrable.** The Dirichlet function is $D(x)=1$ if $x$ is rational and $D(x)=0$ if $x$ is irrational. On $[0,1]$, every subinterval contains both rationals and irrationals. Choosing all $\xi_i$ rational gives Riemann sum $1$; choosing all $\xi_i$ irrational gives $0$. There is no common limit, so $D$ is not Riemann integrable.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Properties of the integral).** Let $f,g$ be integrable on the relevant intervals and $c$ a constant.

1. Linearity: $\int_a^b(f+g)=\int_a^bf+\int_a^bg$ and $\int_a^bcf=c\int_a^bf$.
2. Additivity: $\int_a^bf=\int_a^cf+\int_c^bf$ for all $a,b,c$ (when the integrals exist).
3. Comparison: if $f\le g$ on $[a,b]$ ($a<b$), then $\int_a^bf\le\int_a^bg$.
4. Bounds: if $m\le f\le M$ on $[a,b]$, then $m(b-a)\le\int_a^bf\le M(b-a)$.
5. Absolute value inequality: $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Symmetry).** Let $f$ be integrable on $[-a,a]$.

- If $f$ is odd, then $\int_{-a}^af=0$.
- If $f$ is even, then $\int_{-a}^af=2\int_0^af$.
</div>

## 5. Proofs and Mathematical Essence: Why Does It Work?

### Why are familiar functions integrable?

The proof of part 1 of Theorem 1 uses **uniform continuity** on the closed interval $[a, b]$ (lesson 01_06): when $\lVert P\rVert$ is sufficiently small, the oscillation $\sup - \inf$ of $f$ on *every* subinterval is simultaneously less than $\varepsilon/(b-a)$, so the upper and lower sums differ by at most $\varepsilon$. Part 2 for uniform partitions follows directly from Theorem 1 of lesson 04_01: every Riemann sum lies between $L_n$ and $R_n$, which differ by $\lvert f(b)-f(a)\rvert(b-a)/n\to0$.

### Why do the algebraic and symmetry properties hold?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2 (1, 3, 4) and idea of Theorem 3.** With the same partition and sample points,

$$\sum(f+g)(\xi_i)\Delta x_i=\sum f(\xi_i)\Delta x_i+\sum g(\xi_i)\Delta x_i, \qquad \sum cf(\xi_i)\Delta x_i=c\sum f(\xi_i)\Delta x_i.$$

Letting $\lVert P\rVert\to0$ gives property (1). If $f\le g$ on $[a,b]$, every Riemann sum of $f$ is at most the corresponding sum of $g$; taking the limit preserves $\le$, giving (3). Applying (3) to $m\le f\le M$ and using $\int_a^bm\,dx=m(b-a)$ gives (4).

For Theorem 3, choose a partition symmetric about $0$ and symmetric sample points $\xi_{-i} = -\xi_i$: the Riemann sum terms on $[-a, 0]$ and $[0, a]$ either have opposite signs and cancel (if $f$ is odd) or are identical (if $f$ is even).
</div>

**Essence of $\left\lvert\int_a^b f\right\rvert \le \int_a^b \lvert f\rvert$:** On the left-hand side, positive and negative regions can cancel before taking the absolute value. On the right-hand side, all negative regions are flipped positive before summing, so the total is always at least as large.

<div class="textbook-example" markdown="1">
**Example 1 (Geometry and symmetry).**

- $\int_0^2(2x+1)\,dx$ is the area of a trapezoid with parallel bases $f(0)=1$, $f(2)=5$, and height $2$: $\dfrac{1+5}2\cdot2=6$.
- $\int_{-2}^2\sqrt{4-x^2}\,dx$ is the area of a semicircle of radius $2$: $2\pi$.
- $\int_{-1}^1x^3\,dx=0$ because $x^3$ is odd on $[-1, 1]$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Linearity).** We know $\int_0^1x^2\,dx=\tfrac13$ and $\int_0^1x\,dx=\tfrac12$ (lesson 04_01). Therefore,

$$\int_0^1(3x^2-2x+5)\,dx=3\cdot\tfrac13-2\cdot\tfrac12+5\cdot1=5 .$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Estimation when no elementary antiderivative exists).** On $[0,1]$, since $0 \le x^2 \le 1$, we have $e^{-1}\le e^{-x^2}\le1$. Applying the bounds property (Theorem 2, part 4) with $b-a = 1$:

$$0.367\approx e^{-1}\le\int_0^1e^{-x^2}\,dx\le1 .$$

This integral cannot be evaluated in terms of elementary functions; its approximate value is $0.7468$ (lesson 04_05).
</div>

## 6. Applications

From the essence of "signed area" and "interval additivity," the definite integral plays a foundational role across many fields:

### Group A – Physics: Displacement and Distance

A particle moves along a line with velocity $v(t)=t-2$ (m/s), $0\le t\le4$.
- **Displacement** is $\int_0^4v\,dt$: it consists of two triangles of area $2$ below the axis ($0\le t\le2$) and $2$ above the axis ($2\le t\le4$), so the displacement is $-2+2=0$: the particle moves $2\text{ m}$ backward and then $2\text{ m}$ forward, returning to its starting point.
- **Distance travelled** does not allow backward motion to cancel forward motion, so it is $\int_0^4\lvert v\rvert\,dt = 2 + 2 = 4\text{ m}$.

### Group B – Machine Learning, Probability & Economics

- **Machine learning and probability (Probability density functions):** A continuous random variable $X$ has a density function $p(x)\ge0$ satisfying $\int_{-\infty}^{\infty}p(x)\,dx=1$, and the probability of falling in $[a,b]$ is $P(a\le X\le b)=\int_a^bp(x)\,dx$. For example, if $X$ is uniform on $[0,10]$, then $p(x)=0.1$ on $[0,10]$, so $P(2\le X\le5)=0.1\cdot3=0.3$. Additivity of the integral over intervals corresponds directly to adding probabilities of disjoint events.
- **Economics (Accumulated revenue):** Total revenue from time $t=a$ to $t=b$, given the revenue rate $r(t)$ (VND/day), is $\int_a^br(t)\,dt$; interval additivity lets us sum quarterly revenues to obtain annual revenue.

## 7. Exercises and Extensions

**Tier 1 – Computational.**

1. Compute $\int_0^3\lvert x-1\rvert\,dx$ geometrically.
2. Given $\int_0^2f=3$ and $\int_0^5f=7$, find $\int_2^5f$ and $\int_5^22f$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. Two triangles: area $\tfrac12\cdot1\cdot1+\tfrac12\cdot2\cdot2=2.5$.
2. $\int_2^5f=7-3=4$; $\int_5^22f=-2\cdot4=-8$.

</details>

**Tier 2 – Conceptual.**

3. Prove that $\dfrac12\le\int_1^2\dfrac{dx}x\le1$.
4. Evaluate $\int_{-\pi}^{\pi}x^2\sin x\,dx$ and $\int_{-1}^1(x^5+3)\,dx$ without finding antiderivatives.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. On $[1,2]$, $\tfrac12\le\tfrac1x\le1$; apply the bounds property with $b-a=1$. (The exact value is $\ln2\approx0.693$.)
4. $x^2\sin x$ is odd, so its integral is $0$. $\int_{-1}^1x^5=0$ and $\int_{-1}^13=6$, so the total is $6$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Prove that $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$ (assuming $f$ and $\lvert f\rvert$ are integrable).
6. Let $f$ be continuous with $f\ge0$ on $[a,b]$ and $\int_a^bf=0$. Prove that $f\equiv0$ on $[a,b]$. Does the conclusion still hold if continuity is dropped?
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. We have $-\lvert f\rvert\le f\le\lvert f\rvert$; applying comparison yields $-\int_a^b\lvert f\rvert \le \int_a^b f \le \int_a^b\lvert f\rvert$.
6. If there were $c\in[a,b]$ with $f(c)>0$, continuity would give a subinterval $[c-\delta,c+\delta]\cap[a,b]$ (of length $\ell>0$) on which $f\ge f(c)/2$; additivity and comparison would give $\int_a^bf\ge\ell f(c)/2>0$, a contradiction. Without continuity it fails: a function equal to $1$ at one point and $0$ elsewhere has integral $0$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* A student claims: *"If $\int_{-1}^1 f(x)\,dx = 0$, then $f$ must be an odd function."* Is this statement true or false? If false, provide a counterexample.
8. *(Classification)* Order the following function classes on $[a, b]$ by strict inclusion: differentiable functions, continuous functions, monotone functions, Riemann integrable functions, bounded functions. Identify the boundary separating each pair.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. **False.** Theorem 3 only states the forward direction ($f$ odd $\implies \int_{-a}^a f = 0$), not the converse. A simple counterexample is $f(x) = x^2 - \dfrac{1}{3}$, which is **even** rather than odd, yet $\int_{-1}^1 \left(x^2 - \frac{1}{3}\right)dx = \frac{2}{3} - \frac{2}{3} = 0$.
8. Differentiable $\subsetneq$ Continuous $\subsetneq$ Riemann integrable $\subsetneq$ Bounded (while monotone functions lie inside Riemann integrable functions but need not be continuous). Boundaries: continuous but not differentiable ($\lvert x\rvert$); integrable but not continuous (step functions); bounded but not integrable (Dirichlet function).
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* Briefly explore the difference between the **Riemann integral** (partitioning the domain $x$) and the **Lebesgue integral** (partitioning the range $y$). Why is the Dirichlet function $D(x)$ not Riemann integrable, yet Lebesgue integrable with value $0$?
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. The Lebesgue integral groups together points $x$ sharing similar values $f(x)$ and multiplies by the "measure" of that set of points. For the Dirichlet function on $[0,1]$, the set of rationals $\mathbb{Q}\cap[0,1]$ is countable and thus has Lebesgue measure $0$, while the irrationals have measure $1$. Hence $\int_{[0,1]} D\,d\mu = 1\cdot 0 + 0\cdot 1 = 0$.
{: start="9"}

</details>

**Supplementary Exercises (Demidovich Style).**

10. Evaluate $\displaystyle\int_{-2}^{2} \left(x^3\cos x + \sqrt{4-x^2}\right)\,dx$ using parity and geometry.
11. Prove the inequality: $\dfrac{1}{2} \le \displaystyle\int_0^1 \frac{dx}{\sqrt{4-x^2+x^4}} \le \frac{2}{\sqrt{15}}$.
12. Without evaluating the integrals, compare $I_1=\displaystyle\int_0^1 e^{-x^2}\,dx$ and $I_2=\displaystyle\int_0^1 e^{-x^3}\,dx$.
13. Let $f, g$ be continuous on $[a,b]$. Prove the Cauchy–Schwarz inequality:
$$\left(\int_a^b f(x)g(x)\,dx\right)^2 \le \left(\int_a^b f(x)^2\,dx\right)\left(\int_a^b g(x)^2\,dx\right)$$
by considering $P(t)=\displaystyle\int_a^b \big(f(x)+t\,g(x)\big)^2\,dx \ge 0$ for all $t\in\mathbb{R}$.
14. Prove that $\displaystyle\lim_{n\to\infty}\int_0^1 \frac{x^n}{1+x}\,dx = 0$ using comparison properties of the definite integral.
15. Suppose $f$ is continuous on $\mathbb{R}$ and satisfies $f(x)+f(1-x)=1$ for all $x$. Compute $\displaystyle\int_0^1 f(x)\,dx$.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints</summary>

10. $x^3\cos x$ is odd on $[-2,2]$ (integral is $0$), and $\int_{-2}^2\sqrt{4-x^2}\,dx$ is the area of a semicircle of radius $2$, giving $2\pi$.
11. On $[0,1]$, $0\le x^2(1-x^2)\le \dfrac{1}{4}$, so $\dfrac{15}{4}\le 4-x^2+x^4\le 4$. Taking reciprocals of square roots and integrating over $[0,1]$ yields $\dfrac{1}{2}\le I\le \dfrac{2}{\sqrt{15}}$.
12. On $(0,1)$, $x^2 > x^3$, so $e^{-x^2} < e^{-x^3}$; thus $I_1 < I_2$.
13. Expanding $P(t)=At^2+2Bt+C\ge 0$ with $A=\int_a^b g^2\,dx$, $B=\int_a^b fg\,dx$, $C=\int_a^b f^2\,dx$: if $A=0$ then $g\equiv 0$ and $B=0$; if $A>0$ then the discriminant satisfies $\Delta'=B^2-AC\le 0$.
14. On $[0,1]$, $0\le \dfrac{x^n}{1+x}\le x^n$, hence $0\le \int_0^1 \dfrac{x^n}{1+x}\,dx \le \int_0^1 x^n\,dx = \dfrac{1}{n+1}\to 0$.
15. Let $I=\int_0^1 f(x)\,dx = \int_0^1 f(1-x)\,dx$. Adding gives $2I=\int_0^1 [f(x)+f(1-x)]\,dx=1$, so $I=\dfrac{1}{2}$.
{: start="10"}

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Formal definition:** $\int_a^b f(x)\,dx = \lim_{\lVert P\rVert\to 0}\sum f(\xi_i)\Delta x_i$, independent of the partition and sample points as the mesh size tends to $0$.
- **Darboux sums:** For bounded $f$, $L(f, P) \le U(f, P)$; refinement increases the lower sum and decreases the upper sum. $f$ is integrable if and only if for every $\varepsilon > 0$ there is a partition $P$ with $U(f, P) - L(f, P) < \varepsilon$.
- **Integrability conditions:** Continuous functions, monotone functions, and bounded functions with finitely many discontinuities are integrable. The Dirichlet function is bounded but densely discontinuous, so it is not Riemann integrable.
- **Core properties:** Linearity, interval additivity, comparison, bounds $m(b-a)\le\int_a^b f\le M(b-a)$, $\left\lvert\int_a^b f\right\rvert\le\int_a^b\lvert f\rvert$, and even/odd symmetry on $[-a, a]$.
- **Physical distinction:** The integral of velocity $v(t)$ is displacement (signed); the integral of speed $\lvert v(t)\rvert$ is distance travelled.
</div>
