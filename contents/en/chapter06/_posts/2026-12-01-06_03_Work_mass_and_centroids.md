---
layout: post
title: "Work, mass and centroids"
chapter: '06'
order: 3
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "Turning sums of many small pieces into integrals: work of a variable force, pumping work, mass of a non-uniform rod, centroids and Pappus's theorem."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- set up integrals for the work of a variable force, lifting a heavy cable, and pumping liquid out of a tank;
- compute the mass and centre of mass of a rod with varying linear density;
- determine the centroid of a plane region and apply Pappus's theorem to compute volumes of revolution quickly;
- connect the centre of mass to expectation in probability and cluster centres in machine learning.

</div>

## 1. Opening Problem: When Both Force and Distance Vary

In introductory physics, mechanical work is simply $W = F \cdot d$ (force times distance). In real problems, however, nature rarely gives us a constant force:
- When stretching a spring, the restoring force $F(x) = kx$ increases linearly with displacement $x$.
- When hauling a heavy $20\text{ m}$ cable onto a roof, the remaining hanging portion gets lighter as it is pulled up.
- When pumping all the water out of a $3\text{ m}$ cylindrical tank, the top layer needs to be lifted nearly $0\text{ m}$, whereas the bottom layer must be lifted the full $3\text{ m}$.

We cannot multiply a single force $F$ by a single distance $d$. The general strategy remains the small-element method: **subdivide the process or object into pieces small enough that force and lifting height are nearly constant on each piece**, compute the work (or mass, or moment) for that piece, and integrate.

## 2. Physical and Geometric Intuition

![Variable-density rod and center of mass]({{ site.baseurl }}/img/chapter06/06_03_work_mass_centroid.svg)
*With density $\rho(x)$ increasing to the right, the balance point $\bar{x}$ shifts toward the heavier end.*

1. **Work of a variable force:** Partition the displacement $[a, b]$ into tiny steps $dx$. On each step $dx$, the force is nearly constant at $F(x)$, doing elementary work $dW = F(x)\,dx$.
2. **Pumping water / hauling a cable:** Partition the water column or cable into thin horizontal layers (or short segments). Each layer at position $y$ has weight $dF$ and must be lifted through its own distance $h(y)$, contributing work $dW = h(y)\,dF$.
3. **The centre of mass is the balance point:** Imagine balancing a long rod on a knife-edge at $\bar x$. A tiny piece $dx$ at position $x$ has mass $dm = \rho(x)\,dx$ and creates a turning moment $(x - \bar x)\,dm$. The rod balances when the moments on both sides cancel out.
4. **Pappus's theorem:** When a plane region rotates about an axis, points farther from the axis travel farther than points closer to it. Taken together, the volume swept out equals the region's area multiplied by the distance travelled by its *centroid*.

## 3. Rigorous Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Work of a variable force).** A continuous force $F(x)$ acting along the $x$-axis from $x = a$ to $x = b$ does work:

$$W = \int_a^b F(x)\,dx.$$
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Mass and centre of mass of a rod, and centroid of a plane region).**

- A rod on $[a, b]$ with linear density (kg/m) $\rho(x)$ has total mass $m$ and centre of mass $\bar x$:
  $$m = \int_a^b \rho(x)\,dx, \qquad \bar x = \frac{1}{m}\int_a^b x\,\rho(x)\,dx.$$
- A uniform plate occupying the region under $y = f(x) \ge 0$ on $[a, b]$ with area $A = \int_a^b f(x)\,dx$ has centroid $(\bar x, \bar y)$ given by:
  $$\bar x = \frac{1}{A}\int_a^b x\,f(x)\,dx, \qquad \bar y = \frac{1}{A}\int_a^b \frac{f(x)^2}{2}\,dx.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Pappus).** Rotating a plane region of area $A$ about an axis in its plane that does not cut through the interior of the region produces a solid of volume equal to $A$ times the distance travelled by the centroid:

$$V = 2\pi \bar r\,A,$$

where $\bar r$ is the distance from the centroid to the axis of revolution.
</div>

## 4. Proofs and Mathematical Essence: "Why Does It Work?"

### Why is $\bar x$ the balance point, and why does $\bar y$ have $\tfrac{1}{2}f(x)^2$?

