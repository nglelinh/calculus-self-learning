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
**Example 3.** The ellipse $x=a\cos t$, $y=b\sin t$: $x\,y'-y\,x'=ab\cos^2t+ab\sin^2t=ab$, so the area is $\tfrac12\int_0^{2\pi}ab\,dt=\pi ab$, matching lesson 13_03.
</div>

**The shoelace formula.** For a polygon with vertices $(x_1,y_1),\dots,(x_n,y_n)$ in positive order, applying the formula above edge by edge gives

$$\text{Area}=\frac12\sum_{i=1}^n(x_iy_{i+1}-x_{i+1}y_i),\qquad(x_{n+1},y_{n+1})=(x_1,y_1).$$

The rectangle $(0,0)$, $(4,0)$, $(4,3)$, $(0,3)$: $\tfrac12(0+12+12+0)=12$. This formula is used in computer graphics and geographic information systems (GIS) to compute the area of a land parcel from its vertex coordinates.

## Regions with holes

If $D$ has a hole, its boundary consists of an outer curve (counter-clockwise) and an inner curve (clockwise), so that $D$ is always on the left; the theorem still holds (cut $D$ into regions without holes).

For the field $F=\big(\tfrac{-y}{x^2+y^2},\tfrac{x}{x^2+y^2}\big)$ of lesson 14_04, $Q_x-P_y=0$ away from the origin. Let $C$ be any closed curve around the origin and $C_\varepsilon$ a small circle of radius $\varepsilon$. Applying Green on the region between them: $\oint_CF\cdot dr-\oint_{C_\varepsilon}F\cdot dr=0$, so $\oint_CF\cdot dr=2\pi$ for **every** such curve. This is the basis of the "winding number" and of the residue theorem in complex analysis.

**Consequence.** On a simply connected region (no holes), if $P_y=Q_x$, then every simple closed curve $C$ bounds a region $D$ inside that region, so $\oint_CF\cdot dr=\iint_D0\,dA=0$, and $F$ is conservative (lesson 14_04, theorem 2). (Self-intersecting closed curves are split into simple loops.)

## Application: the polar planimeter

A polar planimeter, introduced by Jakob Amsler in 1854, measures the area of a plane figure with a single small wheel. It consists of two arms joined at an elbow $E$ (see the figure). The pole arm $OE$ turns about the fixed pole $O$, so the elbow $E$ moves only on the circle of centre $O$ and radius $R=\lvert OE\rvert$. The tracer arm $EP$ has length $L$, and its end $P$ is the tracing point. A wheel on the tracer arm has its axis parallel to $EP$: it rolls only when the arm moves perpendicular to itself, while a motion of the arm along its own length makes the wheel slide sideways and leaves the reading unchanged.

![Polar planimeter]({{ site.baseurl }}/img/chapter14/14_05_planimeter.svg)
*Polar planimeter: the pole $O$ is fixed, the elbow $E$ moves on an arc of the circle about $O$ (dashed), and the tracing point $P$ goes once around the boundary $C$ of the region $D$. The vector $u$ points along the tracer arm, and $n$ is the unit normal to the tracer arm.*

To measure, place the pole outside the figure, lead $P$ once around the boundary $C$ in the positive direction back to the starting point, and read the net roll $s$ of the wheel. On the way the wheel rolls forwards at times and backwards at others; $s$ is the difference of the two.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Polar planimeter).** Suppose the tracing point $P$ goes once around the boundary $C$ of a region $D$ in the positive direction and the mechanism returns to its initial position. If the pole $O$ lies outside $D$, the elbow $E$ does not go all the way around $O$, and the tracer arm returns to its initial direction without a full turn, then the area of $D$ is

$$A=L\,s,$$

where $s$ is the net roll of the wheel.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $u$ be the unit vector pointing from $E$ to $P$, and let $n$ be $u$ rotated by a right angle in the positive direction, so that $n\cdot v=u\times v$ for every $v$, where $(a_1,a_2)\times(b_1,b_2)=a_1b_2-a_2b_1$. Then $P=E+Lu$.

*Step 1: the wheel reading.* Suppose the wheel sits at $W=E+au$ with $0\le a\le L$ fixed. It records only the component of motion along $n$, so

$$s=\oint n\cdot dW=\oint n\cdot dE+a\oint n\cdot du.$$

