---
layout: post
title: "Line integrals with respect to arc length"
chapter: '14'
order: 2
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "Integrals with respect to arc length along a curve, a proof that they do not depend on the parametrisation; length, mass and centre of mass of a wire."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute $\int_Cf\,ds$ using a parametrisation $r(t)$ of the curve;
- prove that the result does not depend on the parametrisation;
- compute the mass and centre of mass of a wire.

</div>

## Why this lesson

A curved wire has varying density: what is its mass? We need to add up the density along the curve, with the "length element" $ds$ in place of $dx$. The line integral with respect to arc length is the along-a-curve version of the ordinary integral.

## Definition

![Scalar line integral as curtain area]({{ site.baseurl }}/img/chapter14/14_02_line_integral_scalar.svg)
*The scalar line integral $\int_C f(x, y)\,ds$ measures the area of the vertical curtain above $C$ of height $f(x, y)$.*

<div class="textbook-definition" markdown="1">
**Definition.** Let $C$ be a smooth curve with parametrisation $r:[a,b]\to\mathbb R^n$, $r\'(t)\ne0$, and $f$ continuous on $C$. The **line integral with respect to arc length** is

$$\int_Cf\,ds=\int_a^bf(r(t))\,\lVert r'(t)\rVert\,dt.$$

</div>

It is the limit of sums $\sum f(r(t_i^*))\,\Delta s_i$, where $\Delta s_i\approx\lVert r\'(t_i)\rVert\Delta t$ is the length of a small arc (lessons 06_02 and 09_03). With $f=1$ we get the length of $C$.

<div class="textbook-statement" markdown="1">
**Geometric meaning.** If $f\ge0$, then $\int_Cf\,ds$ is the area of a vertical "curtain" standing on $C$ with height $f(x,y)$ at each point. A short piece of arc is almost straight, so $ds=\sqrt{dx^2+dy^2}=\lVert r\'(t)\rVert\,dt$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $\int_Cf\,ds$ does not depend on the parametrisation: if $t=\varphi(u)$ with $\varphi:[\alpha,\beta]\to[a,b]$ continuously differentiable, one-to-one and onto, $\varphi\'\ne0$, and $\tilde r(u)=r(\varphi(u))$, then both formulas give the same value (even if $\varphi$ reverses direction).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\tilde r\'(u)=r\'(\varphi(u))\varphi\'(u)$, so $\lVert\tilde r\'(u)\rVert=\lVert r\'(\varphi(u))\rVert\,\lvert\varphi\'(u)\rvert$. If $\varphi\'>0$, substitute $t=\varphi(u)$:

$$\int_\alpha^\beta f(\tilde r(u))\lVert\tilde r'(u)\rVert\,du=\int_\alpha^\beta f(r(\varphi(u)))\lVert r'(\varphi(u))\rVert\varphi'(u)\,du=\int_a^bf(r(t))\lVert r'(t)\rVert\,dt.$$

If $\varphi\'<0$, then $\varphi(\alpha)=b$ and $\varphi(\beta)=a$; the minus sign in $\lvert\varphi\'\rvert=-\varphi\'$ compensates for swapping the limits, and the result is the same.
</div>

So the arc-length integral **does not depend on direction**: the mass of a wire is the same whichever end we start from.

