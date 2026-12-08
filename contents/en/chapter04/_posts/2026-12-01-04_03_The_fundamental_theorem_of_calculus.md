---
layout: post
title: "The fundamental theorem of calculus"
chapter: '04'
order: 3
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The two parts of the fundamental theorem: the derivative of the area function is the integrand, and the Newton–Leibniz formula computes integrals from antiderivatives."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state and prove both parts of the fundamental theorem of calculus;
- evaluate definite integrals with the Newton–Leibniz formula;
- differentiate functions of the form $\int_{u(x)}^{v(x)}f(t)\,dt$;
- recognise when Newton–Leibniz may not be used (an integrand that is not continuous on the interval).

</div>

## Why this lesson

Computing $\int_0^1x^2\,dx$ with Riemann sums needs the formula for $\sum i^2$ and a limit. For $\int_0^\pi\sin x\,dx$ that route is painful. Newton and Leibniz saw that integration and differentiation are inverse operations. If we can find a function whose derivative is $f$, the integral is just a subtraction.

Picture it: $v(t)$ is velocity, $s(t)$ is position. We know $s\'=v$, and the displacement over $[a,b]$ is $\int_a^bv\,dt$, which also equals $s(b)-s(a)$. The fundamental theorem turns this observation into a theorem for every continuous function.

## The area function

Let $f$ be continuous on $[a,b]$ and put

$$F(x)=\int_a^xf(t)\,dt,\qquad a\le x\le b .$$

$F(x)$ is the signed area under the graph from $a$ to $x$. When $x$ grows by a small $h$, the area gains a thin strip that is almost a rectangle of height $f(x)$ and width $h$. So $F(x+h)-F(x)\approx f(x)h$, that is, $F\'(x)=f(x)$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Fundamental theorem, part 1).** If $f$ is continuous on $[a,b]$, then $F(x)=\int_a^xf(t)\,dt$ is differentiable on $(a,b)$ (one-sided at the endpoints) and

$$F'(x)=f(x).$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Take $h>0$ (the case $h<0$ is similar). By additivity,

$$\frac{F(x+h)-F(x)}h=\frac1h\int_x^{x+h}f(t)\,dt .$$

Let $m_h$, $M_h$ be the minimum and maximum of $f$ on $[x,x+h]$ (they exist by Weierstrass). The bounds property gives $m_h\le\dfrac1h\int_x^{x+h}f\le M_h$. As $h\to0^+$, continuity of $f$ at $x$ makes both $m_h$ and $M_h$ tend to $f(x)$. By the squeeze theorem the difference quotient tends to $f(x)$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Fundamental theorem, part 2: the Newton–Leibniz formula).** If $f$ is continuous on $[a,b]$ and $G$ is an antiderivative of $f$, i.e. $G\'=f$ on $[a,b]$, then

$$\int_a^bf(x)\,dx=G(b)-G(a)=\Big[G(x)\Big]_a^b .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** By theorem 1, $F(x)=\int_a^xf$ also satisfies $F\'=f$. So $(F-G)\'=0$ on $[a,b]$ and $F-G$ is a constant $C$ (a corollary of the mean value theorem, lesson 02_05). At $x=a$: $C=F(a)-G(a)=-G(a)$. At $x=b$: $\int_a^bf=F(b)=G(b)+C=G(b)-G(a)$.
</div>

## Examples

<div class="textbook-example" markdown="1">
**Example 1.** Using familiar antiderivatives (lesson 04_04 lists them):

- $\int_0^1x^2\,dx=\Big[\tfrac{x^3}3\Big]_0^1=\tfrac13$, matching lesson 04_01.
- $\int_0^\pi\sin x\,dx=\Big[-\cos x\Big]_0^\pi=1-(-1)=2$.
- $\int_0^1\sqrt x\,dx=\Big[\tfrac23x^{3/2}\Big]_0^1=\tfrac23$.
- $\int_0^1\dfrac{dx}{1+x^2}=\Big[\arctan x\Big]_0^1=\dfrac\pi4$. Together with exercise 6 of lesson 04_01: $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac n{n^2+i^2}=\frac\pi4$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Variable limits).** Find $\dfrac{d}{dx}\displaystyle\int_0^{x^2}\sin(t^2)\,dt$.

Let $F(u)=\int_0^u\sin(t^2)\,dt$; the expression is $F(x^2)$. By theorem 1 and the chain rule: $\dfrac{d}{dx}F(x^2)=F\'(x^2)\cdot2x=2x\sin(x^4)$.

In general, for continuous $f$ and differentiable $u,v$:

$$\frac{d}{dx}\int_{u(x)}^{v(x)}f(t)\,dt=f\bigl(v(x)\bigr)v'(x)-f\bigl(u(x)\bigr)u'(x).$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Not continuous, not allowed).** A naive computation: $\int_{-1}^1\dfrac{dx}{x^2}=\Big[-\dfrac1x\Big]_{-1}^1=-1-1=-2$. A negative answer for a positive function: wrong. The reason is that $1/x^2$ is unbounded near $0$, so it is not integrable on $[-1,1]$, and theorem 2 needs $f$ continuous on the whole interval. This is an improper integral, and it diverges (lesson 05_05).
</div>

## Short video

{% include reel.html src="fundamental-theorem.mp4" caption="The fundamental theorem of calculus: a velocity graph; the accumulated area is drawn as the distance graph, whose slope equals the height of the velocity graph; displacement versus total distance ∫|v|, computing ∫₀² x² dx with an antiderivative instead of Riemann sums, the constant C, and the average value of a function (silent video, about 3 minutes 2 seconds)." %}

## Applications

