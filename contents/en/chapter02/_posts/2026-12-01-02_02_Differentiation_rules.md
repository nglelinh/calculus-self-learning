---
layout: post
title: "Differentiation rules"
chapter: '02'
order: 2
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Sum, product, quotient and chain rules; derivatives of x^n, sin, cos, e^x; a table of derivatives of elementary functions; the derivative of the sigmoid and backpropagation."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain *why* $(fg)'$ does not equal $f'g'$ and how the multiplicative chain mechanism of the chain rule works;
- prove the product rule, the chain rule, and the derivatives $(\sin x)' = \cos x$ and $(e^x)' = e^x$;
- differentiate any elementary function fluently using the derivative table and the four basic rules;
- recognize the chain rule as the mathematical foundation of backpropagation in neural networks.

</div>

## 1. Opening Problem: Why Can't We Always Use the Definition?

In the previous lesson, even differentiating $\sqrt{x}$ or $\dfrac{1}{x}$ directly from $\lim_{h\to 0}\dfrac{f(x+h)-f(x)}{h}$ required conjugating or finding common denominators. Now imagine differentiating a more complex composite function, such as a damped oscillation:

$$f(x) = e^{-x^2/2}\sin(3x),$$

or the loss function of a neural network consisting of millions of nested operations. Forming a difference quotient and canceling $h$ from scratch every time would be completely infeasible.

Calculus solves this with a **"divide and conquer"** strategy:
1. Memorize the derivatives of a small set of **basic building blocks** ($x^n$, $\sin x$, $\cos x$, $e^x$).
2. Establish **four combination rules** (sum, product, quotient, and chain) to automatically deduce the derivative of any complex function built from those blocks.

This is also the exact principle behind automatic differentiation libraries such as PyTorch and JAX.

## 2. Geometric Intuition and Mechanics of the Rules

![Chain rule as coupled stretch factors]({{ site.baseurl }}/img/chapter02/02_02_chain_rule_gears.svg)
*Chain rule: a small change $\Delta x$ is scaled sequentially by $g'(x)$ and $f'(u)$.*

Before writing down the formulas, let us visualize the mechanics behind the two rules that most often cause confusion:

1. **Product rule — Expanding rectangle area:** Consider a rectangle whose side lengths vary as $f(x)$ and $g(x)$, with area $S = f(x)g(x)$. When $x$ increases by a small amount $dx$, side $f$ grows by $df$ and side $g$ grows by $dg$. The added area consists of three pieces:
   - a vertical strip of area $g\,df$,
   - a horizontal strip of area $f\,dg$,
   - a tiny corner square of area $df\,dg$ (a second-order infinitesimal that vanishes upon dividing by $dx$ and taking the limit).
   Hence the rate of change of the area is not $f'g'$, but $f'g + fg'$.
2. **Chain rule — Coupled gears:** Suppose gear $x$ turns an intermediate gear $u = g(x)$ at $2$ times its speed ($\frac{du}{dx} = 2$), and gear $u$ drives the final gear $y = f(u)$ at $3$ times its speed ($\frac{dy}{du} = 3$). Then $y$ turns $3 \times 2 = 6$ times as fast as $x$: rates of change **multiply**!
3. **Derivative of $\sin t$ — Circular motion:** A point moves around the unit circle with coordinates $(\cos t, \sin t)$ at unit angular speed $1\text{ rad/s}$. Its velocity vector is tangent to the circle and has magnitude $1$; its vertical component equals $\cos t$, so $(\sin t)' = \cos t$.

{% include reel.html src="why-sin-prime-is-cos.mp4" caption="Why the derivative of sin is cos: the velocity of a point in uniform circular motion; its vertical part is cos t; why sin t / t → 1 (and why radians are needed), acceleration giving (sin t)'' = −sin t, the π/2 phase shift with four derivatives returning to sin, and a point running twice as fast giving (sin 2t)' = 2 cos 2t (silent video, about 3 minutes 11 seconds)." %}

## 3. Discovering Patterns Through Numerical Examples

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider $f(x) = x^2$ and $g(x) = x^3$. We know $f'(x) = 2x$ and $g'(x) = 3x^2$. At $x = 2$:
- $f(2) = 4$, $f'(2) = 4$.
- $g(2) = 8$, $g'(2) = 12$.

