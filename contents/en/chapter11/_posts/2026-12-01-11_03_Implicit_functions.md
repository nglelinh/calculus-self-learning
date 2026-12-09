---
layout: post
title: "Implicit functions"
chapter: '11'
order: 3
lang: en
categories:
- chapter11
lesson_type: required
excerpt: "The implicit function theorem for F(x,y)=0 with proof, the formula y'=-F_x/F_y, implicit functions of three variables and systems with the Jacobian; the marginal rate of substitution (economics) and the cyclic relation in thermodynamics."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state and prove the implicit function theorem for an equation $F(x,y)=0$;
- compute $y\'$, $z_x$, $z_y$ of an implicit function without solving the equation;
- recognise the nonzero-Jacobian condition for systems.

</div>

## Why this lesson

Many relations come as equations rather than formulas: the circle $x^2+y^2=25$, an indifference curve $U(x,y)=c$, the equation of state $PV=nRT$. We often cannot (or need not) solve for $y$ in terms of $x$, but we still want the slope. In lesson 02_03 we differentiated implicitly by hand; this lesson explains when that is valid.

## The implicit function theorem

![Implicit function theorem geometry]({{ site.baseurl }}/img/chapter11/11_03_implicit_function.svg)
*Along $F(x, y) = 0$, the tangent is orthogonal to $\nabla F = (F_x, F_y)$, yielding $\frac{dy}{dx} = -\frac{F_x}{F_y}$.*

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Implicit functions).** Suppose $F$ has continuous partial derivatives near $(a,b)$, $F(a,b)=0$ and $F_y(a,b)\ne0$. Then there are intervals $I\ni a$, $J\ni b$ such that for each $x\in I$ there is exactly one $y=g(x)\in J$ with $F(x,g(x))=0$. Moreover $g$ is differentiable and

$$g'(x)=-\frac{F_x(x,g(x))}{F_y(x,g(x))}.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Assume $F_y(a,b)>0$ (the negative case is similar). Since $F_y$ is continuous, there is $\delta>0$ with $F_y>0$ on the square $\lvert x-a\rvert\le\delta$, $\lvert y-b\rvert\le\delta$.

*Existence and uniqueness.* The function $y\mapsto F(a,y)$ is strictly increasing and $F(a,b)=0$, so $F(a,b-\delta)<0<F(a,b+\delta)$. Since $F$ is continuous, there is $\eta\in(0,\delta]$ such that $F(x,b-\delta)<0<F(x,b+\delta)$ still holds for $\lvert x-a\rvert<\eta$. For each such $x$, $y\mapsto F(x,y)$ is continuous, strictly increasing on $[b-\delta,b+\delta]$ and changes sign, so by the intermediate value theorem it has exactly one root $y=g(x)$. Take $I=(a-\eta,a+\eta)$ and $J=(b-\delta,b+\delta)$. Running the argument with arbitrarily small $\delta$ shows that $g$ is continuous at $a$, and the same holds at the other points of $I$.

*Derivative.* For $x$, $x+h\in I$ let $k=g(x+h)-g(x)$. Apply the mean value theorem to $t\mapsto F(x+th,g(x)+tk)$ on $[0,1]$:

$$0=F(x+h,g(x+h))-F(x,g(x))=F_x(P)\,h+F_y(P)\,k$$

for some point $P$ on the segment joining the two points. So $k/h=-F_x(P)/F_y(P)$. As $h\to0$, $k\to0$ (because $g$ is continuous), $P\to(x,g(x))$, and continuity of $F_x$, $F_y$ gives the formula.
</div>

To remember the formula: differentiate $F(x,y(x))=0$ in $x$ with the chain rule, $F_x+F_yy\'=0$.

