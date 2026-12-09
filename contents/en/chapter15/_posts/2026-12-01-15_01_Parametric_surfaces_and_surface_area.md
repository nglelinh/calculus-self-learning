---
layout: post
title: "Parametric surfaces and surface area"
chapter: '15'
order: 1
lang: en
categories:
- chapter15
lesson_type: required
excerpt: "Parametrising spheres, cylinders, graphs and tori; the normal vector r_u × r_v and the surface-area formula; Archimedes' theorem on spherical zones and equal-area map projections."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- parametrise spheres, cylinders, cones, graphs $z=g(x,y)$ and tori;
- compute the normal vector $r_u\times r_v$ and the tangent plane;
- compute surface area with $\iint\lVert r_u\times r_v\rVert\,du\,dv$.

</div>

## Why this lesson

Chapter 14 integrated along curves (one parameter). To compute the flux of fluid through a net, the charge on a spherical shell or the heat escaping through the wall of a pot, we need integrals over **surfaces** (two parameters). The first step is to describe a surface and measure its area.

## Parametric surfaces

![Parametric surface and normal vector]({{ site.baseurl }}/img/chapter15/15_01_parametric_surface_normal.svg)
*A parametric surface $\mathbf{r}(u, v)$ has coordinate tangents whose cross product $\mathbf{r}_u \times \mathbf{r}_v$ gives the normal and area scaling.*

<div class="textbook-definition" markdown="1">
**Definition.** A **parametric surface** is the image of a function $r(u,v)=(x(u,v),y(u,v),z(u,v))$ for $(u,v)$ in a region $D\subset\mathbb R^2$. The vectors $r_u=\partial r/\partial u$ and $r_v=\partial r/\partial v$ are tangent to the surface; if $r_u\times r_v\ne0$, the surface is **smooth** there and $r_u\times r_v$ is a **normal vector**.
</div>

- The sphere of radius $R$: $r(\varphi,\theta)=(R\sin\varphi\cos\theta,\,R\sin\varphi\sin\theta,\,R\cos\varphi)$, $0\le\varphi\le\pi$, $0\le\theta\le2\pi$.
- The cylinder: $r(\theta,z)=(R\cos\theta,R\sin\theta,z)$.
- The graph $z=g(x,y)$: $r(x,y)=(x,y,g(x,y))$.
- The torus: $r(u,v)=\big((a+b\cos v)\cos u,\,(a+b\cos v)\sin u,\,b\sin v\big)$, $0<b<a$.

## Surface area

<div class="textbook-theorem" markdown="1">
**Theorem 1.** The area of a smooth surface $S$ parametrised one-to-one by $r:D\to\mathbb R^3$ is

$$A(S)=\iint_D\lVert r_u\times r_v\rVert\,du\,dv.$$

For a graph $z=g(x,y)$: $A(S)=\iint_D\sqrt{1+g_x^2+g_y^2}\,dA$.
</div>

<div class="textbook-proof" markdown="1">
**Reason.** As in lesson 13_03, a small cell $[u,u+\Delta u]\times[v,v+\Delta v]$ has an image close to the parallelogram with sides $r_u\Delta u$ and $r_v\Delta v$, of area $\lVert r_u\times r_v\rVert\Delta u\Delta v$. Adding up and refining the grid gives the integral (this is the definition of surface area; one proves it does not depend on the parametrisation, using the change-of-variables formula). For a graph, $r_x=(1,0,g_x)$, $r_y=(0,1,g_y)$, so $r_x\times r_y=(-g_x,-g_y,1)$ has length $\sqrt{1+g_x^2+g_y^2}$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (The sphere).** $r_\varphi=(R\cos\varphi\cos\theta,R\cos\varphi\sin\theta,-R\sin\varphi)$, $r_\theta=(-R\sin\varphi\sin\theta,R\sin\varphi\cos\theta,0)$. A computation gives $r_\varphi\times r_\theta=R\sin\varphi\cdot r$, of length $R^2\sin\varphi$. So

$$A=\int_0^{2\pi}\int_0^\pi R^2\sin\varphi\,d\varphi\,d\theta=4\pi R^2.$$

The normal is parallel to $r$: it points away from the centre, as geometry predicts.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A paraboloid).** The part of $z=x^2+y^2$ with $z\le1$: $\sqrt{1+4x^2+4y^2}$ over the unit disc, in polar coordinates

