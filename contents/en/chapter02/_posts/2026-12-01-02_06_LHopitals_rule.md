---
layout: post
title: "L'Hôpital's rule and indeterminate forms"
chapter: '02'
order: 6
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Resolving 0/0 and ∞/∞ with derivatives, reducing 0·∞, ∞ − ∞, 1^∞, 0^0, ∞^0 to them; comparing the growth of ln x, x^a and e^x; when the rule does not apply."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain the *linear zooming* intuition behind L'Hôpital's rule and prove the $\tfrac{0}{0}$ case using Cauchy's mean value theorem;
- resolve $\tfrac{0}{0}$ and $\tfrac{\infty}{\infty}$ indeterminate forms and reduce $0\cdot\infty$, $\infty - \infty$, $1^\infty$, $0^0$, and $\infty^0$ to those two forms;
- compare the growth hierarchy $\ln x \ll x^a \ll e^x$ as $x \to \infty$ and explain its practical significance in algorithm complexity;
- recognize the three common pitfalls when applying L'Hôpital's rule (non-indeterminate forms, non-existent $\lim f'/g'$, and circular reasoning).

</div>

## 1. Opening Problem: Does Relativity Agree with Newton?

According to Einstein's special relativity, the kinetic energy of a particle of mass $m$ moving at speed $v$ is:

$$K(v) = mc^2\left(\frac{1}{\sqrt{1 - v^2/c^2}} - 1\right),$$

where $c$ is the speed of light. In everyday life ($v \ll c$), Newtonian mechanics uses $K_{\text{Newton}} = \tfrac{1}{2}mv^2$.

To check whether Einstein's new theory recovers Newton's formula at low speeds, we must compute $\lim_{v\to 0}\dfrac{K(v)}{\frac{1}{2}mv^2}$. Setting $u = \dfrac{v^2}{c^2} \to 0$, the limit becomes:

$$\lim_{u\to 0}\frac{(1 - u)^{-1/2} - 1}{u/2}.$$

As $u \to 0$, both the numerator and denominator approach $0$: this is a **$\dfrac{0}{0}$ indeterminate form**. For even more intricate expressions involving roots, exponentials, or logarithms, is there a general tool that uses **derivatives** to compare how fast the numerator and denominator approach $0$ (or $\infty$)?

That tool is **L'Hôpital's Rule**.

## 2. Geometric Intuition: Zooming In Around an Intersection

