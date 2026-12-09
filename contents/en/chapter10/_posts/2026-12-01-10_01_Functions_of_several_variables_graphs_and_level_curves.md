---
layout: post
title: "Functions of several variables, graphs and level curves"
chapter: '10'
order: 1
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "Functions of two and three variables, domains, surface graphs, level curves and level surfaces; reading contour maps; the Cobb–Douglas production function and loss landscapes."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- find the domain of a function of two or three variables;
- relate the graph $z=f(x,y)$ to the contour map $f(x,y)=c$;
- sketch level curves of simple functions and read steepness from their spacing;
- recognise the level surfaces of a function of three variables.

</div>

## Why this lesson

Most real quantities depend on several variables: temperature depends on position and time, output on capital and labour, the loss of a neural network on millions of parameters. Before differentiating, we need a way to **see** these functions. A topographic map with its contour lines is the best visual tool.

## Functions of several variables

![Level curves (contours) of f(x, y) = x^2 + 2y^2]({{ site.baseurl }}/img/chapter10/10_01_level_curves_contours.svg)
*Level curves $x^2 + 2y^2 = c$ form concentric ellipses; closer contours indicate steeper slopes.*

<div class="textbook-definition" markdown="1">
**Definition.** A **function of two variables** $f:D\to\mathbb R$ with $D\subset\mathbb R^2$ assigns a number $f(x,y)$ to each point $(x,y)\in D$. $D$ is the **domain**. The **graph** of $f$ is the surface $\lbrace (x,y,z):z=f(x,y)\rbrace $ in $\mathbb R^3$. The **level curve** for the value $c$ is the set $\lbrace (x,y):f(x,y)=c\rbrace $ in the plane.
</div>

A level curve is the projection onto the $xy$-plane of the intersection of the graph with the horizontal plane $z=c$, exactly the method of traces of lesson 09_05.

<div class="textbook-example" markdown="1">
**Example 1.** $f(x,y)=\sqrt{9-x^2-y^2}$: the domain is the disc $x^2+y^2\le9$; the graph is the upper half of the sphere of radius 3; the level curve $f=c$ ($0\le c\le3$) is the circle of radius $\sqrt{9-c^2}$. The circles crowd together near the edge, where the sphere is steep.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $f(x,y)=100-x^2-2y^2$ (a "hill"): the level curve $f=c$ is the ellipse $x^2+2y^2=100-c$, with the summit at the origin at height 100. $g(x,y)=x^2-y^2$ (a saddle): the level curves are the hyperbolas $x^2-y^2=c$, and for $c=0$ the pair of lines $y=\pm x$ crossing at the saddle point.
</div>

## Reading a contour map

On a map with level curves equally spaced in value ($c,c+h,c+2h,\dots$), the **closer** the curves, the **steeper** the function. Two level curves for different values never cross (each point has only one value of $f$).

<div class="textbook-theorem" markdown="1">
**Proposition 1.** For a linear function $f(x,y)=ax+by$ ($a,b$ not both 0), the level curves are parallel lines perpendicular to the vector $(a,b)$, and the level curves $f=c$ and $f=c+1$ are $\dfrac1{\sqrt{a^2+b^2}}$ apart.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The line $ax+by=c$ has normal $(a,b)$. Take a point $P$ on $f=c$; by the distance formula (lesson 09_02, in the plane), the distance from $P$ to the line $ax+by=c+1$ is $\tfrac{\vert ax_P+by_P-(c+1)\vert }{\sqrt{a^2+b^2}}=\tfrac{1}{\sqrt{a^2+b^2}}$.
</div>

So the function increases fastest in the direction $(a,b)$, at the rate $\sqrt{a^2+b^2}$ per unit length. Chapter 11 shows that for any function this direction is the **gradient**, always perpendicular to the level curve.

{% include interactive-frame.html path="interactives/chapter10/level-curves-en.html" title="Graphs and level curves" description="The surface z = f(x, y), the plane z = c and the matching level curves." height="700px" %}

## Functions of three variables and level surfaces

For $f(x,y,z)$ the graph lives in $\mathbb R^4$ and cannot be drawn, but the **level surfaces** $f(x,y,z)=c$ can. For example $f=x^2+y^2+z^2$ has spheres as level surfaces; $f=x^2+y^2-z^2$ has hyperboloids of one sheet ($c>0$), a cone ($c=0$) and hyperboloids of two sheets ($c<0$).

<div class="textbook-example" markdown="1">
**Example 3.** The temperature around a point heat source at the origin: $T(x,y,z)=\dfrac{100}{1+x^2+y^2+z^2}$. The isothermal surface $T=20$ is the sphere $x^2+y^2+z^2=4$ of radius 2.
</div>

## Short video

{% include reel.html src="surface-and-level-curves.mp4" caption="The surface z = f(x, y) sliced by horizontal planes, level curves stamped onto a map; the camera rises to a top view, then a saddle; a cone with equally spaced circles (constant slope), a tilted plane whose level curves are parallel lines, an egg-crate surface with many peaks, pits and saddles, and the steepest-ascent direction always perpendicular to the level curve (silent video, about 3 minutes 6 seconds)." %}

## Applications

