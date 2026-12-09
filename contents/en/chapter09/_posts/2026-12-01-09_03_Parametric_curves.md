---
layout: post
title: "Parametric curves"
chapter: '09'
order: 3
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "Vector functions and parametric curves in the plane and in space; tangent vectors, tangent lines and slopes; arc length and the arc-length parametrisation."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- describe a curve by a vector function $\mathbf r(t)$ and sketch familiar curves;
- compute the tangent vector $\mathbf r\'(t)$, write the tangent line and the slope $\tfrac{dy}{dx}$;
- compute the arc length $\int_a^b\lVert\mathbf r\'(t)\rVert\,dt$;
- reparametrise a curve by arc length.

</div>

## Why this lesson

Many curves are not graphs of a function $y=f(x)$: circles, the path of a point on a wheel, the helix of a spring, the path of a robot arm. Describing them with a parameter $t$ (often time) is both natural and convenient: each coordinate is a function of one variable, and every tool of chapters 2–6 applies at once.

## Vector functions and curves

![Parametric cycloid and velocity vector r'(t)]({{ site.baseurl }}/img/chapter09/09_03_parametric_cycloid.svg)
*The cycloid $(t - \sin t, 1 - \cos t)$ with its tangent velocity vector $\mathbf{r}'(t)$.*

<div class="textbook-definition" markdown="1">
**Definition.** A **vector function** is $\mathbf r(t)=(x(t),y(t),z(t))$ for $t\in I$. The set of points $\mathbf r(t)$ is a **parametric curve**. Limits, continuity and derivatives are taken coordinate by coordinate:

$$\mathbf r'(t)=\lim_{h\to0}\frac{\mathbf r(t+h)-\mathbf r(t)}h=(x'(t),y'(t),z'(t)).$$

The curve is **smooth** if $\mathbf r\'$ is continuous and $\mathbf r\'(t)\ne\mathbf 0$.
</div>

Examples: the circle $(\cos t,\sin t)$; the ellipse $(a\cos t,b\sin t)$; the helix $(\cos t,\sin t,t)$; the cycloid $(t-\sin t,\,1-\cos t)$, the path of a point on the rim of a wheel of radius 1 rolling along a line.

## Tangents

The vector $\mathbf r(t+h)-\mathbf r(t)$ is a chord; dividing by $h$ and letting $h\to0$ gives $\mathbf r\'(t)$, tangent to the curve. If $t$ is time, $\mathbf r\'(t)$ is the **velocity** (lesson 09_06). The tangent line at $t_0$ is $\mathbf r(t_0)+s\,\mathbf r\'(t_0)$.

For a plane curve with $x\'(t)\ne0$, the chain rule gives

$$\frac{dy}{dx}=\frac{y'(t)}{x'(t)} .$$

<div class="textbook-example" markdown="1">
**Example 1.** The ellipse $(2\cos t,\sin t)$ at $t=\tfrac\pi4$: the point is $\left(\sqrt2,\tfrac{\sqrt2}2\right)$ and $\tfrac{dy}{dx}=\tfrac{\cos t}{-2\sin t}=-\tfrac12$.

The helix $(\cos t,\sin t,t)$ at $t=\tfrac\pi2$: the point is $\left(0,1,\tfrac\pi2\right)$ and $\mathbf r\'=(-\sin t,\cos t,1)=(-1,0,1)$. The tangent line is $\left(0,1,\tfrac\pi2\right)+s(-1,0,1)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A non-smooth point).** $\mathbf r(t)=(t^2,t^3)$ has $\mathbf r\'(0)=\mathbf 0$. The curve ($y^2=x^3$) has a cusp at the origin: a differentiable parametrisation can still trace a curve with a sharp corner where the velocity vanishes.
</div>

## Arc length

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $\mathbf r$ is smooth on $[a,b]$ and traces the curve exactly once, its length is

$$L=\int_a^b\lVert\mathbf r'(t)\rVert\,dt=\int_a^b\sqrt{x'(t)^2+y'(t)^2+z'(t)^2}\,dt .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** Partition $[a,b]$ by $t_0<t_1<\cdots<t_n$ and approximate the curve by a polygon. By the mean value theorem in each coordinate, each segment has length approximately $\lVert\mathbf r\'(t_i^*)\rVert\Delta t_i$. The total is a Riemann sum of $\lVert\mathbf r\'\rVert$ (as in lesson 06_02, which is the case $\mathbf r(t)=(t,f(t))$).
</div>

