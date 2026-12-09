---
layout: post
title: "Definition of the derivative"
chapter: '02'
order: 1
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "The derivative as the limit of a difference quotient: slope of the tangent and instantaneous rate of change; derivatives from the definition; differentiable implies continuous."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain *why* instantaneous velocity, the slope of a tangent line, and marginal cost all reduce to the same limit;
- compute the derivatives of $x^2$, $\dfrac{1}{x}$, and $\sqrt{x}$ directly from the definition and write the equation of a tangent line;
- distinguish between left and right derivatives and explain why differentiability implies continuity while the converse fails;
- use forward and central differences to approximate derivatives from numerical data.

</div>

## 1. Opening Problem: What Is Instantaneous Velocity?

Let us begin with a familiar scenario. A car starts from rest and moves along a straight road with position $s(t) = 1.5t^2$ (meters) after $t$ seconds. At the exact instant $t = 2\text{ s}$, what does the speedometer on the dashboard read?

We can easily compute the **average velocity** over a time interval $[2, 2+h]$:

$$\bar{v}(h) = \frac{s(2+h) - s(2)}{h}.$$

However, setting $h = 0$ produces $\dfrac{0}{0}$ — which is meaningless! How, then, can we measure the velocity at **a single instant** $t = 2$ when the elapsed time is $0$?

This is not merely a physics problem. The exact same question arises across disciplines:
- **Geometry:** How do we define the slope of a curve $y = f(x)$ at a single point $(a, f(a))$, when one point alone is not enough to determine a line?
- **Economics:** When a factory is producing $q$ units, at what rate does total cost increase when producing an *infinitesimally small* additional unit?

The answer to all three questions leads to one central concept of calculus: **the derivative**.

## 2. Geometric Intuition: From Secant to Tangent

![Secant lines converging to the tangent line]({{ site.baseurl }}/img/chapter02/02_01_secant_to_tangent.svg)
*As $h \to 0$, secant lines through $P(1,1)$ and $Q$ on $y = x^2$ converge to the tangent with slope $f'(1) = 2$.*

To find the slope of the graph $y = f(x)$ at the point $P(a, f(a))$, we cannot use a single point alone, so we borrow a nearby point $Q(a+h, f(a+h))$ with $h \ne 0$.

1. The line passing through $P$ and $Q$ is a **secant line**. Its slope is the **difference quotient**:
   $$m_{\text{sec}} = \frac{f(a+h) - f(a)}{h}.$$
2. Now let $Q$ slide along the curve toward $P$, which corresponds to letting $h \to 0$.
3. If the secant line rotates and settles into a unique limiting position, that limiting line is the **tangent line** to the graph at $P$.

{% include interactive-frame.html path="interactives/chapter02/derivative-tangent-en.html" title="Secant, tangent and the graph of f′" description="Drag h to 0 to turn the secant into the tangent; the lower graph is f′." height="800px" %}

{% include reel.html src="secant-to-tangent.mp4" caption="The secant turns into the tangent as h → 0, alongside the speedometer of a car with s = 1.5t²; computing the limit by algebra ((6h + 1.5h²)/h = 6 + 1.5h → 6), a braking car s = 12t − 1.5t² whose tangent goes flat when it stops, the corner s = 6 + 6|t − 2| with no derivative, and a table of numbers with the symmetric-difference trick (silent video, about 3 minutes 11 seconds)." %}

## 3. Discovering Patterns Through Data

<div class="textbook-example" markdown="1">
**Experiment 1.** Return to the car with $s(t) = 1.5t^2$ at $t = 2$ (where $s(2) = 6\text{ m}$). Let us compute the average velocity $\bar{v}(h) = \dfrac{s(2+h) - s(2)}{h}$ as we shrink $h$ toward $0$ from both sides:

