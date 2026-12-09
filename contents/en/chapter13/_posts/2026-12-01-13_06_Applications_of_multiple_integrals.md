---
layout: post
title: "Applications of multiple integrals"
chapter: '13'
order: 6
lang: en
categories:
- chapter13
lesson_type: required
excerpt: "Mass, centre of mass and moment of inertia of a lamina; joint densities, probabilities and expectations in several variables; a proof of the Gaussian integral with polar coordinates and the normalisation of the two-dimensional normal distribution."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the mass, centre of mass and moment of inertia of a lamina with varying density;
- compute probabilities and expectations from a joint density;
- prove $\int_0^\infty e^{-x^2}dx=\tfrac{\sqrt\pi}2$ and normalise the two-dimensional normal distribution.

</div>

## Why this lesson

Multiple integrals are the common language of mechanics (mass, centre of mass, inertia) and probability (densities, expectations). This lesson also contains one of the most beautiful computations in calculus: the Gaussian integral, which has no elementary antiderivative but becomes easy in two dimensions.

## Mass and centre of mass

![Gaussian integral via 2D polar coordinates]({{ site.baseurl }}/img/chapter13/13_06_multiple_integral_apps.svg)
*Squaring the 1D Gaussian integral to $\mathbb{R}^2$ and switching to polar coordinates yields $I^2 = \pi$, so $I = \sqrt{\pi}$.*

A lamina occupying $D$ with density $\rho(x,y)$ has

$$m=\iint_D\rho\,dA,\qquad\bar x=\frac1m\iint_Dx\rho\,dA,\qquad\bar y=\frac1m\iint_Dy\rho\,dA,\qquad I_0=\iint_D(x^2+y^2)\rho\,dA.$$

<div class="textbook-example" markdown="1">
**Example 1.** The triangular lamina with vertices $(0,0)$, $(1,0)$, $(0,2)$ and density $\rho=1+3x+y$. The region is $0\le x\le1$, $0\le y\le2-2x$:

$$m=\int_0^1\int_0^{2-2x}(1+3x+y)\,dy\,dx=\frac83,\qquad\bar x=\frac38,\qquad\bar y=\frac{11}{16}.$$

(A Riemann-sum check on a $2000\times2000$ grid gives $2.6676$, $0.3750$, $0.6877$.) The geometric centroid of the triangle is $(\tfrac13,\tfrac23)$; the higher density at larger $x$, $y$ pulls the centre of mass that way.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** A uniform half-disc $x^2+y^2\le R^2$, $y\ge0$: by symmetry $\bar x=0$, and

$$\bar y=\frac{1}{\pi R^2/2}\int_0^\pi\int_0^Rr\sin\theta\cdot r\,dr\,d\theta=\frac{2}{\pi R^2}\cdot\frac{R^3}3\cdot2=\frac{4R}{3\pi}.$$

</div>

## Probability and expectation

If $(X,Y)$ has joint density $p\ge0$ with $\iint p\,dA=1$, then $P((X,Y)\in D)=\iint_Dp\,dA$ and $E[g(X,Y)]=\iint g\,p\,dA$.

<div class="textbook-example" markdown="1">
**Example 3.** $p=4xy$ on $[0,1]^2$. Check: $\iint4xy\,dA=4\cdot\tfrac12\cdot\tfrac12=1$. $E[X]=\iint x\cdot4xy\,dA=4\cdot\tfrac13\cdot\tfrac12=\tfrac23$. $P(X+Y\le1)=\int_0^1\int_0^{1-x}4xy\,dy\,dx=\int_0^12x(1-x)^2\,dx=\tfrac16$.
</div>