<div class="textbook-proof" markdown="1">
**Moment-balance explanation.** The balance condition for a rod at $\bar x$ is that the total moment about $\bar x$ is $0$:

$$\int_a^b (x - \bar x)\rho(x)\,dx = 0 \iff \int_a^b x\rho(x)\,dx = \bar x \int_a^b \rho(x)\,dx \iff \bar x = \frac{1}{m}\int_a^b x\rho(x)\,dx.$$

For a uniform plate under $y = f(x)$, the vertical strip at $x$ is nearly a uniform rectangle of height $f(x)$ and area $dA = f(x)\,dx$, so the strip's own centroid lies halfway up its height at $y_{\text{strip}} = \tfrac{f(x)}{2}$. Hence its moment about the $x$-axis is $y_{\text{strip}}\,dA = \tfrac{f(x)^2}{2}\,dx$.
</div>

### Proof of Pappus's Theorem

<div class="textbook-proof" markdown="1">
**Proof (revolving the region under $y = f(x)$ about the $x$-axis).** By the disc method (lesson 06_01), the volume is:

$$V = \pi \int_a^b f(x)^2\,dx = 2\pi \int_a^b \frac{f(x)^2}{2}\,dx = 2\pi \bar y\,A.$$
</div>

**Subtlety to remember:** The centroid is a *geometric average*, so it need not lie inside the object! For example, the centroid of a circular ring or a C-shaped plate lies in the empty space at the centre. Even so, Pappus's theorem still holds provided the axis of revolution does not cut through the region.

<div class="textbook-example" markdown="1">
**Example 1 (Spring).** A force of $10\text{ N}$ stretches a spring $5\text{ cm}$. By Hooke's law $F=kx$, we get $k=\tfrac{10}{0.05}=200\text{ N/m}$. The work required to stretch it from $5\text{ cm}$ to $15\text{ cm}$ is:

$$W=\int_{0.05}^{0.15}200x\,dx=100\,(0.15^2-0.05^2)=2\ \text{J}.$$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Hauling a cable).** A $20\text{ m}$ cable weighing $2\text{ kg/m}$ hangs straight down from a roof. Pull the entire cable onto the roof. A small piece of length $dy$ at $y$ metres below the roof weighs $2\cdot 9.8\,dy$ and must be lifted $y$ metres:

$$W=\int_0^{20}19.6\,y\,dy=19.6\cdot 200=3920\ \text{J}.$$
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Pumping water).** A cylindrical tank of radius $1\text{ m}$ and height $3\text{ m}$ is full of water ($\rho=1000\text{ kg/m}^3$). Pump all the water out over the top rim. A layer of thickness $dy$ at height $y$ has mass $\rho\pi\cdot 1^2\,dy$ and must be lifted $3-y$ metres:

$$W=\int_0^3\rho g\pi(3-y)\,dy=1000\cdot 9.8\cdot\pi\cdot 4.5\approx 1.39\cdot 10^5\ \text{J}.$$
</div>

<div class="textbook-example" markdown="1">
**Example 4 (Centre of mass of a non-uniform rod).** A rod on $[0,2]$ has density $\rho(x)=1+x^2$. Then $m=\int_0^2(1+x^2)\,dx=\tfrac{14}{3}$ and $\int_0^2x(1+x^2)\,dx=2+4=6$, so $\bar x=\tfrac{6}{14/3}=\tfrac{9}{7}\approx 1.29$, shifted towards the heavier end ($x=2$).
</div>

<div class="textbook-example" markdown="1">
**Example 5 (Centroid and Pappus check).** Consider the region under $y=x^2$, $0\le x\le 1$:

$$A=\int_0^1 x^2\,dx=\tfrac{1}{3}, \qquad \bar x=3\int_0^1 x^3\,dx=\tfrac{3}{4}, \qquad \bar y=3\int_0^1\tfrac{x^4}{2}\,dx=\tfrac{3}{10}.$$

Check Pappus about the $x$-axis: $V = 2\pi\cdot\tfrac{3}{10}\cdot\tfrac{1}{3}=\tfrac{\pi}{5}$, matching the disc method $\pi\int_0^1 x^4\,dx = \tfrac{\pi}{5}$. Similarly, for the torus (lesson 06_01, exercise 7): $V = 2\pi R\cdot \pi r^2 = 2\pi^2 Rr^2$, with no integration required!
</div>

