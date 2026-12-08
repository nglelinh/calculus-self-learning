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

**Learning objectives.** After this lesson you can:

- prove the product rule and the chain rule;
- prove $(\sin x)\'=\cos x$ and $(e^x)\'=e^x$ from the standard limits;
- differentiate any elementary function quickly with a table and four rules;
- see the chain rule as the basis of backpropagation in neural networks.

</div>

## Why this lesson

Differentiating $f(x)=x^2\sin x$ from the definition means handling $\dfrac{(x+h)^2\sin(x+h)-x^2\sin x}h$, which is long. For $e^{-x^2/2}\sin(3x)$ it is nearly hopeless. Engineers and computers don't do it that way: they use a short table of derivatives and four rules for combining them. Deep learning software such as PyTorch does exactly that, automatically.

## The four rules

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f,g$ are differentiable at $x$ then

1. $(f\pm g)\'=f\'\pm g\'$, $(cf)\'=cf\'$;
2. $(fg)\'=f\'g+fg\'$ (product rule);
3. $\left(\dfrac fg\right)\'=\dfrac{f\'g-fg\'}{g^2}$ if $g(x)\ne0$ (quotient rule).
</div>

<div class="textbook-proof" markdown="1">
**Proof (product rule).** Add and subtract $f(x+h)g(x)$:

$$\frac{f(x+h)g(x+h)-f(x)g(x)}h=f(x+h)\frac{g(x+h)-g(x)}h+g(x)\frac{f(x+h)-f(x)}h .$$

As $h\to0$: $f(x+h)\to f(x)$ (differentiable implies continuous, Theorem 1 of lesson 02_01), and the two difference quotients tend to $g\'(x)$ and $f\'(x)$. So the limit is $f(x)g\'(x)+g(x)f\'(x)$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Chain rule).** If $g$ is differentiable at $x$ and $f$ is differentiable at $g(x)$ then

$$(f\circ g)'(x)=f'(g(x))\,g'(x).$$

In Leibniz notation with $y=f(u)$, $u=g(x)$: $\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $b=g(x)$ and define $\varphi(k)=\dfrac{f(b+k)-f(b)}k$ for $k\ne0$, $\varphi(0)=f\'(b)$. Then $\varphi$ is continuous at 0 and $f(b+k)-f(b)=\varphi(k)\,k$ for all $k$, including $k=0$. Put $k=g(x+h)-g(x)$:

$$\frac{f(g(x+h))-f(g(x))}h=\varphi(k)\cdot\frac{g(x+h)-g(x)}h .$$

As $h\to0$, $k\to0$ (since $g$ is continuous), so $\varphi(k)\to f\'(b)$, while the second factor tends to $g\'(x)$.
</div>

The helper $\varphi$ is needed because $g(x+h)-g(x)$ may be 0 for some nonzero $h$, and then we could not divide by it.

## Derivatives of the basic functions

<div class="textbook-theorem" markdown="1">
**Theorem 3.** $(\sin x)\'=\cos x$, $(\cos x)\'=-\sin x$, $(e^x)\'=e^x$, and $(x^n)\'=nx^{n-1}$ for positive integers $n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the addition formula,

$$\frac{\sin(x+h)-\sin x}h=\sin x\cdot\frac{\cos h-1}h+\cos x\cdot\frac{\sin h}h\to\sin x\cdot0+\cos x\cdot1 .$$

Here $\dfrac{\cos h-1}h=-h\cdot\dfrac{1-\cos h}{h^2}\to0\cdot\tfrac12=0$ and $\dfrac{\sin h}h\to1$ (lesson 01_04). Cosine is similar. For $e^x$: $\dfrac{e^{x+h}-e^x}h=e^x\dfrac{e^h-1}h\to e^x$. For $x^n$: induction with the product rule, $(x^{n+1})\'=(x\cdot x^n)\'=x^n+x\cdot nx^{n-1}=(n+1)x^n$.
</div>

Table of derivatives (the remaining rows are proved in lesson 02_03):

