---
layout: post
title: "Double integrals over rectangles and Fubini's theorem"
chapter: '13'
order: 1
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "Two-dimensional Riemann sums, the double integral as the volume under a surface, Fubini's theorem for continuous functions with proof and a counterexample for a non-integrable function; average values and total charge."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- define the double integral with Riemann sums and see it as the volume under a surface;
- compute double integrals as two iterated integrals (Fubini's theorem) and prove the theorem for continuous functions;
- choose the order of integration that makes the computation easy.

</div>

## Why this lesson

A single integral adds up values along an interval. Many quantities are spread over a planar region: the mass of a metal plate with varying density, the rainfall over a province, the probability of a pair of random variables. The double integral adds them up, and Fubini's theorem reduces the computation to two familiar single integrals.

## Definition

![Fubini's theorem slicing volume]({{ site.baseurl }}/img/chapter13/13_01_double_integral_fubini.svg)
*Fubini's theorem: volume under $z = f(x, y)$ equals the integral of slice areas $A(x) = \int f(x, y)\,dy$.*

<div class="textbook-definition" markdown="1">
**Definition.** Let $f$ be bounded on the rectangle $R=[a,b]\times[c,d]$. Divide $R$ into cells $R_{ij}$ of area $\Delta A_{ij}$ and pick points $(x_{ij}^*,y_{ij}^*)\in R_{ij}$. If the Riemann sums

$$\sum_{i,j}f(x_{ij}^*,y_{ij}^*)\,\Delta A_{ij}$$

have a limit as the largest cell diameter tends to 0, independent of the chosen points, the limit is the **double integral** $\iint_Rf\,dA$.
</div>

If $f\ge0$, each term is the volume of a thin box, so $\iint_Rf\,dA$ is the volume of the solid under the surface $z=f(x,y)$. Every continuous function on $R$ is integrable (the proof is as in one variable, using uniform continuity).

## Fubini's theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Fubini).** If $f$ is continuous on $R=[a,b]\times[c,d]$, then

$$\iint_Rf\,dA=\int_a^b\Big(\int_c^df(x,y)\,dy\Big)dx=\int_c^d\Big(\int_a^bf(x,y)\,dx\Big)dy.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $F(x)=\int_c^df(x,y)\,dy$; $F$ is continuous because $f$ is uniformly continuous. Let $\varepsilon>0$. By uniform continuity of $f$ on $R$, there is $\delta>0$ with $\lvert f(p)-f(q)\rvert<\varepsilon$ whenever $\lVert p-q\rVert<\delta$. Take a grid of $[a,b]$ by points $x_i$ and of $[c,d]$ by points $y_j$ whose cells have diameter less than $\delta$, and pick points $(x_i^*,y_j^*)$. For each $i$,

$$\Big\lvert\sum_jf(x_i^*,y_j^*)\Delta y_j-F(x_i^*)\Big\rvert=\Big\lvert\sum_j\int_{y_{j-1}}^{y_j}\big(f(x_i^*,y_j^*)-f(x_i^*,y)\big)dy\Big\rvert\le\varepsilon(d-c).$$

Multiply by $\Delta x_i$ and add: the double Riemann sum differs from $\sum_iF(x_i^*)\Delta x_i$ by at most $\varepsilon(d-c)(b-a)$. As the grid is refined, the double Riemann sum tends to $\iint_Rf\,dA$ and $\sum_iF(x_i^*)\Delta x_i$ tends to $\int_a^bF\,dx$. Since $\varepsilon$ is arbitrary, the two limits are equal. The other order is proved the same way.
</div>

{% include reel.html src="fubini-slicing.mp4" caption="Fubini's theorem by slicing: the volume under z = x²y approximated by columns, then sliced along x or along y, both giving 4; the example sin(x + y), average value, choosing the order, a triangular region, probability, Cavalieri's principle and a counterexample (silent video, about 3 minutes 1 second)." %}

<div class="textbook-example" markdown="1">
**Example 1.** $\iint_{[0,2]\times[1,2]}x^2y\,dA=\int_0^2x^2dx\cdot\int_1^2y\,dy=\dfrac83\cdot\dfrac32=4.$ When $f(x,y)=g(x)h(y)$, the double integral splits into a product of two integrals.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $\displaystyle\iint_{[0,\pi/2]^2}\sin(x+y)\,dA=\int_0^{\pi/2}\big[-\cos(x+y)\big]_{y=0}^{\pi/2}dx=\int_0^{\pi/2}(\cos x+\sin x)\,dx=2.$
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Choosing the order).** $\iint_{[0,1]^2}xe^{xy}\,dA$. Integrating in $y$ first: $\int_0^1\big[e^{xy}\big]_{y=0}^{1}dx=\int_0^1(e^x-1)\,dx=e-2$. Integrating in $x$ first needs integration by parts and produces functions such as $e^y/y$ with no elementary antiderivative, even though the final answer is the same.
</div>

## Applications

**Average value.** The average of $f$ over $R$ is $\dfrac1{\text{area of }R}\iint_Rf\,dA$. If the temperature on the plate $[0,2]\times[1,2]$ is $x^2y$ degrees, the average temperature is $4/2=2$ degrees.

**Physics.** With surface charge density $\sigma(x,y)$ on a plate $R$, the total charge is $\iint_R\sigma\,dA$; with rainfall $p(x,y)$ (mm) over a region, the total water is $\iint p\,dA$.

## Exercises

**Basic.**

1. $\iint_{[0,1]\times[0,2]}(x+y)\,dA$.
2. $\iint_{[0,1]^2}xy^2\,dA$.

<details markdown="1">
<summary>Answers</summary>

1. $\int_0^1(2x+2)\,dx=3$.
2. $\tfrac12\cdot\tfrac13=\tfrac16$.

</details>

**Intermediate.**

3. $\iint_{[1,2]\times[0,1]}ye^{xy}\,dA$ (choose a sensible order).
4. Find the volume of the solid under $z=4-x^2-y^2$ over $[0,1]^2$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Integrate in $x$ first: $\int_0^1(e^{2y}-e^y)\,dy=\tfrac{e^2-1}2-(e-1)=\tfrac{(e-1)^2}2\approx1.476$.
4. $4-\tfrac13-\tfrac13=\tfrac{10}3$.
{: start="3"}

</details>

**Advanced.**

5. For $f=\dfrac{x^2-y^2}{(x^2+y^2)^2}$ on $[0,1]^2$, show that the two iterated integrals equal $\pi/4$ and $-\pi/4$. Why does this not contradict Fubini's theorem?
6. Prove that $\iint_{[a,b]\times[c,d]}g(x)h(y)\,dA=\int_a^bg\,dx\cdot\int_c^dh\,dy$ for continuous $g$, $h$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\int_0^1f\,dy=\big[\tfrac{y}{x^2+y^2}\big]_0^1=\tfrac1{1+x^2}$, then $\int_0^1\tfrac{dx}{1+x^2}=\tfrac\pi4$; swapping the roles of $x$ and $y$ gives $-\tfrac\pi4$. The function is unbounded near the origin, so it is not continuous on $R$, and $\iint\lvert f\rvert\,dA=\infty$.
6. By Fubini, the inner integral is $\int_c^dg(x)h(y)\,dy=g(x)\int_c^dh$; then pull out the constant.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Evaluate $\iint_{[0,1]\times[1,2]}\dfrac{x}{(x^2+y)^2}\,dA$ by choosing a convenient order of integration.
8. Evaluate $\iint_{[0,\pi/2]^2}\cos(x+y)\,dA$.
9. Evaluate $\iint_{[1,2]\times[1,3]}\dfrac{dA}{(x+y)^2}$.
10. Evaluate $\iint_{[0,1]^2}\dfrac{x^2}{1+y^2}\,dA$.
11. By writing $\dfrac{x-1}{\ln x}=\int_0^1 x^y\,dy$ for $x\in(0,1)$ and applying Fubini's theorem, evaluate $\int_0^1\dfrac{x-1}{\ln x}\,dx$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. Integrate with respect to $x$ first: $\int_1^2\big[-\tfrac1{2(x^2+y)}\big]_0^1\,dy=\tfrac12\int_1^2\big(\tfrac1y-\tfrac1{y+1}\big)\,dy=\tfrac12\ln\tfrac43$.
8. $\int_0^{\pi/2}\big[\sin(x+y)\big]_0^{\pi/2}\,dx=\int_0^{\pi/2}(\cos x-\sin x)\,dx=0$.
9. $\int_1^2\big(\tfrac1{x+1}-\tfrac1{x+3}\big)\,dx=\ln\tfrac32-\ln\tfrac54=\ln\tfrac65$.
10. Factor the integral: $\big(\int_0^1 x^2\,dx\big)\big(\int_0^1\tfrac{dy}{1+y^2}\big)=\tfrac13\cdot\tfrac\pi4=\tfrac\pi{12}$.
11. Since $x^y>0$, Fubini's theorem gives $\int_0^1\int_0^1 x^y\,dy\,dx=\int_0^1\int_0^1 x^y\,dx\,dy=\int_0^1\tfrac{1}{y+1}\,dy=\ln2$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The double integral is a limit of Riemann sums; for $f\ge0$ it is the volume under the surface.
- Fubini: for continuous $f$, the double integral equals the iterated integral in either order.
- Choose the order that makes the inner integral easy; separable functions give a product of integrals.
- The counterexample shows that hypotheses (continuity, or $\iint\lvert f\rvert<\infty$) are needed.
</div>
