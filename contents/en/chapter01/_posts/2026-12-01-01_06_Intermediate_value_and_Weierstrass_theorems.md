---
layout: post
title: "The intermediate value theorem and the Weierstrass theorem"
chapter: '01'
order: 6
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "A continuous function on a closed interval takes every intermediate value and attains its maximum and minimum; the bisection method; an introduction to uniform continuity."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the intermediate value theorem and prove it using the supremum;
- use it to show that an equation has a root and locate the root by bisection;
- state the Weierstrass theorem and show why a closed, bounded interval is needed;
- tell continuity from uniform continuity using $x^2$ on $[0,1]$ and $\tfrac1x$ on $(0,1]$.

</div>

## Why this lesson

The equation $x^3+x-1=0$ has no easy formula for its root. But $f(0)=-1<0$ and $f(1)=1>0$. The graph of a continuous function going from below the $x$-axis to above it must cross the axis somewhere. The intermediate value theorem turns this intuition into a certainty, and also gives an algorithm that finds the root to any accuracy.

## The intermediate value theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Intermediate value theorem).** Let $f$ be continuous on $[a,b]$ and let $y$ lie between $f(a)$ and $f(b)$. Then there is $c\in[a,b]$ with $f(c)=y$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Consider $f(a)<y<f(b)$ (the other cases are similar or trivial). Let $S=\lbrace x\in[a,b]\mid f(x)<y\rbrace$. $S$ is nonempty (it contains $a$) and bounded above by $b$, so by completeness $c=\sup S\in[a,b]$ exists.

- Suppose $f(c)<y$. Then $c\ne b$. By continuity at $c$ there is $\delta>0$ with $f(x)<y$ for all $x\in[c,c+\delta)\cap[a,b]$. These points lie in $S$ and exceed $c$, contradicting $c=\sup S$.
- Suppose $f(c)>y$. Then $c\ne a$. By continuity there is $\delta>0$ with $f(x)>y$ for all $x\in(c-\delta,c]$. So no point of $S$ lies in $(c-\delta,c]$, and every point of $S$ is $\le c$; hence $c-\delta$ is an upper bound of $S$ smaller than $c$. Contradiction.

So $f(c)=y$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1 (Bolzano).** If $f$ is continuous on $[a,b]$ and $f(a)f(b)<0$, then $f(x)=0$ has a root in $(a,b)$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Bisection).** Locate the root of $f(x)=x^3+x-1$ on $[0,1]$.

At each step take the midpoint $c$ and keep the half on which $f$ changes sign.

| step | interval | $c$ | $f(c)$ |
|---|---|---|---|
| 1 | $[0,\,1]$ | 0.5 | $-0.375$ |
| 2 | $[0.5,\,1]$ | 0.75 | $0.171875$ |
| 3 | $[0.5,\,0.75]$ | 0.625 | $-0.130859$ |
| 4 | $[0.625,\,0.75]$ | 0.6875 | $0.012451$ |
| 5 | $[0.625,\,0.6875]$ | 0.65625 | $-0.061127$ |
| 6 | $[0.65625,\,0.6875]$ | 0.671875 | $-0.024830$ |

After 6 steps the root lies in $[0.671875,\,0.6875]$, of length $2^{-6}\approx0.0156$. After $n$ steps the error is at most $2^{-n}$; an error below $10^{-6}$ needs $n=20$ steps. The true root is $x\approx0.682328$. Since $f$ is strictly increasing, it is the only root.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Show that $\cos x=x$ has a root in $(0,1)$.

Let $g(x)=\cos x-x$, which is continuous. $g(0)=1>0$, $g(1)=\cos1-1\approx-0.4597<0$. By Corollary 1 there is a root.
</div>

## The Weierstrass theorem

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Weierstrass extreme value theorem).** If $f$ is continuous on $[a,b]$, then $f$ is bounded and attains a maximum and a minimum there: there are $x_1,x_2\in[a,b]$ with $f(x_1)\le f(x)\le f(x_2)$ for all $x\in[a,b]$.
</div>

