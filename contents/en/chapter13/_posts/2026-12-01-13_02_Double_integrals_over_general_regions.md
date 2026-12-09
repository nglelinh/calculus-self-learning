---
layout: post
title: "Double integrals over general regions"
chapter: '13'
order: 2
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "Type I and type II regions, reading limits from a sketch, reversing the order of integration to handle integrals with no elementary antiderivative; areas and probabilities of pairs of random variables."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- describe a planar region as type I ($y$ between two graphs) or type II ($x$ between two graphs);
- read the limits from a sketch and compute the iterated integral;
- reverse the order of integration;
- compute probabilities for a pair of random variables.

</div>

## Why this lesson

Real regions are rarely rectangles: a triangular plate, the region between two curves, the event $X<Y$. We need a way to set the limits, and sometimes changing the order of integration turns an impossible integral into an easy one.

## Type I and type II regions

![Double integral over Type-I region]({{ site.baseurl }}/img/chapter13/13_02_general_region_slicing.svg)
*On a Type-I region, inner integration runs vertically from $y = g_1(x)$ to $y = g_2(x)$ while $x$ spans $[a, b]$.*

<div class="textbook-definition" markdown="1">
**Definition.** A **type I** region is $D=\lbrace a\le x\le b,\ g_1(x)\le y\le g_2(x)\rbrace$. A **type II** region is $D=\lbrace c\le y\le d,\ h_1(y)\le x\le h_2(y)\rbrace$. For $f$ defined on $D$, set $\iint_Df\,dA=\iint_R\tilde f\,dA$, where $R\supset D$ is a rectangle and $\tilde f$ equals $f$ on $D$ and 0 outside $D$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f$ is continuous on a type I region with continuous $g_1$, $g_2$, then

$$\iint_Df\,dA=\int_a^b\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\,dx,$$

and similarly for type II regions.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch).** Apply Fubini to $\tilde f$ on $R=[a,b]\times[c,d]$: for fixed $x$, $\tilde f(x,\cdot)$ equals $f(x,\cdot)$ on $[g_1(x),g_2(x)]$ and 0 elsewhere, so the inner integral is $\int_{g_1(x)}^{g_2(x)}f\,dy$. The function $\tilde f$ is discontinuous only on the two graphs $y=g_k(x)$, which have zero area; Fubini's theorem still holds in this case (proved in real analysis courses).
</div>

**Setting the limits (type I).** Sketch the region. Fix an $x$ and draw a vertical line through the region: it enters at $y=g_1(x)$ and leaves at $y=g_2(x)$. Then let $x$ run from its smallest to its largest value on the region.

{% include interactive-frame.html path="interactives/chapter13/double-integral-en.html" title="Limits of a double integral and changing the order" description="Move a vertical or horizontal cut to read the inner limits; both orders agree." height="700px" %}

<div class="textbook-example" markdown="1">
**Example 1.** $\iint_D(x+2y)\,dA$, where $D$ is the region between $y=2x^2$ and $y=1+x^2$. The curves meet at $x=\pm1$, and $1+x^2\ge2x^2$ on $[-1,1]$:

$$\int_{-1}^1\int_{2x^2}^{1+x^2}(x+2y)\,dy\,dx=\int_{-1}^1\big(-3x^4-x^3+2x^2+x+1\big)dx=-\frac65+\frac43+2=\frac{32}{15}.$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (Reversing the order).** $\int_0^1\int_x^1\sin(y^2)\,dy\,dx$: $\sin(y^2)$ has no elementary antiderivative. The region is the triangle $0\le x\le y\le1$; written as type II:

$$\int_0^1\int_0^y\sin(y^2)\,dx\,dy=\int_0^1y\sin(y^2)\,dy=\frac{1-\cos1}2\approx0.2298.$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Area).** The area of $D$ is $\iint_D1\,dA$. The region between $y=x^2$ and $y=x$: $\int_0^1(x-x^2)\,dx=\tfrac16$.
</div>

## Application: probabilities for a pair of random variables

If $(X,Y)$ has joint density $p(x,y)$, then $P\big((X,Y)\in D\big)=\iint_Dp\,dA$.

