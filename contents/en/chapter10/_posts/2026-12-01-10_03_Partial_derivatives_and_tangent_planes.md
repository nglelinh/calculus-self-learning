---
layout: post
title: "Partial derivatives and tangent planes"
chapter: '10'
order: 3
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "The definition and geometric meaning of partial derivatives; computing them; the tangent plane z = f(a,b) + f_x(x−a) + f_y(y−b); marginal products, the heat equation and the gradient of a loss."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- define and compute the partial derivatives $f_x$, $f_y$;
- explain a partial derivative as the slope of a slice;
- write the equation of the tangent plane to the graph $z=f(x,y)$;
- use partial derivatives in economics, physics and machine learning.

</div>

## Why this lesson

To know how temperature changes as you walk east, keep the latitude fixed and vary only the longitude. Partial derivatives do exactly that: fix every variable but one and differentiate as a function of one variable. They are the most basic tool of multivariable calculus and the basis of gradient descent.

## The definition

![Partial derivatives and tangent plane]({{ site.baseurl }}/img/chapter10/10_03_partial_deriv_tangent_plane.svg)
*Partial derivatives $f_x, f_y$ give directional slice slopes and jointly span the tangent plane.*

<div class="textbook-definition" markdown="1">
**Definition.** The partial derivatives of $f$ with respect to $x$ and to $y$ at $(a,b)$ are

$$f_x(a,b)=\frac{\partial f}{\partial x}(a,b)=\lim_{h\to0}\frac{f(a+h,b)-f(a,b)}h,\qquad f_y(a,b)=\lim_{h\to0}\frac{f(a,b+h)-f(a,b)}h,$$

when the limits exist.
</div>

**Computing them:** treat the other variables as constants and use every one-variable rule.

**Geometric meaning:** slicing the graph with the plane $y=b$ gives the curve $z=f(x,b)$; $f_x(a,b)$ is the slope of this curve at $x=a$. Likewise $f_y$ is the slope of the slice $x=a$.

<div class="textbook-example" markdown="1">
**Example 1.** $f(x,y)=x^2+3xy-y^2$: $f_x=2x+3y$, $f_y=3x-2y$. At $(1,2)$: $f=3$, $f_x=8$, $f_y=-1$. In the $x$ direction the function rises fast (slope 8); in the $y$ direction it falls slowly.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $f(x,y)=e^x\sin y$: $f_x=e^x\sin y$, $f_y=e^x\cos y$. $g(x,y)=x^y$ ($x>0$): $g_x=yx^{y-1}$ (a power with fixed exponent), $g_y=x^y\ln x$ (an exponential with fixed base).
</div>

## The tangent plane

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f_x$, $f_y$ exist at $(a,b)$, the unique plane containing the tangent lines of the slices $y=b$ and $x=a$ at the point $(a,b,f(a,b))$ is

$$z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b),$$

with normal vector $(f_x(a,b),f_y(a,b),-1)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The slice $y=b$ is the curve $t\mapsto(t,b,f(t,b))$, whose tangent vector at $t=a$ is $\mathbf u=(1,0,f_x)$. Likewise the slice $x=a$ has tangent $\mathbf v=(0,1,f_y)$. The two vectors are not parallel, so the plane containing them has normal $\mathbf u\times\mathbf v=(-f_x,-f_y,1)$ (lesson 09_01), parallel to $(f_x,f_y,-1)$. The plane through $(a,b,f(a,b))$ with this normal is $f_x(x-a)+f_y(y-b)-(z-f(a,b))=0$.
</div>

When $f$ is differentiable (lesson 10_04), this plane really is the best approximation of the surface near the point of tangency.

<div class="textbook-example" markdown="1">
**Example 3.** For example 1 at $(1,2)$: $z=3+8(x-1)-(y-2)$.

For $f=e^x\sin y$ at $\left(0,\tfrac\pi2\right)$: $f=1$, $f_x=1$, $f_y=0$, so $z=1+x$. The approximation $f\left(0.1,\tfrac\pi2+0.1\right)\approx1.1$; the true value is $1.0996$.
</div>

{% include interactive-frame.html path="interactives/chapter10/tangent-plane-en.html" title="The tangent plane" description="Move (x₀, y₀); the two slices give f_x and f_y." height="720px" %}

## Short video

{% include reel.html src="partial-derivatives-slices.mp4" caption="Partial derivatives as slopes of two slices: fix y to get fₓ, fix x to get fᵧ; the two tangent lines span the tangent plane, secants turn into tangents, linear approximation, the example eˣ sin y, and the slope in every direction (silent video, about 3 minutes 12 seconds)." %}

## Applications

**Economics: marginal products.** With $Q=K^{0.3}L^{0.7}$: $Q_L=0.7\tfrac QL$ is the marginal product of labour and $Q_K=0.3\tfrac QK$ that of capital. At $K=8$, $L=27$ ($Q\approx18.74$): $Q_L\approx0.486$, $Q_K\approx0.703$. One more unit of capital raises output more than one more unit of labour; a firm compares these numbers with the price of capital and the wage.

**Physics: the heat equation.** The temperature $u(x,t)$ along a metal rod satisfies the partial differential equation $u_t=k\,u_{xx}$. The function $u=e^{-kt}\sin x$ is a solution: $u_t=-ke^{-kt}\sin x$ and $u_{xx}=-e^{-kt}\sin x$. The amplitude decays exponentially as heat spreads.

