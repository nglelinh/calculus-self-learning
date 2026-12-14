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

- set up the area between two curves with respect to $x$ or $y$ using the small-element method;
- compute the volume of a general solid given its cross-sectional area function $A(x)$;
- compute volumes of revolution using the disc, washer, and shell methods, and choose the most convenient method;
- apply geometric integration to industrial tanks, the Gini inequality index, and distribution distances in machine learning.

</div>

## 1. Opening Problem: The Curved Tank and the "Slice or Roll?" Mindset

An engineer is designing a stainless-steel water tank in the shape of a paraboloid: the curve $y = x^2$ (in metres) is revolved about the vertical $y$-axis to a total height of $4\text{ m}$. To mark a water-level gauge on the outside of the tank, the engineer needs to answer two questions:

1. How many cubic metres of water does the entire tank hold?
2. When the water reaches half the height ($h = 2\text{ m}$), is the tank $50\%$ full or less?

For a cylinder or a rectangular box, we can simply multiply the base area by the height. Here, however, the tank wall is curved, so the radius changes continuously with height $y$. There is no elementary formula ready-made for this shape.

The integral calculus strategy consists of three exact steps:
1. **Subdivide** the region or solid into infinitely many ultra-thin elementary pieces (rectangular strips, flat slices, circular discs, or cylindrical shells).
2. **Approximate** the area or volume of each piece by a simple geometric shape with a familiar formula.
3. **Sum and take the limit** as the thickness tends to $0$ — the Riemann sum turns into a definite integral.

Once you master this "small-element" way of thinking, you never need to memorise formulas mechanically; you can reconstruct them for any new shape.

## 2. Geometric Intuition: From Thin Strips to Slices, Discs, and Shells

![Area between y = x and y = x^2]({{ site.baseurl }}/img/chapter06/06_01_area_volume_solids.svg)
*The region bounded by $y = x$ and $y = x^2$ on $[0, 1]$ has area $\int_0^1 (x - x^2)\,dx = \frac{1}{6}$.*

Before writing formal definitions, picture four core geometric images:

1. **Plane area (vertical or horizontal strips):** Between two curves $y = f(x)$ (top) and $y = g(x)$ (bottom), a very thin vertical strip at $x$ is nearly a rectangle of height $f(x) - g(x)$ and width $dx$. If the curves are easier to express in terms of $y$ ($x = u(y)$ on the right, $x = v(y)$ on the left), rotate your perspective by $90^\circ$ and cut into horizontal strips of length $u(y) - v(y)$ and width $dy$.
2. **Volume by slicing (Cavalieri's principle):** Slice a loaf of bread into hundreds of thin pieces perpendicular to the $x$-axis. The slice at position $x$ has cross-sectional area $A(x)$ and thickness $dx$, so its volume is approximately that of a thin prism, $A(x)\,dx$.
3. **Disc and washer methods (slices perpendicular to the axis of revolution):** Rotating a *vertical* thin strip about the $x$-axis sweeps out a solid circular **disc** of radius $f(x)$ (if the region touches the axis) or a **washer** (an annular ring of thickness $dx$) with outer radius $f(x)$ and inner radius $g(x)$.
4. **Shell method (slices parallel to the axis of revolution):** Rotating that same vertical strip about the $y$-axis does not produce a disc; instead, it sweeps out a thin **cylindrical shell** (like a layer of an onion) of radius $x$, height $f(x) - g(x)$, and thickness $dx$. Imagine cutting along the side of the shell with scissors and unrolling it flat: you get a thin rectangular slab of dimensions $2\pi x \times \bigl(f(x)-g(x)\bigr) \times dx$.

## 3. Rigorous Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Plane area and volume by slicing).**

- If $f$ and $g$ are continuous and $f(x) \ge g(x)$ on $[a, b]$, the area of the region bounded by $y=f(x)$, $y=g(x)$, $x=a$, and $x=b$ is:
  $$A = \int_a^b \bigl(f(x) - g(x)\bigr)\,dx.$$
  In general, when the curves intersect, $A = \int_a^b \lvert f(x) - g(x)\rvert\,dx$. Similarly, integrating in $y$ on $[c, d]$ with $u(y) \ge v(y)$ gives $A = \int_c^d \bigl(u(y) - v(y)\bigr)\,dy$.
- If a solid lies between $x=a$ and $x=b$ and its cross-sectional area perpendicular to the $x$-axis is a continuous function $A(x)$, then its volume is:
  $$V = \int_a^b A(x)\,dx.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Volumes of revolution: Discs, washers, and shells).** Let $0 \le g(x) \le f(x)$ be continuous on $[a, b]$.

