---
layout: post
title: "Several constraints and the meaning of the multipliers"
chapter: '12'
order: 5
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "The Lagrange condition with two constraints, a proof of the envelope theorem: the multiplier is the rate of change of the optimal value with the constraint; shadow prices in economics, constraint forces in mechanics, and a first look at KKT."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- solve extremum problems with two constraints using $\nabla f=\lambda\nabla g+\mu\nabla h$;
- prove $\lambda=dM/dc$, where $M(c)$ is the optimal value;
- interpret a multiplier as a shadow price (economics) and a constraint force (mechanics).

</div>

## Why this lesson

Lesson 12_03 treated $\lambda$ as an auxiliary unknown. In fact it carries valuable information: if the constraint is relaxed by one unit, how much does the optimal value increase? In economics this is the shadow price of a resource; in optimisation it leads to duality and the KKT conditions.

## Two constraints

![Multiple constraints Lagrange condition]({{ site.baseurl }}/img/chapter12/12_05_multiple_constraints.svg)
*With two constraints $g_1 = 0, g_2 = 0$, optimality requires $\nabla f \in \operatorname{span}(\nabla g_1, \nabla g_2)$.*

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Suppose $f$, $g$, $h$ (three variables) have continuous partial derivatives, $f$ has a local extremum on the set $\lbrace g=c_1,\ h=c_2\rbrace$ at $a$, and $\nabla g(a)$, $\nabla h(a)$ are not parallel. Then there are $\lambda$, $\mu$ with

$$\nabla f(a)=\lambda\nabla g(a)+\mu\nabla h(a).$$

</div>

<div class="textbook-proof" markdown="1">
**Proof (sketch).** When the two gradients are not parallel, the implicit function theorem for systems (lesson 11_03) shows that near $a$ the constraint set is a differentiable curve $r(t)$, $r(0)=a$, with tangent vector $T=r\'(0)\ne0$. As in lesson 12_03, $\nabla f(a)\cdot T=0$, and from $g(r(t))=c_1$, $h(r(t))=c_2$: $\nabla g(a)\cdot T=\nabla h(a)\cdot T=0$. The vectors perpendicular to $T$ in $\mathbb R^3$ form a plane; $\nabla g(a)$ and $\nabla h(a)$ are independent, so they span that plane, and $\nabla f(a)$ lies in it.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Find the maximum of $f=x+2y+3z$ on the intersection of the plane $x-y+z=1$ and the cylinder $x^2+y^2=1$ (an ellipse, closed and bounded).

The system is $(1,2,3)=\lambda(1,-1,1)+\mu(2x,2y,0)$. The $z$ component gives $\lambda=3$. Then $2\mu x=-2$ and $2\mu y=5$, so $x=-1/\mu$, $y=5/(2\mu)$. From $x^2+y^2=1$: $\mu=\pm\sqrt{29}/2$. Substituting $z=1-x+y$: $f=3-2x+5y=3\pm\sqrt{29}$. Maximum $3+\sqrt{29}\approx8.385$, minimum $3-\sqrt{29}$.
</div>

## The meaning of the multiplier

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Envelope theorem).** Let $x^*(c)$ be the optimal point of $f$ on $g=c$ with multiplier $\lambda(c)$, and $M(c)=f(x^*(c))$. If $x^*(c)$ is differentiable in $c$, then

$$M'(c)=\lambda(c).$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the chain rule, $M\'(c)=\nabla f(x^*)\cdot\dfrac{dx^*}{dc}=\lambda\,\nabla g(x^*)\cdot\dfrac{dx^*}{dc}$. On the other hand $g(x^*(c))=c$ for all $c$; differentiating gives $\nabla g(x^*)\cdot\dfrac{dx^*}{dc}=1$. So $M\'(c)=\lambda$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Shadow price).** In example 3 of lesson 12_03, $U=\sqrt{xy}$ with budget $2x+3y=B$. The solution $x=B/4$, $y=B/6$ gives $M(B)=B/\sqrt{24}$ and $M\'(B)=1/\sqrt{24}\approx0.204$, exactly the $\lambda$ found there. One extra unit of money raises the maximum utility by about $0.204$: the **marginal utility of income**.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** Maximise $xy$ subject to $x+y=c$: $y=\lambda$, $x=\lambda$, so $x=y=c/2$ and $\lambda=c/2$. The optimal value $M(c)=c^2/4$ has $M\'(c)=c/2=\lambda$.
</div>

