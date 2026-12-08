---
layout: post
title: "The definite integral and its properties"
chapter: '04'
order: 2
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The definite integral as a limit of Riemann sums, which functions are integrable, and the linearity, additivity, comparison and symmetry properties."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the definition of the definite integral through Riemann sums;
- know that continuous and monotone functions on a closed interval are integrable, and that some bounded functions are not;
- use linearity, additivity over intervals, comparison and symmetry to compute or estimate integrals;
- tell displacement apart from distance travelled.

</div>

## Why this lesson

In lesson 04_01 the Riemann sums of $x^2$ on $[0,1]$ approached $1/3$ for all three sample-point rules. We want a definition that does not depend on how we partition or pick sample points, and rules of computation so that we do not have to take a limit of sums every time.

## Definition

For a partition $P$, let $\lVert P\rVert=\max_i\Delta x_i$ be its mesh (the largest step).

<div class="textbook-definition" markdown="1">
**Definition 1 (Definite integral).** A function $f$ on $[a,b]$ is (Riemann) integrable if there is a number $I$ such that for every $\varepsilon>0$ there is $\delta>0$ with $\left\lvert\sum f(\xi_i)\Delta x_i-I\right\rvert<\varepsilon$ for every Riemann sum with $\lVert P\rVert<\delta$, whatever the sample points. Then

$$\int_a^b f(x)\,dx=I=\lim_{\lVert P\rVert\to0}\sum_{i=1}^n f(\xi_i)\,\Delta x_i .$$

</div>

The sign $\int$ is an elongated S (sum), and $dx$ recalls $\Delta x$. The variable $x$ is a dummy variable: $\int_a^bf(x)\,dx=\int_a^bf(t)\,dt$.

Conventions: $\int_a^af=0$ and $\int_b^af=-\int_a^bf$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Integrable functions).** On a closed interval $[a,b]$:

1. continuous functions are integrable;
2. monotone functions are integrable;
3. bounded functions with finitely many discontinuities are integrable, and changing the values at finitely many points does not change the integral.

Integrable functions are bounded.
</div>

The proof of part 1 uses uniform continuity (lesson 01_06) and is left as further reading. Part 2 for uniform partitions follows from theorem 1 of lesson 04_01: every Riemann sum lies between $L_n$ and $R_n$, which differ by $\lvert f(b)-f(a)\rvert(b-a)/n\to0$.

<div class="content-box warning-box textbook-block" markdown="1">
**A bounded function that is not integrable.** The Dirichlet function is $D(x)=1$ for rational $x$ and $D(x)=0$ for irrational $x$. On $[0,1]$ every subinterval contains both rationals and irrationals. Choosing all $\xi_i$ rational gives Riemann sum 1; choosing all $\xi_i$ irrational gives 0. There is no common limit, so $D$ is not Riemann integrable.
</div>

## Properties

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Properties of the integral).** Let $f,g$ be integrable on the relevant intervals and $c$ a constant.

1. Linearity: $\int_a^b(f+g)=\int_a^bf+\int_a^bg$ and $\int_a^bcf=c\int_a^bf$.
2. Additivity: $\int_a^bf=\int_a^cf+\int_c^bf$ for all $a,b,c$ (when the integrals exist).
3. Comparison: if $f\le g$ on $[a,b]$ ($a<b$) then $\int_a^bf\le\int_a^bg$.
4. Bounds: if $m\le f\le M$ on $[a,b]$ then $m(b-a)\le\int_a^bf\le M(b-a)$.
5. $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (1, 3, 4).** For the same partition and sample points, $\sum(f+g)(\xi_i)\Delta x_i=\sum f(\xi_i)\Delta x_i+\sum g(\xi_i)\Delta x_i$ and $\sum cf(\xi_i)\Delta x_i=c\sum f(\xi_i)\Delta x_i$. Letting $\lVert P\rVert\to0$ gives (1). If $f\le g$, each Riemann sum of $f$ is at most the corresponding sum of $g$, and limits preserve $\le$, giving (3). Applying (3) to $m\le f\le M$ and using $\int_a^bm\,dx=m(b-a)$ gives (4).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Symmetry).** Let $f$ be integrable on $[-a,a]$.

