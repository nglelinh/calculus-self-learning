---
layout: post
title: "Taylor's formula in several variables"
chapter: '11'
order: 4
owner: Nguyen Le Linh
lang: en
categories:
- chapter11
lesson_type: required
excerpt: "The second-order approximation with the gradient and the Hessian matrix, proved through the one-variable function g(t)=f(a+th); quadratic forms and critical points; Newton's method in optimisation."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write the second-order Taylor expansion $f(a+h)\approx f(a)+\nabla f(a)\cdot h+\tfrac12h^\top H(a)h$;
- prove it by reducing to one variable;
- use the quadratic approximation to estimate values and understand Newton's method.

</div>

## Why this lesson

The linear approximation (lesson 10_04) is the tangent plane; it cannot see whether the surface bends up or down. The quadratic approximation adds curvature, described by the Hessian matrix. It is the basis for classifying extrema in chapter 12 and for Newton's method in optimisation.

## The formula

With $h=(h_1,h_2)$ and the Hessian matrix $H=\begin{pmatrix}f_{xx}&f_{xy}\\\\f_{xy}&f_{yy}\end{pmatrix}$ (symmetric by Schwarz's theorem):

$$h^\top Hh=f_{xx}h_1^2+2f_{xy}h_1h_2+f_{yy}h_2^2.$$

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Second-order Taylor).** If $f$ has continuous second partial derivatives near $a$, then

$$f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12h^\top H(a)h+R(h),\qquad\frac{R(h)}{\lVert h\rVert^2}\to0\ \text{as}\ h\to0.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Fix a small $h$ and let $g(t)=f(a+th)$, $t\in[0,1]$. By the chain rule,

$$g'(t)=\nabla f(a+th)\cdot h,\qquad g''(t)=h^\top H(a+th)\,h.$$

(Differentiate $g\'(t)=f_xh_1+f_yh_2$ once more and combine $f_{xy}=f_{yx}$.) The one-variable Taylor formula with the Lagrange remainder (lesson 08_01) gives $g(1)=g(0)+g\'(0)+\tfrac12g\'\'(\theta)$ for some $\theta\in(0,1)$. Hence

$$R(h)=\tfrac12h^\top\big(H(a+\theta h)-H(a)\big)h,\qquad\lvert R(h)\rvert\le\tfrac12\lVert H(a+\theta h)-H(a)\rVert\,\lVert h\rVert^2,$$

where the matrix norm is the operator norm. The second derivatives are continuous, so $H(a+\theta h)\to H(a)$ and $R(h)/\lVert h\rVert^2\to0$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $f=e^x\cos y$ at $(0,0)$: $f=1$, $\nabla f=(1,0)$, $H=\begin{pmatrix}1&0\\\\0&-1\end{pmatrix}$. So

$$e^x\cos y\approx1+x+\tfrac12(x^2-y^2).$$

At $(0.1,0.2)$: the approximation gives $1.085$, the true value is $1.08314$; the linear approximation $1.1$ is much worse.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $f=\ln(1+x+2y)$ at $(0,0)$: $\nabla f=(1,2)$, $H=-\begin{pmatrix}1&2\\\\2&4\end{pmatrix}$, so $f\approx(x+2y)-\tfrac12(x+2y)^2$, which is exactly $\ln(1+u)\approx u-u^2/2$ with $u=x+2y$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Preview of chapter 12).** $f=x^2+xy+y^2$ has $\nabla f(0,0)=0$ and $H=\begin{pmatrix}2&1\\\\1&2\end{pmatrix}$ with eigenvalues $1$ and $3$, both positive. Near the origin $f\approx\tfrac12h^\top Hh>0$, so the origin is a minimum.
</div>

## Application: Newton's method (optimisation, machine learning)

Replace $f$ by the quadratic model $m(h)=f(a)+\nabla f\cdot h+\tfrac12h^\top Hh$ and minimise the model: $\nabla m=\nabla f+Hh=0$, so

$$h=-H^{-1}\nabla f.$$

For $L=(w_1-1)^2+10w_2^2$ from $(0,1)$ in lesson 11_02: $\nabla L=(-2,20)$, $H=\operatorname{diag}(2,20)$, $h=(1,-1)$, which lands on the minimum $(1,0)$ in one step, regardless of the elongated level curves. The price is computing $H$ and solving a system with it, which is very expensive with millions of parameters.

**Physics.** Near an equilibrium $\nabla V=0$, the potential energy is $V\approx V_0+\tfrac12h^\top Hh$, so every small oscillation is harmonic, with frequencies set by the eigenvalues of $H$.

## Exercises

**Basic.**

1. Write the second-order expansion of $f=x^2y$ at $(1,1)$ in $h$, $k$, and find the exact remainder.
2. Write the second-order expansion of $\sin(x+y)$ at $(0,0)$.

<details markdown="1">
<summary>Answers</summary>

1. $1+2h+k+h^2+2hk$; the exact value $(1+h)^2(1+k)$ is larger by exactly $h^2k$.
2. $x+y$ (the second-order terms are 0).

</details>

**Intermediate.**

3. Estimate $\sqrt{3.1^2+3.9^2}$ with the first- and second-order approximations of $f=\sqrt{x^2+y^2}$ at $(3,4)$.
4. Take one Newton step for $f=x^4+y^2$ from $(1,1)$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\nabla f=(0.6,0.8)$, $H=\tfrac1{125}\begin{pmatrix}16&-12\\\\-12&9\end{pmatrix}$. First order: $4.98$; second order: $4.98+0.00196=4.98196$; true value $4.98197$.
4. $\nabla f=(4,2)$, $H=\operatorname{diag}(12,2)$, $h=(-1/3,-1)$, new point $(2/3,0)$.
{: start="3"}

</details>

**Advanced.**

5. Prove: if $\nabla f(a)=0$ and $h^\top H(a)h\ge m\lVert h\rVert^2$ for some $m>0$, then $a$ is a strict local minimum.
6. Write the second-order expansion of $f=xyz$ at $(1,1,1)$ and compare with $(1+h)(1+k)(1+l)$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $f(a+h)-f(a)=\tfrac12h^\top Hh+R\ge\big(\tfrac m2-\tfrac{\lvert R\rvert}{\lVert h\rVert^2}\big)\lVert h\rVert^2>0$ for small enough $h\ne0$.
6. $1+(h+k+l)+(hk+kl+lh)$; the exact function only adds $hkl$.
{: start="5"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $f(a+h)\approx f(a)+\nabla f\cdot h+\tfrac12h^\top Hh$, with error $o(\lVert h\rVert^2)$.
- Proof: apply one-variable Taylor to $g(t)=f(a+th)$.
- At a critical point, the sign of $h^\top Hh$ decides the type of extremum.
- Newton: $h=-H^{-1}\nabla f$, exact in one step for quadratics.
</div>