<div class="textbook-example" markdown="1">
**Example 1.** The circle $x^2+y^2=25$ at $(3,4)$: $y\'=-\tfrac{2x}{2y}=-\tfrac34$. At $(5,0)$, $F_y=0$: the theorem does not apply, and indeed near $(5,0)$ the circle is not the graph of a function $y(x)$ (the tangent is vertical).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Folium of Descartes).** $x^3+y^3=6xy$ at $(3,3)$: $F_x=3x^2-6y=9$, $F_y=3y^2-6x=9$, so $y\'=-1$.
</div>

## Three variables and systems

If $F(x,y,z)=0$ and $F_z\ne0$, then near that point $z=z(x,y)$ with

$$z_x=-\frac{F_x}{F_z},\qquad z_y=-\frac{F_y}{F_z}.$$

<div class="textbook-example" markdown="1">
**Example 3.** $x^2+y^2+z^2=14$ at $(1,2,3)$: $z_x=-x/z=-1/3$, $z_y=-y/z=-2/3$.
</div>

For a system $F(x,y,u,v)=0$, $G(x,y,u,v)=0$, we can solve for $u$, $v$ in terms of $x$, $y$ near a solution if the Jacobian

$$\frac{\partial(F,G)}{\partial(u,v)}=\det\begin{pmatrix}F_u&F_v\\G_u&G_v\end{pmatrix}\ne0.$$

The derivatives $u_x$, $v_x$ are found by differentiating both equations in $x$ and solving a $2\times2$ linear system; the nonzero-Jacobian condition is exactly the condition for that system to have a unique solution.

## Applications

**Economics: the marginal rate of substitution.** The indifference curve $U(x,y)=x^{1/2}y^{1/2}=c$ has slope $\dfrac{dy}{dx}=-\dfrac{U_x}{U_y}=-\dfrac yx$. At $(4,9)$, giving up one unit of good $x$ needs about $9/4$ extra units of good $y$ to keep the same utility.

**Physics: the cyclic relation.** For an ideal gas $PV=nRT$:

$$\frac{\partial P}{\partial V}\cdot\frac{\partial V}{\partial T}\cdot\frac{\partial T}{\partial P}=-\frac{nRT}{V^2}\cdot\frac{nR}{P}\cdot\frac{V}{nR}=-\frac{nRT}{PV}=-1,$$

not $1$ as "cancelling fractions" would suggest.

## Exercises

**Basic.**

1. Find $y\'$ at $(1,2)$ for $x^2+xy+y^2=7$.
2. Find $y\'$ at $(0,1)$ for $e^y+xy=e$.

<details markdown="1">
<summary>Answers</summary>

1. $F_x=2x+y=4$, $F_y=x+2y=5$, $y\'=-4/5$.
2. $F_x=y=1$, $F_y=e^y+x=e$, $y\'=-1/e$.

</details>

**Intermediate.**

3. $z$ is defined by $xyz+z^3=2$ near $(1,1,1)$. Find $z_x$ and $z_y$ there.
4. For $x^2+y^2=25$, show that $y\'\'=-25/y^3$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $F_x=yz=1$, $F_y=xz=1$, $F_z=xy+3z^2=4$, so $z_x=z_y=-1/4$.
4. $y\'=-x/y$; $y\'\'=-\dfrac{y-xy\'}{y^2}=-\dfrac{y^2+x^2}{y^3}=-\dfrac{25}{y^3}$.
{: start="3"}

</details>

**Advanced.**