Now examine the product $P(x) = f(x)g(x) = x^5$ and the composition $C(x) = g(f(x)) = (x^2)^3 = x^6$. Compare the true derivative at $x = 2$ against naive guesses:

| Function | Simplified form | True derivative at $x = 2$ | Naive guess |
|---|---|---|---|
| $P(x) = f(x)g(x)$ | $x^5$ | $5\cdot 2^4 = 80$ | $f'(2)g'(2) = 4\cdot 12 = 48$ (Wrong!) |
| $C(x) = g(f(x))$ | $x^6$ | $6\cdot 2^5 = 192$ | $g'(2) = 12$ or $g'(f(2)) = 3\cdot 4^2 = 48$ (Wrong!) |

Answer the following $3$ exploratory questions:
1. For $P(2)$, compute $f'(2)g(2) + f(2)g'(2)$ and compare with $80$.
2. For $C(2)$, compute $g'(f(2)) \cdot f'(2)$ and compare with $192$.
3. Why is $g'(f(2))$ alone not enough, and why must we multiply by $f'(2)$?

<details markdown="1">
<summary>Experiment analysis</summary>

1. $f'(2)g(2) + f(2)g'(2) = 4\cdot 8 + 4\cdot 12 = 32 + 48 = 80$ — an exact match!
2. $g'(f(2))\cdot f'(2) = 48 \cdot 4 = 192$ — an exact match!
3. Because $g'$ measures how sensitive $g$ is to the intermediate variable $u = f(x)$, without accounting for the fact that $u$ itself is changing at rate $f'(x)$ as $x$ varies.

</details>
</div>

## 4. Formal Theorems and Table of Basic Derivatives

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Sum, product, and quotient rules).** If $f, g$ are differentiable at $x$, then:

1. **Linearity:** $(f \pm g)' = f' \pm g'$ and $(cf)' = cf'$ ($c$ constant).
2. **Product rule:** $(fg)' = f'g + fg'$.
3. **Quotient rule:** $\left(\dfrac{f}{g}\right)' = \dfrac{f'g - fg'}{g^2}$ whenever $g(x) \ne 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Chain rule).** If $g$ is differentiable at $x$ and $f$ is differentiable at $g(x)$, then the composite function $f \circ g$ is differentiable at $x$ and:

$$(f \circ g)'(x) = f'(g(x))\,g'(x).$$

In Leibniz notation with $y = f(u)$ and $u = g(x)$: $\dfrac{dy}{dx} = \dfrac{dy}{du}\cdot\dfrac{du}{dx}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Derivatives of basic functions).**

$$(\sin x)' = \cos x, \qquad (\cos x)' = -\sin x, \qquad (e^x)' = e^x, \qquad (x^n)' = nx^{n-1} \text{ ($n \in \mathbb{Z}^+$)}.$$
</div>

Summary table of derivatives of common elementary functions (inverse functions and general powers will be proved in lesson 02_03):

| $f(x)$ | $f'(x)$ | $f(x)$ | $f'(x)$ |
|---|---|---|---|
| $x^\alpha$ | $\alpha x^{\alpha-1}$ | $\ln x$ | $\dfrac{1}{x}$ |
| $e^x$ | $e^x$ | $a^x$ | $a^x\ln a$ |
| $\sin x$ | $\cos x$ | $\cos x$ | $-\sin x$ |
| $\tan x$ | $\dfrac{1}{\cos^2 x}$ | $\arctan x$ | $\dfrac{1}{1+x^2}$ |
| $\arcsin x$ | $\dfrac{1}{\sqrt{1-x^2}}$ | $\arccos x$ | $-\dfrac{1}{\sqrt{1-x^2}}$ |

## 5. Proofs and Mathematical Essence

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1 (Product rule).** Add and subtract $f(x+h)g(x)$ in the numerator to separate the variation of each factor:

$$\frac{f(x+h)g(x+h) - f(x)g(x)}{h} = f(x+h)\frac{g(x+h) - g(x)}{h} + g(x)\frac{f(x+h) - f(x)}{h}.$$

