---
layout: post
title: "Convex and concave functions, inflection points"
chapter: '03'
order: 2
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Convexity via chords, the test f'' ≥ 0, inflection points, Jensen's inequality and AM–GM; convex loss functions and risk aversion."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the chord definition of convex and concave functions;
- prove that $f\'\'\ge0$ on an interval makes $f$ convex, and use it to find intervals of convexity and inflection points;
- state Jensen's inequality and derive the AM–GM inequality;
- explain why convex loss functions are easy to optimise and why concave functions model risk aversion.

</div>

## Why this lesson

Someone with 100 million VND is offered a game: toss a coin; tails leaves 50 million, heads gives 150 million. The expected value is still 100 million, yet most people refuse. Economics explains this with a *utility* $u(w)=\ln w$, a concave function: losing 50 million hurts more than gaining 50 million pleases. The curvature of a graph, measured by $f\'\'$, is the subject of this lesson.

## Definitions

<div class="textbook-definition" markdown="1">
**Definition 1 (Convex, concave).** $f$ is *convex* on an interval $I$ if for all $x,y\in I$ and $t\in[0,1]$,

$$f\big(tx+(1-t)y\big)\le t f(x)+(1-t)f(y).$$

That is, the chord joining two points of the graph lies above the graph. $f$ is *concave* if $-f$ is convex (the inequality reverses).
</div>

A note on terms: some school texts use the opposite convention. In this course *convex* means Definition 1, as in optimisation and machine learning: $x^2$ and $e^x$ are convex.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $f$ be twice differentiable on an interval $I$. If $f\'\'\ge0$ on $I$ then $f$ is convex; if $f\'\'\le0$ then $f$ is concave.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Take $x<z<y$ in $I$ with $z=tx+(1-t)y$. By the mean value theorem there are $\xi_1\in(x,z)$, $\xi_2\in(z,y)$ with

$$\frac{f(z)-f(x)}{z-x}=f'(\xi_1),\qquad\frac{f(y)-f(z)}{y-z}=f'(\xi_2).$$

Since $f\'\'\ge0$, $f\'$ is increasing, so $f\'(\xi_1)\le f\'(\xi_2)$. The slope inequality $\dfrac{f(z)-f(x)}{z-x}\le\dfrac{f(y)-f(z)}{y-z}$, after cross-multiplying with $z-x=(1-t)(y-x)$ and $y-z=t(y-x)$, becomes $f(z)\le tf(x)+(1-t)f(y)$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Inflection point).** A point $c$ where $f$ is continuous and changes from convex to concave (or back) is an *inflection point*. If $f\'\'(c)$ exists at an inflection point, then $f\'\'(c)=0$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $f(x)=x^4-4x^3$. $f\'\'(x)=12x^2-24x=12x(x-2)$.

| $x$ | $(-\infty,0)$ | $(0,2)$ | $(2,\infty)$ |
|---|---|---|---|
| $f\'\'$ | $+$ | $-$ | $+$ |
| $f$ | convex | concave | convex |

Inflection points $(0,0)$ and $(2,-16)$. Note that $f\'\'(c)=0$ is not enough: $x^4$ has $f\'\'(0)=0$ but is convex on all of $\mathbb{R}$, with no inflection point.
</div>

## Jensen's inequality

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Jensen).** If $f$ is convex on $I$, $x_1,\dots,x_n\in I$ and $\lambda_i\ge0$ with $\lambda_1+\dots+\lambda_n=1$, then

$$f\Big(\sum_{i=1}^n\lambda_ix_i\Big)\le\sum_{i=1}^n\lambda_if(x_i).$$

For concave $f$ the inequality reverses.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Induction on $n$. For $n=2$ this is Definition 1. Assume it for $n$ and take $n+1$ points with $\lambda_{n+1}<1$. Let $s=1-\lambda_{n+1}=\lambda_1+\dots+\lambda_n$ and $y=\sum_{i\le n}\tfrac{\lambda_i}{s}x_i\in I$. Then $\sum_{i\le n+1}\lambda_ix_i=sy+\lambda_{n+1}x_{n+1}$, and

$$f(sy+\lambda_{n+1}x_{n+1})\le sf(y)+\lambda_{n+1}f(x_{n+1})\le s\sum_{i\le n}\tfrac{\lambda_i}{s}f(x_i)+\lambda_{n+1}f(x_{n+1}).$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (AM–GM).** $\ln$ is concave since $(\ln x)\'\'=-\tfrac1{x^2}<0$. Jensen with $\lambda_i=\tfrac1n$ gives

$$\ln\frac{x_1+\dots+x_n}n\ge\frac{\ln x_1+\dots+\ln x_n}n=\ln\sqrt[n]{x_1\cdots x_n}.$$

Since $\ln$ is increasing: $\dfrac{x_1+\dots+x_n}n\ge\sqrt[n]{x_1\cdots x_n}$. For $2,8$: arithmetic mean $5\ge$ geometric mean $4$.
</div>

## Short video

{% include reel.html src="convexity-chord-jensen.mp4" caption="A chord above the graph means convex: the sign of f″, the inflection of x³ − 3x² + 2, x⁴ without an inflection, tangents under the graph, Jensen and AM–GM, risk aversion and convex losses (silent video, 3 min 16 s)." %}

## Applications

