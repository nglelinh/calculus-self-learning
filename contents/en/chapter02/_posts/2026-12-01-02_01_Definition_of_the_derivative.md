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

**Learning objectives.** After this lesson you can:

- compute the derivatives of $x^2$, $\tfrac1x$, $\sqrt x$ directly from the definition;
- write the equation of the tangent line to a graph at a point;
- explain the derivative as an instantaneous rate of change in physics and economics;
- prove that differentiable functions are continuous, and give a continuous function that is not differentiable.

</div>

## Why this lesson

Lesson 01_01 computed the instantaneous velocity of a falling ball: take the average velocity on $[2,2+h]$ and let $h\to0$, giving 19.6 m/s. The same computation gives the slope of a tangent line, a factory's marginal cost, the rate of a chemical reaction. The derivative is the common name for it.

## The definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Derivative).** Let $f$ be defined on an open interval containing $a$. If the limit

$$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}$$

exists (and is finite), $f$ is *differentiable* at $a$ and $f\'(a)$ is the *derivative* of $f$ at $a$. The ratio $\dfrac{f(a+h)-f(a)}h$ is the *difference quotient*. Taking only $h\to0^+$ (or $h\to0^-$) gives the *right derivative* $f\'_+(a)$ (or *left derivative* $f\'_-(a)$).
</div>

With $x=a+h$ we get the equivalent form $f\'(a)=\lim_{x\to a}\dfrac{f(x)-f(a)}{x-a}$. Other notation: $\dfrac{df}{dx}(a)$, $\dfrac{dy}{dx}\Big\vert_{x=a}$.

**Geometric meaning.** The difference quotient is the slope of the secant through $(a,f(a))$ and $(a+h,f(a+h))$. As $h\to0$ the secant turns into the *tangent line*

$$y=f(a)+f'(a)(x-a).$$

**Physical meaning.** If $s(t)$ is position, $s\'(t)$ is instantaneous velocity.

<div class="textbook-example" markdown="1">
**Example 1.** Differentiate $f(x)=x^2$ at an arbitrary point $x$.

