---
layout: post
title: "Surface integrals of scalar functions"
chapter: '15'
order: 2
lang: en
categories:
- chapter15
lesson_type: required
excerpt: "Integrals of scalar functions over surfaces, using symmetry; the mass, centre of mass and moment of inertia of thin shells; average temperature over a sphere."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute $\iint_Sf\,dS$ with a parametrisation of the surface;
- use symmetry to simplify integrals over spheres;
- compute the mass, centre of mass and moment of inertia of thin shells.

</div>

## Why this lesson

The arc-length line integral (lesson 14_02) adds up a quantity along a wire. The scalar surface integral does the same on a thin shell: the mass of an eggshell of varying thickness, the charge on the surface of a conductor, the average temperature over the Earth's surface.

## Definition

![Scalar surface integral over patches dS]({{ site.baseurl }}/img/chapter15/15_02_surface_integral_scalar.svg)
*Each curved surface patch $dS = \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert\,du\,dv$ is weighted by $f$ and summed over $S$.*

<div class="textbook-definition" markdown="1">
**Definition.** Let $S$ be a smooth surface parametrised by $r:D\to\mathbb R^3$ and $f$ continuous on $S$:

$$\iint_Sf\,dS=\iint_Df(r(u,v))\,\lVert r_u\times r_v\rVert\,du\,dv.$$

</div>

With $f=1$ we get the area (lesson 15_01). As with arc-length integrals, the value does not depend on the parametrisation: under a change of parameters $(u,v)=\Phi(s,t)$, $r_s\times r_t=(r_u\times r_v)\det J_\Phi$, and the change-of-variables formula (lesson 13_03) absorbs $\lvert\det J_\Phi\rvert$.

Two common cases: on a sphere, $dS=R^2\sin\varphi\,d\varphi\,d\theta$; on a graph $z=g(x,y)$, $dS=\sqrt{1+g_x^2+g_y^2}\,dA$.

<div class="textbook-example" markdown="1">
**Example 1 (Symmetry).** $\iint_Sz^2\,dS$ over the unit sphere. By symmetry $\iint x^2=\iint y^2=\iint z^2$, and their sum is $\iint1\,dS=4\pi$ (since $x^2+y^2+z^2=1$ on $S$). So $\iint_Sz^2\,dS=\tfrac{4\pi}3$, with no integration.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $\iint_Sz\,dS$ over the upper hemisphere $z\ge0$ of radius $R$:

$$\int_0^{2\pi}\int_0^{\pi/2}R\cos\varphi\cdot R^2\sin\varphi\,d\varphi\,d\theta=2\pi R^3\cdot\frac12=\pi R^3.$$

