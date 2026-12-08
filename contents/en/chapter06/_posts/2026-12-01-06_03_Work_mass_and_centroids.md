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

- compute the work of a variable force, of lifting a cable and of pumping a liquid;
- compute the mass and centre of mass of a rod with varying density;
- compute the centroid of a plane region and use Pappus's theorem for volumes;
- relate the centre of mass to expectation in probability and to cluster centres in machine learning.

</div>

## Why this lesson

Work is force times distance when the force is constant. When stretching a spring the force grows; when pumping water out of a tank each layer must be lifted a different height. The method is still that of lesson 06_01: cut into small pieces on which the quantity is nearly constant, then integrate.

## Work

<div class="textbook-definition" markdown="1">
**Definition 1 (Work of a variable force).** A continuous force $F(x)$ acting along the $x$-axis from $a$ to $b$ does work

$$W=\int_a^bF(x)\,dx .$$

</div>

<div class="textbook-example" markdown="1">
**Example 1 (Spring).** A force of 10 N stretches a spring 5 cm. By Hooke's law $F=kx$, so $k=\tfrac{10}{0.05}=200$ N/m. The work to stretch it from 5 cm to 15 cm:

$$W=\int_{0.05}^{0.15}200x\,dx=100\,(0.15^2-0.05^2)=2\ \text{J}.$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (Lifting a cable).** A 20 m cable weighing 2 kg/m hangs straight down from a roof. Pull the whole cable up. A small piece of length $dy$ at $y$ metres below the roof weighs $2\cdot9.8\,dy$ and must be lifted $y$ metres:

$$W=\int_0^{20}19.6\,y\,dy=19.6\cdot200=3920\ \text{J}.$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Pumping water).** A cylindrical tank of radius 1 m and height 3 m is full of water ($\rho=1000$ kg/m³). Pump all the water out over the top. The layer of thickness $dy$ at height $y$ has mass $\rho\pi\cdot1^2\,dy$ and must be lifted $3-y$ metres:

$$W=\int_0^3\rho g\pi(3-y)\,dy=1000\cdot9.8\cdot\pi\cdot4.5\approx1.39\cdot10^5\ \text{J}.$$

</div>

## Mass and centre of mass

A rod lies on $[a,b]$ with density (kg/m) $\rho(x)$. A small piece $dx$ has mass $\rho(x)\,dx$.

<div class="textbook-definition" markdown="1">
**Definition 2 (Mass and centre of mass of a rod).**

$$m=\int_a^b\rho(x)\,dx,\qquad\bar x=\frac1m\int_a^bx\,\rho(x)\,dx .$$

</div>

$\bar x$ is the balance point: the total moment $\int(x-\bar x)\rho(x)\,dx$ is 0.

<div class="textbook-example" markdown="1">
**Example 4.** A rod on $[0,2]$ with $\rho=1+x^2$. $m=\int_0^2(1+x^2)\,dx=\tfrac{14}3$, $\int_0^2x(1+x^2)\,dx=2+4=6$, so $\bar x=\tfrac{6}{14/3}=\tfrac97\approx1.29$, shifted towards the heavier end.
</div>

## Centroids of plane regions and Pappus's theorem

For a uniform plate occupying the region under $y=f(x)\ge0$, $a\le x\le b$, with area $A$: the thin strip at $x$ has area $f\,dx$ and its centroid at height $f/2$. Hence

$$\bar x=\frac1A\int_a^bx\,f(x)\,dx,\qquad\bar y=\frac1A\int_a^b\frac{f(x)^2}2\,dx .$$

<div class="textbook-example" markdown="1">
**Example 5.** The region under $y=x^2$, $0\le x\le1$: $A=\tfrac13$, $\bar x=3\int_0^1x^3\,dx=\tfrac34$, $\bar y=3\int_0^1\tfrac{x^4}2\,dx=\tfrac3{10}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Pappus).** Rotating a plane region of area $A$ about an axis in its plane that does not cut it gives a solid whose volume is $A$ times the distance travelled by the centroid:

$$V=2\pi\bar r\,A,$$

where $\bar r$ is the distance from the centroid to the axis.
</div>

<div class="textbook-proof" markdown="1">
**Proof (about the $x$-axis, region under $y=f$).** By the disc method, $V=\pi\int_a^bf^2\,dx=2\pi\int_a^b\tfrac{f^2}2\,dx=2\pi\bar yA$.
</div>

Check with example 5: $2\pi\cdot\tfrac3{10}\cdot\tfrac13=\tfrac\pi5=\pi\int_0^1x^4\,dx$. For the torus (lesson 06_01, exercise 5): $V=2\pi R\cdot\pi r^2$, with no integration.

{% include interactive-frame.html path="interactives/chapter06/centroid-en.html" title="Centroids and the theorem of Pappus" description="Drag the fulcrum to find the balance point; drag the axis to check Pappus." height="760px" %}

## Applications

**Civil engineering: force on a dam.** Pressure at depth $y$ is $\rho gy$. A rectangular gate 10 m wide submerged to 5 m feels the force $F=\int_0^5\rho g\,y\cdot10\,dy=1000\cdot9.8\cdot10\cdot12.5\approx1.23\cdot10^6$ N. The force grows with the square of the depth, which is why a dam is thicker at the bottom.