- If $f$ is odd, $\int_{-a}^af=0$.
- If $f$ is even, $\int_{-a}^af=2\int_0^af$.
</div>

Reason: with a partition symmetric about 0 and symmetric sample points, the terms of the Riemann sum on the two sides cancel (odd) or are equal (even).

<div class="textbook-example" markdown="1">
**Example 1 (Geometry).**

- $\int_0^2(2x+1)\,dx$ is the area of a trapezoid with parallel sides $f(0)=1$, $f(2)=5$ and height 2: $\dfrac{1+5}2\cdot2=6$.
- $\int_{-2}^2\sqrt{4-x^2}\,dx$ is the area of a half disc of radius 2: $2\pi$.
- $\int_{-1}^1x^3\,dx=0$ because $x^3$ is odd.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Linearity).** We know $\int_0^1x^2\,dx=\tfrac13$ and $\int_0^1x\,dx=\tfrac12$ (lesson 04_01). So

$$\int_0^1(3x^2-2x+5)\,dx=3\cdot\tfrac13-2\cdot\tfrac12+5\cdot1=5 .$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Estimation).** On $[0,1]$, $e^{-1}\le e^{-x^2}\le1$, so

$$0.367\approx e^{-1}\le\int_0^1e^{-x^2}\,dx\le1 .$$

This integral has no elementary antiderivative; its value is about $0.7468$ (lesson 04_05).
</div>

## Applications

**Physics: displacement and distance.** A particle moves on a line with velocity $v(t)=t-2$ (m/s), $0\le t\le4$. The displacement is $\int_0^4v\,dt$: two triangles of area $2$ (below the axis for $0\le t\le2$) and $2$ (above), so the displacement is $-2+2=0$ and the particle returns to its start. The distance travelled is $\int_0^4\lvert v\rvert\,dt=4$ m.

**Machine learning and probability: densities.** A continuous random variable $X$ has a density $p(x)\ge0$ with $\int_{-\infty}^{\infty}p=1$, and $P(a\le X\le b)=\int_a^bp(x)\,dx$. If $X$ is uniform on $[0,10]$, then $p=0.1$ on $[0,10]$ and $P(2\le X\le5)=0.1\cdot3=0.3$. Additivity over intervals corresponds to adding probabilities of disjoint intervals.

**Economics.** Total revenue from time $t=a$ to $t=b$, given the revenue rate $r(t)$ (VND/day), is $\int_a^br(t)\,dt$; additivity lets us add up revenue quarter by quarter.

## Exercises

**Basic.**

1. Compute $\int_0^3\lvert x-1\rvert\,dx$ geometrically.
2. Given $\int_0^2f=3$ and $\int_0^5f=7$, find $\int_2^5f$ and $\int_5^22f$.

<details markdown="1">
<summary>Answers</summary>

1. Two triangles: $\tfrac12\cdot1\cdot1+\tfrac12\cdot2\cdot2=2.5$.
2. $\int_2^5f=7-3=4$; $\int_5^22f=-2\cdot4=-8$.

</details>

**Intermediate.**

3. Show that $\dfrac12\le\int_1^2\dfrac{dx}x\le1$.
4. Find $\int_{-\pi}^{\pi}x^2\sin x\,dx$ and $\int_{-1}^1(x^5+3)\,dx$ without antiderivatives.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. On $[1,2]$, $\tfrac12\le\tfrac1x\le1$; use the bounds property with $b-a=1$. (The true value is $\ln2\approx0.693$.)
4. $x^2\sin x$ is odd, so the integral is 0. $\int_{-1}^1x^5=0$ and $\int_{-1}^13=6$, total 6.
{: start="3"}

</details>

**Advanced.**

