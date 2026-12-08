---
layout: post
title: "Trigonometric and irrational integrals"
chapter: '05'
order: 4
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "Integrals of powers and products of trigonometric functions, trigonometric substitution for square roots of quadratics, and the substitution t = tan(x/2)."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute $\int\sin^mx\cos^nx\,dx$ by peeling off a factor (odd power) or reducing powers (even powers);
- use product-to-sum formulas and the orthogonality of $\sin nx$, $\cos nx$;
- choose a trigonometric substitution for $\sqrt{a^2-x^2}$, $\sqrt{a^2+x^2}$, $\sqrt{x^2-a^2}$;
- use $t=\tan\frac x2$ to turn a rational function of $\sin x,\cos x$ into a rational function of $t$, watching for the discontinuity of the substitution.

</div>

## Why this lesson

The area of a disc or an ellipse, the effective value of an alternating current, and the Fourier coefficients of a signal all lead to integrals of trigonometric functions or square roots. This lesson collects the standard substitutions that reduce them to the forms of lessons 05_01 and 05_03.

## Powers of sine and cosine

- **One odd power**, say $\sin^{2k+1}x$: peel off $\sin x\,dx$, write the rest in terms of $\cos x$ with $\sin^2x=1-\cos^2x$, and put $u=\cos x$.
- **Both powers even**: reduce with $\sin^2x=\dfrac{1-\cos2x}2$, $\cos^2x=\dfrac{1+\cos2x}2$, $\sin x\cos x=\dfrac{\sin2x}2$.

<div class="textbook-example" markdown="1">
**Example 1.**

- $\int\sin^3x\,dx=\int(1-\cos^2x)\sin x\,dx$. With $u=\cos x$: $-\int(1-u^2)\,du=-\cos x+\dfrac{\cos^3x}3+C$.
- $\int\sin^2x\cos^2x\,dx=\int\dfrac{\sin^22x}4\,dx=\int\dfrac{1-\cos4x}8\,dx=\dfrac x8-\dfrac{\sin4x}{32}+C$.
</div>

**Products with different frequencies.** Use product-to-sum formulas, e.g. $\sin mx\sin nx=\tfrac12\bigl(\cos(m-n)x-\cos(m+n)x\bigr)$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Orthogonality).** For positive integers $m,n$:

$$\int_0^{2\pi}\sin mx\sin nx\,dx=\int_0^{2\pi}\cos mx\cos nx\,dx=\begin{cases}0,&m\ne n\\ \pi,&m=n\end{cases},\qquad\int_0^{2\pi}\sin mx\cos nx\,dx=0 .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof (sine product).** For $m\ne n$: $\int_0^{2\pi}\tfrac12\bigl(\cos(m-n)x-\cos(m+n)x\bigr)dx=0$ because $\int_0^{2\pi}\cos kx\,dx=\Big[\tfrac{\sin kx}k\Big]_0^{2\pi}=0$ for every integer $k\ne0$. For $m=n$: $\int_0^{2\pi}\tfrac12(1-\cos2nx)\,dx=\pi$. The other two identities follow the same way from $\cos mx\cos nx=\tfrac12(\cos(m-n)x+\cos(m+n)x)$ and $\sin mx\cos nx=\tfrac12(\sin(m+n)x+\sin(m-n)x)$.
</div>

## Trigonometric substitution

| Expression | Substitution | Identity used |
|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin t$, $t\in[-\tfrac\pi2,\tfrac\pi2]$ | $1-\sin^2t=\cos^2t$ |
| $\sqrt{a^2+x^2}$ | $x=a\tan t$, $t\in(-\tfrac\pi2,\tfrac\pi2)$ | $1+\tan^2t=\dfrac1{\cos^2t}$ |
| $\sqrt{x^2-a^2}$ | $x=\dfrac a{\cos t}$ | $\dfrac1{\cos^2t}-1=\tan^2t$ |

<div class="textbook-example" markdown="1">
**Example 2 (Area of an ellipse).** The ellipse $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ has area $4\displaystyle\int_0^a\frac ba\sqrt{a^2-x^2}\,dx$. Put $x=a\sin t$, $dx=a\cos t\,dt$, with $t$ from $0$ to $\tfrac\pi2$:

$$4\frac ba\int_0^{\pi/2}a^2\cos^2t\,dt=4ab\cdot\frac\pi4=\pi ab .$$

With $a=b=1$: $\int_0^1\sqrt{1-x^2}\,dx=\tfrac\pi4$, a quarter of the unit disc.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $\int\dfrac{dx}{\sqrt{x^2+a^2}}$. Put $x=a\tan t$: $dx=\dfrac{a\,dt}{\cos^2t}$, $\sqrt{x^2+a^2}=\dfrac a{\cos t}$, giving $\int\dfrac{dt}{\cos t}=\ln\left\lvert\dfrac1{\cos t}+\tan t\right\rvert+C$. Back in $x$:

