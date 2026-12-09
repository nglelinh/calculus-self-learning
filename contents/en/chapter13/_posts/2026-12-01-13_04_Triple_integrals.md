---
layout: post
title: "Triple integrals"
chapter: '13'
order: 4
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "Triple integrals over boxes and general solids, reading limits from a sketch, changing the order of integration; volume, mass and centre of mass of a solid with varying density."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute a triple integral over a box as three iterated integrals;
- describe a solid $E=\lbrace(x,y)\in D,\ u_1(x,y)\le z\le u_2(x,y)\rbrace$ and read the limits from a sketch;
- rewrite an iterated integral in a different order.

</div>

## Why this lesson

The mass of an object with varying density, the charge in a region of space, the probability of three random variables: all are integrals over three-dimensional solids. The idea is exactly that of double integrals; the main difficulty is setting the limits.

## Definition and Fubini's theorem

![Triple integral volume element dV]({{ site.baseurl }}/img/chapter13/13_04_triple_integral_box.svg)
*Triple integration sums $f(x, y, z)\,dV$ over infinitesimal boxes $dV = dx\,dy\,dz$ filling $E$.*

The triple integral $\iiint_Ef\,dV$ is defined with Riemann sums over small boxes, as for double integrals. For $f$ continuous on a box $B=[a,b]\times[c,d]\times[r,s]$, Fubini's theorem (proved exactly as in lesson 13_01) gives

$$\iiint_Bf\,dV=\int_r^s\int_c^d\int_a^bf(x,y,z)\,dx\,dy\,dz,$$

and any of the six orders may be used.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $E=\lbrace(x,y)\in D,\ u_1(x,y)\le z\le u_2(x,y)\rbrace$ with continuous $u_1$, $u_2$ and $f$ is continuous on $E$, then

$$\iiint_Ef\,dV=\iint_D\Big(\int_{u_1(x,y)}^{u_2(x,y)}f(x,y,z)\,dz\Big)dA.$$

</div>

The proof is like theorem 1 of lesson 13_02: extend $f$ by 0 to a box containing $E$ and apply Fubini. With $f=1$: $\iiint_E1\,dV=\iint_D(u_2-u_1)\,dA$ is the volume, as in lesson 13_02.

{% include interactive-frame.html path="interactives/chapter13/triple-integral-regions-en.html" title="Limits in z and the shadow D" description="Drag a point in D; the vertical line gives the inner limits in z." height="740px" %}

<div class="textbook-example" markdown="1">
**Example 1.** $\iiint_{[0,1]\times[0,2]\times[0,3]}xyz\,dV=\tfrac12\cdot2\cdot\tfrac92=\tfrac92.$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A tetrahedron).** $E$: $x,y,z\ge0$, $x+y+z\le1$. In $z$ first: $0\le z\le1-x-y$ over the triangle $D$: $0\le y\le1-x$, $0\le x\le1$. The volume is $\tfrac16$ (lesson 13_02, exercise 5). To compute $\iiint_Ez\,dV$, slice in $z$: the slice at height $z$ is a triangle of area $\tfrac{(1-z)^2}2$, so

$$\iiint_Ez\,dV=\int_0^1z\,\frac{(1-z)^2}2\,dz=\frac12\Big(\frac12-\frac23+\frac14\Big)=\frac1{24}.$$

</div>

<div class="textbook-example" markdown="1">
**Example 3.** The solid between the paraboloid $z=x^2+y^2$ and the plane $z=4$. Its projection $D$ is the disc $r\le2$, and $x^2+y^2\le z\le4$:

$$V=\iint_D(4-x^2-y^2)\,dA=\int_0^{2\pi}\int_0^2(4-r^2)\,r\,dr\,d\theta=2\pi(8-4)=8\pi.$$

</div>

## Application: mass and centre of mass

An object occupying $E$ with density $\rho(x,y,z)$ has mass $m=\iiint_E\rho\,dV$ and centre of mass $\bar x=\tfrac1m\iiint_Ex\rho\,dV$ (similarly for $\bar y$, $\bar z$).

