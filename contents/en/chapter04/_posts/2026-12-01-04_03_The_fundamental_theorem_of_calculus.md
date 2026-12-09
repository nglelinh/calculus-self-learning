---
layout: post
title: "The fundamental theorem of calculus"
chapter: '04'
order: 3
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The two parts of the fundamental theorem: the derivative of the area function is the integrand, and the Newton–Leibniz formula computes integrals from antiderivatives."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain intuitively why the derivative of the accumulated area function is the original integrand;
- state and prove both parts of the fundamental theorem of calculus;
- evaluate definite integrals quickly using the Newton–Leibniz formula;
- differentiate integral functions whose limits depend on $x$: $\dfrac{d}{dx}\int_{u(x)}^{v(x)}f(t)\,dt$;
- recognize pitfalls when the integrand is not continuous on the interval of integration.

</div>

## 1. Opening Problem: The Bottleneck of Riemann Sums

In lesson 04_01, to compute $\int_0^1 x^2\,dx = \dfrac{1}{3}$ exactly, we needed the formula for $\sum_{i=1}^n i^2$ and a limit. For another simple integral like $\int_0^\pi \sin x\,dx$ or $\int_0^1 \dfrac{dx}{1+x^2}$, setting up Riemann sums and taking limits directly would be arduous or impossible by hand.

Look at a clue from physics: if $v(t)$ is velocity and $s(t)$ is position in rectilinear motion, we know $s\'(t) = v(t)$. Then the total displacement over $[a, b]$ is both the area under the graph $\int_a^b v(t)\,dt$ and simply the change in position $s(b) - s(a)$.

**The big question:** Are these two seemingly unrelated concepts—*tangent slope* (derivative) and *area under a curve* (integral)—actually **inverse operations** for every continuous function?

## 2. Geometric Intuition: How Fast the Area Function Grows

![Fundamental Theorem of Calculus]({{ site.baseurl }}/img/chapter04/04_03_ftc_area_derivative.svg)
*The incremental area strip $\Delta A \approx f(x)\,\Delta x$ shows why $A'(x) = f(x)$.*

Let $f$ be continuous on $[a, b]$. Instead of keeping the upper limit $b$ fixed, we turn the upper limit into a variable $x \in [a, b]$ and define the **accumulated area function**:

$$F(x) = \int_a^x f(t)\,dt.$$

Imagine $x$ sliding to the right. When $x$ increases by a small amount $h$, the area $F(x)$ gains a thin strip over $[x, x+h]$. Because $h$ is tiny and $f$ is continuous, this thin strip is nearly a **rectangle** of width $h$ and height $f(x)$:

$$F(x+h) - F(x) \approx f(x) \cdot h \implies \frac{F(x+h) - F(x)}{h} \approx f(x).$$

As $h \to 0$, the approximation becomes an exact equality: **$F\'(x) = f(x)$**! In other words, the rate at which the accumulated area grows at $x$ equals the height of the graph at $x$.

## 3. Discovering Patterns: Area Function Experiment and Guiding Questions

Consider $f(t) = 2t$ on $[0, x]$ ($x \ge 0$). The area under the line $y = 2t$ from $0$ to $x$ is the area of a right triangle with base $x$ and height $2x$, so $F(x) = \int_0^x 2t\,dt = \dfrac{1}{2} \cdot x \cdot 2x = x^2$.

| Upper limit $x$ | $0$ | $1$ | $2$ | $3$ | General formula |
|---|---|---|---|---|---|
| Height $f(x) = 2x$ | $0$ | $2$ | $4$ | $6$ | $2x$ |
| Area $F(x) = \int_0^x 2t\,dt$ | $0$ | $1$ | $4$ | $9$ | $x^2$ |
| Lower limit shifted: $F_1(x) = \int_1^x 2t\,dt$ | $-1$ | $0$ | $3$ | $8$ | $x^2 - 1$ |

Answer these $3$ discovery questions:
1. How is the derivative $F\'(x)$ of the area function $F(x) = x^2$ related to $f(x) = 2x$?
2. When shifting the lower limit from $0$ to $1$, how does $F_1(x)$ differ from $F(x)$, and does $F_1\'(x)$ change?
3. If we already have a function $G(x) = x^2 + 100$ (which also has $G\'(x) = 2x$), what is $G(3) - G(1)$, and how does it compare to $F_1(3) = \int_1^3 2t\,dt$?

<details markdown="1">
<summary>Hints for analyzing the discovery questions</summary>

1. $F\'(x) = (x^2)\' = 2x = f(x)$: differentiating the area function recovers the integrand.
2. $F_1(x) = x^2 - 1$ differs from $F(x)$ by a **constant** ($-1$). Since the derivative of a constant is $0$, $F_1\'(x) = 2x = f(x)$ is unchanged.
3. $G(3) - G(1) = (9 + 100) - (1 + 100) = 8$, which equals $\int_1^3 2t\,dt = F_1(3)$. The constant $+100$ cancels automatically when taking $G(b) - G(a)$!

</details>

## 4. Formal Definitions and Theorems

Newton and Leibniz formalized this discovery into the most important theorem in calculus, consisting of two complementary parts:

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Fundamental theorem of calculus, part 1).** If $f$ is continuous on $[a,b]$, then $F(x)=\int_a^xf(t)\,dt$ is differentiable on $(a,b)$ (with one-sided derivatives at the endpoints) and

