---
layout: post
title: "Directional derivatives and the gradient"
chapter: '11'
order: 2
lang: en
categories:
- chapter11
lesson_type: required
excerpt: "Directional derivatives, the gradient vector, proofs that the gradient is the direction of steepest ascent and is perpendicular to level curves; tangent planes of level surfaces; gradient descent in machine learning."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute directional derivatives with $D_uf=\nabla f\cdot u$;
- prove that the gradient is the direction of steepest ascent and is perpendicular to level curves;
- write the tangent plane of a level surface $F(x,y,z)=c$;
- understand the gradient descent update.

</div>

## Why this lesson

Partial derivatives only give rates of change along the two axes. A hiker wants to know how steep the path is in any direction, and which direction is steepest. The answer is the gradient vector. In machine learning, training a model means moving against the gradient of the loss.

## Directional derivatives and the gradient

![Gradient orthogonal to level curves]({{ site.baseurl }}/img/chapter11/11_02_gradient_orthogonal_contours.svg)
*The gradient $\nabla f$ is perpendicular to the level curve and points in the direction of steepest ascent.*

<div class="textbook-definition" markdown="1">
**Definition.** For a unit vector $u$, the **directional derivative** of $f$ at $a$ in the direction $u$ is

$$D_uf(a)=\lim_{h\to0}\frac{f(a+hu)-f(a)}{h}.$$

The **gradient** of $f$ is the vector of partial derivatives: $\nabla f=(f_x,f_y)$ (or $(f_x,f_y,f_z)$ in space).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f$ is differentiable at $a$, then $D_uf(a)=\nabla f(a)\cdot u$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $g(h)=f(a+hu)=f(a_1+hu_1,a_2+hu_2)$. By definition $D_uf(a)=g\'(0)$. By the chain rule (lesson 11_01), $g\'(0)=f_x(a)u_1+f_y(a)u_2=\nabla f(a)\cdot u$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $f=x^2+3xy$ at $(1,2)$ in the direction $(3,4)$. The unit vector is $u=(3,4)/5$ and $\nabla f=(2x+3y,3x)=(8,3)$. So $D_uf=(8\cdot3+3\cdot4)/5=36/5=7.2$.
</div>

## The direction of steepest ascent

<div class="textbook-theorem" markdown="1">
**Theorem 2.** Suppose $f$ is differentiable at $a$ and $\nabla f(a)\ne0$.

1. The largest value of $D_uf(a)$ is $\lVert\nabla f(a)\rVert$, attained at $u=\nabla f(a)/\lVert\nabla f(a)\rVert$; the smallest is $-\lVert\nabla f(a)\rVert$, in the opposite direction.
2. $\nabla f(a)$ is perpendicular to the level curve (level surface) of $f$ through $a$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1) Let $\theta$ be the angle between $\nabla f$ and $u$. Since $\lVert u\rVert=1$, $D_uf=\nabla f\cdot u=\lVert\nabla f\rVert\cos\theta$, largest at $\theta=0$ and smallest at $\theta=\pi$.

(2) Take a differentiable curve $r(t)$ lying on the level set $f=c$ with $r(0)=a$. Then $f(r(t))=c$ for all $t$; differentiating with the chain rule gives $\nabla f(r(t))\cdot r\'(t)=0$. At $t=0$, $\nabla f(a)$ is perpendicular to the tangent vector $r\'(0)$. This holds for every such curve, so $\nabla f(a)$ is perpendicular to the level set.
</div>

{% include interactive-frame.html path="interactives/chapter11/gradient-directional-en.html" title="Directional derivative and gradient" description="Drag the point and turn u; D_u f peaks in the gradient direction." height="700px" %}

{% include reel.html src="gradient-steepest-ascent.mp4" caption="A ball on a hill: rotate the direction u to see D_u f = ∇f · u; the gradient is perpendicular to level curves and points uphill fastest; computing the gradient of x² + 3y² by hand, walking along a level curve where ∇f · u = 0, and gradient descent with different step sizes η (smooth, zigzag, divergent) (silent video, about 3 minutes 3 seconds)." %}