![L'Hôpital intuition via local linearity]({{ site.baseurl }}/img/chapter02/02_06_lhopital_zoom.svg)
*Near a common root $a$ ($f(a)=g(a)=0$), both curves behave like $f'(a)(x-a)$ and $g'(a)(x-a)$.*

Suppose $f(a) = g(a) = 0$ and both functions are differentiable at $a$ with $g'(a) \ne 0$. Near $x = a$, both curves cross the horizontal axis at $a$. If we **zoom in** tightly around $a$, by linear approximation (lesson 02_04) each curve looks just like its tangent line:

$$f(x) \approx f'(a)(x - a), \qquad g(x) \approx g'(a)(x - a).$$

Taking their ratio near $a$, the common factor $(x - a)$ cancels:

$$\frac{f(x)}{g(x)} \approx \frac{f'(a)(x - a)}{g'(a)(x - a)} = \frac{f'(a)}{g'(a)}.$$

In other words, the race between $f(x)$ and $g(x)$ to reach $0$ (or $\infty$) is governed by the **ratio of their rates of change**, $f'(x) / g'(x)$!

{% include interactive-frame.html path="interactives/chapter02/lhopital-limit-en.html" title="f/g and f′/g′ near a" description="Zoom in at a: f and g look like two lines." height="700px" %}

## 3. Discovering Patterns Through Data

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider three functions that all tend to $+\infty$ as $x \to +\infty$: $y_1 = \ln x$, $y_2 = x^{0.5} = \sqrt{x}$, and $y_3 = e^{0.1 x}$. Observe their values as $x$ grows:

| $x$ | $\ln x$ | $\sqrt{x}$ | $e^{0.1 x}$ |
|---|---|---|---|
| $10$ | $2.30$ | $3.16$ | $2.72$ |
| $100$ | $4.61$ | $10.0$ | $22,026$ |
| $1,000$ | $6.91$ | $31.62$ | $2.69 \times 10^{43}$ |

Answer the following $3$ exploratory questions:
1. At $x = 10$, $\sqrt{x}$ is still larger than $e^{0.1 x}$, but how does the growth ranking change at $x = 100$ and $x = 1,000$?
2. If we evaluate $\lim_{x\to\infty}\dfrac{\ln x}{\sqrt{x}}$ by differentiating numerator and denominator, what limit do we get?
3. For $\lim_{x\to 0}\dfrac{x + 1}{x + 2}$, can we differentiate top and bottom to get $\dfrac{1}{1} = 1$? Why or why not?

<details markdown="1">
<summary>Experiment analysis</summary>

1. Initially for small $x$, $\sqrt{x}$ exceeds $e^{0.1x}$, but the exponential explodes and leaves both powers and logarithms far behind once $x \ge 100$.
2. $\lim_{x\to\infty}\dfrac{1/x}{1/(2\sqrt{x})} = \lim_{x\to\infty}\dfrac{2}{\sqrt{x}} = 0$: every positive power eventually beats $\ln x$.
3. **No!** The true limit is $\dfrac{1}{2}$. Because $\dfrac{x+1}{x+2}$ is **not an indeterminate form** $\tfrac{0}{0}$ or $\tfrac{\infty}{\infty}$ at $x = 0$, L'Hôpital's rule must not be applied.

</details>
</div>

## 4. Formal Theorem and Reduction Table

<div class="textbook-theorem" markdown="1">
**Theorem 1 (L'Hôpital's Rule).** Let $f, g$ be differentiable on an open interval around $a$ (except possibly at $a$ itself) with $g'(x) \ne 0$ there. Suppose $\lim_{x\to a}f(x) = \lim_{x\to a}g(x) = 0$, or both tend to $\pm\infty$. If $\lim_{x\to a}\dfrac{f'(x)}{g'(x)} = L$ (finite or $\pm\infty$), then:

$$\lim_{x\to a}\frac{f(x)}{g(x)} = L.$$

The result also holds for one-sided limits ($x \to a^+$, $x \to a^-$) and for $x \to \pm\infty$.
</div>

Five other indeterminate forms can all be reduced to $\dfrac{0}{0}$ or $\dfrac{\infty}{\infty}$ via algebraic manipulation or logarithms:

| Indeterminate form | Reduction to $\tfrac{0}{0}$ or $\tfrac{\infty}{\infty}$ |
|---|---|
| $0\cdot\infty$ | Write $fg = \dfrac{f}{1/g}$ or $\dfrac{g}{1/f}$ |
| $\infty - \infty$ | Combine over a common denominator or multiply by the conjugate |
| $1^\infty$, $0^0$, $\infty^0$ | Write $f^g = e^{g\ln f}$, then find the limit of $g\ln f$ (form $0\cdot\infty$) |

## 5. Proofs and Mathematical Essence

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1 ($\tfrac{0}{0}$ form, $x \to a^+$, finite $L$).** Set $f(a) = g(a) = 0$; then $f, g$ are continuous on $[a, x]$ for $x > a$ sufficiently close to $a$. By Cauchy's mean value theorem (lesson 02_05), there exists $c \in (a, x)$ such that:

$$\frac{f(x)}{g(x)} = \frac{f(x) - f(a)}{g(x) - g(a)} = \frac{f'(c)}{g'(c)}.$$

As $x \to a^+$, $c$ is squeezed between $a$ and $x$, so $c \to a^+$ and the right-hand side tends to $L$. The left-hand limit $x \to a^-$ is completely analogous.
</div>

<div class="textbook-example" markdown="1">
**Example 1 ($\tfrac{0}{0}$ form — check the hypotheses at every step).**

- $\lim_{x\to 0}\dfrac{e^x - 1 - x}{x^2} = \lim_{x\to 0}\dfrac{e^x - 1}{2x} = \lim_{x\to 0}\dfrac{e^x}{2} = \dfrac{1}{2}$. The rule is applied twice; before each step we verify that the form is still $\tfrac{0}{0}$.
- $\lim_{x\to 0}\dfrac{x - \sin x}{x^3} = \lim_{x\to 0}\dfrac{1 - \cos x}{3x^2} = \lim_{x\to 0}\dfrac{\sin x}{6x} = \dfrac{1}{6}$. Matches exercise 5 of lesson 01_04.
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($\tfrac{\infty}{\infty}$ form: Growth hierarchy).**

- $\lim_{x\to\infty}\dfrac{x^2}{e^x} = \lim_{x\to\infty}\dfrac{2x}{e^x} = \lim_{x\to\infty}\dfrac{2}{e^x} = 0$. In general, $\dfrac{x^n}{e^x} \to 0$ for every $n$.
- $\lim_{x\to\infty}\dfrac{\ln x}{x^a} = \lim_{x\to\infty}\dfrac{1/x}{ax^{a-1}} = \lim_{x\to\infty}\dfrac{1}{ax^a} = 0$ for every $a > 0$.

Thus as $x \to \infty$, we have the growth hierarchy $\ln x \ll x^a \ll e^x$ (every positive power beats the logarithm, and the exponential beats every power).
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Other indeterminate forms).**