$$F'(x)=f(x).$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Fundamental theorem of calculus, part 2: the Newton–Leibniz formula).** If $f$ is continuous on $[a,b]$ and $G$ is an antiderivative of $f$, i.e., $G\'=f$ on $[a,b]$, then

$$\int_a^bf(x)\,dx=G(b)-G(a)=\Big[G(x)\Big]_a^b .$$

</div>

## 5. Proofs and Mathematical Essence: Why Does It Work?

### Why does $F\'(x) = f(x)$?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Take $h>0$ (the case $h<0$ is similar). By interval additivity,

$$\frac{F(x+h)-F(x)}h=\frac1h\int_x^{x+h}f(t)\,dt .$$

Let $m_h$ and $M_h$ be the minimum and maximum of $f$ on $[x,x+h]$ (which exist by the Weierstrass extreme value theorem, lesson 01_06). The bounds property gives:

$$m_h\le\dfrac1h\int_x^{x+h}f(t)\,dt\le M_h.$$

As $h\to0^+$, continuity of $f$ at $x$ forces both $m_h$ and $M_h$ to approach $f(x)$. By the squeeze theorem, the difference quotient tends to $f(x)$.
</div>

### Why does an infinite sum of thin strips collapse to $G(b) - G(a)$?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2.** By Theorem 1, $F(x)=\int_a^xf(t)\,dt$ also satisfies $F\'=f$. Thus $(F-G)\'=F\'-G\'=0$ on $[a,b]$, so $F-G$ is a constant $C$ (a corollary of Lagrange's mean value theorem, lesson 02_05).

At $x=a$: $C=F(a)-G(a)=0-G(a)=-G(a)$.

At $x=b$: $\int_a^bf(x)\,dx=F(b)=G(b)+C=G(b)-G(a)$.
</div>

**Mathematical essence:** Instead of summing infinitely many tiny pieces *inside* $[a, b]$, the Newton–Leibniz formula only needs the values of an antiderivative $G$ at the **two boundary endpoints** $a$ and $b$. All intermediate variation is already accumulated inside $G$.

<div class="textbook-example" markdown="1">
**Example 1 (Evaluating integrals quickly via Newton–Leibniz).** Using familiar antiderivatives (tabulated in full in lesson 04_04):

- $\int_0^1x^2\,dx=\Big[\tfrac{x^3}3\Big]_0^1=\tfrac13$, matching lesson 04_01.
- $\int_0^\pi\sin x\,dx=\Big[-\cos x\Big]_0^\pi=1-(-1)=2$.
- $\int_0^1\sqrt x\,dx=\Big[\tfrac23x^{3/2}\Big]_0^1=\tfrac23$.
- $\int_0^1\dfrac{dx}{1+x^2}=\Big[\arctan x\Big]_0^1=\dfrac\pi4$. Combined with Exercise 6 of lesson 04_01: $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac n{n^2+i^2}=\frac\pi4$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Variable limits — Leibniz's rule).** Find $\dfrac{d}{dx}\displaystyle\int_0^{x^2}\sin(t^2)\,dt$.

Let $F(u)=\int_0^u\sin(t^2)\,dt$, so the expression is $F(x^2)$. Even though $\sin(t^2)$ has no elementary antiderivative, Theorem 1 tells us $F\'(u) = \sin(u^2)$. Applying the chain rule:

$$\dfrac{d}{dx}F(x^2)=F\'(x^2)\cdot2x=2x\sin(x^4).$$

In general, for continuous $f$ and differentiable $u,v$:

$$\frac{d}{dx}\int_{u(x)}^{v(x)}f(t)\,dt=f\bigl(v(x)\bigr)v'(x)-f\bigl(u(x)\bigr)u'(x).$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Example 3 (Discontinuity forbids Newton–Leibniz).** A naive calculation:

$$\int_{-1}^1\dfrac{dx}{x^2}=\Big[-\dfrac1x\Big]_{-1}^1=-1-1=-2.$$

