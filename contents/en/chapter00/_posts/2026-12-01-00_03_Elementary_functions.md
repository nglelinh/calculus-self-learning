---
layout: post
title: "Elementary functions"
chapter: '00'
order: 3
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Polynomials, exponentials, logarithms, trigonometric, inverse trigonometric and hyperbolic functions: domains, graphs and the formulas used throughout the course."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the domain, range and shape of the graph of the basic elementary functions;
- use the rules for exponentials and logarithms to solve exponential equations;
- evaluate inverse trigonometric functions and simplify expressions such as $\cos(\arcsin x)$;
- recognise the sigmoid and tanh functions of machine learning as combinations of exponentials.

</div>

## Why this lesson

A drug in the bloodstream halves every 6 hours. After $t$ hours, $C(t)=C_0\cdot 2^{-t/6}$ remains. When is only 10% of the dose left? You must solve $2^{-t/6}=0.1$, which needs logarithms: $t=6\log_2 10\approx 19.9$ hours.

Almost every function in this course is built from a short list of basic functions by addition, multiplication, division and composition. This lesson reviews that list.

<div class="textbook-definition" markdown="1">
**Definition 1 (Elementary function).** The *basic elementary functions* are: constants, $x^\alpha$, $a^x$, $\log_a x$, $\sin x$, $\cos x$, $\tan x$, $\cot x$ and the inverses $\arcsin x$, $\arccos x$, $\arctan x$. An *elementary function* is obtained from these by finitely many additions, subtractions, multiplications, divisions and compositions.
</div>

For example $f(x)=\dfrac{e^{-x^2}\sin 3x}{1+\ln(1+x^2)}$ is elementary. So is $\lvert x\rvert=\sqrt{x^2}$.

## Polynomials and rational functions

A polynomial of degree $n$, $p(x)=a_nx^n+\dots+a_1x+a_0$ with $a_n\ne0$, is defined on $\mathbb{R}$ and has at most $n$ real roots. For large $\lvert x\rvert$ it behaves like its leading term $a_nx^n$.

A rational function $\dfrac{p(x)}{q(x)}$ is defined where $q(x)\ne0$. For example $\dfrac{x^2-1}{x-1}$ equals $x+1$ for $x\ne1$ but is undefined at $x=1$. Chapter 1 will say that its limit at 1 is 2.

## Exponentials and logarithms

For $a>0$, $a\ne1$, the function $a^x$ is defined on $\mathbb{R}$, always positive, increasing if $a>1$ and decreasing if $0<a<1$. The most important base is $e\approx2.71828$ (chapter 1 defines $e$ as the limit of $(1+1/n)^n$).

<div class="textbook-definition" markdown="1">
**Definition 2 (Logarithm).** For $a>0$, $a\ne1$, the function $\log_a:(0,\infty)\to\mathbb{R}$ is the inverse of $x\mapsto a^x$:

$$\log_a y=x\iff a^x=y .$$

We write $\ln x=\log_e x$ (natural logarithm).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Logarithm rules).** For $u,v>0$ and $r\in\mathbb{R}$:

$$\ln(uv)=\ln u+\ln v,\qquad \ln\frac uv=\ln u-\ln v,\qquad \ln u^r=r\ln u,\qquad \log_a u=\frac{\ln u}{\ln a}.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $p=\ln u$, $q=\ln v$, so $u=e^p$, $v=e^q$. Then $uv=e^pe^q=e^{p+q}$, hence $\ln(uv)=p+q$. The quotient rule follows from $e^p/e^q=e^{p-q}$. For powers: $u^r=(e^p)^r=e^{rp}$, so $\ln u^r=rp$. Finally, if $\log_a u=x$ then $a^x=u$; taking $\ln$ gives $x\ln a=\ln u$, so $x=\ln u/\ln a$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Solve $2^{x+1}=5\cdot3^x$.

Take $\ln$ of both sides: $(x+1)\ln2=\ln5+x\ln3$. Rearrange: $x(\ln2-\ln3)=\ln5-\ln2$. So

$$x=\frac{\ln(5/2)}{\ln(2/3)}\approx\frac{0.9163}{-0.4055}\approx-2.260 .$$

Check: $2^{-1.260}\approx0.418$ and $5\cdot3^{-2.260}\approx5\cdot0.0835\approx0.418$.
</div>

## Trigonometric and inverse trigonometric functions

On the unit circle, the point at angle $t$ (radians) is $(\cos t,\sin t)$. Hence $\sin^2t+\cos^2t=1$, both functions have period $2\pi$, and $\tan t=\sin t/\cos t$ has period $\pi$ and is undefined at $t=\tfrac\pi2+k\pi$.

