---
layout: post
title: "Derivatives of inverse, implicit and parametric functions"
chapter: '02'
order: 3
owner: Nguyen Le Linh
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "The inverse function rule, derivatives of ln, arcsin and arctan; implicit differentiation; parametric curves; logarithmic differentiation and elasticity."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- use $(f^{-1})\'(y)=\dfrac1{f\'(x)}$ to derive the derivatives of $\ln x$, $\arcsin x$, $\arctan x$;
- find $y\'$ when $y$ is given implicitly by an equation $F(x,y)=0$;
- find the slope of a parametric curve $x=x(t)$, $y=y(t)$;
- use logarithmic differentiation for functions $u(x)^{v(x)}$ and compute elasticities in economics.

</div>

## Why this lesson

The circle $x^2+y^2=25$ is not the graph of a function $y=f(x)$, yet it has a tangent line at $(3,4)$. The path of a thrown ball is given in time: $x(t)$, $y(t)$. The function $\arctan x$ is defined as an inverse, with no explicit formula to feed into last lesson's rules. All three need a way to differentiate without an explicit formula $y=f(x)$.

## Derivative of an inverse function

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $f$ be continuous and strictly monotone on an interval, differentiable at $x$ with $f\'(x)\ne0$. Then $f^{-1}$ is differentiable at $y=f(x)$ and