The proof needs the Bolzano–Weierstrass theorem on convergent subsequences, so it waits until chapter 7. What matters here is that each hypothesis is needed:

- *Open interval:* $f(x)=x$ on $(0,1)$ is continuous but has no maximum or minimum.
- *Unbounded interval:* $f(x)=x$ on $[0,\infty)$ has no maximum.
- *Not continuous:* $f(x)=\tfrac1x$ for $x\in(0,1]$, $f(0)=0$, is defined on $[0,1]$ but unbounded.

Together the two theorems say: a continuous function maps $[a,b]$ onto an interval $[m,M]$, where $m,M$ are its minimum and maximum.

## Uniform continuity

In the definition of continuity at $a$, $\delta$ may depend on both $\varepsilon$ and $a$. For $f(x)=\tfrac1x$ on $(0,1]$ the graph gets steeper near 0, so $\delta$ must shrink there. Uniform continuity asks for one $\delta$ that works at every point.

<div class="textbook-definition" markdown="1">
**Definition 1 (Uniform continuity).** $f$ is *uniformly continuous* on a set $I$ if

$$\forall\varepsilon>0\ \exists\delta>0\ \forall x,y\in I:\ \lvert x-y\rvert<\delta\Rightarrow\lvert f(x)-f(y)\rvert<\varepsilon .$$

</div>

<div class="textbook-example" markdown="1">
**Example 3.**

- $f(x)=x^2$ on $[0,1]$: $\lvert x^2-y^2\rvert=\lvert x+y\rvert\,\lvert x-y\rvert\le2\lvert x-y\rvert$. Choose $\delta=\tfrac\varepsilon2$, independent of the point. Uniformly continuous.
- $f(x)=\tfrac1x$ on $(0,1]$: take $x=\tfrac1n$, $y=\tfrac1{n+1}$. Then $\lvert x-y\rvert=\tfrac1{n(n+1)}\to0$ but $\lvert f(x)-f(y)\rvert=1$. For $\varepsilon=1$ no single $\delta$ works everywhere. Continuous but not uniformly continuous.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Cantor).** A function continuous on $[a,b]$ is uniformly continuous there.
</div>

Cantor's theorem is proved in chapter 7 and is the reason continuous functions on closed intervals are integrable (chapter 4).

## Interactive

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta-en.html" title="Continuity and uniform continuity" description="Pick 1/x and watch the largest δ drop to 0 as a → 0 (right panel)." height="760px" %}

## Applications

**Computing: bisection is the most reliable root finder.** The `bisect` routine in numerical libraries (e.g. `scipy.optimize.bisect`) does exactly Example 1. It is slower than Newton's method (chapter 3) but always converges when $f$ is continuous and changes sign, so it is often used to bracket a root first.

**Physics: two antipodal points with the same temperature.** On any great circle of the Earth (the equator, say) there are always two diametrically opposite points with the same temperature. Let $T(\theta)$ be the temperature at angle $\theta$, continuous and $2\pi$-periodic, and set $g(\theta)=T(\theta)-T(\theta+\pi)$. Then $g(\pi)=T(\pi)-T(2\pi)=-g(0)$. If $g(0)=0$ we are done; otherwise $g(0)$ and $g(\pi)$ have opposite signs and Corollary 1 gives $\theta$ with $g(\theta)=0$.

**Economics: an optimum exists.** A profit function continuous in output $q\in[0,q_{\max}]$ certainly has a profit-maximising output (Theorem 2). This must be known before searching for it with derivatives in chapter 3.

## Exercises

**Basic.**

1. Show that $x^5-3x+1=0$ has a root in $(0,1)$.
2. Does $f(x)=\tfrac1{x^2}$ on $[-1,1]\setminus\lbrace 0\rbrace$ have a maximum? Why is there no contradiction with Theorem 2?

<details markdown="1">
<summary>Answers</summary>

