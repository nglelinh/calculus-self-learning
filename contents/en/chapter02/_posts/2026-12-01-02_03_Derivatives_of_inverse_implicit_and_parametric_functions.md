---
layout: post
title: "Derivatives of inverse, implicit and parametric functions"
chapter: '02'
order: 3
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "The inverse function rule, derivatives of ln, arcsin and arctan; implicit differentiation; parametric curves; logarithmic differentiation and elasticity."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain the geometric intuition (*reflection across $y = x$*) behind the inverse function derivative formula $(f^{-1})'(y) = \dfrac{1}{f'(x)}$;
- derive the derivatives of $\ln x$, $\arcsin x$, $\arctan x$, $a^x$, and $x^\alpha$ using inverse functions;
- compute $y'$ when $y$ is defined implicitly by an equation $F(x, y) = 0$ or parametrically by $x = x(t)$, $y = y(t)$;
- apply logarithmic differentiation to functions of the form $u(x)^{v(x)}$ and compute price elasticity of demand in economics.

</div>

## 1. Opening Problem: When $y$ Does Not Stand Alone on the Left

Up to the previous lesson, every differentiation rule assumed we had an explicit formula $y = f(x)$. In practice, however, most curves and natural models are not written that neatly:

1. **Circles and implicit curves:** The equation $x^2 + y^2 = 25$ (or the folium of Descartes $x^3 + y^3 = 6xy$) does not define a single function $y = f(x)$, yet at the point $(3, 4)$ on the circle there is clearly a tangent line.
2. **Parametric motion:** The trajectory of a projectile is naturally described in terms of time $t$: $x = x(t)$, $y = y(t)$. How do we find the slope of the path $\dfrac{dy}{dx}$ without eliminating $t$?
3. **Inverse functions and generalized exponentials:** The functions $\ln x$, $\arcsin x$, and $\arctan x$ are defined by *inverting* $e^y$, $\sin y$, and $\tan y$; meanwhile, $y = x^x$ has the variable $x$ in both the base and the exponent.

How do we compute $\dfrac{dy}{dx}$ in all three situations? The answer turns out to rest on **a single idea**: treat $y$ (or $t$) as a function hidden inside the equation, and apply the **chain rule**.

## 2. Geometric Intuition Before Formulas

![Inverse function derivative]({{ site.baseurl }}/img/chapter02/02_03_inverse_implicit.svg)
*Reflecting $f$ across $y = x$ flips $\Delta x$ and $\Delta y$, giving $(f^{-1})'(y_0) = 1/f'(x_0)$.*

Let us visualize the geometry of all three cases:

1. **Inverse functions — Flipping across $y = x$:** The graph of $f^{-1}$ is the reflection of the graph of $f$ across the line $y = x$. Reflecting across $y = x$ swaps the horizontal and vertical coordinates ($\Delta x \leftrightarrow \Delta y$). Consequently, the slope of the new tangent line is $\dfrac{\Delta x}{\Delta y} = \dfrac{1}{\Delta y / \Delta x}$ — the **reciprocal** of the old slope! Where $f$ is steep, $f^{-1}$ is flat, and a horizontal tangent on $f$ ($f'(x) = 0$) becomes a vertical tangent on $f^{-1}$.
2. **Implicit functions — Locked onto a level curve:** The equation $F(x, y) = 0$ constrains $(x, y)$ to lie on a fixed curve. If $x$ shifts slightly, $y$ must adjust at the exact rate $\dfrac{dy}{dx}$ needed to keep $F(x, y)$ equal to $0$.
3. **Parametric curves — Ratio of two velocities:** A particle moving along $(x(t), y(t))$ has horizontal velocity $x'(t)$ and vertical velocity $y'(t)$. The slope of its path is $\dfrac{\text{vertical speed}}{\text{horizontal speed}} = \dfrac{y'(t)}{x'(t)}$.

## 3. Discovering Patterns Through Numerical Examples

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider $y = f(x) = x^3 + x$ on $\mathbb{R}$. Solving explicitly for $x$ in terms of $y$ is messy, but we know $f(1) = 2$. A table of values near $x = 1$ gives:

| $x$ | $0.9$ | $0.99$ | $1$ | $1.01$ | $1.1$ |
|---|---|---|---|---|---|
| $y = f(x)$ | $1.629$ | $1.960299$ | $2$ | $2.040301$ | $2.431$ |
| $\dfrac{\Delta y}{\Delta x}$ near $x=1$ | $3.71$ | $3.9701$ | — | $4.0301$ | $4.31$ |
| $\dfrac{\Delta x}{\Delta y}$ near $y=2$ | $0.2695$ | $0.2519$ | — | $0.2481$ | $0.2320$ |

Answer the following $3$ exploratory questions:
1. At $x = 1$, $f'(1) = 3(1)^2 + 1 = 4$. What value does $\dfrac{\Delta x}{\Delta y}$ approach as $y \to 2$?
2. Do we need an explicit formula for $f^{-1}(y)$ to compute $(f^{-1})'(2)$?
3. If $f'(x_0) = 0$ at some point (for example, $g(x) = x^3$ at $x_0 = 0$), what happens to $(g^{-1})'(0)$?

<details markdown="1">
<summary>Experiment analysis</summary>

1. $\dfrac{\Delta x}{\Delta y}$ approaches $\dfrac{1}{4} = 0.25$ (the average of $0.2519$ and $0.2481$ is $0.2500$).
2. **No!** Knowing just $f(1) = 2$ and $f'(1) = 4$ immediately gives $(f^{-1})'(2) = \dfrac{1}{f'(1)} = \dfrac{1}{4}$.
3. For $g(x) = x^3$, $g'(0) = 0$. When reflected across $y = x$, the horizontal tangent of $g$ becomes a vertical tangent of $g^{-1}(y) = \sqrt[3]{y}$ at $y = 0$, so $(g^{-1})'(0)$ does not exist (as a finite number).

</details>
</div>

## 4. Formal Theorems and Formulas

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Derivative of an inverse function).** Let $f$ be continuous and strictly monotone on an interval, and differentiable at $x$ with $f'(x) \ne 0$. Then the inverse function $f^{-1}$ is differentiable at $y = f(x)$ and:

$$(f^{-1})'(y) = \frac{1}{f'(x)} = \frac{1}{f'(f^{-1}(y))}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Derivative of a parametric curve).** Consider a curve $x = x(t)$, $y = y(t)$ where $x, y$ are differentiable with respect to $t$, $x'$ is continuous near $t$, and $x'(t) \ne 0$. Then:

$$\frac{dy}{dx} = \frac{y'(t)}{x'(t)}.$$
</div>

<div class="textbook-definition" markdown="1">
**Definition 1 (Implicit and logarithmic differentiation).**
- **Implicit differentiation:** When $y = y(x)$ is defined by $F(x, y) = 0$, differentiate both sides with respect to $x$ (applying the chain rule to every expression involving $y$) and solve for $y'$.
- **Logarithmic differentiation:** For functions of the form $y = u(x)^{v(x)}$ ($u > 0$) or complicated products/quotients, take $\ln$ of both sides to get $\ln y = v\ln u$, then differentiate with respect to $x$:
  $$\frac{y'}{y} = v'\ln u + v\frac{u'}{u}.$$
</div>

## 5. Proofs and Mathematical Essence

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Let $g = f^{-1}$; $g$ is continuous on the image interval (as the inverse of a continuous strictly monotone function). For $k \ne 0$, set $h = g(y+k) - g(y)$; since $g$ is injective, $h \ne 0$, and $h \to 0$ as $k \to 0$. Because $f(x+h) = y+k$, we have:

$$\frac{g(y+k) - g(y)}{k} = \frac{h}{f(x+h) - f(x)} = \frac{1}{\dfrac{f(x+h) - f(x)}{h}} \xrightarrow{k\to 0} \frac{1}{f'(x)}.$$
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2.** Since $x'(t) \ne 0$ and $x'$ is continuous near $t$, $x(t)$ is strictly monotone near $t$ and has an inverse $t = t(x)$. Thus $y = y(t(x))$, and by the chain rule together with Theorem 1:

$$\frac{dy}{dx} = y'(t)\cdot\frac{dt}{dx} = y'(t)\cdot\frac{1}{x'(t)}.$$
</div>

**Why are all four techniques really one?** If we write $f(f^{-1}(y)) = y$ and differentiate both sides with respect to $y$ via the chain rule, we get $f'(f^{-1}(y))\cdot(f^{-1})'(y) = 1$, immediately yielding Theorem 1. Likewise, implicit differentiation and logarithmic differentiation are simply differentiating both sides of an identity with respect to $x$ using the chain rule.

<div class="textbook-example" markdown="1">
**Example 1 (Completing the basic derivative table via inverse functions).**

- $y = \ln x$ is the inverse of $x = e^y$. Thus $(\ln x)' = \dfrac{1}{e^y} = \dfrac{1}{x}$.
- $y = \arcsin x \iff x = \sin y$ with $y \in \left(-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right)$. Thus $(\arcsin x)' = \dfrac{1}{\cos y} = \dfrac{1}{\sqrt{1-x^2}}$ (positive root since $\cos y > 0$).
- $y = \arctan x \iff x = \tan y$. Thus $(\arctan x)' = \cos^2 y = \dfrac{1}{1+\tan^2 y} = \dfrac{1}{1+x^2}$.
- For $a^x = e^{x\ln a}$: $(a^x)' = a^x\ln a$. For $x^\alpha = e^{\alpha\ln x}$ ($x > 0$): $(x^\alpha)' = x^\alpha\cdot\dfrac{\alpha}{x} = \alpha x^{\alpha-1}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Tangent to the circle $x^2 + y^2 = 25$ at $(3, 4)$).**

Differentiate both sides with respect to $x$: $2x + 2y\,y' = 0 \implies y' = -\dfrac{x}{y}$. At $(3, 4)$: $y' = -\tfrac{3}{4}$, so the tangent line is $y = 4 - \tfrac{3}{4}(x - 3)$. Geometric check: the radius from $(0, 0)$ to $(3, 4)$ has slope $\tfrac{4}{3}$, which is perpendicular to the tangent since $\tfrac{4}{3}\cdot\left(-\tfrac{3}{4}\right) = -1$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Folium of Descartes $x^3 + y^3 = 6xy$ at $(3, 3)$).**

Differentiate with respect to $x$: $3x^2 + 3y^2 y' = 6y + 6xy'$. Collect $y'$: $y'(3y^2 - 6x) = 6y - 3x^2 \implies y' = \dfrac{2y - x^2}{y^2 - 2x}$. At $(3, 3)$: $y' = \dfrac{6 - 9}{9 - 6} = -1$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (Parametric cycloid).**

The cycloid $x = t - \sin t$, $y = 1 - \cos t$ is traced by a point on the rim of a wheel of radius $1$. We have $\dfrac{dy}{dx} = \dfrac{\sin t}{1 - \cos t}$. At $t = \tfrac{\pi}{2}$: $\dfrac{dy}{dx} = 1$. As $t \to 0^+$, $\dfrac{\sin t}{1 - \cos t} \sim \dfrac{t}{t^2/2} \to +\infty$: the tangent is vertical where the rim touches the ground.
</div>

<div class="textbook-example" markdown="1">
**Example 5 (Logarithmic differentiation of $y = x^x$, $x > 0$).**

Take $\ln$ of both sides: $\ln y = x\ln x$. Differentiate: $\dfrac{y'}{y} = \ln x + 1 \implies y' = x^x(\ln x + 1)$. The derivative vanishes at $x = \tfrac{1}{e}$, where $x^x$ attains its minimum value $e^{-1/e} \approx 0.692$.
</div>

## 6. Applications

The differentiation techniques in this lesson are standard tools in quantitative economics and orbital/projectile mechanics.

### Group A – Economics: Price Elasticity of Demand

The **price elasticity** of demand is defined as the percentage change in quantity demanded $Q$ for a $1\%$ increase in price $p$:

$$E = \frac{dQ / Q}{dp / p} = \frac{d\ln Q}{d\ln p}.$$

For the demand function $Q = 1000\,p^{-1.5}$, taking the natural logarithm gives $\ln Q = \ln 1000 - 1.5\ln p$, from which we immediately read off $E = -1.5$. A $1\%$ price increase reduces demand by roughly $1.5\%$, causing total revenue $pQ$ to fall. Logarithmic differentiation yields the result directly without computing $Q'$ and dividing by $Q/p$.

### Group B – Physics: Direction of a Projectile

A projectile launched with initial speed $v_0$ at angle $\theta$ has parametric equations in time $t$:

$$x(t) = v_0\cos\theta\,t, \qquad y(t) = v_0\sin\theta\,t - \frac{1}{2}gt^2.$$

The slope of the trajectory at time $t$ is $\dfrac{dy}{dx} = \dfrac{y'(t)}{x'(t)} = \dfrac{v_0\sin\theta - gt}{v_0\cos\theta}$, which equals $0$ at $t = \dfrac{v_0\sin\theta}{g}$ — precisely at the peak of the trajectory. With $v_0 = 20\text{ m/s}$, $\theta = 30^\circ$, and $g = 9.8\text{ m/s}^2$, the projectile reaches its peak after $t = \dfrac{20\cdot 0.5}{9.8} \approx 1.02\text{ s}$.

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**, followed by a Demidovich-style synthesis set.

**Tier 1 – Computational.**

1. Differentiate $\arctan(2x)$ and $\ln(\cos x)$.
2. Find $y'$ if $xy + y^2 = 6$, and evaluate it at $(1, 2)$.

<details markdown="1">
<summary>Answers (Tier 1)</summary>

1. $\dfrac{2}{1+4x^2}$; $-\tan x$.
2. $y + xy' + 2yy' = 0 \implies y' = -\dfrac{y}{x+2y}$. At $(1, 2)$: $-\tfrac{2}{5}$.

</details>

**Tier 2 – Conceptual.**

3. For the curve $x = \cos^3 t$, $y = \sin^3 t$, compute $\dfrac{dy}{dx}$.
4. Differentiate $y = (\sin x)^x$ on $(0, \pi)$.
{: start="3"}

<details markdown="1">
<summary>Answers (Tier 2)</summary>

3. $\dfrac{3\sin^2 t\cos t}{-3\cos^2 t\sin t} = -\tan t$.
4. $y' = (\sin x)^x(\ln\sin x + x\cot x)$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Prove $(\arccos x)' = -\dfrac{1}{\sqrt{1-x^2}}$ in two ways: using Theorem 1, and using the identity $\arcsin x + \arccos x = \dfrac{\pi}{2}$.
6. Let $f(x) = x^3 + x$. Compute $(f^{-1})'(2)$ without finding an explicit formula for $f^{-1}$.
{: start="5"}

<details markdown="1">
<summary>Hints (Tier 3)</summary>

5. $y = \arccos x \iff x = \cos y$, $y \in (0, \pi)$, $\sin y > 0$: $(\arccos x)' = -\tfrac{1}{\sin y} = -\tfrac{1}{\sqrt{1-x^2}}$. Second method: differentiate $\arcsin x + \arccos x = \tfrac{\pi}{2}$.
6. $f(1) = 2$, $f'(1) = 4$, so $(f^{-1})'(2) = \tfrac{1}{4}$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Choosing a method)* To differentiate $y = x^x$ ($x > 0$), one student applies the power rule $(x^n)' = nx^{n-1}$ to write $y' = x\cdot x^{x-1} = x^x$, while another applies the exponential rule $(a^x)' = a^x\ln a$ to write $y' = x^x\ln x$. Why are both wrong, and how does the correct answer relate to those two flawed expressions?
8. *(Critical thinking)* In the implicit differentiation of $x^2 + y^2 = 25$, why does the formula $y' = -\dfrac{x}{y}$ depend on both $x$ and $y$, and where on the circle is it undefined?
{: start="7"}

<details markdown="1">
<summary>Hints (Tier 4)</summary>

7. Both are wrong because the variable $x$ appears in **both the base and the exponent**; the power rule requires a fixed exponent, whereas the exponential rule requires a fixed base. The true derivative $y' = x^x + x^x\ln x$ is the **sum** of both contributions (a special case of the multivariable chain rule).
8. Because for each $x \in (-5, 5)$ there are **two** points on the circle (the upper branch $y > 0$ and the lower branch $y < 0$) with opposite slopes. The formula is undefined when $y = 0$ (at $(\pm 5, 0)$), where the circle has vertical tangents.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extensions.**

9. *(Further reading)* In Multivariable Calculus (Chapter 11), the **Implicit Function Theorem** guarantees that if $F(x_0, y_0) = 0$ and the partial derivative $\dfrac{\partial F}{\partial y}(x_0, y_0) \ne 0$, then near $(x_0, y_0)$ the equation $F(x, y) = 0$ uniquely defines a differentiable function $y(x)$ with $\dfrac{dy}{dx} = -\dfrac{\partial F / \partial x}{\partial F / \partial y}$. Test this formula on the circle $F(x, y) = x^2 + y^2 - 25 = 0$!
{: start="9"}

**Synthesis (Demidovich style).**

7. Find $y'$ in terms of $x, y$ from the implicit curve $x^3 + y^3 - 3axy = 0$ (folium of Descartes, $a$ constant).
8. For the cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$ ($a > 0$, $t \in (0, 2\pi)$), compute $\dfrac{dy}{dx}$ and write the tangent line at $t = \dfrac{\pi}{2}$.
9. Use logarithmic differentiation to compute the derivative of $y = x^{x^x}$ ($x > 0$).
10. Use logarithmic differentiation to compute the derivative of $y = \dfrac{(x - 1)^2\sqrt[3]{x + 2}}{(x^2 + 1)^4}$ ($x > 1$).
11. Let $f(x) = x + e^x$. Prove that $f$ is invertible on $\mathbb{R}$, and compute $(f^{-1})'(1)$ and $(f^{-1})''(1)$.
12. Compute $\dfrac{dy}{dx}$ and $\dfrac{d^2y}{dx^2}$ for the parametric curve $x = t^2 + 1$, $y = t^3 - t$ at $t = 1$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Differentiate with respect to $x$: $3x^2 + 3y^2 y' - 3a(y + xy') = 0 \implies y' = \dfrac{ay - x^2}{y^2 - ax}$.
8. $\dfrac{dy}{dx} = \dfrac{\sin t}{1 - \cos t} = \cot\dfrac{t}{2}$. At $t = \tfrac{\pi}{2}$: point $\big(a(\tfrac{\pi}{2} - 1),\, a\big)$, slope $1$, tangent line $y = x + a\left(2 - \tfrac{\pi}{2}\right)$.
9. $\ln y = x^x\ln x$. Since $(x^x)' = x^x(\ln x + 1)$, we get $\dfrac{y'}{y} = x^x(\ln x + 1)\ln x + x^{x-1}$, so $y' = x^{x^x} x^x\left(\ln^2 x + \ln x + \dfrac{1}{x}\right)$.
10. $\ln y = 2\ln(x-1) + \tfrac{1}{3}\ln(x+2) - 4\ln(x^2+1)$, giving $y' = y\left(\dfrac{2}{x-1} + \dfrac{1}{3(x+2)} - \dfrac{8x}{x^2+1}\right)$.
11. $f'(x) = 1 + e^x > 0$, so $f$ is strictly increasing with $f(0) = 1$. Hence $(f^{-1})'(1) = \tfrac{1}{f'(0)} = \tfrac{1}{2}$. Differentiating $f'(f^{-1}(y))(f^{-1})'(y) = 1$ gives $(f^{-1})''(1) = -\dfrac{f''(0)}{(f'(0))^3} = -\dfrac{1}{8}$.
12. $y'_x = \dfrac{3t^2 - 1}{2t}$, which equals $1$ at $t=1$. $\dfrac{d^2y}{dx^2} = \dfrac{(y'_x)'_t}{x'_t} = \dfrac{3t^2 + 1}{4t^3}$, which also equals $1$ at $t=1$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Inverse functions:** $(f^{-1})'(y) = \dfrac{1}{f'(x)}$ (intuition: reflection across $y = x$ inverts slopes). This yields $(\ln x)' = \tfrac{1}{x}$, $(\arcsin x)' = \tfrac{1}{\sqrt{1-x^2}}$, and $(\arctan x)' = \tfrac{1}{1+x^2}$.
- **Implicit functions:** Differentiate both sides of $F(x, y) = 0$ with respect to $x$, treating $y = y(x)$ via the chain rule, and solve for $y'$.
- **Parametric curves:** $\dfrac{dy}{dx} = \dfrac{y'(t)}{x'(t)}$ (ratio of vertical velocity to horizontal velocity).
- **Logarithmic differentiation:** Take $\ln$ of both sides before differentiating to handle $u(x)^{v(x)}$, complex products/quotients, and elasticity $E = \dfrac{d\ln Q}{d\ln p}$.
</div>
