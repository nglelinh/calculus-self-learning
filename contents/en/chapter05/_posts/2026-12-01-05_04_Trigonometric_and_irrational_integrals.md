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

- explain the geometric intuition (Pythagorean right triangles and projection on the unit circle) behind trigonometric substitutions and $t = \tan\frac{x}{2}$;
- compute $\int\sin^m x\cos^n x\,dx$ by peeling off a factor (odd power) or reducing powers (even powers);
- use product-to-sum formulas and the orthogonality relations of $\sin nx$, $\cos nx$;
- choose a trigonometric substitution for $\sqrt{a^2-x^2}$, $\sqrt{a^2+x^2}$, $\sqrt{x^2-a^2}$, and use $t=\tan\frac{x}{2}$ safely across discontinuities.

</div>

## 1. Opening problem: Area of a disk and AC voltage

Consider two classic problems that the basic table of antiderivatives cannot solve directly:
1. **Geometry:** The area of a quarter of the unit disk is $A = \displaystyle\int_0^1 \sqrt{1-x^2}\,dx$. The expression under the radical $1-x^2$ has no $-2x$ factor outside, so a direct substitution $u = 1-x^2$ does not work.
2. **Electrical engineering:** An alternating voltage has the form $v(t) = V_0\sin(\omega t)$. To find its root-mean-square (RMS) value, we must compute the average of the squared voltage over one period: $\displaystyle\frac{1}{2\pi}\int_0^{2\pi} \sin^2 t\,dt$.

**Question:** How do we break apart radicals like $\sqrt{a^2 \pm x^2}$ and lower trigonometric powers so they reduce to the substitutions (Lesson 05_01) or rational integrals (Lesson 05_03) we already know?

## 2. Geometric intuition: Right triangles and the unit circle

![Reference triangle for x = a sin(theta)]({{ site.baseurl }}/img/chapter05/05_04_trig_substitution.svg)
*Reference right triangle for $x = a\sin\theta$, turning $\sqrt{a^2 - x^2}$ into $a\cos\theta$.*

Rather than memorising a disconnected table of formulas, rely on two simple geometric pictures:

**1. Pythagorean right triangles for irrational integrands:**
The Pythagorean theorem $c^2 = a^2 + b^2$ is a "radical-eliminating machine":
- For $\sqrt{a^2 - x^2}$: picture a right triangle with **hypotenuse $a$** and **opposite side $x$** (acute angle $t$). The adjacent side is automatically $\sqrt{a^2-x^2} = a\cos t$, and the substitution is $x = a\sin t$.
- For $\sqrt{a^2 + x^2}$: set the two **legs to $a$ and $x$**. The hypotenuse is $\sqrt{a^2+x^2}$, so $x = a\tan t$ and $\sqrt{a^2+x^2} = \dfrac{a}{\cos t}$.
- For $\sqrt{x^2 - a^2}$: set the **hypotenuse to $x$** and the **adjacent leg to $a$**, so $x = \dfrac{a}{\cos t}$ and the opposite leg is $a\tan t$.

**2. Unit-circle projection for the substitution $t = \tan\frac{x}{2}$:**
On the unit circle $u^2 + v^2 = 1$, draw a line through the westernmost point $(-1, 0)$ with slope $t = \tan\frac{x}{2}$. This line intersects the circle at $P(\cos x, \sin x)$. Thanks to this geometric correspondence, the coordinates $(\cos x, \sin x)$ on the circle become **rational functions** of the slope $t$!

## 3. Discovering the pattern through a recognition table

<div class="textbook-example" markdown="1">
**Exploratory experiment.** Examine the summary table of transformation strategies:

| Integral form | Core idea | Transformation / identity used |
|---|---|---|
| $\int \sin^{2k+1}x \cos^n x\,dx$ | Reserve $1$ factor $\sin x\,dx$ as $du$ | $\sin^2 x = 1-\cos^2 x$, set $u = \cos x$ |
| $\int \sin^{2k}x \cos^{2m}x\,dx$ | Reduce powers to linearise | $\sin^2 x = \tfrac{1-\cos 2x}{2}$, $\cos^2 x = \tfrac{1+\cos 2x}{2}$ |
| $\int \sin mx \cos nx\,dx$ | Split product into sum of oscillations | $\sin mx\cos nx = \tfrac{1}{2}\bigl(\sin(m+n)x+\sin(m-n)x\bigr)$ |
| Contains $\sqrt{a^2-x^2}$, $\sqrt{a^2+x^2}$, $\sqrt{x^2-a^2}$ | Eliminate radical via right triangle | $x = a\sin t$, $x = a\tan t$, $x = \dfrac{a}{\cos t}$ |
| Rational function of $\sin x, \cos x$ | Parametrise circle point by slope | $t = \tan\dfrac{x}{2}$ |

