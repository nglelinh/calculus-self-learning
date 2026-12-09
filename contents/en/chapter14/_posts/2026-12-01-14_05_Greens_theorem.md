---
layout: post
title: "Green's theorem"
chapter: '14'
order: 5
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "Green's theorem links the line integral around the boundary with the double integral of the curl, proved for simple regions; area as a line integral, the shoelace formula and the planimeter; regions with holes and the field swirling around the origin."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state and prove Green's theorem for regions that are both type I and type II;
- turn a line integral around a closed curve into a double integral, and back;
- compute areas with $\tfrac12\oint x\,dy-y\,dx$ and the shoelace formula;
- apply the theorem to regions with holes.

</div>

## Why this lesson

Lesson 14_01 showed that the curl is the circulation per unit area of a small cell. Add up all the small cells in a region: the circulation along shared edges cancels (each edge is traversed twice in opposite directions), leaving only the outer boundary. That is Green's theorem, the two-dimensional version of the fundamental theorem of calculus.

## The theorem

![Green's theorem internal cancellation]({{ site.baseurl }}/img/chapter14/14_05_greens_theorem.svg)
*In Green's theorem, counter-clockwise micro-loops cancel along shared interior edges, leaving only the boundary integral on $\partial D$.*

A closed curve $C$ bounding a region $D$ is **positively oriented** if $D$ lies on the left as we walk along $C$ (for a disc: counter-clockwise).

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Green).** Let $D$ be a bounded region whose boundary $C$ is piecewise smooth and positively oriented, and let $P$, $Q$ have continuous partial derivatives on an open set containing $D$. Then

$$\oint_CP\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dA.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof (regions both type I and type II).** We prove separately $\oint_CP\,dx=-\iint_DP_y\,dA$ and $\oint_CQ\,dy=\iint_DQ_x\,dA$.

Write $D=\lbrace a\le x\le b,\ g_1(x)\le y\le g_2(x)\rbrace$. By Fubini and the fundamental theorem of calculus,

$$\iint_DP_y\,dA=\int_a^b\big[P(x,g_2(x))-P(x,g_1(x))\big]dx.$$

The boundary consists of: the bottom $y=g_1(x)$ from $a$ to $b$, giving $\int_a^bP(x,g_1(x))\,dx$; the top traversed backwards from $b$ to $a$, giving $-\int_a^bP(x,g_2(x))\,dx$; and the vertical sides (if any), where $dx=0$. Adding up, $\oint_CP\,dx=-\iint_DP_y\,dA$.

Writing $D$ as type II and arguing the same way (now the right boundary goes up and the left one goes down) gives $\oint_CQ\,dy=\iint_DQ_x\,dA$. Add the two identities. More general regions are cut into such pieces; the integrals along the cuts are traversed twice in opposite directions and cancel.
</div>

{% include reel.html src="green-theorem-cancellation.mp4" caption="Green's theorem: cancellation of inner edges. A grid of small loops, where the shared edge of two neighbouring cells is traversed in opposite directions and cancels, leaving only the outer loop; a staircase grid approximates a disk; walking a circle with a curl paddle wheel, the ellipse area formula, a gradient field giving 0, a field with a hole, and the flux form (silent video, about 3 minutes 2 seconds)." %}

<div class="textbook-example" markdown="1">
**Example 1.** $\oint_Cx^4\,dx+xy\,dy$, where $C$ is the triangle $(0,0)\to(1,0)\to(0,1)\to(0,0)$. $Q_x-P_y=y$, so the integral is $\int_0^1\int_0^{1-x}y\,dy\,dx=\int_0^1\tfrac{(1-x)^2}2\,dx=\tfrac16$, shorter than computing three edges.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $\oint_C(3y-e^{\sin x})\,dx+(7x+\sqrt{y^4+1})\,dy$ on the circle $x^2+y^2=9$. A direct computation is hopeless, but $Q_x-P_y=7-3=4$, so the integral is $4\cdot9\pi=36\pi$.
</div>

## Area as a line integral

Choose $P$, $Q$ with $Q_x-P_y=1$, for example $P=-\tfrac y2$, $Q=\tfrac x2$:

$$\text{Area of }D=\frac12\oint_Cx\,dy-y\,dx.$$

<div class="textbook-example" markdown="1">
**Example 3.** The ellipse $x=a\cos t$, $y=b\sin t$: $x\,y\'-y\,x\'=ab\cos^2t+ab\sin^2t=ab$, so the area is $\tfrac12\int_0^{2\pi}ab\,dt=\pi ab$, matching lesson 13_03.
</div>

