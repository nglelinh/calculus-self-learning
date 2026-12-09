---
layout: post
title: "Surface integrals of vector fields and flux"
chapter: '15'
order: 3
lang: en
categories:
- chapter15
lesson_type: required
excerpt: "Oriented surfaces, the flux of a vector field through a surface, formulas for graphs and spheres; the non-orientable Möbius strip; the electric flux of a point charge."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- orient a surface and explain why the Möbius strip cannot be oriented;
- compute the flux $\iint_SF\cdot n\,dS$ through parametric surfaces, graphs and spheres;
- interpret flux as the amount of fluid crossing a surface per unit time.

</div>

## Why this lesson

Put a net into a stream: how much water passes through it each second? Only the component of velocity perpendicular to the net carries water through, and we must say which way counts as "through". That quantity is flux, central to Gauss's law in electricity and to the theorems of Stokes and Gauss in the next two lessons.

## Oriented surfaces

![Vector surface flux across oriented surface]({{ site.baseurl }}/img/chapter15/15_03_surface_flux.svg)
*Flux $\iint_S \mathbf{F}\cdot\mathbf{n}\,dS$ measures the net flow of $\mathbf{F}$ across $S$ aligned with unit normal $\mathbf{n}$.*

<div class="textbook-definition" markdown="1">
**Definition.** A surface $S$ is **orientable** if one can choose a unit normal $n$ that varies continuously over the whole surface. Such a choice is an **orientation** of $S$. A closed surface (the boundary of a solid) is usually oriented by the **outward normal**.
</div>

The Möbius strip (a strip of paper given a half twist and glued end to end) is not orientable: going once around the strip, the normal comes back pointing the opposite way. One cannot speak of flux "through" a Möbius strip.

## Flux

<div class="textbook-definition" markdown="1">
**Definition.** The **flux** of a continuous field $F$ through an oriented surface $S$ is

$$\iint_SF\cdot dS=\iint_SF\cdot n\,dS.$$

If $r:D\to\mathbb R^3$ is a parametrisation with $r_u\times r_v$ pointing the same way as $n$, then $n\,dS=(r_u\times r_v)\,du\,dv$, so

$$\iint_SF\cdot dS=\iint_DF(r(u,v))\cdot(r_u\times r_v)\,du\,dv.$$

</div>

Reversing the orientation changes the sign of the flux. For a graph $z=g(x,y)$ oriented upward ($r_x\times r_y=(-g_x,-g_y,1)$):

$$\iint_SF\cdot dS=\iint_D\big(-Pg_x-Qg_y+R\big)\,dA.$$

When $F$ is a fluid velocity, $F\cdot n\,\Delta S$ approximates the volume crossing the patch $\Delta S$ per unit time (the volume of a slanted box with base $\Delta S$ and edge $F$).

{% include interactive-frame.html path="interactives/chapter15/surface-flux-en.html" title="Flux through a surface" description="Cells coloured by the sign of F · n; their sum is the flux." height="720px" %}

<div class="textbook-example" markdown="1">
**Example 1.** $F=(x,y,z)$ through the sphere of radius $R$, oriented outward. On the sphere $n=r/R$, so $F\cdot n=R$ and the flux is $R\cdot4\pi R^2=4\pi R^3$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Rain).** Rain falls straight down uniformly, $F=(0,0,-1)$. The (downward) flux through the upper hemisphere of radius $R$: with $n$ pointing inward, $F\cdot n=\cos\varphi$, so the flux is $\int_0^{2\pi}\int_0^{\pi/2}\cos\varphi\,R^2\sin\varphi\,d\varphi\,d\theta=\pi R^2$. The dome catches exactly as much rain as the disc of its shadow.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (A graph).** $F=(y,x,z)$ through the paraboloid $z=1-x^2-y^2$, $z\ge0$, oriented upward. $g_x=-2x$, $g_y=-2y$:

$$\iint_D\big(2xy+2xy+1-x^2-y^2\big)\,dA=0+\int_0^{2\pi}\int_0^1(1-r^2)\,r\,dr\,d\theta=\frac\pi2.$$

(The term $4xy$ integrates to 0 over the disc by symmetry.)
</div>

## Application: a point charge

