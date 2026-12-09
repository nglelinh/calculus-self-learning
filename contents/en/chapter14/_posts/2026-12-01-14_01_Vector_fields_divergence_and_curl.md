---
layout: post
title: "Vector fields, divergence and curl"
chapter: '14'
order: 1
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "Vector fields in the plane and in space, divergence as flux density and curl as circulation density; proofs that the curl of a gradient and the divergence of a curl vanish; gravitational fields and fluid flow."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- read a picture of a vector field and sketch a few of its arrows;
- compute $\operatorname{div}F$ and $\operatorname{curl}F$;
- explain div as a "source" and curl as a "swirl" through the flux and circulation of a small cell;
- prove $\operatorname{curl}\nabla f=0$ and $\operatorname{div}\operatorname{curl}F=0$.

</div>

## Why this lesson

Wind, water currents, gravity, electric fields: each point of space carries a vector. To know whether fluid is gushing out of or draining into a point, or whether a small paddle wheel placed in the flow would spin, we need two operations: divergence and curl. They are the basis of the theorems of Green, Stokes and Gauss (chapter 15).

## Definitions

![Source field (div > 0) vs vortex field (curl > 0)]({{ site.baseurl }}/img/chapter14/14_01_vector_field_div_curl.svg)
*Radial source $\mathbf{F}=(x,y)$ has $\operatorname{div}\mathbf{F}=2$ (left), while vortex $\mathbf{F}=(-y,x)$ has $\operatorname{curl}\mathbf{F}=2$ (right).*

<div class="textbook-definition" markdown="1">
**Definition.** A **vector field** on a region $D\subset\mathbb R^3$ is a function $F=(P,Q,R):D\to\mathbb R^3$. When the partial derivatives exist,

$$\operatorname{div}F=\nabla\cdot F=P_x+Q_y+R_z,\qquad\operatorname{curl}F=\nabla\times F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y).$$

In the plane, $F=(P,Q)$ has $\operatorname{div}F=P_x+Q_y$ and **scalar curl** $Q_x-P_y$ (the $z$ component of the curl).
</div>

{% include reel.html src="field-flow-div-curl.mp4" caption="Particles drift in three vector fields (rotation, source, shear); a small paddle wheel measures curl and a fluid loop measures div; plus a sink (negative div), an inward spiral (rotating and shrinking) and a saddle flow (deforming with div = curl = 0), with the shortcut div = trace of M (silent video, about 3 minutes 4 seconds)." %}

{% include interactive-frame.html path="interactives/chapter14/vector-field-en.html" title="Vector fields, divergence and curl" description="Release particles to see streamlines; drag the small circle to measure div and curl." height="720px" %}

<div class="textbook-example" markdown="1">
**Example 1.** $F=(x,y)$: arrows point away from the origin and grow longer. $\operatorname{div}F=2$, curl $=0$: a uniform source with no swirl.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $F=(-y,x)$: arrows circle the origin counter-clockwise. $\operatorname{div}F=0$, curl $=1-(-1)=2$. This is the velocity of a rigid body rotating with angular speed $\omega=1$, and the curl equals $2\omega$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $F=(xy,yz,zx)$: $\operatorname{div}F=y+z+x$ and $\operatorname{curl}F=(0-y,\ 0-z,\ 0-x)=(-y,-z,-x)$.
</div>

## Meaning: flux and circulation through a small cell

Take a small square of side $h$ centred at $(a,b)$ in the plane. The **outward flux** through the right edge is about $P(a+\tfrac h2,b)\,h$, through the left edge $-P(a-\tfrac h2,b)\,h$; together about $P_x\,h^2$. The top and bottom edges give $Q_y\,h^2$. So

$$\frac{\text{outward flux}}{\text{area}}\to P_x+Q_y=\operatorname{div}F\quad(h\to0).$$