Answer the following $3$ exploratory questions:
1. Why does having at least one **odd** power (say $\sin^3 x \cos^4 x$) let us peel off one factor and substitute immediately, without reducing powers?
2. When substituting $x = a\sin t$ to simplify $\sqrt{a^2-x^2} = \sqrt{a^2\cos^2 t}$, why must we restrict $t \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$? What goes wrong if we pick $t \in [0, \pi]$?
3. The substitution $t = \tan\frac{x}{2}$ converts *any* rational function of $\sin x, \cos x$ into a rational function of $t$. So why don't we use it for every trigonometric integral?

<details markdown="1">
<summary>Exploratory analysis hints</summary>

1. Because the remaining factor has an **even** exponent, so $\sin^2 x = 1-\cos^2 x$ expresses it purely as a polynomial in $\cos x$ without introducing any square roots!
2. Because $\sqrt{\cos^2 t} = \lvert\cos t\rvert$. On $[-\frac{\pi}{2}, \frac{\pi}{2}]$, $\cos t \ge 0$, allowing us to drop the absolute value to get $a\cos t$ (and $\sin t$ is one-to-one on this interval). On $[0, \pi]$, $\cos t$ changes sign at $\frac{\pi}{2}$ and $\sin t$ is not invertible.
3. Because $t = \tan\frac{x}{2}$ often produces high-degree rational functions (denominators $(1+t^2)^k$) requiring lengthy partial fractions, whereas peeling off an odd factor or reducing powers is much faster. Treat $t = \tan\frac{x}{2}$ as a "last resort".

</details>
</div>

## 4. Formal definition and theorem

<div class="textbook-definition" markdown="1">
**Definition 1 (Standard substitutions).**

1. **Trigonometric substitutions** (for $a > 0$):

| Expression | Substitution | Interval for $t$ | Identity used |
|---|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin t$ | $t\in\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]$ | $1-\sin^2 t=\cos^2 t$ |
| $\sqrt{a^2+x^2}$ | $x=a\tan t$ | $t\in\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)$ | $1+\tan^2 t=\dfrac{1}{\cos^2 t}$ |
| $\sqrt{x^2-a^2}$ | $x=\dfrac{a}{\cos t}$ | $t\in\left[0,\dfrac{\pi}{2}\right) \cup \left[\pi, \dfrac{3\pi}{2}\right)$ | $\dfrac{1}{\cos^2 t}-1=\tan^2 t$ |

2. **Weierstrass (universal) substitution:** With $t=\tan\dfrac{x}{2}$, $x\in(-\pi,\pi)$:

$$\sin x=\frac{2t}{1+t^2},\qquad\cos x=\frac{1-t^2}{1+t^2},\qquad dx=\frac{2\,dt}{1+t^2}.$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Orthogonality of trigonometric functions).** For all positive integers $m,n$:

$$\int_0^{2\pi}\sin mx\sin nx\,dx=\int_0^{2\pi}\cos mx\cos nx\,dx=\begin{cases}0,&m\ne n,\\ \pi,&m=n,\end{cases}\qquad\int_0^{2\pi}\sin mx\cos nx\,dx=0 .$$

</div>

## 5. Proof and mathematical essence

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1 (sine product case).** Use the product-to-sum identity:

$$\sin mx\sin nx = \frac{1}{2}\bigl(\cos(m-n)x - \cos(m+n)x\bigr).$$

- When $m\ne n$: both $m-n$ and $m+n$ are nonzero integers. Since $\int_0^{2\pi}\cos kx\,dx=\Big[\tfrac{\sin kx}{k}\Big]_0^{2\pi}=0$ for every nonzero integer $k$, the integral equals $0$.
- When $m=n$: $\sin^2 nx = \frac{1}{2}(1-\cos 2nx)$, so $\int_0^{2\pi}\tfrac{1}{2}(1-\cos 2nx)\,dx=\pi - 0 = \pi$.

The other two identities follow identically from $\cos mx\cos nx=\tfrac{1}{2}\bigl(\cos(m-n)x+\cos(m+n)x\bigr)$ and $\sin mx\cos nx=\tfrac{1}{2}\bigl(\sin(m+n)x+\sin(m-n)x\bigr)$.
</div>

**Mathematical essence:** Theorem 1 shows that harmonic waves $\sin nx, \cos nx$ of different frequencies are **"perpendicular" (orthogonal)** to one another over one period $[0, 2\pi]$. This mutual cancellation lets us isolate individual frequencies from a composite signal—the foundation of Fourier series and audio/image compression.

