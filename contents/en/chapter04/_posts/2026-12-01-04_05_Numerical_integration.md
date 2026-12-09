---
layout: post
title: "Numerical integration"
chapter: '04'
order: 5
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The midpoint, trapezoidal and Simpson rules; error bounds in terms of the step size, and how to choose the number of subintervals for a given accuracy."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain *why* quadrature rules are needed and the idea of approximating functions by polynomials;
- apply and compare the midpoint, trapezoidal, and Simpson rules;
- use error-bound theorems and convergence orders $O(n^{-2})$, $O(n^{-4})$ to estimate accuracy and choose the number of subintervals $n$;
- compute integrals from discrete data (distance from a velocity table, ROC-AUC, and the Gini coefficient).

</div>

## 1. Opening Problem: Why Do We Need Numerical Integration?

Let us begin with a practical scenario. A car moves along a straight road, and a sensor records its velocity every second for the first $5$ seconds:

| Time $t$ (s) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| Velocity $v(t)$ (m/s) | $0$ | $8$ | $14$ | $18$ | $20$ | $19$ |

**Question:** We know the velocity only at $6$ discrete instants, with no analytical formula for $v(t)$ at intermediate times. How can we find the distance travelled by the car in those $5$ seconds?

The most natural strategy is:
1. Divide the time interval $[0, 5]$ into smaller subintervals.
2. Approximate the velocity on each subinterval by a simple shape (a constant or a straight line).
3. Add up the small distances.

Mathematically, the distance is the definite integral $s = \int_0^5 v(t)\,dt$. And a broader question arises: **what if an integral cannot be computed exactly?**

In scientific and engineering practice, this happens very often for three reasons:
- **Only discrete data are available:** sensor measurements, experimental tables, or machine learning outputs (such as an ROC curve).
- **No elementary antiderivative exists:** for instance, $\int_0^1 e^{-x^2}\,dx$ (appearing in the normal distribution of probability and statistics) cannot be written in terms of elementary functions (lesson 04_04).
- **Antiderivatives are too cumbersome:** finding an analytical formula is far more costly or harder to evaluate than computing a numerical approximation.

That is why **quadrature rules (numerical integration)** exist.

## 2. Geometric Intuition: Approximating the Area Under a Curve

![Trapezoidal and Simpson's rules]({{ site.baseurl }}/img/chapter04/04_05_trapezoid_simpson.svg)
*Numerical integration via piecewise linear chords (trapezoid) versus quadratic parabolas (Simpson).*

Rather than memorizing three isolated formulas, let us ask a unifying question: **How do we compute the area under $y = f(x)$ on $[a, b]$ when no antiderivative is known?**

Divide $[a, b]$ into $n$ equal subintervals of length $h = \dfrac{b-a}{n}$, with partition points $x_i = a + ih$ and values $y_i = f(x_i)$ ($i = 0, 1, \dots, n$). We step through four progressively better ideas:

1. **Rectangles ($L_n, R_n$):** Approximate $f(x)$ on each piece by its left value $f(x_{i-1})$ or right value $f(x_i)$. Simple, but systematically biased high or low whenever the function is monotone.
2. **Midpoint ($M_n$):** Instead of an endpoint, take the height at the midpoint $m_i = \dfrac{x_{i-1}+x_i}{2}$. Excess area on one half of the subinterval partially cancels the deficit on the other half.
3. **Trapezoidal ($T_n$):** Connect the two endpoints $(x_{i-1}, y_{i-1})$ and $(x_i, y_i)$ with a **straight line segment** instead of a horizontal line. Clearly $T_n = \dfrac{L_n + R_n}{2}$.
4. **Parabolas – Simpson's rule ($S_n$):** Straight segments are still too stiff for curved graphs. On each pair of subintervals $[x_{2k}, x_{2k+2}]$ ($n$ even), we pass a **parabola** (quadratic polynomial) through $3$ consecutive points to match the curvature of the graph.

<div class="textbook-definition" markdown="1">
**Definition 1 (Quadrature rules).** With $h = \dfrac{b-a}{n}$, $x_i = a + ih$, and $y_i = f(x_i)$:

- **Midpoint:** $M_n = h\sum_{i=1}^n f\!\left(\dfrac{x_{i-1}+x_i}{2}\right)$.
- **Trapezoidal:** $T_n = h\left(\dfrac{y_0}{2} + y_1 + y_2 + \dots + y_{n-1} + \dfrac{y_n}{2}\right) = \dfrac{L_n + R_n}{2}$.
- **Simpson ($n$ even):** $S_n = \dfrac{h}{3}\bigl(y_0 + 4y_1 + 2y_2 + 4y_3 + \dots + 2y_{n-2} + 4y_{n-1} + y_n\bigr)$.
</div>

## 3. Mathematical Essence: Polynomial Interpolation and Why Simpson Is Special

Why do rectangles, trapezoids, and parabolas form the foundation of numerical integration?

A sufficiently smooth function can be approximated locally by a polynomial (such as an interpolating polynomial or a Taylor polynomial):

$$f(x) \approx P_k(x).$$

And the integral of any polynomial can always be computed **exactly** with elementary formulas. Hence:

$$\int_a^b f(x)\,dx \approx \int_a^b P_k(x)\,dx.$$

This is the core idea behind all classical quadrature rules: **replace the complex function $f(x)$ with a simple polynomial $P_k(x)$ and integrate $P_k(x)$ exactly**.

| Method | Approximation idea on each piece | Interpolating polynomial degree |
|---|---|---|
| Midpoint ($M_n$) | Representative value at midpoint (constant; tangent at midpoint gives the same area) | Degree $0$ (exact up to degree $1$ by symmetry) |
| Trapezoidal ($T_n$) | Straight line connecting the two endpoints | Degree $1$ |
| Simpson ($S_n$) | Parabola through $3$ points over $2$ consecutive subintervals | Degree $2$ (exact up to degree $3$ by symmetry) |

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Simpson is exact for cubics).** For every polynomial $p(x)$ of degree at most $3$,

