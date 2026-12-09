---
layout: post
title: "Higher derivatives, differentials and linear approximation"
chapter: '02'
order: 4
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Second and n-th derivatives, the Leibniz formula, the differential dy = f'(x)dx, the approximation f(a + h) ≈ f(a) + f'(a)h, and estimating measurement errors."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- compute second and $n$-th derivatives of elementary functions and apply the Leibniz formula to $n$-th derivatives of products;
- state and prove the equivalence: $f$ is differentiable at $a \iff f(a+h) = f(a) + Ah + o(h)$;
- use the differential $dy = f'(x)\,dx$ and linear approximation $L(x)$ to estimate function values and errors;
- compute the propagation of absolute and relative errors in physical measurements and explain a gradient descent step.

</div>

## 1. Opening Problem: How Do Measurement Errors Propagate?

An engineer measures the radius of a metal sphere as $r = 10\text{ cm}$, with a device tolerance of $\Delta r = \pm 0.05\text{ cm}$ (a $0.5\%$ relative error). The volume of the sphere is $V = \dfrac{4}{3}\pi r^3 \approx 4189\text{ cm}^3$. Roughly how large can the resulting error in the volume $V$ be?

We could punch $V(10.05) - V(10) \approx 63.1\text{ cm}^3$ into a calculator. Yet if a formula depends on multiple measured variables — such as gravitational acceleration $g = \dfrac{4\pi^2 L}{T^2}$ determined from a pendulum's length $L$ and period $T$ — computing differences across all error combinations becomes cumbersome.

The natural question is: **is there a rule that immediately tells us how sensitive a function is to small input perturbations, while also telling us the error of that approximation?**

That is precisely the role of the **differential** (first-order approximation) and **higher-order derivatives** (measuring curvature and controlling second-order error).

## 2. Geometric Intuition: The Tangent Line and Curvature

![Linear approximation around a]({{ site.baseurl }}/img/chapter02/02_04_linear_approx.svg)
*The tangent line $L(x) = f(a) + f'(a)(x-a)$ approximates $f(x)$ near $a$ with error of order $(\Delta x)^2$.*

1. **Linear approximation (Differential) — Zooming in on a curve:** When we zoom in closely on the graph of a differentiable function $y = f(x)$ around $(a, f(a))$, the curve looks nearly indistinguishable from its tangent line:
   $$L(x) = f(a) + f'(a)(x - a).$$
   The height of the tangent line changes by $dy = f'(a)\,h$ (the **differential**), whereas the true height of the curve changes by $\Delta y = f(a+h) - f(a)$.
2. **Second derivative — Why does the tangent still drift away from the curve?** The tangent line has constant slope, while the actual curve **bends** upward or downward. The rate of change of the slope — namely $f''(a)$ — governs how quickly the curve separates from its tangent. The smaller the curvature $|f''|$, the more accurate the linear approximation remains over a wider interval.

## 3. Discovering Patterns Through Data

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider $f(x) = \sqrt{x}$ near $a = 4$, where $f(4) = 2$ and $f'(4) = \dfrac{1}{4} = 0.25$. We use the linear approximation $L(4+h) = 2 + 0.25h$ to estimate $\sqrt{4+h}$ as $h$ shrinks:

| $h$ | Exact value $\sqrt{4+h}$ | Approximation $L(4+h) = 2 + 0.25h$ | Error $\lvert \Delta y - dy\rvert$ | Ratio $\dfrac{\text{Error}}{h^2}$ |
|---|---|---|---|---|
| $1$ | $2.236068$ | $2.250000$ | $0.013932$ | $0.0139$ |
| $0.1$ | $2.024846$ | $2.025000$ | $0.000154$ | $0.0154$ |
| $0.01$ | $2.00249844$ | $2.00250000$ | $0.00000156$ | $0.0156$ |

Answer the following $3$ exploratory questions:
1. When $h$ decreases by a factor of $10$ (from $0.1$ to $0.01$), by roughly what factor does the error decrease?
2. Look at the last column: $\dfrac{\text{Error}}{h^2} \approx 0.0156 \approx \dfrac{1}{64}$. Compute $\dfrac{1}{2}\lvert f''(4)\rvert$ and compare!
3. Why is $L(4+h)$ always greater than the exact value $\sqrt{4+h}$?

<details markdown="1">
<summary>Experiment analysis</summary>

1. The error drops by a factor of roughly **$100$** ($0.000154 \to 0.00000156$), scaling proportionally with $h^2$!
2. For $f(x) = x^{1/2}$, $f''(x) = -\dfrac{1}{4x^{3/2}}$, so $\lvert f''(4)\rvert = \dfrac{1}{32}$, and $\dfrac{1}{2}\lvert f''(4)\rvert = \dfrac{1}{64} = 0.015625$ — matching to 4 decimal places!
3. Because $f''(x) < 0$ (the graph of $\sqrt{x}$ is concave down), the curve always lies **below** its tangent line.

