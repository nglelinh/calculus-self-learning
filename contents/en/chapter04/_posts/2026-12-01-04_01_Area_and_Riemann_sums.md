---
layout: post
title: "Area and Riemann sums"
chapter: '04'
order: 1
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "Approximating the area under a graph with rectangles (left, right and midpoint sums) and watching the sums converge as the number of rectangles grows."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- partition $[a,b]$ and form the left, right and midpoint Riemann sums of a function;
- evaluate Riemann sums with the formulas for $\sum i$, $\sum i^2$ and take the limit as $n\to\infty$;
- bound the area for a monotone function between the left and right sums, and choose $n$ for a given accuracy;
- estimate distance from a velocity table and total cost from marginal cost.

</div>

## Why this lesson

A car's speedometer is read every 10 seconds. How far does the car travel in 50 seconds? At constant speed the distance is speed times time. The speed changes, so we cut time into short intervals, treat the speed as nearly constant on each, and add up. On the velocity graph each product "speed × time" is the area of a rectangle. The distance is the area under the graph.

The derivative answers "how fast does it change". The integral answers the reverse question: "how much accumulates".

## Partitions and Riemann sums

<div class="textbook-definition" markdown="1">
**Definition 1 (Partition, Riemann sum).** A partition of $[a,b]$ is a list of points $a=x_0<x_1<\dots<x_n=b$. Put $\Delta x_i=x_i-x_{i-1}$ and choose sample points $\xi_i\in[x_{i-1},x_i]$. The sum

$$S=\sum_{i=1}^n f(\xi_i)\,\Delta x_i$$

is the Riemann sum of $f$ for this partition and these sample points.
</div>

We usually take a uniform partition: $\Delta x=\dfrac{b-a}n$, $x_i=a+i\Delta x$. Three common choices of sample point:

- left sum $L_n$: $\xi_i=x_{i-1}$;
- right sum $R_n$: $\xi_i=x_i$;
- midpoint sum $M_n$: $\xi_i=\dfrac{x_{i-1}+x_i}2$.

When $f\ge0$, each term $f(\xi_i)\Delta x_i$ is the area of a rectangle of height $f(\xi_i)$ and width $\Delta x_i$. Where $f$ is negative the terms are negative: a Riemann sum measures "signed area".

<div class="textbook-example" markdown="1">
**Example 1.** Approximate the area under $y=x^2$ on $[0,1]$ with $n=4$.

$\Delta x=0.25$, partition points $0,\ 0.25,\ 0.5,\ 0.75,\ 1$.

- $L_4=0.25\,(0^2+0.25^2+0.5^2+0.75^2)=\dfrac{0+1+4+9}{64}=0.21875$.
- $R_4=0.25\,(0.25^2+0.5^2+0.75^2+1^2)=\dfrac{1+4+9+16}{64}=0.46875$.
- $M_4=0.25\,(0.125^2+0.375^2+0.625^2+0.875^2)=\dfrac{1+9+25+49}{256}=0.328125$.

Increasing $n$:

| $n$ | $L_n$ | $R_n$ | $M_n$ |
|---|---|---|---|
| 4 | 0.21875 | 0.46875 | 0.328125 |
| 10 | 0.285 | 0.385 | 0.3325 |
| 100 | 0.32835 | 0.33835 | 0.333325 |

All three columns approach $1/3$. For the same $n$ the midpoint sum is far more accurate.
</div>

{% include interactive-frame.html path="interactives/chapter04/riemann-sum-en.html" title="Riemann sums" description="Pick a function, n and the sample points; compare the sum with the exact integral." height="720px" %}

## Limits from summation formulas

We need two formulas (proved by induction, lesson 00_04):

$$\sum_{i=1}^n i=\frac{n(n+1)}2,\qquad \sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}6 .$$

<div class="textbook-example" markdown="1">
**Example 2.** Find the exact area under $y=x^2$ on $[0,1]$.

With $x_i=i/n$:

$$R_n=\sum_{i=1}^n\left(\frac in\right)^2\frac1n=\frac1{n^3}\cdot\frac{n(n+1)(2n+1)}6=\frac{(n+1)(2n+1)}{6n^2}\ \longrightarrow\ \frac26=\frac13 .$$

Similarly $L_n=\dfrac{(n-1)(2n-1)}{6n^2}\to\dfrac13$. The area is $\dfrac13$.
</div>

## Monotone functions: upper and lower bounds

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $f$ be increasing on $[a,b]$ and let $A$ be the signed area under its graph. For the uniform partition into $n$ pieces,

$$L_n\le A\le R_n,\qquad R_n-L_n=\frac{\bigl(f(b)-f(a)\bigr)(b-a)}n .$$