A negative result for an everywhere positive function: **nonsense!** The reason is that $\dfrac{1}{x^2}$ is unbounded near $x = 0$, so it is not Riemann integrable on $[-1,1]$, and Theorem 2 requires $f$ to be **continuous on the entire interval**. This is a divergent improper integral (lesson 05_05).
</div>

## Short video

{% include reel.html src="fundamental-theorem.mp4" caption="The fundamental theorem of calculus: a velocity graph; the accumulated area is drawn as the distance graph, whose slope equals the height of the velocity graph; displacement versus total distance ∫|v|, computing ∫₀² x² dx with an antiderivative instead of Riemann sums, the constant C, and the average value of a function (silent video, about 3 minutes 2 seconds)." %}

## 6. Applications

The fundamental theorem turns "finding accumulated totals" and "finding rates of change" into two sides of the same coin:

### Group A – Physics & Economics (From Marginal Rates to Accumulated Totals)

- **Physics (Free fall):** Free-fall velocity $v(t)=9.8t$ (m/s). Distance fallen in the first $3$ seconds:
  $$\int_0^39.8t\,dt=\Big[4.9t^2\Big]_0^3=44.1\text{ m}.$$
- **Economics (Marginal cost):** With marginal cost $C\'(q)=50-0.2q$, the additional cost of producing from $0$ to $100$ items is:
  $$C(100)-C(0)=\int_0^{100}(50-0.2q)\,dq=\Big[50q-0.1q^2\Big]_0^{100}=4000\text{ thousand VND},$$
  matching the midpoint sum result in lesson 04_01.

### Group B – Machine Learning & Probability (Cumulative Distribution Function)

If a continuous random variable $X$ has density $p(t)$, then its **cumulative distribution function (CDF)** $F(x)=P(X\le x)=\int_{-\infty}^xp(t)\,dt$ has derivative $F\'(x)=p(x)$ (by Theorem 1).

For example, the exponential distribution (modeling waiting times) has $p(t)=\lambda e^{-\lambda t}$ for $t\ge0$, so the probability of an event occurring in $[0, x]$ is:

$$P(X\le x)=\int_0^x\lambda e^{-\lambda t}\,dt=\Big[-e^{-\lambda t}\Big]_0^x=1-e^{-\lambda x}.$$

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\int_1^4\left(2x-\dfrac1{\sqrt x}\right)dx$ and $\int_0^{\pi/2}\cos x\,dx$.
2. Compute $\dfrac{d}{dx}\displaystyle\int_1^x\sqrt{1+t^3}\,dt$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $\Big[x^2-2\sqrt x\Big]_1^4=(16-4)-(1-2)=13$; $\Big[\sin x\Big]_0^{\pi/2}=1$.
2. $\sqrt{1+x^3}$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\dfrac{d}{dx}\displaystyle\int_x^{x^3}e^{t^2}\,dt$.
4. Find a continuous function $f$ satisfying $\int_0^xf(t)\,dt=x^2+\sin x$ for all $x$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $3x^2e^{x^6}-e^{x^2}$.
4. Differentiate both sides: $f(x)=2x+\cos x$. (Check at $x=0$: both sides equal $0$.)
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Evaluate $\displaystyle\lim_{x\to0}\frac1x\int_0^x\cos(t^2)\,dt$.
6. Evaluate $\displaystyle\lim_{x\to0}\frac{\int_0^x\sin(t^2)\,dt}{x^3}$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. This is the difference quotient of $F(x)=\int_0^x\cos(t^2)\,dt$ at $0$, so the limit is $F\'(0)=\cos0=1$.
6. A $0/0$ form; apply L'Hôpital's rule and Theorem 1: $\displaystyle\lim_{x\to 0}\frac{\sin(x^2)}{3x^2}=\frac13$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* A student applies the Newton–Leibniz formula to compute $\int_{-2}^2 \dfrac{dx}{x} = \big[\ln\lvert x\rvert\big]_{-2}^2 = \ln 2 - \ln 2 = 0$, and argues that this must be right because $\dfrac{1}{x}$ is an odd function on $[-2, 2]$. Is this argument valid under the fundamental theorem? Point out the error.
8. *(Connecting ideas)* The function $e^{-t^2}$ has no elementary antiderivative, so why does part 1 of the fundamental theorem still guarantee that $F(x) = \int_0^x e^{-t^2}\,dt$ is a valid antiderivative of $e^{-x^2}$?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. **Invalid.** The function $f(x) = \dfrac{1}{x}$ is unbounded and discontinuous at $x = 0 \in [-2, 2]$, so the Riemann integral does not exist and Theorem 2 does not apply. (It is a divergent improper integral, not $0$.)
8. Because $e^{-t^2}$ is continuous on $\mathbb{R}$, Theorem 1 guarantees that $F(x) = \int_0^x e^{-t^2}\,dt$ exists and satisfies $F\'(x) = e^{-x^2}$ for all $x$. That is, an antiderivative **always exists** analytically—we simply cannot express it as a finite combination of elementary functions (lesson 04_04).
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* The **mean value theorem for integrals** states: if $f$ is continuous on $[a, b]$, then there exists $c \in (a, b)$ such that $\int_a^b f(x)\,dx = f(c)(b - a)$. Prove this theorem in just $2$ lines by applying **Lagrange's mean value theorem** (lesson 02_05) to the area function $F(x) = \int_a^x f(t)\,dt$.
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. By Theorem 1, $F(x) = \int_a^x f(t)\,dt$ is continuous on $[a, b]$ and differentiable on $(a, b)$ with $F\'(x) = f(x)$. Applying Lagrange's mean value theorem to $F$ on $[a, b]$ gives $c \in (a, b)$ such that $F(b) - F(a) = F\'(c)(b - a)$, which is $\int_a^b f(t)\,dt = f(c)(b - a)$.
{: start="9"}