- **Disc method** (revolving the region under $y=f(x)$ about the $x$-axis):
  $$V = \pi \int_a^b f(x)^2\,dx.$$
- **Washer method** (revolving the region between $y=g(x)$ and $y=f(x)$ about the $x$-axis):
  $$V = \pi \int_a^b \bigl(f(x)^2 - g(x)^2\bigr)\,dx.$$
- **Shell method** (revolving the region between $y=g(x)$ and $y=f(x)$, with $0 \le a < b$, about the $y$-axis):
  $$V = 2\pi \int_a^b x\bigl(f(x) - g(x)\bigr)\,dx.$$
</div>

## 4. Mathematical Essence: "Why Does It Work?"

### Why doesn't unrolling a cylindrical shell lose an error term?

A natural question arises: when we cut a thin cylindrical shell of inner radius $x$, outer radius $x + dx$, and height $h = f(x) - g(x)$ to unroll it flat, the outer circumference ($2\pi(x+dx)$) is larger than the inner circumference ($2\pi x$). Does the formula $2\pi x h\,dx$ miss any significant volume?

<div class="textbook-proof" markdown="1">
**Algebraic explanation.** The exact volume of a cylindrical shell between radii $x$ and $x + \Delta x$ (with height $h$) is the difference of two cylinders:

$$\Delta V = \pi (x + \Delta x)^2 h - \pi x^2 h = \pi\bigl(2x\,\Delta x + (\Delta x)^2\bigr)h = 2\pi x h\,\Delta x + \pi h (\Delta x)^2.$$

When we partition $[a, b]$ into $n$ equal subintervals of width $\Delta x = \dfrac{b-a}{n}$ and sum, the accumulated remainder is:

$$\sum_{i=1}^n \pi h_i (\Delta x)^2 = \Delta x \sum_{i=1}^n \pi h_i\,\Delta x \xrightarrow{n \to \infty} 0 \cdot \int_a^b \pi h(x)\,dx = 0.$$

The error term $(\Delta x)^2$ is of higher order than $\Delta x$, so it vanishes completely in the limit!
</div>

### When to choose Discs/Washers vs. Shells?

The key geometric rule to remember is the orientation of the **strip** relative to the **axis of revolution**:
- **Strip perpendicular to the axis of revolution $\implies$ Discs or Washers.**
- **Strip parallel to the axis of revolution $\implies$ Cylindrical Shells.**

If you revolve a region given by $y = f(x)$ (such as $y = x - x^3$ on $[0, 1]$) about the $y$-axis, solving for $x$ in terms of $y$ to use washers requires solving a cubic equation — nearly impossible in closed form. In contrast, a vertical strip of width $dx$ is parallel to the $y$-axis, allowing you to use **shells** directly, $2\pi \int_0^1 x(x-x^3)\,dx$, in just two lines!

<div class="textbook-example" markdown="1">
**Example 1 (Area between two curves).** Find the area enclosed by $y=x^2-2$ and $y=x$.

Intersections: $x^2-2=x \iff x=-1$ or $x=2$. On $[-1,2]$, the line lies above the parabola ($x \ge x^2-2$). Thus:

$$A=\int_{-1}^2\bigl(x-x^2+2\bigr)\,dx=\Big[\tfrac{x^2}{2}-\tfrac{x^3}{3}+2x\Big]_{-1}^2=\tfrac{10}{3}-\left(-\tfrac{7}{6}\right)=\tfrac{9}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Pyramid — general slicing).** A pyramid has a square base of side $a$ and height $h$. At depth $y$ below the apex, similar triangles show that the cross-section is a square of side $\tfrac{ay}{h}$ and area $A(y) = \tfrac{a^2y^2}{h^2}$. Hence:

$$V=\int_0^h\frac{a^2y^2}{h^2}\,dy=\frac{a^2h}{3},$$

proving the familiar "one-third of base area times height" formula without complex geometric dissection.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Sphere — disc method).** Revolve the semicircle $y=\sqrt{R^2-x^2}$ about the $x$-axis:

$$V=\pi\int_{-R}^R(R^2-x^2)\,dx=\pi\Big[R^2x-\tfrac{x^3}{3}\Big]_{-R}^R=\frac{4}{3}\pi R^3.$$
</div>

<div class="textbook-example" markdown="1">
**Example 4 (Two methods, one region).** Consider the region between $y=x$ and $y=x^2$ for $0\le x\le 1$.

- **About the $x$-axis (washers):** $V=\pi\int_0^1(x^2-x^4)\,dx=\pi\left(\tfrac{1}{3}-\tfrac{1}{5}\right)=\tfrac{2\pi}{15}$.
- **About the $y$-axis (shells):** $V=2\pi\int_0^1x(x-x^2)\,dx=2\pi\left(\tfrac{1}{3}-\tfrac{1}{4}\right)=\tfrac{\pi}{6}$.

Double-check the second result using washers in $y$: for $y\in[0,1]$, the outer radius is $\sqrt{y}$ and the inner radius is $y$, so $V=\pi\int_0^1(y-y^2)\,dy=\tfrac{\pi}{6}$. An exact match!
</div>

{% include interactive-frame.html path="interactives/chapter06/solid-of-revolution-en.html" title="Solids of revolution" description="Build the solid from disks or shells and add slices until the sum approaches the volume." height="720px" %}

## Short video

{% include reel.html src="solids-of-revolution.mp4" caption="Solid of revolution of y = √x on [0, 4]: slicing into disks or rolling into shells both give 8π; the sphere volume 32π/3 by discs, why a cone is 1/3 of a cylinder, washers between y = √x and y = x/2, Pappus's theorem (area × distance travelled by the centroid), and a torus of volume 0.6π² by Pappus (silent video, about 3 minutes 3 seconds)." %}

{% include reel.html src="calc-0601-volume-toon.mp4" caption="Volume by integration as a 3D cartoon: a cylinder estimate (twice the true volume), slicing the water into discs (4, 8, 16, 64 slices give 10π, 9π, 8.5π, 8.125π, approaching 8π), washers when the region between y = x and y = x² turns about the x-axis (2π/15), a cylindrical shell unrolled flat when it turns about the y-axis (π/6), Cavalieri's principle and the pyramid volume a²h/3 (Vietnamese narration, about 4 minutes 40 seconds)." %}

## 5. Pattern Exploration: How Fast Do Different Tanks Fill?

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider three tanks of the same total height $H$:
- **Tank 1 (Cylinder):** constant radius $R$ ($V(h) = \pi R^2 h$).
- **Tank 2 (Paraboloid):** formed by revolving $y = x^2$ about the $y$-axis, so the radius at height $y$ is $\sqrt{y}$ ($V(h) = \pi\int_0^h y\,dy = \tfrac{\pi}{2}h^2$).
- **Tank 3 (Inverted cone, apex at bottom):** the radius at height $y$ is proportional to $y$, $r(y) = ky$ ($V(h) = \pi\int_0^h k^2 y^2\,dy = \tfrac{\pi k^2}{3}h^3$).

Let us tabulate the fraction of total capacity $\dfrac{V(h)}{V(H)}$ against the water-height fraction $\dfrac{h}{H}$:

| Height ratio $h/H$ | Cylinder ($h/H$) | Paraboloid $(h/H)^2$ | Inverted cone $(h/H)^3$ |
|---|---|---|---|
| $0.25$ ($1/4$ height) | $25.0\%$ | $6.25\%$ | $1.56\%$ |
| $0.50$ ($1/2$ height) | $50.0\%$ | $25.0\%$ | $12.5\%$ |
| $0.75$ ($3/4$ height) | $75.0\%$ | $56.25\%$ | $42.19\%$ |
| $1.00$ (full tank) | $100\%$ | $100\%$ | $100\%$ |

Answer these $3$ exploration questions:
1. Why does the paraboloid hold only $25\%$ of its capacity at half height ($h/H = 0.5$), and the cone only $12.5\%$?
2. If water is pumped into the inverted cone at a constant flow rate (litres/minute), does the water level rise fastest at the beginning or when nearly full?
3. For the paraboloid tank $y = x^2$ of height $4\text{ m}$ from the opening problem, at what height $h$ (in metres) should the $50\%$ capacity mark be placed?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. Because the bottom of the paraboloid and the inverted cone tapers sharply compared to the wide top; most of the volume is concentrated in the upper half.
2. At the beginning ($h$ small), the cross-sectional area $A(h)$ is tiny, so the water level rises very rapidly; near the top, the cross-section widens, so the level rises much more slowly.
3. We need $(h/4)^2 = 0.5 \implies h = 4/\sqrt{2} = 2\sqrt{2} \approx 2.83\text{ m}$ — well above the $2\text{ m}$ midpoint!

</details>
</div>

## 6. Applications

From industrial engineering to economics and machine learning, area and volume integrals appear in two complementary roles:

### Group A – Engineering and Physical Design

**Tank volume (solving the opening problem).** The paraboloid tank is formed by revolving $y=x^2$ (metres) about the $y$-axis to height $4\text{ m}$. The horizontal cross-section at height $y$ is a disc of radius $x = \sqrt{y}$ and area $A(y) = \pi y$, so:

$$V = \pi \int_0^4 y\,dy = \Big[\tfrac{\pi y^2}{2}\Big]_0^4 = 8\pi \approx 25.13\text{ m}^3.$$

At water height $h$, the volume is $\tfrac{\pi}{2}h^2$: at half height ($h=2\text{ m}$), the tank holds $2\pi\text{ m}^3$, which is exactly $1/4$ of its total capacity.

### Group B – Economics and Machine Learning

- **Economics (The Gini coefficient):** The Lorenz curve $L(p)$ plots the share of total income earned by the bottom $p$ fraction of the population, lying below the line of perfect equality $y = p$. The area between the two curves is $A = \int_0^1 \bigl(p - L(p)\bigr)\,dp$. The Gini inequality coefficient is defined as $G = 2A = 1 - 2\int_0^1 L(p)\,dp$ (approximated numerically in lesson 04_05).
- **Machine learning (Total variation distance):** To measure how much two probability distributions $p(x)$ (training data) and $q(x)$ (real-world data) differ, one uses half the area between their density curves:
  $$\text{TV}(p, q) = \frac{1}{2}\int_{-\infty}^{\infty} \lvert p(x) - q(x)\rvert\,dx.$$
  It equals $0$ when the distributions coincide and $1$ when they have disjoint supports.

## 7. Exercises and Extensions

The exercises below are structured across **5 levels of mathematical proficiency**, followed by supplementary problem-solving practice.

**Tier 1 – Computational.**