</details>
</div>

## 4. Formal Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Higher derivatives).** If $f'$ is differentiable, its derivative is the *second derivative* $f'' = (f')'$. In general, the $n$-th derivative is defined inductively by $f^{(n)} = \big(f^{(n-1)}\big)'$. Leibniz notation: $\dfrac{d^n y}{dx^n}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Leibniz formula for the $n$-th derivative of a product).** If $u$ and $v$ are $n$ times differentiable, then:

$$(uv)^{(n)} = \sum_{k=0}^n \binom{n}{k} u^{(k)} v^{(n-k)}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (First-order approximation characterization of differentiability).** $f$ is differentiable at $a$ if and only if there exists a constant $A$ such that:

$$f(a+h) = f(a) + Ah + o(h) \quad (h \to 0),$$

and in that case $A = f'(a)$ is unique.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Differential and linear approximation).** The *differential* of $f$ at $x$ corresponding to an increment $dx$ is:

$$dy = f'(x)\,dx.$$

The function $L(x) = f(a) + f'(a)(x - a)$ is called the *linear approximation* (or linearization) of $f$ at $a$; its graph is the tangent line at $(a, f(a))$.
</div>

## 5. Proofs and Mathematical Essence

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Proceed by induction on $n$, in complete analogy with the binomial theorem: the base case $n = 1$ is the product rule; the inductive step from $n$ to $n+1$ uses Pascal's identity $\binom{n}{k} + \binom{n}{k-1} = \binom{n+1}{k}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2.** If $f$ is differentiable at $a$, define the remainder $r(h) = f(a+h) - f(a) - f'(a)h$. Then $\dfrac{r(h)}{h} = \dfrac{f(a+h) - f(a)}{h} - f'(a) \xrightarrow{h\to 0} 0$, meaning $r(h) = o(h)$. Conversely, if $f(a+h) = f(a) + Ah + r(h)$ with $r(h)/h \to 0$, then $\dfrac{f(a+h) - f(a)}{h} = A + \dfrac{r(h)}{h} \xrightarrow{h\to 0} A$, so $f$ is differentiable at $a$ and $f'(a) = A$.
</div>

**Mathematical essence of the differential:** Theorem 2 shows that the true increment $\Delta y = f(a+h) - f(a)$ and the differential $dy = f'(a)\,h$ differ only by an infinitesimal of higher order than $h$ (namely $o(h)$). Chapter 8 (Taylor's formula) will make this error explicit: when $f''$ exists, the approximation error equals $\tfrac{1}{2}f''(\xi)h^2$ for some $\xi$ between $a$ and $a+h$ — matching the $O(h^2)$ scaling we just uncovered in Experiment 1!

<div class="textbook-example" markdown="1">
**Example 1 ($n$-th derivatives of familiar functions).**

- $(\sin x)^{(n)} = \sin\left(x + \tfrac{n\pi}{2}\right)$: each differentiation shifts the graph left by $\tfrac{\pi}{2}$. Check $n=1$: $\sin(x + \tfrac{\pi}{2}) = \cos x$.
- $\left(\dfrac{1}{1+x}\right)^{(n)} = \dfrac{(-1)^n n!}{(1+x)^{n+1}}$. Check $n=2$: $\left(-\tfrac{1}{(1+x)^2}\right)' = \tfrac{2}{(1+x)^3}$.
- $(e^{ax})^{(n)} = a^n e^{ax}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Using the Leibniz formula).** Compute $(x^2 e^x)^{(10)}$. With $u = x^2$, only three derivatives are nonzero: $u = x^2$, $u' = 2x$, $u'' = 2$, and all derivatives of order $3$ or higher vanish. Thus the Leibniz sum has only $3$ terms:

$$(x^2 e^x)^{(10)} = \binom{10}{0}x^2 e^x + \binom{10}{1}(2x)e^x + \binom{10}{2}(2)e^x = (x^2 + 20x + 90)e^x.$$
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Approximating $\sqrt{4.1}$).**

Choose $f(x) = \sqrt{x}$, $a = 4$, $h = 0.1$, $f'(4) = \tfrac{1}{4}$. Then $\sqrt{4.1} \approx 2 + \tfrac{0.1}{4} = 2.025$. The exact value is $2.024846$, an error of $0.000154$. Error prediction from the second derivative: $\tfrac{1}{2}\lvert f''(4)\rvert h^2 = \tfrac{1}{2}\cdot\tfrac{1}{32}\cdot 0.01 \approx 0.000156$, a very close match.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (Approximating $\sin 31^\circ$ — remember to convert to radians!).**