{% include interactive-frame.html path="interactives/chapter06/centroid-en.html" title="Centroids and the theorem of Pappus" description="Drag the fulcrum to find the balance point; drag the axis to check Pappus." height="760px" %}

## 5. Pattern Exploration: Pumping Work and the Centroid of the Water

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider two full water tanks with the same top radius $R = 1\text{ m}$ and height $H = 3\text{ m}$:
- **Cylinder:** volume $V_1 = \pi R^2 H = 3\pi\text{ m}^3$, centroid of the water at depth $\bar s_1 = \tfrac{H}{2} = 1.5\text{ m}$ below the rim.
- **Inverted cone (apex at bottom):** volume $V_2 = \tfrac{1}{3}\pi R^2 H = \pi\text{ m}^3$, centroid of the water at depth $\bar s_2 = \tfrac{H}{4} = 0.75\text{ m}$ below the rim.

Compare the product $\rho g V \bar s$ (the work to lift *the entire water mass concentrated at its centroid* to the rim) with the pumping work computed directly by $W = \int_0^H \rho g s\,A(s)\,ds$ (where $s$ is depth below the rim):

| Tank shape | Volume $V$ ($\text{m}^3$) | Centroid depth $\bar s$ (m) | Integral work $\int_0^H \rho g s\,A(s)\,ds$ | Product $\rho g V \bar s$ |
|---|---|---|---|---|
| Cylinder | $3\pi$ | $1.50$ | $4.5\pi\rho g$ | $4.5\pi\rho g$ |
| Inverted cone | $\pi$ | $0.75$ | $0.75\pi\rho g$ | $0.75\pi\rho g$ |

Answer these $3$ exploration questions:
1. Why do the last two columns always give identical results?
2. If you already know the volume $V$ and centroid depth $\bar s$ of a hemispherical tank, can you compute the pumping work immediately without setting up an integral?
3. For the $20\text{ m}$ cable-hauling problem (Example 2), what does the "lift the centroid" rule give?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. By definition of the centroid in depth $s$, $\bar s = \tfrac{1}{V}\int_0^H s\,A(s)\,ds \implies \int_0^H s\,A(s)\,ds = V\bar s$. Multiplying both sides by $\rho g$ gives $W = \rho g V \bar s$.
2. Yes! A hemisphere of radius $R$ has $V = \tfrac{2}{3}\pi R^3$ and $\bar s = \tfrac{3R}{8}$ (see Exercise 6 of this lesson or Exercise 9 of the Demidovich set in 06_05), so $W = \rho g \cdot \tfrac{2}{3}\pi R^3 \cdot \tfrac{3R}{8} = \tfrac{\rho g\pi R^4}{4}$ — matching Exercise 4 below!
3. The total cable mass is $20\cdot 2 = 40\text{ kg}$, and its centroid lies at its midpoint ($\bar y = 10\text{ m}$ below the roof), so $W = m g \bar y = 40 \cdot 9.8 \cdot 10 = 3920\text{ J}$.

</details>
</div>

## 6. Applications

### Group A – Civil and Mechanical Engineering

- **Hydrostatic force on a dam:** Water pressure at depth $y$ is $p = \rho g y$. A rectangular gate $10\text{ m}$ wide submerged to a depth of $5\text{ m}$ experiences total force:
  $$F = \int_0^5 \rho g y \cdot 10\,dy = 1000\cdot 9.8\cdot 10\cdot 12.5 \approx 1.23\cdot 10^6\text{ N}.$$
  Because pressure grows linearly with depth, the total force grows with the **square** of the depth — which is why hydroelectric dams are built much thicker at the base than at the crest.

### Group B – Probability and Machine Learning

