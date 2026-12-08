---
layout: post
title: "Monotonicity and extrema"
chapter: '03'
order: 1
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Intervals of increase and decrease from the sign of f', critical points, the first and second derivative tests, and the maximum and minimum on a closed interval."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- find where a function increases and decreases from the sign of $f\'$;
- find critical points and classify maxima and minima with the first or second derivative test;
- find the largest and smallest values of a continuous function on a closed interval;
- apply this to drug concentration in the blood and to profit.

</div>

## Why this lesson

After a dose, the drug concentration in the blood over time (hours) is modelled by $C(t)=5te^{-0.5t}$ (mg/L). It rises, then falls. A doctor needs to know when the concentration peaks and how high, to stay below the toxic threshold. The sign of the derivative answers this.

## Monotonicity

Corollary 1 of lesson 02_05: on an interval, $f\'>0$ means $f$ is strictly increasing and $f\'<0$ means strictly decreasing. So to see where a function rises or falls, study the sign of $f\'$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Extrema, critical points).** $f$ has a *local maximum* at $c$ if $f(c)\ge f(x)$ for all $x$ near $c$, a *local minimum* if $f(c)\le f(x)$. An interior point $c$ of the domain is a *critical point* if $f\'(c)=0$ or $f\'(c)$ does not exist.
</div>

By Fermat's theorem (lesson 02_05), interior local extrema occur only at critical points. The converse fails: $f(x)=x^3$ has $f\'(0)=0$ but is increasing on all of $\mathbb{R}$, with no extremum.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (First derivative test).** Let $f$ be continuous at a critical point $c$ and differentiable near $c$ (except possibly at $c$).

- If $f\'$ changes from $+$ to $-$ at $c$, $f$ has a local maximum at $c$.
- If $f\'$ changes from $-$ to $+$, $f$ has a local minimum.
- If $f\'$ does not change sign, $c$ is not an extremum.
</div>

<div class="textbook-proof" markdown="1">
**Proof (first case).** There is $\delta>0$ with $f\'>0$ on $(c-\delta,c)$ and $f\'<0$ on $(c,c+\delta)$. For $x\in(c-\delta,c)$, the mean value theorem gives $f(c)-f(x)=f\'(\xi)(c-x)>0$. For $x\in(c,c+\delta)$, $f(x)-f(c)=f\'(\xi)(x-c)<0$. So $f(x)<f(c)$ for all $x\ne c$ near $c$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Second derivative test).** If $f\'(c)=0$ and $f\'\'(c)$ exists: $f\'\'(c)<0$ gives a local maximum; $f\'\'(c)>0$ gives a local minimum. If $f\'\'(c)=0$ the test is inconclusive.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $f\'\'(c)<0$. Since $f\'\'(c)=\lim_{h\to0}\dfrac{f\'(c+h)-f\'(c)}h=\lim_{h\to0}\dfrac{f\'(c+h)}h<0$, sign preservation gives $\dfrac{f\'(c+h)}h<0$ for small nonzero $h$. So $f\'(c+h)<0$ for $h>0$ and $>0$ for $h<0$: $f\'$ changes from $+$ to $-$. Apply Theorem 1.
</div>

The functions $x^4$, $-x^4$, $x^3$ all have $f\'(0)=f\'\'(0)=0$ but give a minimum, a maximum and no extremum. When $f\'\'(c)=0$, go back to the first derivative test.

<div class="textbook-example" markdown="1">
**Example 1.** Study $f(x)=x^3-3x^2-9x+5$.

$f\'(x)=3x^2-6x-9=3(x+1)(x-3)$. Sign table:

| $x$ | $(-\infty,-1)$ | $-1$ | $(-1,3)$ | $3$ | $(3,\infty)$ |
|---|---|---|---|---|---|
| $f\'$ | $+$ | $0$ | $-$ | $0$ | $+$ |
| $f$ | increasing | max $10$ | decreasing | min $-22$ | increasing |