**Machine learning: the gradient of a loss.** For one data point $(x,y)$ and the model $\hat y=wx+b$, the loss $L=(wx+b-y)^2$ has $L_w=2(wx+b-y)x$ and $L_b=2(wx+b-y)$. Gradient descent updates $w\leftarrow w-\eta L_w$, $b\leftarrow b-\eta L_b$: each parameter moves against the slope of its own slice.

## Exercises

**Basic.**

1. Find $f_x$, $f_y$ for $f=x^3y^2-4xy$ and $f=\ln(x^2+y^2)$.
2. Find $f_x$, $f_y$ for $f=\sin(xy)$ and $f=\dfrac x{x+y}$.

<details markdown="1">
<summary>Answers</summary>

1. $3x^2y^2-4y$, $2x^3y-4x$; $\tfrac{2x}{x^2+y^2}$, $\tfrac{2y}{x^2+y^2}$.
2. $y\cos(xy)$, $x\cos(xy)$; $\tfrac{y}{(x+y)^2}$, $-\tfrac{x}{(x+y)^2}$.

</details>

**Intermediate.**

3. Write the tangent plane of $z=\sqrt{x^2+y^2}$ at $(3,4)$.
4. Write the tangent plane of $z=x^2+y^2$ at $(1,1)$ and find where it meets the $z$-axis.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $f_x=\tfrac35$, $f_y=\tfrac45$: $z=5+\tfrac35(x-3)+\tfrac45(y-4)$.
4. $z=2+2(x-1)+2(y-1)=2x+2y-2$; it meets $Oz$ at $(0,0,-2)$.
{: start="3"}

</details>

**Advanced.**

5. Show that $u=\sin(x-ct)$ satisfies the wave equation $u_{tt}=c^2u_{xx}$. More generally, show that $u=F(x-ct)$ is a solution for every twice-differentiable $F$.
6. Let $f(x,y)=\dfrac{xy}{x^2+y^2}$, $f(0,0)=0$. Show that $f_x(0,0)=f_y(0,0)=0$, although $f$ is not continuous at the origin (lesson 10_02).
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Chain rule: $u_t=-cF\'(x-ct)$, $u_{tt}=c^2F\'\'$, $u_{xx}=F\'\'$.
6. $f(h,0)=0$ for every $h$, so $\tfrac{f(h,0)-f(0,0)}h=0$. Partial derivatives only look along the two axes and do not see the behaviour in other directions.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Find the first partial derivatives of $f(x, y) = x^y$ ($x > 0$) and $g(x, y, z) = \ln\!\left(x + \sqrt{x^2 + y^2 + z^2}\right)$.
8. Find the tangent plane and normal line to the surface $z = x^2 - 2xy + y^3$ at $(1, 2, 5)$.
9. Find the point on the paraboloid $z = x^2 + 2y^2$ where the tangent plane is parallel to $4x - 8y - z = 10$.
10. Let $u(x, y) = \dfrac{x^2 y}{x + y}$ ($x + y \ne 0$). Verify that $x u_x + y u_y = 2u$.
11. For $f(x, y) = \begin{cases} \dfrac{xy(x^2 - y^2)}{x^2 + y^2}, & (x, y) \ne (0, 0) \\ 0, & (x, y) = (0, 0), \end{cases}$ compute $f_x(0, 0)$ and $f_y(0, 0)$ from the definition.
12. Prove that every tangent plane to the surface $z = x\,\varphi\!\left(\dfrac{y}{x}\right)$ ($\varphi$ differentiable, $x \ne 0$) passes through the origin $O(0, 0, 0)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $f_x = y x^{y-1}$, $f_y = x^y \ln x$. With $r = \sqrt{x^2 + y^2 + z^2}$: $g_x = \frac{1}{r}$, $g_y = \frac{y}{r(x+r)}$, $g_z = \frac{z}{r(x+r)}$.
8. $f_x(1, 2) = -2$, $f_y(1, 2) = 10$. Tangent plane: $2x - 10y + z + 13 = 0$; normal line: $\frac{x - 1}{2} = \frac{y - 2}{-10} = \frac{z - 5}{1}$.
9. Normal $(2x, 4y, -1)$ parallel to $(4, -8, -1) \implies x = 2$, $y = -2$, $z = 12$. Point $(2, -2, 12)$.
10. $u_x = \frac{x^2 y + 2xy^2}{(x+y)^2}$, $u_y = \frac{x^3}{(x+y)^2} \implies x u_x + y u_y = \frac{2x^2 y(x+y)}{(x+y)^2} = 2u$.
11. $f_x(0, 0) = \lim_{h\to 0}\frac{f(h, 0) - 0}{h} = 0$, and similarly $f_y(0, 0) = 0$.
12. $z_x = \varphi(\frac{y}{x}) - \frac{y}{x}\varphi'(\frac{y}{x})$, $z_y = \varphi'(\frac{y}{x})$. Substituting $(0, 0, 0)$ into $z - z_0 = z_x(x - x_0) + z_y(y - y_0)$ gives $-z_0 = -x_0 z_x - y_0 z_y$, which holds because $x_0 z_x + y_0 z_y = x_0\varphi(\frac{y_0}{x_0}) = z_0$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $f_x$: the derivative in $x$ with $y$ held constant; the slope of the slice $y=b$.
- Tangent plane: $z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b)$, with normal $(f_x,f_y,-1)$.
- Having partial derivatives does not imply continuity.
- Applications: marginal products, the heat and wave equations, the gradient of a loss.
</div>
