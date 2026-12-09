---
layout: post
title: "Motion in space"
chapter: '09'
order: 6
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "Velocity, speed, acceleration; the unit tangent and normal vectors; curvature; tangential and normal components of acceleration; projectile motion and satellite orbits."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the velocity, speed and acceleration of a motion $\mathbf r(t)$;
- define and compute the curvature $\kappa$ of a curve;
- split acceleration into its tangential component $a_T$ and normal component $a_N$;
- solve projectile and uniform circular motion problems.

</div>

## Why this lesson

Newton's law $\mathbf F=m\mathbf a$ is a vector equation. To understand why a car skids on a bend, why a satellite does not fall, or why a robot must slow down before turning, we split the acceleration into the part that changes the **speed** and the part that changes the **direction**. The second part depends on the curvature of the path.

## Velocity and acceleration

![Unit tangent T and normal N along a curved trajectory]({{ site.baseurl }}/img/chapter09/09_06_space_motion_frenet.svg)
*Acceleration splits into tangential along $\mathbf{T}$ (speed change) and normal along $\mathbf{N}$ (bending, $a_N = \kappa v^2$).*

<div class="textbook-definition" markdown="1">
**Definition.** For a position $\mathbf r(t)$: the **velocity** is $\mathbf v=\mathbf r\'(t)$, the **speed** is $\lVert\mathbf v\rVert=\tfrac{ds}{dt}$, the **acceleration** is $\mathbf a=\mathbf r\'\'(t)$. When $\mathbf v\ne\mathbf 0$: the **unit tangent vector** is $\mathbf T=\tfrac{\mathbf v}{\lVert\mathbf v\rVert}$; the **unit normal vector** is $\mathbf N=\tfrac{\mathbf T\'}{\lVert\mathbf T\'\rVert}$ (when $\mathbf T\'\ne\mathbf 0$).
</div>

Since $\lVert\mathbf T\rVert=1$, $\mathbf T\'\perp\mathbf T$ (exercise 6 of lesson 09_03): $\mathbf N$ points to the side the curve is bending toward.

## Curvature

<div class="textbook-definition" markdown="1">
**Definition.** The **curvature** is the rate at which the tangent vector turns per unit arc length: $\kappa=\left\lVert\dfrac{d\mathbf T}{ds}\right\rVert$. The radius of curvature is $\tfrac1\kappa$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** For a smooth motion $\mathbf r(t)$:

$$\mathbf a=\frac{d\lVert\mathbf v\rVert}{dt}\,\mathbf T+\kappa\lVert\mathbf v\rVert^2\,\mathbf N,\qquad\kappa=\frac{\lVert\mathbf r'\times\mathbf r''\rVert}{\lVert\mathbf r'\rVert^3}.$$

Hence $a_T=\dfrac{d\lVert\mathbf v\rVert}{dt}=\dfrac{\mathbf v\cdot\mathbf a}{\lVert\mathbf v\rVert}$ and $a_N=\kappa\lVert\mathbf v\rVert^2=\dfrac{\lVert\mathbf v\times\mathbf a\rVert}{\lVert\mathbf v\rVert}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $\mathbf v=\lVert\mathbf v\rVert\mathbf T$ and differentiate: $\mathbf a=\tfrac{d\lVert\mathbf v\rVert}{dt}\mathbf T+\lVert\mathbf v\rVert\mathbf T\'$. By the chain rule $\mathbf T\'=\tfrac{d\mathbf T}{ds}\tfrac{ds}{dt}$, and $\tfrac{d\mathbf T}{ds}=\kappa\mathbf N$ (same direction as $\mathbf T\'$, length $\kappa$). So $\mathbf T\'=\kappa\lVert\mathbf v\rVert\mathbf N$, which gives the first formula.

Take the cross product with $\mathbf v=\lVert\mathbf v\rVert\mathbf T$: $\mathbf v\times\mathbf a=\kappa\lVert\mathbf v\rVert^3\,\mathbf T\times\mathbf N$ (since $\mathbf T\times\mathbf T=\mathbf 0$). As $\mathbf T\perp\mathbf N$ are unit vectors, $\lVert\mathbf T\times\mathbf N\rVert=1$. Hence $\kappa=\tfrac{\lVert\mathbf v\times\mathbf a\rVert}{\lVert\mathbf v\rVert^3}$. The formula for $a_T$ follows from $\mathbf v\cdot\mathbf a=\lVert\mathbf v\rVert a_T$.
</div>

