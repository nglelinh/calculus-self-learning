---
layout: post
title: "Line integrals of vector fields"
chapter: '14'
order: 3
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "The work of a force along a path, the form P dx + Q dy, a proof that reversing the direction changes the sign; path dependence; the work of gravity and the circulation of a flow."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the work $\int_CF\cdot dr$ of a force field along an oriented curve;
- write the integral as $\int_CP\,dx+Q\,dy$ and relate it to the arc-length integral;
- prove that reversing the path changes the sign;
- recognise when the integral depends on the path.

</div>

## Why this lesson

In school physics, work is force times distance. When the force varies with position and the path is curved, we add up the small pieces of work $F\cdot\Delta r$. Unlike the arc-length integral, **direction** now matters: going with the wind and against it gives work of opposite signs.

## Definition

![Work line integral along curve C]({{ site.baseurl }}/img/chapter14/14_03_line_integral_work.svg)
*Elemental work $\mathbf{F}\cdot d\mathbf{r}$ projects the force vector $\mathbf{F}$ onto the displacement $d\mathbf{r}$.*

<div class="textbook-definition" markdown="1">
**Definition.** Let $C$ be an oriented curve with parametrisation $r:[a,b]\to\mathbb R^n$ (from $r(a)$ to $r(b)$) and $F$ a continuous field. The **line integral of $F$ along $C$** is

$$\int_CF\cdot dr=\int_a^bF(r(t))\cdot r'(t)\,dt.$$

In the plane, with $F=(P,Q)$ and $r=(x(t),y(t))$, we write $\int_CP\,dx+Q\,dy=\int_a^b\big(P\,x\'(t)+Q\,y\'(t)\big)dt$.
</div>

With the unit tangent $T=r\'/\lVert r\'\rVert$, $F\cdot r\'\,dt=(F\cdot T)\lVert r\'\rVert\,dt$, so $\int_CF\cdot dr=\int_C(F\cdot T)\,ds$: the arc-length integral of the tangential component of the force.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $-C$ be $C$ traversed in the opposite direction. Then $\int_{-C}F\cdot dr=-\int_CF\cdot dr$. A reparametrisation preserving the direction does not change the value.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Parametrise $-C$ by $\tilde r(u)=r(a+b-u)$, $u\in[a,b]$, so $\tilde r\'(u)=-r\'(a+b-u)$. Substituting $t=a+b-u$:

$$\int_a^bF(\tilde r(u))\cdot\tilde r'(u)\,du=-\int_a^bF(r(a+b-u))\cdot r'(a+b-u)\,du=-\int_a^bF(r(t))\cdot r'(t)\,dt.$$

For a reparametrisation $t=\varphi(u)$ with $\varphi\'>0$, the substitution of lesson 14_02 without the absolute value gives the same value.
</div>

{% include interactive-frame.html path="interactives/chapter14/line-integral-work-en.html" title="Work along a path" description="Bend the path from A to B; compare conservative and non-conservative fields." height="720px" %}

<div class="textbook-example" markdown="1">
**Example 1 (Circulation).** $F=(-y,x)$ along the unit circle counter-clockwise, $r=(\cos t,\sin t)$: $F\cdot r\'=\sin^2t+\cos^2t=1$, so $\oint_CF\cdot dr=2\pi$. The force always points along the motion, so the work around the closed loop is positive.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Path dependence).** $F=(x^2,xy)$ from $(0,0)$ to $(1,1)$.

- The segment $r=(t,t)$: $\int_0^1(t^2+t^2)\,dt=\tfrac23$.
- The parabola $r=(t,t^2)$, $r\'=(1,2t)$: $\int_0^1(t^2+t\cdot t^2\cdot2t)\,dt=\tfrac13+\tfrac25=\tfrac{11}{15}$.

Two paths with the same endpoints give different work. Lesson 14_04 tells us when this cannot happen.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Gravity).** $F=(0,0,-mg)$. For any path $r(t)$ from height $h_1$ to $h_2$: $F\cdot r\'=-mg\,z\'(t)$, so the work is $-mg(h_2-h_1)$, depending only on the end heights. Descending along a helix or falling straight down gives the same work.
</div>

## Applications

**Non-conservative forces.** Friction always opposes the velocity with magnitude $\mu N$: $F\cdot T=-\mu N$, so the work is $-\mu N\cdot(\text{path length})$. A longer path costs more work, and the work around a closed loop is nonzero.