## The Gaussian integral

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $\displaystyle\int_0^\infty e^{-x^2}dx=\frac{\sqrt\pi}2$, and hence $\displaystyle\int_{-\infty}^\infty e^{-x^2/2}dx=\sqrt{2\pi}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $I(R)=\int_0^Re^{-x^2}dx$; the improper integral converges (lesson 05_05), with limit $I$. By lesson 13_01 (separable functions), $I(R)^2=\iint_{S_R}e^{-(x^2+y^2)}dA$ with $S_R=[0,R]^2$. Let $Q_R$ be the quarter disc of radius $R$ in the first quadrant. Since $Q_R\subset S_R\subset Q_{R\sqrt2}$ and the integrand is positive,

$$\iint_{Q_R}e^{-(x^2+y^2)}dA\le I(R)^2\le\iint_{Q_{R\sqrt2}}e^{-(x^2+y^2)}dA.$$

In polar coordinates, $\iint_{Q_\rho}e^{-(x^2+y^2)}dA=\int_0^{\pi/2}\int_0^\rho e^{-r^2}r\,dr\,d\theta=\tfrac\pi4(1-e^{-\rho^2})$. Both outer sides tend to $\tfrac\pi4$ as $R\to\infty$, so $I^2=\tfrac\pi4$ and $I=\tfrac{\sqrt\pi}2$. The second formula follows by symmetry and the substitution $x=\sqrt2\,u$.
</div>

Consequences: $\Gamma(\tfrac12)=\sqrt\pi$ (lesson 05_06), and the two-dimensional standard normal density $p=\tfrac1{2\pi}e^{-(x^2+y^2)/2}$ has total probability $\tfrac1{2\pi}\int_0^{2\pi}\int_0^\infty e^{-r^2/2}r\,dr\,d\theta=1$.

## Exercises

**Basic.**

1. The lamina $[0,1]^2$ with density $x+y$. Find its mass and $\bar x$.
2. The centre of mass of a uniform quarter disc of radius $R$ in the first quadrant.

<details markdown="1">
<summary>Answers</summary>

1. $m=1$, $\bar x=\tfrac13+\tfrac14=\tfrac7{12}$.
2. $\big(\tfrac{4R}{3\pi},\tfrac{4R}{3\pi}\big)$.

</details>

**Intermediate.**

3. $p=ce^{-x-2y}$ for $x,y\ge0$. Find $c$ and $P(X>Y)$.
4. The moment of inertia about the centre of a uniform disc of radius $R$ and mass $M$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\int e^{-x}\int e^{-2y}=\tfrac12$, so $c=2$. $P(X>Y)=\int_0^\infty e^{-x}(1-e^{-2x})\,dx=1-\tfrac13=\tfrac23$.
4. $\tfrac M{\pi R^2}\cdot2\pi\int_0^Rr^3dr=\tfrac12MR^2$.
{: start="3"}

</details>

**Advanced.**

