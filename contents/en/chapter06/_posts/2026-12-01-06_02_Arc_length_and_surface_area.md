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

- derive the arc length formula $\int_a^b\sqrt{1+f'(x)^2}\,dx$ as the limit of polygonal paths;
- compute the length of graphs and parametric curves (connected to the integral of speed);
- set up and compute the area of a surface of revolution $2\pi\int_a^b f(x)\sqrt{1+f'(x)^2}\,dx$;
- recognise when an arc length integral has no elementary antiderivative (such as the perimeter of an ellipse) and evaluate it numerically.

</div>

## 1. Opening Problem: Measuring the Length of a Hanging Cable

An electrical engineer needs to order power cable to hang between two poles $20\text{ m}$ apart. Under its own weight, the cable sags into a curve $y = f(x)$ called a *catenary*. Similarly, a footballer kicks a ball along a parabolic trajectory $y = x - \tfrac{x^2}{20}$ with a horizontal range of $20\text{ m}$ — how much farther than $20\text{ m}$ does the ball actually travel through the air?

For a straight segment connecting $(x_1, y_1)$ and $(x_2, y_2)$, Pythagoras' theorem immediately gives $\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$. For a continuously bending curve, however, we cannot lay a straight ruler across it once. Instead, we must subdivide the curve into many tiny pieces, treat each piece as a straight segment, sum their lengths, and let the number of pieces grow without bound.

## 2. Geometric Intuition and the "Staircase Trap"

![Arc length approximation by inscribed polyline]({{ site.baseurl }}/img/chapter06/06_02_arc_length_polyline.svg)
*An inscribed polygonal path approximates the arc length of $y = \sin x$ via $\Delta s_i = \sqrt{(\Delta x_i)^2 + (\Delta y_i)^2}$.*

Partition $[a, b]$ into $n$ subintervals by $x_0 < x_1 < \dots < x_n$. On each subinterval $[x_{i-1}, x_i]$, connect $(x_{i-1}, f(x_{i-1}))$ and $(x_i, f(x_i))$ with a straight segment. That segment is the hypotenuse of a right triangle with legs $\Delta x_i$ and $\Delta y_i$:

$$\Delta s_i = \sqrt{\Delta x_i^2 + \Delta y_i^2}.$$

**Intuition warning ("The Staircase Trap"):** Why must we connect the endpoints with a slanted secant segment rather than a horizontal-and-vertical staircase path? Test this on the diagonal of the unit square from $(0,0)$ to $(1,1)$:
- The diagonal has length $\sqrt{2} \approx 1.414$.
- An $n$-step staircase moving horizontally by $1/n$ and vertically by $1/n$ always has total length $n\bigl(\tfrac{1}{n}+\tfrac{1}{n}\bigr) = 2$, **even when $n = 10^9$**!

The staircase converges to the diagonal in *position*, but its length fails to converge to $\sqrt{2}$ because its direction does not align with the tangent of the curve. To measure arc length correctly, the polygonal path's **slopes must approach the derivative $f'(x)$**.

**Surface area intuition:** Similarly, when a slanted segment of length $ds = \sqrt{1+f'(x)^2}\,dx$ is rotated about the $x$-axis, it does not sweep out a flat horizontal cylinder; it sweeps out a thin **frustum of a cone** of average radius $f(x)$ and slant height $ds$, whose lateral area is $2\pi f(x)\,ds$.

## 3. Pattern Exploration: How Do Polygonal Paths Converge?

<div class="textbook-example" markdown="1">
**Experiment 1 (Arc length of the parabola $y = x^2$ on $[0, 1]$).** Divide $[0, 1]$ into $n$ equal subintervals. Compare the inscribed polygonal path length $L_n = \sum_{i=1}^n \sqrt{\Delta x^2 + \Delta y_i^2}$ with the horizontal–vertical staircase length $B_n = \sum_{i=1}^n (\Delta x + \Delta y_i)$:

| Subintervals $n$ | Step $\Delta x$ | Polygonal length $L_n$ | Error $\lvert L - L_n\rvert$ | Staircase length $B_n$ |
|---|---|---|---|---|
| $1$ | $1.0000$ | $1.41421$ | $6.47\cdot 10^{-2}$ | $2.00000$ |
| $2$ | $0.5000$ | $1.46043$ | $1.85\cdot 10^{-2}$ | $2.00000$ |
| $4$ | $0.2500$ | $1.47415$ | $4.79\cdot 10^{-3}$ | $2.00000$ |
| $8$ | $0.1250$ | $1.47773$ | $1.21\cdot 10^{-3}$ | $2.00000$ |
| $16$ | $0.0625$ | $1.47864$ | $3.03\cdot 10^{-4}$ | $2.00000$ |

*(Exact value: $L \approx 1.478943$.)*

Answer these $3$ exploration questions:
1. Each time $n$ doubles, by roughly what factor does the error $\lvert L - L_n\rvert$ shrink?
2. Why is $L_n$ always smaller than the true length $L$?
3. Why does $B_n$ remain equal to $2$ regardless of how large $n$ becomes?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. The error shrinks by roughly a factor of $4$ each time $n$ doubles (convergence rate $O(n^{-2})$).
2. Because a straight segment is always the shortest path between two points on the curve, an inscribed polygonal path is always shorter than the true arc.
3. For an increasing function on $[0, 1]$, the sum of horizontal steps is always $1 - 0 = 1$ and the sum of vertical steps is $f(1) - f(0) = 1$, so $B_n = 1 + 1 = 2$ identically.

</details>
</div>

## 4. Rigorous Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Arc length differential).** For a smooth curve $y = f(x)$, the arc length element (differential) is defined by:

$$ds = \sqrt{dx^2 + dy^2} = \sqrt{1 + f'(x)^2}\,dx.$$

For a parametric curve $x = x(t)$, $y = y(t)$, the arc length differential is:

$$ds = \sqrt{x'(t)^2 + y'(t)^2}\,dt.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Arc length).** If $f$ has a continuous derivative on $[a, b]$, the length of its graph is:

$$L = \int_a^b \sqrt{1 + f'(x)^2}\,dx.$$

If a parametric curve $x = x(t)$, $y = y(t)$ ($t \in [\alpha, \beta]$) has continuous derivatives and no piece is traced more than once:

$$L = \int_\alpha^\beta \sqrt{x'(t)^2 + y'(t)^2}\,dt.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Surface area of revolution).** For $f \ge 0$ with a continuous derivative on $[a, b]$, the surface obtained by rotating the graph of $y = f(x)$ about the $x$-axis has area:

$$S = 2\pi \int_a^b f(x)\sqrt{1 + f'(x)^2}\,dx = 2\pi \int_a^b f(x)\,ds.$$
</div>

## 5. Proofs and Mathematical Essence: "Why Does It Work?"

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** On each subinterval $[x_{i-1}, x_i]$, by the Mean Value Theorem, there exists $\xi_i \in (x_{i-1}, x_i)$ such that $\Delta y_i = f(x_i) - f(x_{i-1}) = f'(\xi_i)\,\Delta x_i$. Therefore:

$$\Delta s_i = \sqrt{\Delta x_i^2 + \Delta y_i^2} = \sqrt{1 + \left(\frac{\Delta y_i}{\Delta x_i}\right)^2}\,\Delta x_i = \sqrt{1 + f'(\xi_i)^2}\,\Delta x_i.$$

The total length of the polygonal path is $\sum_{i=1}^n \sqrt{1 + f'(\xi_i)^2}\,\Delta x_i$ — a Riemann sum for the continuous function $\sqrt{1 + f'(x)^2}$. As $\max \Delta x_i \to 0$, this sum converges to $\int_a^b \sqrt{1 + f'(x)^2}\,dx$.
</div>

**Two subtleties to remember:**
1. **Physical meaning of the parametric formula:** The velocity vector at time $t$ is $\bigl(x'(t), y'(t)\bigr)$, so $\sqrt{x'(t)^2 + y'(t)^2}$ is the **instantaneous speed** $v(t)$. Thus $L = \int_\alpha^\beta v(t)\,dt$: *arc length is simply the distance travelled when integrating speed over time*.
2. **Why doesn't surface area use $2\pi f(x)\,dx$?** Replacing $ds$ by $dx$ approximates the curved band by a horizontal cylinder instead of a slanted conical frustum. Even as $dx \to 0$, the ratio $\dfrac{ds}{dx} = \sqrt{1 + f'(x)^2}$ does not approach $1$ (unless $f'(x)=0$). Omitting the factor $\sqrt{1+f'(x)^2}$ gives the wrong area — for the cone formed by $y = x$ on $[0, 1]$, omitting $\sqrt{2}$ underestimates the lateral surface area by nearly $30\%$!

<div class="textbook-example" markdown="1">
**Example 1.** Find the length of $y=x^{3/2}$ for $0\le x\le 4$. Since $f'(x)=\tfrac{3}{2}x^{1/2}$:

$$L=\int_0^4\sqrt{1+\tfrac{9}{4}x}\,dx=\frac{8}{27}\Big[\left(1+\tfrac{9}{4}x\right)^{3/2}\Big]_0^4=\frac{8}{27}\left(10\sqrt{10}-1\right)\approx 9.073.$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Catenary).** A freely hanging chain takes the shape $y=\cosh x=\tfrac{e^x+e^{-x}}{2}$. Using the identity $1+\sinh^2x=\cosh^2x$, its length over $[-1,1]$ is:

$$L=\int_{-1}^1\cosh x\,dx=2\sinh 1\approx 2.350.$$
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Cycloid).** A point on the rim of a wheel of radius $r$ rolling without slipping traces $x=r(t-\sin t)$, $y=r(1-\cos t)$. One arch corresponds to $t\in[0,2\pi]$:

$$x'(t)^2+y'(t)^2=r^2\bigl((1-\cos t)^2+\sin^2t\bigr)=2r^2(1-\cos t)=4r^2\sin^2\tfrac{t}{2},$$

so $L=\int_0^{2\pi}2r\sin\tfrac{t}{2}\,dt=8r$. One arch of a cycloid is exactly $8$ radii long.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Arc length is often not elementary.** For $y=x^2$ on $[0,1]$ it still works (substitute $2x=\sinh u$): $L=\tfrac{1}{4}\bigl(2\sqrt{5}+\ln(2+\sqrt{5})\bigr)\approx 1.479$. However, the perimeter of the ellipse $x=2\cos t$, $y=\sin t$ is $\int_0^{2\pi}\sqrt{4\sin^2t+\cos^2t}\,dt$, an "elliptic integral" with no elementary antiderivative; Simpson's rule gives $\approx 9.688$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (Sphere and Archimedes' spherical zone).** For the semicircle $f(x)=\sqrt{R^2-x^2}$, we have $f'(x)=-\dfrac{x}{\sqrt{R^2-x^2}}$, so:

$$f(x)\sqrt{1+f'(x)^2} = \sqrt{R^2-x^2}\cdot\frac{R}{\sqrt{R^2-x^2}} = R.$$

Hence $S=2\pi\int_{-R}^R R\,dx=4\pi R^2$. Moreover, the zone between two parallel planes a distance $h$ apart has area $2\pi Rh$, completely independent of whether it lies near the poles or the equator (Archimedes' theorem).
</div>

<div class="textbook-example" markdown="1">
**Example 5 (Gabriel's horn).** Rotate $y=\tfrac{1}{x}$, $x\ge 1$, about the $x$-axis. Its volume is $\pi\int_1^\infty\tfrac{dx}{x^2}=\pi$ (finite). Yet its surface area is:

$$S = 2\pi\int_1^\infty\frac{1}{x}\sqrt{1+\frac{1}{x^4}}\,dx \ge 2\pi\int_1^\infty\frac{dx}{x} = \infty.$$

A famous paradox: a horn that holds a finite volume of paint ($\pi$ litres), yet has infinite interior surface area so it cannot be painted with a brush!
</div>

## Short video

{% include reel.html src="arc-length-polyline.mp4" caption="Arc length by polygonal paths: a rolling wheel draws a cycloid, polygonal paths with 4, 16, 64 pieces hug the curve, and a small right triangle gives Δs = √(Δx² + Δy²); the staircase trap (length always 2, never √2), y = x² on [0, 1] with L ≈ 1.4789, Archimedes' inscribed polygons approaching 2π, the cycloid length as the area under the speed curve, and the Koch curve with infinite length (silent video, about 3 minutes 9 seconds)." %}

## 6. Applications

### Group A – Physics and Engineering

- **Projectile flight distance (solving the opening problem):** A ball travels along $y=x-\tfrac{x^2}{20}$ (m) from $x=0$ to $x=20$. Setting $u=1-\tfrac{x}{10}$:
  $$L=\int_0^{20}\sqrt{1+\left(1-\tfrac{x}{10}\right)^2}\,dx=20\int_0^1\sqrt{1+u^2}\,du=10\bigl(\sqrt{2}+\ln(1+\sqrt{2})\bigr)\approx 22.96\ \text{m},$$
  about $15\%$ longer than the $20\text{ m}$ horizontal range.
- **Power lines and suspension cables:** A cable hanging between two poles forms a catenary $y=a\cosh\tfrac{x}{a}$. Its length between $x=-d$ and $x=d$ is $2a\sinh\tfrac{d}{a}$; from the allowed sag, engineers calculate the exact cable length to order.

### Group B – Machine Learning and Optimisation

- **Optimisation path length:** During gradient-descent training, the parameter vector $\theta(t)$ moves through a high-dimensional space. The total path length $\int_0^T \lVert \theta'(t)\rVert\,dt$ (the multidimensional analogue of the parametric arc length formula) is used to compare optimisers: two algorithms may reach the same minimum, while one oscillates in a zig-zag and accumulates a much longer path.

## 7. Exercises and Extensions

**Tier 1 – Computational.**

1. Find the length of $y=2x+1$, $0\le x\le 3$, by integration and check it with Pythagoras' theorem.
2. Find the circumference of a circle of radius $r$ using $x=r\cos t$, $y=r\sin t$.
3. Find the length of $y=\tfrac{x^2}{4}-\tfrac{\ln x}{2}$, $1\le x\le e$.
4. Find the total length of the astroid $x=\cos^3t$, $y=\sin^3t$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $\int_0^3\sqrt{5}\,dx=3\sqrt{5}$; the segment from $(0,1)$ to $(3,7)$ has length $\sqrt{9+36}=3\sqrt{5}$.
2. $\int_0^{2\pi}r\,dt=2\pi r$.
3. $1+f'(x)^2=\left(\tfrac{x}{2}+\tfrac{1}{2x}\right)^2$, so $L=\int_1^e\left(\tfrac{x}{2}+\tfrac{1}{2x}\right)dx=\dfrac{e^2+1}{4}\approx 2.097$.
4. $\sqrt{x'(t)^2+y'(t)^2}=3\lvert\sin t\cos t\rvert$; four equal pieces give $4\int_0^{\pi/2}3\sin t\cos t\,dt=6$.

</details>

**Tier 2 – Conceptual.**

5. A particle moves along $x = \cos(2t)$, $y = \sin(2t)$ for $t \in [0, 2\pi]$. Applying $\int_0^{2\pi} \sqrt{x'(t)^2 + y'(t)^2}\,dt$ mechanically yields $4\pi$, twice the circumference of the unit circle! Why is the result $4\pi$, and what condition in Theorem 1 prevents this error?
{: start="5"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

5. For $t \in [0, 2\pi]$, the angle $2t$ runs from $0$ to $4\pi$, so the particle traverses the circle **twice**. Integrating speed gives the *total distance travelled* ($4\pi$), whereas to measure the *geometric arc length* ($2\pi$), Theorem 1 requires that no piece of the curve be traced more than once (take $t \in [0, \pi]$).

</details>

**Tier 3 – Analytical & Proofs.**

6. *(Advanced)* Find the surface area obtained by rotating $y=\sqrt{x}$, $0\le x\le 2$, about the $x$-axis.
7. *(Advanced)* Prove Archimedes' claim in Example 4: the spherical zone between $x=c$ and $x=c+h$ ($-R\le c<c+h\le R$) has area $2\pi Rh$.
{: start="6"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

6. $f\sqrt{1+f'^2}=\sqrt{x+\tfrac{1}{4}}$: $S=2\pi\cdot\tfrac{2}{3}\Big[(x+\tfrac{1}{4})^{3/2}\Big]_0^2=\tfrac{4\pi}{3}\left(\tfrac{27}{8}-\tfrac{1}{8}\right)=\tfrac{13\pi}{3}\approx 13.61$.
7. As in Example 4, the integrand simplifies to the constant $R$: $2\pi\int_c^{c+h}R\,dx=2\pi Rh$.
{: start="6"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

8. *(Critical thinking)* In Example 5 (Gabriel's horn), the volume is finite ($\pi$) while the surface area is infinite. A student argues: *"If you pour $\pi$ litres of paint into the horn to fill it, isn't the entire inside surface coated with paint? How can mathematics say the interior surface area is infinite?"* Resolve this paradox by considering the thickness of a coat of paint.
{: start="8"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

8. Painting with a brush requires a minimum paint-layer thickness $\delta > 0$ (at least the size of a paint molecule). If the surface area is infinite, the volume needed to coat it to thickness $\delta$ is $\delta \cdot \infty = \infty$. When you pour paint into the horn, at sufficiently large $x$ the radius $1/x$ becomes smaller than $\delta$ (smaller than an atom), so no layer of thickness $\delta$ can physically fit into the infinite tail.

</details>

**Tier 5 – Exploratory.**

9. *(Further reading: Fractal curves and infinite length)* The Koch snowflake starts with an equilateral triangle of side $1$. At each step, every side is divided into thirds and the middle third is replaced by two sides of a smaller equilateral triangle (so each side becomes $4$ segments of length $1/3$ of the previous side). Compute the perimeter $P_n$ after $n$ steps and examine its limit as $n \to \infty$ (even though the enclosed area remains finite!).
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. At each step, the perimeter is multiplied by $4/3$, so $P_n = 3\left(\tfrac{4}{3}\right)^n \to \infty$. Despite its infinite perimeter, the entire snowflake fits inside the circumcircle of the original triangle, so its area is finite (specifically $\tfrac{8}{5}$ of the original triangle's area).

</details>

**Supplementary Exercises (Demidovich Style).**

10. Find the arc length of the catenary $y=a\cosh\dfrac{x}{a}$ on $[-a,a]$ ($a>0$).
11. Find the arc length of $y=\ln(\cos x)$ for $0\le x\le \dfrac{\pi}{3}$.
12. Find the total arc length of the cardioid $r=a(1+\cos\theta)$ ($a>0$).
13. Find the surface area generated by revolving $y=x^3$ ($0\le x\le 1$) about the $x$-axis.
14. Find the surface area generated by revolving the astroid $x=a\cos^3 t$, $y=a\sin^3 t$ ($0\le t\le \pi$) about the $x$-axis.
15. *(Gabriel's horn)* Revolve $y=\dfrac{1}{x}$ ($x\ge 1$) about the $x$-axis. Show that the volume is finite while the surface area is infinite.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints (Demidovich)</summary>

10. $y'=\sinh\dfrac{x}{a}$, $\sqrt{1+(y')^2}=\cosh\dfrac{x}{a}$. $L=\int_{-a}^a\cosh\dfrac{x}{a}\,dx = 2a\sinh 1 = a\left(e-\dfrac{1}{e}\right)$.
11. $y'=-\tan x$, $\sqrt{1+(y')^2}=\sec x$. $L=\int_0^{\pi/3}\sec x\,dx = \ln(2+\sqrt{3})$.
12. $L=2\int_0^\pi\sqrt{r^2+(r')^2}\,d\theta = 2a\int_0^\pi\sqrt{2+2\cos\theta}\,d\theta = 4a\int_0^\pi\cos\dfrac{\theta}{2}\,d\theta = 8a$.
13. $S=2\pi\int_0^1 x^3\sqrt{1+9x^4}\,dx = \dfrac{\pi}{27}(10\sqrt{10}-1)$.
14. On $[0,\pi/2]$, $ds=3a\sin t\cos t\,dt$. By symmetry, $S=4\pi\int_0^{\pi/2}(a\sin^3 t)(3a\sin t\cos t)\,dt = \dfrac{12\pi a^2}{5}$.
15. $V=\pi\int_1^\infty\dfrac{dx}{x^2}=\pi < \infty$, whereas $S=2\pi\int_1^\infty\dfrac{1}{x}\sqrt{1+\dfrac{1}{x^4}}\,dx \ge 2\pi\int_1^\infty\dfrac{dx}{x}=\infty$.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Arc length:** $L=\int_a^b\sqrt{1+f'(x)^2}\,dx$; for a simple parametric curve, $L=\int_\alpha^\beta\sqrt{x'(t)^2+y'(t)^2}\,dt$ (the integral of speed over time).
- **Avoid the staircase trap:** Polygonal approximations must follow the tangent direction, not horizontal–vertical steps.
- **Surface area of revolution about the $x$-axis:** $S=2\pi\int_a^b f(x)\sqrt{1+f'(x)^2}\,dx$ (frustum bands $2\pi f\,ds$, never $dx$).
- **Computational reality:** The catenary $\cosh x$ and cycloid yield clean integrals; many curves such as the ellipse lead to non-elementary integrals requiring numerical quadrature (e.g. Simpson's rule).
</div>
