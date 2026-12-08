---
layout: post
title: "Curve sketching"
chapter: '03'
order: 3
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "A complete procedure: domain, vertical, horizontal and oblique asymptotes, variation table, convexity and inflection points; applied to the Lennard-Jones potential and the logistic curve."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- find an oblique asymptote $y=ax+b$ with two limits;
- study a function completely and sketch its graph with the right shape, without a computer;
- read physical information off a graph: equilibrium position, binding energy, point of fastest growth.

</div>

## Why this lesson

Plotting software only draws the window you choose. The graph of $f(x)=\dfrac{x^2}{x-1}$ on $[-100,100]$ looks like two straight lines; on $[0.9,1.1]$ it looks like two vertical columns. Neither view shows where the extrema are. Studying the function with derivatives tells you the important points first, so you can choose the right window and understand what the graph says.

## Oblique asymptotes

<div class="textbook-definition" markdown="1">
**Definition 1 (Oblique asymptote).** The line $y=ax+b$ is an *oblique asymptote* of $f$ as $x\to+\infty$ if $\lim_{x\to+\infty}\big(f(x)-ax-b\big)=0$. Similarly for $x\to-\infty$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $y=ax+b$ is an oblique asymptote as $x\to+\infty$ if and only if

$$a=\lim_{x\to+\infty}\frac{f(x)}x,\qquad b=\lim_{x\to+\infty}\big(f(x)-ax\big)$$

and both limits are finite.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $f(x)-ax-b\to0$, divide by $x$: $\dfrac{f(x)}x-a-\dfrac bx\to0$, so $\dfrac{f(x)}x\to a$; and $f(x)-ax\to b$. Conversely, if both limits exist then $f(x)-ax-b\to b-b=0$.
</div>

## The procedure

1. Domain, symmetry, periodicity (if any), intercepts.
2. Vertical asymptotes (at boundary points of the domain), horizontal or oblique asymptotes.
3. $f\'$: intervals of increase and decrease, extrema. Make a variation table.
4. $f\'\'$: convexity, inflection points.
5. Compute a few values, draw the asymptotes first, then draw the graph following the table.

<div class="textbook-example" markdown="1">
**Example 1.** Study $f(x)=\dfrac{x^2}{x-1}$.

*Domain:* $x\ne1$. Intercept: $(0,0)$.

*Asymptotes:* as $x\to1^\pm$, $f\to\pm\infty$, so $x=1$ is a vertical asymptote. Polynomial division gives $f(x)=x+1+\dfrac1{x-1}$, so $y=x+1$ is an oblique asymptote on both sides (Theorem 1 gives $a=1$, $b=1$).

*Derivative:* $f\'(x)=1-\dfrac1{(x-1)^2}=\dfrac{x(x-2)}{(x-1)^2}$.

| $x$ | $(-\infty,0)$ | $0$ | $(0,1)$ | $1$ | $(1,2)$ | $2$ | $(2,\infty)$ |
|---|---|---|---|---|---|---|---|
| $f\'$ | $+$ | $0$ | $-$ | undef. | $-$ | $0$ | $+$ |
| $f$ | incr. | max $0$ | decr. | | decr. | min $4$ | incr. |

*Convexity:* $f\'\'(x)=\dfrac2{(x-1)^3}$: concave for $x<1$, convex for $x>1$. No inflection point ($x=1$ is not in the domain).

The graph has two branches: the left one below the oblique asymptote with a peak at $(0,0)$, the right one above it with a bottom at $(2,4)$. Note that the local maximum $0$ is smaller than the local minimum $4$: local extrema on different branches are not comparable.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Study $f(x)=xe^{-x^2/2}$.

Odd, defined on $\mathbb{R}$, $f(x)\to0$ as $x\to\pm\infty$ (horizontal asymptote $y=0$).

$f\'(x)=(1-x^2)e^{-x^2/2}$: increasing on $(-1,1)$, decreasing outside. Maximum $f(1)=e^{-1/2}\approx0.607$, minimum $f(-1)\approx-0.607$.

$f\'\'(x)=(x^3-3x)e^{-x^2/2}=x(x^2-3)e^{-x^2/2}$: sign changes at $0$, $\pm\sqrt3$. Three inflection points: $(0,0)$ and $(\pm\sqrt3,\pm\sqrt3e^{-3/2})\approx(\pm1.732,\ \pm0.386)$.
</div>

## Interactive

{% include interactive-frame.html path="interactives/chapter03/curve-sketch-en.html" title="Variation table and graph" description="Drag k to create or remove extrema; the variation table follows." height="760px" %}

## Applications

**Physics: the Lennard-Jones potential.** The interaction of two noble-gas atoms is modelled by $V(r)=4\varepsilon\left[\left(\tfrac\sigma r\right)^{12}-\left(\tfrac\sigma r\right)^6\right]$, $r>0$. Quick study: $V\to+\infty$ as $r\to0^+$ (strong repulsion), $V\to0^-$ as $r\to\infty$. $V\'(r)=\dfrac{4\varepsilon}{r}\left[-12\left(\tfrac\sigma r\right)^{12}+6\left(\tfrac\sigma r\right)^6\right]=0$ when $\left(\tfrac\sigma r\right)^6=\tfrac12$, i.e. $r^*=2^{1/6}\sigma\approx1.122\sigma$. There $V(r^*)=4\varepsilon\left(\tfrac14-\tfrac12\right)=-\varepsilon$. The graph shows the equilibrium distance $r^*$ and the binding energy $\varepsilon$ at once.