**The shoelace formula.** For a polygon with vertices $(x_1,y_1),\dots,(x_n,y_n)$ in positive order, applying the formula above edge by edge gives

$$\text{Area}=\frac12\sum_{i=1}^n(x_iy_{i+1}-x_{i+1}y_i),\qquad(x_{n+1},y_{n+1})=(x_1,y_1).$$

The rectangle $(0,0)$, $(4,0)$, $(4,3)$, $(0,3)$: $\tfrac12(0+12+12+0)=12$. This formula is used in computer graphics and geographic information systems (GIS) to compute the area of a land parcel from its vertex coordinates.

## Regions with holes

If $D$ has a hole, its boundary consists of an outer curve (counter-clockwise) and an inner curve (clockwise), so that $D$ is always on the left; the theorem still holds (cut $D$ into regions without holes).

For the field $F=\big(\tfrac{-y}{x^2+y^2},\tfrac{x}{x^2+y^2}\big)$ of lesson 14_04, $Q_x-P_y=0$ away from the origin. Let $C$ be any closed curve around the origin and $C_\varepsilon$ a small circle of radius $\varepsilon$. Applying Green on the region between them: $\oint_CF\cdot dr-\oint_{C_\varepsilon}F\cdot dr=0$, so $\oint_CF\cdot dr=2\pi$ for **every** such curve. This is the basis of the "winding number" and of the residue theorem in complex analysis.

**Consequence.** On a simply connected region (no holes), if $P_y=Q_x$, then every simple closed curve $C$ bounds a region $D$ inside that region, so $\oint_CF\cdot dr=\iint_D0\,dA=0$, and $F$ is conservative (lesson 14_04, theorem 2). (Self-intersecting closed curves are split into simple loops.)

## Application: the planimeter

A mechanical planimeter has a small wheel that rolls as the user traces the boundary of a shape on a map with a stylus. The mechanism is designed so that the number of turns of the wheel is proportional to $\oint x\,dy-y\,dx$ (or an equivalent integral), so by Green it gives the area directly, however complicated the boundary.

## Exercises

**Basic.**

1. $\oint_Cy^2\,dx+3xy\,dy$, where $C$ is the positively oriented boundary of the square $[0,1]^2$.
2. Use $\tfrac12\oint x\,dy-y\,dx$ to find the area of a disc of radius $r$.

<details markdown="1">
<summary>Answers</summary>

1. $Q_x-P_y=3y-2y=y$: $\iint y\,dA=\tfrac12$.
2. $\tfrac12\int_0^{2\pi}r^2\,dt=\pi r^2$.

</details>

**Intermediate.**

3. $\oint_C\dfrac{-y\,dx+x\,dy}{x^2+y^2}$ on the positively oriented ellipse $\tfrac{x^2}4+y^2=1$.
4. The area of the triangle $(0,0)$, $(3,0)$, $(1,2)$ by the shoelace formula.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. The ellipse goes around the origin, so the answer is $2\pi$.
4. $\tfrac12\big[(0\cdot0-3\cdot0)+(3\cdot2-1\cdot0)+(1\cdot0-0\cdot2)\big]=3$, matching base $3$ and height $2$.
{: start="3"}

</details>

**Advanced.**