$$\int_{-h}^{h} p(x)\,dx = \frac{h}{3}\bigl(p(-h) + 4p(0) + p(h)\bigr).$$
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Both sides are linear in $p$, so it suffices to check the basis $p(x) = 1, x, x^2, x^3$:
- For $p(x) = 1$: left-hand side is $2h$, right-hand side is $\frac{h}{3}(1 + 4 + 1) = 2h$.
- For $p(x) = x^2$: left-hand side is $\frac{2h^3}{3}$, right-hand side is $\frac{h}{3}(h^2 + 0 + h^2) = \frac{2h^3}{3}$.
- For $p(x) = x$ and $p(x) = x^3$ (odd functions on $[-h, h]$): left-hand side is $0$, and since $p(-h) = -p(h)$ and $p(0) = 0$, the right-hand side is also $0$.
</div>

**A subtle point to remember:** Simpson's rule is constructed by interpolating a *quadratic* polynomial, yet it automatically gives the exact integral for *cubic* polynomials as well. This is not because a parabola matches a cubic curve, but **because of the symmetry** of the weights $(1, 4, 1)$ around the center of $[-h, h]$, which causes the cubic error term to cancel completely.

## 4. Error Analysis and Order of Convergence

To assess how reliable an approximation is, we ask: *What does the error depend on?*

Two factors govern the error:
1. **Curvature (oscillation) of the function:** the more curved or oscillatory the function is (larger $|f''|$ or $|f^{(4)}|$), the harder it is for lines or parabolas to track it closely.
2. **Subinterval width $h = \dfrac{b-a}{n}$:** the finer the partition (larger $n$, smaller $h$), the smaller the error.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Error bounds).** Suppose $\lvert f''(x)\rvert \le M_2$ and $\lvert f^{(4)}(x)\rvert \le M_4$ on $[a, b]$, and set $h = \dfrac{b-a}{n}$. Then the errors $E = I - \text{approximation}$ satisfy:

$$\lvert E_M\rvert \le \frac{M_2 (b-a)^3}{24 n^2} = \frac{M_2(b-a)h^2}{24}, \qquad \lvert E_T\rvert \le \frac{M_2 (b-a)^3}{12 n^2} = \frac{M_2(b-a)h^2}{12},$$

and for even $n$:

$$\lvert E_S\rvert \le \frac{M_4 (b-a)^5}{180 n^4} = \frac{M_4(b-a)h^4}{180}.$$
</div>

