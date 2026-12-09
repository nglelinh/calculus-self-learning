---
layout: post
title: "Monotonicity and extrema"
chapter: '03'
order: 1
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Intervals of increase and decrease from the sign of f', critical points, the first and second derivative tests, and the maximum and minimum on a closed interval."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain *why* the sign of the derivative $f'$ determines intervals of increase, decrease, and the locations of peaks and valleys on a graph;
- find all critical points accurately (including both where $f'(c) = 0$ and where $f'(c)$ does not exist);
- apply and compare the first derivative test and the second derivative test;
- find the global maximum and minimum of a continuous function on a closed interval $[a, b]$ and solve applied problems on drug concentration, profit, and inequalities.

</div>

## 1. Opening Problem: Monitoring Drug Concentration in the Blood

After a patient takes a dose of medication, the drug concentration in the blood over time $t$ (hours) is modelled by:

$$C(t) = 5t e^{-0.5t} \quad (\text{mg/L}), \qquad t \ge 0.$$

A laboratory measures the concentration at several discrete times:

| Time $t$ (hours) | $0$ | $1$ | $2$ | $3$ | $4$ | $6$ |
|---|---|---|---|---|---|---|
| Concentration $C(t)$ (mg/L) | $0$ | $3.03$ | $3.68$ | $3.35$ | $2.71$ | $1.49$ |

**Questions:** From the table, the concentration rises from $t = 0$ to around $t = 2$, then gradually declines. However, a physician needs an exact answer to ensure the drug stays below the toxic threshold of $4\text{ mg/L}$:
1. Does the concentration peak at exactly $t = 2$ hours, or at an intermediate time such as $t = 1.85$ or $2.12$ hours?
2. After that peak, could the concentration rise again later?

Instead of testing hundreds of values of $t$, the derivative $C'(t)$ tells us precisely *where the function increases*, *where it decreases*, and *where its highest peak lies*.

## 2. Geometric Intuition: Tangent Slopes, Peaks, and Valleys