Similarly the **circulation** (the total tangential component along the boundary, counter-clockwise) is $\big[Q(a+\tfrac h2,b)-Q(a-\tfrac h2,b)\big]h-\big[P(a,b+\tfrac h2)-P(a,b-\tfrac h2)\big]h\approx(Q_x-P_y)h^2$. Positive div: a source; negative div: a sink; nonzero curl: a swirl. Lesson 14_05 turns these approximations into an identity (Green's theorem).

**Illustration: curl as circulation on a small square**

{% include reel.html src="curl-circulation-square-en.mp4" caption="A glowing dot goes once around a small square, adding up the part of F along the path on each edge; as the square shrinks, the ratio circulation / area approaches $\operatorname{curl}F=\partial Q/\partial x-\partial P/\partial y$ (silent video, about 2 minutes 19 seconds)." %}

## Two identities

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f$ and the components of $F$ have continuous second partial derivatives, then

$$\operatorname{curl}(\nabla f)=0,\qquad\operatorname{div}(\operatorname{curl}F)=0.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** With $\nabla f=(f_x,f_y,f_z)$, the first component of the curl is $f_{zy}-f_{yz}=0$ by Schwarz's theorem (lesson 10_05); the other two are similar. With $F=(P,Q,R)$:

$$\operatorname{div}\operatorname{curl}F=(R_y-Q_z)_x+(P_z-R_x)_y+(Q_x-P_y)_z=(R_{yx}-R_{xy})+(P_{zy}-P_{yz})+(Q_{xz}-Q_{zx})=0.$$

</div>

Consequence: a field with nonzero curl cannot be the gradient of any function. This is a quick test for conservative fields in lesson 14_04.

## Applications

**Physics: the gravitational field.** A mass $M$ at the origin creates the field $F=-GM\,\dfrac{r}{\lVert r\rVert^3}$. With $r=(x,y,z)$ and $\rho=\lVert r\rVert$: $\partial_x(x/\rho^3)=1/\rho^3-3x^2/\rho^5$; adding the three components gives $3/\rho^3-3\rho^2/\rho^5=0$. So $\operatorname{div}F=0$ everywhere except the origin: there is no "source" other than the mass. Chapter 15 shows that the flux through every closed surface around the origin equals $-4\pi GM$.

**Fluids.** An incompressible fluid has a velocity field with $\operatorname{div}v=0$. The curl of the velocity is called the vorticity; for a rigid rotation $v=\omega\times r$, $\operatorname{curl}v=2\omega$.

## Exercises

**Basic.**

1. Find the divergence and scalar curl of $F=(x^2y,\,xy^2)$.
2. Find the divergence and curl of $F=(yz,xz,xy)$.

<details markdown="1">
<summary>Answers</summary>

1. $\operatorname{div}F=2xy+2xy=4xy$; curl $=y^2-x^2$.
2. $\operatorname{div}F=0$, $\operatorname{curl}F=(x-x,\,y-y,\,z-z)=0$; in fact $F=\nabla(xyz)$.

</details>

**Intermediate.**

3. Show that $\operatorname{div}(fF)=f\operatorname{div}F+\nabla f\cdot F$.
4. Find $a$ so that $F=(ax+y,\,x-3y)$ has zero divergence. Does the field then swirl?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Apply the product rule to each term: $(fP)_x=f_xP+fP_x$, then add.
4. $a-3=0$, $a=3$. The curl is $1-1=0$: no swirl.
{: start="3"}

</details>

**Advanced.**

5. Show that the $x$ component of $\operatorname{curl}(\operatorname{curl}F)$ equals $\partial_x(\operatorname{div}F)-\Delta P$, where $\Delta P=P_{xx}+P_{yy}+P_{zz}$.
6. With $\omega=(0,0,\omega)$ and $v=\omega\times r$, show that $\operatorname{curl}v=2\omega$ and $\operatorname{div}v=0$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. The $x$ component is $(Q_x-P_y)_y-(P_z-R_x)_z=Q_{xy}+R_{xz}-P_{yy}-P_{zz}$; add and subtract $P_{xx}$.
6. $v=(-\omega y,\omega x,0)$; curl $=(0,0,\omega+\omega)$, div $=0$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Compute $\operatorname{div}F$ and $\operatorname{curl}F$ for $F=(e^x\sin y,\ e^x\cos y,\ z^2)$.
8. For the radial field $F=\dfrac{r}{\lVert r\rVert^3}$ on $\mathbb R^3\setminus\lbrace 0\rbrace$ ($r=(x,y,z)$), show that $\operatorname{div}F=0$ and $\operatorname{curl}F=0$.
9. Prove the identity $\operatorname{curl}(fF)=f\operatorname{curl}F+\nabla f\times F$ for a $C^1$ scalar function $f$ and vector field $F$.
10. Find all constants $a,b,c$ such that $F=(ax+2y+z,\ 2x+by-z,\ x-y+cz)$ is both irrotational ($\operatorname{curl}F=0$) and divergence-free ($\operatorname{div}F=0$).
11. Let $a=(a_1,a_2,a_3)$ be a constant vector and $r=(x,y,z)$. Compute $\operatorname{div}(r\times a)$ and $\operatorname{curl}(r\times a)$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $\operatorname{div}F=e^x\sin y-e^x\sin y+2z=2z$; $\operatorname{curl}F=(0,\ 0,\ e^x\cos y-e^x\cos y)=(0,0,0)$.
8. Set $\rho=\lVert r\rVert$. Since $\partial_x(x\rho^{-3})=\rho^{-3}-3x^2\rho^{-5}$, summing the three components gives $\operatorname{div}F=3\rho^{-3}-3\rho^2\rho^{-5}=0$. Likewise $\partial_y(z\rho^{-3})=-3yz\rho^{-5}=\partial_z(y\rho^{-3})$, so $\operatorname{curl}F=0$.
9. The $x$-component is $\partial_y(fR)-\partial_z(fQ)=f(R_y-Q_z)+(f_y R-f_z Q)$, matching $f\operatorname{curl}F+\nabla f\times F$; similarly for $y,z$.
10. The Jacobian matrix is symmetric, so $\operatorname{curl}F=0$ identically; $\operatorname{div}F=0$ requires $a+b+c=0$.
11. $r\times a=(ya_3-za_2,\ za_1-xa_3,\ xa_2-ya_1)$, so $\operatorname{div}(r\times a)=0$ and $\operatorname{curl}(r\times a)=-2a$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{div}F=P_x+Q_y+R_z$ is the outward flux per unit area (volume): a source or a sink.
- $\operatorname{curl}F=\nabla\times F$ is the circulation per unit area: the swirl.
- $\operatorname{curl}\nabla f=0$, $\operatorname{div}\operatorname{curl}F=0$ (Schwarz's theorem).
- The gravitational field has zero div away from the mass; a rigid rotation has curl $2\omega$.
</div>