$$\int\frac{dx}{\sqrt{x^2+a^2}}=\ln\left(x+\sqrt{x^2+a^2}\right)+C .$$

(Check by differentiating.)
</div>

## The substitution $t=\tan\frac x2$

With $t=\tan\dfrac x2$, $x\in(-\pi,\pi)$:

$$\sin x=\frac{2t}{1+t^2},\qquad\cos x=\frac{1-t^2}{1+t^2},\qquad dx=\frac{2\,dt}{1+t^2}.$$

Every rational function of $\sin x,\cos x$ becomes a rational function of $t$ (lesson 05_03). The substitution always works but is often long; use it only when the methods above do not apply.

<div class="textbook-example" markdown="1">
**Example 4.** $\int\dfrac{dx}{2+\cos x}$. Substituting: $\displaystyle\int\frac{2\,dt}{2(1+t^2)+1-t^2}=\int\frac{2\,dt}{t^2+3}=\frac2{\sqrt3}\arctan\frac t{\sqrt3}+C$. So

$$\int\frac{dx}{2+\cos x}=\frac2{\sqrt3}\arctan\left(\frac{\tan(x/2)}{\sqrt3}\right)+C\quad\text{on }(-\pi,\pi).$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Watch the discontinuity.** Plugging the limits of $[0,2\pi]$ naively into example 4: $\tan\pi=\tan0=0$, so the result is 0. That is wrong, since the integrand is positive. The antiderivative above is valid only on $(-\pi,\pi)$; $\tan(x/2)$ jumps at $x=\pi$. Correct approach: by symmetry $\int_0^{2\pi}=2\int_0^\pi$, and $\tan(x/2)\to+\infty$ as $x\to\pi^-$:

$$\int_0^{2\pi}\frac{dx}{2+\cos x}=2\cdot\frac2{\sqrt3}\cdot\frac\pi2=\frac{2\pi}{\sqrt3}\approx3.628 .$$

</div>

## Applications

**Signal processing and machine learning: Fourier series.** Theorem 1 says the functions $1,\cos x,\sin x,\cos2x,\dots$ are "perpendicular" on $[0,2\pi]$. That is why the coefficient of a signal $f$ at frequency $n$ can be computed on its own: $a_n=\tfrac1\pi\int_0^{2\pi}f(x)\cos nx\,dx$. Fourier features and audio spectra in machine learning rest on exactly this property.

**Physics: the field of a charged wire.** A straight wire of length $2L$ with charge density $\lambda$, and a point at distance $a$ on its perpendicular bisector. The perpendicular field component is $E=k\lambda a\displaystyle\int_{-L}^{L}\frac{dx}{(x^2+a^2)^{3/2}}$. The substitution $x=a\tan t$ gives $\displaystyle\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}$, so $E=\dfrac{2k\lambda L}{a\sqrt{L^2+a^2}}$; as $L\to\infty$, $E\to\dfrac{2k\lambda}a$.

**Electrical engineering.** $\int_0^{2\pi}\sin^2t\,dt=\pi$ means the average of $\sin^2$ over one period is $\tfrac12$: the origin of the factor $\tfrac1{\sqrt2}$ in effective voltage (lesson 06_04).

## Exercises

**Basic.**

1. Compute $\int\cos^3x\,dx$ and $\int_0^\pi\sin^2x\,dx$.
2. Compute $\int\dfrac{dx}{\sqrt{4-x^2}}$.

<details markdown="1">
<summary>Answers</summary>

1. $\sin x-\dfrac{\sin^3x}3+C$; $\dfrac\pi2$.
2. $x=2\sin t$: $\arcsin\dfrac x2+C$.

</details>

**Intermediate.**

3. Compute $\int\dfrac{x^2}{\sqrt{1-x^2}}\,dx$.
4. Compute $\int\dfrac{dx}{1+\sin x}$ with $t=\tan\frac x2$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $x=\sin t$: $\int\sin^2t\,dt=\tfrac t2-\tfrac{\sin2t}4$, i.e. $\dfrac{\arcsin x-x\sqrt{1-x^2}}2+C$.
4. $\displaystyle\int\frac{2\,dt}{(1+t)^2}=-\frac2{1+\tan(x/2)}+C$.
{: start="3"}

</details>

**Advanced.**