Since $u$ is a unit vector, $du$ is perpendicular to $u$, that is $du=d\varphi\,n$ with $\varphi$ the angle of the tracer arm. Hence $\oint n\cdot du=\Delta\varphi$, the total rotation of the tracer arm. Similarly $\oint_C n\cdot dP=\oint n\cdot dE+L\,\Delta\varphi$. If the tracer arm returns to its initial direction without a full turn, then $\Delta\varphi=0$, so

$$s=\oint_C n\cdot dP=\oint_C u\times dP,$$

which does not depend on the position $a$ of the wheel on the arm.

*Step 2: relation to the area.* By the area formula above, $A=\tfrac12\oint_C x\,dy-y\,dx=\tfrac12\oint_C P\times dP$. Expanding,

$$P\times dP=E\times dE+L\,E\times du+L\,u\times dE+L^2\,u\times du.$$

Here $u\times du=d\varphi$. Since $d(E\times u)=E\times du-u\times dE$ and the mechanism returns to its initial position, $\oint d(E\times u)=0$, so $\oint E\times du=\oint u\times dE$. Therefore

$$\oint_C P\times dP=\oint E\times dE+2L\oint u\times dE+L^2\Delta\varphi.$$

On the other hand $u\times dP=u\times dE+L\,d\varphi$, so $\oint u\times dE=\oint_C u\times dP-L\,\Delta\varphi$. Substituting and halving,

$$A=\frac12\oint E\times dE+L\oint_C n\cdot dP-\frac{L^2}{2}\,\Delta\varphi.$$

*Step 3: using the conditions.* The elbow $E$ moves on the circle of centre $O$. If $O$ lies outside $D$ and $E$ does not go all the way around $O$, the closed path of $E$ is only an arc traversed back and forth, so the signed area it encloses is $0$: $\tfrac12\oint E\times dE=0$. With $\Delta\varphi=0$ and Step 1, we get $A=Ls$.
</div>

**When the conditions are dropped.** If the pole lies inside $D$, the elbow $E$ traverses the whole circle of centre $O$ and radius $R$, so $\tfrac12\oint E\times dE=\pi R^2$, and the tracer arm makes a full turn, $\Delta\varphi=2\pi$. Then $Ls$ differs from the area by a constant that depends only on the instrument (the lengths of the two arms and the position of the wheel). This constant is the area of the *zero circle*, the circle traced by the tracing point when the arms are held so that the wheel does not roll; the area is obtained by adding this constant to $Ls$. If the tracer arm makes a full turn even with the pole outside, the term containing $\Delta\varphi$ does not vanish either.

<div class="textbook-example" markdown="1">
**Example 4 (Measured data).** With tracer arm $L=12$ cm and net roll $s=7.79$ cm, the area is $A=12\cdot 7.79=93.48\approx 93.5$ cm². In this measurement the backward roll of the wheel has already been subtracted from the forward roll before $s$ is read.
</div>

<details markdown="1">
<summary>Try it: why must the tracer arm not make a full turn?</summary>

Suppose the pole is outside $D$ and the path of $E$ encloses zero area, but the tracer arm makes a full turn, $\Delta\varphi=2\pi$. Then Step 1 gives $s=\oint_C n\cdot dP-L\,\Delta\varphi+a\,\Delta\varphi$, and Step 2 gives $A=L\oint_C n\cdot dP-\tfrac{L^2}{2}\Delta\varphi$. Hence $A=Ls+La\,\Delta\varphi-\tfrac{L^2}{2}\Delta\varphi=Ls+2\pi La-\pi L^2$, which differs from $Ls$ in general and depends on the wheel position $a$.
</details>

Sources: [Planimeter](https://en.wikipedia.org/wiki/Planimeter) (Wikipedia); R. Foote, [How Planimeters Work](http://persweb.wabash.edu/facstaff/footer/Planimeter/HowPlanimetersWork.htm) (Wabash College); J. Y. Wheatley, *The Polar Planimeter* (1908), [The Zero Circle](https://leinweb.com/snackbar/planimtr/wheatley/s3-8.html).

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

5. With $T=(x',y')/\lVert r'\rVert$, the outward normal is $n=(y',-x')/\lVert r'\rVert$. Then $F\cdot n\,ds=P\,dy-Q\,dx$; apply Green to the pair $(-Q,P)$: $\iint(P_x+Q_y)\,dA$.
6. On the edge $r=(x_i,y_i)+t(\Delta x,\Delta y)$: $x\,y'-y\,x'=x_i\Delta y-y_i\Delta x=x_iy_{i+1}-x_{i+1}y_i$, constant in $t$.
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
