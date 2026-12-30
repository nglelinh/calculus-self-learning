---
layout: post
title: "Critical points and the Hessian test"
chapter: '12'
order: 1
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "Fermat's theorem in several variables, the second-derivative test with the Hessian determinant and its proof, eigenvalues and saddle points; maximising profit for two products and saddle points in deep learning."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- find critical points by solving $\nabla f=0$;
- classify minima, maxima and saddle points with $D=f_{xx}f_{yy}-f_{xy}^2$ or the eigenvalues of the Hessian;
- prove the test from the second-order Taylor formula;
- recognise the cases where the test is inconclusive.

</div>

## Why this lesson

In one variable, extrema occur where $f'=0$, and the sign of $f''$ tells a valley from a peak. Two variables add a third possibility: a **saddle point**, curving up in one direction and down in another. In deep learning, most critical points of a loss function are saddle points rather than minima.

## The necessary condition

![Hessian classification: local minimum vs saddle point]({{ site.baseurl }}/img/chapter12/12_01_critical_points_hessian.svg)
*Closed elliptical contours when $\det H > 0, f_{xx} > 0$ (local min, left) versus hyperbolic contours when $\det H < 0$ (saddle, right).*

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Fermat).** If $f$ has a local extremum at an interior point $a$ and has partial derivatives there, then $\nabla f(a)=0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The one-variable function $g(t)=f(a+te_1)$ has a local extremum at $t=0$, so $g'(0)=f_x(a)=0$ (Fermat's theorem in one variable). Similarly $f_y(a)=0$.
</div>

A point with $\nabla f=0$ is a **critical point** (or stationary point). The condition is only necessary: $f=xy$ has $\nabla f(0,0)=0$ but the origin is not an extremum.

## The second-derivative test

<div class="textbook-theorem" markdown="1">
**Theorem 2.** Suppose $f$ has continuous second partial derivatives near a critical point $a$, and let $D=f_{xx}f_{yy}-f_{xy}^2$ at $a$.

1. $D>0$, $f_{xx}>0$: local minimum.
2. $D>0$, $f_{xx}<0$: local maximum.
3. $D<0$: saddle point.
4. $D=0$: inconclusive.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By lesson 11_04, since $\nabla f(a)=0$: $f(a+h)-f(a)=\tfrac12Q(h)+R(h)$ with $Q(h)=h^\top Hh$ and $R(h)/\lVert h\rVert^2\to0$. Write $h=(p,q)$, $A=f_{xx}$, $B=f_{xy}$, $C=f_{yy}$. When $A\ne0$, complete the square:

$$Q=Ap^2+2Bpq+Cq^2=A\Big(p+\frac BAq\Big)^2+\frac DAq^2.$$

(1) If $A>0$ and $D>0$, then $Q(h)>0$ for $h\ne0$. On the unit circle $Q$ is continuous, so it has a minimum $m>0$; since $Q$ is homogeneous of degree two, $Q(h)\ge m\lVert h\rVert^2$. Then $f(a+h)-f(a)\ge\big(\tfrac m2-\tfrac{\lvert R\rvert}{\lVert h\rVert^2}\big)\lVert h\rVert^2>0$ for small enough $h\ne0$.

(2) Apply (1) to $-f$.

(3) If $D<0$, $Q$ takes both signs: for $A\ne0$, $q=0$ gives $Q=Ap^2$ with the sign of $A$, and $p=-Bq/A$ gives $Q=Dq^2/A$ with the opposite sign; for $A=0$, $B\ne0$ and $Q(p,q)=q(2Bp+Cq)$ changes sign. Along a direction $u$ with $Q(u)>0$, $f(a+tu)-f(a)=t^2\big(\tfrac12Q(u)+R(tu)/t^2\big)>0$ for small $t$; along a direction with $Q<0$ the difference is negative. So $a$ is a saddle point.

(4) See example 2.
</div>

In terms of eigenvalues: the symmetric $H$ has two real eigenvalues $\lambda_1$, $\lambda_2$ with $D=\lambda_1\lambda_2$. Both positive: minimum; both negative: maximum; opposite signs: saddle. This extends directly to $n$ variables.

{% include reel.html src="saddle-point-hessian.mp4" caption="Saddle points and the Hessian: z = x² − y² has a horizontal tangent plane yet curves up along x and down along y; curvature in every direction, the three kinds of critical points, the xy saddle, the D test, the example x³ − 3x + y² and a ball rolling off the saddle (silent video, about 3 minutes 4 seconds)." %}

{% include interactive-frame.html path="interactives/chapter12/hessian-classifier-en.html" title="The Hessian and the type of a critical point" description="Drag the point to see the Hessian, its eigenvalues and the type; an all-green background means a convex function." height="720px" %}

<div class="textbook-example" markdown="1">
**Example 1.** $f=x^3-3x+y^2$. $\nabla f=(3x^2-3,2y)=0$ gives $(\pm1,0)$. $H=\operatorname{diag}(6x,2)$.

- $(1,0)$: $D=12>0$, $f_{xx}=6>0$: minimum, $f=-2$.
- $(-1,0)$: $D=-12<0$: saddle point.
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($D=0$).** $x^4+y^4$ and $x^4-y^4$ both have $H(0,0)=0$, $D=0$. The first has a minimum at the origin, the second a saddle point. Second order carries no information here; higher-order terms decide.
</div>

{% include reel.html src="peano-surface-obsidian3d.mp4" caption="The Peano Surface f(x, y) = (y − x²)(y − 3x²) (Obsidian 3D): Giuseppe Peano’s classic 1899 counterexample when det H(0, 0) = 0 — every straight line through the origin curves upward, yet a hidden crimson valley between y = x² and y = 3x² drops below zero along y = 2x²." %}