As $h \to 0$: since $f$ is differentiable at $x$, it is continuous at $x$ (Theorem 1 of lesson 02_01), so $f(x+h) \to f(x)$; the two difference quotients tend to $g'(x)$ and $f'(x)$. Thus the limit is $f(x)g'(x) + g(x)f'(x)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2 (Chain rule).** Set $b = g(x)$ and define an auxiliary function:

$$\varphi(k) = \begin{cases} \dfrac{f(b+k) - f(b)}{k}, & k \ne 0, \\ f'(b), & k = 0. \end{cases}$$

Then $\varphi$ is continuous at $0$ and the identity $f(b+k) - f(b) = \varphi(k)\,k$ holds for *all* $k$, including $k = 0$. Setting $k = g(x+h) - g(x)$ gives:

$$\frac{f(g(x+h)) - f(g(x))}{h} = \varphi(k)\cdot\frac{g(x+h) - g(x)}{h}.$$

As $h \to 0$, $k \to 0$ (since $g$ is continuous), so $\varphi(k) \to \varphi(0) = f'(b)$, while the second factor tends to $g'(x)$.
</div>

**A subtle point to remember:** Why do we need the auxiliary function $\varphi(k)$ instead of immediately writing $\dfrac{f(g(x+h)) - f(g(x))}{g(x+h) - g(x)}\cdot\dfrac{g(x+h) - g(x)}{h}$? Because even when $h \ne 0$, the difference $g(x+h) - g(x)$ can still equal $0$ (for example, if $g$ is constant, or oscillates across $g(x)$ infinitely often near $x$). The helper $\varphi$ patches that division-by-zero gap.

<div class="textbook-proof" markdown="1">
**Proof of Theorem 3.** Use the trigonometric addition formula for $\sin$:

$$\frac{\sin(x+h) - \sin x}{h} = \sin x\cdot\frac{\cos h - 1}{h} + \cos x\cdot\frac{\sin h}{h} \xrightarrow{h\to 0} \sin x\cdot 0 + \cos x\cdot 1 = \cos x.$$

Here $\dfrac{\cos h - 1}{h} = -h\cdot\dfrac{1 - \cos h}{h^2} \to 0\cdot\tfrac{1}{2} = 0$ and $\dfrac{\sin h}{h} \to 1$ (lesson 01_04). The proof for $\cos x$ is analogous. For $e^x$: $\dfrac{e^{x+h} - e^x}{h} = e^x\dfrac{e^h - 1}{h} \to e^x\cdot 1 = e^x$. For $x^n$: induct using the product rule, $(x^{n+1})' = (x\cdot x^n)' = x^n + x\cdot nx^{n-1} = (n+1)x^n$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Product and quotient rules).**

- $(x^2\sin x)' = 2x\sin x + x^2\cos x$.
- $\left(\dfrac{x}{x^2+1}\right)' = \dfrac{(x^2+1) - x\cdot 2x}{(x^2+1)^2} = \dfrac{1 - x^2}{(x^2+1)^2}$. The derivative vanishes at $x = \pm 1$, where the graph attains its maximum and minimum (Chapter 3).
- $(\tan x)' = \left(\dfrac{\sin x}{\cos x}\right)' = \dfrac{\cos^2 x + \sin^2 x}{\cos^2 x} = \dfrac{1}{\cos^2 x}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Chain rule — Peeling from the outside in).**

- $\big((3x+1)^5\big)' = 5(3x+1)^4\cdot 3 = 15(3x+1)^4$.
- $\big(\sin(x^2)\big)' = \cos(x^2)\cdot 2x$.
- $\big(e^{-x^2/2}\sin 3x\big)' = -x\,e^{-x^2/2}\sin 3x + 3e^{-x^2/2}\cos 3x$.
- $\left(\sqrt{1 + \cos^2 x}\right)' = \dfrac{1}{2\sqrt{1 + \cos^2 x}}\cdot 2\cos x\cdot(-\sin x) = -\dfrac{\sin x\cos x}{\sqrt{1 + \cos^2 x}}$.
</div>

## 6. Applications

From these differentiation rules, we can directly analyze dynamical systems in physics and the learning mechanism of neural networks.

