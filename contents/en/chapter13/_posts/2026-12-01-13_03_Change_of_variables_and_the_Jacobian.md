---
layout: post
title: "Change of variables and the Jacobian"
chapter: '13'
order: 3
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "The change-of-variables formula for double integrals, the absolute Jacobian as the area scaling factor; polar coordinates dA = r dr dθ and linear changes of variables; the volume of a ball and the area of an ellipse."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the change-of-variables formula and explain why $\lvert J\rvert$ appears;
- integrate over discs and annuli with polar coordinates;
- choose a linear change of variables that turns a slanted region into a rectangle.

</div>

## Why this lesson

In one variable, the substitution $x=g(u)$ gives $dx=g\'(u)\,du$. In two variables, a small cell $du\,dv$ is stretched by the change of variables into a parallelogram, and the area scaling factor is $\lvert\det J\rvert$. For round regions, polar coordinates turn hard problems into easy ones; for slanted regions, linear changes of variables do the same.

## The change-of-variables formula

![Polar area element dA = r dr dtheta]({{ site.baseurl }}/img/chapter13/13_03_jacobian_area_scaling.svg)
*In polar coordinates, a $(dr, d\theta)$ box maps to a curved sector of area $dA = r\,dr\,d\theta$ (Jacobian determinant $r$).*

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $T(u,v)=(x(u,v),y(u,v))$ have continuous partial derivatives and map a region $S$ one-to-one onto $D$, with Jacobian $J=\dfrac{\partial(x,y)}{\partial(u,v)}=\det\begin{pmatrix}x_u&x_v\\\\y_u&y_v\end{pmatrix}\ne0$ (except on a set of zero area). For $f$ continuous on $D$:

$$\iint_Df(x,y)\,dx\,dy=\iint_Sf(T(u,v))\,\lvert J(u,v)\rvert\,du\,dv.$$

</div>

<div class="textbook-proof" markdown="1">
**Idea of the proof.** A small rectangle $[u,u+\Delta u]\times[v,v+\Delta v]$ is mapped by $T$ to a region close to the parallelogram with sides $T_u\Delta u$ and $T_v\Delta v$ (the linear approximation $T(a+h)\approx T(a)+J_T(a)h$, lesson 11_01). The area of that parallelogram is $\lvert\det(T_u,T_v)\rvert\Delta u\Delta v=\lvert J\rvert\Delta u\Delta v$. So the Riemann sum $\sum f(T(u_i,v_j))\lvert J\rvert\Delta u\Delta v$ over $S$ approximates a Riemann sum of $f$ over $D$; a uniform error estimate (using the continuous partial derivatives) shows the two limits agree.
</div>

{% include reel.html src="jacobian-area-scaling.mp4" caption="The Jacobian determinant is the local area-scaling factor: from linear maps to curved maps to the Gaussian integral via polar coordinates; the polar grid with dA = r dr dθ, the examples ∬(x² + y²) dA and the hemisphere, a negative determinant that flips orientation, and the substitution u = x + y, v = y − x (silent video, about 3 minutes 1 second)." %}

{% include interactive-frame.html path="interactives/chapter13/change-of-variables-en.html" title="Change-of-variables grids and |J|" description="Polar, linear and (u² − v², 2uv) maps: compare the image cell area with |J|·ΔuΔv." height="720px" %}

## Polar coordinates

With $x=r\cos\theta$, $y=r\sin\theta$, $J=r$ (lesson 11_01), so

$$dA=r\,dr\,d\theta.$$

<div class="textbook-example" markdown="1">
**Example 1.** $\iint_{x^2+y^2\le4}(x^2+y^2)\,dA=\int_0^{2\pi}\int_0^2r^2\cdot r\,dr\,d\theta=2\pi\cdot4=8\pi.$
</div>

<div class="textbook-example" markdown="1">
**Example 2 (The volume of a ball).** A ball of radius $R$ consists of two halves, each under $z=\sqrt{R^2-x^2-y^2}$ over the disc of radius $R$:

$$V=2\int_0^{2\pi}\int_0^R\sqrt{R^2-r^2}\,r\,dr\,d\theta=4\pi\Big[-\tfrac13(R^2-r^2)^{3/2}\Big]_0^R=\frac43\pi R^3.$$

</div>

## Linear changes of variables

<div class="textbook-example" markdown="1">
**Example 3.** $\iint_D(x+y)^2\,dA$, where $D$ is the rotated square $\lvert x+y\rvert\le1$, $\lvert x-y\rvert\le1$. Let $u=x+y$, $v=x-y$, so $x=\tfrac{u+v}2$, $y=\tfrac{u-v}2$:

$$J=\det\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix}=-\tfrac12,\qquad\iint_D(x+y)^2\,dA=\int_{-1}^1\int_{-1}^1u^2\cdot\tfrac12\,du\,dv=\tfrac23.$$

</div>

## Applications

**The area of an ellipse.** With $x=au$, $y=bv$, the ellipse $\tfrac{x^2}{a^2}+\tfrac{y^2}{b^2}\le1$ is the image of the unit disc and $J=ab$, so its area is $\pi ab$. This is the simplest instance of the fact that a linear map $A$ multiplies every area by $\lvert\det A\rvert$ (Linear Algebra).