5. (Flux form.) With the outward normal $n$ of $C$, prove $\oint_CF\cdot n\,ds=\iint_D\operatorname{div}F\,dA$.
6. Derive the shoelace formula from $\tfrac12\oint x\,dy-y\,dx$ by computing it on a straight edge from $(x_i,y_i)$ to $(x_{i+1},y_{i+1})$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. With $T=(x\',y\')/\lVert r\'\rVert$, the outward normal is $n=(y\',-x\')/\lVert r\'\rVert$. Then $F\cdot n\,ds=P\,dy-Q\,dx$; apply Green to the pair $(-Q,P)$: $\iint(P_x+Q_y)\,dA$.
6. On the edge $r=(x_i,y_i)+t(\Delta x,\Delta y)$: $x\,y\'-y\,x\'=x_i\Delta y-y_i\Delta x=x_iy_{i+1}-x_{i+1}y_i$, constant in $t$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Use Green's theorem to evaluate $\oint_C(x^2-y)\,dx+(x+y^2)\,dy$ around the circle $x^2+y^2=R^2$ oriented counterclockwise.
8. Use Green's theorem to evaluate $\oint_C(2x+y^2)\,dx+(3y-4x)\,dy$ around the triangle with vertices $(0,0)$, $(2,0)$, and $(0,2)$ oriented counterclockwise.
9. Find the area under one arch of the cycloid $x=a(t-\sin t)$, $y=a(1-\cos t)$ ($0\le t\le2\pi$) above the $x$-axis using Green's theorem.
10. Use Green's theorem on an annular region to evaluate $\oint_C\dfrac{-y\,dx+x\,dy}{x^2+y^2}$ counterclockwise around the boundary of the square $[-2,2]^2$.
11. Let $u(x,y)$ be harmonic ($\Delta u=u_{xx}+u_{yy}=0$) on a smooth bounded domain $D$. Use the flux form of Green's theorem to prove $\oint_{\partial D}\dfrac{\partial u}{\partial n}\,ds=0$ and $\oint_{\partial D}u\dfrac{\partial u}{\partial n}\,ds=\iint_D\lVert\nabla u\rVert^2\,dA$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $Q_x-P_y=1-(-1)=2$, so the integral equals $\iint_{x^2+y^2\le R^2}2\,dA=2\pi R^2$.
8. $Q_x-P_y=-4-2y$: $\int_0^2\int_0^{2-x}(-4-2y)\,dy\,dx=-\dfrac{32}{3}$.
9. Using $A=-\oint_C y\,dx$: along the $x$-axis $y=0$, and along the arch from $t=2\pi$ to $0$, $A=\int_0^{2\pi}a^2(1-\cos t)^2\,dt=3\pi a^2$.
10. Since $Q_x-P_y=0$ away from $(0,0)$, the integral over the square equals that over the enclosed unit circle $x^2+y^2=1$, which is $2\pi$.
11. Apply the flux form to $F=\nabla u$ to get $\iint_D\Delta u\,dA=0$, and to $F=u\nabla u$ using $\operatorname{div}(u\nabla u)=\lVert\nabla u\rVert^2+u\Delta u=\lVert\nabla u\rVert^2$.
{: start="7"}

</details>

## Demidovich Problem Set (Chapter 14)

Ten Vector Fields, Line Integrals, and Green's Theorem problems from Demidovich (Ch. 7, Sec. 5):

1. Compute $\text{div}\,\vec{F}$ and $\text{curl}\,\vec{F}$ for $\vec{F} = (x^2 y, y^2 z, z^2 x)$.
2. Evaluate $\int_C (x + y)\,ds$ along the segment from $(0, 0)$ to $(3, 4)$.
3. Evaluate $\int_C x y\,ds$ along the first-quadrant quarter circle of radius $R$.
4. Evaluate $\oint_C (y\,dx - x\,dy)$ counterclockwise around $x^2 + y^2 = R^2$.
5. Compute the work of $\vec{F} = (x^2, xy)$ along $y = x^2$ from $(0, 0)$ to $(1, 1)$.
6. Show $\vec{F} = (2xy + z, x^2, x)$ is conservative and find a potential $U$.
7. Evaluate $\int_{(0,0)}^{(1,2)} (2x + y)\,dx + (x - 3y^2)\,dy$.
8. Use Green's theorem to evaluate $\oint_C (x^2 y\,dx + x y^2\,dy)$ around $[0, 1]^2$.
9. Use $\tfrac{1}{2}\oint_C (x\,dy - y\,dx)$ to recover the area of $x^2 + y^2 \le R^2$.
10. Use Green's theorem to evaluate $\oint_C (e^x\sin y - y)\,dx + (e^x\cos y - 1)\,dy$ around the upper semicircle $x^2 + y^2 = a^2$ closed by $[-a, a]$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 14)</summary>

1. $2(xy+yz+zx)$ and $(-y^2, -z^2, -x^2)$.
2. $35/2$.
3. $R^3/2$.
4. $-2\pi R^2$.
5. $11/15$.
6. $U = x^2 y + xz$.
7. $-5$.
8. $0$.
9. $\pi R^2$.
10. $\pi a^2 / 2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Green: $\oint_CP\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dA$ with a positively oriented boundary.
- Meaning: a sum of small circulations; the inner edges cancel.
- Area $=\tfrac12\oint x\,dy-y\,dx$; the shoelace formula for polygons.
- Regions with holes: add the inner boundary; the swirling field gives $2\pi$ for every loop around the origin.
- On simply connected regions, $P_y=Q_x$ implies conservative.
</div>