$$\frac{(x+h)^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h\ \xrightarrow{h\to0}\ 2x .$$

So $(x^2)\'=2x$. Tangent at $(3,9)$: $y=9+6(x-3)=6x-9$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.**

- $f(x)=\dfrac1x$, $x\ne0$: $\dfrac{\frac1{x+h}-\frac1x}{h}=\dfrac{-h}{h\,x(x+h)}=\dfrac{-1}{x(x+h)}\to-\dfrac1{x^2}$.
- $f(x)=\sqrt x$, $x>0$: multiply by the conjugate, $\dfrac{\sqrt{x+h}-\sqrt x}{h}=\dfrac{1}{\sqrt{x+h}+\sqrt x}\to\dfrac1{2\sqrt x}$.

All three results for $x^2$, $x^{-1}$, $x^{1/2}$ match the rule $(x^n)\'=nx^{n-1}$ proved in the next lesson.
</div>

## Differentiability and continuity

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f$ is differentiable at $a$ then $f$ is continuous at $a$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $h\ne0$, $f(a+h)-f(a)=\dfrac{f(a+h)-f(a)}h\cdot h$. As $h\to0$ the first factor tends to $f\'(a)$ and the second to $0$. By the product rule $f(a+h)-f(a)\to f\'(a)\cdot0=0$, i.e. $\lim_{h\to0}f(a+h)=f(a)$.
</div>

The converse is false.

<div class="textbook-example" markdown="1">
**Example 3.** $f(x)=\lvert x\rvert$ is continuous at 0 but not differentiable there. The difference quotient is $\dfrac{\lvert h\rvert}h$, which is $1$ for $h>0$ and $-1$ for $h<0$. So $f\'_+(0)=1\ne f\'_-(0)=-1$. The graph has a corner at the origin and no single tangent line.
</div>

## Interactive

{% include interactive-frame.html path="interactives/chapter02/derivative-tangent-en.html" title="Secant, tangent and the graph of f′" description="Drag h to 0 to turn the secant into the tangent; the lower graph is f′." height="800px" %}

## Short video

{% include reel.html src="secant-to-tangent.mp4" caption="The secant turns into the tangent as h → 0, alongside the speedometer of a car with s = 1.5t²; computing the limit by algebra ((6h + 1.5h²)/h = 6 + 1.5h → 6), a braking car s = 12t − 1.5t² whose tangent goes flat when it stops, the corner s = 6 + 6|t − 2| with no derivative, and a table of numbers with the symmetric-difference trick (silent video, about 3 minutes 11 seconds)." %}

## Applications

**Economics: marginal cost.** The cost of producing $q$ units is $C(q)=0.01q^2+5q+100$ (thousand VND). Marginal cost is $C\'(q)=0.02q+5$. At $q=100$: $C\'(100)=7$. The true cost of the 101st unit is $C(101)-C(100)=7.01$. The derivative gives a very close estimate without computing two values.

**Machine learning: numerical derivatives.** Without a formula, $f\'(a)$ is approximated by differences. For $f(x)=e^x$, $a=0$, $h=0.1$ (true derivative 1):

- forward difference $\dfrac{f(h)-f(0)}h\approx1.05171$, error about $0.05$, of order $h$;
- central difference $\dfrac{f(h)-f(-h)}{2h}\approx1.001668$, error about $0.0017$, of order $h^2$.

Deep learning libraries use central differences to double-check gradients computed by backpropagation (gradient checking).

## Exercises

**Basic.**

1. Use the definition to differentiate $f(x)=3x^2-x$.
2. Write the tangent line to $y=x^3$ at $x=1$ (use $(x^3)\'=3x^2$).

<details markdown="1">
<summary>Answers</summary>

1. $\dfrac{3(x+h)^2-(x+h)-3x^2+x}{h}=6x+3h-1\to6x-1$.
2. $y=1+3(x-1)=3x-2$.

</details>

**Intermediate.**

3. Use the definition to differentiate $f(x)=\dfrac1{x+2}$.
4. Is $f(x)=x\lvert x\rvert$ differentiable at 0?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $-\dfrac1{(x+2)^2}$.
4. Yes: $\dfrac{h\lvert h\rvert}{h}=\lvert h\rvert\to0$, so $f\'(0)=0$.
{: start="3"}

</details>

**Advanced.**

5. Let $f(x)=x^2\sin\tfrac1x$ for $x\ne0$, $f(0)=0$. Prove $f\'(0)=0$ but $f\'$ is not continuous at 0.
6. Prove: if $f$ is differentiable at $a$ then $\lim_{h\to0}\dfrac{f(a+h)-f(a-h)}{2h}=f\'(a)$. Is the converse true?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\dfrac{f(h)}h=h\sin\tfrac1h\to0$ (squeeze). For $x\ne0$: $f\'(x)=2x\sin\tfrac1x-\cos\tfrac1x$, and $\cos\tfrac1x$ has no limit.
6. Write it as the average of $\dfrac{f(a+h)-f(a)}h$ and $\dfrac{f(a-h)-f(a)}{-h}$. The converse is false: $\lvert x\rvert$ at 0 gives limit 0 but is not differentiable.
{: start="5"}

</details>

## Demidovich Corner: Angle Between Intersecting Curves

In Demidovich (Ch. 2, Sec. 4, Problems 621–623), the **angle between two curves** $y = f(x)$ and $y = g(x)$ at an intersection point $(x_0, y_0)$ is the angle between their tangents:
$$\tan\theta = \left\lvert\frac{f'(x_0) - g'(x_0)}{1 + f'(x_0)g'(x_0)}\right\rvert.$$

<div class="textbook-example" markdown="1">
**Demidovich Example (Problem 622).** Find the angle at which $y = \sin x$ and $y = \sin 2x$ intersect at the origin.

At $x_0 = 0$: $k_1 = \cos 0 = 1$ and $k_2 = 2\cos 0 = 2$. Hence:
$$\tan\theta = \left\lvert\frac{2 - 1}{1 + 2\cdot 1}\right\rvert = \frac{1}{3} \implies \theta = \arctan\frac{1}{3} \approx 18.43^\circ.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $f\'(a)=\lim_{h\to0}\dfrac{f(a+h)-f(a)}h$: slope of the tangent, instantaneous rate of change.
- Tangent line: $y=f(a)+f\'(a)(x-a)$.
- So far: $(x^2)\'=2x$, $\left(\tfrac1x\right)\'=-\tfrac1{x^2}$, $(\sqrt x)\'=\tfrac1{2\sqrt x}$.
- Differentiable implies continuous; $\lvert x\rvert$ shows the converse fails.
</div>
