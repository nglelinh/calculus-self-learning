---
layout: post
title: "Limits and continuity of functions of several variables"
chapter: '10'
order: 2
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "The ε-δ definition of a limit in two variables; showing a limit does not exist with two different paths; polar coordinates and the squeeze principle; continuous functions."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the definition of the limit of a function of two variables;
- show that a limit does not exist by approaching along two different paths;
- prove that a limit exists with polar coordinates and the squeeze principle;
- recognise continuous functions and compute limits by substitution.

</div>

## Why this lesson

For a function of one variable, $x$ approaches $a$ from only two sides. In the plane, $(x,y)$ can approach $(a,b)$ along infinitely many paths: straight, curved, spiralling. The limit exists only if **every** path gives the same result. Understanding this prepares the notion of differentiability in lesson 10_04, where some functions have partial derivatives yet are not even continuous.

## The definition

![Path-dependent 2D limit at (0, 0)]({{ site.baseurl }}/img/chapter10/10_02_2d_limit_paths.svg)
*Approaching $(0, 0)$ along $y = 0$ gives $0$, whereas along $y = x$ gives $\frac{1}{2}$, so the 2D limit does not exist.*

<div class="textbook-definition" markdown="1">
**Definition.** We say $\displaystyle\lim_{(x,y)\to(a,b)}f(x,y)=L$ if for every $\varepsilon>0$ there is $\delta>0$ such that

$$0<\sqrt{(x-a)^2+(y-b)^2}<\delta\ \Rightarrow\ |f(x,y)-L|<\varepsilon$$

(for $(x,y)$ in the domain). $f$ is **continuous** at $(a,b)$ if $\lim_{(x,y)\to(a,b)}f(x,y)=f(a,b)$.
</div>

The definition is exactly as in one variable, with $\vert x-a\vert $ replaced by the distance in the plane. The sum, product, quotient (nonzero denominator) and composition rules still hold with the same proofs. So **polynomials are continuous everywhere, rational functions wherever the denominator is nonzero**, and compositions of continuous functions are continuous: $e^{xy}$, $\sin(x^2+y)$, $\ln(1+x^2+y^2)$ are continuous on $\mathbb R^2$.

## Two paths with two different limits

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f(x,y)\to L_1$ as $(x,y)\to(a,b)$ along a curve $C_1$ and $f(x,y)\to L_2$ along $C_2$ with $L_1\ne L_2$, then $\lim_{(x,y)\to(a,b)}f(x,y)$ does not exist.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose the limit is $L$. Take $\varepsilon=\tfrac{\vert L_1-L_2\vert }3>0$ and the corresponding $\delta$. Points of $C_1$ and $C_2$ close enough to $(a,b)$ lie in the disc of radius $\delta$, so the values of $f$ there are within $\varepsilon$ of $L$. Letting the point approach $(a,b)$ along each curve: $\vert L_1-L\vert \le\varepsilon$ and $\vert L_2-L\vert \le\varepsilon$. Hence $\vert L_1-L_2\vert \le2\varepsilon=\tfrac23\vert L_1-L_2\vert $, a contradiction.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $f(x,y)=\dfrac{xy}{x^2+y^2}$ at the origin. Along $y=mx$: $f=\dfrac{mx^2}{(1+m^2)x^2}=\dfrac m{1+m^2}$. For $m=0$ the limit is 0, for $m=1$ it is $\tfrac12$. So the limit does not exist.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (All lines are not enough).** $f(x,y)=\dfrac{x^2y}{x^4+y^2}$. Along $y=mx$: $f=\dfrac{mx^3}{x^4+m^2x^2}=\dfrac{mx}{x^2+m^2}\to0$; along the axis $x=0$ it is also 0. But along the parabola $y=x^2$: $f=\dfrac{x^4}{2x^4}=\tfrac12$. The limit does not exist, although every line gives 0.
</div>

{% include interactive-frame.html path="interactives/chapter10/limit-two-paths-en.html" title="Approaching the origin along several paths" description="Compare the limits along a line, a parabola and a spiral." height="720px" %}

## Proving a limit exists: polar coordinates

Put $x=a+r\cos\theta$, $y=b+r\sin\theta$. If $\vert f(x,y)-L\vert \le g(r)$ with $g(r)\to0$ **independently of $\theta$**, then $f\to L$ (the squeeze principle).

<div class="textbook-example" markdown="1">
**Example 3.** $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2y}{x^2+y^2}$. In polar coordinates: $\dfrac{r^3\cos^2\theta\sin\theta}{r^2}=r\cos^2\theta\sin\theta$, with absolute value $\le r\to0$. The limit is 0.
</div>

<div class="textbook-example" markdown="1">
**Example 4.** $\displaystyle\lim_{(x,y)\to(0,0)}\frac{\sin(x^2+y^2)}{x^2+y^2}=\lim_{t\to0^+}\frac{\sin t}t=1$ with $t=x^2+y^2$: the function depends only on $r$, so it reduces to a one-variable limit.
</div>

A warning: for example 2, polar coordinates give $\dfrac{r\cos^2\theta\sin\theta}{r^2\cos^4\theta+\sin^2\theta}$; when $\theta$ changes with $r$ (along the parabola), the expression does not tend to 0. The estimate must be uniform in $\theta$.

## Applications

**Physics: the potential of a point charge.** The potential $V=\dfrac{kq}{\sqrt{x^2+y^2+z^2}}$ is continuous everywhere except the origin, where it tends to infinity in every direction. By contrast, the function $\tfrac{xy}{x^2+y^2}$ of example 1 is bounded yet has no limit: its value depends on the direction of approach. This kind of "directional discontinuity" is typical when dividing two quantities that both tend to 0.