<div class="textbook-example" markdown="1">
**Example 3.** $f=x^3+y^3-3xy$. $\nabla f=(3x^2-3y,3y^2-3x)=0$ gives $y=x^2$, $x^4=x$, so $(0,0)$ and $(1,1)$. $H=\begin{pmatrix}6x&-3\\\\-3&6y\end{pmatrix}$.

- $(0,0)$: $D=-9$: saddle point.
- $(1,1)$: $D=36-9=27>0$, $f_{xx}=6>0$: minimum, $f=-1$.
</div>

## Applications

**Economics: profit from two products.** A firm's profit is $P(x,y)=-x^2-y^2+xy+10x+4y$ (in millions) as a function of the output of two goods. $\nabla P=(-2x+y+10,\,-2y+x+4)=0$ gives $(x,y)=(8,6)$. $H=\begin{pmatrix}-2&1\\\\1&-2\end{pmatrix}$, $D=3>0$, $P_{xx}<0$: maximum, $P(8,6)=52$.

**Machine learning: saddle points.** With $n$ parameters, a critical point is a minimum only if all $n$ Hessian eigenvalues are positive. If each sign were "random", the chance would be about $2^{-n}$, so in high dimensions saddle points are far more common than minima. Noisy gradient descent (SGD) usually escapes a saddle point along a direction with a negative eigenvalue.

## Exercises

**Basic.**

1. Find and classify the critical points of $f=x^2+y^2-2x+4y$.
2. Show that the origin is a saddle point of $f=xy$.

<details markdown="1">
<summary>Answers</summary>

1. $(1,-2)$, $D=4>0$, $f_{xx}=2>0$: minimum $f=-5$.
2. $H=\begin{pmatrix}0&1\\\\1&0\end{pmatrix}$, $D=-1<0$. Along $y=x$, $f=x^2>0$; along $y=-x$, $f=-x^2<0$.

</details>

**Intermediate.**

3. Find and classify the critical points of $f=x^2+xy+y^2-3x$.
4. Find and classify the critical points of $f=x^3-12x+y^2$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $2x+y=3$, $x+2y=0$ give $(2,-1)$; $D=3>0$, $f_{xx}=2$: minimum $f=-3$.
4. $(2,0)$: $D=24>0$, minimum $f=-16$. $(-2,0)$: $D=-24$, saddle point.
{: start="3"}

</details>

**Advanced.**

5. Prove that the quadratic form $Ap^2+2Bpq+Cq^2$ is positive for all $(p,q)\ne0$ if and only if $A>0$ and $AC-B^2>0$.
6. (Peano's example.) $f=(y-x^2)(y-2x^2)$. Show that on every line through the origin $f$ has a minimum at the origin, but the origin is not a local minimum of $f$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Forward: $(p,q)=(1,0)$ gives $A>0$; $p=-Bq/A$, $q=1$ gives $D/A>0$. Backward: the completed square in the proof.
6. On $y=mx$ with $m\ne0$: $f=m^2x^2-3mx^3+2x^4>0$ for small $x\ne0$; on $y=0$: $f=2x^4$; on $x=0$: $f=y^2$. But on $y=1.5x^2$: $f=(0.5x^2)(-0.5x^2)<0$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Find and classify the critical points of $f(x,y)=x^3+y^3-3xy$.
8. Find and classify the critical points of $f(x,y)=(2x^2+y^2)e^{-x^2-y^2}$.
9. Find and classify the critical points of $f(x,y)=x^4+y^4-2x^2+4xy-2y^2$.
10. Find all values of the parameter $a\in\mathbb R$ such that $(0,0)$ is a strict local minimum of $f(x,y)=x^2+axy+2y^2+x^3$.
11. Show that $f(x,y)=x^2+xy+y^2+x-y+1$ has a unique critical point and that it is a global minimum on $\mathbb R^2$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $(0,0)$ has $D=-9<0$: saddle point; $(1,1)$ has $D=27>0$, $f_{xx}=6>0$: local minimum $f(1,1)=-1$.
8. $(0,0)$: $D=8>0$, $f_{xx}=4>0$ (local min $0$); $(\pm1,0)$: $D=16e^{-2}>0$, $f_{xx}=-8e^{-1}<0$ (local max $2/e$); $(0,\pm1)$: $D=-8e^{-2}<0$ (saddle $1/e$).
9. Adding $f_x=0$ and $f_y=0$ gives $x^3+y^3=0\Rightarrow y=-x$. At $(\pm\sqrt2,\mp\sqrt2)$: $D=384>0$, $f_{xx}=20>0$ (local min $-8$). At $(0,0)$: $D=0$; along $y=x$ we have $f=2x^4>0$, while along $y=-x$ we have $f=2x^4-8x^2<0$ for small $x\ne0$, so $(0,0)$ is a saddle point.
10. $D=8-a^2>0\iff \lvert a\rvert<2\sqrt2$. When $a=\pm2\sqrt2$, along $x\pm\sqrt2\,y=0$ we get $f=x^3$, which changes sign near $0$; hence the necessary and sufficient condition is $\lvert a\rvert<2\sqrt2$.
11. The unique critical point is $(-1,1)$. Writing $f(x,y)=\tfrac12(x+y)^2+\tfrac12(x+1)^2+\tfrac12(y-1)^2\ge0=f(-1,1)$ proves it is the global minimum.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Necessary condition: $\nabla f=0$.
- $D=f_{xx}f_{yy}-f_{xy}^2$: $D>0$ gives an extremum (the sign of $f_{xx}$ decides which), $D<0$ a saddle, $D=0$ is inconclusive.
- Equivalently: the signs of the Hessian eigenvalues.
- In high dimensions, saddle points are much more common than minima.
</div>