5. Show $\int_0^{2\pi}\cos mx\cos nx\,dx=0$ for $m\ne n$, and compute $\int_0^{2\pi}(3\sin x+4\cos2x)^2\,dx$.
6. Show $\displaystyle\int_0^{2\pi}\frac{dx}{a+b\cos x}=\frac{2\pi}{\sqrt{a^2-b^2}}$ for $a>\lvert b\rvert$, and apply it with $a=5$, $b=3$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Product to sum. Expanding the square, the cross term integrates to 0: $9\pi+16\pi=25\pi$.
6. As in example 4 and the warning: $t=\tan\frac x2$ gives $\displaystyle2\int_0^\infty\frac{2\,dt}{(a+b)+(a-b)t^2}=\frac{2\pi}{\sqrt{a^2-b^2}}$. With $a=5$, $b=3$: $\dfrac\pi2$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate $\displaystyle\int \frac{dx}{\cos x}$ and $\displaystyle\int \tan^3 x\,dx$.
8. Evaluate $\displaystyle\int \frac{dx}{2+\sin x+\cos x}$ using the Weierstrass substitution $t=\tan\dfrac{x}{2}$.
9. Evaluate $\displaystyle\int \frac{dx}{(1+x^2)^{3/2}}$ via the trigonometric substitution $x=\tan\theta$.
10. Evaluate $\displaystyle\int \sqrt{a^2-x^2}\,dx$ ($a>0$) using $x=a\sin\theta$, and deduce the area of a disk of radius $a$.
11. Evaluate $\displaystyle\int \frac{dx}{x+\sqrt{x^2+x+1}}$ using the Euler substitution $\sqrt{x^2+x+1}=t-x$.
12. Evaluate $\displaystyle\int_0^{\pi/2} \frac{\sin^3 x}{\sin^3 x + \cos^3 x}\,dx$ and $\displaystyle\int \frac{dx}{\sqrt{x^2+4x+5}}$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. (a) $\ln\lvert\sec x+\tan x\rvert+C$. (b) $\int\tan x(\sec^2 x-1)\,dx = \dfrac{1}{2}\tan^2 x + \ln\lvert\cos x\rvert + C$.
8. Substituting $t=\tan\frac{x}{2}$ gives $\int\dfrac{2\,dt}{t^2+2t+3} = \sqrt{2}\arctan\dfrac{\tan(x/2)+1}{\sqrt{2}}+C$.
9. With $x=\tan\theta$: $\int\cos\theta\,d\theta = \sin\theta + C = \dfrac{x}{\sqrt{1+x^2}} + C$.
10. $\dfrac{x}{2}\sqrt{a^2-x^2} + \dfrac{a^2}{2}\arcsin\dfrac{x}{a} + C$; the semicircle area over $[-a,a]$ is $\dfrac{\pi a^2}{2}$, giving $\pi a^2$ for the full disk.
11. Let $t=x+\sqrt{x^2+x+1}$, so $x=\dfrac{t^2-1}{2t+1}$ and $dx=\dfrac{2(t^2+t+1)}{(2t+1)^2}\,dt$. Partial fractions yield $2\ln\lvert t\rvert - \dfrac{3}{2}\ln\lvert 2t+1\rvert + \dfrac{3}{2(2t+1)} + C$.
12. (a) Substituting $u=\dfrac{\pi}{2}-x$ yields $\dfrac{\pi}{4}$. (b) $\ln\big(x+2+\sqrt{x^2+4x+5}\big)+C$.
{: start="7"}

</details>

## Demidovich Corner: Euler Substitutions for $\sqrt{ax^2 + bx + c}$

When an integrand contains $\sqrt{ax^2 + bx + c}$, Demidovich (Ch. 4, Sec. 9) uses **Euler's first substitution** (for $a > 0$): set $\sqrt{ax^2 + bx + c} = \pm\sqrt{a}\,x + t$ to reduce the integral to a rational function of $t$.

<div class="textbook-example" markdown="1">
**Demidovich Example.** Evaluate $I = \int \dfrac{dx}{\sqrt{x^2 + 1}}$.

Set $\sqrt{x^2 + 1} = t - x$, so $x = \dfrac{t^2 - 1}{2t}$, $dx = \dfrac{t^2 + 1}{2t^2}\,dt$, and $\sqrt{x^2 + 1} = \dfrac{t^2 + 1}{2t}$. Then:
$$I = \int \frac{dt}{t} = \ln\lvert t\rvert + C = \ln\left(x + \sqrt{x^2 + 1}\right) + C.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Odd power: peel off one factor and substitute; even powers: reduce.
- Different frequencies: product to sum; on $[0,2\pi]$ the functions $\sin nx$, $\cos nx$ are orthogonal.
- $\sqrt{a^2-x^2}$: $x=a\sin t$; $\sqrt{a^2+x^2}$: $x=a\tan t$; $\sqrt{x^2-a^2}$: $x=a/\cos t$.
- $t=\tan\frac x2$ turns a rational function of $\sin,\cos$ into a rational function, but only on $(-\pi,\pi)$: split the interval at the discontinuity.
</div>
