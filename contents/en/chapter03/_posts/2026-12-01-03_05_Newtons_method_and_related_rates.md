---
layout: post
title: "Newton's method and related rates"
chapter: '03'
order: 5
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Using tangent lines to solve equations approximately (Newton's method, quadratic convergence) and using the chain rule to relate the rates of change of dependent quantities."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain the tangent-line intuition behind Newton's method and carry out several iteration steps to solve $f(x) = 0$;
- prove and explain why Newton's method converges quadratically near a simple root, and recognise situations where it fails;
- solve related rates problems using the chain rule (write a relation valid at all times, differentiate with respect to $t$, then substitute numbers);
- apply the Newton step to minimise functions in optimisation and machine learning.

</div>

## 1. Opening Problem: Solving Equations Without Formulas and the Sliding Ladder

This lesson connects two practical questions built on the same power of the derivative:

1. **How does a computer solve equations that have no closed-form formula?** The equation $x^3 - 2x - 5 = 0$ certainly has a root in $(2, 3)$ (by the Intermediate Value Theorem, lesson 01_06), yet it has no simple formula like the quadratic formula. When you press $\sqrt{2}$ or `solve` on a calculator, what algorithm runs behind the scenes to produce $15$ decimal digits in a few milliseconds?
2. **How are the rates of change of constrained quantities related?** A $5\text{ m}$ ladder leans against a wall. Its foot is pulled away from the wall at a *constant* speed of $0.5\text{ m/s}$. Does the top of the ladder slide down at a constant speed as well, or does it accelerate as it nears the ground?

Both problems come down to replacing a curved, nonlinear relationship by a **local linear approximation** — namely, the tangent line and the chain rule.

## 2. Geometric Intuition: Tangents Replacing Curves & Constrained Motion

![Newton's method converging to sqrt(2)]({{ site.baseurl }}/img/chapter03/03_05_newtons_method.svg)
*Newton's method starting at $x_0 = 2$ follows tangent x-intercepts on $y = x^2 - 2$ to converge rapidly to $\sqrt{2}$.*

- **Intuition for Newton's method:** A curve $y = f(x)$ is hard to solve directly, whereas a straight line is trivial! At our current guess $x_n$, we replace the graph of $f(x)$ by its **tangent line** at $(x_n, f(x_n))$, and take the $x$-intercept of that tangent as our next guess $x_{n+1}$. Closer to the root, the curve hugs the tangent line tightly, so $x_{n+1}$ races toward the root at astonishing speed.
- **Intuition for related rates:** When two quantities $x(t)$ and $y(t)$ are tied together by a geometric equation $F(x, y) = 0$ (such as $x^2 + y^2 = 25$), they cannot vary independently. Differentiating both sides with respect to time $t$ turns a constraint on *positions* into a constraint on *rates* $\frac{dx}{dt}$ and $\frac{dy}{dt}$.

## 3. Definitions, Theorems, and Procedures

At $x_n$, the tangent line to $y = f(x)$ is $y = f(x_n) + f'(x_n)(x - x_n)$. Setting $y = 0$ and solving for $x$ yields the iteration formula.

<div class="textbook-definition" markdown="1">
**Definition 1 (Newton iteration).** Let $f$ be differentiable and choose a starting point $x_0$. The Newton sequence is defined by:

$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}, \qquad n = 0, 1, 2, \dots$$

provided $f'(x_n) \ne 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Quadratic convergence).** Suppose $f$ has a continuous second derivative near a root $r$, with $f(r) = 0$ and $f'(r) \ne 0$ (a simple root). Then for $x_n$ sufficiently close to $r$:

$$x_{n+1} - r = \frac{f''(\xi_n)}{2f'(x_n)}(x_n - r)^2,$$

for some $\xi_n$ between $x_n$ and $r$. Consequently, there exist $\delta > 0$ and a constant $M$ such that if $\lvert x_0 - r\rvert < \delta$, the sequence converges to $r$ and $\lvert x_{n+1} - r\rvert \le M\lvert x_n - r\rvert^2$.
</div>

**The 4-step procedure for related rates problems:**
1. **Sketch and label variables:** Name all quantities that change with time $t$, and note which rates are given and which rate is sought.
2. **Write a general relation:** Write an equation relating the variables that holds **at every instant $t$** (do not plug in numbers yet!).
3. **Differentiate with respect to $t$:** Apply the chain rule / implicit differentiation to both sides with respect to $t$.
4. **Substitute at the instant of interest:** Only now plug in the instantaneous values to solve for the unknown rate.

## 4. Mathematical Essence and Proofs ("Why Does It Work?")

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Expand $f(r)$ around $x_n$ using a first-order Taylor formula with Lagrange remainder (proved in full in Chapters 4 & 8):

$$0 = f(r) = f(x_n) + f'(x_n)(r - x_n) + \frac{1}{2}f''(\xi_n)(r - x_n)^2.$$

Divide both sides by $f'(x_n) \ne 0$ and rearrange:

$$x_n - \frac{f(x_n)}{f'(x_n)} - r = \frac{f''(\xi_n)}{2f'(x_n)}(x_n - r)^2 \implies x_{n+1} - r = \frac{f''(\xi_n)}{2f'(x_n)}(x_n - r)^2.$$

Since $f'(r) \ne 0$ and $f', f''$ are continuous, there exists $\delta > 0$ such that on $[r-\delta, r+\delta]$ we have $\lvert f'\rvert \ge m > 0$ and $\lvert f''\rvert \le K$. Set $M = \frac{K}{2m}$ and shrink $\delta$ if needed so that $M\delta < 1$. If $\lvert x_n - r\rvert < \delta$, then:

$$\lvert x_{n+1} - r\rvert \le M\lvert x_n - r\rvert^2 \le (M\delta)\lvert x_n - r\rvert < \delta.$$

By induction, the error shrinks at least geometrically with ratio $M\delta < 1$, so $x_n \to r$ with quadratic error reduction.
</div>

**Mathematical essence to remember:**
- **What does quadratic convergence mean?** If the current error is around $10^{-2}$, the next error is roughly $(10^{-2})^2 = 10^{-4}$, then $10^{-8}$, then $10^{-16}$ — **the number of correct digits roughly doubles at every step!** By contrast, the bisection method gains only about $0.3$ decimal digits per step.
- **Why must we never substitute numbers before differentiating in related rates?** If you plug $x = 3$ into $x^2 + y^2 = 25$ at the start, the equation freezes into constants; differentiating gives $0 = 0$, wiping out all information about the motion $\frac{dx}{dt}$!

<div class="content-box warning-box textbook-block" markdown="1">
**When does Newton's method fail?**

- **$f'(x_n) = 0$ or very small:** The tangent line is horizontal (or nearly horizontal), failing to cross the $x$-axis or flinging $x_{n+1}$ far away.
- **Starting too far from the root:** The sequence may get trapped in an infinite cycle (such as $0 \to 1 \to 0$ for $x^3 - 2x + 2$) or jump to an unintended root.
- **$f'(r)$ does not exist:** For $f(x) = x^{1/3}$ at $r = 0$, we get $x_{n+1} = x_n - \dfrac{x_n^{1/3}}{\tfrac{1}{3}x_n^{-2/3}} = -2x_n$, which diverges to infinity for every $x_0 \ne 0$.
- **Multiple roots ($f'(r) = 0$):** It can still converge, but loses quadratic speed and slows to linear convergence (see Exercise 6).
</div>

## 5. Worked Examples and Exploratory Experiments

<div class="textbook-example" markdown="1">
**Example 1 (Computing $\sqrt{2}$ — The Babylonian method).** Set $f(x) = x^2 - 2$. Newton's iteration is:

$$x_{n+1} = x_n - \frac{x_n^2 - 2}{2x_n} = \frac{1}{2}\left(x_n + \frac{2}{x_n}\right).$$

Starting from $x_0 = 1$:

| $n$ | $x_n$ | Error $\lvert x_n - \sqrt{2}\rvert$ |
|---|---|---|
| $0$ | $1$ | $4.1 \cdot 10^{-1}$ |
| $1$ | $1.5$ | $8.6 \cdot 10^{-2}$ |
| $2$ | $1.416667$ | $2.5 \cdot 10^{-3}$ |
| $3$ | $1.4142157$ | $2.1 \cdot 10^{-6}$ |
| $4$ | $1.41421356237$ | $1.6 \cdot 10^{-12}$ |

In just $4$ steps we reach $12$ correct decimal places! This is the ancient Babylonian algorithm for square roots, averaging the two sides of a rectangle of area $2$.
</div>

{% include interactive-frame.html path="interactives/chapter03/newton-method-en.html" title="Newton's method" description="Drag x₀, add steps and watch the error shrink." height="700px" %}

<div class="textbook-example" markdown="1">
**Example 2 (Solving a cubic equation).** Solve $x^3 - 2x - 5 = 0$ starting from $x_0 = 2$. Here $f'(x) = 3x^2 - 2$:

- $x_1 = 2 - \dfrac{2^3 - 2(2) - 5}{3(2)^2 - 2} = 2 - \dfrac{-1}{10} = 2.1$,
- $x_2 = 2.1 - \dfrac{0.061}{11.23} \approx 2.094568$,
- $x_3 \approx 2.0945515$.

The approximate root $r \approx 2.0945515$ is accurate to $7$ decimal places after only $3$ iterations.
</div>

<div class="textbook-example" markdown="1">
**Exploratory Experiment.** Test these three scenarios in the Newton interactive above or compute $3$ steps by hand:
1. For $f(x) = x^2 - 2$ starting from $[1, 2]$, reaching error $< 10^{-12}$ via **bisection** takes about $40$ steps ($\frac{1}{2^{40}} \approx 9\cdot 10^{-13}$), whereas Newton takes just $4$ steps!
2. For $f(x) = x^3 - 2x + 2$ starting at $x_0 = 0$: compute $x_1, x_2, x_3$.
3. For $f(x) = x^2$ starting at $x_0 = 1$: compute $x_1, x_2, x_3$.

Answer these two questions:
- In scenario 2, where does the sequence go, and why?
- In scenario 3, how does the error shrink instead of squaring?

<details markdown="1">
<summary>Experiment Analysis Hints</summary>

- Scenario 2: $x_1 = 0 - \frac{2}{-2} = 1$, $x_2 = 1 - \frac{1}{1} = 0$, $x_3 = 1 \dots$ The sequence is **trapped forever** in the cycle $0 \to 1 \to 0$ and never approaches the real root $r \approx -1.769$!
- Scenario 3: $x_{n+1} = x_n - \frac{x_n^2}{2x_n} = \frac{x_n}{2}$ ($1 \to 0.5 \to 0.25 \to 0.125$). Because $r = 0$ is a double root ($f'(0) = 0$), the error only halves at each step (linear convergence), far slower than at a simple root.

</details>
</div>

## Short video

{% include reel.html src="newton-method.mp4" caption="Newton's method for √2 from x₀ = 3: the number of correct digits roughly doubles each step, compared with bisection; the Babylonian way of computing √2 by averaging the sides of a rectangle, solving cos x = x to 7 decimal places in three steps, Newton stuck in the cycle 0 → 1 → 0 on x³ − 2x + 2, and the double root f(x) = x² slowing it down to bisection speed (silent video, about 3 minutes 11 seconds)." %}

## Related rates

If quantities $x(t), y(t)$ are linked by a relation $F(x, y) = 0$ valid for all $t$, differentiating both sides with respect to $t$ (using the chain rule and implicit differentiation from lesson 02_03) directly relates $\dfrac{dx}{dt}$ and $\dfrac{dy}{dt}$.

<div class="textbook-example" markdown="1">
**Example 3 (The sliding ladder).** A $5\text{ m}$ ladder leans against a wall. Its foot slides away from the wall at $0.5\text{ m/s}$. When the foot is $3\text{ m}$ from the wall, how fast is the top sliding down?

Let $x$ be the distance from the foot to the wall and $y$ the height of the top. The relation valid at all times is $x^2 + y^2 = 25$. Differentiating both sides with respect to $t$:

$$2x\frac{dx}{dt} + 2y\frac{dy}{dt} = 0.$$

At the instant $x = 3\text{ m}$, we have $y = \sqrt{25 - 9} = 4\text{ m}$; substituting $\dfrac{dx}{dt} = 0.5\text{ m/s}$:

$$\frac{dy}{dt} = -\frac{x}{y}\frac{dx}{dt} = -\frac{3}{4} \cdot 0.5 = -0.375\text{ m/s}.$$

The top slides down at $0.375\text{ m/s}$. Notice that as $y \to 0$, $\lvert dy/dt\rvert \to \infty$: in reality, the top of the ladder separates from the wall before reaching infinite speed.
</div>

{% include interactive-frame.html path="interactives/chapter03/ladder-related-rates-en.html" title="The sliding ladder" description="Press Run or drag the foot of the ladder; compare dx/dt with dy/dt." height="700px" %}

<div class="textbook-example" markdown="1">
**Example 4 (Conical tank).** An inverted conical tank has base radius $2\text{ m}$ and height $4\text{ m}$. Water flows in at $2\text{ m}^3\text{/min}$. How fast is the water level rising when the depth is $3\text{ m}$?

At depth $h$, the water surface is a circle of radius $r = \frac{h}{2}$ (by similar triangles). The volume of water is:

$$V = \frac{1}{3}\pi r^2 h = \frac{\pi h^3}{12}.$$

Differentiating with respect to $t$: $\dfrac{dV}{dt} = \dfrac{\pi h^2}{4}\dfrac{dh}{dt}$. Substituting $h = 3$ and $\dfrac{dV}{dt} = 2$:

$$\frac{dh}{dt} = \frac{4 \cdot 2}{9\pi} = \frac{8}{9\pi} \approx 0.283\text{ m/min}.$$
</div>

## 6. Applications

Newton's method and time derivatives bridge directly into numerical optimisation and dynamic economic analysis.

### Group A – Machine Learning: The Newton Step in Optimisation

Minimising a smooth function $f(x)$ means solving $f'(x) = 0$. Applying Newton's method to $f'$ yields the **Newton–Raphson method in optimisation**:

$$x_{n+1} = x_n - \frac{f'(x_n)}{f''(x_n)}.$$

For example, with $f(x) = x - \ln x$ on $(0, \infty)$: $f'(x) = 1 - \frac{1}{x}$ and $f''(x) = \frac{1}{x^2}$, giving $x_{n+1} = 2x_n - x_n^2$ and $1 - x_{n+1} = (1 - x_n)^2$. From $x_0 = 0.5$, the sequence goes $0.75 \to 0.9375 \to 0.99609 \to \dots \to 1$, squaring the error at every step.

Compared with gradient descent $x_{n+1} = x_n - \eta f'(x_n)$, the Newton step automatically chooses an adaptive "learning rate" $\eta = \dfrac{1}{f''(x_n)}$ based on the curvature of the function. In multivariable optimisation (Chapter 12), $f''$ is replaced by the **Hessian matrix**.

### Group B – Economics: Rate of Change of Cost

Suppose production cost as a function of output $q$ is $C(q) = 0.01q^2 + 5q + 200$ (thousand VND), and the factory is increasing output at $\dfrac{dq}{dt} = 10$ units/week. When output reaches $q = 100$, the weekly rate of cost increase is:

$$\frac{dC}{dt} = C'(q)\frac{dq}{dt} = (0.02 \cdot 100 + 5) \cdot 10 = 70\text{ thousand VND/week}.$$

## 7. Exercises and Extensions

The exercises are structured across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory, followed by a comprehensive Chapter 3 Demidovich problem set.

**Tier 1 – Computational.**

1. Write Newton's iteration for $\sqrt[3]{5}$ and compute $x_1, x_2$ starting from $x_0 = 2$.
2. A spherical balloon is inflated at $100\text{ cm}^3\text{/s}$. How fast is the radius increasing when $r = 5\text{ cm}$?

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $f(x) = x^3 - 5$: $x_{n+1} = x_n - \dfrac{x_n^3 - 5}{3x_n^2} = \dfrac{2x_n^3 + 5}{3x_n^2}$. $x_1 = \tfrac{21}{12} = 1.75$, $x_2 \approx 1.7109$ (exact value $1.70998$).
2. $V = \tfrac{4}{3}\pi r^3$, $\dfrac{dV}{dt} = 4\pi r^2\dfrac{dr}{dt}$, so $\dfrac{dr}{dt} = \dfrac{100}{100\pi} = \dfrac{1}{\pi} \approx 0.318\text{ cm/s}$.

</details>

**Tier 2 – Conceptual.**

3. Show that Newton's iteration for $f(x) = \tfrac{1}{x} - a$ ($a > 0$) is $x_{n+1} = x_n(2 - ax_n)$, which computes $1/a$ using only multiplication and subtraction (the hardware division algorithm in CPUs).
4. A $1.8\text{ m}$ tall person walks away from a $6\text{ m}$ lamp post at $1.2\text{ m/s}$. How fast is the shadow lengthening? How fast does the tip of the shadow move?
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $f'(x) = -\tfrac{1}{x^2}$, $x_{n+1} = x_n + x_n^2\left(\tfrac{1}{x_n} - a\right) = 2x_n - ax_n^2$.
4. Let $x$ be the distance to the post and $s$ the shadow length. Similar triangles give $\dfrac{s}{1.8} = \dfrac{x+s}{6}$, so $s = \tfrac{3}{7}x$. Then $\dfrac{ds}{dt} = \tfrac{3}{7}\cdot 1.2 \approx 0.514\text{ m/s}$. The tip is at position $x + s$, moving at $1.2 + 0.514 \approx 1.714\text{ m/s}$, independent of $x$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. For $f(x) = \arctan x$, run Newton's method from $x_0 = 1$ and from $x_0 = 1.5$. What happens?
6. Apply Newton's method to $f(x) = x^2$ (double root $r = 0$). Show that $x_{n+1} = x_n/2$. Why does Theorem 1 not apply? Suggest a modification for a root of multiplicity $m$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $x_{n+1} = x_n - (1 + x_n^2)\arctan x_n$. From $x_0 = 1$: $x_1 \approx -0.571$, $x_2 \approx 0.117$, $x_3 \approx -0.001$, converging to $0$. From $x_0 = 1.5$: $x_1 \approx -1.694$, $x_2 \approx 2.321$; the signs alternate and $\lvert x_n\rvert$ grows, so it diverges. The threshold is $x_0 \approx 1.39$.
6. $x_n - \dfrac{x_n^2}{2x_n} = \dfrac{x_n}{2}$: linear convergence. Theorem 1 requires $f'(r) \ne 0$. For a root of multiplicity $m$, use $x_{n+1} = x_n - m\dfrac{f(x_n)}{f'(x_n)}$ (for $f = x^2$, $m = 2$ gives the exact root in one step).
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Method selection)* Compare the strengths and weaknesses of **Newton's method** and the **bisection method**: when should practical software combine both?
8. *(Critical evaluation)* A student solves the ladder problem (Example 3) by immediately plugging $x = 3$ into $x^2 + y^2 = 25$ to get $9 + y^2 = 25 \implies y = 4$, then differentiating both sides with respect to $t$ to get $2y\frac{dy}{dt} = 0 \implies \frac{dy}{dt} = 0$. Where is the mistake, and why does it contradict physics?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. Bisection is slow ($O(2^{-n})$) but *guaranteed to converge* whenever $f(a)f(b) < 0$ and requires no derivative $f'$. Newton's method is blazingly fast (quadratic convergence) but can diverge if $x_0$ is far from the root or $f' \approx 0$. Practical root-finders (such as `scipy.optimize.brentq` or hybrid solvers) use bisection to safely narrow the bracket and switch to Newton/secant steps to lock onto the root rapidly.
8. Substituting $x = 3$ before differentiating treats $x$ as a constant ($\frac{dx}{dt} = 0$) — effectively assuming the foot of the ladder is stationary, in which case the top would naturally be stationary too! Mandatory rule: substitute instantaneous values only **after** differentiating.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* If the derivative $f'(x_n)$ is unavailable or too expensive to compute, we can replace $f'(x_n)$ with the secant slope $\dfrac{f(x_n) - f(x_{n-1})}{x_n - x_{n-1}}$ — this is the **secant method**. Write down the secant iteration formula and investigate whether its order of convergence is still $2$ (hint: golden ratio $\varphi \approx 1.618$!).
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Formula: $x_{n+1} = x_n - f(x_n)\dfrac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}$. The secant method requires only $1$ new function evaluation per step (no $f'$) and achieves superlinear convergence of order $\varphi = \dfrac{1+\sqrt{5}}{2} \approx 1.618$.
{: start="9"}

</details>

## Demidovich Problem Set (Chapter 3)

Ten selected problems on Curve Analysis and Extrema from Demidovich (Ch. 3, Sec. 1–4):

1. Find the extrema of $y = x - 2\sin x$ on $[0, 2\pi]$.
2. Find the extrema of $y = x^2 e^{-x}$.
3. Find the global maximum and minimum of $y = \sin^4 x + \cos^4 x$.
4. Find the inflection points and intervals of convexity/concavity of $y = e^{-x^2}$.
5. Find the oblique asymptote of $y = \dfrac{x^3}{x^2 + 1}$.
6. Find all asymptotes of $y = \sqrt{x^2 + 2x}$.
7. Prove $e^x > 1 + x$ for all $x \ne 0$.
8. Prove $x - \dfrac{x^2}{2} < \ln(1 + x) < x$ for all $x > 0$.
9. Among all rectangles inscribed in a circle of radius $R$, find the one with the largest area.
10. Split a positive number $a$ into two parts so that the product of one part with the square of the other is maximised.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 3)</summary>

1. $y' = 1 - 2\cos x = 0 \implies$ local min at $\tfrac{\pi}{3}$, local max at $\tfrac{5\pi}{3}$.
2. Local min at $x = 0$ ($y = 0$); local max at $x = 2$ ($y = 4e^{-2}$).
3. $y = 1 - \tfrac{1}{2}\sin^2 2x \implies \max = 1$, $\min = \tfrac{1}{2}$.
4. $y'' = (4x^2 - 2)e^{-x^2} \implies$ inflection points $x = \pm\tfrac{1}{\sqrt{2}}$.
5. $y = x - \dfrac{x}{x^2+1} \implies$ oblique asymptote $y = x$.
6. $y = x + 1$ as $x \to +\infty$; $y = -x - 1$ as $x \to -\infty$.
7. $f(x) = e^x - 1 - x$ has a unique minimum $f(0) = 0$.
8. Differentiate both differences on $(0, \infty)$.
9. Square of side $R\sqrt{2}$, area $2R^2$.
10. Maximise $x(a-x)^2 \implies x = \dfrac{a}{3}$, other part $\dfrac{2a}{3}$.

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Newton's method:** $x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}$ takes the $x$-intercept of the tangent line. Near a simple root ($f'(r) \ne 0$), it exhibits **quadratic convergence** (correct digits roughly double each step).
- **Limitations of Newton:** Fails when $f'(x_n) \approx 0$, when starting too far from the root (cycling or diverging), or when $f'(r)$ does not exist; at multiple roots, convergence slows to linear.
- **Related rates:** Write a geometric relation valid at all times $t$, differentiate both sides with respect to $t$ using the chain rule, and **substitute numbers last**.
- **Newton in optimisation:** Applied to $f'(x) = 0$, it gives the update $x_{n+1} = x_n - \dfrac{f'(x_n)}{f''(x_n)}$ with an automatic learning rate $\eta = \dfrac{1}{f''(x_n)}$.
</div>
