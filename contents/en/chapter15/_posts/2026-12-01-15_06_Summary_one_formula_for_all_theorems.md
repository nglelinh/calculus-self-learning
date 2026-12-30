---
layout: post
title: "Summary: one formula for all the theorems"
chapter: '15'
order: 6
lang: en
categories:
- chapter15
lesson_type: required
excerpt: "Comparing Newton–Leibniz, the fundamental theorem for line integrals, Green, Stokes and Gauss; the general form: the integral of ω over the boundary equals the integral of dω; d² = 0 and the boundary of a boundary is empty; Maxwell's four equations."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- fit the five big theorems of calculus into one pattern, "the integral of a derivative over a region equals an integral over its boundary";
- read the general form $\int_{\partial\Omega}\omega=\int_\Omega d\omega$ at an introductory level;
- relate $\operatorname{curl}\nabla=0$ and $\operatorname{div}\operatorname{curl}=0$ to $d^2=0$;
- write Maxwell's four equations in integral and differential form.

</div>

## Why this lesson

From chapter 4 until now we have met five theorems that look very different. In fact they are one: each says that adding up a "derivative" inside a region equals adding up a function on its boundary, because the contributions inside cancel. Seeing this helps you remember them, check signs, and opens the way to differential geometry.

## Demidovich Problem Set (Chapter 15)

![Unification of the five integral theorems]({{ site.baseurl }}/img/chapter15/15_06_unified_stokes_diagram.svg)
*Newton–Leibniz, Line FTC, Green, Stokes, and Gauss all unify under the single formula $\int_{\partial\Omega}\omega = \int_\Omega d\omega$.*

Ten Surface Integrals, Stokes' Theorem, and Divergence Theorem problems from Demidovich (Ch. 7, Sec. 6–7):

1. Find the surface area of the paraboloid $z = x^2 + y^2$ below $z = 4$.
2. Evaluate $\iint_S (x^2 + y^2)\,dS$ over the sphere $x^2 + y^2 + z^2 = R^2$.
3. Evaluate $\iint_S z\,dS$ over the part of $x + y + z = 1$ in the first octant.
4. Compute the outward flux of $\vec{F} = (x, y, z)$ across $x^2 + y^2 + z^2 = R^2$.
5. Use the Divergence Theorem to compute the flux of $\vec{F} = (x^3, y^3, z^3)$ across $x^2 + y^2 + z^2 = 1$.
6. Compute the outward flux of $\vec{F} = (2x, -y, 3z)$ across the box $[0, 1] \times [0, 2] \times [0, 3]$.
7. Explain why the flux of $\text{curl}\,\vec{F}$ across any closed surface is $0$.
8. Use Stokes' theorem to evaluate $\oint_C (y\,dx + z\,dy + x\,dz)$ around the boundary of $x + y + z = 1$ in the first octant (oriented positively from $(1, 0, 0)$).
9. Use Stokes' theorem to evaluate $\oint_C (z\,dx + x\,dy + y\,dz)$ around $x^2 + y^2 = R^2, z = 1$.
10. Compute the outward flux of $\vec{F} = (x - y, y - z, z - x)$ across $x^2 + y^2 + z^2 = 4$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 15)</summary>

1. $\tfrac{\pi}{6}(17\sqrt{17} - 1)$.
2. $8\pi R^4 / 3$.
3. $\sqrt{3}/6$.
4. $4\pi R^3$.
5. $12\pi / 5$.
6. $24$.
7. By the Divergence Theorem, $\iiint_V \text{div}(\text{curl}\,\vec{F})\,dV = 0$.
8. $-3/2$.
9. $\pi R^2$.
10. $32\pi$.

</details>

## Summary table

| Theorem | Region $\Omega$ | Boundary $\partial\Omega$ | Formula |
|---|---|---|---|
| Newton–Leibniz (lesson 04_03) | interval $[a,b]$ | two points $a$, $b$ | $\int_a^bf'\,dx=f(b)-f(a)$ |
| Line integral of a gradient (lesson 14_04) | curve $C$ | two endpoints $A$, $B$ | $\int_C\nabla f\cdot dr=f(B)-f(A)$ |
| Green (lesson 14_05) | plane region $D$ | closed curve | $\oint P\,dx+Q\,dy=\iint(Q_x-P_y)\,dA$ |
| Stokes (lesson 15_04) | surface $S$ | closed curve | $\oint F\cdot dr=\iint\operatorname{curl}F\cdot n\,dS$ |
| Gauss (lesson 15_05) | solid $E$ | closed surface | $\iint F\cdot n\,dS=\iiint\operatorname{div}F\,dV$ |