## Applications

**Economics.** In maximising profit with limited resources (machine hours, raw materials), the multiplier of each constraint is the marginal value of that resource: the most it is worth paying for one more unit.

**Mechanics.** A bead slides without friction on a wire $g=c$. Its equation of motion is $m\ddot x=-\nabla V+\lambda\nabla g$; the term $\lambda\nabla g$ is the reaction force of the wire, perpendicular to the wire, and $\lambda$ measures its size.

**Optimisation (a first look at KKT).** With an inequality constraint $g\le c$ when maximising $f$: either the constraint is slack and $\nabla f=0$, or it is active and $\nabla f=\lambda\nabla g$ with $\lambda\ge0$ (relaxing $c$ cannot decrease the optimal value). These are the Karush–Kuhn–Tucker conditions, the core of the Optimisation course.

## Exercises

**Basic.**

1. Find the minimum of $x^2+y^2+z^2$ subject to $x+y=2$ and $y+z=2$.
2. Minimise $x^2+y^2$ subject to $x+y=c$. Check that $M\'(c)=\lambda$.

<details markdown="1">
<summary>Answers</summary>

1. $2x=\lambda$, $2y=\lambda+\mu$, $2z=\mu$ give $y=x+z$; solving, $x=z=2/3$, $y=4/3$, value $8/3$.
2. $x=y=c/2$, $\lambda=c$, $M=c^2/2$, $M\'=c=\lambda$.

</details>

**Intermediate.**

3. Find the point closest to the origin on the intersection of $x+y+z=1$ and $x-y=0$.
4. In example 1, replace $x-y+z=1$ by $x-y+z=1+\varepsilon$. By about how much does the maximum change?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\nabla f=(2x,2y,2z)=\lambda(1,1,1)+\mu(1,-1,0)$; $x=y$ forces $\mu=0$, so $x=y=z=1/3$, squared distance $1/3$.
4. The multiplier of the plane constraint is $\lambda=3$, so the maximum grows by about $3\varepsilon$ (check: $f=3(1+\varepsilon)-2x+5y$).
{: start="3"}

</details>

**Advanced.**