Check with the second derivative test: $f\'\'(x)=6x-6$, $f\'\'(-1)=-12<0$ (maximum), $f\'\'(3)=12>0$ (minimum).
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $f(x)=\lvert x^2-1\rvert$ has critical points at $x=\pm1$ (not differentiable) and $x=0$ ($f\'(0)=0$). It has minima 0 at $\pm1$ and a local maximum 1 at $0$. Points of non-differentiability must be checked too.
</div>

## Maximum and minimum on a closed interval

By the Weierstrass theorem, a continuous function on $[a,b]$ has a maximum and a minimum. They occur at critical points in $(a,b)$ or at the endpoints. Method: evaluate $f$ at all of these and compare.

<div class="textbook-example" markdown="1">
**Example 3.** Maximum and minimum of $f(x)=x^3-3x^2-9x+5$ on $[-2,4]$.

Critical points in the interval: $-1$, $3$. Values: $f(-2)=3$, $f(-1)=10$, $f(3)=-22$, $f(4)=-15$. So the maximum is $10$ at $x=-1$ and the minimum $-22$ at $x=3$. On $[-2,0]$: compare $f(-2)=3$, $f(-1)=10$, $f(0)=5$, so the minimum is $3$ at the endpoint $x=-2$. Endpoints can carry the global extremum.
</div>

## Short video

{% include reel.html src="monotone-extrema-probe.mp4" caption="Tangents coloured by the sign of the slope: f′ > 0 increasing, f′ < 0 decreasing; critical points, the sign-change test, x³ and |x|, the closed interval [−2, 3] and a thrown ball (silent video, 3 min 4 s)." %}

## Applications

**Medicine: peak concentration.** $C\'(t)=5e^{-0.5t}(1-0.5t)$ vanishes at $t=2$; $C\'>0$ for $t<2$ and $<0$ for $t>2$. The peak is at 2 hours, with $C(2)=10e^{-1}\approx3.68$ mg/L.

**Economics: maximum profit.** Profit $P(q)=-0.5q^2+80q-500$ (million VND, $q$ in thousands of units) has $P\'(q)=-q+80$, changing from $+$ to $-$ at $q=80$. Maximum profit $P(80)=2700$. There marginal revenue equals marginal cost: the "MR = MC" rule of economics.

## Exercises

**Basic.**

1. Find the intervals of monotonicity and the extrema of $f(x)=x^4-2x^2$.
2. Find the maximum and minimum of $f(x)=x^2-4x+1$ on $[0,5]$.

<details markdown="1">
<summary>Answers</summary>

1. $f\'=4x(x-1)(x+1)$. Decreasing on $(-\infty,-1)$ and $(0,1)$, increasing on $(-1,0)$ and $(1,\infty)$. Minimum $-1$ at $\pm1$, maximum $0$ at $0$.
2. $f(0)=1$, $f(2)=-3$, $f(5)=6$. Maximum $6$, minimum $-3$.

</details>

**Intermediate.**

3. Find the extrema of $f(x)=x^{2/3}(x-5)$.
4. Find the extrema of $f(x)=x\ln x$ on $(0,\infty)$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $f\'=\dfrac{5(x-2)}{3x^{1/3}}$. Critical points $0$ (not differentiable) and $2$. Maximum $0$ at $x=0$; minimum $f(2)=-3\cdot2^{2/3}\approx-4.76$.
4. $f\'=\ln x+1=0$ at $x=\tfrac1e$; minimum $-\tfrac1e$.
{: start="3"}

</details>

**Advanced.**

5. Prove $e^x>1+x+\dfrac{x^2}2$ for all $x>0$ using monotonicity.
6. Find $a$ such that $f(x)=x^3+ax^2+3x$ is increasing on all of $\mathbb{R}$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $g(x)=e^x-1-x-\tfrac{x^2}2$ has $g(0)=0$ and $g\'(x)=e^x-1-x>0$ for $x>0$ (lesson 02_05).
6. Need $f\'=3x^2+2ax+3\ge0$ for all $x$: $a^2-9\le0$, i.e. $\lvert a\rvert\le3$.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Find the intervals of monotonicity and local extrema of $f(x) = \dfrac{x}{x^2 + 1}$.
8. Find the global maximum and minimum of $f(x) = x - 2\sin x$ on $[0, \pi]$.
9. Find the local extrema of $f(x) = x^2 e^{-x}$.
10. Find all values of $m$ for which $f(x) = \dfrac{x^2 + mx + 1}{x + 1}$ has both a local maximum and a local minimum.
11. Prove the inequality $x - \dfrac{x^3}{6} < \sin x < x$ for all $x > 0$.
12. Compare $e^\pi$ and $\pi^e$ by studying the monotonicity of $f(x) = \dfrac{\ln x}{x}$ on $(0, +\infty)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $f\'(x) = \dfrac{1 - x^2}{(x^2 + 1)^2}$: decreasing on $(-\infty, -1)$ and $(1, +\infty)$, increasing on $(-1, 1)$. Local min $-\tfrac{1}{2}$ at $x = -1$; local max $\tfrac{1}{2}$ at $x = 1$.
8. $f\'(x) = 1 - 2\cos x = 0 \implies x = \tfrac{\pi}{3}$. Compare $f(0) = 0$, $f(\tfrac{\pi}{3}) = \tfrac{\pi}{3} - \sqrt{3}$, $f(\pi) = \pi$: $\min = \tfrac{\pi}{3} - \sqrt{3}$, $\max = \pi$.
9. $f\'(x) = x(2 - x)e^{-x}$: local min $0$ at $x = 0$, local max $4e^{-2}$ at $x = 2$.
10. $f\'(x) = \dfrac{x^2 + 2x + m - 1}{(x + 1)^2}$ ($x \ne -1$). The numerator needs two distinct roots $\ne -1$: $\Delta\' = 2 - m > 0 \iff m < 2$ (which also ensures the numerator is $m - 2 \ne 0$ at $x = -1$).
11. Set $g_1(x) = x - \sin x$ ($g_1\' = 1 - \cos x \ge 0$) to get $\sin x < x$. Set $g_2(x) = \sin x - x + \tfrac{x^3}{6}$; then $g_2\'\'(x) = x - \sin x > 0$, so $g_2\'(x) > g_2\'(0) = 0$, hence $g_2(x) > 0$.
12. $f\'(x) = \dfrac{1 - \ln x}{x^2}$ changes sign from positive to negative at $x = e$, so $e$ is the unique global maximum. Since $\pi \ne e$, $\tfrac{\ln\pi}{\pi} < \tfrac{\ln e}{e} \implies \pi^e < e^\pi$.
{: start="7"}

</details>

## Demidovich Corner: Proving Inequalities via Derivatives

A classic technique in Demidovich (Ch. 3, Sec. 1, Problems 857–860) is proving $f(x) > g(x)$ on $(a, b)$ by setting $h(x) = f(x) - g(x)$ and showing $h(a) \ge 0$ with $h'(x) > 0$.

<div class="textbook-example" markdown="1">
**Demidovich Example (Problems 857–858).** Prove that $x - \dfrac{x^3}{6} < \sin x < x$ for all $x > 0$.

- Let $h_1(x) = x - \sin x$: $h_1(0) = 0$ and $h_1'(x) = 1 - \cos x \ge 0$ (zero only at isolated points), so $h_1(x) > 0$ for $x > 0$, giving $\sin x < x$.
- Let $h_2(x) = \sin x - x + \dfrac{x^3}{6}$: $h_2(0) = 0$ and $h_2'(x) = \cos x - 1 + \dfrac{x^2}{2}$. Since $h_2'(0) = 0$ and $h_2''(x) = x - \sin x > 0$, we get $h_2'(x) > 0$ and thus $h_2(x) > 0$ for all $x > 0$.
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The sign of $f\'$ gives the intervals of increase and decrease. Interior local extrema occur only at critical points ($f\'=0$ or undefined).
- First derivative test: $+\to-$ is a maximum, $-\to+$ a minimum. Second: $f\'\'(c)<0$ maximum, $>0$ minimum, $=0$ inconclusive.
- Extremes on a closed interval: compare values at critical points and both endpoints.
</div>
