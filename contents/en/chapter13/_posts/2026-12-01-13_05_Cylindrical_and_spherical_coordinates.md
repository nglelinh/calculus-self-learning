---
layout: post
title: "Cylindrical and spherical coordinates"
chapter: '13'
order: 5
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "The volume element in cylindrical and spherical coordinates, a proof of the Jacobian ρ² sin φ; the volume of a ball and an ice-cream cone; moments of inertia of a wheel and a ball."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write $dV=r\,dr\,d\theta\,dz$ (cylindrical) and $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$ (spherical), and prove the second;
- choose coordinates that match the symmetry of a solid;
- compute moments of inertia of symmetric bodies.

</div>

## Why this lesson

Pipes, wheels, balls, cones: in $x,y,z$ their limits are messy, but in cylindrical or spherical coordinates (lesson 09_04) the limits are constants. The integrals become short, provided we remember the Jacobian factor.

## Cylindrical coordinates

![Spherical coordinates and volume element dV]({{ site.baseurl }}/img/chapter13/13_05_cylindrical_spherical_dv.svg)
*In spherical coordinates $(\rho, \theta, \phi)$, the volume element is $dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta$.*

$x=r\cos\theta$, $y=r\sin\theta$, $z=z$. The Jacobian is $r$ (polar coordinates, with $z$ unchanged), so

$$dV=r\,dr\,d\theta\,dz.$$

<div class="textbook-example" markdown="1">
**Example 1.** $\iiint_E(x^2+y^2)\,dV$, where $E$ is the cylinder $r\le1$, $0\le z\le2$: $\int_0^2\int_0^{2\pi}\int_0^1r^2\cdot r\,dr\,d\theta\,dz=2\cdot2\pi\cdot\tfrac14=\pi$.
</div>

## Spherical coordinates

$x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$, with $\rho\ge0$, $0\le\varphi\le\pi$, $0\le\theta<2\pi$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $\dfrac{\partial(x,y,z)}{\partial(\rho,\varphi,\theta)}=\rho^2\sin\varphi$, so $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The Jacobian matrix is

$$\begin{pmatrix}\sin\varphi\cos\theta&\rho\cos\varphi\cos\theta&-\rho\sin\varphi\sin\theta\\\sin\varphi\sin\theta&\rho\cos\varphi\sin\theta&\rho\sin\varphi\cos\theta\\\cos\varphi&-\rho\sin\varphi&0\end{pmatrix}.$$

Expanding along the last row:

$$\cos\varphi\cdot\big(\rho^2\sin\varphi\cos\varphi\cos^2\theta+\rho^2\sin\varphi\cos\varphi\sin^2\theta\big)+\rho\sin\varphi\cdot\big(\rho\sin^2\varphi\cos^2\theta+\rho\sin^2\varphi\sin^2\theta\big)$$

$$=\rho^2\sin\varphi\cos^2\varphi+\rho^2\sin^3\varphi=\rho^2\sin\varphi.$$

Since $\sin\varphi\ge0$ on $[0,\pi]$, $\lvert J\rvert=\rho^2\sin\varphi$. Geometrically, a small cell has three mutually perpendicular edges $d\rho$, $\rho\,d\varphi$ and $\rho\sin\varphi\,d\theta$ (the radius of a circle of latitude is $\rho\sin\varphi$).
</div>

<div class="textbook-example" markdown="1">
**Example 2.** The volume of a ball: $\int_0^{2\pi}\int_0^\pi\int_0^R\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta=2\pi\cdot2\cdot\tfrac{R^3}3=\tfrac43\pi R^3$, much shorter than in lesson 13_03.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (An ice-cream cone).** The solid above the cone $z=\sqrt{x^2+y^2}$ (that is, $\varphi\le\pi/4$) and inside the sphere $\rho\le1$:

$$V=\int_0^{2\pi}\int_0^{\pi/4}\int_0^1\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta=2\pi\Big(1-\frac{\sqrt2}2\Big)\frac13=\frac{\pi(2-\sqrt2)}3\approx0.613.$$

</div>

## Application: moments of inertia (physics)

The moment of inertia about the $z$-axis is $I_z=\iiint_E(x^2+y^2)\,\rho_m\,dV$; it measures how hard the body is to spin.

- **A wheel** (solid cylinder of radius $R$, height $h$, mass $M$, uniform density $\tfrac M{\pi R^2h}$): $I_z=\tfrac M{\pi R^2h}\cdot2\pi h\int_0^Rr^3\,dr=\tfrac12MR^2$.
- **A solid ball** of radius $R$ and mass $M$: $x^2+y^2=\rho^2\sin^2\varphi$, so $\iiint(x^2+y^2)\,dV=\int_0^R\rho^4d\rho\int_0^\pi\sin^3\varphi\,d\varphi\int_0^{2\pi}d\theta=\tfrac{R^5}5\cdot\tfrac43\cdot2\pi$. Multiplying by the density $\tfrac{3M}{4\pi R^3}$: $I_z=\tfrac25MR^2$.

