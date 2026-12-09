---
layout: post
title: "Quadric surfaces"
chapter: '09'
order: 5
lang: en
categories:
- chapter09
lesson_type: required
excerpt: "Ellipsoids, elliptic and hyperbolic paraboloids, hyperboloids of one and two sheets, cones; identification by traces and completing the square; saddle points and parabolic dishes."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- identify the six kinds of quadric surface from their standard equations;
- sketch a surface by looking at its traces in planes parallel to the coordinate planes;
- bring an equation to standard form by completing the square;
- explain the saddle shape and the focusing property of a parabolic dish.

</div>

## Why this lesson

Quadric surfaces are the "second-degree graphs" of space, like parabolas, ellipses and hyperbolas in the plane. They are everywhere: satellite dishes, cooling towers, telescope mirrors. More importantly for calculus: near a critical point every smooth function of two variables looks like a paraboloid (an extremum) or a saddle, and chapter 12 uses this to classify extrema.

## The method of traces

![Quadric surfaces: elliptic paraboloid vs saddle]({{ site.baseurl }}/img/chapter09/09_05_quadric_surfaces.svg)
*Comparison of two classic quadric surfaces: elliptic paraboloid $z = x^2 + y^2$ (left) and hyperbolic paraboloid saddle $z = x^2 - y^2$ (right).*

To picture a surface $F(x,y,z)=0$, cut it with planes $z=k$ (then $x=k$, $y=k$) and identify the plane curves obtained. Stacking the traces gives the shape of the surface, much like a CT scanner.

## The six standard quadrics

<div class="content-box insight-box textbook-block" markdown="1">
**Identification table** (with $a,b,c>0$).

| Surface | Equation | Trace $z=k$ | Trace $x=k$ or $y=k$ |
|---|---|---|---|
| Ellipsoid | $\tfrac{x^2}{a^2}+\tfrac{y^2}{b^2}+\tfrac{z^2}{c^2}=1$ | ellipse (for $\vert k\vert<c$) | ellipse |
| Elliptic paraboloid | $z=\tfrac{x^2}{a^2}+\tfrac{y^2}{b^2}$ | ellipse ($k>0$) | parabola opening up |
| Hyperbolic paraboloid (saddle) | $z=\tfrac{x^2}{a^2}-\tfrac{y^2}{b^2}$ | hyperbola | parabolas, one up, one down |
| Hyperboloid of one sheet | $\tfrac{x^2}{a^2}+\tfrac{y^2}{b^2}-\tfrac{z^2}{c^2}=1$ | ellipse for every $k$ | hyperbola |
| Hyperboloid of two sheets | $\tfrac{z^2}{c^2}-\tfrac{x^2}{a^2}-\tfrac{y^2}{b^2}=1$ | ellipse for $\vert k\vert>c$, empty for $\vert k\vert<c$ | hyperbola |
| Cone | $\tfrac{z^2}{c^2}=\tfrac{x^2}{a^2}+\tfrac{y^2}{b^2}$ | ellipse ($k\ne0$), a point ($k=0$) | a pair of lines or a hyperbola |

The variable that appears to the first power (paraboloids) or with the odd sign (hyperboloids, cones) gives the axis of the surface.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (A hyperboloid of one sheet).** $x^2+y^2-z^2=1$. The trace $z=k$ is a circle of radius $\sqrt{1+k^2}$, smallest ($=1$) at the "waist" $z=0$ and widening as $\vert k\vert $ grows. The trace $x=0$ is the hyperbola $y^2-z^2=1$. The surface is a tube flaring at both ends, like a cooling tower.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Completing the square).** $x^2+2y^2+z^2-4x+4y=0$. Write $x^2-4x=(x-2)^2-4$ and $2y^2+4y=2(y+1)^2-2$:

$$(x-2)^2+2(y+1)^2+z^2=6\iff\frac{(x-2)^2}6+\frac{(y+1)^2}3+\frac{z^2}6=1 .$$

An ellipsoid with centre $(2,-1,0)$ and semi-axes $\sqrt6,\sqrt3,\sqrt6$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $4x^2-y^2+2z^2+4=0$, i.e. $\tfrac{y^2}4-x^2-\tfrac{z^2}2=1$: a hyperboloid of two sheets with axis $Oy$; it does not meet the planes $y=k$ for $\vert k\vert <2$.
</div>

## Two properties worth remembering

<div class="textbook-theorem" markdown="1">
**Theorem 1.** (a) The surface $z=xy$ is the hyperbolic paraboloid $z=\tfrac{u^2-v^2}2$ in the axes $u=\tfrac{x+y}{\sqrt2}$, $v=\tfrac{x-y}{\sqrt2}$ (rotated by $45^\circ$). (b) The hyperboloid of one sheet $x^2+y^2-z^2=1$ contains two families of lines: through each of its points pass two lines lying entirely on the surface.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (a) $u^2-v^2=\tfrac{(x+y)^2-(x-y)^2}2=2xy$, so $\tfrac{u^2-v^2}2=xy$. The change $(x,y)\mapsto(u,v)$ is a rotation, so it does not change the shape.

(b) For each angle $\alpha$, consider the line $\big(\cos\alpha-t\sin\alpha,\ \sin\alpha+t\cos\alpha,\ \pm t\big)$. Then $x^2+y^2=1+t^2$ (the cross terms cancel) and $z^2=t^2$, so $x^2+y^2-z^2=1$ for every $t$. As $\alpha$ varies, these lines (with the $+$ sign and with the $-$ sign) cover the surface.
</div>

Property (b) explains why cooling towers and some radio towers (such as the Shukhov tower) can be built from straight steel bars.

{% include interactive-frame.html path="interactives/chapter09/quadric-surfaces-en.html" title="Quadric surfaces and their traces" description="Pick a surface, drag a, b, c and the plane z = k." height="700px" %}

