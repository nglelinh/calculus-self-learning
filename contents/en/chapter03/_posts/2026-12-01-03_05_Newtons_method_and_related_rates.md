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

- write Newton's iteration for an equation $f(x)=0$ and compute a few steps;
- explain why Newton's method converges quadratically near a simple root, and recognise when it fails;
- solve related rates problems: write the relation, differentiate in time, substitute;
- use Newton's method to minimise a function (the Newton step in optimisation).

</div>

## Why this lesson

The equation $x^3-2x-5=0$ has a root between 2 and 3 (intermediate value theorem, lesson 01_06), but no simple formula. How does a computer find it? Idea: replace the graph by its tangent line (linear approximation, lesson 02_04), solve the linear equation, and repeat.

The second idea of the lesson: when quantities are related and change over time, the chain rule tells us how their rates are related. Example: the foot of a ladder slides away from a wall at a known speed; how fast does the top slide down?

## Newton's method

At $x_n$ the tangent line is $y=f(x_n)+f\'(x_n)(x-x_n)$. Setting $y=0$ gives the next point.

<div class="textbook-definition" markdown="1">
**Definition 1 (Newton iteration).** Given a differentiable $f$ and a starting point $x_0$, the Newton sequence is

$$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)},\qquad n=0,1,2,\dots$$

provided $f\'(x_n)\ne0$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Computing $\sqrt2$).** With $f(x)=x^2-2$: $x_{n+1}=x_n-\dfrac{x_n^2-2}{2x_n}=\dfrac12\left(x_n+\dfrac2{x_n}\right)$. From $x_0=1$:

| $n$ | $x_n$ | error $\lvert x_n-\sqrt2\rvert$ |
|---|---|---|
| 0 | 1 | $4.1\cdot10^{-1}$ |
| 1 | 1.5 | $8.6\cdot10^{-2}$ |
| 2 | 1.416667 | $2.5\cdot10^{-3}$ |
| 3 | 1.4142157 | $2.1\cdot10^{-6}$ |
| 4 | 1.41421356237 | $1.6\cdot10^{-12}$ |

The number of correct digits roughly doubles at each step. This is the "Babylonian" square-root method.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Quadratic convergence).** Suppose $f\'\'$ is continuous near $r$, $f(r)=0$ and $f\'(r)\ne0$. Then for $x_n$ close enough to $r$,