$$A=\int_0^{2\pi}\int_0^1\sqrt{1+4r^2}\,r\,dr\,d\theta=\frac\pi6\big(5\sqrt5-1\big)\approx5.33.$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (The torus).** One finds $\lVert r_u\times r_v\rVert=b(a+b\cos v)$, so $A=\int_0^{2\pi}\int_0^{2\pi}b(a+b\cos v)\,du\,dv=4\pi^2ab$: the circumference $2\pi b$ of the small circle times the distance $2\pi a$ travelled by its centre (Pappus's theorem).
</div>

## Application: Archimedes' theorem and maps

The part of a sphere of radius $R$ between two parallel planes a distance $h$ apart (a **spherical zone**, corresponding to $\varphi_1\le\varphi\le\varphi_2$) has area

$$\int_0^{2\pi}\int_{\varphi_1}^{\varphi_2}R^2\sin\varphi\,d\varphi\,d\theta=2\pi R^2(\cos\varphi_1-\cos\varphi_2)=2\pi Rh,$$

depending only on $h$, not on where the zone is. This is also the area of the enclosing cylinder of the same height. Archimedes was proudest of this result. Consequence: projecting the sphere horizontally onto the tangent cylinder (Lambert's cylindrical equal-area projection) preserves area, although it distorts shapes near the poles.

## Exercises

**Basic.**

1. The area of the part of the plane $z=2x+y$ above the square $[0,1]^2$.
2. The area of a cylinder of radius $R$ and height $h$ (without its ends).

<details markdown="1">
<summary>Answers</summary>

1. $\sqrt{1+4+1}=\sqrt6$.
2. $\lVert r_\theta\times r_z\rVert=R$: $2\pi Rh$.

</details>

**Intermediate.**

3. The area of the part of the sphere of radius 2 above the plane $z=1$.
4. The area of the cone $z=\sqrt{x^2+y^2}$, $0\le z\le1$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. A zone with $h=1$: $2\pi\cdot2\cdot1=4\pi$.
4. $\sqrt{1+g_x^2+g_y^2}=\sqrt2$ over the unit disc: $\sqrt2\pi$.
{: start="3"}

</details>

**Advanced.**

5. With $E=r_u\cdot r_u$, $F=r_u\cdot r_v$, $G=r_v\cdot r_v$, show that $\lVert r_u\times r_v\rVert^2=EG-F^2$.
6. Show that the tangent plane of a parametric surface at $r(u_0,v_0)$ is $(X-r(u_0,v_0))\cdot(r_u\times r_v)=0$, and check it for example 1.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Lagrange's identity: $\lVert a\times b\rVert^2=\lVert a\rVert^2\lVert b\rVert^2-(a\cdot b)^2$ (lesson 09_01: $\lVert a\times b\rVert=\lVert a\rVert\lVert b\rVert\sin\theta$).
6. The curves $u\mapsto r(u,v_0)$ and $v\mapsto r(u_0,v)$ have tangents $r_u$, $r_v$ lying in the tangent plane, so the normal is their cross product. For the sphere, the tangent plane is perpendicular to the radius.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Find the area of the part of the hyperbolic paraboloid $z=xy$ inside the cylinder $x^2+y^2\le1$.
8. Find the surface area of the torus $r(u,v)=\big((R+r\cos v)\cos u,\ (R+r\cos v)\sin u,\ r\sin v\big)$ where $0<r<R$ and $0\le u,v\le2\pi$.
9. Find the surface area of one turn of the helicoid $r(u,v)=(u\cos v,\ u\sin v,\ v)$ for $0\le u\le1$, $0\le v\le2\pi$.
10. Find the area of the portion of the cylinder $x^2+y^2=R^2$ cut out by the cylinder $x^2+z^2=R^2$.
11. (Viviani's window.) Find the area of the portion of the sphere $x^2+y^2+z^2=a^2$ ($a>0$) lying inside the cylinder $x^2+y^2=ax$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $dS=\sqrt{1+x^2+y^2}\,dA$: $\int_0^{2\pi}\int_0^1\sqrt{1+\rho^2}\,\rho\,d\rho\,d\theta=\dfrac{2\pi(2\sqrt2-1)}{3}$.
8. $\lVert r_u\times r_v\rVert=r(R+r\cos v)$: $\int_0^{2\pi}\int_0^{2\pi}r(R+r\cos v)\,dv\,du=4\pi^2 Rr$.
9. $\lVert r_u\times r_v\rVert=\sqrt{1+u^2}$: $2\pi\int_0^1\sqrt{1+u^2}\,du=\pi\big(\sqrt2+\ln(1+\sqrt2)\big)$.
10. Parametrize $x=R\cos\theta$, $y=R\sin\theta$ with $\lvert z\rvert\le R\lvert\sin\theta\rvert$: $S=4R^2\int_{-\pi/2}^{\pi/2}\cos\theta\,d\theta=8R^2$.
11. Doubling the upper hemisphere over $r\le a\cos\theta$ ($\theta\in[-\pi/2,\pi/2]$): $S=2\int_{-\pi/2}^{\pi/2}\int_0^{a\cos\theta}\dfrac{a\,r\,dr\,d\theta}{\sqrt{a^2-r^2}}=4a^2\int_0^{\pi/2}(1-\sin\theta)\,d\theta=2(\pi-2)a^2$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A parametric surface $r(u,v)$; $r_u$, $r_v$ are tangent and $r_u\times r_v$ is normal.
- Area $\iint\lVert r_u\times r_v\rVert\,du\,dv$; for a graph $\iint\sqrt{1+g_x^2+g_y^2}\,dA$.
- The sphere: $dS=R^2\sin\varphi\,d\varphi\,d\theta$, area $4\pi R^2$.
- A spherical zone of height $h$ has area $2\pi Rh$ (Archimedes).
</div>
