---
layout: post
title: "Lines and planes"
chapter: '09'
order: 2
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "Parametric equations of lines, the general equation of a plane, intersections, angles, the distance from a point to a plane and between skew lines."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write parametric equations of the line through a point in a given direction;
- write the equation of a plane through a point with a normal vector, or through three points;
- find where a line meets a plane and the angle between two planes;
- compute the distance from a point to a plane and between skew lines.

</div>

## Why this lesson

Lines and planes are the "linear" objects of space. They are first-order approximations of curves and surfaces: tangent lines (lesson 09_03) and tangent planes (chapter 10). In machine learning a linear classifier is exactly a plane (a hyperplane) splitting the data space in two.

## Lines

![Plane defined by point P0 and normal vector n]({{ site.baseurl }}/img/chapter09/09_02_lines_planes.svg)
*The plane through $P_0$ with normal $\mathbf{n}$ consists of all points $P$ satisfying $\mathbf{n}\cdot(P - P_0) = 0$.*

<div class="textbook-definition" markdown="1">
**Definition.** The line through $P_0$ (position vector $\mathbf r_0$) with direction vector $\mathbf d\ne\mathbf 0$ is the set of points

$$\mathbf r(t)=\mathbf r_0+t\,\mathbf d,\qquad t\in\mathbb R,$$

that is, $x=x_0+td_1$, $y=y_0+td_2$, $z=z_0+td_3$.
</div>

Think of $t$ as time: a particle starts at $P_0$ and moves in a straight line with constant velocity $\mathbf d$.

## Planes

<div class="textbook-definition" markdown="1">
**Definition.** The plane through $P_0$ with normal vector $\mathbf n=(a,b,c)\ne\mathbf 0$ is the set of points $P$ with $\overrightarrow{P_0P}\perp\mathbf n$:

$$\mathbf n\cdot(\mathbf r-\mathbf r_0)=0\iff ax+by+cz=d,\qquad d=\mathbf n\cdot\mathbf r_0 .$$

</div>

Through three non-collinear points $A,B,C$: take $\mathbf n=\overrightarrow{AB}\times\overrightarrow{AC}$ (lesson 09_01).

<div class="textbook-example" markdown="1">
**Example 1.** The plane through $A(1,0,0)$, $B(0,2,0)$, $C(0,0,3)$: $\mathbf n=(-1,2,0)\times(-1,0,3)=(6,3,2)$, so $6x+3y+2z=6$ (substitute $A$ to find $d$). Dividing by 6 gives the "intercept form" $\tfrac x1+\tfrac y2+\tfrac z3=1$, which shows the three intercepts at once.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Intersection).** The line through the origin in direction $(1,2,3)$ is $\mathbf r(t)=(t,2t,3t)$. Substituting into $6x+3y+2z=6$: $6t+6t+6t=6$, $t=\tfrac13$. The intersection point is $\left(\tfrac13,\tfrac23,1\right)$.
</div>

**The angle between two planes** is the angle between their normals (taking the acute angle): $\cos\varphi=\tfrac{\vert \mathbf n_1\cdot\mathbf n_2\vert }{\lVert\mathbf n_1\rVert\lVert\mathbf n_2\rVert}$. For the plane of example 1 and the plane $z=0$ (normal $\mathbf k$): $\cos\varphi=\tfrac27$, $\varphi\approx73.4^\circ$.

## Distances

<div class="textbook-theorem" markdown="1">
**Theorem 1.** The distance from a point $Q(x_1,y_1,z_1)$ to the plane $ax+by+cz=d$ is