| $f(x)$ | $f\'(x)$ | $f(x)$ | $f\'(x)$ |
|---|---|---|---|
| $x^\alpha$ | $\alpha x^{\alpha-1}$ | $\ln x$ | $\tfrac1x$ |
| $e^x$ | $e^x$ | $a^x$ | $a^x\ln a$ |
| $\sin x$ | $\cos x$ | $\cos x$ | $-\sin x$ |
| $\tan x$ | $\tfrac1{\cos^2x}$ | $\arctan x$ | $\tfrac1{1+x^2}$ |
| $\arcsin x$ | $\tfrac1{\sqrt{1-x^2}}$ | $\arccos x$ | $-\tfrac1{\sqrt{1-x^2}}$ |

<div class="textbook-example" markdown="1">
**Example 1.**

- $(x^2\sin x)\'=2x\sin x+x^2\cos x$.
- $\left(\dfrac{x}{x^2+1}\right)\'=\dfrac{(x^2+1)-x\cdot2x}{(x^2+1)^2}=\dfrac{1-x^2}{(x^2+1)^2}$. The derivative vanishes at $x=\pm1$, where the graph has its maximum and minimum (chapter 3).
- $(\tan x)\'=\left(\dfrac{\sin x}{\cos x}\right)\'=\dfrac{\cos^2x+\sin^2x}{\cos^2x}=\dfrac1{\cos^2x}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Chain rule).** Peel off the outer and inner layers, then multiply.

- $\left((3x+1)^5\right)\'=5(3x+1)^4\cdot3=15(3x+1)^4$.
- $\left(\sin(x^2)\right)\'=\cos(x^2)\cdot2x$.
- $\left(e^{-x^2/2}\sin3x\right)\'=-x\,e^{-x^2/2}\sin3x+3e^{-x^2/2}\cos3x$.
- $\left(\sqrt{1+\cos^2x}\right)\'=\dfrac{1}{2\sqrt{1+\cos^2x}}\cdot2\cos x\cdot(-\sin x)=-\dfrac{\sin x\cos x}{\sqrt{1+\cos^2x}}$.
</div>

## Short video

{% include reel.html src="why-sin-prime-is-cos.mp4" caption="Why the derivative of sin is cos: the velocity of a point in uniform circular motion; its vertical part is cos t; why sin t / t → 1 (and why radians are needed), acceleration giving (sin t)'' = −sin t, the π/2 phase shift with four derivatives returning to sin, and a point running twice as fast giving (sin 2t)' = 2 cos 2t (silent video, about 3 minutes 11 seconds)." %}

## Applications

**Physics: oscillation.** A body oscillates as $s(t)=5\sin2t$ (cm). Velocity $v=s\'=10\cos2t$, acceleration $a=v\'=-20\sin2t=-4s$. Acceleration is proportional to displacement with opposite sign: exactly the simple harmonic equation $s\'\'=-\omega^2s$ with $\omega=2$.

**Machine learning: the sigmoid's derivative and backpropagation.** For $\sigma(x)=(1+e^{-x})^{-1}$ the chain rule gives

$$\sigma'(x)=\frac{e^{-x}}{(1+e^{-x})^2}=\sigma(x)\big(1-\sigma(x)\big).$$

At $x=0$: $\sigma\'(0)=\tfrac14$. A neuron $y=\sigma(wx+b)$ has $\dfrac{\partial y}{\partial w}=\sigma\'(wx+b)\cdot x$: the chain rule again. A multilayer network is a composition of many functions, and *backpropagation* is just the chain rule applied from the last layer back to the first, storing intermediate products so nothing is computed twice.

## Exercises

**Basic.**

1. Differentiate $x^3e^x$ and $\dfrac{x^2-1}{x^2+1}$.
2. Differentiate $\cos(5x-2)$ and $(1-x^2)^{10}$.

<details markdown="1">
<summary>Answers</summary>

1. $(3x^2+x^3)e^x$; $\dfrac{4x}{(x^2+1)^2}$.
2. $-5\sin(5x-2)$; $-20x(1-x^2)^9$.

</details>

**Intermediate.**