- **Probability (Expectation and Variance):** When $\rho(x)$ is a probability density (total mass $m = \int_{-\infty}^\infty \rho(x)\,dx = 1$), the centre of mass $\bar x = \int_{-\infty}^\infty x\,\rho(x)\,dx$ is the **expectation $E[X]$**, and the moment of inertia about the centre of mass $\int_{-\infty}^\infty (x - \bar x)^2\rho(x)\,dx$ is the **variance $\text{Var}(X)$**.
- **Machine learning (Cluster centres in $k$-means):** In clustering, each cluster *centroid* is the arithmetic mean of the coordinates of the points in that cluster — the discrete counterpart of $\bar x = \tfrac{1}{m}\int x\rho(x)\,dx$.

## 7. Exercises and Extensions

**Tier 1 – Computational.**

1. A force of $6\text{ N}$ stretches a spring $3\text{ cm}$. Find the work to stretch it from its natural length to $10\text{ cm}$.
2. A rod on $[0,3]$ has density $\rho(x)=3-x$. Find its mass and centre of mass.
3. Find the centroid of the triangle under $y=x$, $0\le x\le 1$.
4. A hemispherical bowl of radius $R$ is full of water. Find the work required to pump all the water out over the rim.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $k=200\text{ N/m}$, $W=\int_0^{0.1}200x\,dx=1\text{ J}$.
2. $m=\tfrac{9}{2}$, $\int_0^3x(3-x)\,dx=\tfrac{9}{2}$, so $\bar x=1$.
3. $A=\tfrac{1}{2}$, $\bar x=2\int_0^1x^2\,dx=\tfrac{2}{3}$, $\bar y=2\int_0^1\tfrac{x^2}{2}\,dx=\tfrac{1}{3}$.
4. At depth $s$ below the rim, the layer has radius $\sqrt{R^2-s^2}$ and is lifted $s$ metres: $W=\rho g\pi\int_0^R(R^2-s^2)s\,ds=\dfrac{\rho g\pi R^4}{4}$.

</details>

**Tier 2 – Conceptual.**