- **$0\cdot\infty$:** $\lim_{x\to 0^+} x\ln x = \lim_{x\to 0^+}\dfrac{\ln x}{1/x} = \lim_{x\to 0^+}\dfrac{1/x}{-1/x^2} = \lim_{x\to 0^+}(-x) = 0$.
- **$0^0$:** $\lim_{x\to 0^+} x^x = e^{\lim_{x\to 0^+} x\ln x} = e^0 = 1$. Numerical check at $x = 0.01$: $0.01^{0.01} \approx 0.955$.
- **$\infty - \infty$:** $\lim_{x\to 0}\left(\dfrac{1}{x} - \dfrac{1}{\sin x}\right) = \lim_{x\to 0}\dfrac{\sin x - x}{x\sin x} = \lim_{x\to 0}\dfrac{\cos x - 1}{\sin x + x\cos x} = \lim_{x\to 0}\dfrac{-\sin x}{2\cos x - x\sin x} = 0$.
- **$1^\infty$:** $\lim_{x\to 0}(1 + 2x)^{1/x}$. Taking $\ln$ of the expression: $\dfrac{\ln(1+2x)}{x} \to \lim_{x\to 0}\dfrac{2/(1+2x)}{1} = 2$, so the limit is $e^2$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Caution — When does L'Hôpital's rule NOT apply?**

1. **Must be an indeterminate form ($\tfrac{0}{0}$ or $\tfrac{\infty}{\infty}$):** $\lim_{x\to 0}\dfrac{x+1}{x+2} = \dfrac{1}{2}$, whereas differentiating top and bottom gives $1$, which is completely wrong.
2. **$\lim f'/g'$ may fail to exist even when $\lim f/g$ exists:** $\lim_{x\to\infty}\dfrac{x + \sin x}{x} = 1$ (divide numerator and denominator by $x$), yet $\dfrac{1 + \cos x}{1}$ oscillates forever. L'Hôpital's rule is only a **sufficient** condition, not a necessary one.
3. **Circular reasoning:** Applying L'Hôpital's rule to $\lim_{x\to 0}\dfrac{\sin x}{x}$ requires knowing $(\sin x)' = \cos x$, whose proof in lesson 02_02 relies on $\lim_{h\to 0}\dfrac{\sin h}{h} = 1$! For the standard limits, use the direct proofs in lesson 01_04.
</div>

## 6. Applications

### Group A – Physics: The Classical Limit of Relativity

Return to the opening problem with $u = \dfrac{v^2}{c^2} \to 0$. The ratio between relativistic kinetic energy and Newtonian kinetic energy is:

$$\lim_{u\to 0}\frac{K}{\tfrac{1}{2}mv^2} = \lim_{u\to 0}\frac{(1 - u)^{-1/2} - 1}{u/2}.$$

This has the $\tfrac{0}{0}$ form. Applying L'Hôpital's rule with respect to $u$:

$$\lim_{u\to 0}\frac{\tfrac{1}{2}(1 - u)^{-3/2}}{1/2} = 1.$$

Thus $K \approx \tfrac{1}{2}mv^2$ when $v \ll c$. For a satellite orbiting at $8\text{ km/s}$, $u \approx 7\cdot 10^{-10}$, so the two formulas agree to $9$ decimal places.

### Group B – Computer Science: Algorithm Complexity

