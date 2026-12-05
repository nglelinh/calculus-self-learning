---
layout: post
title: "The chain rule and the Jacobian matrix"
chapter: '11'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter11
lesson_type: required
excerpt: "Derivatives of composite functions of several variables, a proof of the chain rule from differentiability, the Jacobian matrix and the chain rule as matrix multiplication; Cobb–Douglas growth accounting."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- differentiate composite functions $z=f(x(t),y(t))$ and $z=f(x(s,t),y(s,t))$;
- prove the chain rule from the definition of differentiability;
- write the Jacobian matrix and state the chain rule as a matrix product.

</div>

## Why this lesson

In practice variables are rarely independent: temperature depends on position, position depends on time; output depends on capital and labour, which change from year to year. The chain rule tells us how the final quantity changes when the underlying variables change. It is also the only tool behind backpropagation (lesson 11_05).

## The chain rule with one parameter

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $x(t)$, $y(t)$ are differentiable at $t$ and $f$ is differentiable at $(x(t),y(t))$, then $z(t)=f(x(t),y(t))$ is differentiable at $t$ and

$$\frac{dz}{dt}=f_x\,\frac{dx}{dt}+f_y\,\frac{dy}{dt}.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $\Delta x=x(t+\Delta t)-x(t)$ and $\Delta y=y(t+\Delta t)-y(t)$. Since $f$ is differentiable (lesson 10_04),

$$\Delta z=f_x\Delta x+f_y\Delta y+\varepsilon(\Delta x,\Delta y)\sqrt{\Delta x^2+\Delta y^2},$$

with $\varepsilon\to0$ as $(\Delta x,\Delta y)\to(0,0)$ (set $\varepsilon(0,0)=0$). Divide by $\Delta t\ne0$:

$$\frac{\Delta z}{\Delta t}=f_x\frac{\Delta x}{\Delta t}+f_y\frac{\Delta y}{\Delta t}\pm\varepsilon\sqrt{\Big(\frac{\Delta x}{\Delta t}\Big)^2+\Big(\frac{\Delta y}{\Delta t}\Big)^2}.$$

As $\Delta t\to0$: $x$ and $y$ are continuous, so $(\Delta x,\Delta y)\to0$ and $\varepsilon\to0$, while the square root tends to the finite value $\sqrt{x\'^2+y\'^2}$. The last term tends to 0, which gives the formula.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $z=x^2y$, $x=\cos t$, $y=\sin t$. By the chain rule:

$$\frac{dz}{dt}=2xy\cdot(-\sin t)+x^2\cos t=-2\cos t\sin^2t+\cos^3t.$$

Direct check: $z=\cos^2t\sin t$, $z\'=-2\cos t\sin^2t+\cos^3t$. They agree.
</div>

## Several parameters

If $x=x(s,t)$ and $y=y(s,t)$, hold one parameter fixed and apply theorem 1:

$$z_s=f_x\,x_s+f_y\,y_s,\qquad z_t=f_x\,x_t+f_y\,y_t.$$

<div class="textbook-example" markdown="1">
**Example 2 (Polar coordinates).** With $x=r\cos\theta$, $y=r\sin\theta$:

$$z_r=f_x\cos\theta+f_y\sin\theta,\qquad z_\theta=-f_x\,r\sin\theta+f_y\,r\cos\theta.$$

For $f=x^2+y^2$: $z_r=2x\cos\theta+2y\sin\theta=2r$, as expected from $z=r^2$.
</div>

{% include reel.html src="chain-rule-jacobian.mp4" caption="The chain rule and the Jacobian matrix: a point moving on a circle, a small grid cell passing through G and then F, area scale factors multiplying, a numerical check, the path diagram, matrix multiplication, polar coordinates and growth rates (silent video, about 3 minutes 12 seconds)." %}

## The Jacobian matrix

<div class="textbook-definition" markdown="1">
**Definition.** For a differentiable $F=(F_1,\dots,F_m):\mathbb R^n\to\mathbb R^m$, the **Jacobian matrix** is the $m\times n$ matrix

$$J_F=\begin{pmatrix}\dfrac{\partial F_1}{\partial x_1}&\cdots&\dfrac{\partial F_1}{\partial x_n}\\\vdots&&\vdots\\\dfrac{\partial F_m}{\partial x_1}&\cdots&\dfrac{\partial F_m}{\partial x_n}\end{pmatrix}.$$

When $m=n$, its determinant is called the **Jacobian**.
</div>

The Jacobian matrix is the best linear approximation of $F$ near a point: $F(a+h)\approx F(a)+J_F(a)h$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Chain rule in matrix form).** If $G$ is differentiable at $a$ and $F$ is differentiable at $G(a)$, then

