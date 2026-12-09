---
layout: post
title: "Higher partial derivatives and Schwarz's theorem"
chapter: '10'
order: 5
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "Second and higher partial derivatives; Schwarz's theorem on mixed partials with proof and a counterexample; the Laplace, heat and wave equations; the Hessian matrix and the Laplacian in image processing."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the second partial derivatives $f_{xx}$, $f_{xy}$, $f_{yx}$, $f_{yy}$ and higher ones;
- state and prove Schwarz's theorem and know when it does not apply;
- check whether a function satisfies the Laplace, heat or wave equation;
- understand the role of the Hessian matrix.

</div>

## Why this lesson

The second derivative of a function of one variable measures curvature and classifies extrema. For several variables the second derivatives form the **Hessian matrix**, the basis of classifying extrema (chapter 12) and of second-order optimisation methods. The basic laws of physics (heat, waves, electric potential) are all equations in second partial derivatives.

## Second partial derivatives

![Schwarz's theorem: f_xy = f_yx]({{ site.baseurl }}/img/chapter10/10_05_schwarz_symmetry.svg)
*Symmetry of mixed partials $f_{xy} = f_{yx}$ reflects matching second differences around an infinitesimal rectangle.*

<div class="textbook-definition" markdown="1">
**Definition.** Take partial derivatives of the partial derivatives:

$$f_{xx}=\frac{\partial^2f}{\partial x^2},\quad f_{yy}=\frac{\partial^2f}{\partial y^2},\quad f_{xy}=(f_x)_y=\frac{\partial^2f}{\partial y\,\partial x},\quad f_{yx}=(f_y)_x=\frac{\partial^2f}{\partial x\,\partial y}.$$

$f_{xy}$ and $f_{yx}$ are the **mixed partial derivatives**.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $f=x^3y^2+e^{xy}$. Then $f_x=3x^2y^2+ye^{xy}$, $f_y=2x^3y+xe^{xy}$, and

$$f_{xx}=6xy^2+y^2e^{xy},\quad f_{yy}=2x^3+x^2e^{xy},\quad f_{xy}=6x^2y+e^{xy}+xye^{xy}=f_{yx}.$$

</div>

The two mixed partials agreeing is no accident.

## Schwarz's theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Schwarz, also called Clairaut).** If $f_{xy}$ and $f_{yx}$ exist near $(a,b)$ and are continuous at $(a,b)$, then $f_{xy}(a,b)=f_{yx}(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Consider the "double difference" for small $h\ne0$:

$$\Delta(h)=f(a+h,b+h)-f(a+h,b)-f(a,b+h)+f(a,b).$$

*First way.* Let $\varphi(x)=f(x,b+h)-f(x,b)$, so $\Delta=\varphi(a+h)-\varphi(a)$. By the mean value theorem, $\Delta=h\varphi\'(a+\theta_1h)=h\big[f_x(a+\theta_1h,b+h)-f_x(a+\theta_1h,b)\big]$. Applying the mean value theorem again to $y\mapsto f_x(a+\theta_1h,y)$: $\Delta=h^2f_{xy}(a+\theta_1h,b+\theta_2h)$.

*Second way.* Let $\psi(y)=f(a+h,y)-f(a,y)$, so $\Delta=\psi(b+h)-\psi(b)$, and the same argument gives $\Delta=h^2f_{yx}(a+\theta_3h,b+\theta_4h)$.

So $f_{xy}(a+\theta_1h,b+\theta_2h)=f_{yx}(a+\theta_3h,b+\theta_4h)$. As $h\to0$ both points tend to $(a,b)$, and continuity gives $f_{xy}(a,b)=f_{yx}(a,b)$.
</div>

Consequence: for a function with continuous partial derivatives of order $n$, the order of differentiation does not matter. A function of two variables has only $3$ distinct second derivatives and $4$ distinct third derivatives ($f_{xxx}$, $f_{xxy}$, $f_{xyy}$, $f_{yyy}$).

<div class="textbook-example" markdown="1">
**Example 2 (A counterexample).** $f(x,y)=\dfrac{xy(x^2-y^2)}{x^2+y^2}$, $f(0,0)=0$. For fixed $y$, $f_x(0,y)=\lim_{h\to0}\tfrac{f(h,y)}h=\lim_{h\to0}\tfrac{y(h^2-y^2)}{h^2+y^2}=-y$, so $f_{xy}(0,0)=-1$. Likewise $f_y(x,0)=x$, so $f_{yx}(0,0)=1$. The mixed partials differ; Schwarz's theorem does not apply because $f_{xy}$ is not continuous at the origin.
</div>

## The classical partial differential equations

<div class="content-box insight-box textbook-block" markdown="1">
- **Laplace** $u_{xx}+u_{yy}=0$ (electric potential, steady temperature). Its solutions are **harmonic** functions: $x^2-y^2$, $e^x\sin y$, $\ln(x^2+y^2)$ (away from the origin).
- **Heat** $u_t=k\,u_{xx}$: $u=e^{-kt}\sin x$ (lesson 10_03).
- **Wave** $u_{tt}=c^2u_{xx}$: $u=F(x-ct)+G(x+ct)$ for any twice-differentiable $F$, $G$ (d'Alembert's solution): two waves travelling in opposite directions at speed $c$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $u=\ln(x^2+y^2)$: $u_x=\tfrac{2x}{x^2+y^2}$, $u_{xx}=\tfrac{2(y^2-x^2)}{(x^2+y^2)^2}$; by symmetry $u_{yy}=\tfrac{2(x^2-y^2)}{(x^2+y^2)^2}$. The sum is 0: $u$ is harmonic away from the origin. Up to a constant, this is the potential of a long charged straight wire.
</div>

## Applications

**Machine learning: the Hessian matrix.** The matrix $H=\begin{pmatrix}f_{xx}&f_{xy}\\\\f_{yx}&f_{yy}\end{pmatrix}$ describes the curvature of a loss. By Schwarz's theorem $H$ is symmetric, so it has real eigenvalues and perpendicular principal directions of curvature. Newton's method in several variables uses the step $-H^{-1}\nabla f$; in deep learning $H$ is approximated (Adam, K-FAC) because it is too large to compute in full.

**Image processing: the Laplacian.** For an image $u(i,j)$, the difference $u_{xx}\approx u(i+1,j)-2u(i,j)+u(i-1,j)$ (add two Taylor expansions, lesson 08_01) gives the discrete Laplacian with kernel $\begin{pmatrix}0&1&0\\\\1&-4&1\\\\0&1&0\end{pmatrix}$. It is large where the intensity changes abruptly, so it is used for edge detection and sharpening.

## Exercises

**Basic.**

1. Find all second partial derivatives of $f=x^4-3x^2y^3$.
2. Find all second partial derivatives of $f=\sin(x+2y)$.

<details markdown="1">
<summary>Answers</summary>

1. $f_{xx}=12x^2-6y^3$, $f_{yy}=-18x^2y$, $f_{xy}=f_{yx}=-18xy^2$.
2. $f_{xx}=-\sin(x+2y)$, $f_{xy}=f_{yx}=-2\sin(x+2y)$, $f_{yy}=-4\sin(x+2y)$.

</details>

**Intermediate.**

3. Which are harmonic: $x^3-3xy^2$, $x^2+y^2$, $e^{-y}\cos x$?
4. For $k>0$, find $\lambda$ so that $u=e^{\lambda t}\sin(3x)$ satisfies $u_t=k\,u_{xx}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $x^3-3xy^2$: $6x-6x=0$, harmonic. $x^2+y^2$: $2+2\ne0$. $e^{-y}\cos x$: $-e^{-y}\cos x+e^{-y}\cos x=0$, harmonic.
4. $\lambda=-9k$: higher frequencies die out faster.
{: start="3"}

</details>

**Advanced.**

5. Check the limits of example 2 in detail, and show that $f_{xy}$ is not continuous at the origin.
6. Show that if $u(x,y)$ is harmonic then so is $u_x$ (assume $u$ has continuous third partial derivatives).
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. For $(x,y)\ne(0,0)$ a direct computation gives $f_{xy}=\tfrac{x^6+9x^4y^2-9x^2y^4-y^6}{(x^2+y^2)^3}$. Along the $x$-axis it equals 1 and along the $y$-axis $-1$: no limit at the origin.
6. $(u_x)_{xx}+(u_x)_{yy}=(u_{xx}+u_{yy})_x=0$, swapping the order of differentiation by Schwarz's theorem.
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 10)