From the growth hierarchy in Example 2: $\dfrac{n\log n}{n^2} = \dfrac{\log n}{n} \to 0$, so an $O(n\log n)$ sorting algorithm (like Merge Sort) **eventually** outperforms an $O(n^2)$ algorithm (like Bubble Sort). However, *"eventually"* can be very far out: $x^{0.1}$ overtakes $\ln x$ only for $x > 3.4\cdot 10^{15}$; at $x = 10^6$, we still have $\ln x \approx 13.8 > x^{0.1} \approx 3.98$. Limits describe asymptotic behavior for very large input sizes.

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**, followed by a Demidovich synthesis problem set for Chapter 2.

**Tier 1 – Computational.**

1. Compute $\lim_{x\to 0}\dfrac{\tan x - x}{x^3}$.
2. Compute $\lim_{x\to\infty}\dfrac{\ln(x^2 + 1)}{x}$.

<details markdown="1">
<summary>Answers (Tier 1)</summary>

1. $\dfrac{1/\cos^2 x - 1}{3x^2} = \dfrac{\tan^2 x}{3x^2} \to \dfrac{1}{3}$.
2. $\dfrac{2x/(x^2 + 1)}{1} \to 0$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\lim_{x\to 0^+} x^{\sin x}$.
4. Compute $\lim_{x\to 1}\left(\dfrac{x}{x - 1} - \dfrac{1}{\ln x}\right)$.
{: start="3"}

<details markdown="1">
<summary>Answers (Tier 2)</summary>

3. $\sin x\ln x \sim x\ln x \to 0$, so the limit is $e^0 = 1$.
4. Common denominator: $\dfrac{x\ln x - x + 1}{(x - 1)\ln x}$. L'Hôpital twice: $\dfrac{\ln x}{\ln x + 1 - 1/x} \to \dfrac{1/x}{1/x + 1/x^2} \to \dfrac{1}{2}$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Compute $\lim_{x\to 0}\left(\dfrac{\sin x}{x}\right)^{1/x^2}$.
6. Prove L'Hôpital's rule for $x \to \infty$ ($\tfrac{0}{0}$ form) by substituting $x = \dfrac{1}{t}$.
{: start="5"}

<details markdown="1">
<summary>Hints (Tier 3)</summary>

5. The $\ln$ of the expression is $\dfrac{\ln(\sin x/x)}{x^2}$. Use $\ln(1 + u) \sim u$ with $u = \dfrac{\sin x}{x} - 1 \sim -\dfrac{x^2}{6}$: this gives $-\dfrac{1}{6}$, so the limit is $e^{-1/6} \approx 0.846$.
6. Set $F(t) = f(1/t)$ and $G(t) = g(1/t)$ as $t \to 0^+$. Then $\dfrac{F'(t)}{G'(t)} = \dfrac{-f'(1/t)/t^2}{-g'(1/t)/t^2} = \dfrac{f'(x)}{g'(x)}$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Critical thinking)* A student evaluates $\lim_{x\to\infty}\dfrac{x - \sin x}{x + \sin x}$ by L'Hôpital's rule to get $\lim_{x\to\infty}\dfrac{1 - \cos x}{1 + \cos x}$ and concludes *"the limit does not exist because $\cos x$ oscillates."* Where did the student go wrong, and what is the true limit?
8. *(Choosing a method)* To evaluate $\lim_{x\to 0}\dfrac{x - \sin x}{x^3}$, one can apply L'Hôpital's rule 2–3 times or use the approximation $\sin x \approx x - \dfrac{x^3}{6}$ (Taylor expansion in Chapter 8). Which method is faster for $\lim_{x\to 0}\dfrac{\sin(x^2) - x^2\cos x}{x^6}$?
{: start="7"}

<details markdown="1">
<summary>Hints (Tier 4)</summary>

7. The error is forgetting that L'Hôpital's rule is only a **sufficient condition**: when $\lim f'/g'$ fails to exist, we cannot conclude that $\lim f/g$ fails to exist. Dividing numerator and denominator by $x$ gives $\dfrac{1 - \tfrac{\sin x}{x}}{1 + \tfrac{\sin x}{x}} \xrightarrow{x\to\infty} \dfrac{1 - 0}{1 + 0} = 1$.
8. With a high-degree denominator like $x^6$, L'Hôpital's rule requires differentiating up to $6$ times (very error-prone); by contrast, Taylor expansion (Chapter 8) simply substitutes $\sin(x^2) = x^2 - \tfrac{x^6}{6} + \dots$ and $x^2\cos x = x^2(1 - \tfrac{x^2}{2} + \tfrac{x^4}{24} - \dots)$ to read off the limit in a single line!
{: start="7"}