**Economics: the Cobb–Douglas production function.** Output $Q(K,L)=AK^\alpha L^{1-\alpha}$ with capital $K$, labour $L$ and $0<\alpha<1$. The level curves $Q=c$ are called **isoquants**: all combinations of capital and labour giving the same output. With $A=1$ and $\alpha=0.3$: $Q(8,27)\approx18.74$ and $Q(16,54)\approx37.49$, twice as much: doubling both inputs doubles output (constant returns to scale), because $Q(tK,tL)=t^\alpha t^{1-\alpha}Q=tQ$.

**Machine learning: loss landscapes.** For linear regression with two parameters, the squared loss $L(w,b)=\tfrac1n\sum(wx_i+b-y_i)^2$ is a quadratic polynomial in $(w,b)$; its level curves are concentric ellipses around the optimum. The flatter the ellipses, the more gradient descent zigzags. Drawing the level curves is the quickest way to see why data should be normalised.

## Exercises

**Basic.**

1. Find the domains of $f(x,y)=\ln(x-y)$ and $g(x,y)=\dfrac1{\sqrt{1-x^2-y^2}}$.
2. Describe the level curves of $f(x,y)=y-x^2$ and $f(x,y)=xy$.

<details markdown="1">
<summary>Answers</summary>

1. The half-plane $y<x$; the open disc $x^2+y^2<1$.
2. The parabolas $y=x^2+c$; the hyperbolas $xy=c$ (for $c=0$, the two axes).

</details>

**Intermediate.**

3. Sketch the level curves $c=1,2,3$ of $f(x,y)=\vert x\vert +\vert y\vert $. What does the graph look like?
4. For $Q=K^{0.3}L^{0.7}$, write the isoquant $Q=10$ as $K$ in terms of $L$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Squares rotated by $45^\circ$ with vertices $(\pm c,0)$, $(0,\pm c)$. The graph is an inverted square pyramid (apex at the origin).
4. $K=10^{1/0.3}L^{-7/3}\approx2154\,L^{-7/3}$.
{: start="3"}

</details>

**Advanced.**

5. Show that if $f(tx,ty)=f(x,y)$ for all $t>0$ (homogeneous of degree 0), every level curve is a union of rays from the origin.
6. Describe the level surfaces of $f(x,y,z)=z-x^2-y^2$ and of $f(x,y,z)=\dfrac{x^2+y^2}{z^2}$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. If $f(x_0,y_0)=c$ then $f(tx_0,ty_0)=c$ for all $t>0$: the whole ray through $(x_0,y_0)$ lies on the level curve.
6. The paraboloids $z=x^2+y^2+c$ (translated along $Oz$). The cones $x^2+y^2=cz^2$ (vertex removed) for $c>0$; for $c=0$, the $z$-axis without the origin.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Find and describe geometrically the domain of $f(x, y) = \sqrt{4 - x^2 - y^2} + \ln(x^2 + y^2 - 1)$.
8. Find the domains of $f(x, y) = \arcsin\!\left(\dfrac{y}{x}\right)$ and $g(x, y) = \ln(y - x^2)$.
9. Describe the level curves $f(x, y) = c$ of $f(x, y) = \dfrac{x}{x^2 + y^2}$ for $c = 0$ and $c \ne 0$.
10. Describe the level surfaces $f(x, y, z) = c$ of $f(x, y, z) = x^2 + y^2 - z^2$ for $c > 0$, $c = 0$, and $c < 0$.
11. Find $f(x, y)$ given that $f\!\left(\dfrac{x}{y},\, y - x\right) = x^2 - y^2$ ($y \ne 0$, $x \ne y$).
12. Describe the level curves $f(x, y) = c$ ($c \ge 0$) of $f(x, y) = \min(\lvert x\rvert, \lvert y\rvert)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $1 < x^2 + y^2 \le 4$: the annulus centered at the origin with inner radius $1$ (excluded) and outer radius $2$ (included).
8. For $f$: $x \ne 0$ and $\lvert y\rvert \le \lvert x\rvert$ (the two sectors between $y = \pm x$, excluding $(0, 0)$). For $g$: $y > x^2$ (the region strictly above the parabola $y = x^2$).
9. For $c = 0$: the $y$-axis $x = 0$ minus $(0, 0)$. For $c \ne 0$: $\left(x - \frac{1}{2c}\right)^2 + y^2 = \frac{1}{4c^2}$, circles tangent to the $y$-axis at $(0, 0)$ (minus the origin).
10. $c > 0$: hyperboloid of one sheet; $c = 0$: circular cone; $c < 0$: hyperboloid of two sheets.
11. Set $u = \frac{x}{y}$, $v = y - x \implies y = \frac{v}{1-u}$, $x = \frac{uv}{1-u}$. Then $x^2 - y^2 = -v\cdot\frac{v(1+u)}{1-u} = \frac{v^2(u+1)}{u-1}$, so $f(x, y) = \frac{y^2(x+1)}{x-1}$.
12. For $c = 0$: the union of the two coordinate axes. For $c > 0$: four right-angle corners opening outward from $(\pm c, \pm c)$ ($\lvert x\rvert = c, \lvert y\rvert \ge c$ and $\lvert y\rvert = c, \lvert x\rvert \ge c$).
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A function of two variables has a surface $z=f(x,y)$ as its graph; the level curve $f=c$ is a horizontal slice projected down.
- With level curves equally spaced in value, closer means steeper; they never cross.
- A linear function $ax+by$: parallel level lines perpendicular to $(a,b)$, $\tfrac1{\sqrt{a^2+b^2}}$ apart.
- Functions of three variables are pictured with level surfaces; examples are isoquants, isotherms and loss landscapes.
</div>