<div class="textbook-example" markdown="1">
**Example 3.** The helix $(\cos t,\sin t,t)$: $\lVert\mathbf r\'\rVert=\sqrt{\sin^2t+\cos^2t+1}=\sqrt2$. One turn ($0\le t\le2\pi$) has length $2\pi\sqrt2\approx8.886$, exactly the diagonal of a $2\pi\times2\pi$ rectangle when the cylinder is "unrolled".
</div>

<div class="textbook-example" markdown="1">
**Example 4 (The cycloid).** $\mathbf r\'=(1-\cos t,\sin t)$, $\lVert\mathbf r\'\rVert=\sqrt{2-2\cos t}=2\left\lvert\sin\tfrac t2\right\rvert$. One arch ($0\le t\le2\pi$) has length $\int_0^{2\pi}2\sin\tfrac t2\,dt=8$: four times the wheel's diameter.
</div>

**The arc-length parametrisation.** Let $s(t)=\int_a^t\lVert\mathbf r\'(u)\rVert\,du$. Since $s\'(t)=\lVert\mathbf r\'(t)\rVert>0$ we can change variable to $s$; then $\left\lVert\tfrac{d\mathbf r}{ds}\right\rVert=1$: the curve is traced at unit speed. For the helix: $s=\sqrt2\,t$, so $\mathbf r(s)=\left(\cos\tfrac s{\sqrt2},\sin\tfrac s{\sqrt2},\tfrac s{\sqrt2}\right)$. This parametrisation is used to define curvature in lesson 09_06.

{% include interactive-frame.html path="interactives/chapter09/parametric-curve-en.html" title="Parametric curves" description="Let t run: tangent vector, arc length and osculating circle." height="720px" %}

## Applications

**Robotics: a two-link arm.** An arm has two links of lengths $L_1,L_2$ and joint angles $\theta_1,\theta_2$. The hand is at

$$\mathbf p=\big(L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2),\ L_1\sin\theta_1+L_2\sin(\theta_1+\theta_2)\big).$$

As the angles change in time, the hand traces a parametric curve; the velocity $\mathbf p\'(t)$ tells how fast the joints must turn. By the law of cosines, $\lVert\mathbf p\rVert^2=L_1^2+L_2^2+2L_1L_2\cos\theta_2$, so the reachable region is the annulus $\vert L_1-L_2\vert \le\lVert\mathbf p\rVert\le L_1+L_2$.

**Graphics: Bézier curves.** Fonts and vector drawing tools use cubic Bézier curves $\mathbf B(t)=(1-t)^3\mathbf P_0+3(1-t)^2t\,\mathbf P_1+3(1-t)t^2\mathbf P_2+t^3\mathbf P_3$, $t\in[0,1]$. We have $\mathbf B\'(0)=3(\mathbf P_1-\mathbf P_0)$: the control point $\mathbf P_1$ sets the tangent direction at the start, which is the "handle" you drag in design software.

## Exercises

**Basic.**

1. Find the tangent line of $(t^2,t^3)$ at $t=1$.
2. Find the unit tangent vector of $(e^t\cos t,e^t\sin t)$ at $t=0$.

<details markdown="1">
<summary>Answers</summary>

1. The point is $(1,1)$ and $\mathbf r\'=(2,3)$: $(1,1)+s(2,3)$, slope $\tfrac32$.
2. $\mathbf r\'=e^t(\cos t-\sin t,\sin t+\cos t)=(1,1)$ at 0; the unit vector is $\tfrac1{\sqrt2}(1,1)$.

</details>

**Intermediate.**

3. Find the length of $(t,t^{3/2})$, $0\le t\le4$.
4. Find the length of $(e^t\cos t,e^t\sin t)$, $0\le t\le1$ (a logarithmic spiral).
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\int_0^4\sqrt{1+\tfrac94t}\,dt=\tfrac8{27}\left(10^{3/2}-1\right)\approx9.073$.
4. $\lVert\mathbf r\'\rVert=\sqrt2\,e^t$, so the length is $\sqrt2(e-1)\approx2.430$.
{: start="3"}