1. $f(0)=1>0$, $f(1)=-1<0$.
2. No maximum (it is unbounded). The domain is not a closed interval and the function is undefined at 0.

</details>

**Intermediate.**

3. Do 4 bisection steps for $\cos x=x$ on $[0,1]$. Which interval contains the root?
4. Prove that every polynomial of odd degree has at least one real root.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Midpoints: 0.5 ($g>0$), 0.75 ($g<0$), 0.625 ($g>0$), 0.6875 ($g>0$). The root is in $[0.6875,\,0.75]$ (true root $\approx0.7391$).
4. With $a_n>0$: $p(x)\to+\infty$ as $x\to+\infty$ and $\to-\infty$ as $x\to-\infty$. Pick $b$ large with $p(b)>0$ and $a$ very negative with $p(a)<0$; apply Corollary 1.
{: start="3"}

</details>

**Advanced.**

5. Let $f:[0,1]\to[0,1]$ be continuous. Prove there is $c$ with $f(c)=c$ (a fixed point).
6. Prove that $f(x)=\sqrt x$ is uniformly continuous on $[0,\infty)$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Consider $g(x)=f(x)-x$: $g(0)=f(0)\ge0$, $g(1)=f(1)-1\le0$.
6. Show $\lvert\sqrt x-\sqrt y\rvert\le\sqrt{\lvert x-y\rvert}$ (square both sides, assuming $x\ge y$). Choose $\delta=\varepsilon^2$.
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 1)

Ten classic Limits & Continuity problems from Demidovich (Ch. 1, Sec. 3–5):

1. Evaluate $\lim_{x\to\infty}\dfrac{(2x-3)^{20}(3x+2)^{30}}{(2x+1)^{50}}$.
2. Evaluate $\lim_{x\to 2}\dfrac{x^3 - 8}{x^2 - 4}$.
3. Evaluate $\lim_{x\to\infty}\left(\sqrt{x^2 + ax} - \sqrt{x^2 + bx}\right)$.
4. Evaluate $\lim_{x\to 0}\dfrac{\sqrt{1 + \tan x} - \sqrt{1 + \sin x}}{x^3}$.
5. Evaluate $\lim_{x\to 0}\dfrac{1 - \cos x\sqrt{\cos 2x}}{x^2}$.
6. Evaluate $\lim_{x\to\infty}\left(\dfrac{x^2 + 1}{x^2 - 1}\right)^{x^2}$.
7. Evaluate $\lim_{x\to 0}\dfrac{a^x - b^x}{x}$ ($a, b > 0$).
8. Find $a$ so that $f(x) = \dfrac{\sin 3x}{x}$ ($x \ne 0$), $f(0) = a$ is continuous at $0$.
9. Classify the discontinuity of $f(x) = \dfrac{1}{1 + e^{1/x}}$ at $x = 0$.
10. Prove that $x^5 - 3x = 1$ has at least one root in $(1, 2)$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 1)</summary>

1. $(3/2)^{30}$.
2. $3$.
3. $(a - b)/2$.
4. $1/4$.
5. $3/2$.
6. $e^2$.
7. $\ln(a/b)$.
8. $a = 3$.
9. Jump discontinuity: right limit $0$, left limit $1$.
10. $g(1) = -3 < 0 < 25 = g(2)$ with $g$ continuous.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Intermediate value theorem: a continuous function on a closed interval takes every value between $f(a)$ and $f(b)$. The proof uses the supremum.
- Consequence: if $f(a)f(b)<0$ there is a root in $(a,b)$; $n$ bisection steps give error $\le(b-a)2^{-n}$.
- Weierstrass: a continuous function on a closed, bounded interval attains its maximum and minimum. Drop any hypothesis and there is a counterexample.
- Uniform continuity: one $\delta$ for all points. $\tfrac1x$ on $(0,1]$ is not uniformly continuous; continuous functions on closed intervals are (Cantor).
</div>