**Circulation of a flow.** For a velocity field $v$, $\oint_Cv\cdot dr$ is the circulation around $C$. Nonzero circulation around an aircraft wing is the source of lift (the Kutta–Joukowski theorem).

## Exercises

**Basic.**

1. $\int_Cy\,dx+x\,dy$, where $C$ is the segment from $(0,0)$ to $(1,2)$.
2. $\oint_CF\cdot dr$ for $F=(x,y)$ on the unit circle.

<details markdown="1">
<summary>Answers</summary>

1. $r=(t,2t)$: $\int_0^1(2t+2t)\,dt=2$.
2. $F\cdot r\'=-\cos t\sin t+\sin t\cos t=0$, so the integral is 0. A radial force is perpendicular to the motion.

</details>

**Intermediate.**

3. $\oint_C(y\,dx-x\,dy)$ on the unit circle counter-clockwise.
4. $\int_Cy^2\,dx+x\,dy$ along $y=x^2$ from $(0,0)$ to $(1,1)$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $-\sin^2t-\cos^2t=-1$: total $-2\pi$.
4. $r=(t,t^2)$: $\int_0^1(t^4+2t^2)\,dt=\tfrac15+\tfrac23=\tfrac{13}{15}$.
{: start="3"}

</details>

**Advanced.**

5. The spring force is $F=-k\,r$. Show that its work from $A$ to $B$ along any path is $-\tfrac k2\big(\lVert B\rVert^2-\lVert A\rVert^2\big)$.
6. Prove that $\big\lvert\int_CF\cdot dr\big\rvert\le M\cdot L$, where $M=\max_C\lVert F\rVert$ and $L$ is the length of $C$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $F\cdot r\'=-k\,r\cdot r\'=-\tfrac k2\tfrac{d}{dt}\lVert r\rVert^2$; integrate.
6. $\lvert F\cdot T\rvert\le\lVert F\rVert\le M$, so $\lvert\int(F\cdot T)\,ds\rvert\le\int M\,ds=ML$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Evaluate $\int_C(x^2-2xy)\,dx+(y^2-2xy)\,dy$ along the parabola $y=x^2$ from $(-1,1)$ to $(1,1)$.
8. Evaluate $\int_C y\,dx+z\,dy+x\,dz$ along the helix $r(t)=(\cos t,\sin t,t)$ from $t=0$ to $t=2\pi$.
9. Evaluate $\int_C(x+y)\,dx+(x-y)\,dy$ along the broken line $(0,0)\to(1,0)\to(1,1)$ and compare with the straight segment $(0,0)\to(1,1)$.
10. Compute the work done by $F=(y^2,z^2,x^2)$ along the twisted cubic $r(t)=(t,t^2,t^3)$ from $(0,0,0)$ to $(1,1,1)$.
11. Evaluate $\oint_C\dfrac{x\,dy-y\,dx}{x^2+4y^2}$ counterclockwise around the ellipse $x^2+4y^2=4$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. Parametrize $x=t,y=t^2$: $\int_{-1}^1(2t^5-4t^4+t^2)\,dt=-\dfrac{14}{15}$.
8. $\int_0^{2\pi}(-\sin^2 t+t\cos t+\cos t)\,dt=-\pi$.
9. Both paths give $1$, because $F=(x+y,\ x-y)$ satisfies $P_y=1=Q_x$ (conservative, potential $\tfrac12 x^2+xy-\tfrac12 y^2$).
10. $\int_0^1(t^4+2t^7+3t^4)\,dt=\dfrac45+\dfrac14=\dfrac{21}{20}$.
11. Set $x=2\cos t$, $y=\sin t$ ($0\le t\le2\pi$): $x\,dy-y\,dx=2\,dt$ and $x^2+4y^2=4$, giving $\int_0^{2\pi}\tfrac24\,dt=\pi$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\int_CF\cdot dr=\int_a^bF(r(t))\cdot r\'(t)\,dt=\int_CP\,dx+Q\,dy=\int_C(F\cdot T)\,ds$.
- Reversing the direction changes the sign; a direction-preserving reparametrisation does not.
- In general the integral depends on the path; gravity and spring forces are exceptions.
- The circulation $\oint v\cdot dr$ measures how a flow swirls along a loop.
</div>