**Physics: free fall.** Velocity $v(t)=9.8t$ (m/s). Distance fallen in the first 3 seconds: $\int_0^39.8t\,dt=\Big[4.9t^2\Big]_0^3=44.1$ m.

**Economics: marginal cost.** With $C\'(q)=50-0.2q$, the extra cost of going from 0 to 100 items is $C(100)-C(0)=\int_0^{100}(50-0.2q)\,dq=\Big[50q-0.1q^2\Big]_0^{100}=4000$ thousand VND, as the midpoint sum in lesson 04_01 found.

**Machine learning and probability: the distribution function.** If $X$ has density $p$, the distribution function $F(x)=P(X\le x)=\int_{-\infty}^xp(t)\,dt$ satisfies $F\'=p$ (theorem 1). The exponential distribution (waiting times) has $p(t)=\lambda e^{-\lambda t}$ for $t\ge0$, so

$$P(X\le x)=\int_0^x\lambda e^{-\lambda t}\,dt=\Big[-e^{-\lambda t}\Big]_0^x=1-e^{-\lambda x}.$$

## Exercises

**Basic.**

1. Compute $\int_1^4\left(2x-\dfrac1{\sqrt x}\right)dx$ and $\int_0^{\pi/2}\cos x\,dx$.
2. Find $\dfrac{d}{dx}\displaystyle\int_1^x\sqrt{1+t^3}\,dt$.

<details markdown="1">
<summary>Answers</summary>

1. $\Big[x^2-2\sqrt x\Big]_1^4=(16-4)-(1-2)=13$; $\Big[\sin x\Big]_0^{\pi/2}=1$.
2. $\sqrt{1+x^3}$.

</details>

**Intermediate.**

3. Find $\dfrac{d}{dx}\displaystyle\int_x^{x^3}e^{t^2}\,dt$.
4. Find a continuous $f$ with $\int_0^xf(t)\,dt=x^2+\sin x$ for all $x$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $3x^2e^{x^6}-e^{x^2}$.
4. Differentiate both sides: $f(x)=2x+\cos x$. (Check at $x=0$: both sides are 0.)
{: start="3"}

</details>

**Advanced.**

5. Find $\displaystyle\lim_{x\to0}\frac1x\int_0^x\cos(t^2)\,dt$.
6. Find $\displaystyle\lim_{x\to0}\frac{\int_0^x\sin(t^2)\,dt}{x^3}$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. It is the difference quotient of $F(x)=\int_0^x\cos(t^2)\,dt$ at 0, so the limit is $F\'(0)=\cos0=1$.
6. A $0/0$ form; L'Hôpital and theorem 1 give $\displaystyle\lim\frac{\sin(x^2)}{3x^2}=\frac13$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Compute $\dfrac{d}{dx}\displaystyle\int_{\sin x}^{\cos x} \frac{dt}{1+t^4}$.
8. Find the local extrema of $F(x)=\displaystyle\int_0^x (t^2-3t+2)e^{-t}\,dt$.
9. Evaluate $\displaystyle\lim_{x\to 0} \frac{\int_0^x t\sin(t^2)\,dt}{x^4}$.
10. Find a differentiable function $f(x)$ satisfying $f(x) = 2 + \displaystyle\int_0^x \frac{f(t)}{1+t^2}\,dt$ for all $x\in\mathbb{R}$.
11. Evaluate $\displaystyle\int_{-1}^2 \lvert x^2-1\rvert\,dx$.
12. Let $f$ be continuous on $\mathbb{R}$ and $g(x)=\displaystyle\int_0^x f(t)(x-t)\,dt$. Prove that $g'(x)=\displaystyle\int_0^x f(t)\,dt$ and $g''(x)=f(x)$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. By FTC1 and the chain rule: $-\dfrac{\sin x}{1+\cos^4 x} - \dfrac{\cos x}{1+\sin^4 x}$.
8. $F'(x)=(x-1)(x-2)e^{-x}$, which changes sign from $+$ to $-$ at $x=1$ (local maximum) and from $-$ to $+$ at $x=2$ (local minimum).
9. By L'Hôpital's rule ($0/0$): $\lim_{x\to 0}\dfrac{x\sin(x^2)}{4x^3}=\lim_{x\to 0}\dfrac{\sin(x^2)}{4x^2}=\dfrac{1}{4}$.
10. We have $f(0)=2$ and $f'(x)=\dfrac{f(x)}{1+x^2}$, so $\dfrac{d}{dx}\big(f(x)e^{-\arctan x}\big)=0$, giving $f(x)=2e^{\arctan x}$.
11. Split at $x=1$: $\int_{-1}^1(1-x^2)\,dx + \int_1^2(x^2-1)\,dx = \dfrac{4}{3}+\dfrac{4}{3}=\dfrac{8}{3}$.
12. Write $g(x)=x\int_0^x f(t)\,dt - \int_0^x tf(t)\,dt$. Differentiating gives $g'(x)=\int_0^x f(t)\,dt + xf(x) - xf(x) = \int_0^x f(t)\,dt$, and hence $g''(x)=f(x)$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Part 1: for continuous $f$, $\dfrac{d}{dx}\int_a^xf(t)\,dt=f(x)$. The integral with a variable upper limit is an antiderivative.
- Part 2: $\int_a^bf=G(b)-G(a)$ for any antiderivative $G$ of a continuous $f$.
- Variable limits: $\frac{d}{dx}\int_{u}^{v}f=f(v)v\'-f(u)u\'$.
- Newton–Leibniz needs $f$ continuous on the whole interval; otherwise the result can be completely wrong.
- Distance is a difference of positions; total cost a difference of costs; probability a difference of the distribution function.
</div>