<div class="textbook-example" markdown="1">
**Example 1 (Powers of $\sin$ and $\cos$).**

- **Odd power:** $\int\sin^3 x\,dx=\int(1-\cos^2 x)\sin x\,dx$. Set $u=\cos x$ ($du=-\sin x\,dx$): $-\int(1-u^2)\,du=-\cos x+\dfrac{\cos^3 x}{3}+C$.
- **Both powers even:** $\int\sin^2 x\cos^2 x\,dx=\int\dfrac{\sin^2 2x}{4}\,dx=\int\dfrac{1-\cos 4x}{8}\,dx=\dfrac{x}{8}-\dfrac{\sin 4x}{32}+C$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Area of an ellipse).** The ellipse $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ has area $4\displaystyle\int_0^a\frac{b}{a}\sqrt{a^2-x^2}\,dx$. Set $x=a\sin t$, $dx=a\cos t\,dt$, with $t$ from $0$ to $\tfrac{\pi}{2}$:

$$4\frac{b}{a}\int_0^{\pi/2}a^2\cos^2 t\,dt=4ab\cdot\frac{\pi}{4}=\pi ab .$$

With $a=b=1$: $\int_0^1\sqrt{1-x^2}\,dx=\tfrac{\pi}{4}$, exactly a quarter of the unit disk's area!
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Eliminating $\sqrt{x^2+a^2}$).** Evaluate $\int\dfrac{dx}{\sqrt{x^2+a^2}}$ ($a>0$).

Set $x=a\tan t$ with $t\in(-\tfrac{\pi}{2},\tfrac{\pi}{2})$: $dx=\dfrac{a\,dt}{\cos^2 t}$, $\sqrt{x^2+a^2}=\dfrac{a}{\cos t}$, giving $\int\dfrac{dt}{\cos t}=\ln\left\lvert\dfrac{1}{\cos t}+\tan t\right\rvert+C$. Using the right triangle to return to $x$: $\tan t = \dfrac{x}{a}$ and $\dfrac{1}{\cos t} = \dfrac{\sqrt{x^2+a^2}}{a}$, so (absorbing $-\ln a$ into the constant $C$):

$$\int\frac{dx}{\sqrt{x^2+a^2}}=\ln\left(x+\sqrt{x^2+a^2}\right)+C .$$

</div>

<div class="textbook-example" markdown="1">
**Example 4 (The substitution $t = \tan\frac{x}{2}$).** Evaluate $\int\dfrac{dx}{2+\cos x}$.

Substituting $\cos x = \dfrac{1-t^2}{1+t^2}$ and $dx = \dfrac{2\,dt}{1+t^2}$:

$$\int\frac{2\,dt}{2(1+t^2)+1-t^2}=\int\frac{2\,dt}{t^2+3}=\frac{2}{\sqrt{3}}\arctan\frac{t}{\sqrt{3}}+C = \frac{2}{\sqrt{3}}\arctan\left(\frac{\tan(x/2)}{\sqrt{3}}\right)+C\quad\text{on }(-\pi,\pi).$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Watch the discontinuity.** Plugging the limits of $[0, 2\pi]$ naively into Example 4 gives $\tan\pi=\tan 0=0$, hence $0$. That is impossible because the integrand is strictly positive! The antiderivative formula above holds only on $(-\pi,\pi)$, whereas $\tan(x/2)$ has a discontinuity at $x=\pi$. Correct method: by symmetry of $\cos x$, $\int_0^{2\pi}=2\int_0^\pi$, and as $x\to\pi^-$ we have $\tan(x/2)\to+\infty$:

$$\int_0^{2\pi}\frac{dx}{2+\cos x}=2\cdot\frac{2}{\sqrt{3}}\cdot\frac{\pi}{2}=\frac{2\pi}{\sqrt{3}}\approx 3.628 .$$

</div>

## 6. Applications

From audio spectrum analysis to the electric field of a charged wire, trigonometric and irrational integrals appear throughout science and engineering.

### Group A – Signal Processing, Machine Learning, and Electrical Engineering

- **Signal processing and Machine learning (Fourier series):** Theorem 1 establishes that $1,\cos x,\sin x,\cos 2x,\dots$ are mutually orthogonal on $[0,2\pi]$. As a result, the amplitude of a signal $f$ at frequency $n$ is completely decoupled from all other frequencies and is computed by $a_n=\tfrac{1}{\pi}\int_0^{2\pi}f(x)\cos nx\,dx$. Fourier features and audio frequency spectra in machine learning rely on this exact property.
- **Electrical engineering (RMS voltage):** $\int_0^{2\pi}\sin^2 t\,dt=\pi$ means the average of $\sin^2 t$ over one period is $\tfrac{1}{2}$: taking the square root yields the factor $\tfrac{1}{\sqrt{2}}$ in the effective (RMS) voltage formula $V_{\text{rms}} = V_0/\sqrt{2}$ (Lesson 06_04).