The proof of this theorem uses Taylor expansions (covered in Chapter 8). From these bounds we obtain the **order of convergence**:

$$E_{\text{trapezoid}} = O(n^{-2}), \qquad E_{\text{midpoint}} = O(n^{-2}), \qquad E_{\text{Simpson}} = O(n^{-4}).$$

Practical consequence when **doubling the number of subintervals $n$**:
- The error bound for the **Midpoint** and **Trapezoidal** rules drops by a factor of $2^2 = 4$.
- The error bound for **Simpson's** rule drops by a factor of $2^4 = 16$.

*Important note:* This describes the reduction in the **upper bound on the error** when $f$ is sufficiently smooth; the actual error at specific values of $n$ can fluctuate and need not shrink by an exact factor of $4$ or $16$ in every case. Moreover, for the same $n$, the Midpoint error is typically about half the Trapezoidal error (and of opposite sign when the function is purely convex or concave).

## 5. Numerical Experiment and Discovery

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider the integral with no elementary antiderivative $I = \int_0^1 e^{-x^2}\,dx \approx 0.74682413$. We approximate it for $n = 4, 8, 16$ using all three rules:

| $n$ | Midpoint $M_n$ (error) | Trapezoidal $T_n$ (error) | Simpson $S_n$ (error) |
|---|---|---|---|
| $4$ | $0.748747$ ($+1.92\cdot 10^{-3}$) | $0.742984$ ($-3.84\cdot 10^{-3}$) | $0.746855$ ($+3.12\cdot 10^{-5}$) |
| $8$ | $0.747304$ ($+4.79\cdot 10^{-4}$) | $0.745866$ ($-9.59\cdot 10^{-4}$) | $0.746826$ ($+1.99\cdot 10^{-6}$) |
| $16$ | $0.746944$ ($+1.20\cdot 10^{-4}$) | $0.746585$ ($-2.40\cdot 10^{-4}$) | $0.746824$ ($+1.25\cdot 10^{-7}$) |

*(Errors are reported as $\text{approximation} - I$.)*

Answer these $4$ discovery questions from the table:
1. For a fixed $n$, which method is most accurate?
2. As $n$ increases from $4 \to 8 \to 16$, by roughly what factor does the error of each method drop?
3. Why does Simpson's rule converge so much faster than the Trapezoidal rule?
4. Is Simpson's rule always better than the Trapezoidal rule?

<details markdown="1">
<summary>Hints for analyzing the experiment</summary>

1. Simpson's rule is markedly more accurate (already at $10^{-5}$ for $n=4$, whereas Trapezoidal is around $10^{-3}$). Midpoint is twice as accurate as Trapezoidal and has the opposite sign.
2. When doubling $n$, the errors of $M_n$ and $T_n$ drop by roughly a factor of $4$; the error of $S_n$ drops by roughly a factor of $16$ ($3.12\cdot 10^{-5} \to 1.99\cdot 10^{-6} \to 1.25\cdot 10^{-7}$).
3. Because of its $O(n^{-4})$ convergence order instead of $O(n^{-2})$, stemming from Simpson's cancellation of both degree-$2$ and degree-$3$ error terms.
4. **Not always.** If the function lacks a continuous fourth derivative (for example, has corners or jumps), or if discrete data have uneven spacing or heavy measurement noise, the fourth-order error bound no longer holds; in those cases the Trapezoidal rule is more stable and natural.

</details>
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Choosing $n$ for a target accuracy).** How many subintervals are at least needed to compute $\ln 2 = \int_1^2 \dfrac{dx}{x}$ with error below $10^{-4}$?

On $[1, 2]$, we have $f''(x) = \dfrac{2}{x^3} \le 2$ ($M_2 = 2$) and $f^{(4)}(x) = \dfrac{24}{x^5} \le 24$ ($M_4 = 24$):
- **Trapezoidal:** $\lvert E_T\rvert \le \dfrac{2 \cdot 1^3}{12 n^2} = \dfrac{1}{6n^2} < 10^{-4} \iff n^2 > 1666.7 \implies n \ge 41$.
- **Simpson:** $\lvert E_S\rvert \le \dfrac{24 \cdot 1^5}{180 n^4} = \dfrac{2}{15n^4} < 10^{-4} \iff n^4 > 1333.3 \implies n \ge 7$; since $n$ must be even, choose $n = 8$.
</div>