The cube $[0,1]^3$ with density $\rho=x+y+z$ (heavier towards one corner): $m=\tfrac32$; $\iiint x(x+y+z)\,dV=\tfrac13+\tfrac14+\tfrac14=\tfrac56$, so $\bar x=\tfrac{5/6}{3/2}=\tfrac59$, and the same for $\bar y$, $\bar z$ by symmetry. The centre of mass moves away from the centre $(\tfrac12,\tfrac12,\tfrac12)$ towards the heavy corner.

## Exercises

**Basic.**

1. $\iiint_{[0,1]^3}(x+y+z)\,dV$.
2. $\iiint_{[0,1]\times[0,1]\times[0,2]}xy^2z\,dV$.

<details markdown="1">
<summary>Answers</summary>

1. $3\cdot\tfrac12=\tfrac32$.
2. $\tfrac12\cdot\tfrac13\cdot2=\tfrac13$.

</details>

**Intermediate.**

3. Find the volume of the solid in the first octant below the plane $2x+3y+z=6$.
4. Compute $\iiint_Ex\,dV$ for the tetrahedron of example 2.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. A tetrahedron with intercepts $3$, $2$, $6$: volume $\tfrac{3\cdot2\cdot6}6=6$.
4. $\tfrac1{24}$, by the symmetry between $x$ and $z$.
{: start="3"}

</details>

**Advanced.**

5. Rewrite $\int_0^1\int_0^x\int_0^yf\,dz\,dy\,dx$ in the order $dx\,dy\,dz$.
6. Show that the volume of the "simplex" $x_1,\dots,x_n\ge0$, $x_1+\dots+x_n\le1$ is $\tfrac1{n!}$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. The region is $0\le z\le y\le x\le1$: $\int_0^1\int_z^1\int_y^1f\,dx\,dy\,dz$.
6. Induction: the slice at $x_n=t$ is an $(n-1)$-dimensional simplex scaled by $1-t$, with volume $\tfrac{(1-t)^{n-1}}{(n-1)!}$; integrating in $t$ gives $\tfrac1{n!}$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Evaluate $\iiint_E xyz\,dV$ over the tetrahedron $x,y,z\ge0$, $x+y+z\le1$.
8. Evaluate $\iiint_E z\,dV$ where $E$ is bounded by $z=0$, $z=x^2+y^2$, $x=0$, $y=0$, and $x+y=1$.
9. Find the volume of the solid bounded by the parabolic cylinders $z=x^2$, $z=4-x^2$ and the planes $y=0$, $y+z=5$.
10. Rewrite $\int_0^1\int_{\sqrt x}^1\int_0^{1-y}f(x,y,z)\,dz\,dy\,dx$ in the order $dx\,dz\,dy$.
11. Evaluate $\iiint_E\dfrac{dV}{(1+x+y+z)^3}$ over the tetrahedron $x,y,z\ge0$, $x+y+z\le1$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $\int_0^1\int_0^{1-x}xy\cdot\tfrac{(1-x-y)^2}{2}\,dy\,dx=\dfrac{1}{720}$.
8. $\int_0^1\int_0^{1-x}\tfrac{(x^2+y^2)^2}{2}\,dy\,dx=\dfrac{7}{180}$.
9. The cylinders meet at $x=\pm\sqrt2$: $V=\int_{-\sqrt2}^{\sqrt2}\int_{x^2}^{4-x^2}(5-z)\,dz\,dx=\int_{-\sqrt2}^{\sqrt2}3(4-2x^2)\,dx=16\sqrt2$.
10. Region $0\le y\le1$, $0\le z\le1-y$, $0\le x\le y^2$: $\int_0^1\int_0^{1-y}\int_0^{y^2}f(x,y,z)\,dx\,dz\,dy$.
11. Integrating in $z$ yields $\tfrac12\big(\tfrac1{(1+x+y)^2}-\tfrac14\big)$; integrating in $y$ and $x$ gives $\dfrac{\ln2}{2}-\dfrac{5}{16}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A triple integral over a box: three iterated integrals, in any order.
- General solids: $z$ between two surfaces over the projection $D$, then a double integral over $D$.
- Slicing (in $z$) helps when slice areas are easy.
- Mass $\iiint\rho\,dV$, centre of mass $\tfrac1m\iiint x\rho\,dV$.
</div>
