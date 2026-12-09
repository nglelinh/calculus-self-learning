---
layout: post
title: "Polar, cylindrical and spherical coordinates"
chapter: '09'
order: 4
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "Polar coordinates and polar curves (circles, cardioids, roses); area in polar coordinates; cylindrical and spherical coordinates, distances on the Earth."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- convert between Cartesian and polar coordinates;
- sketch familiar polar curves;
- compute the area of a region bounded by a polar curve with $\tfrac12\int r^2\,d\theta$;
- convert between Cartesian, cylindrical and spherical coordinates, and recognise simple surfaces in each.

</div>

## Why this lesson

A good coordinate system makes a problem much easier. The circle $x^2+y^2=4$ is just $r=2$ in polar coordinates. Radar, positions on the Earth (latitude, longitude), and the gravitational field around a planet are all naturally "round". Chapter 13 will use these systems to compute multiple integrals.

## Polar coordinates

![Polar cardioid r = 1 + cos(theta)]({{ site.baseurl }}/img/chapter09/09_04_polar_cyl_sph.svg)
*The cardioid $r = 1 + \cos\theta$ expressed naturally in polar coordinates $(r, \theta)$.*

A point $P$ in the plane is given by its distance $r$ from the origin and the angle $\theta$ from the positive $x$-axis:

$$x=r\cos\theta,\quad y=r\sin\theta;\qquad r=\sqrt{x^2+y^2},\quad\tan\theta=\frac yx .$$

The angle $\theta$ must be chosen in the right quadrant (the function `atan2(y, x)` in programming does this). A point has many polar coordinates: $(r,\theta)$, $(r,\theta+2\pi)$, and $(-r,\theta+\pi)$ if $r<0$ is allowed.

<div class="textbook-example" markdown="1">
**Example 1.** $(-1,\sqrt3)$: $r=2$, and the point is in the second quadrant, so $\theta=\tfrac{2\pi}3$ (not $-\tfrac\pi3$).

The curve $r=2\cos\theta$: multiplying by $r$ gives $x^2+y^2=2x$, i.e. $(x-1)^2+y^2=1$, the circle with centre $(1,0)$ and radius 1.
</div>

**Some polar curves.**

- $r=a$: a circle; $\theta=\alpha$: a line through the origin.
- $r=1+\cos\theta$: the **cardioid** (heart shape), passing through the origin at $\theta=\pi$.
- $r=\cos k\theta$: a **rose** with $k$ petals if $k$ is odd and $2k$ petals if $k$ is even.
- $r=e^{a\theta}$: the logarithmic spiral (shells, spiral galaxies).

## Area in polar coordinates

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f\ge0$ is continuous on $[\alpha,\beta]$ with $\beta-\alpha\le2\pi$, the area of the region bounded by $r=f(\theta)$ and the rays $\theta=\alpha$, $\theta=\beta$ is

$$A=\frac12\int_\alpha^\beta f(\theta)^2\,d\theta .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Split $[\alpha,\beta]$ into small angles $\Delta\theta_i$. The region for each angle is nearly a circular sector of radius $f(\theta_i^*)$ with area $\tfrac12f(\theta_i^*)^2\Delta\theta_i$ (a sector of angle $\Delta\theta$ is the fraction $\tfrac{\Delta\theta}{2\pi}$ of the area $\pi r^2$). Adding gives a Riemann sum of $\tfrac12f^2$. Squeezing each subregion between the sectors with the smallest and largest radius shows that the limit is the area.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (The cardioid).** $A=\tfrac12\int_0^{2\pi}(1+\cos\theta)^2d\theta=\tfrac12\int_0^{2\pi}\left(1+2\cos\theta+\cos^2\theta\right)d\theta=\tfrac12(2\pi+0+\pi)=\tfrac{3\pi}2$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (One rose petal).** $r=\cos2\theta$ has a petal on $-\tfrac\pi4\le\theta\le\tfrac\pi4$: $A=\tfrac12\int_{-\pi/4}^{\pi/4}\cos^22\theta\,d\theta=\tfrac12\cdot\tfrac\pi4=\tfrac\pi8$. All four petals: $\tfrac\pi2$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (The region between two curves).** Inside $r=2\cos\theta$ and outside $r=1$: the curves meet where $\cos\theta=\tfrac12$, $\theta=\pm\tfrac\pi3$. The area is $\tfrac12\int_{-\pi/3}^{\pi/3}\left(4\cos^2\theta-1\right)d\theta=\tfrac\pi3+\tfrac{\sqrt3}2\approx1.913$.
</div>