In each row, the left side is an integral over the (oriented) boundary and the right side is an integral of a "derivative" ($f'$, $\nabla$, curl, div) over the region. Every proof has the same idea: cut the region into small cells, apply the fundamental theorem of calculus on each cell, and the shared faces cancel.

{% include reel.html src="vector-calculus-blueprint.mp4" caption="All of Vector Calculus on a Technical Blueprint: connecting Gradient ∇f and conservative fields, Divergence ∇·F and Gauss’s theorem, Curl ∇×F and Stokes’ theorem, and unifying Green, Stokes, and Gauss under ∫_Ω dω = ∫_{∂Ω} ω." %}

## Differential forms and the general formula

Without going into technical detail, the unifying language can be described as follows.

- A **0-form** is a function $f$. A **1-form** is an expression $P\,dx+Q\,dy+R\,dz$, the thing we integrate over curves. A **2-form** is $A\,dy\wedge dz+B\,dz\wedge dx+C\,dx\wedge dy$, the thing we integrate over surfaces (it corresponds to the flux of $(A,B,C)$). A **3-form** is $g\,dx\wedge dy\wedge dz$, the thing we integrate over solids.
- The **exterior derivative** $d$ turns a $k$-form into a $(k+1)$-form: $df=f_xdx+f_ydy+f_zdz$ (the gradient); $d$ of a 1-form gives the 2-form corresponding to curl; $d$ of a 2-form gives the 3-form corresponding to div. Computation rules: $dx\wedge dx=0$ and $dy\wedge dx=-dx\wedge dy$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (General Stokes, stated without proof).** If $\Omega$ is a bounded oriented $k$-dimensional "manifold" whose boundary $\partial\Omega$ has the compatible orientation, and $\omega$ is a smooth $(k-1)$-form, then

$$\int_{\partial\Omega}\omega=\int_\Omega d\omega.$$

</div>

<div class="textbook-example" markdown="1">
**Example 1 (Green is the case $k=2$).** $\omega=P\,dx+Q\,dy$. Then $d\omega=dP\wedge dx+dQ\wedge dy=(P_y\,dy)\wedge dx+(Q_x\,dx)\wedge dy=(Q_x-P_y)\,dx\wedge dy$ (the terms $dx\wedge dx$, $dy\wedge dy$ vanish). The general formula gives exactly Green's theorem.
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($d^2=0$).** For a function $f$ of two variables: $d(df)=d(f_x\,dx+f_y\,dy)=(f_{xy}-f_{yx})\,dx\wedge dy=0$ by Schwarz. In three dimensions, $d^2=0$ is exactly the two identities $\operatorname{curl}\nabla f=0$ and $\operatorname{div}\operatorname{curl}F=0$ of lesson 14_01. The geometric dual: **the boundary of a boundary is empty** ($\partial\partial\Omega=\varnothing$); for example, the boundary of a ball is a sphere, and a sphere has no boundary. Combined with theorem 1: $\int_\Omega d(d\omega)=\int_{\partial\Omega}d\omega=\int_{\partial\partial\Omega}\omega=0$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (One computation, two ways).** The flux of $\operatorname{curl}F$ out of a sphere: by Gauss it is $\iiint\operatorname{div}\operatorname{curl}F=0$; by Stokes, the sphere has no boundary, so it is 0. The two ways are two faces of $d^2=0$ and $\partial^2=\varnothing$.
</div>

## Application: Maxwell's four equations

| Law | Integral form | Differential form (via Gauss or Stokes) |
|---|---|---|
| Gauss for electricity | $\iint_SE\cdot n\,dS=Q/\varepsilon_0$ | $\operatorname{div}E=\rho/\varepsilon_0$ |
| No magnetic monopoles | $\iint_SB\cdot n\,dS=0$ | $\operatorname{div}B=0$ |
| Faraday | $\oint_CE\cdot dr=-\tfrac{d}{dt}\iint_SB\cdot n\,dS$ | $\operatorname{curl}E=-\partial_tB$ |
| Ampère–Maxwell | $\oint_CB\cdot dr=\mu_0I+\mu_0\varepsilon_0\tfrac{d}{dt}\iint_SE\cdot n\,dS$ | $\operatorname{curl}B=\mu_0J+\mu_0\varepsilon_0\partial_tE$ |

From the differential form, taking the curl of Faraday's equation and using $\operatorname{curl}\operatorname{curl}=\nabla\operatorname{div}-\Delta$ (lesson 14_01, exercise 5) in a vacuum gives the wave equation $\partial_t^2E=\tfrac1{\mu_0\varepsilon_0}\Delta E$ with speed $1/\sqrt{\mu_0\varepsilon_0}\approx3\times10^8$ m/s: light is an electromagnetic wave.

## Exercises

**Basic.**

1. Which theorem suits each integral? (a) $\oint_C$ over a circle in the plane; (b) the flux out of the surface of a cube; (c) the circulation along the rim of an umbrella.
2. Compute $d\omega$ for $\omega=x\,dy-y\,dx$ and deduce the area formula of lesson 14_05.

<details markdown="1">
<summary>Answers</summary>

1. (a) Green; (b) Gauss; (c) Stokes (the rim is the boundary of the umbrella's surface).
2. $d\omega=dx\wedge dy-dy\wedge dx=2\,dx\wedge dy$, so $\oint\omega=2\cdot$ area.

</details>

**Intermediate.**

3. For $\omega=P\,dx+Q\,dy+R\,dz$, compute $d\omega$ and recognise its coefficients as the three components of $\operatorname{curl}F$.
4. Use Ampère's law to find the magnetic field inside a cylindrical wire of radius $a$ carrying a uniformly distributed current $I$, at distance $r<a$ from the axis.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $d\omega=(R_y-Q_z)\,dy\wedge dz+(P_z-R_x)\,dz\wedge dx+(Q_x-P_y)\,dx\wedge dy$.
4. The current through the disc of radius $r$ is $I\,r^2/a^2$, so $B\cdot2\pi r=\mu_0Ir^2/a^2$, $B=\dfrac{\mu_0Ir}{2\pi a^2}$.
{: start="3"}

</details>

**Advanced.**

5. Check $\partial\partial=\varnothing$ for the oriented triangle $[A,B,C]$: its boundary is $[B,C]-[A,C]+[A,B]$; compute the boundary of the boundary using $\partial[P,Q]=Q-P$.
6. Take the divergence of the Ampère–Maxwell equation and use Gauss's law to deduce $\partial_t\rho+\operatorname{div}J=0$. What does it mean physically?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $(C-B)-(C-A)+(B-A)=0$.
6. $\operatorname{div}\operatorname{curl}B=0$ gives $0=\mu_0\operatorname{div}J+\mu_0\varepsilon_0\partial_t\operatorname{div}E=\mu_0(\operatorname{div}J+\partial_t\rho)$: conservation of charge, the same form as the continuity equation of lesson 15_05. Maxwell's term is needed for this to hold.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. For the $2$-form $\omega=x\,dy\wedge dz+y\,dz\wedge dx+z\,dx\wedge dy$, compute $d\omega$ and explain how $\iint_{\partial E}\omega=\iiint_E d\omega$ recovers the volume formula $V(E)=\tfrac13\iint_{\partial E}r\cdot n\,dS$.
8. Compute the exterior derivative $d\omega$ of $\omega=f\,dg$ for smooth functions $f,g$ on $\mathbb R^2$, and deduce Green's theorem in the form $\oint_{\partial D}f\,dg=\iint_D df\wedge dg$.
9. Identify the classical theorem corresponding to $\int_{\partial M}\omega=\int_M d\omega$ when: (a) $\omega$ is a $0$-form on $[a,b]$; (b) $\omega$ is a $1$-form on a surface with boundary in $\mathbb R^3$; (c) $\omega$ is a $2$-form on a solid in $\mathbb R^3$.
10. Verify directly that $d(d\omega)=0$ for any $C^2$ $1$-form $\omega=P\,dx+Q\,dy+R\,dz$ on $\mathbb R^3$, and state the corresponding vector calculus identity.
11. Consider the $1$-form $\omega=\dfrac{-y\,dx+x\,dy}{x^2+y^2}$ on $\mathbb R^2\setminus\lbrace 0\rbrace$. Verify that $d\omega=0$, yet $\oint_{x^2+y^2=1}\omega=2\pi\ne0$. Why does this not contradict Stokes' or Green's theorem?
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $d\omega=3\,dx\wedge dy\wedge dz$. Since $\omega$ represents the flux form of $r=(x,y,z)$, $\iint_{\partial E}r\cdot n\,dS=3\iiint_E dV=3V(E)$.
8. $d(f\,dg)=df\wedge dg+f\,d(dg)=df\wedge dg$ since $d^2g=0$; the generalized Stokes theorem $\int_{\partial D}\omega=\int_D d\omega$ gives the result.
9. (a) Fundamental theorem of calculus; (b) Stokes' theorem; (c) Divergence (Gauss') theorem.
10. $d\omega=(R_y-Q_z)\,dy\wedge dz+(P_z-R_x)\,dz\wedge dx+(Q_x-P_y)\,dx\wedge dy$; taking $d$ again gives $(R_{yx}-Q_{zx}+P_{zy}-R_{xy}+Q_{xz}-P_{yz})\,dx\wedge dy\wedge dz=0$ by Clairaut's theorem, which is $\operatorname{div}(\operatorname{curl}F)=0$.
11. Direct differentiation shows $Q_x-P_y=0$, so $d\omega=0$ on $\mathbb R^2\setminus\lbrace 0\rbrace$. There is no contradiction because the unit disc $x^2+y^2\le1$ contains $(0,0)$, where $\omega$ is undefined.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The five theorems (Newton–Leibniz, gradient, Green, Stokes, Gauss) all say: the integral of a derivative over a region equals an integral over its boundary.
- The common language: $\int_{\partial\Omega}\omega=\int_\Omega d\omega$.
- $d^2=0$ corresponds to $\operatorname{curl}\nabla=0$ and $\operatorname{div}\operatorname{curl}=0$; the boundary of a boundary is empty.
- Maxwell's equations pass between integral and differential form via Gauss and Stokes.
</div>