<div class="textbook-example" markdown="1">
**Example 1.** $\int_C(x^2+y^2)\,ds$ over the circle $C$ of radius 2. On $C$, $f=4$ and the length is $4\pi$, so the integral is $16\pi$. (With $r=(2\cos t,2\sin t)$, $\lVert r\'\rVert=2$: $\int_0^{2\pi}4\cdot2\,dt=16\pi$.)
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $\int_Cx\,ds$ over the parabola $y=x^2$, $0\le x\le1$. With $r=(t,t^2)$, $\lVert r\'\rVert=\sqrt{1+4t^2}$:

$$\int_0^1t\sqrt{1+4t^2}\,dt=\frac1{12}\big(5^{3/2}-1\big)\approx0.848.$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (A helix).** $r=(\cos t,\sin t,t)$, $0\le t\le2\pi$: $\lVert r\'\rVert=\sqrt2$. The length is $2\sqrt2\pi$, and $\int_Cz\,ds=\sqrt2\int_0^{2\pi}t\,dt=2\sqrt2\pi^2\approx27.9$.
</div>

## Short video

{% include reel.html src="line-integral-curtain.mp4" caption="The arc-length line integral is the area of a curtain: a point running along C sweeps up a curtain of height f; cutting it into thin strips, zooming in to see ds = √(dx² + dy²), borrowing a parameter t with ds = ‖r′(t)‖ dt, unrolling the curtain along s and then along t, a change of parameter that keeps the area, a check on the circle of radius 2 (16π), and a half-circle wire with density 1 + y: mass π + 2 and centre of mass (on-screen text in Vietnamese, silent video, about 4 minutes 20 seconds)." %}

## Application: wires

A wire with density (mass per length) $\rho$ has mass $m=\int_C\rho\,ds$ and centre of mass $\bar x=\tfrac1m\int_Cx\rho\,ds$ (similarly $\bar y$, $\bar z$).

A uniform semicircular wire of radius $R$, $r=(R\cos\theta,R\sin\theta)$, $0\le\theta\le\pi$: $m=\pi R\rho$, and

$$\bar y=\frac{1}{\pi R}\int_0^\pi R\sin\theta\cdot R\,d\theta=\frac{2R}\pi.$$

Compared with the solid half-disc (lesson 13_06, $\bar y=\tfrac{4R}{3\pi}\approx0.42R$), the wire's centre of mass is higher ($\approx0.64R$) because all its mass is at the rim.

## Exercises

**Basic.**

1. $\int_C(x+y)\,ds$, where $C$ is the segment from $(0,0)$ to $(1,1)$.
2. $\int_Cxy\,ds$, where $C$ is the segment from $(0,0)$ to $(2,1)$.

<details markdown="1">
<summary>Answers</summary>

1. $r=(t,t)$, $\lVert r\'\rVert=\sqrt2$: $\int_0^12t\sqrt2\,dt=\sqrt2$.
2. $r=(2t,t)$, $\lVert r\'\rVert=\sqrt5$: $\int_0^12t^2\sqrt5\,dt=\tfrac{2\sqrt5}3$.

</details>

**Intermediate.**

3. The mass of a wire along the quarter unit circle in the first quadrant with density $\rho=xy$.
4. Find the length of the curve $r=(t^2,\tfrac23t^3)$, $0\le t\le1$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=\tfrac12$.
4. $\lVert r\'\rVert=\sqrt{4t^2+4t^4}=2t\sqrt{1+t^2}$; $\int_0^12t\sqrt{1+t^2}\,dt=\tfrac23(2\sqrt2-1)\approx1.219$.
{: start="3"}

</details>

**Advanced.**

5. Show that if $C$ is parametrised by arc length ($\lVert r\'(s)\rVert=1$), then $\int_Cf\,ds=\int_0^Lf(r(s))\,ds$. Why is this the "natural" parametrisation?
6. Find the centre of mass of the uniform helical wire of example 3.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Substitute $\lVert r\'\rVert=1$ into the definition. The parameter is the distance travelled itself, independent of the speed.
6. $m\propto2\sqrt2\pi$; $\int\cos t\,dt=\int\sin t\,dt=0$ over $[0,2\pi]$, so $\bar x=\bar y=0$; $\bar z=\tfrac{2\sqrt2\pi^2}{2\sqrt2\pi}=\pi$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Evaluate $\int_C(x^2+y^2)\,ds$ along the circle $x=R\cos t$, $y=R\sin t$, $0\le t\le2\pi$.
8. Evaluate $\int_C\sqrt{x^2+y^2}\,ds$ along the logarithmic spiral $r(t)=(e^t\cos t,\ e^t\sin t)$, $0\le t\le1$.
9. Evaluate $\int_C(x-y)\,ds$ around the boundary of the triangle with vertices $(0,0)$, $(1,0)$, and $(0,1)$.
10. Evaluate $\int_C(x+y+z)\,ds$ along the helix $r(t)=(\cos t,\sin t,t)$, $0\le t\le2\pi$.
11. Find the mass of the first-quadrant astroid arc $x=a\cos^3 t$, $y=a\sin^3 t$, $0\le t\le\pi/2$ ($a>0$), with linear density $\rho(x,y)=xy$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $\lVert r'(t)\rVert=R$ and $x^2+y^2=R^2$: $\int_0^{2\pi}R^3\,dt=2\pi R^3$.
8. $\lVert r'(t)\rVert=\sqrt2\,e^t$ and $\sqrt{x^2+y^2}=e^t$: $\int_0^1\sqrt2\,e^{2t}\,dt=\dfrac{\sqrt2(e^2-1)}{2}$.
9. Summing over the three edges: $\int_0^1 t\,dt+\int_0^1(1-2t)\sqrt2\,dt+\int_0^1(-t)\,dt=\dfrac12+0-\dfrac12=0$.
10. $\lVert r'(t)\rVert=\sqrt2$: $\int_0^{2\pi}(\cos t+\sin t+t)\sqrt2\,dt=2\sqrt2\pi^2$.
11. $ds=3a\sin t\cos t\,dt$ and $\rho=a^2\cos^3 t\sin^3 t$: $m=3a^3\int_0^{\pi/2}\cos^4 t\sin^4 t\,dt=\dfrac{9\pi a^3}{256}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\int_Cf\,ds=\int_a^bf(r(t))\lVert r\'(t)\rVert\,dt$.
- It does not depend on the parametrisation or the direction.
- $f=1$ gives length; $f=\rho$ gives mass; $x\rho$ gives the centre of mass.
- A semicircular wire has $\bar y=\tfrac{2R}\pi$.
</div>