$31^\circ = \tfrac{\pi}{6} + \tfrac{\pi}{180}$. With $f = \sin$, $a = \tfrac{\pi}{6}$, $h = \tfrac{\pi}{180} \approx 0.017453$:

$$\sin 31^\circ \approx \frac{1}{2} + \frac{\sqrt{3}}{2}\cdot 0.017453 \approx 0.51511.$$

The exact value is $0.51504$.
</div>

## 6. Applications

The idea of replacing a curved function by its tangent line $f(a+h) \approx f(a) + f'(a)h$ underpins experimental error analysis and modern optimization algorithms.

### Group A – Physics and Engineering: Propagation of Measurement Error

Return to the sphere problem from Section 1 with $V = \dfrac{4}{3}\pi r^3$, $r = 10\text{ cm}$, and $dr = 0.05\text{ cm}$:
- Absolute error: $dV = 4\pi r^2\,dr = 4\pi\cdot 100\cdot 0.05 \approx 62.8\text{ cm}^3$.
- Relative error: $\dfrac{dV}{V} = 3\dfrac{dr}{r} = 3\cdot 0.5\% = 1.5\%$.

General rule for any power law $y = Cx^n$: the relative error in $y$ is $\lvert n\rvert$ times the relative error in $x$. When measuring gravitational acceleration with a simple pendulum $g = \dfrac{4\pi^2 L}{T^2}$, a $1\%$ error in the period $T$ causes a $2\%$ error in $g$ (since $T$ has exponent $-2$), so in the laboratory one must measure the period $T$ more carefully than the length $L$.

### Group B – Machine Learning: Why Does Gradient Descent Go Downhill?

By linear approximation, shifting $x$ opposite to the derivative by a step $\eta > 0$ gives:

$$f\big(x - \eta f'(x)\big) \approx f(x) - \eta\big(f'(x)\big)^2.$$

