---
layout: post
title: "Areas between curves and volumes"
chapter: '06'
order: 1
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "Area between two curves, volume by slicing, and the disc, washer and shell methods."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the area between two curves, integrating in $x$ or in $y$;
- compute the volume of a solid from its cross-sectional area $A(x)$;
- compute volumes of revolution with the disc, washer and shell methods, and choose the convenient one;
- compute the volume of a tank with curved walls.

</div>

## Why this lesson

Every formula in this chapter comes from one idea: cut the quantity into many small pieces, approximate each piece by something simple (a rectangle, a thin disc, a thin cylindrical shell), add up, and take the limit. The result is a Riemann sum, so the limit is an integral. Once this "small element" way of thinking is familiar, you can set up the formulas yourself instead of memorising them.

## Area between two curves

If $f\ge g$ on $[a,b]$, the thin strip at $x$ has height $f(x)-g(x)$ and width $dx$. Adding up:

$$A=\int_a^b\bigl(f(x)-g(x)\bigr)\,dx .$$

If the curves cross, find the intersection points and split the interval, or use $\int_a^b\lvert f-g\rvert\,dx$.

<div class="textbook-example" markdown="1">
**Example 1.** Find the area enclosed by $y=x^2-2$ and $y=x$.

Intersections: $x^2-2=x$, so $x=-1$ or $x=2$. On $[-1,2]$, $x\ge x^2-2$. So

$$A=\int_{-1}^2\bigl(x-x^2+2\bigr)\,dx=\Big[\tfrac{x^2}2-\tfrac{x^3}3+2x\Big]_{-1}^2=\tfrac{10}3-\left(-\tfrac76\right)=\tfrac92 .$$

</div>

Sometimes integrating in $y$ is simpler: $A=\int_c^d\bigl(\text{right}-\text{left}\bigr)\,dy$.

## Volume by slicing

If the cross-section perpendicular to the $x$-axis at $x$ has area $A(x)$, a slice of thickness $dx$ has volume about $A(x)\,dx$:

$$V=\int_a^bA(x)\,dx .$$

<div class="textbook-example" markdown="1">
**Example 2 (Pyramid).** A pyramid with a square base of side $a$ and height $h$. At depth $y$ below the apex the cross-section is a square of side $\tfrac{ay}h$. So

$$V=\int_0^h\frac{a^2y^2}{h^2}\,dy=\frac{a^2h}3,$$

the familiar "one third of base area times height".
</div>

## Solids of revolution

<div class="textbook-theorem" markdown="1">
**Formulas (Discs, washers, shells).** Let $0\le g\le f$ on $[a,b]$.

- Rotate the region under $y=f(x)$ about the $x$-axis (**discs**): $V=\pi\displaystyle\int_a^bf(x)^2\,dx$.
- Rotate the region between $g$ and $f$ about the $x$-axis (**washers**): $V=\pi\displaystyle\int_a^b\bigl(f(x)^2-g(x)^2\bigr)\,dx$.
- Rotate the region between $g$ and $f$, with $0\le a<b$, about the $y$-axis (**shells**): $V=2\pi\displaystyle\int_a^bx\bigl(f(x)-g(x)\bigr)\,dx$.
</div>

Reason: rotating the thin strip at $x$ about the $x$-axis gives a disc of radius $f(x)$ and thickness $dx$, volume $\pi f(x)^2dx$. Rotating the same strip about the $y$-axis gives a cylindrical shell of radius $x$, height $f(x)-g(x)$ and thickness $dx$; unrolled, it is nearly a slab of size $2\pi x\times(f-g)\times dx$.

<div class="textbook-example" markdown="1">
**Example 3 (Sphere).** Rotate the half disc $y=\sqrt{R^2-x^2}$ about the $x$-axis:

$$V=\pi\int_{-R}^R(R^2-x^2)\,dx=\pi\Big[R^2x-\tfrac{x^3}3\Big]_{-R}^R=\frac43\pi R^3 .$$

</div>

<div class="textbook-example" markdown="1">
**Example 4 (Two methods, one region).** The region between $y=x$ and $y=x^2$, $0\le x\le1$.

- About the $x$-axis (washers): $V=\pi\int_0^1(x^2-x^4)\,dx=\pi\left(\tfrac13-\tfrac15\right)=\tfrac{2\pi}{15}$.
- About the $y$-axis (shells): $V=2\pi\int_0^1x(x-x^2)\,dx=2\pi\left(\tfrac13-\tfrac14\right)=\tfrac\pi6$.

Check the second with washers in $y$: for $y\in[0,1]$ the outer radius is $\sqrt y$ and the inner radius $y$, so $V=\pi\int_0^1(y-y^2)\,dy=\tfrac\pi6$. It matches.
</div>

{% include interactive-frame.html path="interactives/chapter06/solid-of-revolution-en.html" title="Solids of revolution" description="Build the solid from disks or shells and add slices until the sum approaches the volume." height="720px" %}

## Short video

{% include reel.html src="solids-of-revolution.mp4" caption="Solid of revolution of y = √x on [0, 4]: slicing into disks or rolling into shells both give 8π; the sphere volume 32π/3 by discs, why a cone is 1/3 of a cylinder, washers between y = √x and y = x/2, Pappus's theorem (area × distance travelled by the centroid), and a torus of volume 0.6π² by Pappus (silent video, about 3 minutes 3 seconds)." %}