1. Find the area enclosed by $y=x^2$ and $y=2x$.
2. Rotate the region under $y=\sqrt{x}$, $0\le x\le 4$, about the $x$-axis. Find the volume.
3. Find the area between $y=\sin x$ and $y=\cos x$ for $\tfrac{\pi}{4}\le x\le\tfrac{5\pi}{4}$.
4. Rotate the region under $y=x^2$, $0\le x\le 2$, about the $y$-axis. Find the volume using cylindrical shells.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. Intersections $x=0,2$: $\int_0^2(2x-x^2)\,dx=4-\tfrac{8}{3}=\tfrac{4}{3}$.
2. $\pi\int_0^4 x\,dx=8\pi$.
3. $\int_{\pi/4}^{5\pi/4}(\sin x-\cos x)\,dx=\Big[-\cos x-\sin x\Big]_{\pi/4}^{5\pi/4}=2\sqrt{2}$.
4. $2\pi\int_0^2 x\cdot x^2\,dx=8\pi$.

</details>

**Tier 2 – Conceptual.**

5. Without evaluating any integrals, explain why revolving the region under $y = f(x)$ on $[a, b]$ about the line $y = -1$ (instead of $y = 0$) gives volume $\pi\int_a^b \bigl(f(x)+1\bigr)^2\,dx$ rather than $\pi\int_a^b \bigl(f(x)^2 + 1\bigr)\,dx$.
6. Consider the region bounded by $y = \ln x$, $y = 0$, $y = 1$, and $x = 0$. Should you set up the area integral with respect to $x$ or $y$? Why?
{: start="5"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

5. The distance from $(x, f(x))$ to the axis of revolution $y = -1$ is the radius $R(x) = f(x) - (-1) = f(x) + 1$. Thus the disc area is $\pi R(x)^2 = \pi(f(x)+1)^2$.
6. Integrate with respect to $y$: $\int_0^1 e^y\,dy = e - 1$, which requires only one elementary integral instead of splitting the region at $x = 1$ and integrating $\ln x$ by parts.

</details>

**Tier 3 – Analytical & Proofs.**

7. *(Advanced)* **Torus:** Rotate the disc $(x-R)^2+y^2\le r^2$ ($0<r<R$) about the $y$-axis. Show that $V=2\pi^2 Rr^2$.
8. *(Advanced)* A solid has the disc $x^2+y^2\le 1$ as its base, and every cross-section perpendicular to the $x$-axis is a square. Find its volume.
{: start="7"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

7. Shells: $V=2\pi\int_{R-r}^{R+r}x\cdot 2\sqrt{r^2-(x-R)^2}\,dx$. Set $u=x-R$: the term $\int_{-r}^r u\sqrt{r^2-u^2}\,du=0$ (odd integrand), leaving $2\pi R\cdot 2\cdot\tfrac{\pi r^2}{2} = 2\pi^2 Rr^2$.
8. Side length of the square is $2\sqrt{1-x^2}$: $V=\int_{-1}^1 4(1-x^2)\,dx=\tfrac{16}{3}$.
{: start="7"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

9. *(Critical thinking)* A student computes the volume obtained by revolving the region between $y = x$ and $y = x^2$ ($0\le x\le 1$) about the $x$-axis using $V = \pi\int_0^1 (x - x^2)^2\,dx$. Where is the geometric error in this setup, and is the resulting value larger or smaller than the correct answer $\tfrac{2\pi}{15}$?
10. *(Method selection)* Revolve the region under $y = \sin x$ ($0 \le x \le \pi$) about the $y$-axis. Compare setting up the volume integral using the shell method versus the washer method.
{: start="9"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

9. The integral $\pi\int_0^1(x-x^2)^2\,dx = \tfrac{\pi}{30}$ is the volume of a solid resting flush on the $x$-axis with radius $(x - x^2)$, not a washer (outer radius $x$, inner radius $x^2$). The mistake is squaring the difference instead of taking the difference of squares: $(R-r)^2 < R^2 - r^2$ whenever $0 < r < R$, so the erroneous value is much smaller than $\tfrac{2\pi}{15}$.
10. **Shells** require a single straightforward integral: $V = 2\pi\int_0^\pi x\sin x\,dx = 2\pi^2$ (one integration by parts). **Washers** in $y$ require inverse trigonometric functions: $V = \pi\int_0^1 \bigl((\pi - \arcsin y)^2 - (\arcsin y)^2\bigr)\,dy$, which is far more cumbersome.

</details>

**Tier 5 – Exploratory.**

11. *(Cavalieri's principle & Steinmetz solid)* Two circular cylinders of radius $R$ intersect at right angles (their axes lie along the $x$- and $y$-axes). Use horizontal slicing (perpendicular to the $z$-axis) to prove that the volume of their common intersection is $V = \tfrac{16}{3}R^3$ (a clean rational multiple of $R^3$ with no $\pi$!).
{: start="11"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

11. At height $z \in [-R, R]$, the horizontal slice of each cylinder is a strip of width $2\sqrt{R^2-z^2}$; the intersection of two perpendicular strips is a square of side $2\sqrt{R^2-z^2}$ and area $A(z) = 4(R^2-z^2)$. Integrating gives $\int_{-R}^R 4(R^2-z^2)\,dz = \tfrac{16}{3}R^3$ (the generalisation of Exercise 8!).

</details>

**Supplementary Exercises (Demidovich Style).**

12. Find the area bounded by the parabola $y=x^2-2x$ and the line $y=x$.
13. Find the area enclosed by the curves $x=y^2$ and $x=2-y^2$.
14. Find the area under one arch of the cycloid $x=a(t-\sin t)$, $y=a(1-\cos t)$ ($0\le t\le 2\pi$) above the $x$-axis.
15. Revolve the region bounded by $y=e^{-x}$, $y=0$, $x=0$, and $x=1$ about the $y$-axis and about the $x$-axis. Compute both volumes.
16. Find the volume of a spherical cap of height $h$ cut from a sphere of radius $R$ ($0<h\le R$).
17. A solid has base $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}\le 1$, and every cross-section perpendicular to the $x$-axis is an equilateral triangle. Find its volume.
{: start="12"}

<details markdown="1">
<summary>Answers and Hints (Demidovich)</summary>

12. Intersections at $x=0, 3$. $S=\int_0^3 (3x-x^2)\,dx = \dfrac{9}{2}$.
13. Intersections at $y=\pm 1$. $S=\int_{-1}^1 (2-2y^2)\,dy = \dfrac{8}{3}$.
14. $S=\int_0^{2\pi} y(t)x'(t)\,dt = a^2\int_0^{2\pi}(1-\cos t)^2\,dt = 3\pi a^2$.
15. About $y$-axis (shells): $V_y=2\pi\int_0^1 x e^{-x}\,dx = 2\pi\left(1-\dfrac{2}{e}\right)$. About $x$-axis (discs): $V_x=\pi\int_0^1 e^{-2x}\,dx = \dfrac{\pi}{2}\left(1-\dfrac{1}{e^2}\right)$.
16. $V=\pi\int_{R-h}^R (R^2-x^2)\,dx = \dfrac{\pi h^2(3R-h)}{3}$.
17. At $x$, the side length is $s=2b\sqrt{1-x^2/a^2}$, so $A(x)=\dfrac{\sqrt{3}}{4}s^2 = \sqrt{3}b^2\left(1-\dfrac{x^2}{a^2}\right)$. Integrating over $[-a,a]$ yields $V=\dfrac{4\sqrt{3}}{3}ab^2$.
{: start="12"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Small-element mindset:** Every area and volume formula comes from approximating a thin slice (rectangle, cross-section $A(x)$, disc, washer, or cylindrical shell) and taking the limit of the Riemann sum.
- **Plane area:** $A = \int_a^b \lvert f(x) - g(x)\rvert\,dx$, or integrate in $y$ when left–right boundaries are simpler.
- **Volumes:** General slicing $V = \int_a^b A(x)\,dx$; slices perpendicular to the axis use **discs / washers** $\pi\int(f^2 - g^2)\,dx$; slices parallel to the axis use **shells** $2\pi\int x(f-g)\,dx$.
- **Quick sanity check:** Always check dimensions (degree $2$ for area, degree $3$ for volume) and verify with a second method whenever possible.
</div>