The arc length of a polar curve $r=f(\theta)$ is $\int\sqrt{r^2+(dr/d\theta)^2}\,d\theta$ (lesson 09_03 applied to $(f\cos\theta,f\sin\theta)$); the cardioid has length 8.

{% include interactive-frame.html path="interactives/chapter09/polar-curves-en.html" title="Polar curves and area" description="Trace r = f(θ) and add up the areas of the sectors." height="720px" %}

## Cylindrical and spherical coordinates

<div class="textbook-definition" markdown="1">
**Cylindrical coordinates** $(r,\theta,z)$: polar coordinates for $(x,y)$, keeping $z$. The surface $r=a$ is a cylinder.

**Spherical coordinates** $(\rho,\varphi,\theta)$, where $\rho\ge0$ is the distance from the origin, $\varphi\in[0,\pi]$ the angle from the positive $z$-axis and $\theta$ as in polar coordinates:

$$x=\rho\sin\varphi\cos\theta,\quad y=\rho\sin\varphi\sin\theta,\quad z=\rho\cos\varphi .$$

The surface $\rho=a$ is a sphere; $\varphi=\alpha$ is a cone; $\theta=\alpha$ is a half-plane.
</div>

<div class="textbook-example" markdown="1">
**Example 5.** The point $(1,1,\sqrt2)$: $\rho=\sqrt{1+1+2}=2$, $\cos\varphi=\tfrac{\sqrt2}2$ so $\varphi=\tfrac\pi4$, and $\theta=\tfrac\pi4$. Cylindrical coordinates: $(\sqrt2,\tfrac\pi4,\sqrt2)$. The cone $z=\sqrt{x^2+y^2}$ is $\varphi=\tfrac\pi4$ in spherical coordinates and $z=r$ in cylindrical coordinates.
</div>

## Short video

{% include reel.html src="polar-grid-warp.mp4" caption="A (θ, r) grid sheet rolls up into the polar grid, cells of area r dr dθ, roses r = cos kθ, and the spherical grid; the disk area by peeling rings, the cardioid with area 3π/2, Archimedean and logarithmic spirals, converting equations to polar form, and the Gaussian integral ∫ e^(−x²) dx = √π (silent video, about 3 minutes 10 seconds)." %}

## Applications

**Geography: distances on the Earth.** Latitude is $90^\circ-\varphi$ and longitude is $\theta$. With radius $R=6371$ km, convert the positions to Cartesian coordinates and use the dot product; the angle between the position vectors gives the great-circle distance $R\cdot\theta$. Hanoi ($21.03^\circ$N, $105.85^\circ$E) and Ho Chi Minh City ($10.78^\circ$N, $106.70^\circ$E): an angle of $0.1795$ rad, a distance of about $1143$ km.

**Radar and robots.** Radar measures the distance $r$ and the angle $\theta$ of a target directly; the two-link robot of lesson 09_03 reaches an annulus, described most simply in polar coordinates: $\vert L_1-L_2\vert \le r\le L_1+L_2$.

## Exercises

**Basic.**

1. Convert to polar coordinates: $(0,-3)$, $(-2,-2)$.
2. Convert $r=4\sin\theta$ to Cartesian coordinates and identify the curve.

<details markdown="1">
<summary>Answers</summary>

1. $(3,\tfrac{3\pi}2)$; $(2\sqrt2,\tfrac{5\pi}4)$.
2. $x^2+y^2=4y$, i.e. $x^2+(y-2)^2=4$: the circle with centre $(0,2)$ and radius 2.

</details>

**Intermediate.**