**Economics: risk aversion.** With $u(w)=\ln w$, the game above has expected utility $\tfrac12\ln50+\tfrac12\ln150=\ln\sqrt{7500}\approx\ln86.6$, less than $\ln100$. By Jensen this holds for every concave utility. The player values the game like a sure 86.6 million, so would pay up to 13.4 million in insurance to avoid the risk.

**Machine learning: convex losses.** The squared loss $L(w)=\sum_i(y_i-wx_i)^2$ has $L\'\'=2\sum x_i^2\ge0$, so it is convex. For a differentiable convex function every point with $L\'=0$ is a global minimum (exercise 6). That is why linear and logistic regression always have a best solution reachable by gradient descent, while deep neural networks (non-convex) have no such guarantee.

## Exercises

**Basic.**

1. Find the intervals of convexity and the inflection points of $f(x)=x^3-6x^2+5$.
2. On which intervals is $f(x)=e^{-x^2}$ convex?

<details markdown="1">
<summary>Answers</summary>

1. $f\'\'=6x-12$. Concave on $(-\infty,2)$, convex on $(2,\infty)$, inflection point $(2,-11)$.
2. $f\'\'=(4x^2-2)e^{-x^2}\ge0$ when $\lvert x\rvert\ge\tfrac1{\sqrt2}$. Convex on $(-\infty,-\tfrac1{\sqrt2})$ and $(\tfrac1{\sqrt2},\infty)$.

</details>

**Intermediate.**

3. Use Jensen for $f(x)=x^2$ to prove $\left(\dfrac{a+b+c}3\right)^2\le\dfrac{a^2+b^2+c^2}3$.
4. Prove that the sigmoid $\sigma$ is convex on $(-\infty,0)$ and concave on $(0,\infty)$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $x^2$ is convex; apply Jensen with $\lambda_i=\tfrac13$.
4. $\sigma\'\'=\sigma(1-\sigma)(1-2\sigma)$. The sign of $1-2\sigma$ is positive for $x<0$ ($\sigma<\tfrac12$) and negative for $x>0$. Inflection point $(0,\tfrac12)$.
{: start="3"}

</details>

**Advanced.**

5. Prove: a differentiable convex function lies above each of its tangent lines, $f(y)\ge f(x)+f\'(x)(y-x)$.
6. Deduce from exercise 5: if $f$ is convex and differentiable and $f\'(x^*)=0$, then $x^*$ is a global minimum.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. From the definition: $\dfrac{f(x+t(y-x))-f(x)}{t}\le f(y)-f(x)$ for $t\in(0,1]$; let $t\to0^+$.
6. Put $x=x^*$ in exercise 5: $f(y)\ge f(x^*)$ for all $y$.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Find the intervals of convexity/concavity and inflection points of $f(x) = \ln(x^2 + 1)$.
8. Find the intervals of convexity/concavity and inflection points of $f(x) = x e^{-x}$.
9. Find $a, b$ so that $y = x^3 + ax^2 + bx$ has an inflection point at $(1, -2)$.
10. Use Jensen's inequality to prove $\sqrt{ab} \le \dfrac{a + b}{2}$ for $a, b > 0$.
11. Prove that for all $x, y \in \left(0, \dfrac{\pi}{2}\right)$, $\dfrac{\sin x + \sin y}{2} \le \sin\left(\dfrac{x + y}{2}\right)$.
12. Let $f(x) = x^4 - 4x^3 + 6x^2$. Explain why $f\'\'(x) = 0$ has a root yet the graph of $f$ has no inflection point.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $f\'\'(x) = \dfrac{2(1 - x^2)}{(x^2 + 1)^2}$: convex on $(-1, 1)$, concave on $(-\infty, -1)$ and $(1, +\infty)$; inflection points $(-1, \ln 2)$ and $(1, \ln 2)$.
8. $f\'\'(x) = (x - 2)e^{-x}$: concave on $(-\infty, 2)$, convex on $(2, +\infty)$, inflection point $(2, 2e^{-2})$.
9. $y\'\'(1) = 6 + 2a = 0 \implies a = -3$. Since $(1, -2)$ lies on the curve, $1 - 3 + b = -2 \implies b = 0$.
10. $f(x) = -\ln x$ is convex on $(0, +\infty)$ since $f\'\'(x) = \tfrac{1}{x^2} > 0$. Apply Jensen with $\lambda_1 = \lambda_2 = \tfrac{1}{2}$: $-\ln\tfrac{a+b}{2} \le -\tfrac{\ln a + \ln b}{2} = -\ln\sqrt{ab}$.
11. On $(0, \tfrac{\pi}{2})$, $(\sin x)\'\' = -\sin x < 0$, so $\sin x$ is concave; apply Jensen's inequality for concave functions.
12. $f\'\'(x) = 12(x - 1)^2 \ge 0$ for all $x \in \mathbb{R}$. Although $f\'\'(1) = 0$, $f\'\'$ does not change sign across $x = 1$, so $(1, 3)$ is not an inflection point.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Convex: chords lie above the graph. $f\'\'\ge0$ means convex, $f\'\'\le0$ concave.
- Inflection point: where convexity changes; there $f\'\'=0$ if it exists, but $f\'\'=0$ is not sufficient.
- Jensen: $f(\sum\lambda_ix_i)\le\sum\lambda_if(x_i)$ for convex $f$. Consequence: AM–GM from the concavity of $\ln$.
- For differentiable convex functions a stationary point is a global minimum: the basis of convex optimisation.
</div>