Dividing by the area $2\pi R^2$: the centre of mass of a hemispherical shell is at height $\bar z=R/2$, exactly halfway (a consequence of Archimedes' theorem, lesson 15_01). For the solid hemisphere, $\bar z=\tfrac38R$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (A graph).** $\iint_Sy\,dS$, where $S$ is $z=x+y^2$, $0\le x\le1$, $0\le y\le2$. $dS=\sqrt{1+1+4y^2}\,dA$:

$$\int_0^1\int_0^2y\sqrt{2+4y^2}\,dy\,dx=\Big[\frac{(2+4y^2)^{3/2}}{12}\Big]_0^2=\frac{18^{3/2}-2^{3/2}}{12}=\frac{13\sqrt2}3\approx6.13.$$

</div>

## Applications

**The moment of inertia of a spherical shell.** A thin uniform shell of radius $R$ and mass $M$: by example 1 (scaled by $R$), $\iint(x^2+y^2)\,dS=\tfrac23\iint(x^2+y^2+z^2)\,dS=\tfrac23R^2\cdot4\pi R^2$. Multiplying by the density $\tfrac M{4\pi R^2}$: $I_z=\tfrac23MR^2$, matching lesson 13_05 (exercise 6). A hollow ball is harder to spin than a solid ball of the same mass ($\tfrac25MR^2$).

**Average temperature.** The average of $f$ over $S$ is $\tfrac1{A(S)}\iint_Sf\,dS$. A simple model of a planet's surface temperature is $T=T_0-T_1\cos^2\varphi$ with $T_1>0$ ($T_0$ at the equator $\varphi=\pi/2$, colder by $T_1$ at the poles); by example 1 the average is $T_0-\tfrac13T_1$, closer to the equatorial temperature than to the polar one. The average is by area, not by latitude; the region near the equator has more area.

## Exercises

**Basic.**

1. $\iint_S(x^2+y^2)\,dS$ over the unit sphere.
2. $\iint_Sz\,dS$ over the cylinder $x^2+y^2=1$, $0\le z\le2$.

<details markdown="1">
<summary>Answers</summary>

1. $\tfrac23\cdot4\pi=\tfrac{8\pi}3$.
2. $dS=d\theta\,dz$: $2\pi\int_0^2z\,dz=4\pi$.

</details>

**Intermediate.**

3. $\iint_Sz^2\,dS$ over the upper hemisphere of radius $R$.
4. $\iint_Sxyz\,dS$ over the unit sphere. Explain without computing.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\int_0^{2\pi}\int_0^{\pi/2}R^2\cos^2\varphi\,R^2\sin\varphi\,d\varphi\,d\theta=\tfrac{2\pi R^4}3$.
4. It is 0: $x\to-x$ maps the sphere to itself but changes the sign of the integrand.
{: start="3"}

</details>

**Advanced.**

5. Compute $\iint_S\dfrac{dS}{\lVert X-P\rVert}$, where $S$ is the unit sphere and $P=(0,0,d)$ with $d>1$. (This is the gravitational potential of a shell at an outside point.)
6. Show that the centre of mass of a hemispherical shell is at $R/2$ using the zone theorem (lesson 15_01), without integrating $z$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\lVert X-P\rVert^2=1+d^2-2d\cos\varphi$. With $w=\cos\varphi$: $2\pi\int_{-1}^1\tfrac{dw}{\sqrt{1+d^2-2dw}}=\tfrac{2\pi}{d}\big[(d+1)-(d-1)\big]=\tfrac{4\pi}d$: as if the whole mass $4\pi$ were concentrated at the centre (Newton).
6. Area is spread uniformly in $z$ over $[0,R]$ (each slice of thickness $dz$ has area $2\pi R\,dz$), so the average of $z$ is $R/2$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Evaluate $\iint_S(x+y+z)\,dS$ where $S$ is the part of the plane $x+y+z=1$ in the first octant.
8. Evaluate $\iint_S z\,dS$ where $S$ is the part of the paraboloid $z=x^2+y^2$ below $z=1$.
9. Evaluate $\iint_S\dfrac{dS}{x^2+y^2+z^2}$ where $S$ is the lateral surface of the cylinder $x^2+y^2=R^2$, $-h\le z\le h$ ($R,h>0$).
10. Find the center of mass of the homogeneous conical surface $z=\sqrt{x^2+y^2}$, $0\le z\le h$.
11. Find the moment of inertia $I_z$ about the $z$-axis of a homogeneous spherical shell $x^2+y^2+z^2=R^2$ of mass $M$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. On $S$, $x+y+z=1$ and $dS=\sqrt3\,dx\,dy$: $\sqrt3\cdot\tfrac12=\dfrac{\sqrt3}{2}$.
8. $dS=\sqrt{1+4r^2}\,r\,dr\,d\theta$: $2\pi\int_0^1 r^3\sqrt{1+4r^2}\,dr=\dfrac{\pi(25\sqrt5+1)}{60}$ (substitute $u=1+4r^2$).
9. $dS=R\,d\theta\,dz$: $2\pi\int_{-h}^h\dfrac{R}{R^2+z^2}\,dz=4\pi\arctan\dfrac hR$.
10. By symmetry $\bar x=\bar y=0$. Since $dS=\sqrt2\,r\,dr\,d\theta$ and $z=r$: $\bar z=\dfrac{\int_0^h r^2\,dr}{\int_0^h r\,dr}=\dfrac23 h$.
11. With surface density $\sigma=\tfrac{M}{4\pi R^2}$: $I_z=\sigma\int_0^{2\pi}\int_0^\pi R^4\sin^3\varphi\,d\varphi\,d\theta=\tfrac23 MR^2$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\iint_Sf\,dS=\iint_Df(r)\lVert r_u\times r_v\rVert\,du\,dv$, independent of the parametrisation.
- Sphere: $dS=R^2\sin\varphi\,d\varphi\,d\theta$; graph: $dS=\sqrt{1+g_x^2+g_y^2}\,dA$.
- Symmetry helps: $\iint x^2=\iint y^2=\iint z^2$ over a sphere.
- A hemispherical shell has $\bar z=R/2$; a spherical shell has $I=\tfrac23MR^2$.
</div>