{% include reel.html src="gradient-ascent-mountain-3d.mp4" caption="Climbing a 3D mountain along the gradient: level curves are slices at equal height; rotate an arrow around a point to measure directional derivatives (downhill, level, uphill, steepest); the gradient is perpendicular to level curves and D_u h = |∇h| · cos α; climb step by step, re-measuring at each point, until ∇h = 0 at the summit; traps at a local maximum and a saddle point; flip the mountain into a valley to run gradient descent with small, good and large η (silent video with Vietnamese labels, 3 minutes 20 seconds)." %}

<div class="textbook-example" markdown="1">
**Example 2 (Temperature).** The temperature on a metal plate is $T=100e^{-(x^2+2y^2)}$. At $(1,1)$: $\nabla T=100e^{-3}(-2x,-4y)=100e^{-3}(-2,-4)$. An ant that wants to warm up fastest should walk in the direction $(-1,-2)/\sqrt5$, where the temperature rises at $100e^{-3}\sqrt{20}\approx22.3$ degrees per unit length.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Tangent plane of a level surface).** The sphere $x^2+y^2+z^2=14$ passes through $(1,2,3)$. The normal is $\nabla F=(2x,2y,2z)=(2,4,6)$, so the tangent plane is $2(x-1)+4(y-2)+6(z-3)=0$, that is $x+2y+3z=14$.
</div>

## Application: gradient descent (machine learning)

To decrease a loss $L(w)$, move in the direction of steepest descent $-\nabla L$:

$$w\leftarrow w-\eta\,\nabla L(w),$$

where $\eta>0$ is the learning rate. Take $L=(w_1-1)^2+10w_2^2$, $\nabla L=(2(w_1-1),20w_2)$. Each step multiplies $w_2$ by $1-20\eta$ and $w_1-1$ by $1-2\eta$.

- $\eta=0.05$ from $(0,1)$: one step reaches $(0.1,0)$. The $w_2$ component converges at once; $w_1$ is still slow.
- $\eta=0.1$: $w_2$ is multiplied by $-1$ and oscillates $1,-1,1,\dots$ forever.

Elongated level curves (coefficients 1 and 10) make $\eta$ hard to choose; this is why methods such as momentum, Adam and Newton's method (lesson 11_04) exist.

{% include interactive-frame.html path="interactives/chapter11/gradient-descent-en.html" title="Gradient descent" description="Change the learning rate and the start point; watch the path and f." height="700px" %}

## Exercises

**Basic.**

1. $f=xe^y$. Find $\nabla f(2,0)$ and $D_uf(2,0)$ for $u=(1,1)/\sqrt2$.
2. $f=\ln(x^2+y^2)$. Find the direction and rate of fastest increase at $(1,1)$.

<details markdown="1">
<summary>Answers</summary>

1. $\nabla f=(e^y,xe^y)=(1,2)$; $D_uf=3/\sqrt2$.
2. $\nabla f=\big(\tfrac{2x}{x^2+y^2},\tfrac{2y}{x^2+y^2}\big)=(1,1)$; direction $(1,1)/\sqrt2$, rate $\sqrt2$.

</details>

**Intermediate.**

3. Using the gradient of $F=x^2+y^2-z$, write the tangent plane of $z=x^2+y^2$ at $(1,1,2)$.
4. At $(2,1)$, in which directions is $f=x^2-y^2$ (instantaneously) unchanged?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\nabla F=(2,2,-1)$: $2(x-1)+2(y-1)-(z-2)=0$, that is $z=2x+2y-2$.
4. $\nabla f=(4,-2)$; the perpendicular directions are $\pm(1,2)/\sqrt5$.
{: start="3"}

</details>

**Advanced.**