5. Consider $x^2-y^2=0$ near $(0,0)$. Why does the implicit function theorem not apply, and what does the solution set look like?
6. Prove the cyclic relation $\dfrac{\partial x}{\partial y}\dfrac{\partial y}{\partial z}\dfrac{\partial z}{\partial x}=-1$ for any $F(x,y,z)=0$ with nonzero partial derivatives.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $F_y(0,0)=0$. The solution set is the two crossing lines $y=x$ and $y=-x$; near the origin there is no unique function $y(x)$.
6. Each factor is a ratio $-F_\bullet/F_\bullet$: $\big(-\tfrac{F_y}{F_x}\big)\big(-\tfrac{F_z}{F_y}\big)\big(-\tfrac{F_x}{F_z}\big)=-1$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. For the curve $x^3 + y^3 - 3xy = 0$, compute $y'$ and $y''$ at $\left(\dfrac{3}{2}, \dfrac{3}{2}\right)$.
8. Let $z = z(x, y)$ be defined implicitly by $x^2 + 2y^2 + 3z^2 + xy - z = 12$ near $(1, -1, 2)$. Find $\dfrac{\partial z}{\partial x}$ and $\dfrac{\partial z}{\partial y}$ at $(1, -1)$.
9. Suppose $F(x - z,\, y - z) = 0$ defines a differentiable function $z = z(x, y)$ (with $F_u + F_v \ne 0$). Show that $\dfrac{\partial z}{\partial x} + \dfrac{\partial z}{\partial y} = 1$.
10. The system $\begin{cases} u + v = x \\ u^2 + v^2 = y \end{cases}$ defines $u(x, y)$ and $v(x, y)$ where $u \ne v$. Find $\dfrac{\partial u}{\partial x}$ and $\dfrac{\partial u}{\partial y}$.
11. Verify the implicit function theorem hypothesis for $x^3 + y^3 + z^3 - 3xyz = 2$ at $(1, 1, 0)$ and compute $z_x(1, 1)$ and $z_y(1, 1)$.
12. Explain why $y^2 - x = 0$ defines a unique implicit function $y(x)$ near $(1, 1)$ but fails to do so in any neighborhood of $(0, 0)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $y' = \frac{y - x^2}{y^2 - x}$, so at $\left(\frac{3}{2}, \frac{3}{2}\right)$ we get $y' = -1$. Differentiating $(y^2 - x)y' = y - x^2$ gives $(2yy' - 1)y' + (y^2 - x)y'' = y' - 2x$, hence $4 + \frac{3}{4}y'' = -4 \implies y'' = -\frac{32}{3}$.
8. $F_x(1, -1, 2) = 1$, $F_y(1, -1, 2) = -3$, $F_z(1, -1, 2) = 11 \ne 0 \implies z_x = -\frac{1}{11}$, $z_y = \frac{3}{11}$.
9. Differentiating in $x$ gives $F_u(1 - z_x) - F_v z_x = 0 \implies z_x = \frac{F_u}{F_u + F_v}$; similarly $z_y = \frac{F_v}{F_u + F_v}$, so $z_x + z_y = 1$.
10. Differentiating in $x$: $u_x + v_x = 1$, $2u u_x + 2v v_x = 0 \implies u_x = \frac{v}{v - u}$. Differentiating in $y$: $u_y + v_y = 0$, $2u u_y + 2v v_y = 1 \implies u_y = \frac{1}{2(u - v)}$.
11. $F_z(1, 1, 0) = -3 \ne 0$, guaranteeing $z(x, y)$ near $(1, 1)$ with $z(1, 1) = 0$. Since $F_x(1,1,0) = F_y(1,1,0) = 3$, $z_x(1, 1) = z_y(1, 1) = 1$.
12. With $F(x, y) = y^2 - x$, $F_y(1, 1) = 2 \ne 0$ gives the unique branch $y = \sqrt{x}$ near $(1, 1)$. At $(0, 0)$, $F_y(0, 0) = 0$: $x > 0$ has two solutions $y = \pm\sqrt{x}$ while $x < 0$ has none.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- If $F(a,b)=0$ and $F_y(a,b)\ne0$, then nearby there is a unique $y=g(x)$ and $g\'=-F_x/F_y$.
- Three variables: $z_x=-F_x/F_z$, $z_y=-F_y/F_z$.
- Systems: the Jacobian with respect to the unknowns must be nonzero.
- Applications: the marginal rate of substitution and the cyclic relation $-1$ in thermodynamics.
</div>
