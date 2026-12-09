---
layout: post
title: "Constrained extrema and Lagrange multipliers"
chapter: '12'
order: 3
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "The method of Lagrange multipliers with one constraint, proved with implicit functions and tangent level curves; the box of largest volume for a given surface area; maximising utility under a budget constraint."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- solve the problem of extremising $f$ subject to $g=c$ with the system $\nabla f=\lambda\nabla g$, $g=c$;
- prove the Lagrange condition and see it through tangent level curves;
- recognise when the method fails ($\nabla g=0$).

</div>

## Why this lesson

Most optimisation problems have constraints: maximise utility within a budget, maximise volume with a given amount of material, minimise energy on a surface. Substituting the constraint to eliminate a variable is often messy or impossible. Lagrange gives a clean, symmetric geometric condition.

## Lagrange's theorem

![Lagrange multipliers: tangent contours]({{ site.baseurl }}/img/chapter12/12_03_lagrange_tangent_contours.svg)
*At a constrained extremum, a level curve of $f$ is tangent to $g = k$, giving parallel gradients $\nabla f = \lambda \nabla g$.*

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Suppose $f$ and $g$ have continuous partial derivatives, $f$ has a local extremum on the set $\lbrace g=c\rbrace$ at $a$, and $\nabla g(a)\ne0$. Then there is a number $\lambda$ (the Lagrange multiplier) such that

$$\nabla f(a)=\lambda\nabla g(a).$$

</div>

<div class="textbook-proof" markdown="1">
**Proof (two variables).** Since $\nabla g(a)\ne0$, by the implicit function theorem (lesson 11_03) the set $g=c$ near $a$ is the graph of a differentiable function ($y=\varphi(x)$ or $x=\psi(y)$), so it can be parametrised by a differentiable curve $r(t)$ with $r(0)=a$ and $r\'(0)\ne0$. The function $t\mapsto f(r(t))$ has an extremum at $t=0$, so $\nabla f(a)\cdot r\'(0)=0$. Also $g(r(t))=c$ gives $\nabla g(a)\cdot r\'(0)=0$. In the plane, two vectors perpendicular to the same nonzero vector $r\'(0)$ are parallel; since $\nabla g(a)\ne0$, there is $\lambda$ with $\nabla f(a)=\lambda\nabla g(a)$.

In three variables the same argument for every curve on the surface $g=c$ through $a$ shows that $\nabla f(a)$ is perpendicular to the tangent plane, hence parallel to the normal $\nabla g(a)$.
</div>

The picture: moving along the constraint curve, $f$ increases or decreases as we cross level curves of $f$. At an extremum the constraint curve is *tangent* to a level curve, so the two normals $\nabla f$ and $\nabla g$ are parallel.

{% include reel.html src="lagrange-tangent-contours.mp4" caption="Level curves xy = c swell until they just touch the ellipse x²/4 + y² = 1; at the touching point ∇f is parallel to ∇g; the minimum −1 with negative λ, the meaning of λ when the constraint is relaxed (shadow price), and the fence problem x + 2y = 2 (silent video, about 3 minutes 5 seconds)." %}

{% include interactive-frame.html path="interactives/chapter12/lagrange-en.html" title="Lagrange multipliers" description="Move along the constraint; at an extremum ∇f is parallel to ∇g." height="700px" %}

**Method.** Solve $\nabla f=\lambda\nabla g$, $g=c$ (three equations in the three unknowns $x,y,\lambda$ for two variables). Compare $f$ at the solutions; if the constraint set is closed and bounded, the maximum and minimum are among them (together with any points where $\nabla g=0$).

<div class="textbook-example" markdown="1">
**Example 1.** Extrema of $f=x^2+2y^2$ on the circle $x^2+y^2=1$. The system: $2x=2\lambda x$, $4y=2\lambda y$. If $x\ne0$ then $\lambda=1$, forcing $y=0$, $x=\pm1$, $f=1$. If $x=0$ then $y=\pm1$ ($\lambda=2$), $f=2$. Maximum $2$, minimum $1$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (The box of largest volume).** Maximise $V=xyz$ with surface area $2(xy+yz+zx)=24$, $x,y,z>0$. The system:

$$yz=2\lambda(y+z),\quad xz=2\lambda(x+z),\quad xy=2\lambda(x+y).$$

Multiply the first equation by $x$, the second by $y$ and subtract: $2\lambda z(x-y)=0$. Since $\lambda\ne0$ (otherwise $yz=0$), $x=y$; likewise $y=z$. The constraint gives $6x^2=24$, $x=2$: a cube of side $2$, $V=8$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Utility and budget).** Maximise $U=x^{1/2}y^{1/2}$ subject to $2x+3y=60$. The system $U_x=2\lambda$, $U_y=3\lambda$ gives $\dfrac{U_x}{U_y}=\dfrac yx=\dfrac23$: the marginal rate of substitution (lesson 11_03) equals the price ratio. So $y=2x/3$, $4x=60$, $x=15$, $y=10$, $\lambda=U_x/2\approx0.204$. The meaning of $\lambda$ is in lesson 12_05.
</div>