$$\operatorname{dist}=\frac{|ax_1+by_1+cz_1-d|}{\sqrt{a^2+b^2+c^2}}.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Take any $P_0$ on the plane. The distance is the length of the projection of $\overrightarrow{P_0Q}$ onto the normal: $\dfrac{\vert \mathbf n\cdot(\mathbf q-\mathbf r_0)\vert }{\lVert\mathbf n\rVert}$. And $\mathbf n\cdot\mathbf q-\mathbf n\cdot\mathbf r_0=ax_1+by_1+cz_1-d$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** From the origin to $6x+3y+2z=6$: $\tfrac6{\sqrt{49}}=\tfrac67$. From $(1,1,1)$: $\tfrac{\vert 6+3+2-6\vert }7=\tfrac57$.
</div>

**Two skew lines** $\mathbf r=\mathbf a+t\mathbf u$ and $\mathbf r=\mathbf b+s\mathbf v$ (not parallel): the vector $\mathbf n=\mathbf u\times\mathbf v$ is perpendicular to both, so the distance is $\dfrac{\vert (\mathbf b-\mathbf a)\cdot(\mathbf u\times\mathbf v)\vert }{\lVert\mathbf u\times\mathbf v\rVert}$; it is 0 when the lines meet.

<div class="textbook-example" markdown="1">
**Example 4.** $L_1:(1,0,0)+t(1,1,0)$, $L_2:(0,0,2)+s(0,1,1)$. $\mathbf u\times\mathbf v=(1,-1,1)$, $\mathbf b-\mathbf a=(-1,0,2)$, dot product $1$. The distance is $\tfrac1{\sqrt3}\approx0.577$.
</div>

## Applications

**3D graphics: lighting.** Each triangle of a 3D model has normal $\mathbf n=\overrightarrow{AB}\times\overrightarrow{AC}$ (the vertex order decides which side is the "outside"). In the Lambert model the brightness is proportional to $\max(0,\hat{\mathbf n}\cdot\hat{\mathbf l})$, where $\hat{\mathbf l}$ points toward the light.

**Machine learning: support vector machines.** A linear classifier uses the hyperplane $\mathbf w\cdot\mathbf x+b=0$. By theorem 1 (in $\mathbb R^n$), the distance from a data point $\mathbf x$ to the hyperplane is $\tfrac{\vert \mathbf w\cdot\mathbf x+b\vert }{\lVert\mathbf w\rVert}$. Normalising $\vert \mathbf w\cdot\mathbf x+b\vert =1$ at the nearest points, the margin is $\tfrac2{\lVert\mathbf w\rVert}$; an SVM maximises the margin by minimising $\lVert\mathbf w\rVert$.

## Exercises

**Basic.**

1. Write parametric equations of the line through $A(1,2,3)$ and $B(3,1,0)$.
2. Write the equation of the plane through $(1,-1,2)$ perpendicular to $(2,1,-1)$.

<details markdown="1">
<summary>Answers</summary>

1. $(1,2,3)+t(2,-1,-3)$.
2. $2x+y-z=-1$.

</details>

**Intermediate.**

3. Find the line of intersection of the planes $x+y+z=1$ and $x-y=0$.
4. Find the distance between the parallel planes $x+2y+2z=3$ and $x+2y+2z=12$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Direction $(1,1,1)\times(1,-1,0)=(1,1,-2)$; a common point $(0,0,1)$. The line is $(0,0,1)+t(1,1,-2)$.
4. Take $(3,0,0)$ on the first plane: $\tfrac{\vert 3-12\vert }3=3$.
{: start="3"}

</details>

**Advanced.**