If $f'(x) \ne 0$ and the learning rate $\eta > 0$ is small enough, the right-hand side is strictly smaller than $f(x)$: every update lowers the loss! Here *"small enough"* means precisely: small enough that the neglected $o(h)$ remainder (of size $\tfrac{1}{2}f''\eta^2(f')^2$) does not overwhelm the downward term $-\eta(f')^2$ — exactly as seen in the divergent counterexample $\eta = 1.5$ in lesson 00_04.

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**, followed by a Demidovich-style synthesis set.

**Tier 1 – Computational.**

1. Compute $f''$ for $f(x) = x\ln x$ and $f(x) = e^{-x^2}$.
2. Approximate $\sqrt[3]{8.06}$ and $\ln(1.02)$.

<details markdown="1">
<summary>Answers (Tier 1)</summary>

1. $\dfrac{1}{x}$; $(4x^2 - 2)e^{-x^2}$.
2. $2 + \dfrac{0.06}{12} = 2.005$; $\ln(1.02) \approx 0.02$ (exact $0.0198$).

</details>

**Tier 2 – Conceptual.**

3. Find a formula for $(\ln x)^{(n)}$.
4. The edge of a cube is measured as $5\text{ cm}$ with an error of $0.1\text{ mm}$. Estimate the absolute and relative errors of its volume.
{: start="3"}

<details markdown="1">
<summary>Answers (Tier 2)</summary>

3. $\dfrac{(-1)^{n-1}(n-1)!}{x^n}$.
4. $dV = 3\cdot 25\cdot 0.01 = 0.75\text{ cm}^3$; relative error $3\cdot 0.2\% = 0.6\%$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Use the Leibniz formula to compute $(x^3\sin x)^{(20)}$ at $x = 0$.
6. Prove that if $f''$ is continuous near $a$, then $\lim_{h\to 0}\dfrac{f(a+h) - 2f(a) + f(a-h)}{h^2} = f''(a)$. This formula is used to compute second derivatives numerically.
{: start="5"}

<details markdown="1">
<summary>Hints (Tier 3)</summary>

5. Only the $k = 3$ term is nonzero at $x = 0$: $\binom{20}{3}\cdot 6\cdot(\sin)^{(17)}(0) = 1140\cdot 6\cdot\sin\tfrac{17\pi}{2} = 6840$.
6. Apply L'Hôpital's rule (lesson 02_06) twice with respect to $h$, or use Taylor's expansion from Chapter 8.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Critical thinking)* A student approximates $\sin 31^\circ$ as follows: taking $f(x) = \sin x$, $a = 30^\circ$, and $h = 1^\circ$, they write $\sin 31^\circ \approx \sin 30^\circ + \cos 30^\circ \cdot 1 = 0.5 + 0.866 = 1.366$. A sine value greater than $1$ is impossible! Where is the mistake?
8. *(Choosing a method)* The linear approximation $\sqrt{4.1} \approx 2.025$ has an error around $1.5\cdot 10^{-4}$, whereas using the same tangent at $a = 4$ to estimate $\sqrt{9}$ ($h = 5$) gives $2 + 0.25\cdot 5 = 3.25$ (an error of $0.25$). When is linear approximation trustworthy, and when should we switch to higher-degree polynomials?
{: start="7"}

<details markdown="1">
<summary>Hints (Tier 4)</summary>

7. A classic mistake: the formula $(\sin x)' = \cos x$ only holds when $x$ is measured in **radians**, so $h = 1^\circ$ must be converted to $h = \dfrac{\pi}{180} \approx 0.01745\text{ rad}$, not $h = 1$.
8. Linear approximation is reliable only when $h$ is small enough that $\tfrac{1}{2}\lvert f''\rvert h^2$ lies well below the desired error tolerance. When $h$ is large or the curve bends sharply, one must use **Taylor polynomials** of degree $2, 3, \dots$ (Chapter 8).
{: start="7"}

</details>

**Tier 5 – Exploratory & Extensions.**

9. *(Further reading)* Explore how **Newton's method** incorporates the second derivative $f''$ into optimization: instead of taking small steps along the tangent line (Gradient Descent), Newton's method approximates the function by a **parabola** (second-order expansion) and jumps directly to the bottom of that parabola in just a few steps (previewed in lesson 03_05).
{: start="9"}

**Synthesis (Demidovich style).**

7. Find a formula for the $n$-th derivative of $y = \dfrac{1}{x^2 - 1}$.
8. Find a formula for the $n$-th derivative ($n \ge 1$) of $y = \sin^2 x$.
9. Use Leibniz's formula to find the $n$-th derivative of $y = (x^2 + 1)e^{2x}$.
10. Use differentials to approximate $\tan 46^\circ$ (taking $\pi \approx 3.1416$).
11. The period of a simple pendulum is $T = 2\pi\sqrt{\dfrac{l}{g}}$. If the length $l$ increases by $2\%$ (with $g$ constant), by approximately what percentage does $T$ increase?
12. Let $y = \arcsin x$ ($\lvert x\rvert < 1$). Prove that $(1 - x^2)y'' - x y' = 0$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Split $y = \tfrac{1}{2}\left(\tfrac{1}{x-1} - \tfrac{1}{x+1}\right)$ to get $y^{(n)} = \dfrac{(-1)^n n!}{2}\left(\dfrac{1}{(x - 1)^{n+1}} - \dfrac{1}{(x + 1)^{n+1}}\right)$.
8. Using $\sin^2 x = \tfrac{1 - \cos 2x}{2}$: $y^{(n)} = -2^{n-1}\cos\left(2x + \dfrac{n\pi}{2}\right)$.
9. $y^{(n)} = (x^2+1)2^n e^{2x} + n(2x)2^{n-1}e^{2x} + \tfrac{n(n-1)}{2}\cdot 2\cdot 2^{n-2}e^{2x} = 2^{n-2}(4x^2 + 4nx + n^2 - n + 4)e^{2x}$.
10. Set $x_0 = \tfrac{\pi}{4}$, $\Delta x = \tfrac{\pi}{180}$. Since $(\tan x)'\big|_{x_0} = 2$, $\tan 46^\circ \approx 1 + 2\cdot\tfrac{\pi}{180} \approx 1.0349$.
11. Taking the logarithmic differential: $\dfrac{dT}{T} = \dfrac{1}{2}\dfrac{dl}{l} = \dfrac{1}{2}\cdot 2\% = 1\%$.
12. $y' = (1-x^2)^{-1/2}$ and $y'' = x(1-x^2)^{-3/2}$; multiplying $y''$ by $(1-x^2)$ gives $x(1-x^2)^{-1/2} = xy'$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Higher derivatives:** $f'' = (f')'$ measures curvature; $(\sin x)^{(n)} = \sin(x + \tfrac{n\pi}{2})$; use the Leibniz formula for $(uv)^{(n)}$.
- **Differentiability characterization:** $f$ is differentiable at $a \iff f(a+h) = f(a) + f'(a)h + o(h)$.
- **Differentials & linear approximation:** $dy = f'(x)\,dx$ and $f(a+h) \approx f(a) + f'(a)h$, with error of order $\tfrac{1}{2}f''h^2$ (remember to use radians for trigonometric functions).
- **Error propagation:** For $y = Cx^n$, the relative error in $y$ is $\lvert n\rvert$ times the relative error in $x$.
</div>