**Probability: the centre of mass is the expectation.** If $\rho$ is a probability density ($m=1$), the centre of mass $\bar x=\int x\rho(x)\,dx$ is the expectation $E[X]$. The moment of inertia $\int(x-\bar x)^2\rho\,dx$ is the variance.

**Machine learning: cluster centres.** In k-means, each cluster centre is the mean (centre of mass) of the points in the cluster, the discrete version of $\bar x=\tfrac1m\int x\rho$.

## Exercises

**Basic.**

1. A force of 6 N stretches a spring 3 cm. Find the work to stretch it from its natural length to 10 cm.
2. A rod on $[0,3]$ has density $\rho=3-x$. Find its mass and centre of mass.

<details markdown="1">
<summary>Answers</summary>

1. $k=200$ N/m, $W=\int_0^{0.1}200x\,dx=1$ J.
2. $m=\tfrac92$, $\int_0^3x(3-x)\,dx=\tfrac92$, so $\bar x=1$.

</details>

**Intermediate.**

3. Find the centroid of the triangle under $y=x$, $0\le x\le1$.
4. A hemispherical bowl of radius $R$ is full of water. Find the work to pump it all out over the rim.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $A=\tfrac12$, $\bar x=2\int_0^1x^2\,dx=\tfrac23$, $\bar y=2\int_0^1\tfrac{x^2}2\,dx=\tfrac13$.
4. At depth $s$ below the rim the layer has radius $\sqrt{R^2-s^2}$ and is lifted $s$ metres: $W=\rho g\pi\int_0^R(R^2-s^2)s\,ds=\dfrac{\rho g\pi R^4}4$.
{: start="3"}

</details>

**Advanced.**

5. Show that the centroid of a half disc of radius $R$ (the part $y\ge0$) has $\bar y=\dfrac{4R}{3\pi}$, then use Pappus to recover the volume of a ball.
6. Use Pappus to find the volume of the solid obtained by rotating a square of side 2 centred at $(5,0)$, with sides parallel to the axes, about the $y$-axis.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $A=\tfrac{\pi R^2}2$, $\int_{-R}^R\tfrac{R^2-x^2}2\,dx=\tfrac{2R^3}3$, so $\bar y=\tfrac{4R}{3\pi}$. About the $x$-axis: $V=2\pi\cdot\tfrac{4R}{3\pi}\cdot\tfrac{\pi R^2}2=\tfrac43\pi R^3$.
6. $A=4$, $\bar r=5$: $V=2\pi\cdot5\cdot4=40\pi$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. A $10\text{ m}$ chain with linear density $4\text{ kg/m}$ hangs vertically from a roof edge. Find the work required to pull the entire chain onto the roof ($g=9.8\text{ m/s}^2$).
8. An inverted conical tank of top radius $R=3\text{ m}$ and height $H=6\text{ m}$ is full of water ($\rho=1000\text{ kg/m}^3$). Find the work required to pump all the water to the rim.
9. Find the mass and center of mass of a rod on $[0,\pi]$ with linear density $\rho(x)=1+\sin x$.
10. Find the centroid of the uniform planar region bounded by $y=x^2$ and $y=\sqrt{x}$ ($0\le x\le 1$).
11. Find the centroid of the uniform semicircular wire $x^2+y^2=R^2$, $y\ge 0$.
12. Use the Pappus–Guldinus surface area theorem to find the surface area of the torus formed by revolving $(x-R)^2+y^2=r^2$ ($0<r<R$) about the $y$-axis.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. $W=\int_0^{10} 4g\,x\,dx = 200g = 1960\text{ J}$.
8. At height $y\in[0,6]$ above the vertex, radius is $r=\dfrac{y}{2}$ and lift distance is $6-y$: $W=\rho g\pi\int_0^6\dfrac{y^2}{4}(6-y)\,dy = 27\pi\rho g \approx 8.31\times 10^5\text{ J}$.
9. $M=\int_0^\pi(1+\sin x)\,dx = \pi+2$; $\int_0^\pi x(1+\sin x)\,dx = \dfrac{\pi^2}{2}+\pi$. Thus $\bar{x}=\dfrac{\pi^2+2\pi}{2(\pi+2)}$.
10. Area $A=\dfrac{1}{3}$. $\bar{x}=3\int_0^1 x(\sqrt{x}-x^2)\,dx = \dfrac{9}{20}$; by symmetry across $y=x$, $\bar{y}=\dfrac{9}{20}$.
11. $\bar{x}=0$. Total length $L=\pi R$, so $\bar{y}=\dfrac{1}{\pi R}\int_0^\pi (R\sin t)R\,dt = \dfrac{2R}{\pi}$.
12. Circumference $L=2\pi r$ and centroid $(R,0)$ travels $2\pi R$, giving $S=(2\pi r)(2\pi R)=4\pi^2 Rr$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Work: $W=\int F(x)\,dx$. Pumping: integrate (weight of a thin layer) × (height it is lifted).
- Rod: $m=\int\rho$, $\bar x=\tfrac1m\int x\rho$.
- Region under $y=f$: $\bar x=\tfrac1A\int xf$, $\bar y=\tfrac1A\int\tfrac{f^2}2$.
- Pappus: $V=2\pi\bar rA$.
- The centre of mass of a probability density is the expectation; the moment of inertia is the variance.
</div>
