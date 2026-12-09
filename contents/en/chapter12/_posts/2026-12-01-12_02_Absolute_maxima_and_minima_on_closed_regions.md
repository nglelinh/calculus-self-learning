---
layout: post
title: "Absolute maxima and minima on closed regions"
chapter: '12'
order: 2
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "The extreme value theorem on closed bounded sets with proof, the procedure of interior critical points and the boundary; temperature on a metal disc and the open box of least surface area."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state and prove the extreme value theorem for functions of two variables;
- find absolute maxima and minima on a closed bounded region by examining the interior and the boundary;
- solve practical problems on regions that are not closed, with an extra argument.

</div>

## Why this lesson

Lesson 12_01 finds *local* extrema. In practice we need the *absolute* maximum and minimum on a region: the hottest point of a metal plate, the lowest cost within technical limits. These can lie on the boundary, where $\nabla f$ need not vanish.

## The extreme value theorem

![Global extrema on closed domain]({{ site.baseurl }}/img/chapter12/12_02_global_extrema_domain.svg)
*Finding global extrema on a closed domain $D$ requires checking interior critical points ($\nabla f = 0$) and the boundary $\partial D$.*

A set $D\subset\mathbb R^2$ is **closed** if it contains all its boundary points, and **bounded** if it lies inside some disc.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Extreme value theorem).** A function $f$ continuous on a closed, bounded set $D$ attains a maximum and a minimum on $D$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** We use the two-dimensional Bolzano–Weierstrass theorem: every bounded sequence in $\mathbb R^2$ has a convergent subsequence (take a subsequence converging in the $x$ coordinate, then a further subsequence converging in $y$, as in lesson 01_06).

*$f$ is bounded above.* Otherwise there are $p_n\in D$ with $f(p_n)>n$. A subsequence $p_{n_k}\to p$, and $p\in D$ because $D$ is closed. By continuity $f(p_{n_k})\to f(p)$, which is finite: a contradiction.

*The maximum is attained.* Let $M=\sup_Df$ and choose $p_n\in D$ with $f(p_n)>M-1/n$. A subsequence converges to some $p\in D$, and $f(p)=\lim f(p_{n_k})=M$. For the minimum, apply this to $-f$.
</div>

**Procedure.** (1) Find the critical points inside $D$ and evaluate $f$ there. (2) Find the maximum and minimum of $f$ on the boundary (usually by parametrising the boundary as a one-variable problem). (3) Compare all the values.

<div class="textbook-example" markdown="1">
**Example 1.** $f=x^2-2xy+2y$ on the rectangle $[0,3]\times[0,2]$.

- Interior: $\nabla f=(2x-2y,\,-2x+2)=0$ gives $(1,1)$, $f=1$.
- $y=0$: $f=x^2\in[0,9]$. $x=3$: $f=9-4y\in[1,9]$. $y=2$: $f=(x-2)^2\in[0,4]$. $x=0$: $f=2y\in[0,4]$.

The maximum $9$ is at $(3,0)$ and the minimum $0$ at $(0,0)$ and $(2,2)$, all on the boundary.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $f=x^2+y^2-2x$ on the disc $x^2+y^2\le4$. Interior: $(1,0)$, $f=-1$. On the boundary $x^2+y^2=4$: $f=4-2x$ with $x\in[-2,2]$, from $0$ to $8$. Maximum $8$ at $(-2,0)$, minimum $-1$ at $(1,0)$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Temperature on a disc).** $T=x^2+2y^2-x$ on $x^2+y^2\le1$.

- Interior: $(1/2,0)$, $T=-1/4$.
- Boundary: $y^2=1-x^2$, $T=2-x^2-x$ for $x\in[-1,1]$; the derivative $-2x-1$ vanishes at $x=-1/2$, $T=9/4$; the endpoints give $T(1)=0$, $T(-1)=2$.

The hottest value $9/4$ is at $(-1/2,\pm\sqrt3/2)$, the coldest $-1/4$ at $(1/2,0)$.
</div>

## Application: an open box

What is the least material $S=xy+2xz+2yz$ for an open-top rectangular box of volume $32$? Substituting $z=32/(xy)$: $S=xy+\dfrac{64}{y}+\dfrac{64}{x}$ for $x,y>0$. $\nabla S=0$ gives $y=64/x^2$ and $x=64/y^2$, so $x=y=4$, $z=2$, $S=48$.

The region $x,y>0$ is not closed, so an extra argument is needed: as $x$ or $y$ tends to $0$ or $\infty$, $S\to\infty$ (if $x\to0$ then $64/x\to\infty$; if $x\to\infty$ then $xy$ or $64/y$ is large). So the minimum is attained on a closed bounded set such as $[\varepsilon,R]^2$, at the only critical point.

## Exercises

**Basic.**