Ten Multivariable Limits, Partial Derivatives, and Differentials problems from Demidovich (Ch. 6, Sec. 1–7):

1. Find the domain of $z = \sqrt{1 - x^2 - y^2} + \ln(x + y)$.
2. Show that $\lim_{(x,y)\to(0,0)}\dfrac{xy}{x^2 + y^2}$ does not exist.
3. Compute $f_x, f_y$ for $f(x, y) = \arctan\dfrac{y}{x}$ ($x \ne 0$).
4. Verify Laplace's equation $u_{xx} + u_{yy} = 0$ for $u = \ln(x^2 + y^2)$ ($(x, y) \ne (0, 0)$).
5. Find the tangent plane to $z = x^2 + y^2$ at $(1, -2, 5)$.
6. Find the total differential $dz$ of $z = x^y$ ($x > 0$).
7. Approximate $\sqrt{(3.02)^2 + (3.97)^2}$ using differentials around $(3, 4)$.
8. Verify $f_{xy} = f_{yx}$ for $f(x, y) = x^2\sin y + y e^x$.
9. Verify Euler's theorem $x u_x + y u_y = n u$ for $u = \dfrac{x^3 + y^3}{x + y}$.
10. Compute $z_{xy}$ for $z = \ln(x^2 + y)$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 10)</summary>

1. $x^2 + y^2 \le 1$ and $x + y > 0$.
2. Along $y = kx$, the limit is $k/(1+k^2)$, depending on $k$.
3. $f_x = -y/(x^2+y^2)$, $f_y = x/(x^2+y^2)$.
4. $u_{xx} = -u_{yy} = 2(y^2 - x^2)/(x^2+y^2)^2$.
5. $2x - 4y - z = 5$.
6. $y x^{y-1}\,dx + x^y\ln x\,dy$.
7. $4.988$.
8. $2x\cos y + e^x$.
9. Homogeneous of degree $n = 2$, so $x u_x + y u_y = 2u$.
10. $-2x/(x^2+y)^2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Second derivatives: $f_{xx}$, $f_{yy}$ and the two mixed partials $f_{xy}$, $f_{yx}$.
- Schwarz: if the mixed partials are continuous then $f_{xy}=f_{yx}$; counterexample $\tfrac{xy(x^2-y^2)}{x^2+y^2}$.
- The Laplace, heat and wave equations use second partial derivatives.
- The symmetric Hessian describes curvature; the discrete Laplacian detects edges in images.
</div>