![Monotonicity and local extrema of x^3 - 3x]({{ site.baseurl }}/img/chapter03/03_01_monotonicity_extrema.svg)
*The sign of $f'(x)$ determines increasing ($f'>0$), decreasing ($f'<0$), and local extrema of $f(x) = x^3 - 3x$.*

Before stating the theorems, observe the visual relationship between the shape of the graph $y = f(x)$ and the tangent slope $f'(x)$:

1. **Upward vs. downward tangents:** If $f'(x) > 0$ on an interval, the tangent line tilts upward to the right, so the graph rises ($f$ increases). Conversely, $f'(x) < 0$ tilts the tangent downward, so the graph falls ($f$ decreases).
2. **At hilltops and valley bottoms:** When transitioning from rising to falling (or vice versa), the tangent slope must switch from positive to negative. This can happen in only two ways:
   - The graph rounds smoothly over a peak or trough, where the tangent is horizontal: $f'(c) = 0$.
   - The graph has a sharp corner or cusp (like $f(x) = \lvert x\rvert$ at $x = 0$), where $f'(c)$ does not exist.
3. **Intuition warning — the "plateau":** A horizontal tangent ($f'(c) = 0$) does *not* guarantee an extremum! For instance, $f(x) = x^3$ has a horizontal tangent at $x = 0$, yet to the left the tangent slopes upward ($f' > 0$) and to the right it keeps sloping upward ($f' > 0$). Thus we must check for a **sign change** of $f'$ across $c$.
4. **Endpoint effect on $[a, b]$:** If we restrict the graph to a closed interval $[a, b]$, the highest or lowest value can occur at the endpoints $a, b$ without requiring a horizontal tangent there.

## 3. Definitions and Precise Theorems

From Corollary 1 of lesson 02_05 (derived from the Mean Value Theorem), on an interval: $f' > 0$ implies $f$ is strictly increasing, and $f' < 0$ implies $f$ is strictly decreasing. Thus, to determine where a function is monotonic, we examine the sign of $f'$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Extrema and critical points).**
- A function $f$ has a *local maximum* at $c$ if $f(c) \ge f(x)$ for all $x$ sufficiently close to $c$; it has a *local minimum* at $c$ if $f(c) \le f(x)$ for all $x$ sufficiently close to $c$.
- An interior point $c$ of the domain is a *critical point* if $f'(c) = 0$ or $f'(c)$ does not exist.
</div>

By Fermat's theorem (lesson 02_05), interior local extrema can occur only at critical points. To classify which critical points are genuine extrema, we have two standard tests.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (First derivative test).** Let $f$ be continuous at a critical point $c$ and differentiable in a neighbourhood of $c$ (except possibly at $c$).
- If $f'$ changes sign from $+$ to $-$ as $x$ passes through $c$, then $f$ has a local maximum at $c$.
- If $f'$ changes sign from $-$ to $+$, then $f$ has a local minimum at $c$.
- If $f'$ does not change sign across $c$, then $c$ is not an extremum.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Second derivative test).** Suppose $f'(c) = 0$ and $f''(c)$ exists.
- If $f''(c) < 0$, then $f$ has a local maximum at $c$.
- If $f''(c) > 0$, then $f$ has a local minimum at $c$.
- If $f''(c) = 0$, the test is **inconclusive** (return to the first derivative test).
</div>

To find the **global maximum and minimum** on a closed interval $[a, b]$, the Weierstrass theorem (lesson 01_06) guarantees that a continuous function attains both on $[a, b]$. They can occur only at critical points in $(a, b)$ or at the endpoints $a, b$:
1. Find all critical points $c \in (a, b)$.
2. Evaluate $f(c)$ at those critical points and $f(a), f(b)$ at both endpoints.
3. The largest value is the global maximum, and the smallest is the global minimum on $[a, b]$.

## 4. Mathematical Essence and Proofs ("Why Does It Work?")

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1 (case of sign change from $+$ to $-$).** Since $f'$ changes sign from $+$ to $-$ at $c$, there exists $\delta > 0$ such that $f' > 0$ on $(c-\delta, c)$ and $f' < 0$ on $(c, c+\delta)$.
- For every $x \in (c-\delta, c)$, the Mean Value Theorem gives $f(c) - f(x) = f'(\xi)(c - x) > 0$ (since $f'(\xi) > 0$ and $c - x > 0$), so $f(x) < f(c)$.
- For every $x \in (c, c+\delta)$, $f(x) - f(c) = f'(\xi)(x - c) < 0$ (since $f'(\xi) < 0$ and $x - c > 0$), so $f(x) < f(c)$.

Hence $f(x) \le f(c)$ for all $x \in (c-\delta, c+\delta)$, meaning $c$ is a local maximum. The opposite case is proved analogously.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2.** Suppose $f'(c) = 0$ and $f''(c) < 0$. By the definition of the second derivative:

$$f''(c) = \lim_{h \to 0} \frac{f'(c+h) - f'(c)}{h} = \lim_{h \to 0} \frac{f'(c+h)}{h} < 0.$$

By sign preservation for limits, for all sufficiently small nonzero $h$ we have $\dfrac{f'(c+h)}{h} < 0$.
- When $h < 0$ (to the left of $c$): the denominator is negative, so the numerator $f'(c+h) > 0$.
- When $h > 0$ (to the right of $c$): the denominator is positive, so the numerator $f'(c+h) < 0$.

Thus $f'$ changes sign from $+$ to $-$ across $c$. Applying Theorem 1, $f$ has a local maximum at $c$.
</div>

**Subtle points to remember:**
- **Geometric meaning of $f''(c)$:** The second derivative $f''(c)$ measures the rate of change of the slope. If $f'(c) = 0$ and $f''(c) < 0$, the slope is currently $0$ and *decreasing* — meaning before $c$ the slope was positive (graph rising) and after $c$ the slope is negative (graph falling), forming a downward-opening peak!
- **Why is $f''(c) = 0$ inconclusive?** The three functions $f(x) = x^4$, $g(x) = -x^4$, and $h(x) = x^3$ all satisfy $f'(0) = f''(0) = 0$, yet at $x = 0$ they give a local minimum, a local maximum, and no extremum, respectively.
- **Do not miss non-differentiable points:** Theorem 2 applies only when $f'(c) = 0$ and $f''(c)$ exists. At sharp corners like $x = 0$ for $\lvert x\rvert$ or $x^{2/3}$, the second derivative test cannot be used; only the first derivative test detects the extremum.

## 5. Worked Examples and Exploratory Experiments

<div class="textbook-example" markdown="1">
**Example 1.** Study $f(x) = x^3 - 3x^2 - 9x + 5$.

We have $f'(x) = 3x^2 - 6x - 9 = 3(x+1)(x-3)$. Sign table:

| $x$ | $(-\infty,-1)$ | $-1$ | $(-1,3)$ | $3$ | $(3,\infty)$ |
|---|---|---|---|---|---|
| $f'$ | $+$ | $0$ | $-$ | $0$ | $+$ |
| $f$ | increasing | local max $10$ | decreasing | local min $-22$ | increasing |

Quick check with the second derivative test: $f''(x) = 6x - 6$, giving $f''(-1) = -12 < 0$ (local maximum) and $f''(3) = 12 > 0$ (local minimum).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Non-differentiable critical points).** Study $f(x) = \lvert x^2 - 1\rvert$.

The function is defined on $\mathbb{R}$, with $f'(x) = 2x$ when $\lvert x\rvert > 1$ and $f'(x) = -2x$ when $\lvert x\rvert < 1$. The critical points are $x = \pm 1$ (not differentiable) and $x = 0$ ($f'(0) = 0$). Checking the sign of $f'$ shows that $f$ attains local minima equal to $0$ at $x = \pm 1$ and a local maximum equal to $1$ at $x = 0$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Extrema on a closed interval).** Find the global maximum and minimum of $f(x) = x^3 - 3x^2 - 9x + 5$ on $[-2, 4]$ and on $[-2, 0]$.

- On $[-2, 4]$: Both critical points $-1$ and $3$ lie in $(-2, 4)$. Evaluating $f(-2) = 3$, $f(-1) = 10$, $f(3) = -22$, and $f(4) = -15$, we get $\max = 10$ at $x = -1$ and $\min = -22$ at $x = 3$.
- On $[-2, 0]$: Only the critical point $-1$ lies in $(-2, 0)$. Comparing $f(-2) = 3$, $f(-1) = 10$, and $f(0) = 5$ gives $\max = 10$ at $x = -1$ and $\min = 3$ at the endpoint $x = -2$. Endpoints can carry the global extremum!
</div>

<div class="textbook-example" markdown="1">
**Exploratory Experiment.** Examine these six functions around $x = 0$:

| Function $f(x)$ | $f'(0)$ | $f''(0)$ | Sign of $f'$ on $(-\delta, 0)$ | Sign of $f'$ on $(0, \delta)$ | Conclusion at $x = 0$ |
|---|---|---|---|---|---|
| $x^2$ | $0$ | $2$ | $-$ | $+$ | Local minimum |
| $x^4$ | $0$ | $0$ | $-$ | $+$ | Local minimum |
| $-x^4$ | $0$ | $0$ | $+$ | $-$ | Local maximum |
| $x^3$ | $0$ | $0$ | $+$ | $+$ | No extremum |
| $\lvert x\rvert$ | does not exist | does not exist | $-$ | $+$ | Local minimum |
| $x^{2/3}$ | does not exist | does not exist | $-$ | $+$ | Local minimum |

Answer the following three questions from the table:
1. Why do $x^4$, $-x^4$, and $x^3$ all have $f'(0) = 0$ and $f''(0) = 0$ yet exhibit completely different behaviour?
2. Which functions in the table *cannot* be classified using the second derivative test (Theorem 2)?
3. Can a function attain a local minimum at $x = 0$ even if $f$ is not differentiable at $0$, or even discontinuous at $0$?

<details markdown="1">
<summary>Experiment Analysis Hints</summary>

1. Because $f''(0) = 0$ only tells us that the second-order curvature vanishes; the actual local shape around $0$ is governed by higher-order terms ($x^4$ is an even power opening upward, $-x^4$ is an even power opening downward, and $x^3$ is an odd power that changes concavity).
2. Theorem 2 works only for $x^2$ ($f''(0) = 2 > 0$). All five remaining functions have either $f''(0) = 0$ or $f'(0)$ undefined, forcing us to use Theorem 1 (checking the sign change of $f'$).
3. Yes! For instance, $\lvert x\rvert$ is not differentiable at $0$ yet has a local minimum there; similarly, the discontinuous function $f(x) = x^2$ for $x \ne 0$ and $f(0) = -1$ has a local minimum at $0$ (though Theorem 1 requires $f$ to be continuous at $c$).