1. Find the maximum and minimum of $f=x+y$ on the square $[0,1]^2$.
2. Find the maximum and minimum of $f=xy$ on the disc $x^2+y^2\le2$.

<details markdown="1">
<summary>Answers</summary>

1. There are no critical points; the maximum $2$ is at $(1,1)$ and the minimum $0$ at $(0,0)$.
2. Interior: $(0,0)$, $f=0$. Boundary $x=\sqrt2\cos t$, $y=\sqrt2\sin t$: $f=\sin2t$. Maximum $1$ at $\pm(1,1)$, minimum $-1$ at $\pm(1,-1)$.

</details>

**Intermediate.**

3. $f=x^2+y^2-x-y$ on the triangle $x,y\ge0$, $x+y\le2$.
4. Show that among closed rectangular boxes of fixed volume $V$, the cube has the least surface area.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Interior $(1/2,1/2)$, $f=-1/2$. Edge $y=0$: $x^2-x\in[-1/4,2]$; edge $x=0$ likewise; edge $x+y=2$: $2(x-1)^2\in[0,2]$. Maximum $2$ at $(2,0)$ and $(0,2)$; minimum $-1/2$.
4. $S=2(xy+V/x+V/y)$; $\nabla S=0$ gives $x=y=V^{1/3}$ and $z=V^{1/3}$; argue at the boundary as for the open box.
{: start="3"}

</details>

**Advanced.**

5. Give a continuous function on the open disc $x^2+y^2<1$ with no maximum, and a continuous function on an unbounded closed set with no minimum.
6. Prove: if $f$ is continuous on $\mathbb R^2$ and $f(p)\to+\infty$ as $\lVert p\rVert\to\infty$, then $f$ attains a minimum.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $f=x$ on the open disc (it approaches 1 but never reaches it); $f=e^{-x}$ on the half-plane $x\ge0$ (it approaches 0 but never reaches it).
6. Choose $R$ with $f>f(0)$ for $\lVert p\rVert>R$. On the closed disc of radius $R$, $f$ attains a minimum (theorem 1); that value is $\le f(0)$, so it is the minimum on the whole plane.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Find the absolute maximum and minimum of $f(x,y)=x^2+2y^2-2x$ on the closed disc $x^2+y^2\le4$.
8. Find the absolute maximum and minimum of $f(x,y)=x^3+y^3-3xy$ on the square $[0,2]^2$.
9. Find the absolute maximum and minimum of $f(x,y)=xy(1-x-y)$ on the closed triangle $x\ge0$, $y\ge0$, $x+y\le1$.
10. Among all rectangular boxes in the first octant with three faces on the coordinate planes and one vertex on the plane $\dfrac xa+\dfrac yb+\dfrac zc=1$ ($a,b,c>0$), find the maximum volume.
11. Find the shortest distance from the point $(0,0,c)$ to the paraboloid $z=x^2+y^2$ in terms of $c\in\mathbb R$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. Interior: $(1,0)$, $f=-1$. Boundary $y^2=4-x^2$: $f=-x^2-2x+8$ for $x\in[-2,2]$, peaking at $x=-1$ ($y=\pm\sqrt3$). Max $9$ at $(-1,\pm\sqrt3)$; min $-1$ at $(1,0)$.
8. Interior critical point: $(1,1)$, $f=-1$. Edges $x=0$ or $y=0$: $f\in[0,8]$; edges $x=2$ or $y=2$: $f=t^3-6t+8$ has a minimum at $t=\sqrt2$ ($8-4\sqrt2>0$) and $f(2,2)=4$. Max $8$ at $(2,0)$ and $(0,2)$; min $-1$ at $(1,1)$.
9. On all three edges of the triangle, $f=0$. Interior: $f_x=y(1-2x-y)=0$, $f_y=x(1-x-2y)=0$ gives $(1/3,1/3)$ with $f=1/27$. Thus max is $1/27$ and min is $0$.
10. Maximize $V=xyz$ with $z=c(1-x/a-y/b)$ over $x,y\ge0$, $x/a+y/b\le1$. On the boundary $V=0$; interior critical point $x=a/3$, $y=b/3$, $z=c/3$ gives $V_{\max}=\dfrac{abc}{27}$.
11. Squared distance is $D(r)=r^2+(r^2-c)^2$ with $r^2=x^2+y^2\ge0$. If $c\le\tfrac12$, the minimum is at $r=0$ with distance $\lvert c\rvert$; if $c>\tfrac12$, it is at $r^2=c-\tfrac12$ with distance $\sqrt{c-\tfrac14}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A continuous function on a closed, bounded set always attains a maximum and a minimum.
- Procedure: interior critical points, extrema on the boundary, compare.
- Absolute extrema often lie on the boundary, where $\nabla f\ne0$.
- Regions that are not closed: check the behaviour towards the boundary or infinity.
</div>