</details>

**Tier 5 – Exploratory & Extensions.**

9. *(Further reading)* Look up how the **Stolz–Cesàro theorem** plays the exact discrete analog of L'Hôpital's rule for **sequences**, $\lim_{n\to\infty}\dfrac{a_n}{b_n} = \lim_{n\to\infty}\dfrac{a_{n+1} - a_n}{b_{n+1} - b_n}$ (very useful for limits of partial sums in Chapter 7).
{: start="9"}

## Demidovich Problem Set (Chapter 2)

A selection of $10$ Differential Calculus problems from Demidovich (Ch. 2, Sec. 1–9):

1. Differentiate $y = \ln\left(x + \sqrt{x^2 + a^2}\right)$.
2. Use logarithmic differentiation to differentiate $y = x^{\sin x}$ ($x > 0$).
3. Compute $y'_x$ for the implicit function $x^3 + y^3 - 3axy = 0$ (folium of Descartes).
4. Compute $y'_x$ and $y''_{xx}$ for the cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$.
5. Find the angle of intersection at the origin between the curves $y = \tan x$ and $y = 2x$.
6. Use Leibniz's formula to compute $(x^2 e^{2x})^{(n)}$.
7. Approximate $\sqrt[3]{1.03}$ using a first-order differential.
8. Verify Rolle's theorem for $f(x) = (x - 1)(x - 2)(x - 3)$ on $[1, 3]$.
9. Use L'Hôpital's rule to evaluate $\lim_{x\to 0}\dfrac{e^x - e^{-x} - 2x}{x - \sin x}$.
10. Use L'Hôpital's rule to evaluate $\lim_{x\to 0^+} x^x$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 2)</summary>

1. $y' = \dfrac{1}{\sqrt{x^2 + a^2}}$.
2. $\ln y = \sin x\ln x \implies y' = x^{\sin x}\left(\cos x\ln x + \dfrac{\sin x}{x}\right)$.
3. $3x^2 + 3y^2 y' - 3a(y + xy') = 0 \implies y' = \dfrac{ay - x^2}{y^2 - ax}$.
4. $y'_x = \dfrac{\sin t}{1 - \cos t} = \cot\dfrac{t}{2}$; $y''_{xx} = -\dfrac{1}{4a\sin^4(t/2)}$.
5. $k_1 = 1, k_2 = 2 \implies \tan\theta = \left\lvert\dfrac{2-1}{1+2}\right\rvert = \dfrac{1}{3}$.
6. $2^n e^{2x}\left(x^2 + nx + \dfrac{n(n-1)}{4}\right)$.
7. $1 + \tfrac{0.03}{3} = 1.01$.
8. $f'(x) = 3x^2 - 12x + 11 = 0 \implies x = 2 \pm \tfrac{\sqrt{3}}{3} \in (1, 3)$.
9. L'Hôpital 3 times: $\lim_{x\to 0}\dfrac{e^x + e^{-x}}{\cos x} = 2$.
10. $\lim_{x\to 0^+} x\ln x = \lim_{x\to 0^+}\dfrac{\ln x}{1/x} = 0 \implies x^x \to e^0 = 1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Essence of L'Hôpital's rule:** For $\tfrac{0}{0}$ or $\tfrac{\infty}{\infty}$ forms, the ratio $\dfrac{f}{g}$ near $a$ is governed by the ratio of rates of change $\dfrac{f'}{g'}$ (proved via Cauchy's mean value theorem).
- **Reducing other forms:** $0\cdot\infty \to$ quotient; $\infty - \infty \to$ common denominator/conjugate; $1^\infty, 0^0, \infty^0 \to e^{g\ln f}$.
- **Growth hierarchy ($x \to \infty$):** $\ln x \ll x^a \ll e^x$ ($a > 0$).
- **Three safety rules:** Always verify the indeterminate form before each differentiation; remember L'Hôpital is only a sufficient condition; never use it to prove the basic limits that build the derivative table.
</div>