### Group A – Physics: Simple Harmonic Motion

An object oscillates according to $s(t) = 5\sin 2t$ (cm). Applying the chain rule twice:
- Velocity: $v(t) = s'(t) = 10\cos 2t$ (cm/s).
- Acceleration: $a(t) = v'(t) = -20\sin 2t = -4s(t)$ (cm/s²).

Acceleration is proportional to displacement with opposite sign: this is the defining equation of **simple harmonic motion**, $s'' = -\omega^2 s$, with angular frequency $\omega = 2\text{ rad/s}$.

### Group B – Machine Learning: Derivative of Sigmoid and Backpropagation

In machine learning, the logistic sigmoid activation function $\sigma(x) = (1 + e^{-x})^{-1}$ maps any real input into $(0, 1)$. By the chain rule:

$$\sigma'(x) = \frac{e^{-x}}{(1 + e^{-x})^2} = \frac{1}{1 + e^{-x}}\cdot\frac{e^{-x}}{1 + e^{-x}} = \sigma(x)\big(1 - \sigma(x)\big).$$

At $x = 0$: $\sigma(0) = \tfrac{1}{2}$ and $\sigma'(0) = \tfrac{1}{4}$. A single neuron $y = \sigma(wx + b)$ has weight derivative $\dfrac{\partial y}{\partial w} = \sigma'(wx + b)\cdot x$ — the chain rule in action! A deep neural network is a composition of dozens of nested layers, and **backpropagation** is simply the systematic application of the chain rule from the output layer back to the input layer, caching intermediate products to avoid redundant computation.

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**, followed by a Demidovich-style synthesis set.

**Tier 1 – Computational.**

1. Differentiate $x^3e^x$ and $\dfrac{x^2-1}{x^2+1}$.
2. Differentiate $\cos(5x-2)$ and $(1-x^2)^{10}$.

<details markdown="1">
<summary>Answers (Tier 1)</summary>

1. $(3x^2+x^3)e^x$; $\dfrac{4x}{(x^2+1)^2}$.
2. $-5\sin(5x-2)$; $-20x(1-x^2)^9$.

</details>

**Tier 2 – Conceptual.**

3. Differentiate $e^{\sin x}\cos x$ and $\ln(x^2+1)$ (using $(\ln u)' = \dfrac{u'}{u}$).
4. Find all points on the graph of $y = x^3 - 3x$ where the tangent line is horizontal.
{: start="3"}

<details markdown="1">
<summary>Answers (Tier 2)</summary>

3. $e^{\sin x}(\cos^2 x - \sin x)$; $\dfrac{2x}{x^2+1}$.
4. $3x^2 - 3 = 0$, $x = \pm 1$: the points $(1, -2)$ and $(-1, 2)$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Derive the quotient rule from the product rule and $(1/g)' = -g'/g^2$.
6. Let $\tanh x = \dfrac{\sinh x}{\cosh x}$. Prove that $(\tanh x)' = 1 - \tanh^2 x$ and explain why the $\tanh$ activation "saturates" (its gradient approaches $0$) when $\lvert x\rvert$ is large.
{: start="5"}

<details markdown="1">
<summary>Hints (Tier 3)</summary>

5. $(1/g)'$: compose $u \mapsto 1/u$ with $g$ via the chain rule. Then $\left(f\cdot\tfrac{1}{g}\right)' = \tfrac{f'}{g} - \tfrac{fg'}{g^2} = \dfrac{f'g - fg'}{g^2}$.
6. Apply the quotient rule using $(\sinh x)' = \cosh x$, $(\cosh x)' = \sinh x$, and $\cosh^2 x - \sinh^2 x = 1$. When $\lvert x\rvert$ is large, $\tanh x \to \pm 1$, so $1 - \tanh^2 x \to 0$ (the vanishing gradient phenomenon).
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Choosing a method)* To differentiate $y = \dfrac{1}{(2x+1)^3}$, we could use the quotient rule or rewrite it as $(2x+1)^{-3}$ and use the chain rule. Which approach is shorter, and why does recognizing a composition reduce algebraic mistakes?
8. *(Critical thinking)* A student writes $\big(\sin(x^2)\big)' = \cos(2x)$. Identify the error in this reasoning and explain the difference between $f'(g(x))$ and $f'(g'(x))$.
{: start="7"}