$$J_{F\circ G}(a)=J_F(G(a))\,J_G(a).$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** The entry in row $i$, column $j$ of the left side is $\partial(F_i\circ G)/\partial x_j$. Apply the chain rule (with several intermediate variables $u_k=G_k$; the proof is the same as for theorem 1) to the scalar function $F_i(u_1,\dots,u_p)$:

$$\frac{\partial(F_i\circ G)}{\partial x_j}=\sum_{k=1}^p\frac{\partial F_i}{\partial u_k}\frac{\partial G_k}{\partial x_j},$$

which is exactly entry $(i,j)$ of the product $J_F J_G$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $G(r,\theta)=(r\cos\theta,r\sin\theta)$ has

$$J_G=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix},\qquad\det J_G=r.$$

A small cell $dr\,d\theta$ is mapped to a cell of area about $r\,dr\,d\theta$; we will use this in chapter 13. Example 2 is just $(z_r\ z_\theta)=(f_x\ f_y)\,J_G$.
</div>

## Application: growth accounting (economics)

For the Cobb–Douglas production function $Q=AK^{0.3}L^{0.7}$, capital $K(t)$ and labour $L(t)$ change over time. The chain rule gives

$$\frac{Q'}{Q}=\frac{A'}{A}+0.3\,\frac{K'}{K}+0.7\,\frac{L'}{L}.$$

If capital grows 5% a year, labour 1% a year and $A$ is constant, output grows about $0.3\cdot5+0.7\cdot1=2.2$% a year. Observed growth beyond this is attributed to $A$, called total factor productivity.

## Exercises

**Basic.**

1. $z=e^{xy}$, $x=t^2$, $y=t^3$. Find $dz/dt$ with the chain rule and check directly.
2. $w=xyz$, $x=t$, $y=t^2$, $z=t^3$. Find $dw/dt$.

<details markdown="1">
<summary>Answers</summary>

1. $dz/dt=ye^{xy}\cdot2t+xe^{xy}\cdot3t^2=5t^4e^{t^5}$, matching $z=e^{t^5}$.
2. $yz\cdot1+xz\cdot2t+xy\cdot3t^2=t^5+2t^5+3t^5=6t^5$.

</details>

**Intermediate.**

3. Find the Jacobian matrix and the Jacobian of $(u,v)=(x+y,\,xy)$.
4. Show that $u(x,t)=f(x-ct)$ satisfies $u_t+c\,u_x=0$ for every differentiable $f$ (the transport equation).
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\begin{pmatrix}1&1\\\\y&x\end{pmatrix}$, Jacobian $x-y$.
4. With $s=x-ct$: $u_t=f\'(s)\cdot(-c)$, $u_x=f\'(s)$, so $u_t+cu_x=0$.
{: start="3"}

</details>

**Advanced.**

5. (Euler's theorem on homogeneous functions.) If $f(tx,ty)=t^nf(x,y)$ for all $t>0$, then $xf_x+yf_y=nf$. Check it for Cobb–Douglas $K^{0.3}L^{0.7}$.
6. With $x=r\cos\theta$, $y=r\sin\theta$, show that $f_x^2+f_y^2=z_r^2+\dfrac{1}{r^2}z_\theta^2$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Differentiate both sides in $t$ and set $t=1$: $xf_x+yf_y=nf$. Cobb–Douglas has $n=1$: $KQ_K+LQ_L=Q$, so paying each factor its marginal product uses up exactly the output.
6. From example 2, $z_r^2+z_\theta^2/r^2=(f_x\cos\theta+f_y\sin\theta)^2+(-f_x\sin\theta+f_y\cos\theta)^2=f_x^2+f_y^2$.
{: start="5"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\dfrac{dz}{dt}=f_xx\'+f_yy\'$; the proof uses the differentiability of $f$.
- Several parameters: hold the others fixed and use the same formula.
- The Jacobian matrix collects all partial derivatives; the chain rule is $J_{F\circ G}=J_F\,J_G$.
- Polar coordinates have Jacobian $r$; Cobb–Douglas gives the growth-accounting formula.
</div>