5. Prove $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$ (assume $f$ and $\lvert f\rvert$ are integrable).
6. Let $f$ be continuous with $f\ge0$ on $[a,b]$ and $\int_a^bf=0$. Show $f\equiv0$ on $[a,b]$. Is this still true without continuity?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $-\lvert f\rvert\le f\le\lvert f\rvert$; use comparison.
6. If $f(c)>0$, continuity gives an interval $[c-\delta,c+\delta]\cap[a,b]$ (length $\ell>0$) on which $f\ge f(c)/2$; additivity and comparison give $\int_a^bf\ge\ell f(c)/2>0$. Without continuity it fails: a function equal to 1 at one point and 0 elsewhere has integral 0.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate $\displaystyle\int_{-2}^{2} \left(x^3\cos x + \sqrt{4-x^2}\right)\,dx$ using parity and geometry.
8. Prove the estimate $\dfrac{1}{2} \le \displaystyle\int_0^1 \frac{dx}{\sqrt{4-x^2+x^4}} \le \frac{2}{\sqrt{15}}$.
9. Without evaluating the integrals, compare $I_1=\displaystyle\int_0^1 e^{-x^2}\,dx$ and $I_2=\displaystyle\int_0^1 e^{-x^3}\,dx$.
10. Let $f, g$ be continuous on $[a,b]$. Prove the Cauchy–Schwarz inequality:
$$\left(\int_a^b f(x)g(x)\,dx\right)^2 \le \left(\int_a^b f(x)^2\,dx\right)\left(\int_a^b g(x)^2\,dx\right)$$
by considering $P(t)=\displaystyle\int_a^b \big(f(x)+t\,g(x)\big)^2\,dx \ge 0$ for all $t\in\mathbb{R}$.
11. Prove that $\displaystyle\lim_{n\to\infty}\int_0^1 \frac{x^n}{1+x}\,dx = 0$ using comparison properties of the definite integral.
12. Suppose $f$ is continuous on $\mathbb{R}$ and satisfies $f(x)+f(1-x)=1$ for all $x$. Compute $\displaystyle\int_0^1 f(x)\,dx$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. $x^3\cos x$ is odd on $[-2,2]$ (integral is $0$), and $\int_{-2}^2\sqrt{4-x^2}\,dx$ is the area of a semicircle of radius $2$, giving $2\pi$.
8. On $[0,1]$, $0\le x^2(1-x^2)\le \dfrac{1}{4}$, so $\dfrac{15}{4}\le 4-x^2+x^4\le 4$. Taking reciprocals of square roots and integrating over $[0,1]$ yields the bounds.
9. On $(0,1)$, $x^2 > x^3$, so $e^{-x^2} < e^{-x^3}$; thus $I_1 < I_2$.
10. Expanding $P(t)=At^2+2Bt+C\ge 0$ with $A=\int_a^b g^2\,dx$, $B=\int_a^b fg\,dx$, $C=\int_a^b f^2\,dx$: if $A=0$ then $g\equiv 0$ and $B=0$; if $A>0$ then $\Delta'=B^2-AC\le 0$.
11. On $[0,1]$, $0\le \dfrac{x^n}{1+x}\le x^n$, hence $0\le \int_0^1 \dfrac{x^n}{1+x}\,dx \le \int_0^1 x^n\,dx = \dfrac{1}{n+1}\to 0$.
12. Let $I=\int_0^1 f(x)\,dx = \int_0^1 f(1-x)\,dx$. Adding gives $2I=\int_0^1 [f(x)+f(1-x)]\,dx=1$, so $I=\dfrac{1}{2}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\int_a^bf=\lim_{\lVert P\rVert\to0}\sum f(\xi_i)\Delta x_i$, a limit independent of the sample points.
- Continuous functions, monotone functions and bounded functions with finitely many discontinuities are integrable. The Dirichlet function is not.
- Properties: linearity, additivity, comparison, bounds $m(b-a)\le\int\le M(b-a)$, $\lvert\int f\rvert\le\int\lvert f\rvert$.
- Odd functions on $[-a,a]$ integrate to 0; even functions give twice the integral over $[0,a]$.
- The integral of velocity is displacement; the integral of speed $\lvert v\rvert$ is distance.
</div>