{% include interactive-frame.html path="interactives/chapter04/numerical-integration-en.html" title="Comparing the numerical rules" description="Left, midpoint, trapezoid and Simpson, with the error against n on log–log axes." height="680px" %}

{% include interactive-frame.html path="interactives/chapter04/discrete-integration-en.html" title="Illustration 3: Integration from Discrete Data (Car Velocity & ROC-AUC)" description="Edit the data table directly or drag points on the graph to compute distance and ROC-AUC." height="560px" %}

## 6. Applications

Real-world problems fall into two clear groups depending on whether we are given *discrete data* or an *analytical formula*.

### Group A – Integration from Discrete Data

When only a table of measurements is available—especially when the points have **uneven spacing**—the trapezoidal rule applied on each subinterval $[x_{i-1}, x_i]$ is the most natural and general choice:

$$\int_{x_0}^{x_n} f(x)\,dx \approx \sum_{i=1}^n (x_i - x_{i-1})\frac{y_{i-1} + y_i}{2}.$$

- **Physics (Distance from a velocity table):** Returning to the car problem in Section 1 with $h = 1\text{ s}$:
  $$s \approx T_5 = 1\cdot\left(\frac{0+19}{2} + 8 + 14 + 18 + 20\right) = 69.5\text{ m}.$$
  (For the velocity table in lesson 04_01, the trapezoidal rule likewise gives $T_5 = \dfrac{L_5+R_5}{2} = 520\text{ m}$.)

- **Machine learning (AUC of an ROC curve):** An ROC curve plots $(\text{FPR}, \text{TPR})$ pairs for a binary classifier. To compute the area under the curve ($\text{AUC}$), the $\text{FPR}$ values **must be sorted in increasing order** with endpoints $(0,0)$ and $(1,1)$ clearly included. Given the points $(0,0)$, $(0.1,0.5)$, $(0.3,0.75)$, $(0.6,0.9)$, $(1,1)$ (uneven steps):
  $$\text{AUC} = 0.1\cdot\frac{0+0.5}{2} + 0.2\cdot\frac{0.5+0.75}{2} + 0.3\cdot\frac{0.75+0.9}{2} + 0.4\cdot\frac{0.9+1}{2} = 0.7775.$$
  A random classifier has $\text{AUC} = 0.5$ and a perfect classifier has $\text{AUC} = 1$. This is also how `sklearn.metrics.auc` computes it.

- **Economics (The Gini coefficient):** The Lorenz curve $L(x)$ gives the share of total income held by the poorest fraction $x$ of the population. The Gini inequality coefficient is defined as:
  $$G = 1 - 2\int_0^1 L(x)\,dx.$$
  With data $L(0)=0$, $L(0.2)=0.05$, $L(0.4)=0.15$, $L(0.6)=0.30$, $L(0.8)=0.52$, $L(1)=1$ ($h=0.2$):
  $$\int_0^1 L(x)\,dx \approx 0.2\left(\frac{0+1}{2} + 0.05 + 0.15 + 0.30 + 0.52\right) = 0.304 \implies G \approx 1 - 2(0.304) = 0.392.$$

### Group B – Integrals Without Convenient Antiderivatives

When an analytical formula for a smooth function $f(x)$ is known but no elementary antiderivative exists, we can choose $n$ freely and prefer higher-order rules such as Simpson's:
- **Probability (Normal distribution):** Computing cumulative probabilities $\Phi(z) = \dfrac{1}{\sqrt{2\pi}}\int_{-\infty}^z e^{-t^2/2}\,dt$ by reducing to a finite interval and applying Simpson's rule.
- **Science & Engineering:** Computing arc lengths, energies, or fluxes across curved surfaces when the integrand involves square roots or special functions with no elementary antiderivative.

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory.

**Tier 1 – Computational.**