| $h$ (s) | $-0.5$ | $-0.1$ | $-0.01$ | $0.01$ | $0.1$ | $0.5$ |
|---|---|---|---|---|---|---|
| $s(2+h)$ (m) | $3.375$ | $5.415$ | $5.94015$ | $6.06015$ | $6.615$ | $9.375$ |
| $\bar{v}(h)$ (m/s) | $5.25$ | $5.85$ | $5.985$ | $6.015$ | $6.15$ | $6.75$ |

Answer the following $3$ exploratory questions:
1. As $h$ approaches $0$ from the left and from the right, what single number does $\bar{v}(h)$ converge to?
2. If we compute $\dfrac{1.5(2+h)^2 - 6}{h}$ algebraically, why can we eliminate the $\dfrac{0}{0}$ indeterminate form?
3. If we take the symmetric average $\dfrac{s(2+h) - s(2-h)}{2h}$ with $h = 0.5$, what value do we get, and why is it so accurate?

<details markdown="1">
<summary>Experiment analysis</summary>

1. Both sides converge to **$6\text{ m/s}$** ($5.985 \to 6 \leftarrow 6.015$).
2. Because $1.5(2+h)^2 - 6 = 6h + 1.5h^2$; dividing by $h \ne 0$ cancels the factor $h$, leaving $6 + 1.5h \xrightarrow{h\to 0} 6$.
3. $\dfrac{9.375 - 3.375}{1} = 6\text{ m/s}$ — exact even at $h = 0.5$! For quadratic functions, the first-order errors from the left and right cancel out completely by symmetry.

</details>
</div>

## 4. Formal Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Derivative).** Let $f$ be defined on an open interval containing $a$. If the limit

$$f'(a) = \lim_{h\to 0}\frac{f(a+h) - f(a)}{h}$$

exists (and is finite), we say that $f$ is *differentiable* at $a$ and call $f'(a)$ the *derivative* of $f$ at $a$. The ratio $\dfrac{f(a+h) - f(a)}{h}$ is called the *difference quotient*. Taking only $h \to 0^+$ (or $h \to 0^-$) gives the *right-hand derivative* $f'_+(a)$ (or *left-hand derivative* $f'_-(a)$).
</div>

Setting $x = a + h$ yields the equivalent form $f'(a) = \lim_{x\to a}\dfrac{f(x) - f(a)}{x - a}$. Other standard notations are $\dfrac{df}{dx}(a)$ and $\dfrac{dy}{dx}\Big\vert_{x=a}$.

- **Equation of the tangent line** to $y = f(x)$ at $(a, f(a))$:
  $$y = f(a) + f'(a)(x - a).$$
- **Existence criterion:** $f$ is differentiable at $a$ if and only if both $f'_+(a)$ and $f'_-(a)$ exist (finite) and $f'_+(a) = f'_-(a)$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Differentiability implies continuity).** If $f$ is differentiable at $a$, then $f$ is continuous at $a$.
</div>

## 5. Proofs and Mathematical Essence

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** For $h \ne 0$, write:

$$f(a+h) - f(a) = \frac{f(a+h) - f(a)}{h}\cdot h.$$

As $h \to 0$, the first factor tends to $f'(a)$ (which is finite) and the second factor tends to $0$. By the product rule for limits, $f(a+h) - f(a) \to f'(a)\cdot 0 = 0$, i.e., $\lim_{h\to 0}f(a+h) = f(a)$.
</div>

**Why is differentiability stronger than continuity?** Continuity only requires that the graph has no breaks ($\Delta y \to 0$ as $h \to 0$). Differentiability demands more: $\Delta y$ must approach $0$ *at least as fast as the first power of $h$*, so that the ratio $\Delta y / h$ stabilizes to a constant. Geometrically, a differentiable graph is not only unbroken but also **smooth** — when zoomed in arbitrarily close around $a$, the curve straightens out into a single line.

The converse is **false**: a continuous function can fail to be differentiable at a "corner," a vertical inflection/cusp (vertical tangent), or a point of rapid oscillation.

<div class="textbook-example" markdown="1">
**Example 1 (Differentiating from the definition).** Compute the derivative of $f(x) = x^2$ at an arbitrary point $x$.