### Group B – Physics

**Electric field of a charged straight wire.** A straight wire of length $2L$ carries uniform linear charge density $\lambda$, and a point lies at distance $a$ on its perpendicular bisector. The perpendicular component of the electric field is:

$$E=k\lambda a\int_{-L}^{L}\frac{dx}{(x^2+a^2)^{3/2}}.$$

Substituting $x=a\tan t$ gives the antiderivative $\displaystyle\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}$, so $E=\dfrac{2k\lambda L}{a\sqrt{L^2+a^2}}$. As the wire becomes infinitely long ($L\to\infty$), $E\to\dfrac{2k\lambda}{a}$, matching Gauss's law in electrostatics.

## 7. Exercises and extensions

The exercises are organised across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\int\cos^3 x\,dx$ and $\int_0^\pi\sin^2 x\,dx$.
2. Compute $\int\dfrac{dx}{\sqrt{4-x^2}}$.

<details markdown="1">
<summary>Answers for Tier 1</summary>

1. $\sin x-\dfrac{\sin^3 x}{3}+C$; $\dfrac{\pi}{2}$.
2. Set $x=2\sin t$: $\arcsin\dfrac{x}{2}+C$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\int\dfrac{x^2}{\sqrt{1-x^2}}\,dx$.
4. Compute $\int\dfrac{dx}{1+\sin x}$ using $t=\tan\frac{x}{2}$.
{: start="3"}

<details markdown="1">
<summary>Answers for Tier 2</summary>

3. Set $x=\sin t$: $\int\sin^2 t\,dt=\tfrac{t}{2}-\tfrac{\sin 2t}{4}$, i.e. $\dfrac{\arcsin x-x\sqrt{1-x^2}}{2}+C$.
4. $\displaystyle\int\frac{2\,dt}{(1+t)^2}=-\frac{2}{1+\tan(x/2)}+C$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Prove that $\int_0^{2\pi}\cos mx\cos nx\,dx=0$ for $m\ne n$, and compute $\int_0^{2\pi}(3\sin x+4\cos 2x)^2\,dx$.
6. Prove that $\displaystyle\int_0^{2\pi}\frac{dx}{a+b\cos x}=\frac{2\pi}{\sqrt{a^2-b^2}}$ for $a>\lvert b\rvert$, and apply it with $a=5$, $b=3$.
{: start="5"}

<details markdown="1">
<summary>Hints for Tier 3</summary>

5. Use product-to-sum. Expanding the square, the cross term $\sin x\cos 2x$ integrates to $0$ by Theorem 1, leaving $9\pi+16\pi=25\pi$.
6. Proceed as in Example 4 and the warning: evaluate $2\int_0^\pi$, and $t=\tan\frac{x}{2}$ gives $\displaystyle 2\int_0^\infty\frac{2\,dt}{(a+b)+(a-b)t^2}=\frac{2\pi}{\sqrt{a^2-b^2}}$. With $a=5$, $b=3$: $\dfrac{\pi}{2}$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Choosing a method)* Consider three integrals: (a) $\int\dfrac{x\,dx}{\sqrt{9-x^2}}$, (b) $\int\dfrac{dx}{\sqrt{9-x^2}}$, and (c) $\int\dfrac{dx}{\sqrt{9-x^2+2x}}$. Which uses an elementary substitution $u = \dots$, which uses a trigonometric substitution immediately, and which requires completing the square first?
8. *(Critical thinking)* When evaluating $\int \dfrac{dx}{x\sqrt{x^2-1}}$ on the domain $x < -1$, a student sets $x = \dfrac{1}{\cos t}$ with $t \in (0, \pi/2)$, replaces $\sqrt{x^2-1} = \tan t$, and concludes that the antiderivative is $\operatorname{arcsec} x + C$ (i.e. $\arccos(1/x) + C$). Does this result have the correct sign for $x < -1$?
{: start="7"}

<details markdown="1">
<summary>Hints for Tier 4</summary>