5. Find the point of the plane $6x+3y+2z=6$ closest to the origin.
6. Show that four points $A,B,C,D$ are coplanar if and only if $\overrightarrow{AD}\cdot(\overrightarrow{AB}\times\overrightarrow{AC})=0$, and check it for $(1,0,0)$, $(0,2,0)$, $(0,0,3)$, $\left(\tfrac13,\tfrac23,1\right)$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Move from the origin along the normal: $t(6,3,2)$ with $49t=6$. The point is $\tfrac6{49}(6,3,2)$, at distance $\tfrac67$.
6. The parallelepiped's volume is 0. For the given points: $\overrightarrow{AD}=\left(-\tfrac23,\tfrac23,1\right)$, and its dot product with $(6,3,2)$ is $-4+2+2=0$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Find the equation of the plane passing through $M_0(1, -2, 3)$ and containing the line $\dfrac{x - 1}{2} = \dfrac{y + 1}{-1} = \dfrac{z - 2}{4}$.
8. Find the intersection of the line $\dfrac{x - 2}{1} = \dfrac{y + 1}{-2} = \dfrac{z - 1}{3}$ and the plane $2x + y - z + 3 = 0$.
9. Find the distance between the parallel planes $2x - 2y + z - 5 = 0$ and $2x - 2y + z + 7 = 0$.
10. Find the distance from $P(1, 2, -1)$ to the line $\mathbf{r}(t) = (0, 1, 2) + t(1, -1, 2)$.
11. Find the distance between the skew lines $d_1: \dfrac{x - 1}{2} = \dfrac{y}{1} = \dfrac{z + 1}{-1}$ and $d_2: \dfrac{x + 1}{1} = \dfrac{y - 2}{-1} = \dfrac{z}{2}$.
12. Find parametric equations for the orthogonal projection of the line $\dfrac{x - 1}{1} = \dfrac{y + 1}{2} = \dfrac{z}{1}$ onto the plane $x + y + z - 3 = 0$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Take $A(1, -1, 2)$ and $\mathbf{u} = (2, -1, 4)$ on the line; $\mathbf{n} = \mathbf{u}\times\vec{AM_0} = (3, -2, -2) \implies 3x - 2y - 2z - 1 = 0$.
8. Substituting $x = 2+t$, $y = -1-2t$, $z = 1+3t$ gives $5 - 3t = 0 \implies t = \frac{5}{3}$, point $\left(\frac{11}{3}, -\frac{13}{3}, 6\right)$.
9. $d = \frac{\lvert 7 - (-5)\rvert}{\sqrt{2^2 + (-2)^2 + 1^2}} = \frac{12}{3} = 4$.
10. With $A(0, 1, 2)$ and $\mathbf{u} = (1, -1, 2)$, $\vec{AP}\times\mathbf{u} = (-1, -5, -2) \implies d = \frac{\sqrt{30}}{\sqrt{6}} = \sqrt{5}$.
11. $\vec{A_1A_2} = (-2, 2, 1)$ and $\mathbf{u}_1\times\mathbf{u}_2 = (1, -5, -3) \implies d = \frac{\lvert (\mathbf{u}_1\times\mathbf{u}_2)\cdot\vec{A_1A_2}\rvert}{\lVert\mathbf{u}_1\times\mathbf{u}_2\rVert} = \frac{15}{\sqrt{35}} = \frac{3\sqrt{35}}{7}$.
12. The auxiliary plane containing the line and perpendicular to $x+y+z-3=0$ has normal $(1,2,1)\times(1,1,1) = (1, 0, -1)$ through $(1, -1, 0)$, giving $x - z - 1 = 0$. Intersecting the two planes yields $\mathbf{r}(t) = (1, 2, 0) + t(1, -2, 1)$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Line: $\mathbf r=\mathbf r_0+t\mathbf d$. Plane: $\mathbf n\cdot(\mathbf r-\mathbf r_0)=0$, i.e. $ax+by+cz=d$.
- The normal through three points: $\overrightarrow{AB}\times\overrightarrow{AC}$.
- Distance from a point to a plane: $\tfrac{\vert ax_1+by_1+cz_1-d\vert }{\sqrt{a^2+b^2+c^2}}$; between skew lines: $\tfrac{\vert (\mathbf b-\mathbf a)\cdot(\mathbf u\times\mathbf v)\vert }{\lVert\mathbf u\times\mathbf v\rVert}$.
- Applications: lighting in graphics, the SVM margin.
</div>