## When the method fails

The condition $\nabla g(a)\ne0$ is needed. Minimise $f=x$ on the curve $y^2=x^3$: since $x^3=y^2\ge0$, $x\ge0$, and the minimum is at $(0,0)$. But $\nabla f=(1,0)$ while $\nabla g=(-3x^2,2y)=(0,0)$ at the origin, so no $\lambda$ exists. Always check the points with $\nabla g=0$ separately.

## Exercises

**Basic.**

1. Extrema of $x+y$ on $x^2+y^2=2$.
2. The minimum of $x^2+y^2$ on the line $x+2y=5$.

<details markdown="1">
<summary>Answers</summary>

1. $1=2\lambda x=2\lambda y$, so $x=y=\pm1$: maximum $2$, minimum $-2$.
2. $(x,y)=\lambda(1,2)/2$, so $y=2x$, $x=1$, $y=2$, value $5$.

</details>

**Intermediate.**

3. Find the point of the plane $x+2y+2z=9$ closest to the origin.
4. Find the maximum of $xy$ on the ellipse $\dfrac{x^2}8+\dfrac{y^2}2=1$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $(x,y,z)$ is proportional to $(1,2,2)$: the point $(1,2,2)$, at distance $3$.
4. $y=\lambda x/4$ and $x=\lambda y$ give $\lambda=\pm2$; with $x=2y$: $y^2=1$, so the maximum is $xy=2$ at $\pm(2,1)$.
{: start="3"}

</details>

**Advanced.**

5. Use Lagrange to prove the AM-GM inequality for three positive numbers: $xyz\le\big(\tfrac{x+y+z}3\big)^3$.
6. Explain with level curves why in example 1 the points $(\pm1,0)$ give the minimum.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Maximise $xyz$ subject to $x+y+z=S$: $yz=xz=xy=\lambda$ gives $x=y=z=S/3$. With $x,y,z\ge0$ the constraint set is a closed triangle and $xyz=0$ on its edges, so this is the maximum.
6. The level curves $x^2+2y^2=k$ are ellipses flattened along the $y$-axis. The smallest one touching the circle has $k=1$, touching at $(\pm1,0)$; the largest one that still touches has $k=2$, at $(0,\pm1)$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Find the extrema of $f(x,y)=x^2+2xy+3y^2$ subject to $x-y=1$.
8. Find the maximum and minimum of $f(x,y,z)=x-2y+2z$ on the sphere $x^2+y^2+z^2=9$.
9. Find the maximum and minimum of $f(x,y)=x^4+y^4$ on the circle $x^2+y^2=1$.
10. Use Lagrange multipliers to find the dimensions of a closed circular cylinder of fixed volume $V$ that minimize its total surface area.
11. Use Lagrange multipliers to maximize $f(x,y,z)=x^a y^b z^c$ ($a,b,c>0$) subject to $x+y+z=S$ ($x,y,z>0$), and deduce the weighted AM-GM inequality.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $2x+2y=\lambda$, $2x+6y=-\lambda\Rightarrow 4x+8y=0\Rightarrow x=-2y$. Substituting into $x-y=1$ gives $(2/3,-1/3)$ with $f_{\min}=1/3$.
8. $(1,-2,2)=2\lambda(x,y,z)$ gives $(x,y,z)=\pm(1,-2,2)$. Max $9$ at $(1,-2,2)$, min $-9$ at $(-1,2,-2)$.
9. $4x^3=2\lambda x$, $4y^3=2\lambda y$. Setting $x=0$ or $y=0$ yields $(\pm1,0),(0,\pm1)$ with $f_{\max}=1$. If $x,y\ne0$, then $x^2=y^2=\tfrac12$, giving $(\pm\tfrac1{\sqrt2},\pm\tfrac1{\sqrt2})$ with $f_{\min}=\tfrac12$.
10. Minimize $S=2\pi r^2+2\pi rh$ subject to $\pi r^2 h=V$: $4\pi r+2\pi h=2\lambda\pi rh$ and $2\pi r=\lambda\pi r^2$ yield $h=2r$ (height equals diameter).
11. Maximizing $\ln f=a\ln x+b\ln y+c\ln z$ subject to $x+y+z=S$ gives $\tfrac ax=\tfrac by=\tfrac cz=\lambda$, so $x=\tfrac{aS}{a+b+c}$, $y=\tfrac{bS}{a+b+c}$, $z=\tfrac{cS}{a+b+c}$, yielding the weighted AM-GM inequality.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- At a constrained extremum (with $\nabla g\ne0$): $\nabla f=\lambda\nabla g$.
- Geometry: a level curve of $f$ is tangent to the constraint curve.
- Solve $\nabla f=\lambda\nabla g$, $g=c$ and compare values; check points with $\nabla g=0$ separately.
- Economics: the marginal rate of substitution equals the price ratio.
</div>