3. Differentiate $e^{\sin x}\cos x$ and $\ln(x^2+1)$ (use $(\ln u)\'=\tfrac{u\'}u$).
4. Find the points on $y=x^3-3x$ where the tangent is horizontal.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $e^{\sin x}(\cos^2x-\sin x)$; $\dfrac{2x}{x^2+1}$.
4. $3x^2-3=0$, $x=\pm1$: the points $(1,-2)$ and $(-1,2)$.
{: start="3"}

</details>

**Advanced.**

5. Derive the quotient rule from the product rule and $(1/g)\'=-g\'/g^2$.
6. Prove $(\tanh x)\'=1-\tanh^2x$ and explain why the $\tanh$ activation "saturates" (gradient near 0) for large $\lvert x\rvert$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $(1/g)\'$: chain rule for $u\mapsto1/u$ composed with $g$. Then $(f\cdot\tfrac1g)\'=\tfrac{f\'}g-\tfrac{fg\'}{g^2}$.
6. Quotient rule with $\sinh\'=\cosh$, $\cosh\'=\sinh$ and $\cosh^2-\sinh^2=1$. For large $\lvert x\rvert$, $\tanh x\to\pm1$, so the derivative $\to0$.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Differentiate and simplify: $y = \dfrac{\sin x - x\cos x}{\cos x + x\sin x}$.
8. Differentiate $y = \ln\left(x + \sqrt{x^2 + a^2}\right)$ ($a \ne 0$).
9. Differentiate and simplify: $y = \ln\left(\tan\dfrac{x}{2}\right)$ for $x \in (0, \pi)$.
10. Find the points on $y = \dfrac{x - 1}{x + 1}$ where the tangent line is parallel to $x - 2y + 5 = 0$.
11. Differentiate and simplify: $y = \arctan(\tanh x)$.
12. Let $f(x) = (x - 1)(x - 2)\cdots(x - n)$. Compute $f\'(1)$ and $f\'(n)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Numerator derivative is $x\sin x$, denominator derivative is $x\cos x$. Thus $y\' = \dfrac{x\sin x(\cos x + x\sin x) - x\cos x(\sin x - x\cos x)}{(\cos x + x\sin x)^2} = \dfrac{x^2}{(\cos x + x\sin x)^2}$.
8. $y\' = \dfrac{1 + \tfrac{x}{\sqrt{x^2 + a^2}}}{x + \sqrt{x^2 + a^2}} = \dfrac{1}{\sqrt{x^2 + a^2}}$.
9. $y\' = \dfrac{1}{\tan(x/2)} \cdot \dfrac{1}{2\cos^2(x/2)} = \dfrac{1}{2\sin(x/2)\cos(x/2)} = \dfrac{1}{\sin x}$.
10. The line has slope $\tfrac{1}{2}$. Solving $\dfrac{2}{(x+1)^2} = \dfrac{1}{2}$ gives $x = 1$ or $x = -3$: the points $(1, 0)$ and $(-3, 2)$.
11. $y\' = \dfrac{1}{1 + \tanh^2 x} \cdot \dfrac{1}{\cosh^2 x} = \dfrac{1}{\cosh^2 x + \sinh^2 x} = \dfrac{1}{\cosh 2x}$.
12. By the generalized product rule, every term containing $(x-1)$ vanishes at $x = 1$, so $f\'(1) = (1-2)(1-3)\cdots(1-n) = (-1)^{n-1}(n-1)!$. Similarly, $f\'(n) = (n-1)!$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $(fg)\'=f\'g+fg\'$, $\left(\tfrac fg\right)\'=\tfrac{f\'g-fg\'}{g^2}$, $(f\circ g)\'=f\'(g)\,g\'$.
- $(\sin x)\'=\cos x$ and $(e^x)\'=e^x$ come from $\tfrac{\sin h}h\to1$ and $\tfrac{e^h-1}h\to1$.
- For a complicated function: split into layers, use the table on each, multiply.
- $\sigma\'=\sigma(1-\sigma)$; backpropagation is the chain rule applied systematically.
</div>