For decreasing $f$, swap the roles of $L_n$ and $R_n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** On $[x_{i-1},x_i]$ we have $f(x_{i-1})\le f(x)\le f(x_i)$, so the region under the graph there contains the rectangle of height $f(x_{i-1})$ and lies inside the rectangle of height $f(x_i)$. Adding gives $L_n\le A\le R_n$. The difference is

$$R_n-L_n=\Delta x\sum_{i=1}^n\bigl(f(x_i)-f(x_{i-1})\bigr)=\Delta x\,\bigl(f(x_n)-f(x_0)\bigr)=\frac{b-a}n\bigl(f(b)-f(a)\bigr)$$

since the sum telescopes.
</div>

Consequence: for a monotone function the error of $L_n$ or $R_n$ is at most $\dfrac{\lvert f(b)-f(a)\rvert(b-a)}n$, which shrinks like $1/n$.

<div class="textbook-example" markdown="1">
**Example 3 (Distance from a velocity table).** A car's velocity (m/s):

| $t$ (s) | 0 | 10 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|
| $v$ (m/s) | 0 | 6 | 10 | 13 | 15 | 16 |

With $\Delta t=10$: $L_5=10(0+6+10+13+15)=440$ m, $R_5=10(6+10+13+15+16)=600$ m. The car accelerates throughout (assume $v$ is increasing), so by theorem 1 the true distance is between 440 m and 600 m. The average of the two sums, 520 m, is a better estimate (the trapezoidal rule, lesson 04_05).
</div>

## Short video

{% include reel.html src="riemann-sums.mp4" caption="Left, right and midpoint Riemann sums of x² on [0, 2] for n from 4 to 2048, converging to 8/3; the trapezoid rule and Simpson's rule (two errors cancelling), computing the exact limit 8/3 with the sum of squares, signed area with f(x) = x² − 1, and arbitrary sample points still squeezed between the left and right sums (silent video, about 3 minutes 8 seconds)." %}

## Applications

**Physics.** Example 3: distance is the "area" under the velocity graph. In the same way, charge is the area under the current graph, and work is the area under the force–distance graph.

**Economics: total cost from marginal cost.** A workshop's marginal cost is $C\'(q)=50-0.2q$ (thousand VND per item) for $0\le q\le100$. The extra cost of going from 0 to 100 items is approximately the midpoint sum with $n=4$, $\Delta q=25$: midpoints $12.5,\ 37.5,\ 62.5,\ 87.5$ give

$$M_4=25\,(47.5+42.5+37.5+32.5)=4000\ \text{thousand VND}.$$

For a linear function the midpoint sum is exact (exercise 5).

**Machine learning.** The area under the ROC curve (AUC) measures the quality of a classifier. The curve is known only at a few points, so AUC is computed with a Riemann-type sum (the trapezoidal rule, lesson 04_05).

## Exercises

**Basic.**

1. Compute $L_4$, $R_4$ for $f(x)=x^3$ on $[0,2]$. The true area is 4; is it between the two sums?
2. Compute $R_n$ for $f(x)=x$ on $[0,1]$ and take the limit.

<details markdown="1">
<summary>Answers</summary>

1. $\Delta x=0.5$. $L_4=0.5(0+0.125+1+3.375)=2.25$, $R_4=0.5(0.125+1+3.375+8)=6.25$. Yes, $2.25\le4\le6.25$, because $x^3$ is increasing.
2. $R_n=\dfrac1{n^2}\cdot\dfrac{n(n+1)}2=\dfrac{n+1}{2n}\to\dfrac12$ (the area of a triangle).

</details>

**Intermediate.**

3. For $f(x)=x^2$ on $[0,1]$, how large must $n$ be for $R_n-L_n<0.01$?
4. Write $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac1n\sqrt{\frac in}$ as the area under a graph and guess its value (computed in lesson 04_03).
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $R_n-L_n=\dfrac{(1-0)(1-0)}n=\dfrac1n<0.01$ when $n\ge101$.
4. It is $R_n$ for $f(x)=\sqrt x$ on $[0,1]$. Value $\tfrac23$.
{: start="3"}

</details>

**Advanced.**