1. Compute $T_4$ and $S_4$ for $\int_0^2 x^3\,dx$. Compare with the exact value $4$.
2. Compute $T_4$ and $S_4$ for $\int_0^\pi \sin x\,dx$. Compare with the exact value $2$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $h=0.5$, $y=0,\ 0.125,\ 1,\ 3.375,\ 8$. $T_4 = 0.5(0+0.125+1+3.375+4) = 4.25$. $S_4 = \tfrac{0.5}{3}(0+0.5+2+13.5+8) = 4$: exact by Theorem 1.
2. $T_4 \approx 1.8961$, $S_4 \approx 2.0046$.

</details>

**Tier 2 – Conceptual.**

3. What is the minimum $n$ needed for the trapezoidal rule to compute $\int_0^1 e^{-x^2}\,dx$ with error below $10^{-6}$? (Use $\lvert f''\rvert = \lvert(4x^2-2)e^{-x^2}\rvert \le 2$ on $[0,1]$.)
4. *(Convergence thinking)* Suppose the trapezoidal error shrinks as $O(n^{-2})$. To reduce its error bound to $1/100$ of its current value, by what factor must we increase $n$? For Simpson's rule ($O(n^{-4})$), by what factor must we increase $n$?
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $\dfrac{2h^2}{12} = \dfrac{1}{6n^2} < 10^{-6} \iff n^2 > \dfrac{10^6}{6} \implies n \ge 409$.
4. Trapezoidal: $k^2 = 100 \implies$ increase $n$ by a factor of **$10$**. Simpson: $k^4 = 100 \implies k = \sqrt{10} \approx 3.16$, so we only need to increase $n$ by roughly **$3.2$ times** (choosing an even $n$).
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Prove that $T_n = \dfrac{L_n+R_n}{2}$.
6. *(Geometric thinking)* Prove that if $f$ is convex on $[a,b]$, then:
   $$M_n \le \int_a^b f(x)\,dx \le T_n.$$
   *(That is, the midpoint rule underestimates while the trapezoidal rule overestimates.)*
7. Prove that $S_{2n} = \dfrac{T_n + 2M_n}{3}$ and check it numerically for $\int_0^1 e^{-x^2}\,dx$, $n = 4$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $L_n = h(y_0 + \dots + y_{n-1})$, $R_n = h(y_1 + \dots + y_n)$. Averaging them yields $h\bigl(\tfrac{y_0}{2} + y_1 + \dots + y_{n-1} + \tfrac{y_n}{2}\bigr) = T_n$.
6. A convex function lies below the secant chord joining its endpoints on each subinterval $\implies \int_{x_{i-1}}^{x_i} f \le \text{trapezoid area}$. Conversely, a convex function lies above its tangent line at the midpoint $m_i$; and the area of the trapezoid formed by that tangent line on $[x_{i-1}, x_i]$ is exactly $h f(m_i)$ $\implies M_n \le \int_a^b f$.
7. On $[x_{i-1}, x_i]$ with midpoint $m_i$, $S_{2n}$ uses step $h/2$: $\tfrac{h}{6}\bigl(y_{i-1} + 4f(m_i) + y_i\bigr) = \tfrac{1}{3}\cdot\tfrac{h}{2}(y_{i-1}+y_i) + \tfrac{2}{3}\cdot h f(m_i)$. Summing over $i$ gives the identity. Numerically: $\tfrac{0.742984 + 2\cdot 0.748747}{3} \approx 0.746826 = S_8$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