## Applications

**Engineering: tank volume.** A paraboloid tank is made by rotating $y=x^2$ (metres) about the $y$-axis, 4 m high. The horizontal cross-section at height $y$ is a disc of radius $\sqrt y$, so $V=\pi\int_0^4y\,dy=8\pi\approx25.1$ m³. With water at height $h$ the volume is $\tfrac\pi2h^2$: a tank filled to half its height holds only a quarter of its volume.

**Economics: the Gini coefficient.** The area between the equality line $y=p$ and the Lorenz curve $L(p)$ is $\int_0^1\bigl(p-L(p)\bigr)\,dp$; the Gini coefficient is twice this area (lesson 04_05).

**Machine learning.** The area between two densities, $\tfrac12\int\lvert p-q\rvert$, is the total variation distance, used to measure how different two distributions are, for example training data and real data.

## Exercises

**Basic.**

1. Find the area enclosed by $y=x^2$ and $y=2x$.
2. Rotate the region under $y=\sqrt x$, $0\le x\le4$, about the $x$-axis. Find the volume.

<details markdown="1">
<summary>Answers</summary>

1. Intersections $x=0,2$: $\int_0^2(2x-x^2)\,dx=4-\tfrac83=\tfrac43$.
2. $\pi\int_0^4x\,dx=8\pi$.

</details>

**Intermediate.**

3. Find the area between $y=\sin x$ and $y=\cos x$ for $\tfrac\pi4\le x\le\tfrac{5\pi}4$.
4. Rotate the region under $y=x^2$, $0\le x\le2$, about the $y$-axis. Find the volume with shells.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\int_{\pi/4}^{5\pi/4}(\sin x-\cos x)\,dx=\Big[-\cos x-\sin x\Big]_{\pi/4}^{5\pi/4}=2\sqrt2$.
4. $2\pi\int_0^2x\cdot x^2\,dx=8\pi$.
{: start="3"}

</details>

**Advanced.**

5. Torus: rotate the disc $(x-R)^2+y^2\le r^2$ ($0<r<R$) about the $y$-axis. Show $V=2\pi^2Rr^2$.
6. A solid has the disc $x^2+y^2\le1$ as base, and every cross-section perpendicular to the $x$-axis is a square. Find its volume.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Shells: $V=2\pi\int_{R-r}^{R+r}x\cdot2\sqrt{r^2-(x-R)^2}\,dx$. Put $u=x-R$: the part $\int u\sqrt{r^2-u^2}\,du=0$ (odd), and the rest is $2\pi R\cdot2\cdot\tfrac{\pi r^2}2$.
6. The square has side $2\sqrt{1-x^2}$: $V=\int_{-1}^14(1-x^2)\,dx=\tfrac{16}3$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Find the area bounded by the parabola $y=x^2-2x$ and the line $y=x$.
8. Find the area enclosed by the curves $x=y^2$ and $x=2-y^2$.
9. Find the area under one arch of the cycloid $x=a(t-\sin t)$, $y=a(1-\cos t)$ ($0\le t\le 2\pi$) above the $x$-axis.
10. Revolve the region bounded by $y=e^{-x}$, $y=0$, $x=0$, and $x=1$ about the $y$-axis and about the $x$-axis. Compute both volumes.
11. Find the volume of a spherical cap of height $h$ cut from a sphere of radius $R$ ($0<h\le R$).
12. A solid has base $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}\le 1$, and every cross-section perpendicular to the $x$-axis is an equilateral triangle. Find its volume.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. Intersections at $x=0, 3$. $S=\int_0^3 (3x-x^2)\,dx = \dfrac{9}{2}$.
8. Intersections at $y=\pm 1$. $S=\int_{-1}^1 (2-2y^2)\,dy = \dfrac{8}{3}$.
9. $S=\int_0^{2\pi} y(t)x'(t)\,dt = a^2\int_0^{2\pi}(1-\cos t)^2\,dt = 3\pi a^2$.
10. About $y$-axis (shells): $V_y=2\pi\int_0^1 x e^{-x}\,dx = 2\pi\left(1-\dfrac{2}{e}\right)$. About $x$-axis (disks): $V_x=\pi\int_0^1 e^{-2x}\,dx = \dfrac{\pi}{2}\left(1-\dfrac{1}{e^2}\right)$.
11. $V=\pi\int_{R-h}^R (R^2-x^2)\,dx = \dfrac{\pi h^2(3R-h)}{3}$.
12. At $x$, the side length is $s=2b\sqrt{1-x^2/a^2}$, so $A(x)=\dfrac{\sqrt{3}}{4}s^2 = \sqrt{3}b^2\left(1-\dfrac{x^2}{a^2}\right)$. Integrating over $[-a,a]$ yields $V=\dfrac{4\sqrt{3}}{3}ab^2$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Area between curves: $\int(\text{top}-\text{bottom})\,dx$ or $\int(\text{right}-\text{left})\,dy$; find the intersections first.
- Volume by slicing: $V=\int A(x)\,dx$.
- About the $x$-axis: discs $\pi\int f^2$, washers $\pi\int(f^2-g^2)$. About the $y$-axis: shells $2\pi\int x(f-g)$.
- How to set up: choose a small element, write its volume (area), then integrate.
</div>