5. Show that for $f(x)=px+q$ the midpoint sum $M_n$ equals the true area for every $n$.
6. Show that $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac{n}{n^2+i^2}$ is the area under $y=\dfrac1{1+x^2}$ on $[0,1]$. (The value is $\pi/4$, lesson 04_03.)
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. On each subinterval the trapezoid under the line has area $\Delta x\cdot\dfrac{f(x_{i-1})+f(x_i)}2=\Delta x\,f(\text{midpoint})$ because $f$ is linear.
6. $\dfrac{n}{n^2+i^2}=\dfrac1n\cdot\dfrac1{1+(i/n)^2}$: this is $R_n$ for $\dfrac1{1+x^2}$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate $\displaystyle\lim_{n\to\infty}\frac{1}{n^4}\sum_{i=1}^n i^3$ by interpreting it as a Riemann sum of $f(x)=x^3$ on $[0,1]$.
8. For $f(x)=e^x$ on $[0,1]$ with a uniform partition of $n$ subintervals, find an explicit closed form for $R_n$ using a geometric series and compute $\displaystyle\lim_{n\to\infty} R_n$.
9. Express $\displaystyle\lim_{n\to\infty}\sum_{i=1}^{n-1}\frac{1}{\sqrt{n^2-i^2}}$ as a definite integral on $[0,1]$ and state its geometric value.
10. For $f(x)=x^2$ on $[0,1]$ with $n$ equal subintervals, show that $M_n < \dfrac{1}{3} < T_n$, where $T_n=\dfrac{L_n+R_n}{2}$ is the trapezoidal sum, and compute $T_n - M_n$ in terms of $n$.
11. Evaluate $\displaystyle\lim_{n\to\infty}\frac{1}{n}\sum_{i=1}^n \sin\frac{i\pi}{n}$ by relating it to the area under a curve on $[0,1]$.
12. Use the monotonicity of $f(x)=\dfrac{1}{1+x}$ on $[0,1]$ to prove the inequality:
$$\frac{1}{n+1}+\frac{1}{n+2}+\dots+\frac{1}{2n} < \ln 2 < \frac{1}{n}+\frac{1}{n+1}+\dots+\frac{1}{2n-1}.$$
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. Rewrite as $\dfrac{1}{n}\sum_{i=1}^n \left(\dfrac{i}{n}\right)^3 = R_n \to \int_0^1 x^3\,dx = \dfrac{1}{4}$. (Direct summation via $\sum_{i=1}^n i^3 = \dfrac{n^2(n+1)^2}{4}$ agrees.)
8. With $\Delta x=\dfrac{1}{n}$, $R_n=\dfrac{1}{n}\sum_{i=1}^n e^{i/n}=\dfrac{1}{n}\cdot\dfrac{e^{1/n}(e-1)}{e^{1/n}-1}$. Since $n(e^{1/n}-1)\to 1$ and $e^{1/n}\to 1$, we get $R_n\to e-1$.
9. Factor out $\dfrac{1}{n}$: $\dfrac{1}{n}\sum_{i=1}^{n-1}\dfrac{1}{\sqrt{1-(i/n)^2}}\to \int_0^1 \dfrac{dx}{\sqrt{1-x^2}}=\dfrac{\pi}{2}$.
10. Direct computation gives $T_n=\dfrac{1}{3}+\dfrac{1}{6n^2}$ and $M_n=\dfrac{1}{3}-\dfrac{1}{12n^2}$, hence $M_n < \dfrac{1}{3} < T_n$ and $T_n-M_n=\dfrac{1}{4n^2}$.
11. This is $R_n$ for $f(x)=\sin(\pi x)$ on $[0,1]$, so the limit is $\int_0^1 \sin(\pi x)\,dx = \dfrac{2}{\pi}$.
12. Since $f(x)=\dfrac{1}{1+x}$ is decreasing on $[0,1]$, $R_n < \int_0^1 \dfrac{dx}{1+x} = \ln 2 < L_n$, where $R_n = \sum_{i=1}^n \dfrac{1}{n+i}$ and $L_n = \sum_{i=0}^{n-1} \dfrac{1}{n+i}$.
{: start="7"}

</details>

## Demidovich Corner: Limits of Sums via Definite Integrals

In Demidovich (Ch. 5, Sec. 2, Problems 1520+), limits of $n$-term sums are evaluated by factoring out $\dfrac{1}{n}$ to form a Riemann sum on $[0, 1]$:
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n f\!\left(\frac{k}{n}\right) = \int_0^1 f(x)\,dx.$$

<div class="textbook-example" markdown="1">
**Demidovich Example.** Evaluate $\lim_{n\to\infty}\left(\dfrac{1}{n+1} + \dfrac{1}{n+2} + \dots + \dfrac{1}{2n}\right)$.

Factoring out $\dfrac{1}{n}$ gives:
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n \frac{1}{1 + \tfrac{k}{n}} = \int_0^1 \frac{dx}{1 + x} = \Big[\ln(1+x)\Big]_0^1 = \ln 2.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A Riemann sum $\sum f(\xi_i)\Delta x_i$ approximates the signed area under a graph.
- Left, right and midpoint sums correspond to three choices of sample point; the midpoint sum is usually more accurate.
- For a uniform partition the formulas for $\sum i$, $\sum i^2$ let us compute $R_n$ and take the limit.
- For a monotone function the area lies between $L_n$ and $R_n$, which differ by $\lvert f(b)-f(a)\rvert(b-a)/n$.
- Distance, charge and total cost are all "areas" under a rate-of-change graph.
</div>