5. For $(X,Y)$ with the two-dimensional standard normal density, find $E[X^2+Y^2]$ and $P(X^2+Y^2\le r^2)$.
6. Use theorem 1 to compute $\int_{-\infty}^\infty x^2e^{-x^2}dx$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $E=\int_0^\infty r^2e^{-r^2/2}r\,dr=2$; $P=1-e^{-r^2/2}$.
6. By parts with $u=x$, $dv=xe^{-x^2}dx$: $\tfrac12\int e^{-x^2}dx=\tfrac{\sqrt\pi}2$.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Find the mass and center of mass $(\bar x,\bar y)$ of the lamina $0\le x\le1$, $0\le y\le1-x^2$ with density $\rho(x,y)=y$.
8. Find the moment of inertia $I_z$ about the symmetry axis of a homogeneous solid cylinder of radius $R$, height $h$, and mass $M$.
9. Find the center of mass of a homogeneous solid hemisphere $x^2+y^2+z^2\le R^2$, $z\ge0$.
10. Find the moment of inertia $I_z$ about a diameter of a homogeneous solid ball of radius $R$ and mass $M$.
11. Let $(X,Y)$ be uniformly distributed on the triangle $x,y\ge0$, $x+y\le1$. Find $E[XY]$ and $\operatorname{Cov}(X,Y)$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $m=\int_0^1\tfrac{(1-x^2)^2}{2}\,dx=\dfrac{4}{15}$; $\bar x=\dfrac{1}{m}\int_0^1 x\tfrac{(1-x^2)^2}{2}\,dx=\dfrac{5}{16}$; $\bar y=\dfrac{1}{m}\int_0^1\tfrac{(1-x^2)^3}{3}\,dx=\dfrac{4}{7}$.
8. $I_z=\dfrac{M}{\pi R^2 h}\int_0^h\int_0^{2\pi}\int_0^R r^3\,dr\,d\theta\,dz=\dfrac12 MR^2$.
9. By symmetry $\bar x=\bar y=0$; with $V=\tfrac23\pi R^3$, $\bar z=\dfrac{1}{V}\int_0^{2\pi}\int_0^{\pi/2}\int_0^R\rho^3\cos\varphi\sin\varphi\,d\rho\,d\varphi\,d\theta=\dfrac{3R}{8}$.
10. Using $x^2+y^2=\rho^2\sin^2\varphi$: $I_z=\dfrac{M}{\frac43\pi R^3}\cdot2\pi\int_0^\pi\sin^3\varphi\,d\varphi\int_0^R\rho^4\,d\rho=\dfrac25 MR^2$.
11. Joint density $p(x,y)=2$ on the triangle: $E[X]=E[Y]=\tfrac13$, $E[XY]=\int_0^1\int_0^{1-x}2xy\,dy\,dx=\dfrac{1}{12}$, so $\operatorname{Cov}(X,Y)=\dfrac{1}{12}-\dfrac19=-\dfrac{1}{36}$.
{: start="7"}

</details>

## Demidovich Problem Set (Chapter 13)

Ten Double & Triple Integrals problems from Demidovich (Ch. 7, Sec. 1–4):

1. Evaluate $\int_0^1 \int_0^2 (x + y)\,dy\,dx$.
2. Reverse the order of integration in $\int_0^1 dx \int_x^{\sqrt{x}} f(x, y)\,dy$.
3. Evaluate $\iint_D xy\,dx\,dy$ over the region bounded by $y = x^2$ and $y = x$.
4. Use polar coordinates to evaluate $\iint_{x^2+y^2 \le R^2} e^{-(x^2+y^2)}\,dx\,dy$.
5. Find the area of the ellipse $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} \le 1$ via $x = ar\cos\varphi, y = br\sin\varphi$.
6. Find the volume under $z = 4 - x^2 - y^2$ above $z = 0$.
7. Evaluate $\iiint_V z\,dx\,dy\,dz$ over the tetrahedron $x, y, z \ge 0$, $x + y + z \le 1$.
8. Use cylindrical coordinates to find the volume inside $x^2 + y^2 + z^2 \le R^2$ and $x^2 + y^2 \le R x$.
9. Use spherical coordinates to evaluate $\iiint_{x^2+y^2+z^2 \le a^2} \sqrt{x^2+y^2+z^2}\,dx\,dy\,dz$.
10. Compute the polar moment of inertia $I_O = \iint_{x^2+y^2 \le R^2}(x^2 + y^2)\,dx\,dy$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 13)</summary>

1. $3$.
2. $\int_0^1 dy \int_{y^2}^y f(x, y)\,dx$.
3. $1/24$.
4. $\pi(1 - e^{-R^2})$.
5. $\pi ab$.
6. $8\pi$.
7. $1/24$.
8. $\tfrac{2}{3}R^3(\pi - \tfrac{4}{3})$.
9. $\pi a^4$.
10. $\pi R^4 / 2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Mass $\iint\rho$, centre of mass $\tfrac1m\iint x\rho$, moment of inertia $\iint r^2\rho$.
- Probabilities and expectations are integrals of the joint density.
- The Gaussian integral: square it and use polar coordinates, $\int_0^\infty e^{-x^2}=\tfrac{\sqrt\pi}2$.
- The two-dimensional normal distribution is normalised by the same computation.
</div>