5. A vertical cylindrical tank of height $H$ is full of water. What percentage of the total work required to pump **all** the water over the rim is needed to pump out just the **top half** of the tank? (Hint: use centroid reasoning instead of evaluating full integrals if possible.)
{: start="5"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

5. The top half contains $\tfrac{1}{2}$ of the water, with its centroid at depth $\tfrac{H}{4}$; the full tank contains $1$ unit of water, with its centroid at depth $\tfrac{H}{2}$. Thus the work ratio is $\dfrac{\frac{1}{2}\cdot\frac{H}{4}}{1\cdot\frac{H}{2}} = \dfrac{1}{4} = 25\%$. Pumping the bottom half takes $3$ times as much work as the top half!

</details>

**Tier 3 – Analytical & Proofs.**

6. *(Advanced)* Show that the centroid of a half disc of radius $R$ (the region $y\ge 0$) has $\bar y=\dfrac{4R}{3\pi}$, then use Pappus's theorem to recover the volume of a sphere.
7. *(Advanced)* Use Pappus's theorem to find the volume of the solid obtained by rotating a square of side $2$ centred at $(5,0)$, with sides parallel to the axes, about the $y$-axis.
{: start="6"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

6. $A=\tfrac{\pi R^2}{2}$, $\int_{-R}^R\tfrac{R^2-x^2}{2}\,dx=\tfrac{2R^3}{3}$, so $\bar y=\tfrac{4R}{3\pi}$. About the $x$-axis: $V=2\pi\cdot\tfrac{4R}{3\pi}\cdot\tfrac{\pi R^2}{2}=\tfrac{4}{3}\pi R^3$.
7. $A=4$, $\bar r=5$: $V=2\pi\cdot 5\cdot 4=40\pi$.
{: start="6"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

8. *(Critical thinking)* A student applies Pappus's theorem to find the volume of a sphere by revolving the **entire disc** $x^2 + y^2 \le R^2$ about the $x$-axis: the centroid $(0,0)$ lies directly on the axis ($\bar r = 0$), so the student concludes $V = 2\pi \cdot 0 \cdot \pi R^2 = 0$! Which hypothesis of Pappus's theorem was violated?
{: start="8"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

8. Pappus's theorem requires that the axis of revolution **not cut through the interior of the region**. The $x$-axis slices straight through the middle of the disc, causing the upper and lower halves to sweep over the same space with opposite orientations, cancelling algebraically to $0$. To compute the sphere's volume by Pappus, revolve only the *half disc* $y \ge 0$ about the $x$-axis.

</details>

**Tier 5 – Exploratory.**

9. *(Further reading: Pappus's second theorem for surface area)* Pappus also proved a theorem for surface area: when a **plane curve** of length $L$ is rotated about an axis in its plane that does not cut it, the resulting surface area is $S = 2\pi\bar r L$. Use this theorem to deduce the centroid of the uniform semicircular wire $x^2+y^2=R^2$ ($y \ge 0$) immediately from the sphere's surface area $4\pi R^2$.
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Rotating the semicircle of length $L = \pi R$ about the $x$-axis generates a sphere of area $S = 4\pi R^2$. From $S = 2\pi\bar y L \implies 4\pi R^2 = 2\pi\bar y(\pi R) \implies \bar y = \dfrac{2R}{\pi}$ (matching Exercise 14 below!).

</details>

**Supplementary Exercises (Demidovich Style).**

10. A $10\text{ m}$ chain with linear density $4\text{ kg/m}$ hangs vertically from a roof edge. Find the work required to pull the entire chain onto the roof ($g=9.8\text{ m/s}^2$).
11. An inverted conical tank of top radius $R=3\text{ m}$ and height $H=6\text{ m}$ is full of water ($\rho=1000\text{ kg/m}^3$). Find the work required to pump all the water to the rim.
12. Find the mass and centre of mass of a rod on $[0,\pi]$ with linear density $\rho(x)=1+\sin x$.
13. Find the centroid of the uniform planar region bounded by $y=x^2$ and $y=\sqrt{x}$ ($0\le x\le 1$).
14. Find the centroid of the uniform semicircular wire $x^2+y^2=R^2$, $y\ge 0$.
15. Use the Pappus–Guldinus surface area theorem to find the surface area of the torus formed by revolving $(x-R)^2+y^2=r^2$ ($0<r<R$) about the $y$-axis.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints (Demidovich)</summary>

10. $W=\int_0^{10} 4g\,x\,dx = 200g = 1960\text{ J}$.
11. At height $y\in[0,6]$ above the vertex, the radius is $r=\dfrac{y}{2}$ and the lift distance is $6-y$: $W=\rho g\pi\int_0^6\dfrac{y^2}{4}(6-y)\,dy = 27\pi\rho g \approx 8.31\times 10^5\text{ J}$.
12. $M=\int_0^\pi(1+\sin x)\,dx = \pi+2$; $\int_0^\pi x(1+\sin x)\,dx = \dfrac{\pi^2}{2}+\pi$. Thus $\bar{x}=\dfrac{\pi^2+2\pi}{2(\pi+2)}$.
13. Area $A=\dfrac{1}{3}$. $\bar{x}=3\int_0^1 x(\sqrt{x}-x^2)\,dx = \dfrac{9}{20}$; by symmetry across $y=x$, $\bar{y}=\dfrac{9}{20}$.
14. $\bar{x}=0$. Total length $L=\pi R$, so $\bar{y}=\dfrac{1}{\pi R}\int_0^\pi (R\sin t)R\,dt = \dfrac{2R}{\pi}$.
15. Circumference $L=2\pi r$ and centroid $(R,0)$ travels $2\pi R$, giving $S=(2\pi r)(2\pi R)=4\pi^2 Rr$.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Work:** $W = \int_a^b F(x)\,dx$. For pumping water or hauling cables, work is the integral of (layer weight) $\times$ (lift height), which always equals the work of lifting the total mass concentrated at the centroid.
- **Centre of mass of a rod:** $m = \int_a^b \rho(x)\,dx$, $\bar x = \tfrac{1}{m}\int_a^b x\rho(x)\,dx$.
- **Centroid under $y=f(x)$:** $\bar x = \tfrac{1}{A}\int_a^b x f(x)\,dx$, $\bar y = \tfrac{1}{A}\int_a^b \tfrac{f(x)^2}{2}\,dx$.
- **Pappus's theorem:** $V = 2\pi\bar r A$ (axis must not cut the interior of the region).
- **Cross-disciplinary link:** The centre of mass of a probability density is the expectation $E[X]$; the moment of inertia about the centre of mass is the variance $\text{Var}(X)$.
</div>