- $X$, $Y$ independent and uniform on $[0,1]$ ($p=1$ on the square): $P(Y\le X^2)=\int_0^1x^2\,dx=\tfrac13$.
- Waiting times $X$, $Y$ of two independent exponential events, $p=e^{-x-y}$ for $x,y\ge0$: $P(X<Y)=\int_0^\infty\int_x^\infty e^{-x-y}\,dy\,dx=\int_0^\infty e^{-2x}\,dx=\tfrac12$, as symmetry predicts.

## Exercises

**Basic.**

1. $\iint_Dxy\,dA$, where $D$ is the triangle $0\le y\le x\le1$.
2. The area of the region between $y=x^2$ and $y=2x$.

<details markdown="1">
<summary>Answers</summary>

1. $\int_0^1x\cdot\tfrac{x^2}2\,dx=\tfrac18$.
2. $\int_0^2(2x-x^2)\,dx=\tfrac43$.

</details>

**Intermediate.**

3. Compute $\int_0^1\int_{\sqrt y}^1e^{x^3}\,dx\,dy$ by reversing the order.
4. Compute $\int_0^2\int_{y/2}^1e^{x^2}\,dx\,dy$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. The region is $0\le y\le x^2$, $0\le x\le1$: $\int_0^1x^2e^{x^3}\,dx=\tfrac{e-1}3$.
4. The region is $0\le y\le2x$, $0\le x\le1$: $\int_0^12xe^{x^2}\,dx=e-1$.
{: start="3"}

</details>

**Advanced.**

5. Find the volume of the tetrahedron $x,y,z\ge0$, $x+y+z\le1$ as the double integral of $1-x-y$.
6. $X$, $Y$ are independent and uniform on $[0,1]$. Find $P(X+Y\le1)$ and $P(XY\le\tfrac12)$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\int_0^1\int_0^{1-x}(1-x-y)\,dy\,dx=\int_0^1\tfrac{(1-x)^2}2\,dx=\tfrac16$.
6. $\tfrac12$. $P(XY>\tfrac12)=\int_{1/2}^1\big(1-\tfrac1{2x}\big)dx=\tfrac12-\tfrac{\ln2}2$, so $P(XY\le\tfrac12)=\tfrac12+\tfrac{\ln2}2\approx0.847$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Evaluate $\iint_D(x+2y)\,dA$ where $D$ is bounded by $y=x^2$ and $y=x+2$.
8. Reverse the order of integration in $\int_0^1\int_{x^2}^{2-x}f(x,y)\,dy\,dx$.
9. Evaluate $\int_0^1\int_y^1\dfrac{\sin x}{x}\,dx\,dy$ by reversing the order of integration.
10. Evaluate $\iint_D\dfrac xy\,dA$ where $D$ is bounded by $y=x$, $y=2x$, $x=1$, and $x=2$.
11. Evaluate $\iint_D(x^2+y^2)\,dA$ where $D$ is the region bounded by $y=x^2$ and $x=y^2$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. Intersections at $x=-1,2$: $\int_{-1}^2\int_{x^2}^{x+2}(x+2y)\,dy\,dx=\dfrac{333}{20}$.
8. Split $y$ into $[0,1]$ and $[1,2]$: $\int_0^1\int_0^{\sqrt y}f(x,y)\,dx\,dy+\int_1^2\int_0^{2-y}f(x,y)\,dx\,dy$.
9. Region $0\le y\le x\le1$: $\int_0^1\int_0^x\tfrac{\sin x}{x}\,dy\,dx=\int_0^1\sin x\,dx=1-\cos1$.
10. $\int_1^2\int_x^{2x}\tfrac xy\,dy\,dx=\int_1^2 x\ln2\,dx=\tfrac32\ln2$.
11. Region $0\le x\le1$, $x^2\le y\le\sqrt x$: $\int_0^1\big(x^2(\sqrt x-x^2)+\tfrac{x^{3/2}-x^6}{3}\big)\,dx=\dfrac{6}{35}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Type I: $y$ runs between two graphs of $x$; type II the other way round.
- Set the limits by drawing a cut through the region.
- Reversing the order can turn an impossible integral into an easy one.
- Probabilities of $(X,Y)$ are double integrals of the joint density.
</div>