</details>
</div>

## Short video

{% include reel.html src="monotone-extrema-probe.mp4" caption="Tangents coloured by the sign of the slope: f′ > 0 increasing, f′ < 0 decreasing; critical points, the sign-change test, x³ and |x|, the closed interval [−2, 3] and a thrown ball (silent video, 3 min 4 s)." %}

## 6. Applications

Monotonicity and extrema appear directly in three foundational domains: physiological/physical peaks, economic optimisation, and proving analytic inequalities.

### Group A – Medicine and Natural Sciences

- **Medicine (Peak drug concentration):** Returning to the opening problem with $C(t) = 5t e^{-0.5t}$ ($t \ge 0$), we compute the derivative:
  $$C'(t) = 5e^{-0.5t}(1 - 0.5t).$$
  Since $e^{-0.5t} > 0$ for all $t$, $C'(t) = 0 \iff t = 2$. On $[0, 2)$, $C'(t) > 0$ (concentration rises steadily), and on $(2, \infty)$, $C'(t) < 0$ (concentration decreases steadily toward $0$). Hence the drug reaches a unique peak at exactly $2$ hours with value:
  $$C(2) = 10e^{-1} \approx 3.68\text{ mg/L} < 4\text{ mg/L},$$
  safely below the toxic threshold and guaranteed never to rise again.

### Group B – Economics

- **Maximum profit and the $MR = MC$ rule:** Profit $P(q) = -0.5q^2 + 80q - 500$ (million VND, with $q$ in thousands of units) has $P'(q) = -q + 80$, which changes sign from $+$ to $-$ at $q = 80$. Profit attains its global maximum $P(80) = 2700$ million VND. Fundamentally, $P(q) = R(q) - C(q)$ (Revenue minus Cost), so $P'(q) = 0 \iff R'(q) = C'(q)$, meaning marginal revenue equals marginal cost ($MR = MC$).

### Group C – Demidovich Corner: Proving Inequalities via Derivatives

A classic technique in Demidovich (Ch. 3, Sec. 1, Problems 857–860) is proving $f(x) > g(x)$ on $(a, b)$ by forming the difference $h(x) = f(x) - g(x)$ and showing $h(a) \ge 0$ with $h'(x) > 0$.

<div class="textbook-example" markdown="1">
**Demidovich Example (Problems 857–858).** Prove that $x - \dfrac{x^3}{6} < \sin x < x$ for all $x > 0$.