In calculus angles are always in radians. Only in radians is $(\sin x)\'=\cos x$ (chapter 2).

$\sin$ is not injective on $\mathbb{R}$, so its domain must be restricted before inverting.

<div class="textbook-definition" markdown="1">
**Definition 3 (Inverse trigonometric functions).**

- $\arcsin:[-1,1]\to[-\tfrac\pi2,\tfrac\pi2]$ is the inverse of $\sin$ on $[-\tfrac\pi2,\tfrac\pi2]$.
- $\arccos:[-1,1]\to[0,\pi]$ is the inverse of $\cos$ on $[0,\pi]$.
- $\arctan:\mathbb{R}\to(-\tfrac\pi2,\tfrac\pi2)$ is the inverse of $\tan$ on $(-\tfrac\pi2,\tfrac\pi2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.**

- $\arcsin\left(\sin\tfrac{5\pi}6\right)=\arcsin\tfrac12=\tfrac\pi6$, not $\tfrac{5\pi}6$, because $\tfrac{5\pi}6$ lies outside $[-\tfrac\pi2,\tfrac\pi2]$.
- Simplify $\cos(\arcsin x)$ for $x\in[-1,1]$. Let $\theta=\arcsin x\in[-\tfrac\pi2,\tfrac\pi2]$, so $\cos\theta\ge0$ and $\cos\theta=\sqrt{1-\sin^2\theta}=\sqrt{1-x^2}$.
- $\arctan1=\tfrac\pi4$, $\arctan(-\sqrt3)=-\tfrac\pi3$.
</div>

## Hyperbolic functions

<div class="textbook-definition" markdown="1">
**Definition 4 (Hyperbolic functions).**

$$\sinh x=\frac{e^x-e^{-x}}2,\qquad \cosh x=\frac{e^x+e^{-x}}2,\qquad \tanh x=\frac{\sinh x}{\cosh x}.$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $\cosh^2x-\sinh^2x=1$ for all $x$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\cosh^2x-\sinh^2x=(\cosh x-\sinh x)(\cosh x+\sinh x)=e^{-x}\cdot e^{x}=1$.
</div>

The point $(\cosh t,\sinh t)$ runs along the branch of the hyperbola $x^2-y^2=1$, just as $(\cos t,\sin t)$ runs along the circle. A power cable hanging between two poles has the shape $y=a\cosh(x/a)$ (the catenary).

## Short video

{% include reel.html src="unit-circle-trig.mp4" caption="A point moving on the unit circle traces the sine and cosine graphs; tan θ as the height on the tangent line x = 1, the special angles 30°, 45°, 60°, amplitude A sin θ and the phase shift sin(θ − π/4), and negative angles: sin(−θ) = −sin θ, cos(−θ) = cos θ (silent video, about 3 minutes 1 second)." %}

## Applications

**Pharmacology: half-life.** With $C(t)=C_0\,2^{-t/6}$, the condition $C(t)=0.1\,C_0$ gives $-\tfrac t6\ln2=\ln0.1$, so $t=\dfrac{6\ln10}{\ln2}\approx\dfrac{6\cdot2.3026}{0.6931}\approx19.9$ hours.

**Machine learning: sigmoid, tanh and ReLU.** Three common activation functions are elementary:

- sigmoid $\sigma(x)=\dfrac1{1+e^{-x}}$, values in $(0,1)$, used as a probability;
- $\tanh x$, values in $(-1,1)$. The two are related by $\sigma(x)=\tfrac12\left(1+\tanh\tfrac x2\right)$;
- ReLU $(x)=\max(0,x)=\tfrac12(x+\lvert x\rvert)$.

Check the relation: $\tanh\tfrac x2=\dfrac{e^{x/2}-e^{-x/2}}{e^{x/2}+e^{-x/2}}=\dfrac{1-e^{-x}}{1+e^{-x}}$, so $\tfrac12\left(1+\tanh\tfrac x2\right)=\tfrac12\cdot\dfrac{2}{1+e^{-x}}=\sigma(x)$.

The inverse of the sigmoid is the logit: $\sigma^{-1}(p)=\ln\dfrac{p}{1-p}$, $0<p<1$. For $p=0.9$: $\ln9\approx2.197$.

## Exercises

**Basic.**

1. Compute $\log_2 48-\log_2 3$ and $e^{2\ln3}$.
2. Compute $\arccos(-\tfrac12)$ and $\arctan\tfrac1{\sqrt3}$.

<details markdown="1">
<summary>Answers</summary>

1. $\log_2 16=4$; $e^{\ln 9}=9$.
2. $\tfrac{2\pi}3$; $\tfrac\pi6$.

</details>

**Intermediate.**

3. Solve $e^{2x}-3e^x+2=0$.
4. Simplify $\tan(\arccos x)$ for $0<x\le1$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Let $u=e^x>0$: $u^2-3u+2=0$, so $u=1$ or $u=2$. Hence $x=0$ or $x=\ln2$.
4. With $\theta=\arccos x\in[0,\tfrac\pi2)$: $\sin\theta=\sqrt{1-x^2}$, so $\tan\theta=\dfrac{\sqrt{1-x^2}}{x}$.
{: start="3"}

</details>

**Advanced.**

5. Prove that $\sinh$ is injective and find its inverse: $\operatorname{arsinh}x=\ln\left(x+\sqrt{x^2+1}\right)$.
6. Prove $\arctan x+\arctan\tfrac1x=\tfrac\pi2$ for $x>0$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\sinh$ is the sum of the strictly increasing functions $\tfrac12e^x$ and $-\tfrac12e^{-x}$. Solve $y=\tfrac{e^x-e^{-x}}2$: with $u=e^x$, $u^2-2yu-1=0$; take the positive root $u=y+\sqrt{y^2+1}$.
6. Let $\theta=\arctan x\in(0,\tfrac\pi2)$. Then $\tan(\tfrac\pi2-\theta)=\cot\theta=\tfrac1x$ and $\tfrac\pi2-\theta\in(0,\tfrac\pi2)$, so $\arctan\tfrac1x=\tfrac\pi2-\theta$.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Find the fundamental (smallest positive) period of $f(x) = \cos\dfrac{x}{2} - \sin\dfrac{x}{3}$.
8. Solve the equation $\sinh x = 2\cosh x - 2$.
9. Simplify $\sin(2\arctan x)$ ($x \in \mathbb{R}$) and $\cos(2\arccos x)$ ($\lvert x\rvert \le 1$) in terms of $x$.
10. Find the domain and range of $f(x) = \arcsin\left(\dfrac{2x}{1 + x^2}\right)$.
11. Solve the equation $\log_2(x - 1) + \log_4(x + 1)^2 = 2$.
12. Prove $\cosh(x + y) = \cosh x\cosh y + \sinh x\sinh y$ and find the logarithmic formula for $\operatorname{artanh} x$ on $(-1, 1)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. The period of $\cos\tfrac{x}{2}$ is $4\pi$ and of $\sin\tfrac{x}{3}$ is $6\pi$. Their least common multiple is $T = 12\pi$.
8. Using definitions: $\tfrac{e^x - e^{-x}}{2} = e^x + e^{-x} - 2 \iff e^{2x} - 4e^x + 3 = 0 \iff e^x \in \lbrace 1, 3\rbrace $, so $x = 0$ or $x = \ln 3$.
9. Set $\theta = \arctan x$: $\sin 2\theta = \dfrac{2\tan\theta}{1 + \tan^2\theta} = \dfrac{2x}{1 + x^2}$. Set $\varphi = \arccos x$: $\cos 2\varphi = 2\cos^2\varphi - 1 = 2x^2 - 1$.
10. Since $\left\lvert\dfrac{2x}{1+x^2}\right\rvert \le 1$ for all $x \in \mathbb{R}$ and the fraction attains every value in $[-1, 1]$, the domain is $\mathbb{R}$ and the range is $\left[-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right]$.
11. Domain $x > 1$. Then $\log_4(x+1)^2 = \log_2(x+1)$, so $\log_2(x^2 - 1) = 2 \iff x^2 = 5$, giving $x = \sqrt{5}$.
12. Expand $\cosh x\cosh y + \sinh x\sinh y = \tfrac{1}{4}(e^{x+y} + e^{-x-y} + e^{x-y} + e^{y-x} + e^{x+y} + e^{-x-y} - e^{x-y} - e^{y-x}) = \cosh(x+y)$. Solving $x = \tfrac{e^y - e^{-y}}{e^y + e^{-y}}$ gives $e^{2y} = \tfrac{1+x}{1-x}$, so $\operatorname{artanh} x = \tfrac{1}{2}\ln\dfrac{1+x}{1-x}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Elementary functions: built from polynomials, exponentials, logarithms, trigonometric and inverse trigonometric functions by arithmetic and composition.
- $\ln$ is the inverse of $e^x$: $\ln(uv)=\ln u+\ln v$, $\ln u^r=r\ln u$, $\log_a u=\ln u/\ln a$.
- Inverse trigonometric functions are inverses on a restricted domain: $\arcsin$ takes values in $[-\tfrac\pi2,\tfrac\pi2]$, $\arccos$ in $[0,\pi]$.
- $\cosh^2x-\sinh^2x=1$; sigmoid, tanh and ReLU are elementary functions.
</div>