For a plane graph $y=f(x)$ (parametrised as $(t,f(t),0)$), the formula gives $\kappa=\dfrac{\vert f\'\'(x)\vert }{\left(1+f\'(x)^2\right)^{3/2}}$.

<div class="textbook-example" markdown="1">
**Example 1.** A circle of radius $R$, $\mathbf r=(R\cos t,R\sin t,0)$: $\lVert\mathbf r\'\rVert=R$, $\lVert\mathbf r\'\times\mathbf r\'\'\rVert=R^2$, so $\kappa=\tfrac1R$: small circles bend a lot. The helix $(\cos t,\sin t,t)$: $\mathbf r\'\times\mathbf r\'\'=(\sin t,-\cos t,1)$ of length $\sqrt2$, so $\kappa=\tfrac{\sqrt2}{2\sqrt2}=\tfrac12$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** The motion $\mathbf r=(t,t^2,0)$ at $t=1$: $\mathbf v=(1,2,0)$, $\mathbf a=(0,2,0)$, $\mathbf v\times\mathbf a=(0,0,2)$. So $\kappa=\tfrac2{5^{3/2}}\approx0.179$, $a_T=\tfrac4{\sqrt5}\approx1.789$, $a_N=\tfrac2{\sqrt5}\approx0.894$. Check: $a_T^2+a_N^2=\tfrac{16}5+\tfrac45=4=\lVert\mathbf a\rVert^2$.
</div>

## Projectiles

<div class="textbook-example" markdown="1">
**Example 3.** Ignoring air resistance, an object thrown from the origin with speed $v_0$ at angle $\alpha$ has $\mathbf a=(0,-g)$; integrating twice:

$$\mathbf r(t)=\left(v_0\cos\alpha\,t,\ v_0\sin\alpha\,t-\tfrac12gt^2\right).$$

It lands at $t=\tfrac{2v_0\sin\alpha}g$, with range $\tfrac{v_0^2\sin2\alpha}g$, largest at $\alpha=45^\circ$. With $v_0=20$ m/s and $g=9.8$ m/s², the maximum range is $40.8$ m.
</div>

{% include interactive-frame.html path="interactives/chapter09/motion-in-space-en.html" title="Velocity and acceleration" description="Acceleration split into tangential and normal parts." height="700px" %}

## Applications

**Physics: satellite orbits.** Uniform circular motion with radius $r$ and speed $v$ has $a_T=0$ and $a_N=\tfrac{v^2}r$. Gravity supplies this acceleration: $\tfrac{v^2}r=\tfrac{GM}{r^2}$, so $v=\sqrt{GM/r}$. With $GM=3.986\times10^{14}$ m³/s² and an altitude of 400 km ($r=6771$ km): $v\approx7.67$ km/s and a period of about 92 minutes, as for the International Space Station.

**Traffic: bends and transition curves.** A car at 72 km/h (20 m/s) on a bend of radius 100 m has normal acceleration $\tfrac{20^2}{100}=4$ m/s², about $0.41g$. If a straight road joined a circular arc directly, the curvature would jump from 0 to $\tfrac1{100}$ and passengers would be jolted. Road and railway engineers insert a clothoid, whose curvature grows linearly with arc length, so that $a_N$ builds up gradually.

## Exercises

**Basic.**

1. Let $\mathbf r=(t,t^2,t^3)$. Find the velocity, speed and acceleration at $t=1$.
2. Find the curvature of $y=\sin x$ at $x=\tfrac\pi2$ and at $x=0$.

<details markdown="1">
<summary>Answers</summary>

1. $\mathbf v=(1,2,3)$, speed $\sqrt{14}$, $\mathbf a=(0,2,6)$.
2. At $\tfrac\pi2$: $f\'=0$, $\vert f\'\'\vert =1$, $\kappa=1$. At 0: $f\'\'=0$, $\kappa=0$ (an inflection point).

</details>

**Intermediate.**

3. For the motion of exercise 1 at $t=1$, find $\kappa$, $a_T$, $a_N$.
4. An object is thrown with $v_0=20$ m/s. Which launch angle gives a range of 30 m?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\mathbf v\times\mathbf a=(6,-6,2)$ of length $\sqrt{76}$. $\kappa=\tfrac{\sqrt{76}}{14^{3/2}}\approx0.166$, $a_T=\tfrac{22}{\sqrt{14}}\approx5.88$, $a_N=\tfrac{\sqrt{76}}{\sqrt{14}}\approx2.33$.
4. $\sin2\alpha=\tfrac{30\cdot9.8}{400}=0.735$: $\alpha\approx23.7^\circ$ or $66.3^\circ$.
{: start="3"}

</details>

**Advanced.**

5. Show that for motion at constant speed the acceleration is perpendicular to the velocity.
6. Find the curvature of the helix $(a\cos t,a\sin t,bt)$ and explain the limiting cases $b=0$ and $a\to0$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Differentiate $\mathbf v\cdot\mathbf v=c$: $2\,\mathbf v\cdot\mathbf a=0$. This is also $a_T=0$ in theorem 1.
6. $\kappa=\tfrac a{a^2+b^2}$. For $b=0$: a circle, $\kappa=\tfrac1a$. As $a\to0$ the helix straightens into a line and $\kappa\to0$.
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 9)