- Let $h_1(x) = x - \sin x$: $h_1(0) = 0$ and $h_1'(x) = 1 - \cos x \ge 0$ (zero only at isolated points), so $h_1(x) > 0$ for $x > 0$, giving $\sin x < x$.
- Let $h_2(x) = \sin x - x + \dfrac{x^3}{6}$: $h_2(0) = 0$ and $h_2'(x) = \cos x - 1 + \dfrac{x^2}{2}$. Since $h_2'(0) = 0$ and $h_2''(x) = x - \sin x > 0$ (just proved), we get $h_2'(x) > 0$ and thus $h_2(x) > 0$ for all $x > 0$.
</div>

## 7. Exercises and Extensions

The exercises are structured across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory, followed by a Demidovich synthesis set.

**Tier 1 – Computational.**

1. Find the intervals of monotonicity and the extrema of $f(x) = x^4 - 2x^2$.
2. Find the global maximum and minimum of $f(x) = x^2 - 4x + 1$ on $[0, 5]$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $f'(x) = 4x(x-1)(x+1)$. Decreasing on $(-\infty,-1)$ and $(0,1)$, increasing on $(-1,0)$ and $(1,\infty)$. Local minima $-1$ at $\pm 1$; local maximum $0$ at $0$.
2. $f(0) = 1$, $f(2) = -3$, $f(5) = 6$. Maximum $6$, minimum $-3$.

</details>

**Tier 2 – Conceptual.**