## Applications

**Machine learning: saddle points.** The function $f(x,y)=x^2-y^2$ has a saddle as its graph: at the origin the derivative in every direction is 0, yet the origin is not a minimum (the function decreases in the $y$ direction). In neural networks with many parameters, most points with zero gradient are saddle points rather than local minima. Noisy gradient descent (SGD) helps escape them.

**Engineering: parabolic dishes.** The paraboloid $z=\tfrac{x^2+y^2}{4f}$ reflects every ray parallel to its axis into the focus $(0,0,f)$. A dish 60 cm across and 6 cm deep: $6=\tfrac{30^2}{4f}$, so $f=37.5$ cm; the receiver sits 37.5 cm above the bottom of the dish. Car headlights use the reverse: a light source at the focus gives a parallel beam.

## Exercises

**Basic.**

1. Identify: $x^2+y^2=z$, $x^2+4y^2+9z^2=36$, $x^2-y^2-z^2=1$.
2. Identify $y^2+z^2=x^2$ and describe the traces $x=k$.

<details markdown="1">
<summary>Answers</summary>

1. A paraboloid of revolution; an ellipsoid with semi-axes $6,3,2$; a hyperboloid of two sheets with axis $Ox$.
2. A cone with axis $Ox$; the trace $x=k$ is a circle of radius $\vert k\vert $.

</details>

**Intermediate.**

3. Bring $x^2+y^2-z^2-2x+4y+5=0$ to standard form and identify it.
4. Find the intersection of the paraboloid $z=x^2+y^2$ with the plane $z=2x$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $(x-1)^2+(y+2)^2-z^2=0$: a cone with vertex $(1,-2,0)$ and axis parallel to $Oz$.
4. $x^2-2x+y^2=0$, i.e. $(x-1)^2+y^2=1$, on the plane $z=2x$: an ellipse (its projection on the $xy$-plane is a circle).
{: start="3"}

</details>

**Advanced.**

5. Show that the hyperbolic paraboloid $z=xy$ also contains two families of lines.
6. Show that a ray parallel to the $z$-axis hitting the parabola $z=\tfrac{x^2}{4f}$ reflects through the focus $(0,f)$. Hint: at the point $(x_0,z_0)$, compare the angles of the incoming ray and of the line to the focus with the normal.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. For fixed $x=a$, $z=ay$ is the line $(a,t,at)$; likewise $y=b$ gives $(t,b,bt)$.
6. The normal is proportional to $\left(-\tfrac{x_0}{2f},1\right)$. The distance from $(x_0,z_0)$ to the focus is $z_0+f$ (the distance to the directrix $z=-f$). So the triangle formed by the point, the focus and the foot on the directrix is isosceles, and the normal bisects it: the angle of incidence equals the angle of reflection.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Reduce $x^2 + 4y^2 - z^2 - 2x + 8y + 4 = 0$ to standard form and classify the quadric surface.
8. Reduce $4x^2 + y^2 + z^2 - 8x - 4z + 8 = 0$ to standard form and identify the geometric object.
9. Find the traces of $z = \dfrac{x^2}{4} - \dfrac{y^2}{9}$ in the planes $x = 0$, $y = 0$, $z = 1$, and $z = -1$.
10. Find the projection onto the $xy$-plane of the intersection curve of the paraboloid $z = x^2 + y^2$ and the plane $z = 2x + 4y - 1$.
11. Find two lines lying entirely on the hyperboloid of one sheet $\dfrac{x^2}{4} + \dfrac{y^2}{9} - z^2 = 1$ that pass through $(2, 0, 0)$.
12. Show that the saddle surface $z = x^2 - y^2$ contains two distinct lines passing through $(1, 1, 0)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $(x - 1)^2 + 4(y + 1)^2 - z^2 = 1$: hyperboloid of one sheet centered at $(1, -1, 0)$ with axis parallel to the $z$-axis.
8. $4(x - 1)^2 + y^2 + (z - 2)^2 = 0$: degenerate ellipsoid consisting of the single point $(1, 0, 2)$.
9. $x = 0$: parabola $z = -\frac{y^2}{9}$; $y = 0$: parabola $z = \frac{x^2}{4}$; $z = 1$: hyperbola $\frac{x^2}{4} - \frac{y^2}{9} = 1$; $z = -1$: hyperbola $\frac{y^2}{9} - \frac{x^2}{4} = 1$ (hyperbolic paraboloid).
10. Eliminating $z$: $(x - 1)^2 + (y - 2)^2 = 4$, a circle centered at $(1, 2)$ of radius $2$.
11. Factor as $\left(\frac{x}{2} - z\right)\left(\frac{x}{2} + z\right) = \left(1 - \frac{y}{3}\right)\left(1 + \frac{y}{3}\right)$. The two lines through $(2, 0, 0)$ are $\mathbf{r}_1(t) = (2, 3t, t)$ and $\mathbf{r}_2(t) = (2, 3t, -t)$.
12. Write $z = (x - y)(x + y)$. Through $(1, 1, 0)$ lie $\mathbf{r}_1(t) = (t, t, 0)$ (from $x-y=0, z=0$) and $\mathbf{r}_2(t) = (1+t, 1-t, 4t)$ (from $x+y=2, z=2(x-y)$).
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Six quadric surfaces: ellipsoid, elliptic paraboloid, hyperbolic paraboloid, hyperboloids of one and two sheets, cone.
- Identify them with traces $z=k$, $x=k$, $y=k$ and complete the square to find the centre.
- $z=xy$ is a saddle rotated by $45^\circ$; the hyperboloid of one sheet contains two families of lines.
- Applications: saddle points in machine learning, the focus of a parabolic dish.
</div>