8. *(Method selection)* A problem requires an error below $10^{-6}$. When should you use Simpson's rule, and when should you use the Trapezoidal rule?
9. *(Critical thinking)* Does Simpson's rule always outperform the Trapezoidal rule for every function and every number of subintervals $n$? Give an example or reason to the contrary.
{: start="8"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

8. Use **Simpson's rule** when the function has a smooth analytical formula ($f^{(4)}$ continuous and not too large) and high accuracy is needed with few function evaluations. Use the **Trapezoidal rule** when you only have unevenly spaced discrete data, noisy measurements, a non-smooth function (e.g., $\lvert x - c\rvert$ or $\sqrt{x}$ at $0$), or when integrating a periodic function over a full period (where the trapezoidal rule achieves remarkably high accuracy).
9. No. For a non-smooth function like $f(x) = \lvert x - 0.5\rvert$ on $[0, 1]$ with $n = 2$, $T_2$ or $S_2$ can suffer irregular errors depending on how the sharp corner aligns with the grid; or for $f(x) = \sin^2(\pi x)$ with $n = 2$, Trapezoidal gives $0$ while Simpson gives $2/3$ (whereas the exact value is $1/2$)—both are poor when $n$ is too small relative to the oscillation frequency.
{: start="8"}

</details>

**Tier 5 – Exploratory.**

10. *(Further reading)* Explore **Gauss–Legendre quadrature** (which uses just $2$ points $x = \pm 1/\sqrt{3}$ on $[-1, 1]$ yet integrates every polynomial of degree $\le 3$ exactly!). Why does choosing *free sample-node locations* achieve higher accuracy with fewer points than equally spaced nodes? Also look into **Romberg integration** (eliminating error terms recursively from $T_n, T_{2n}, T_{4n}, \dots$) and **adaptive quadrature**.
{: start="10"}

## Demidovich Problem Set (Chapter 4)

Ten Riemann sum and definite integral problems from Demidovich (Ch. 5, Sec. 1–6):

1. Evaluate $\lim_{n\to\infty}\dfrac{1^2 + 2^2 + \dots + n^2}{n^3}$ using a Riemann sum.
2. Evaluate $\lim_{n\to\infty}\dfrac{1}{n}\sum_{k=1}^n \sin\dfrac{k\pi}{n}$.
3. Differentiate $F(x) = \int_0^{x^2} e^{-t^2}\,dt$.
4. Evaluate $\lim_{x\to 0}\dfrac{\int_0^x \sin(t^2)\,dt}{x^3}$.
5. Evaluate $\int_0^{\pi/2}\dfrac{\sin x}{\sin x + \cos x}\,dx$.
6. Evaluate $\int_{-a}^a x^3 \cos^2 x\,dx$.
7. Evaluate $\int_0^1 \lvert 2x - 1\rvert\,dx$.
8. Find the average value of $f(x) = \sin^2 x$ on $[0, \pi]$.
9. Use the mean value theorem to bound $\int_0^1 \dfrac{dx}{1 + x^4}$.
10. Evaluate $\int_1^e \dfrac{\ln x}{x}\,dx$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 4)</summary>

1. $\int_0^1 x^2\,dx = \dfrac{1}{3}$.
2. $\int_0^1 \sin(\pi x)\,dx = \dfrac{2}{\pi}$.
3. $2x e^{-x^4}$.
4. Using L'Hôpital's rule: $\lim_{x\to 0}\dfrac{\sin(x^2)}{3x^2} = \dfrac{1}{3}$.
5. Substitute $x = \tfrac{\pi}{2} - t \implies I = \tfrac{1}{2}\int_0^{\pi/2} 1\,dx = \dfrac{\pi}{4}$.
6. Odd integrand on a symmetric interval $\implies 0$.
7. $\int_0^{1/2}(1-2x)\,dx + \int_{1/2}^1(2x-1)\,dx = \dfrac{1}{2}$.
8. $\dfrac{1}{\pi}\int_0^\pi \sin^2 x\,dx = \dfrac{1}{2}$.
9. Since $\tfrac{1}{2} \le \tfrac{1}{1+x^4} \le 1$ on $[0, 1]$, the integral lies in $\left[\tfrac{1}{2}, 1\right]$.
10. $\left[\tfrac{1}{2}(\ln x)^2\right]_1^e = \dfrac{1}{2}$.

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Essence of quadrature:** Replace a complex function $f(x)$ with a simple polynomial $P_k(x)$ on each subinterval and integrate $P_k(x)$ exactly.
- **Three main rules:** Midpoint ($M_n$), Trapezoidal ($T_n = \frac{L_n+R_n}{2}$), and Simpson ($S_n$, weights $1, 4, 2, 4, \dots, 4, 1$ times $h/3$; exact for polynomials of degree $\le 3$ by symmetry).
- **Errors & convergence:** $T_n$ and $M_n$ converge at order $O(n^{-2})$ (doubling $n \implies$ error bound drops by $4$); $S_n$ converges at order $O(n^{-4})$ (doubling $n \implies$ error bound drops by $16$).
- **Practical choice:** For smooth functions with an explicit formula, prefer Simpson's rule; for discrete data with uneven steps (velocity tables, ROC-AUC, Lorenz–Gini), apply the trapezoidal rule on each segment.
</div>