</details>

**Supplementary Exercises (Demidovich Style).**

10. Compute $\dfrac{d}{dx}\displaystyle\int_{\sin x}^{\cos x} \frac{dt}{1+t^4}$.
11. Find the local extrema of $F(x)=\displaystyle\int_0^x (t^2-3t+2)e^{-t}\,dt$.
12. Evaluate $\displaystyle\lim_{x\to 0} \frac{\int_0^x t\sin(t^2)\,dt}{x^4}$.
13. Find a differentiable function $f(x)$ satisfying $f(x) = 2 + \displaystyle\int_0^x \frac{f(t)}{1+t^2}\,dt$ for all $x\in\mathbb{R}$.
14. Evaluate $\displaystyle\int_{-1}^2 \lvert x^2-1\rvert\,dx$.
15. Let $f$ be continuous on $\mathbb{R}$ and $g(x)=\displaystyle\int_0^x f(t)(x-t)\,dt$. Prove that $g'(x)=\displaystyle\int_0^x f(t)\,dt$ and $g''(x)=f(x)$.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints</summary>

10. By Leibniz's rule: $-\dfrac{\sin x}{1+\cos^4 x} - \dfrac{\cos x}{1+\sin^4 x}$.
11. $F'(x)=(x-1)(x-2)e^{-x}$. The derivative changes sign from $+$ to $-$ at $x=1$ (local maximum) and from $-$ to $+$ at $x=2$ (local minimum).
12. By L'Hôpital's rule ($0/0$): $\lim_{x\to 0}\dfrac{x\sin(x^2)}{4x^3}=\lim_{x\to 0}\dfrac{\sin(x^2)}{4x^2}=\dfrac{1}{4}$.
13. We have $f(0)=2$ and $f'(x)=\dfrac{f(x)}{1+x^2}$, so $\dfrac{d}{dx}\big(f(x)e^{-\arctan x}\big)=0$, giving $f(x)=2e^{\arctan x}$.
14. Split at $x=1$: $\int_{-1}^1(1-x^2)\,dx + \int_1^2(x^2-1)\,dx = \dfrac{4}{3}+\dfrac{4}{3}=\dfrac{8}{3}$.
15. Write $g(x)=x\int_0^x f(t)\,dt - \int_0^x tf(t)\,dt$. Differentiating gives $g'(x)=\int_0^x f(t)\,dt + xf(x) - xf(x) = \int_0^x f(t)\,dt$, and hence $g''(x)=f(x)$.
{: start="10"}

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Part 1 (Existence of antiderivatives):** For continuous $f$, $\dfrac{d}{dx}\int_a^x f(t)\,dt = f(x)$. The integral with a variable upper limit is an antiderivative of $f$.
- **Part 2 (Newton–Leibniz):** If $f$ is continuous on $[a, b]$ and $G\' = f$, then $\int_a^b f(x)\,dx = G(b) - G(a)$: turning a limit of sums into a subtraction at the two endpoints.
- **Variable limits:** $\dfrac{d}{dx}\int_{u(x)}^{v(x)}f(t)\,dt = f\bigl(v(x)\bigr)v\'(x) - f\bigl(u(x)\bigr)u\'(x)$.
- **Safety condition:** Newton–Leibniz requires $f$ to be continuous on the entire interval $[a, b]$; ignoring an infinite discontinuity yields completely wrong answers.
</div>