</details>

**Advanced.**

5. Find the length of the astroid $(\cos^3t,\sin^3t)$, $0\le t\le2\pi$.
6. Show that if $\lVert\mathbf r(t)\rVert$ is constant then $\mathbf r\'(t)\perp\mathbf r(t)$. Explain geometrically.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\lVert\mathbf r\'\rVert=3\vert \cos t\sin t\vert $; on $[0,\tfrac\pi2]$ the integral is $\tfrac32$; times 4 gives length 6.
6. Differentiate $\mathbf r\cdot\mathbf r=c$: $2\,\mathbf r\cdot\mathbf r\'=0$. The curve lies on a sphere, so its tangent is perpendicular to the radius.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Find the tangent line to the helix $\mathbf{r}(t) = (2\cos t,\, 2\sin t,\, 3t)$ at $t = \dfrac{\pi}{2}$.
8. Compute the arc length of $\mathbf{r}(t) = \left(t^2,\, \dfrac{4}{3}t^{3/2},\, t\right)$ for $0 \le t \le 2$.
9. Find the length of one arch of the cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$ for $0 \le t \le 2\pi$ ($a > 0$).
10. Reparametrize the helix $\mathbf{r}(t) = (a\cos t,\, a\sin t,\, bt)$ ($a, b > 0$) by arc length $s$ measured from $t = 0$.
11. Compute the curvature $\kappa(0)$ of $\mathbf{r}(t) = (e^t\cos t,\, e^t\sin t,\, e^t)$ at $t = 0$.
12. Prove that if $\lVert\mathbf{r}(t)\rVert = c$ (constant) for all $t$, then $\mathbf{r}(t)$ is always orthogonal to $\mathbf{r}'(t)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $\mathbf{r}(\pi/2) = \left(0, 2, \frac{3\pi}{2}\right)$ and $\mathbf{r}'(\pi/2) = (-2, 0, 3) \implies \mathbf{L}(u) = \left(0, 2, \frac{3\pi}{2}\right) + u(-2, 0, 3)$.
8. $\lVert\mathbf{r}'(t)\rVert = \sqrt{4t^2 + 4t + 1} = 2t + 1 \implies L = \int_0^2 (2t + 1)\,dt = 6$.
9. $\sqrt{(x')^2 + (y')^2} = a\sqrt{2 - 2\cos t} = 2a\sin\frac{t}{2}$ on $[0, 2\pi]$, so $L = \int_0^{2\pi} 2a\sin\frac{t}{2}\,dt = 8a$.
10. $s(t) = t\sqrt{a^2 + b^2} \implies \mathbf{r}(s) = \left(a\cos\frac{s}{\sqrt{a^2+b^2}},\, a\sin\frac{s}{\sqrt{a^2+b^2}},\, \frac{bs}{\sqrt{a^2+b^2}}\right)$.
11. $\mathbf{r}'(0) = (1, 1, 1)$, $\mathbf{r}''(0) = (0, 2, 1) \implies \mathbf{r}'(0)\times\mathbf{r}''(0) = (-1, -1, 2)$, so $\kappa(0) = \frac{\sqrt{6}}{3\sqrt{3}} = \frac{\sqrt{2}}{3}$.
12. Differentiating $\mathbf{r}(t)\cdot\mathbf{r}(t) = c^2$ gives $2\mathbf{r}(t)\cdot\mathbf{r}'(t) = 0 \implies \mathbf{r}(t) \perp \mathbf{r}'(t)$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A parametric curve $\mathbf r(t)=(x(t),y(t),z(t))$ is differentiated coordinate by coordinate.
- $\mathbf r\'(t)$ is the tangent vector (velocity); the tangent line is $\mathbf r(t_0)+s\mathbf r\'(t_0)$; the plane slope is $\tfrac{y\'}{x\'}$.
- Arc length is $\int_a^b\lVert\mathbf r\'(t)\rVert\,dt$; one turn of the helix is $2\pi\sqrt2$, one arch of the cycloid is 8.
- In the arc-length parameter, $\lVert d\mathbf r/ds\rVert=1$.
</div>