The ball has a smaller $I$ than a wheel of the same mass and radius, so it rolls down a slope faster.

## Exercises

**Basic.**

1. The volume of the cylinder $r\le2$, $0\le z\le3$ in cylindrical coordinates.
2. $\iiint_{\rho\le1}(x^2+y^2+z^2)\,dV$.

<details markdown="1">
<summary>Answers</summary>

1. $3\cdot2\pi\cdot2=12\pi$.
2. $\int\rho^4\sin\varphi=\tfrac15\cdot2\cdot2\pi=\tfrac{4\pi}5$.

</details>

**Intermediate.**

3. The mass of a ball of radius 1 whose density equals the distance to the centre.
4. The volume of the part of the ball $x^2+y^2+z^2\le4$ outside the cylinder $x^2+y^2\le1$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\int_0^1\rho^3d\rho\cdot2\cdot2\pi=\pi$.
4. The part inside the cylinder: $2\pi\int_0^12\sqrt{4-r^2}\,r\,dr=\tfrac{4\pi(8-3\sqrt3)}3$. Subtract from $\tfrac{32\pi}3$: $4\sqrt3\pi\approx21.77$.
{: start="3"}

</details>

**Advanced.**

5. Compute $\iiint_{\rho\le R}\dfrac{dV}{\sqrt{x^2+y^2+z^2}}$. Why does it converge even though the integrand is unbounded at the centre?
6. Show that the moment of inertia of a thin spherical shell of radius $R$ and mass $M$ is $\tfrac23MR^2$ (differentiate $\iiint_{\rho\le R}(x^2+y^2)\,dV$ with respect to $R$).
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\int_0^R\rho\,d\rho\cdot4\pi=2\pi R^2$. The factor $\rho^2$ in $dV$ cancels the singularity $1/\rho$.
6. $\tfrac{d}{dR}\tfrac{8\pi R^5}{15}=\tfrac{8\pi R^4}3$ is the integral over a shell of thickness $dR$; the shell's mass is $4\pi R^2\,dR$ times the density. Dividing: $I=\tfrac{8\pi R^4/3}{4\pi R^2}M=\tfrac23MR^2$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Use cylindrical coordinates to find the volume of the solid bounded below by $z=x^2+y^2$ and above by $z=2-x^2-y^2$.
8. Use cylindrical coordinates to evaluate $\iiint_E z\sqrt{x^2+y^2}\,dV$ where $E$ is the cylinder $x^2+y^2\le4$, $0\le z\le3$.
9. Use spherical coordinates to evaluate $\iiint_{\rho\le R}e^{-(x^2+y^2+z^2)^{3/2}}\,dV$.
10. Find the volume of the solid bounded below by the cone $z=\sqrt{x^2+y^2}$ and above by the sphere $x^2+y^2+z^2=2z$.
11. Use spherical coordinates to find the volume of the region inside the sphere $x^2+y^2+z^2=4$ and above the cone $z=\sqrt{3(x^2+y^2)}$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. The surfaces meet at $r=1$: $\int_0^{2\pi}\int_0^1(2-2r^2)r\,dr\,d\theta=\pi$.
8. $\int_0^{2\pi}\int_0^2\int_0^3 zr^2\,dz\,dr\,d\theta=2\pi\cdot\tfrac83\cdot\tfrac92=24\pi$.
9. $4\pi\int_0^R e^{-\rho^3}\rho^2\,d\rho=\dfrac{4\pi}{3}\big(1-e^{-R^3}\big)$.
10. In spherical coordinates, $\rho=2\cos\varphi$ and $\varphi=\pi/4$: $V=2\pi\int_0^{\pi/4}\int_0^{2\cos\varphi}\rho^2\sin\varphi\,d\rho\,d\varphi=\pi$.
11. The cone is $\varphi=\pi/6$: $V=2\pi\int_0^{\pi/6}\int_0^2\rho^2\sin\varphi\,d\rho\,d\varphi=\dfrac{8\pi(2-\sqrt3)}{3}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Cylindrical coordinates: $dV=r\,dr\,d\theta\,dz$, for cylinders, pipes and solids of revolution.
- Spherical coordinates: $dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$, for balls and cones.
- Choose coordinates that make the limits constant.
- Moments of inertia: a wheel $\tfrac12MR^2$, a solid ball $\tfrac25MR^2$.
</div>