A charge $q$ at the origin produces the electric field $E=\dfrac{q}{4\pi\varepsilon_0}\dfrac{r}{\lVert r\rVert^3}$. On the sphere of radius $R$, $E\cdot n=\dfrac q{4\pi\varepsilon_0R^2}$, so the outward flux is $\dfrac q{4\pi\varepsilon_0R^2}\cdot4\pi R^2=\dfrac q{\varepsilon_0}$, **independent of $R$**: the number of "field lines" leaving is fixed. Lesson 15_05 proves this for every closed surface enclosing the charge (Gauss's law).

**Heat.** By Fourier's law, the heat flow is $q=-k\nabla T$. The flux of $q$ through the wall of a pot is the power escaping as heat (W).

## Exercises

**Basic.**

1. The flux of $F=(0,0,z)$ out of the unit sphere.
2. The flux of $F=(x,y,0)$ out of the side of the cylinder $x^2+y^2=1$, $0\le z\le2$.

<details markdown="1">
<summary>Answers</summary>

1. $F\cdot n=z^2$: $\iint z^2\,dS=\tfrac{4\pi}3$ (lesson 15_02).
2. $F\cdot n=x^2+y^2=1$: equal to the area $4\pi$.

</details>

**Intermediate.**

3. The flux of $F=(1,1,1)$ through the triangle $x+y+z=1$, $x,y,z\ge0$, oriented upward.
4. The flux of $F=(0,0,1)$ out of the unit sphere (the whole closed surface). Explain the result.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $g=1-x-y$: $-P(-1)-Q(-1)+R=3$, times the area $\tfrac12$ of $D$: $\tfrac32$.
4. The upper half gives $\pi$, the lower half $-\pi$: total 0. A uniform field leaves exactly as much as it enters.
{: start="3"}

</details>

**Advanced.**

5. Show that the flux of $F=\dfrac{r}{\lVert r\rVert^3}$ through a patch of a sphere centred at the origin equals its solid angle (the area of the patch projected onto the unit sphere).
6. Write the Möbius strip as $r(u,v)=\big((1+\tfrac v2\cos\tfrac u2)\cos u,\,(1+\tfrac v2\cos\tfrac u2)\sin u,\,\tfrac v2\sin\tfrac u2\big)$ and check that at $v=0$, $r_u\times r_v$ at $u=0$ and at $u=2\pi$ point in opposite directions.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. On the sphere of radius $R$, $F\cdot n=1/R^2$ and $dS=R^2\,d\Omega$, so the flux is $\iint d\Omega$.
6. At $v=0$: $r_u=(-\sin u,\cos u,0)$, $r_v=\tfrac12(\cos\tfrac u2\cos u,\cos\tfrac u2\sin u,\sin\tfrac u2)$. At $u=0$: $r_v=(\tfrac12,0,0)$; at $u=2\pi$: $r_v=(-\tfrac12,0,0)$, while $r_u=(0,1,0)$ in both, so the cross product changes sign.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Compute the upward flux of $F=(x,y,z^2)$ across the paraboloid $z=x^2+y^2$ below $z=1$.
8. Compute the outward flux of $F=(y,-x,z)$ across the lateral surface of the cylinder $x^2+y^2=R^2$, $0\le z\le h$.
9. Compute the upward flux of $F=(x^2,y^2,z^2)$ across the portion of the plane $x+y+z=1$ in the first octant.
10. Compute the upward flux of $F=(x,y,0)$ across the upper hemisphere $x^2+y^2+z^2=R^2$, $z\ge0$.
11. Let $S$ be the part of the plane $ax+by+cz=d$ ($c>0$) above a planar region $D$ of area $A$, oriented upward. Show that the flux of a constant field $F=(F_1,F_2,F_3)$ across $S$ equals $\dfrac{aF_1+bF_2+cF_3}{c}A$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $n\,dS=(-2x,-2y,1)\,dA$: $\iint_{r\le1}(-2r^2+r^4)\,dA=2\pi\int_0^1(-2r^3+r^5)\,dr=-\dfrac{2\pi}{3}$.
8. Outward normal $n=(x/R,y/R,0)$ gives $F\cdot n=0$, so the flux is $0$.
9. With $z=1-x-y$ and $n\,dS=(1,1,1)\,dx\,dy$: $\int_0^1\int_0^{1-x}\big(x^2+y^2+(1-x-y)^2\big)\,dy\,dx=\dfrac14$.
10. Using $n=\tfrac1R(x,y,z)$ and $dS=\tfrac Rz\,dA$, $F\cdot n\,dS=\dfrac{x^2+y^2}{z}\,dA$: $2\pi\int_0^R\dfrac{r^3}{\sqrt{R^2-r^2}}\,dr=\dfrac{4\pi R^3}{3}$.
11. Writing $z=\tfrac{d-ax-by}{c}$ gives $n\,dS=\big(\tfrac ac,\tfrac bc,1\big)\,dA$, so $F\cdot n\,dS=\dfrac{aF_1+bF_2+cF_3}{c}\,dA$; integrating over $D$ gives the result.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- An oriented surface has a continuous unit normal; the Möbius strip has none.
- Flux $\iint F\cdot n\,dS=\iint F(r)\cdot(r_u\times r_v)\,du\,dv$; reversing the orientation changes the sign.
- Upward graph: $\iint(-Pg_x-Qg_y+R)\,dA$.
- A point charge: the flux through a sphere is $q/\varepsilon_0$, independent of the radius.
</div>