Ten 3D Geometry, Curves, and Space Motion problems from Demidovich (Ch. 3, Sec. 5 & Ch. 6):

1. For $\vec{a} = (1, -2, 2)$ and $\vec{b} = (2, 1, -2)$, compute $\vec{a}\cdot\vec{b}$ and $\vec{a}\times\vec{b}$.
2. Find the plane through $M(1, 2, 3)$ with normal $\vec{n} = (2, -1, 4)$.
3. Find the distance from the origin to $2x - 2y + z - 9 = 0$.
4. Find the unit tangent $\vec{T}(t)$ of the helix $\vec{r}(t) = (a\cos t, a\sin t, bt)$.
5. Compute the arc length of one turn of $\vec{r}(t) = (3\cos t, 3\sin t, 4t)$ ($0 \le t \le 2\pi$).
6. Compute the curvature $\kappa$ of the circle $\vec{r}(t) = (R\cos t, R\sin t, 0)$.
7. Compute the curvature of $y = x^2$ at $(0, 0)$.
8. Write $x^2 + y^2 = 4$ in cylindrical coordinates and $x^2 + y^2 + z^2 = 9$ in spherical coordinates.
9. Identify the quadric surface $x^2 + 4y^2 - z^2 = 1$.
10. For $\vec{r}(t) = (\cos 2t, \sin 2t, 3t)$, compute $\vec{a}(t)$ and $\vec{v}\cdot\vec{a}$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 9)</summary>

1. $-4$ and $(2, 6, 5)$.
2. $2x - y + 4z - 12 = 0$.
3. $3$.
4. $(-a\sin t, a\cos t, b)/\sqrt{a^2 + b^2}$.
5. $10\pi$.
6. $1/R$.
7. $2$.
8. $r = 2$ and $\rho = 3$.
9. Hyperboloid of one sheet.
10. $\vec{a} = (-4\cos 2t, -4\sin 2t, 0)$, $\vec{v}\cdot\vec{a} = 0$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\mathbf v=\mathbf r\'$, $\mathbf a=\mathbf r\'\'$, $\mathbf T=\tfrac{\mathbf v}{\lVert\mathbf v\rVert}$, $\mathbf N=\tfrac{\mathbf T\'}{\lVert\mathbf T\'\rVert}$.
- Curvature $\kappa=\tfrac{\lVert\mathbf r\'\times\mathbf r\'\'\rVert}{\lVert\mathbf r\'\rVert^3}$; a circle of radius $R$ has $\kappa=\tfrac1R$.
- $\mathbf a=a_T\mathbf T+a_N\mathbf N$ with $a_T=\tfrac{\mathbf v\cdot\mathbf a}{\lVert\mathbf v\rVert}$, $a_N=\kappa\lVert\mathbf v\rVert^2$.
- Applications: projectiles, satellites $v=\sqrt{GM/r}$, the design of bends.
</div>