3. Find the extrema of $f(x) = x^{2/3}(x - 5)$.
4. Find the extrema of $f(x) = x \ln x$ on $(0, \infty)$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $f'(x) = \dfrac{5(x-2)}{3x^{1/3}}$. Critical points $0$ (not differentiable) and $2$. Local maximum $0$ at $x = 0$; local minimum $f(2) = -3\cdot 2^{2/3} \approx -4.76$.
4. $f'(x) = \ln x + 1 = 0$ at $x = \tfrac{1}{e}$; local minimum $-\tfrac{1}{e}$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Prove $e^x > 1 + x + \dfrac{x^2}{2}$ for all $x > 0$ using monotonicity.
6. Find all $a$ such that $f(x) = x^3 + ax^2 + 3x$ is increasing on all of $\mathbb{R}$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $g(x) = e^x - 1 - x - \tfrac{x^2}{2}$ has $g(0) = 0$ and $g'(x) = e^x - 1 - x > 0$ for $x > 0$ (lesson 02_05).
6. We need $f'(x) = 3x^2 + 2ax + 3 \ge 0$ for all $x$: $\Delta' = a^2 - 9 \le 0$, i.e. $\lvert a\rvert \le 3$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Method selection)* When classifying a critical point $c$, when should you prefer the second derivative test ($f''$) and when are you *forced* to use the first derivative test (sign change of $f'$)?
8. *(Critical evaluation)* Consider the statement: *"If $f$ has a local maximum at $a$ and a local minimum at $b$ on the same domain, then $f(a) > f(b)$ always holds."* Is this true or false? Give a concrete counterexample.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. The second derivative test is quick when $f$ is smooth, $f'(c) = 0$, and $f''$ is easy to compute and nonzero at $c$ (e.g., polynomials, simple exponentials). You must use the first derivative test when $f''(c) = 0$, when $f'(c)$ does not exist (functions with absolute values or fractional powers like $x^{2/3}$), or when $f''$ is too cumbersome to compute.
8. **False.** Local maxima and minima compare values only in small neighbourhoods of each point. For example, $f(x) = x + \dfrac{1}{x}$ ($x \ne 0$) has a local maximum at $x = -1$ equal to $-2$, which is smaller than its local minimum at $x = 1$ equal to $2$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* If an infinitely differentiable function satisfies $f'(c) = f''(c) = \dots = f^{(n-1)}(c) = 0$ and $f^{(n)}(c) \ne 0$, predict the rule for extrema based on the parity of $n$ and the sign of $f^{(n)}(c)$ (test your prediction on $x^3, x^4, -x^4, x^5$).
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. By Taylor's expansion $f(c+h) - f(c) \approx \dfrac{f^{(n)}(c)}{n!} h^n$:
   - If $n$ is **odd**, $h^n$ changes sign around $0$, so $c$ is **not an extremum**.
   - If $n$ is **even**, $h^n \ge 0$: if $f^{(n)}(c) > 0$, then $c$ is a **local minimum**; if $f^{(n)}(c) < 0$, then $c$ is a **local maximum**.
{: start="9"}

</details>

**Synthesis Level (Demidovich style).**

10. Find the intervals of monotonicity and local extrema of $f(x) = \dfrac{x}{x^2 + 1}$.
11. Find the global maximum and minimum of $f(x) = x - 2\sin x$ on $[0, \pi]$.
12. Find the local extrema of $f(x) = x^2 e^{-x}$.
13. Find all values of $m$ for which $f(x) = \dfrac{x^2 + mx + 1}{x + 1}$ has both a local maximum and a local minimum.
14. Prove the inequality $x - \dfrac{x^3}{6} < \sin x < x$ for all $x > 0$.
15. Compare $e^\pi$ and $\pi^e$ by studying the monotonicity of $f(x) = \dfrac{\ln x}{x}$ on $(0, +\infty)$.
{: start="10"}

<details markdown="1">
<summary>Answers & Hints (Demidovich)</summary>

10. $f'(x) = \dfrac{1 - x^2}{(x^2 + 1)^2}$: decreasing on $(-\infty, -1)$ and $(1, +\infty)$, increasing on $(-1, 1)$. Local min $-\tfrac{1}{2}$ at $x = -1$; local max $\tfrac{1}{2}$ at $x = 1$.
11. $f'(x) = 1 - 2\cos x = 0 \implies x = \tfrac{\pi}{3}$. Compare $f(0) = 0$, $f(\tfrac{\pi}{3}) = \tfrac{\pi}{3} - \sqrt{3}$, $f(\pi) = \pi$: $\min = \tfrac{\pi}{3} - \sqrt{3}$, $\max = \pi$.
12. $f'(x) = x(2 - x)e^{-x}$: local min $0$ at $x = 0$, local max $4e^{-2}$ at $x = 2$.
13. $f'(x) = \dfrac{x^2 + 2x + m - 1}{(x + 1)^2}$ ($x \ne -1$). The numerator needs two distinct roots $\ne -1$, i.e. $\Delta' = 2 - m > 0 \iff m < 2$ (which automatically gives numerator value $m - 2 \ne 0$ at $x = -1$).
14. Set $g_1(x) = x - \sin x$ ($g_1' = 1 - \cos x \ge 0$) to get $\sin x < x$. Set $g_2(x) = \sin x - x + \tfrac{x^3}{6}$; then $g_2''(x) = x - \sin x > 0$, so $g_2'(x) > g_2'(0) = 0$, hence $g_2(x) > 0$.
15. $f'(x) = \dfrac{1 - \ln x}{x^2}$ changes sign from positive to negative at $x = e$, so $f(x)$ has a unique global maximum at $e$. Since $\pi \ne e$, $\tfrac{\ln\pi}{\pi} < \tfrac{\ln e}{e} \implies \pi^e < e^\pi$.
{: start="10"}

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Sign of $f'$ and monotonicity:** $f' > 0$ on an interval $\implies f$ is increasing; $f' < 0 \implies f$ is decreasing.
- **Critical points:** Interior points $c$ where $f'(c) = 0$ or $f'(c)$ does not exist; interior local extrema can occur only here.
- **Classifying extrema:** The first derivative test checks the sign change of $f'$ ($+\to-$ is a maximum, $-\to+$ is a minimum); the second derivative test checks $f''(c) < 0$ (maximum) or $> 0$ (minimum), while $f''(c) = 0$ is inconclusive.
- **Extrema on $[a, b]$:** Compare the values of $f$ at all critical points in $(a, b)$ and at both endpoints $a, b$.
</div>