5. Extend theorem 2 to two constraints: $\partial M/\partial c_1=\lambda$, $\partial M/\partial c_2=\mu$.
6. Maximise $f=x+y$ subject to $x^2+y^2\le1$, and subject to $x^2+y^2\le r^2$. Check that $\lambda\ge0$ and $\lambda=dM/d(r^2)$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. As in the proof of theorem 2: $\nabla g\cdot\partial x^*/\partial c_1=1$ and $\nabla h\cdot\partial x^*/\partial c_1=0$.
6. The constraint is active, $x=y=r/\sqrt2$, $M=r\sqrt2$; $1=2\lambda x$ gives $\lambda=\tfrac1{r\sqrt2}>0$. With $s=r^2$: $M=\sqrt{2s}$, $dM/ds=\tfrac1{\sqrt{2s}}=\lambda$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Find the minimum of $f(x,y,z)=x^2+y^2+z^2$ subject to $x+y+z=3$ and $x-y+2z=2$.
8. Find the maximum and minimum of $f(x,y,z)=x+y+z$ on the intersection of the cylinder $x^2+y^2=2$ and the plane $x+z=1$.
9. Find the maximum and minimum of $f(x,y,z)=x+2y+3z$ on the circle formed by intersecting the sphere $x^2+y^2+z^2=14$ and the plane $x+y+z=0$.
10. Minimize $f(x,y)=(x-3)^2+(y-4)^2$ subject to $x^2+y^2\le c^2$ ($c>0$). Find the minimum value $M(c)$ and the multiplier $\lambda(c)$, and verify $\lambda=-\dfrac{dM}{d(c^2)}$.
11. Give a concrete example with two constraints $g(x,y)=0$, $h(x,y)=0$ where $\nabla g$ and $\nabla h$ are linearly dependent at a constrained extremum and $\nabla f=\lambda\nabla g+\mu\nabla h$ fails.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $2x=\lambda+\mu$, $2y=\lambda-\mu$, $2z=\lambda+2\mu$. Solving with the constraints yields $x=y=z=1$ ($\lambda=2,\mu=0$) and $f_{\min}=3$.
8. $(1,1,1)=\lambda(2x,2y,0)+\mu(1,0,1)\Rightarrow \mu=1$, $2\lambda x=0$, $2\lambda y=1$. Hence $x=0$, $y=\pm\sqrt2$, $z=1$; max $1+\sqrt2$, min $1-\sqrt2$.
9. $(1,2,3)=\lambda(2x,2y,2z)+\mu(1,1,1)$. Adding the three components and using $x+y+z=0$ gives $\mu=2$, so $2\lambda(x,y,z)=(-1,0,1)$. With $x^2+y^2+z^2=14$, we get $(\mp\sqrt7,0,\pm\sqrt7)$, max $2\sqrt7$, min $-2\sqrt7$.
10. For $c\ge5$, the unconstrained optimum $(3,4)$ is feasible, so $M(c)=0$, $\lambda=0$. For $0<c<5$, the constraint is active at $(\tfrac{3c}5,\tfrac{4c}5)$ with $M(c)=(5-c)^2$ and $\lambda=\tfrac{5-c}c=-\tfrac{1}{2c}M'(c)=-\tfrac{dM}{d(c^2)}$.
11. Minimize $f(x,y)=x$ subject to $g(x,y)=y=0$ and $h(x,y)=y-x^2=0$: the feasible set is the single point $(0,0)$, yet $\nabla f(0,0)=(1,0)$ is not a linear combination of $\nabla g(0,0)=(0,1)$ and $\nabla h(0,0)=(0,1)$.
{: start="7"}

</details>

## Demidovich Problem Set (Chapter 12)

Ten Unconstrained & Constrained Extrema problems from Demidovich (Ch. 6, Sec. 11):

1. Find the extrema of $z = x^2 + xy + y^2 - 2x - y$.
2. Classify all critical points of $z = x^3 + y^3 - 3xy$.
3. Find and classify the critical point of $z = x^2 - y^2 + 4x$.
4. Find the global max and min of $z = x^2 - y^2$ on $x^2 + y^2 \le 1$.
5. Find the global max and min of $z = xy$ on $[0, 2] \times [0, 2]$.
6. Use Lagrange multipliers to optimize $z = x + y$ subject to $x^2 + y^2 = 2$.
7. Find the shortest distance from the origin to $3x + 4y = 25$.
8. Maximize $u = xyz$ subject to $x + y + z = 12$ ($x, y, z > 0$).
9. Find the point on $z = xy + 1$ closest to the origin.
10. Fit $y = ax + b$ by least squares to $(0, 1), (1, 2), (2, 4)$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 12)</summary>

1. Local min $-1$ at $(1, 0)$.
2. Saddle at $(0, 0)$; local min $-1$ at $(1, 1)$.
3. Saddle at $(-2, 0)$.
4. Max $1$, min $-1$.
5. Max $4$, min $0$.
6. Max $2$ at $(1, 1)$, min $-2$ at $(-1, -1)$.
7. $5$.
8. $64$ at $(4, 4, 4)$.
9. $(0, 0, 1)$.
10. $y = \tfrac{3}{2}x + \tfrac{5}{6}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Two constraints: $\nabla f=\lambda\nabla g+\mu\nabla h$ when the two gradients are independent.
- Envelope theorem: a multiplier is the derivative of the optimal value with respect to the constraint level.
- Shadow prices (economics), reaction forces (mechanics).
- Inequality constraints lead to the KKT conditions with $\lambda\ge0$.
</div>