**Physics.** A disc of radius $R$ with density $\sigma=k\sqrt{x^2+y^2}$ (denser at the rim) has mass $\int_0^{2\pi}\int_0^Rkr\cdot r\,dr\,d\theta=\tfrac23\pi kR^3$.

## Exercises

**Basic.**

1. $\iint_{x^2+y^2\le1}e^{-(x^2+y^2)}\,dA$.
2. $\iint_{1\le x^2+y^2\le4}\dfrac{dA}{x^2+y^2}$.

<details markdown="1">
<summary>Answers</summary>

1. $2\pi\int_0^1e^{-r^2}r\,dr=\pi(1-e^{-1})$.
2. $2\pi\int_1^2\tfrac{dr}r=2\pi\ln2$.

</details>

**Intermediate.**

3. $\iint_Dxy\,dA$, where $D$ is the quarter of the unit disc in the first quadrant.
4. Show that $\dfrac{\partial(x,y)}{\partial(u,v)}\cdot\dfrac{\partial(u,v)}{\partial(x,y)}=1$ and use it to find the Jacobian in example 3 another way.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta\int_0^1r^3dr=\tfrac12\cdot\tfrac14=\tfrac18$.
4. By the chain rule the product of the two Jacobian matrices is the identity; take determinants. $\tfrac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}1&1\\\\1&-1\end{pmatrix}=-2$, so $J=-\tfrac12$.
{: start="3"}

</details>

**Advanced.**

5. Compute $\iint_De^{(x-y)/(x+y)}\,dA$, where $D$ is the triangle $x,y\ge0$, $x+y\le1$.
6. Why does the formula have $\lvert J\rvert$ rather than $J$, while in one variable we write $dx=g\'(u)\,du$ with a sign?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $u=x-y$, $v=x+y$, $\lvert J\rvert=\tfrac12$, region $0\le v\le1$, $-v\le u\le v$: $\tfrac12\int_0^1v(e-e^{-1})\,dv=\tfrac{e-e^{-1}}4\approx0.588$.
6. In one variable the sign is compensated by swapping the limits ($\int_a^b=-\int_b^a$). A double integral over a region has no orientation, so we use area, which is always positive.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Use polar coordinates to evaluate $\iint_D\sqrt{4-x^2-y^2}\,dA$ over the upper half-disc $x^2+y^2\le4$, $y\ge0$.
8. Evaluate $\iint_D\arctan\dfrac yx\,dA$ where $D=\lbrace(x,y):1\le x^2+y^2\le4,\ 0\le y\le x\rbrace$.
9. Use the change of variables $u=xy$, $v=\dfrac yx$ to evaluate $\iint_D\dfrac yx\,dA$ over $1\le xy\le2$, $1\le\dfrac yx\le4$, $x,y>0$.
10. Use $u=x+y$, $v=x-2y$ to evaluate $\iint_D(x+y)^2\,dA$ over the parallelogram bounded by $x+y=0$, $x+y=2$, $x-2y=0$, and $x-2y=3$.
11. Let $I=\int_0^\infty e^{-x^2}\,dx$. Sandwich the square $[0,R]^2$ between the quarter-discs $r\le R$ and $r\le R\sqrt2$ in the first quadrant to prove $I=\dfrac{\sqrt\pi}{2}$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $\int_0^\pi\int_0^2\sqrt{4-r^2}\,r\,dr\,d\theta=\pi\cdot\tfrac83=\dfrac{8\pi}{3}$.
8. In polar coordinates, $\arctan(y/x)=\theta\in[0,\pi/4]$ and $r\in[1,2]$: $\big(\int_0^{\pi/4}\theta\,d\theta\big)\big(\int_1^2 r\,dr\big)=\dfrac{3\pi^2}{64}$.
9. $\dfrac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}y&x\\\\-y/x^2&1/x\end{pmatrix}=2\dfrac yx=2v$, so $\lvert J\rvert=\dfrac1{2v}$. Thus $\int_1^4\int_1^2 v\cdot\dfrac1{2v}\,du\,dv=\dfrac32$.
10. $\lvert\partial(u,v)/\partial(x,y)\rvert=\lvert-2-1\rvert=3\Rightarrow\lvert J\rvert=\tfrac13$. Then $\tfrac13\int_0^3\int_0^2 u^2\,du\,dv=\dfrac83$.
11. $\tfrac\pi4(1-e^{-R^2})\le\big(\int_0^R e^{-x^2}\,dx\big)^2\le\tfrac\pi4(1-e^{-2R^2})$. Letting $R\to\infty$ gives $I^2=\tfrac\pi4$, so $I=\tfrac{\sqrt\pi}{2}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $dx\,dy=\lvert J\rvert\,du\,dv$; $\lvert J\rvert$ is the area scaling factor.
- Polar coordinates: $dA=r\,dr\,d\theta$, suited to discs and functions of $x^2+y^2$.
- Linear changes of variables turn parallelograms into rectangles.
- A linear map $A$ multiplies areas by $\lvert\det A\rvert$.
</div>