7. (a) Because $x\,dx$ is in the numerator, set $u = 9-x^2$ (giving $-\sqrt{9-x^2}+C$). (b) Set $x = 3\sin t$ (giving $\arcsin\frac{x}{3}+C$). (c) Write $9+2x-x^2 = 10 - (x-1)^2$, complete the square, and then set $x-1 = \sqrt{10}\sin t$.
8. Watch the sign! When $x < -1$, the derivative of $\arccos(1/x)$ is $\frac{-1}{\sqrt{1-1/x^2}}\cdot\left(-\frac{1}{x^2}\right) = \frac{1}{x^2\sqrt{1-1/x^2}} = \frac{1}{\lvert x\rvert\sqrt{x^2-1}} = -\frac{1}{x\sqrt{x^2-1}}$ (since $\lvert x\rvert = -x$). Thus the correct antiderivative on $x < -1$ is $-\arccos(1/x) + C$ (or $\operatorname{arcsec}\lvert x\rvert$ with the appropriate sign).
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Hyperbolic functions instead of trig)* When facing $\sqrt{x^2+a^2}$, instead of $x = a\tan t$, one can use the hyperbolic substitution $x = a\sinh u$ (using $\cosh^2 u - \sinh^2 u = 1$). Recompute $\int\dfrac{dx}{\sqrt{x^2+a^2}}$ with $x = a\sinh u$ and explain why it matches $\ln(x+\sqrt{x^2+a^2}) + C$ (Example 3).
10. *(Non-elementary integrals)* Applying trigonometric substitution to $\int \sqrt{1 - k^2\sin^2\theta}\,d\theta$ (the actual perimeter of an ellipse when computing arc length in Lesson 06_02) still fails to yield an elementary antiderivative! This is an **elliptic integral of the second kind**—explain why the area of an ellipse is elementary (Example 2) while its perimeter is not.
{: start="9"}

<details markdown="1">
<summary>Hints for Tier 5</summary>

9. Set $x = a\sinh u \implies dx = a\cosh u\,du$ and $\sqrt{x^2+a^2} = a\cosh u$. The integral becomes $\int du = u + C = \operatorname{arsinh}(x/a) + C = \ln\left(\frac{x+\sqrt{x^2+a^2}}{a}\right) + C$, matching Example 3!
10. The area of an ellipse integrates $y = \frac{b}{a}\sqrt{a^2-x^2}$ (which simplifies to $\cos^2 t$). Its perimeter integrates $\sqrt{1 + (y')^2} = \sqrt{\frac{a^2 - (1-b^2/a^2)x^2}{a^2-x^2}}$; after setting $x = a\sin t$, the factor $\sqrt{1 - e^2\sin^2 t}$ remains (where $e$ is the eccentricity), a degree-$4$ irrational expression in $\sin t$ that cannot be expressed in elementary functions.
{: start="9"}

</details>

### Supplementary exercises (Demidovich style)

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

## Demidovich corner: Euler substitutions for $\sqrt{ax^2 + bx + c}$

When an integrand contains $\sqrt{ax^2 + bx + c}$ that cannot be removed immediately by trig, Demidovich (Ch. 4, Sec. 9) uses **Euler's first substitution** (for $a > 0$): set $\sqrt{ax^2 + bx + c} = \pm\sqrt{a}\,x + t$ to reduce the integral to a **rational** function of $t$.

<div class="textbook-example" markdown="1">
**Demidovich example.** Evaluate $I = \int \dfrac{dx}{\sqrt{x^2 + 1}}$.

Set $\sqrt{x^2 + 1} = t - x \implies x^2 + 1 = t^2 - 2tx + x^2 \implies x = \dfrac{t^2 - 1}{2t}$, $dx = \dfrac{t^2 + 1}{2t^2}\,dt$, and $\sqrt{x^2 + 1} = \dfrac{t^2 + 1}{2t}$. Then:
$$I = \int \frac{dt}{t} = \ln\lvert t\rvert + C = \ln\left(x + \sqrt{x^2 + 1}\right) + C.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Powers of $\sin, \cos$:** Odd power $\to$ peel off one factor and substitute; both powers even $\to$ reduce powers. Different frequencies $\to$ product-to-sum; $\sin nx, \cos nx$ are orthogonal on $[0, 2\pi]$.
- **Trigonometric substitutions (from Pythagorean right triangles):** $\sqrt{a^2-x^2} \to x=a\sin t$; $\sqrt{a^2+x^2} \to x=a\tan t$; $\sqrt{x^2-a^2} \to x=a/\cos t$ (always check the angle interval to drop absolute values with the right sign).
- **Weierstrass substitution:** $t=\tan\frac{x}{2}$ turns any rational function of $\sin x,\cos x$ into a rational function of $t$, but holds only on $(-\pi,\pi)$—split the interval if the domain crosses a discontinuity at $\pm\pi$.
</div>