3. Find the area inside $r=2\sin\theta$.
4. Write the sphere $x^2+y^2+z^2=2z$ in spherical coordinates.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\tfrac12\int_0^\pi4\sin^2\theta\,d\theta=\pi$ (a circle of radius 1).
4. $\rho^2=2\rho\cos\varphi$, i.e. $\rho=2\cos\varphi$.
{: start="3"}

</details>

**Advanced.**

5. Find the area of one petal of $r=\sin3\theta$ and of the whole rose.
6. Show that the cardioid $r=1+\cos\theta$ has length 8.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. One petal on $[0,\tfrac\pi3]$: $\tfrac12\int_0^{\pi/3}\sin^23\theta\,d\theta=\tfrac\pi{12}$; three petals: $\tfrac\pi4$.
6. $r^2+r\'^2=(1+\cos\theta)^2+\sin^2\theta=2+2\cos\theta=4\cos^2\tfrac\theta2$; $\int_0^{2\pi}2\left\lvert\cos\tfrac\theta2\right\rvert d\theta=8$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Convert $M(1, \sqrt{3}, 2)$ from Cartesian coordinates to cylindrical $(r, \theta, z)$ and spherical $(\rho, \theta, \varphi)$ coordinates ($\varphi$ measured from the positive $z$-axis).
8. Find the area enclosed by one petal of the rose $r = a\cos(2\theta)$ ($a > 0$).
9. Find the area inside the circle $r = 3\cos\theta$ and outside the cardioid $r = 1 + \cos\theta$.
10. Find the total arc length of the cardioid $r = a(1 + \cos\theta)$ ($a > 0$, $0 \le \theta \le 2\pi$).
11. Identify the surfaces given in cylindrical coordinates by $r = 2\cos\theta$ and in spherical coordinates by $\rho = 4\cos\varphi$.
12. Write the cone $z = \sqrt{x^2 + y^2}$ in cylindrical and in spherical coordinates.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Cylindrical: $\left(2, \frac{\pi}{3}, 2\right)$. Spherical: $\rho = 2\sqrt{2}$, $\theta = \frac{\pi}{3}$, $\cos\varphi = \frac{2}{2\sqrt{2}} \implies \varphi = \frac{\pi}{4}$, giving $\left(2\sqrt{2}, \frac{\pi}{3}, \frac{\pi}{4}\right)$.
8. One petal spans $\left[-\frac{\pi}{4}, \frac{\pi}{4}\right]$: $S = \frac{1}{2}\int_{-\pi/4}^{\pi/4} a^2\cos^2(2\theta)\,d\theta = \frac{\pi a^2}{8}$.
9. Intersection at $\cos\theta = \frac{1}{2} \implies \theta = \pm\frac{\pi}{3}$. $S = \frac{1}{2}\int_{-\pi/3}^{\pi/3}\big[(3\cos\theta)^2 - (1+\cos\theta)^2\big]\,d\theta = \pi$.
10. $\sqrt{r^2 + (r')^2} = a\sqrt{2 + 2\cos\theta} = 2a\lvert\cos\frac{\theta}{2}\rvert \implies L = 2\int_0^\pi 2a\cos\frac{\theta}{2}\,d\theta = 8a$.
11. $r^2 = 2r\cos\theta \iff (x-1)^2 + y^2 = 1$: circular cylinder of radius $1$. $\rho^2 = 4\rho\cos\varphi \iff x^2 + y^2 + (z-2)^2 = 4$: sphere centered at $(0, 0, 2)$ of radius $2$.
12. Cylindrical: $z = r$ ($r \ge 0$). Spherical: $\rho\cos\varphi = \rho\sin\varphi \implies \varphi = \frac{\pi}{4}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Polar: $x=r\cos\theta$, $y=r\sin\theta$; choose $\theta$ in the right quadrant.
- Polar area: $\tfrac12\int_\alpha^\beta r^2\,d\theta$; the cardioid has area $\tfrac{3\pi}2$, one petal of $\cos2\theta$ has $\tfrac\pi8$.
- Cylindrical $(r,\theta,z)$; spherical $x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$.
- Applications: geographic distances, radar, the reach of a robot.
</div>