$$\frac{(x+h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h \xrightarrow{h\to 0} 2x.$$

Thus $(x^2)' = 2x$. The tangent line at $(3, 9)$ has slope $6$: $y = 9 + 6(x - 3) = 6x - 9$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Techniques for canceling $h$).**

- For $f(x) = \dfrac{1}{x}$ ($x \ne 0$): combine fractions over a common denominator,
  $$\frac{\frac{1}{x+h} - \frac{1}{x}}{h} = \frac{-h}{h\,x(x+h)} = \frac{-1}{x(x+h)} \xrightarrow{h\to 0} -\frac{1}{x^2}.$$
- For $f(x) = \sqrt{x}$ ($x > 0$): multiply by the conjugate,
  $$\frac{\sqrt{x+h} - \sqrt{x}}{h} = \frac{1}{\sqrt{x+h} + \sqrt{x}} \xrightarrow{h\to 0} \frac{1}{2\sqrt{x}}.$$

All three results for $x^2$, $x^{-1}$, and $x^{1/2}$ match the power rule $(x^n)' = nx^{n-1}$, which we will prove in the next lesson.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Continuous but not differentiable).** Consider $f(x) = \lvert x\rvert$ at $x = 0$. The function is continuous at $0$, yet the difference quotient $\dfrac{\lvert h\rvert}{h}$ equals $1$ for $h > 0$ and $-1$ for $h < 0$. Hence $f'_+(0) = 1 \ne f'_-(0) = -1$. The graph has a sharp corner at the origin and no unique tangent line.
</div>

## 6. Applications

Depending on whether we have an *explicit formula* or only *discrete numerical data*, the derivative is used in two complementary ways.

### Group A – Marginal Rates of Change in Economics and Science

- **Economics (Marginal cost):** The cost of producing $q$ units is $C(q) = 0.01q^2 + 5q + 100$ (thousand VND). The marginal cost is $C'(q) = 0.02q + 5$. At output $q = 100$, $C'(100) = 7$. The true cost of producing the 101st unit is $C(101) - C(100) = 7.01$ thousand VND. The derivative gives a remarkably tight approximation to the rate of cost increase without computing two separate values.
- **Physics (Instantaneous velocity and acceleration):** If $s(t)$ is position as a function of time, then $s'(t)$ is instantaneous velocity; at a peak of a trajectory or a stopping point, $s'(t) = 0$ (horizontal tangent).

### Group B – Numerical Differentiation in Scientific Computing and Machine Learning

- **Machine learning (Gradient checking):** When an analytical formula is unavailable or when verifying backpropagation code, $f'(a)$ is approximated using finite differences. For $f(x) = e^x$, $a = 0$, $h = 0.1$ (true value $f'(0) = 1$):
  - **Forward difference:** $\dfrac{f(h) - f(0)}{h} \approx 1.05171$, error around $0.05$ (order $h$).
  - **Central difference:** $\dfrac{f(h) - f(-h)}{2h} \approx 1.001668$, error around $0.0017$ (order $h^2$, roughly $30$ times smaller).
  Deep learning libraries use central differences to verify gradients computed by backpropagation.

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**, followed by a Demidovich-style synthesis set.

**Tier 1 – Computational.**

1. Use the definition to compute the derivative of $f(x) = 3x^2 - x$.
2. Write the equation of the tangent line to $y = x^3$ at $x = 1$ (use $(x^3)' = 3x^2$).

<details markdown="1">
<summary>Answers (Tier 1)</summary>

1. $\dfrac{3(x+h)^2 - (x+h) - 3x^2 + x}{h} = 6x + 3h - 1 \to 6x - 1$.
2. $y = 1 + 3(x - 1) = 3x - 2$.

</details>

**Tier 2 – Conceptual.**

3. Use the definition to compute the derivative of $f(x) = \dfrac{1}{x+2}$.
4. Is $f(x) = x\lvert x\rvert$ differentiable at $0$?
{: start="3"}

<details markdown="1">
<summary>Answers (Tier 2)</summary>

3. $-\dfrac{1}{(x+2)^2}$.
4. Yes: $\dfrac{h\lvert h\rvert}{h} = \lvert h\rvert \to 0$, so $f'(0) = 0$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Let $f(x) = x^2\sin\tfrac{1}{x}$ for $x \ne 0$, and $f(0) = 0$. Prove that $f'(0) = 0$, yet $f'$ is not continuous at $0$.
6. Prove: if $f$ is differentiable at $a$, then $\lim_{h\to 0}\dfrac{f(a+h) - f(a-h)}{2h} = f'(a)$. Does the converse hold?
{: start="5"}

<details markdown="1">
<summary>Hints (Tier 3)</summary>

5. $\dfrac{f(h)}{h} = h\sin\tfrac{1}{h} \to 0$ (by the squeeze theorem). For $x \ne 0$: $f'(x) = 2x\sin\tfrac{1}{x} - \cos\tfrac{1}{x}$, and the term $\cos\tfrac{1}{x}$ has no limit as $x \to 0$.
6. Split the expression into the average of $\dfrac{f(a+h) - f(a)}{h}$ and $\dfrac{f(a-h) - f(a)}{-h}$. The converse is false: $f(x) = \lvert x\rvert$ at $0$ gives a symmetric limit of $0$ even though it is not differentiable at $0$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Critical thinking)* A student claims: *"The function $f(x) = \sqrt[3]{x}$ is continuous at $x = 0$ but not differentiable at $x = 0$, just like $\lvert x\rvert$."* Explain the geometric difference at $x = 0$ between the graphs of $y = \sqrt[3]{x}$ and $y = \lvert x\rvert$.
8. *(Choosing a method)* When computing derivatives numerically on a computer, why is the central difference $\dfrac{f(a+h)-f(a-h)}{2h}$ more accurate than the forward difference $\dfrac{f(a+h)-f(a)}{h}$, yet why can we not choose $h$ arbitrarily small (e.g., $h = 10^{-16}$) in floating-point arithmetic?
{: start="7"}

<details markdown="1">
<summary>Hints (Tier 4)</summary>

7. At $x = 0$, $y = \lvert x\rvert$ has two distinct one-sided tangents with slopes $-1$ and $+1$ (a sharp corner). By contrast, for $y = \sqrt[3]{x}$, the difference quotient $\dfrac{h^{1/3}}{h} = h^{-2/3} \to +\infty$ from both sides: the graph has a **vertical tangent** (infinite slope) rather than a corner.
8. Mathematically, the truncation error of the central difference is $O(h^2)$ instead of $O(h)$. However, on a computer, if $h$ is too small (around $10^{-16}$), the subtraction $f(a+h) - f(a-h)$ suffers from **catastrophic cancellation** due to floating-point rounding, severely corrupting the result. In practice, one typically chooses $h \approx 10^{-5}$.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extensions.**

9. *(Further reading)* Look up the concept of the **subderivative**, which generalizes derivatives to convex non-differentiable functions such as $f(x) = \lvert x\rvert$ in optimization (e.g., Lasso regression), where at the corner $x = 0$ a single slope is replaced by the entire interval $[-1, 1]$ of valid supporting slopes.
{: start="9"}

**Synthesis (Demidovich style).**

7. Use the definition of the derivative to compute $f'(x)$ for $f(x) = \sqrt{2x + 1}$ with $x > -\dfrac{1}{2}$.
8. Examine continuity and differentiability at $x = 0$ for $f(x) = \lvert x\rvert(x - 1)$.
9. Find $a, b$ so that $f(x) = \begin{cases} x^2 + 1, & x \le 1 \\ ax + b, & x > 1 \end{cases}$ is differentiable at $x = 1$.
10. Find the angle between the curves $y = x^2$ and $y = x^3$ at their points of intersection.
11. Let $f(x) = \lvert x\rvert^3$. Prove that $f$ is differentiable on all of $\mathbb{R}$, find $f'(x)$, and compute $f''(0)$.
12. Prove directly from the definition: if $f$ is an even differentiable function on $\mathbb{R}$, then $f'$ is odd; if $f$ is odd and differentiable on $\mathbb{R}$, then $f'$ is even.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $\dfrac{\sqrt{2(x+h)+1} - \sqrt{2x+1}}{h} = \dfrac{2}{\sqrt{2(x+h)+1} + \sqrt{2x+1}} \to \dfrac{1}{\sqrt{2x+1}}$.
8. Continuous at $0$ since $f(0) = 0$. However, $f'_+(0) = \lim_{h\to 0^+}(h - 1) = -1$ and $f'_-(0) = \lim_{h\to 0^-}(1 - h) = 1$, so $f$ is not differentiable at $0$.
9. Continuity at $1$: $a + b = 2$. Matching one-sided derivatives: $f'_-(1) = 2 = a = f'_+(1)$, giving $a = 2, b = 0$.
10. Intersections at $(0, 0)$ and $(1, 1)$. At $(0, 0)$ both tangents have slope $0$, so the angle is $0$. At $(1, 1)$ the slopes are $2$ and $3$, so $\tan\theta = \left\lvert\dfrac{3 - 2}{1 + 6}\right\rvert = \dfrac{1}{7}$, giving $\theta = \arctan\dfrac{1}{7}$.
11. $f'(x) = 3x^2$ for $x > 0$, $-3x^2$ for $x < 0$, and $f'(0) = \lim_{h\to 0}\tfrac{\lvert h\rvert^3}{h} = 0$, i.e., $f'(x) = 3x\lvert x\rvert$. Then $f''(0) = \lim_{h\to 0}\tfrac{3h\lvert h\rvert}{h} = 0$.
12. If $f(-x) = f(x)$, then $f'(-x) = \lim_{h\to 0}\dfrac{f(-x+h)-f(-x)}{h} = \lim_{h\to 0}\dfrac{f(x-h)-f(x)}{h} = -f'(x)$. The odd case is analogous.
{: start="7"}

</details>

## Demidovich Corner: Angle Between Intersecting Curves

Following Demidovich (Ch. 2, Sec. 4, Problems 621–623), the **angle between two curves** $y = f(x)$ and $y = g(x)$ at an intersection point $(x_0, y_0)$ is the angle between their tangent lines, given by:
$$\tan\theta = \left\lvert\frac{f'(x_0) - g'(x_0)}{1 + f'(x_0)g'(x_0)}\right\rvert.$$

<div class="textbook-example" markdown="1">
**Demidovich Example (Problem 622).** Find the angle of intersection at the origin between $y = \sin x$ and $y = \sin 2x$.

At $x_0 = 0$: $k_1 = (\sin x)'\big|_{0} = 1$ and $k_2 = (\sin 2x)'\big|_{0} = 2$. Therefore:
$$\tan\theta = \left\lvert\frac{2 - 1}{1 + 2\cdot 1}\right\rvert = \frac{1}{3} \implies \theta = \arctan\frac{1}{3} \approx 18.43^\circ.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Essence of the derivative:** $f'(a) = \lim_{h\to 0}\dfrac{f(a+h)-f(a)}{h}$ is the limit of the difference quotient — simultaneously the slope of the tangent line and the instantaneous rate of change.
- **Tangent line at $(a, f(a))$:** $y = f(a) + f'(a)(x - a)$.
- **Differentiability vs. continuity:** Differentiable at $a \implies$ continuous at $a$; the converse fails (e.g., $\lvert x\rvert$ has a corner at $0$, and $\sqrt[3]{x}$ has a vertical tangent at $0$).
- **Practical computation:** The central difference $\dfrac{f(a+h)-f(a-h)}{2h}$ is far more accurate than the forward difference because first-order errors cancel.
</div>