$$(f^{-1})'(y)=\frac1{f'(x)}=\frac{1}{f'(f^{-1}(y))}.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $g=f^{-1}$; $g$ is continuous (the inverse of a continuous monotone function). For $k\ne0$ let $h=g(y+k)-g(y)$; since $g$ is injective, $h\ne0$, and $h\to0$ as $k\to0$. We have $f(x+h)=y+k$, so

$$\frac{g(y+k)-g(y)}k=\frac{h}{f(x+h)-f(x)}=\frac1{\dfrac{f(x+h)-f(x)}h}\to\frac1{f'(x)} .$$

</div>

Geometrically: the graph of $f^{-1}$ is the reflection of the graph of $f$ in $y=x$ (lesson 00_02), so slopes become reciprocals.

<div class="textbook-example" markdown="1">
**Example 1.**

- $y=\ln x$ is the inverse of $x=e^y$. So $(\ln x)\'=\dfrac1{e^y}=\dfrac1x$.
- $y=\arcsin x$, $x=\sin y$ with $y\in(-\tfrac\pi2,\tfrac\pi2)$. So $(\arcsin x)\'=\dfrac1{\cos y}=\dfrac1{\sqrt{1-x^2}}$ (positive root since $\cos y>0$).
- $y=\arctan x$, $x=\tan y$. So $(\arctan x)\'=\cos^2y=\dfrac1{1+\tan^2y}=\dfrac1{1+x^2}$.
- $a^x=e^{x\ln a}$, so $(a^x)\'=a^x\ln a$. With $x^\alpha=e^{\alpha\ln x}$ ($x>0$): $(x^\alpha)\'=x^\alpha\cdot\tfrac\alpha x=\alpha x^{\alpha-1}$.
</div>

## Implicit differentiation

When $y$ is a function of $x$ given by $F(x,y)=0$, differentiate both sides with respect to $x$, treating $y=y(x)$ and using the chain rule on every expression containing $y$, then solve for $y\'$.

<div class="textbook-example" markdown="1">
**Example 2.** Tangent to the circle $x^2+y^2=25$ at $(3,4)$.

Differentiate: $2x+2y\,y\'=0$, so $y\'=-\dfrac xy$. At $(3,4)$: $y\'=-\tfrac34$. Tangent $y=4-\tfrac34(x-3)$. Geometric check: the radius to $(3,4)$ has slope $\tfrac43$, perpendicular to the tangent since $\tfrac43\cdot\left(-\tfrac34\right)=-1$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** Folium of Descartes $x^3+y^3=6xy$. Find $y\'$ at $(3,3)$.

Differentiate: $3x^2+3y^2y\'=6y+6xy\'$. Solve: $y\'(3y^2-6x)=6y-3x^2$, $y\'=\dfrac{2y-x^2}{y^2-2x}$. At $(3,3)$: $y\'=\dfrac{6-9}{9-6}=-1$.
</div>

## Parametric curves

<div class="textbook-theorem" markdown="1">
**Theorem 2.** For a curve $x=x(t)$, $y=y(t)$ with $x,y$ differentiable and $x\'(t)\ne0$,

$$\frac{dy}{dx}=\frac{y'(t)}{x'(t)} .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Since $x\'(t)\ne0$ and $x\'$ is continuous near $t$ (an extra assumption), $x(t)$ is strictly monotone near $t$ and has an inverse $t=t(x)$. Then $y=y(t(x))$, and by the chain rule and Theorem 1, $\dfrac{dy}{dx}=y\'(t)\cdot\dfrac1{x\'(t)}$.
</div>

<div class="textbook-example" markdown="1">
**Example 4.** The cycloid $x=t-\sin t$, $y=1-\cos t$ is traced by a point on the rim of a wheel of radius 1. Then $\dfrac{dy}{dx}=\dfrac{\sin t}{1-\cos t}$. At $t=\tfrac\pi2$: $\dfrac{dy}{dx}=1$. As $t\to0^+$, $\dfrac{\sin t}{1-\cos t}\sim\dfrac{t}{t^2/2}\to+\infty$: the tangent is vertical where the point touches the ground.
</div>

## Logarithmic differentiation

For $y=u(x)^{v(x)}$ with $u>0$: take $\ln$, $\ln y=v\ln u$, and differentiate:

$$\frac{y'}y=v'\ln u+v\frac{u'}u .$$

<div class="textbook-example" markdown="1">
**Example 5.** $y=x^x$, $x>0$: $\ln y=x\ln x$, $\dfrac{y\'}y=\ln x+1$, so $y\'=x^x(\ln x+1)$. The derivative vanishes at $x=\tfrac1e$, where $x^x$ is smallest, with value $e^{-1/e}\approx0.692$.
</div>

## Applications

**Economics: price elasticity of demand.** The elasticity $E=\dfrac{dQ/Q}{dp/p}=\dfrac{d\ln Q}{d\ln p}$ is the percentage change in quantity demanded when price rises 1%. For $Q=1000p^{-1.5}$: $\ln Q=\ln1000-1.5\ln p$, so $E=-1.5$. A 1% price rise cuts demand by about 1.5%, and revenue $pQ$ falls. Logarithmic differentiation gives this at once, without computing $Q\'$ and dividing.

**Physics: direction of a projectile.** $x=v_0\cos\theta\,t$, $y=v_0\sin\theta\,t-\tfrac12gt^2$. The slope $\dfrac{dy}{dx}=\dfrac{v_0\sin\theta-gt}{v_0\cos\theta}$ is 0 at $t=\dfrac{v_0\sin\theta}{g}$: the top of the path. With $v_0=20$ m/s, $\theta=30^\circ$, $g=9.8$: the top is reached after about $1.02$ s.

## Exercises

**Basic.**

1. Differentiate $\arctan(2x)$ and $\ln(\cos x)$.
2. Find $y\'$ if $xy+y^2=6$, and evaluate it at $(1,2)$.

<details markdown="1">
<summary>Answers</summary>

1. $\dfrac{2}{1+4x^2}$; $-\tan x$.
2. $y+xy\'+2yy\'=0$, $y\'=-\dfrac{y}{x+2y}$. At $(1,2)$: $-\tfrac25$.

</details>

**Intermediate.**

3. For the curve $x=\cos^3t$, $y=\sin^3t$, find $\dfrac{dy}{dx}$.
4. Differentiate $y=(\sin x)^{x}$ on $(0,\pi)$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\dfrac{3\sin^2t\cos t}{-3\cos^2t\sin t}=-\tan t$.
4. $y\'=(\sin x)^x\left(\ln\sin x+x\cot x\right)$.
{: start="3"}

</details>

**Advanced.**

5. Prove $(\arccos x)\'=-\dfrac1{\sqrt{1-x^2}}$ in two ways: with Theorem 1, and from $\arcsin x+\arccos x=\tfrac\pi2$.
6. Let $f(x)=x^3+x$. Find $(f^{-1})\'(2)$ without finding a formula for $f^{-1}$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $y=\arccos x$, $x=\cos y$, $y\in(0,\pi)$, $\sin y>0$: $(\arccos x)\'=-\tfrac1{\sin y}$. Second way: differentiate the identity.
6. $f(1)=2$, $f\'(1)=4$, so $(f^{-1})\'(2)=\tfrac14$.
{: start="5"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Inverse functions: $(f^{-1})\'(y)=1/f\'(x)$. Hence $(\ln x)\'=\tfrac1x$, $(\arcsin x)\'=\tfrac1{\sqrt{1-x^2}}$, $(\arctan x)\'=\tfrac1{1+x^2}$.
- Implicit: differentiate both sides in $x$ treating $y=y(x)$, then solve for $y\'$.
- Parametric: $\dfrac{dy}{dx}=\dfrac{y\'(t)}{x\'(t)}$.
- Logarithmic differentiation handles $u^v$ and elasticities $E=\dfrac{d\ln Q}{d\ln p}$.
</div>