5. Prove that $\nabla(fg)=f\nabla g+g\nabla f$.
6. For $L(w)=\lambda w^2$ with $\lambda>0$, show that gradient descent converges to 0 from every starting point if and only if $0<\eta<1/\lambda$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Apply the product rule to each partial derivative.
6. $w_{k+1}=(1-2\eta\lambda)w_k$, so $w_k=(1-2\eta\lambda)^kw_0\to0$ if and only if $\lvert1-2\eta\lambda\rvert<1$, that is $0<\eta<1/\lambda$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Compute the directional derivative of $f(x, y, z) = xy^2 - 4x^2 y + z^2$ at $P(1, -1, 2)$ in the direction of $\mathbf{v} = (6, 2, -3)$.
8. At $P(1, 2)$, in which direction does $f(x, y) = x e^{x - y}$ increase fastest, and what is the maximum rate of increase?
9. Find the tangent plane and normal line to the level surface $x^2 + 2y^2 - 3z^2 = 3$ at $M(2, -1, 1)$.
10. Find the angle between the surfaces $x^2 + y^2 + z^2 = 6$ and $z = x^2 + y^2$ at $P(1, 1, 2)$.
11. Show that for a radially symmetric function $f(x, y) = \varphi(r)$ ($r = \sqrt{x^2 + y^2} > 0$, $\varphi$ differentiable), $\nabla f(x, y) = \varphi'(r)\,\dfrac{\mathbf{r}}{r}$ and $\lVert\nabla f\rVert = \lvert\varphi'(r)\rvert$.
12. A temperature field is given by $T(x, y) = \dfrac{100}{1 + x^2 + 2y^2}$. From $(1, 1)$, in which unit direction does temperature decrease fastest, and in which unit directions is the instantaneous rate of change zero?
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $\nabla f(1, -1, 2) = (9, -6, 4)$; unit vector $\mathbf{u} = \frac{1}{7}(6, 2, -3) \implies D_{\mathbf{u}} f(P) = \frac{54 - 12 - 12}{7} = \frac{30}{7}$.
8. $\nabla f = \big((1 + x)e^{x-y},\, -x e^{x-y}\big) \implies \nabla f(1, 2) = (2e^{-1}, -e^{-1})$. Fastest increase is along $\frac{(2, -1)}{\sqrt{5}}$ with rate $\frac{\sqrt{5}}{e}$.
9. $\nabla F(2, -1, 1) = (4, -4, -6)$. Tangent plane: $2x - 2y - 3z - 3 = 0$; normal line: $\frac{x - 2}{2} = \frac{y + 1}{-2} = \frac{z - 1}{-3}$.
10. $\nabla F_1(1, 1, 2) = (2, 2, 4)$, $\nabla F_2(1, 1, 2) = (2, 2, -1) \implies \cos\theta = \frac{4 + 4 - 4}{2\sqrt{6}\cdot 3} = \frac{\sqrt{6}}{9}$, so $\theta = \arccos\!\left(\frac{\sqrt{6}}{9}\right)$.
11. Since $\frac{\partial r}{\partial x} = \frac{x}{r}$ and $\frac{\partial r}{\partial y} = \frac{y}{r}$, the chain rule gives $\nabla f = \varphi'(r)\left(\frac{x}{r}, \frac{y}{r}\right) = \varphi'(r)\frac{\mathbf{r}}{r}$, whence $\lVert\nabla f\rVert = \lvert\varphi'(r)\rvert$.
12. $\nabla T(1, 1) = -\frac{25}{2}(1, 2)$. Fastest decrease is along $-\nabla T$: $\mathbf{u} = \frac{(1, 2)}{\sqrt{5}}$; zero rate of change occurs along $\pm\frac{(-2, 1)}{\sqrt{5}}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $D_uf=\nabla f\cdot u=\lVert\nabla f\rVert\cos\theta$.
- The gradient points in the direction of fastest increase, its length is that rate, and it is perpendicular to level curves.
- A level surface $F=c$ has normal $\nabla F$.
- Gradient descent: $w\leftarrow w-\eta\nabla L$; too large an $\eta$ causes oscillation or divergence.
</div>