$$x_{n+1}-r=\frac{f''(\xi_n)}{2f'(x_n)}(x_n-r)^2$$

for some $\xi_n$ between $x_n$ and $r$. Hence there are $\delta>0$ and $M$ such that if $\lvert x_0-r\rvert<\delta$, the sequence converges to $r$ and $\lvert x_{n+1}-r\rvert\le M\lvert x_n-r\rvert^2$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** First-order Taylor expansion with Lagrange remainder (chapter 4) about $x_n$:

$$0=f(r)=f(x_n)+f'(x_n)(r-x_n)+\tfrac12f''(\xi_n)(r-x_n)^2 .$$

Divide by $f\'(x_n)$ and rearrange: $x_n-\dfrac{f(x_n)}{f\'(x_n)}-r=\dfrac{f\'\'(\xi_n)}{2f\'(x_n)}(x_n-r)^2$, and the left side is $x_{n+1}-r$.

Since $f\'(r)\ne0$ and $f\',f\'\'$ are continuous, there is $\delta>0$ with $\lvert f\'\rvert\ge m>0$ and $\lvert f\'\'\rvert\le K$ on $[r-\delta,r+\delta]$. Put $M=K/(2m)$ and shrink $\delta$ so that $M\delta<1$. If $\lvert x_n-r\rvert<\delta$, then $\lvert x_{n+1}-r\rvert\le M\lvert x_n-r\rvert^2\le (M\delta)\lvert x_n-r\rvert<\delta$. By induction the error shrinks at least geometrically with ratio $M\delta<1$, so the sequence converges to $r$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**When Newton fails.**

- $f\'(x_n)=0$ or very small: the tangent is nearly horizontal and the step is huge.
- Starting too far from the root: the sequence can oscillate or run to another root.
- $f\'(r)$ does not exist: for $f(x)=x^{1/3}$, $x_{n+1}=x_n-\dfrac{x_n^{1/3}}{\tfrac13x_n^{-2/3}}=-2x_n$, which diverges for every $x_0\ne0$.
- Multiple root ($f\'(r)=0$): still converges, but only linearly (exercise 6).
</div>

{% include interactive-frame.html path="interactives/chapter03/newton-method-en.html" title="Newton's method" description="Drag x₀, add steps and watch the error shrink." height="700px" %}

<div class="textbook-example" markdown="1">
**Example 2.** Solve $x^3-2x-5=0$ from $x_0=2$, with $f\'(x)=3x^2-2$.

$x_1=2-\dfrac{-1}{10}=2.1$, $x_2=2.1-\dfrac{0.061}{11.23}\approx2.094568$, $x_3\approx2.0945515$. The root is $r\approx2.0945515$ (7 correct digits after 3 steps).
</div>

## Short video

{% include reel.html src="newton-method.mp4" caption="Newton's method for √2 from x₀ = 3: the number of correct digits roughly doubles each step, compared with bisection; the Babylonian way of computing √2 by averaging the sides of a rectangle, solving cos x = x to 7 decimal places in three steps, Newton stuck in the cycle 0 → 1 → 0 on x³ − 2x + 2, and the double root f(x) = x² slowing it down to bisection speed (silent video, about 3 minutes 11 seconds)." %}

## Related rates

If quantities $x(t),y(t)$ satisfy a relation $F(x,y)=0$ for all $t$, differentiating both sides in $t$ (chain rule, implicit differentiation in lesson 02_03) gives a relation between $\dfrac{dx}{dt}$ and $\dfrac{dy}{dt}$.

Procedure:

1. Draw a picture and name the quantities that change over time.
2. Write the relation between them (valid at all times; do not substitute numbers yet).
3. Differentiate with respect to $t$.
4. Only now substitute the values at the moment of interest.

<div class="textbook-example" markdown="1">
**Example 3 (The ladder).** A 5 m ladder leans against a wall. Its foot slides away from the wall at 0.5 m/s. When the foot is 3 m from the wall, how fast is the top sliding down?

Let $x$ be the distance of the foot from the wall and $y$ the height of the top. $x^2+y^2=25$. Differentiate in $t$: $2x\dfrac{dx}{dt}+2y\dfrac{dy}{dt}=0$. When $x=3$, $y=4$, so

$$\frac{dy}{dt}=-\frac xy\frac{dx}{dt}=-\frac34\cdot0.5=-0.375\ \text{m/s}.$$

The top moves down at 0.375 m/s. As $y\to0$, $\lvert dy/dt\rvert\to\infty$: the model breaks down once the top leaves the wall.
</div>

{% include interactive-frame.html path="interactives/chapter03/ladder-related-rates-en.html" title="The sliding ladder" description="Press Run or drag the foot of the ladder; compare dx/dt with dy/dt." height="700px" %}

<div class="textbook-example" markdown="1">
**Example 4 (Conical tank).** An inverted conical tank has top radius 2 m and height 4 m. Water flows in at 2 m³/min. How fast is the water level rising when it is 3 m deep?

At depth $h$ the surface radius is $r=h/2$ (similar triangles). Volume $V=\tfrac13\pi r^2h=\dfrac{\pi h^3}{12}$. Differentiate: $\dfrac{dV}{dt}=\dfrac{\pi h^2}{4}\dfrac{dh}{dt}$. At $h=3$:

$$\frac{dh}{dt}=\frac{4\cdot2}{9\pi}=\frac{8}{9\pi}\approx0.283\ \text{m/min}.$$

</div>

## Applications

**Machine learning: the Newton step in optimisation.** Minimising $f$ means solving $f\'(x)=0$. Newton applied to $f\'$:

$$x_{n+1}=x_n-\frac{f'(x_n)}{f''(x_n)} .$$

Example $f(x)=x-\ln x$ on $(0,\infty)$: $f\'=1-\tfrac1x$, $f\'\'=\tfrac1{x^2}$, so $x_{n+1}=2x_n-x_n^2$ and $1-x_{n+1}=(1-x_n)^2$. From $x_0=0.5$: $0.75,\ 0.9375,\ 0.99609,\dots\to1$, the error squaring at each step. Compared with gradient descent $x_{n+1}=x_n-\eta f\'(x_n)$, the Newton step picks its own "learning rate" $\eta=1/f\'\'(x_n)$. In several variables $f\'\'$ becomes the Hessian matrix (chapter 12).

**Economics: cost changing over time.** Cost $C(q)=0.01q^2+5q+200$ and output rises by $10$ units/week. At $q=100$: $\dfrac{dC}{dt}=C\'(q)\dfrac{dq}{dt}=(0.02\cdot100+5)\cdot10=70$ (thousand VND/week).

## Exercises

**Basic.**

1. Write Newton's iteration for $\sqrt[3]{5}$ and compute $x_1,x_2$ from $x_0=2$.
2. A spherical balloon is inflated at 100 cm³/s. How fast is the radius increasing when $r=5$ cm?

<details markdown="1">
<summary>Answers</summary>

1. $f(x)=x^3-5$: $x_{n+1}=x_n-\dfrac{x_n^3-5}{3x_n^2}=\dfrac{2x_n^3+5}{3x_n^2}$. $x_1=\tfrac{21}{12}=1.75$, $x_2\approx1.7109$ (true value $1.70998$).
2. $V=\tfrac43\pi r^3$, $\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}$, so $\dfrac{dr}{dt}=\dfrac{100}{100\pi}=\dfrac1\pi\approx0.318$ cm/s.

</details>

**Intermediate.**

3. Show that Newton's iteration for $f(x)=\tfrac1x-a$ ($a>0$) is $x_{n+1}=x_n(2-ax_n)$, which computes $1/a$ using only multiplication and subtraction.
4. A 1.8 m tall person walks away from a 6 m lamp post at 1.2 m/s. How fast is the shadow lengthening? How fast does the tip of the shadow move?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $f\'(x)=-\tfrac1{x^2}$, $x_{n+1}=x_n+x_n^2\left(\tfrac1{x_n}-a\right)=2x_n-ax_n^2$.
4. Let $x$ be the distance to the post and $s$ the shadow length. Similar triangles: $\dfrac{s}{1.8}=\dfrac{x+s}{6}$, so $s=\tfrac37x$. $\dfrac{ds}{dt}=\tfrac37\cdot1.2\approx0.514$ m/s. The tip is at $x+s$ and moves at $1.2+0.514\approx1.714$ m/s, independent of $x$.
{: start="3"}

</details>

**Advanced.**

5. For $f(x)=\arctan x$, run Newton from $x_0=1$ and from $x_0=1.5$. What happens?
6. Apply Newton to $f(x)=x^2$ (double root $r=0$). Show $x_{n+1}=x_n/2$. Why does theorem 1 not apply? Suggest a fix for a root of multiplicity $m$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $x_{n+1}=x_n-(1+x_n^2)\arctan x_n$. From $x_0=1$: $x_1\approx-0.571$, $x_2\approx0.117$, $x_3\approx-0.001$, converging to 0. From $x_0=1.5$: $x_1\approx-1.694$, $x_2\approx2.321$; the signs alternate and $\lvert x_n\rvert$ grows, so it diverges. The threshold is $x_0\approx1.39$.
6. $x_n-\dfrac{x_n^2}{2x_n}=\dfrac{x_n}2$: linear convergence. Theorem 1 needs $f\'(r)\ne0$. For a root of multiplicity $m$ use $x_{n+1}=x_n-m\dfrac{f(x_n)}{f\'(x_n)}$ (for $f=x^2$, $m=2$ gives the exact root in one step).
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 3)

Ten Extrema, Concavity, and Asymptote problems from Demidovich (Ch. 3, Sec. 1–4):

1. Find the extrema of $y = x - 2\sin x$ on $[0, 2\pi]$.
2. Find the extrema of $y = x^2 e^{-x}$.
3. Find the global maximum and minimum of $y = \sin^4 x + \cos^4 x$.
4. Find the inflection points of $y = e^{-x^2}$.
5. Find the oblique asymptote of $y = \dfrac{x^3}{x^2 + 1}$.
6. Find all asymptotes of $y = \sqrt{x^2 + 2x}$.
7. Prove $e^x > 1 + x$ for $x \ne 0$.
8. Prove $x - \dfrac{x^2}{2} < \ln(1 + x) < x$ for $x > 0$.
9. Find the rectangle of maximum area inscribed in a circle of radius $R$.
10. Split $a > 0$ into two parts maximizing $x(a - x)^2$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 3)</summary>

1. Local min at $\pi/3$, local max at $5\pi/3$.
2. Min at $0$, max at $2$ ($4e^{-2}$).
3. Max $1$, min $1/2$.
4. $x = \pm 1/\sqrt{2}$.
5. $y = x$.
6. $y = x + 1$ ($x\to+\infty$) and $y = -x - 1$ ($x\to-\infty$).
7. $e^x - 1 - x$ has unique minimum $0$ at $x=0$.
8. Differentiate both differences on $(0,\infty)$.
9. Square of side $R\sqrt{2}$, area $2R^2$.
10. $x = a/3$ and $2a/3$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Newton: $x_{n+1}=x_n-f(x_n)/f\'(x_n)$, the root of the tangent line.
- Near a simple root the new error is proportional to the square of the old one: correct digits roughly double each step.
- Newton can fail when $f\'$ is near 0, when the start is far from the root, or when $f\'(r)$ does not exist; multiple roots converge only linearly.
- Related rates: write a relation valid at all times, differentiate in $t$, then substitute.
- Optimisation: Newton for $f\'$ is $x_{n+1}=x_n-f\'(x_n)/f\'\'(x_n)$.
</div>