**Machine learning: continuous losses.** Optimisation algorithms assume the loss is continuous in the parameters: a small change in the parameters gives a small change in the loss. Accuracy (the fraction of correct predictions) is a step function, not continuous, so one optimises the cross-entropy, a continuous (and differentiable) surrogate.

## Exercises

**Basic.**

1. Compute $\displaystyle\lim_{(x,y)\to(1,2)}\frac{x^2+y}{x+y^2}$ and $\displaystyle\lim_{(x,y)\to(0,0)}e^{-x^2-y^2}\cos(xy)$.
2. Show that $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2-y^2}{x^2+y^2}$ does not exist.

<details markdown="1">
<summary>Answers</summary>

1. $\tfrac35$; $1$ (continuous functions, substitute).
2. Along the $x$-axis: 1; along the $y$-axis: $-1$.

</details>

**Intermediate.**

3. Compute $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^3+y^3}{x^2+y^2}$.
4. Study $\displaystyle\lim_{(x,y)\to(0,0)}\frac{xy^2}{x^2+y^4}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Polar coordinates: $r(\cos^3\theta+\sin^3\theta)$, with absolute value $\le2r\to0$. The limit is 0.
4. Along lines: 0. Along $x=y^2$: $\tfrac{y^4}{2y^4}=\tfrac12$. It does not exist.
{: start="3"}

</details>

**Advanced.**

5. For which $p>0$ does $\displaystyle\lim_{(x,y)\to(0,0)}\frac{\vert x\vert ^p\vert y\vert ^p}{x^2+y^2}$ exist?
6. Let $f(x,y)=\dfrac{xy}{x^2+y^2}$, $f(0,0)=0$. Show that $f(x,0)$ and $f(0,y)$ are continuous functions of one variable at 0, but $f$ is not continuous at the origin.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Polar coordinates: $r^{2p-2}\vert \cos\theta\sin\theta\vert ^p$. For $p>1$ the limit is 0. For $p\le1$, along $y=x$ the value is $\tfrac{\vert x\vert ^{2p}}{2x^2}$, equal to $\tfrac12$ for $p=1$ and unbounded for $p<1$: no limit.
6. $f(x,0)=0$ and $f(0,y)=0$ everywhere. But along $y=x$, $f=\tfrac12\ne f(0,0)$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Compute $\displaystyle\lim_{(x,y)\to(0,0)} \frac{x^3 + y^3}{x^2 + y^2}$.
8. Show that $\displaystyle\lim_{(x,y)\to(0,0)} \frac{xy^2}{x^2 + y^4}$ does not exist (even though its limit along every straight line through the origin is $0$).
9. Compute $\displaystyle\lim_{(x,y)\to(0,0)} \frac{\sin(x^2 + y^2)}{x^2 + y^2}$ and $\displaystyle\lim_{(x,y)\to(0,0)} (x^2 + y^2)\ln(x^2 + y^2)$.
10. Test continuity at $(0, 0)$ of $f(x, y) = \begin{cases} \dfrac{x^2 y^2}{x^2 y^2 + (x - y)^2}, & (x, y) \ne (0, 0) \\ 0, & (x, y) = (0, 0). \end{cases}$
11. Compute the iterated limits $\displaystyle\lim_{x\to 0}\!\left(\lim_{y\to 0} \frac{x - y}{x + y}\right)$ and $\displaystyle\lim_{y\to 0}\!\left(\lim_{x\to 0} \frac{x - y}{x + y}\right)$; what does this imply about the double limit as $(x, y) \to (0, 0)$?
12. Show that $f(x, y) = \dfrac{x^2 y}{x^4 + y^2}$ ($f(0, 0) = 0$) is continuous in each variable separately at $(0, 0)$, yet discontinuous as a function of $(x, y)$ at $(0, 0)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. In polar coordinates: $r(\cos^3\theta + \sin^3\theta)$, bounded in magnitude by $2r \to 0$. Hence the limit is $0$.
8. Along $y = kx$: $\frac{k^2 x}{1 + k^4 x^2} \to 0$. Along the parabola $x = y^2$: $\frac{y^4}{2y^4} = \frac{1}{2} \ne 0$. Thus the limit does not exist.
9. Set $u = x^2 + y^2 \to 0^+$: the first limit is $\lim_{u\to 0^+}\frac{\sin u}{u} = 1$; the second is $\lim_{u\to 0^+} u\ln u = 0$.
10. Along $x = 0$: $f(0, y) = 0$. Along $y = x$: $f(x, x) = 1$. Hence the limit does not exist and $f$ is discontinuous at $(0, 0)$.
11. The first iterated limit is $1$ and the second is $-1$. Since they differ (and approach along $y=0$ vs $x=0$ gives $1$ vs $-1$), the double limit does not exist.
12. Along $x = 0$ or $y = 0$, $f \equiv 0$, so $f$ is separately continuous at $(0, 0)$. Along $y = x^2$ ($x \ne 0$), $f(x, x^2) = \frac{1}{2} \ne 0$, proving discontinuity at $(0, 0)$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\lim_{(x,y)\to(a,b)}f=L$: $f$ is close to $L$ whenever the distance to $(a,b)$ is small enough, however we approach.
- Two paths with different values mean no limit; all lines agreeing is still not enough.
- To prove existence: polar coordinates with an estimate $\vert f-L\vert \le g(r)\to0$ independent of $\theta$.
- Polynomials, rational functions (nonzero denominator) and their compositions are continuous.
</div>