**Economics: the logistic curve.** Adoption of a new product often follows $P(t)=\dfrac{K}{1+Ae^{-rt}}$. Then $P\'=rP\left(1-\tfrac PK\right)>0$ and $P\'\'=rP\'\left(1-\tfrac{2P}K\right)$. The inflection point is at $P=\tfrac K2$: at half the market, growth is fastest and then slows. Firms use the inflection point to estimate the market size $K$ from early data.

## Exercises

**Basic.**

1. Find the asymptotes of $f(x)=\dfrac{2x^2+3x}{x+1}$.
2. Make the variation table of $f(x)=x^3-3x+2$.

<details markdown="1">
<summary>Answers</summary>

1. Vertical asymptote $x=-1$; $f=2x+1-\dfrac1{x+1}$, oblique asymptote $y=2x+1$.
2. $f\'=3(x^2-1)$. Increasing on $(-\infty,-1)$, decreasing on $(-1,1)$, increasing on $(1,\infty)$. Max $f(-1)=4$, min $f(1)=0$.

</details>

**Intermediate.**

3. Study $f(x)=\dfrac{\ln x}{x}$.
4. Find the oblique asymptotes of $f(x)=\sqrt{x^2+2x}$ as $x\to+\infty$ and $x\to-\infty$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Domain $x>0$. $x\to0^+$: $f\to-\infty$ (vertical asymptote $x=0$). $x\to\infty$: $f\to0$. $f\'=\dfrac{1-\ln x}{x^2}$: maximum $\tfrac1e$ at $x=e$. $f\'\'=\dfrac{2\ln x-3}{x^3}$: inflection at $x=e^{3/2}$.
4. $x\to+\infty$: $y=x+1$. $x\to-\infty$: $a=\lim\tfrac{f}{x}=-1$, $b=\lim(f+x)=-1$, so $y=-x-1$.
{: start="3"}

</details>

**Advanced.**

5. Study $f(x)=x^x$ on $(0,\infty)$, including the limit as $x\to0^+$.
6. Prove that the graph of a cubic polynomial has exactly one inflection point and is symmetric about it.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $x^x\to1$ as $x\to0^+$ (lesson 02_06). Minimum at $x=\tfrac1e$, value $e^{-1/e}\approx0.692$. $f\'\'=x^x\left[(\ln x+1)^2+\tfrac1x\right]>0$: convex everywhere.
6. $f\'\'=6ax+2b$ has exactly one root $x_0=-\tfrac b{3a}$. Moving the origin to $(x_0,f(x_0))$ removes the quadratic term, leaving $aX^3+pX$, an odd function.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Find all asymptotes of $f(x) = \dfrac{x^3}{x^2 - 1}$.
8. Find all asymptotes of $f(x) = \sqrt{x^2 - 2x + 5}$.
9. Determine monotonicity, extrema, asymptotes, and convexity of $f(x) = x + \dfrac{4}{x}$.
10. Find the extrema, asymptotes, and inflection points of $f(x) = x^2 e^{-x^2}$.
11. Find $m$ so that the slant asymptote of $y = \dfrac{x^2 + mx + 1}{x - 1}$ passes through $(2, 5)$.
12. Using the curve analysis of $f(x) = x^3 - 3x$, determine the number of real roots of $x^3 - 3x = m$ in terms of the parameter $m$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Vertical asymptotes $x = 1$ and $x = -1$. Writing $f(x) = x + \dfrac{x}{x^2 - 1}$ gives the slant asymptote $y = x$ as $x \to \pm\infty$.
8. No vertical asymptotes. $f(x) = \sqrt{(x - 1)^2 + 4}$: slant asymptotes $y = x - 1$ as $x \to +\infty$ and $y = -x + 1$ as $x \to -\infty$.
9. Vertical asymptote $x = 0$, slant asymptote $y = x$. $f\'(x) = 1 - \tfrac{4}{x^2}$: local max $-4$ at $x = -2$, local min $4$ at $x = 2$. $f\'\'(x) = \tfrac{8}{x^3}$: concave on $(-\infty, 0)$, convex on $(0, +\infty)$.
10. Even function, horizontal asymptote $y = 0$. $f\'(x) = 2x(1 - x^2)e^{-x^2}$: local min $0$ at $0$, local max $e^{-1}$ at $\pm 1$. $f\'\'(x) = 2(2x^4 - 5x^2 + 1)e^{-x^2}$ gives $4$ inflection points at $x = \pm\sqrt{\tfrac{5 \pm \sqrt{17}}{4}}$.
11. Polynomial division gives $y = x + (m + 1) + \dfrac{m + 2}{x - 1}$, so the slant asymptote is $y = x + m + 1$. Passing through $(2, 5)$ yields $5 = 2 + m + 1 \implies m = 2$.
12. Local max $f(-1) = 2$, local min $f(1) = -2$. If $\lvert m\rvert > 2$: $1$ root; $\lvert m\rvert = 2$: $2$ roots; $\lvert m\rvert < 2$: $3$ roots.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Oblique asymptote: $a=\lim\tfrac{f(x)}x$, $b=\lim(f(x)-ax)$.
- Procedure: domain and asymptotes, then $f\'$ (variation table), then $f\'\'$ (convexity, inflection), then draw.
- The graph shows meaningful quantities directly: equilibrium is a potential minimum, fastest growth is an inflection point.
</div>
