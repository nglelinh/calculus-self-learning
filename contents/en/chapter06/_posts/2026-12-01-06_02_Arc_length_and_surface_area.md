---
layout: post
title: "Arc length and surface area of revolution"
chapter: '06'
order: 2
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "The length of a curve as the limit of polygon lengths; formulas for graphs and parametric curves; the area of a surface of revolution."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- derive the arc length formula $\int_a^b\sqrt{1+f\'(x)^2}\,dx$ from polygonal paths;
- compute the length of graphs and of parametric curves;
- compute the area of a surface of revolution $2\pi\int f\sqrt{1+f\'^2}\,dx$;
- recognise that many arc length integrals are not elementary and evaluate them numerically.

</div>

## Why this lesson

How long is a power line hanging between two poles? How far does a thrown ball travel through the air? The length of a segment is easy; for a curve we approximate by a polygonal path and let the number of pieces grow.

## Arc length

Partition $[a,b]$ by $x_0<\dots<x_n$. The segment from $(x_{i-1},f(x_{i-1}))$ to $(x_i,f(x_i))$ has length

$$\sqrt{\Delta x_i^2+\Delta y_i^2}=\sqrt{1+\left(\frac{\Delta y_i}{\Delta x_i}\right)^2}\,\Delta x_i=\sqrt{1+f'(\xi_i)^2}\,\Delta x_i,$$

with $\xi_i\in(x_{i-1},x_i)$ by the mean value theorem. The total length of the segments is a Riemann sum of $\sqrt{1+f\'^2}$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Arc length).** If $f$ has a continuous derivative on $[a,b]$, the length of its graph is

$$L=\int_a^b\sqrt{1+f'(x)^2}\,dx .$$

For a parametric curve $x=x(t)$, $y=y(t)$, $t\in[\alpha,\beta]$, with continuous derivatives and no piece traced twice:

$$L=\int_\alpha^\beta\sqrt{x'(t)^2+y'(t)^2}\,dt .$$

</div>

The parametric formula has a physical meaning: $\sqrt{x\'^2+y\'^2}$ is the speed, and distance is the integral of speed.

<div class="textbook-example" markdown="1">
**Example 1.** The length of $y=x^{3/2}$, $0\le x\le4$. $f\'=\tfrac32x^{1/2}$, so

$$L=\int_0^4\sqrt{1+\tfrac94x}\,dx=\frac8{27}\Big[\left(1+\tfrac94x\right)^{3/2}\Big]_0^4=\frac8{27}\left(10\sqrt{10}-1\right)\approx9.073 .$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (Catenary).** A freely hanging chain has the shape $y=\cosh x=\tfrac{e^x+e^{-x}}2$. Since $1+\sinh^2x=\cosh^2x$, the length over $[-1,1]$ is

$$L=\int_{-1}^1\cosh x\,dx=2\sinh1\approx2.350 .$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Cycloid).** A point on the rim of a wheel of radius $r$ rolling on a road traces $x=r(t-\sin t)$, $y=r(1-\cos t)$. One arch is $t\in[0,2\pi]$:

$$x'^2+y'^2=r^2\bigl((1-\cos t)^2+\sin^2t\bigr)=2r^2(1-\cos t)=4r^2\sin^2\tfrac t2,$$

so $L=\int_0^{2\pi}2r\sin\tfrac t2\,dt=8r$. One arch is exactly 8 radii long.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Arc length is often not elementary.** For $y=x^2$ on $[0,1]$ it still works (substitute $2x=\sinh u$): $L=\tfrac14\bigl(2\sqrt5+\ln(2+\sqrt5)\bigr)\approx1.479$. But the perimeter of the ellipse $x=2\cos t$, $y=\sin t$ is $\int_0^{2\pi}\sqrt{4\sin^2t+\cos^2t}\,dt$, an "elliptic integral" with no elementary antiderivative; Simpson gives $\approx9.688$.
</div>

## Surface area of revolution

Rotating a small piece of length $ds=\sqrt{1+f\'^2}\,dx$ at height $f(x)$ about the $x$-axis gives a band of a cone with area about $2\pi f(x)\,ds$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Surface area of revolution).** For $f\ge0$ with a continuous derivative, the surface obtained by rotating the graph of $f$ over $[a,b]$ about the $x$-axis has area

$$S=2\pi\int_a^bf(x)\sqrt{1+f'(x)^2}\,dx .$$

</div>

<div class="textbook-example" markdown="1">
**Example 4 (Sphere).** $f=\sqrt{R^2-x^2}$, $f\'=-\dfrac x{\sqrt{R^2-x^2}}$, so $f\sqrt{1+f\'^2}=R$. Hence $S=2\pi\int_{-R}^RR\,dx=4\pi R^2$. Moreover, the zone between two planes a distance $h$ apart has area $2\pi Rh$, wherever it is (Archimedes).
</div>

<div class="textbook-example" markdown="1">
**Example 5 (Gabriel's horn).** Rotate $y=\tfrac1x$, $x\ge1$, about the $x$-axis. The volume is $\pi\int_1^\infty\tfrac{dx}{x^2}=\pi$, finite. The surface area is $2\pi\int_1^\infty\tfrac1x\sqrt{1+\tfrac1{x^4}}\,dx\ge2\pi\int_1^\infty\tfrac{dx}x=\infty$. A horn that holds a finite amount of paint but whose inside cannot be painted.
</div>

## Short video

{% include reel.html src="arc-length-polyline.mp4" caption="Arc length by polygonal paths: a rolling wheel draws a cycloid, polygonal paths with 4, 16, 64 pieces hug the curve, and a small right triangle gives Δs = √(Δx² + Δy²); the staircase trap (length always 2, never √2), y = x² on [0, 1] with L ≈ 1.4789, Archimedes' inscribed polygons approaching 2π, the cycloid length as the area under the speed curve, and the Koch curve with infinite length (silent video, about 3 minutes 9 seconds)." %}

## Applications

**Physics: flight distance.** A ball flies along $y=x-\tfrac{x^2}{20}$ (m) from $x=0$ to $x=20$. With $u=1-\tfrac x{10}$:

$$L=\int_0^{20}\sqrt{1+\left(1-\tfrac x{10}\right)^2}\,dx=20\int_0^1\sqrt{1+u^2}\,du=10\bigl(\sqrt2+\ln(1+\sqrt2)\bigr)\approx22.96\ \text{m},$$

about 15% longer than the 20 m range.

**Engineering: power lines and suspension cables.** A cable hanging between two poles is a catenary $y=a\cosh\tfrac xa$. Its length between $x=-d$ and $x=d$ is $2a\sinh\tfrac da$; from the allowed sag an engineer computes how much cable to buy.

**Machine learning.** The path length of the parameters during training, $\int\lVert\theta\'(t)\rVert\,dt$ (the many-dimensional version of the parametric formula), is used to compare optimisers: two algorithms reach the same point but one "takes the long way round".

## Exercises

**Basic.**

1. Find the length of $y=2x+1$, $0\le x\le3$, by integration and check it with Pythagoras.
2. Find the circumference of a circle of radius $r$ using $x=r\cos t$, $y=r\sin t$.

<details markdown="1">
<summary>Answers</summary>

1. $\int_0^3\sqrt5\,dx=3\sqrt5$; the segment from $(0,1)$ to $(3,7)$ has length $\sqrt{9+36}=3\sqrt5$.
2. $\int_0^{2\pi}r\,dt=2\pi r$.

</details>

**Intermediate.**

3. Find the length of $y=\tfrac{x^2}4-\tfrac{\ln x}2$, $1\le x\le e$.
4. Find the total length of the astroid $x=\cos^3t$, $y=\sin^3t$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $1+f\'^2=\left(\tfrac x2+\tfrac1{2x}\right)^2$, so $L=\int_1^e\left(\tfrac x2+\tfrac1{2x}\right)dx=\dfrac{e^2+1}4\approx2.097$.
4. $\sqrt{x\'^2+y\'^2}=3\lvert\sin t\cos t\rvert$; four equal pieces: $4\int_0^{\pi/2}3\sin t\cos t\,dt=6$.
{: start="3"}

</details>

**Advanced.**

5. Find the area of the surface obtained by rotating $y=\sqrt x$, $0\le x\le2$, about the $x$-axis.
6. Prove Archimedes' claim in example 4: the zone between $x=c$ and $x=c+h$ ($-R\le c<c+h\le R$) has area $2\pi Rh$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $f\sqrt{1+f\'^2}=\sqrt{x+\tfrac14}$: $S=2\pi\cdot\tfrac23\Big[(x+\tfrac14)^{3/2}\Big]_0^2=\tfrac{4\pi}3\left(\tfrac{27}8-\tfrac18\right)=\tfrac{13\pi}3\approx13.61$.
6. As in example 4 the integrand is the constant $R$: $2\pi\int_c^{c+h}R\,dx=2\pi Rh$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Find the arc length of the catenary $y=a\cosh\dfrac{x}{a}$ on $[-a,a]$ ($a>0$).
8. Find the arc length of $y=\ln(\cos x)$ for $0\le x\le \dfrac{\pi}{3}$.
9. Find the total arc length of the cardioid $r=a(1+\cos\theta)$ ($a>0$).
10. Find the surface area generated by revolving $y=x^3$ ($0\le x\le 1$) about the $x$-axis.
11. Find the surface area generated by revolving the astroid $x=a\cos^3 t$, $y=a\sin^3 t$ ($0\le t\le \pi$) about the $x$-axis.
12. (Gabriel's horn) Revolve $y=\dfrac{1}{x}$ ($x\ge 1$) about the $x$-axis. Show that the volume is finite while the surface area is infinite.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. $y'=\sinh\dfrac{x}{a}$, $\sqrt{1+(y')^2}=\cosh\dfrac{x}{a}$. $L=\int_{-a}^a\cosh\dfrac{x}{a}\,dx = 2a\sinh 1 = a\left(e-\dfrac{1}{e}\right)$.
8. $y'=-\tan x$, $\sqrt{1+(y')^2}=\sec x$. $L=\int_0^{\pi/3}\sec x\,dx = \ln(2+\sqrt{3})$.
9. $L=2\int_0^\pi\sqrt{r^2+(r')^2}\,d\theta = 2a\int_0^\pi\sqrt{2+2\cos\theta}\,d\theta = 4a\int_0^\pi\cos\dfrac{\theta}{2}\,d\theta = 8a$.
10. $S=2\pi\int_0^1 x^3\sqrt{1+9x^4}\,dx = \dfrac{\pi}{27}(10\sqrt{10}-1)$.
11. On $[0,\pi/2]$, $ds=3a\sin t\cos t\,dt$. By symmetry, $S=4\pi\int_0^{\pi/2}(a\sin^3 t)(3a\sin t\cos t)\,dt = \dfrac{12\pi a^2}{5}$.
12. $V=\pi\int_1^\infty\dfrac{dx}{x^2}=\pi < \infty$, whereas $S=2\pi\int_1^\infty\dfrac{1}{x}\sqrt{1+\dfrac{1}{x^4}}\,dx \ge 2\pi\int_1^\infty\dfrac{dx}{x}=\infty$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Length of a graph: $L=\int_a^b\sqrt{1+f\'^2}\,dx$; parametric curve: $L=\int\sqrt{x\'^2+y\'^2}\,dt$ (the integral of speed).
- Surface of revolution about the $x$-axis: $S=2\pi\int f\sqrt{1+f\'^2}\,dx$.
- The catenary $\cosh x$ and the cycloid give nice integrals; the ellipse does not, so compute numerically.
- Gabriel's horn: finite volume, infinite surface area.
</div>