<details markdown="1">
<summary>Hints (Tier 4)</summary>

7. Rewriting as $(2x+1)^{-3}$ and applying the chain rule immediately gives $-3(2x+1)^{-4}\cdot 2 = -\dfrac{6}{(2x+1)^4}$, avoiding expanding $(2x+1)^3$ and canceling factors from a degree-$6$ denominator as in the quotient rule.
8. The student substituted $g'(x)$ *inside* $f'$ instead of keeping $g(x)$ inside and *multiplying* by $g'(x)$ outside. The correct derivative is $\cos(x^2)\cdot 2x$.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extensions.**

9. *(Further reading)* Explore how **forward-mode automatic differentiation** uses **dual numbers** $a + b\varepsilon$ with $\varepsilon^2 = 0$ to compute both $f(a)$ and $f'(a)$ simultaneously in a single evaluation pass (for instance, $(x + \varepsilon)^2 = x^2 + 2x\varepsilon$).
{: start="9"}

**Synthesis (Demidovich style).**

7. Differentiate and simplify: $y = \dfrac{\sin x - x\cos x}{\cos x + x\sin x}$.
8. Differentiate $y = \ln\left(x + \sqrt{x^2 + a^2}\right)$ ($a \ne 0$).
9. Differentiate and simplify: $y = \ln\left(\tan\dfrac{x}{2}\right)$ for $x \in (0, \pi)$.
10. Find the points on $y = \dfrac{x - 1}{x + 1}$ where the tangent line is parallel to $x - 2y + 5 = 0$.
11. Differentiate and simplify: $y = \arctan(\tanh x)$.
12. Let $f(x) = (x - 1)(x - 2)\cdots(x - n)$. Compute $f'(1)$ and $f'(n)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Numerator derivative is $x\sin x$, denominator derivative is $x\cos x$. Thus $y' = \dfrac{x\sin x(\cos x + x\sin x) - x\cos x(\sin x - x\cos x)}{(\cos x + x\sin x)^2} = \dfrac{x^2}{(\cos x + x\sin x)^2}$.
8. $y' = \dfrac{1 + \tfrac{x}{\sqrt{x^2 + a^2}}}{x + \sqrt{x^2 + a^2}} = \dfrac{1}{\sqrt{x^2 + a^2}}$.
9. $y' = \dfrac{1}{\tan(x/2)} \cdot \dfrac{1}{2\cos^2(x/2)} = \dfrac{1}{2\sin(x/2)\cos(x/2)} = \dfrac{1}{\sin x}$.
10. The line has slope $\tfrac{1}{2}$. Solving $\dfrac{2}{(x+1)^2} = \dfrac{1}{2}$ yields $x = 1$ or $x = -3$: the points $(1, 0)$ and $(-3, 2)$.
11. $y' = \dfrac{1}{1 + \tanh^2 x} \cdot \dfrac{1}{\cosh^2 x} = \dfrac{1}{\cosh^2 x + \sinh^2 x} = \dfrac{1}{\cosh 2x}$.
12. By the generalized product rule, every term containing $(x-1)$ vanishes at $x = 1$, so $f'(1) = (1-2)(1-3)\cdots(1-n) = (-1)^{n-1}(n-1)!$. Similarly, $f'(n) = (n-1)!$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Four combination rules:** $(fg)' = f'g + fg'$, $\left(\dfrac{f}{g}\right)' = \dfrac{f'g - fg'}{g^2}$, and the chain rule $(f\circ g)' = f'(g)\,g'$.
- **Roots of the building blocks:** $(\sin x)' = \cos x$ and $(e^x)' = e^x$ follow directly from the standard limits $\tfrac{\sin h}{h} \to 1$ and $\tfrac{e^h - 1}{h} \to 1$.
- **Layer-peeling strategy:** Differentiate composite functions from the outermost layer inward, using the table on each layer and multiplying the results.
- **Machine learning application:** $\sigma' = \sigma(1 - \sigma)$; backpropagation is the chain rule applied systematically.
</div>
