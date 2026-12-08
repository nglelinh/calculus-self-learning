---
layout: post
title: "Integration by parts"
chapter: '05'
order: 2
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The integration by parts formula from the product rule, how to choose u, repeated and looping integrals, and reduction formulas."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- derive $\int u\,dv=uv-\int v\,du$ from the product rule;
- choose $u$ and $dv$ sensibly (priority for $u$: logarithms, inverse trig, polynomials, trig, exponentials);
- handle "looping" integrals such as $\int e^x\sin x\,dx$;
- set up and use reduction formulas such as $\int_0^{\pi/2}\sin^nx\,dx$.

</div>

## Why this lesson

Substitution handles composite functions, but not products of two different kinds of function such as $xe^x$, $x\sin x$, or $\ln x$ (seen as $1\cdot\ln x$). The product rule $(uv)\'=u\'v+uv\'$, once integrated, gives a way to move the derivative from one factor to the other.

## The formula

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Integration by parts).** Let $u,v$ have continuous derivatives. Then

$$\int u\,dv=uv-\int v\,du,\qquad \int_a^bu(x)v'(x)\,dx=\Big[u(x)v(x)\Big]_a^b-\int_a^bv(x)u'(x)\,dx .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** $(uv)\'=u\'v+uv\'$, so $uv$ is an antiderivative of $u\'v+uv\'$. Integrate both sides and move $\int u\'v$ to the right. For definite integrals apply Newton–Leibniz to $(uv)\'$ on $[a,b]$.
</div>

**Choosing $u$.** Take $u$ to be the factor that gets simpler when differentiated, and $dv$ the part you can integrate. A common priority for $u$: logarithms, inverse trig, polynomials, trig, exponentials.

<div class="textbook-example" markdown="1">
**Example 1.**

- $\int xe^x\,dx$: $u=x$, $dv=e^x\,dx$, so $du=dx$, $v=e^x$. This gives $xe^x-\int e^x\,dx=(x-1)e^x+C$.
- $\int\ln x\,dx$: $u=\ln x$, $dv=dx$, so $du=\tfrac{dx}x$, $v=x$. This gives $x\ln x-\int1\,dx=x\ln x-x+C$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Twice).** $\int x^2\sin x\,dx$. First: $u=x^2$, $dv=\sin x\,dx$:

$$\int x^2\sin x\,dx=-x^2\cos x+\int2x\cos x\,dx .$$

Second: $u=2x$, $dv=\cos x\,dx$: $\int2x\cos x\,dx=2x\sin x-\int2\sin x\,dx=2x\sin x+2\cos x$. So

$$\int x^2\sin x\,dx=-x^2\cos x+2x\sin x+2\cos x+C .$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Looping).** $I=\int e^x\sin x\,dx$. By parts with $u=\sin x$, $dv=e^x\,dx$: $I=e^x\sin x-\int e^x\cos x\,dx$. Again with $u=\cos x$: $\int e^x\cos x\,dx=e^x\cos x+I$. So $I=e^x\sin x-e^x\cos x-I$, and

$$I=\frac{e^x(\sin x-\cos x)}2+C .$$

</div>

<div class="textbook-example" markdown="1">
**Example 4 (Reduction formula).** Let $I_n=\int_0^{\pi/2}\sin^nx\,dx$. For $n\ge2$, with $u=\sin^{n-1}x$, $dv=\sin x\,dx$:

$$I_n=\Big[-\sin^{n-1}x\cos x\Big]_0^{\pi/2}+(n-1)\int_0^{\pi/2}\sin^{n-2}x\cos^2x\,dx=(n-1)(I_{n-2}-I_n),$$

using $\cos^2x=1-\sin^2x$. Hence $I_n=\dfrac{n-1}nI_{n-2}$. With $I_0=\tfrac\pi2$, $I_1=1$: $I_4=\tfrac34\cdot\tfrac12\cdot\tfrac\pi2=\tfrac{3\pi}{16}$, $I_5=\tfrac45\cdot\tfrac23\cdot1=\tfrac8{15}$.
</div>

## Short video

{% include reel.html src="integration-by-parts-picture.mp4" caption="Integration by parts as a picture: in the (u, v) plane, the areas ∫u dv plus ∫v du equal the difference of the two uv rectangles; the examples ∫x cos x, ∫x²eˣ (applied twice), the loop ∫eˣ sin x, choosing u with LIATE, and ∫ln x (silent video, about 3 minutes 6 seconds)." %}

## Applications

**Physics: charge.** Current $i(t)=te^{-t}$ (A). Charge passing in the first second: $Q=\int_0^1te^{-t}\,dt=\Big[-(t+1)e^{-t}\Big]_0^1=1-\tfrac2e\approx0.264$ C.

**Economics: a growing cash flow.** Cash flow $R(t)=t$ (million VND/year) for 10 years, continuous interest rate $r=0.08$. By parts with $u=t$, $dv=e^{-rt}dt$:

$$PV=\int_0^{10}te^{-rt}\,dt=\frac{1-e^{-rT}(1+rT)}{r^2}=\frac{1-1.8e^{-0.8}}{0.0064}\approx29.88\ \text{million VND}.$$

**Machine learning and probability: expectation.** The mean of the exponential distribution is $E[X]=\int_0^\infty t\lambda e^{-\lambda t}\,dt$. By parts with $u=t$, $\int_0^bt\lambda e^{-\lambda t}\,dt=\dfrac1\lambda-\Bigl(b+\dfrac1\lambda\Bigr)e^{-\lambda b}$, and letting $b\to\infty$ gives $E[X]=\dfrac1\lambda$ (an improper integral, lesson 05_05). The mean waiting time is the reciprocal of the rate.

## Exercises

**Basic.**

1. Compute $\int x\cos x\,dx$ and $\int\arctan x\,dx$.
2. Compute $\int_1^ex\ln x\,dx$.

<details markdown="1">
<summary>Answers</summary>

1. $x\sin x+\cos x+C$; $x\arctan x-\tfrac12\ln(1+x^2)+C$.
2. $u=\ln x$, $v=\tfrac{x^2}2$: $\Big[\tfrac{x^2}2\ln x-\tfrac{x^2}4\Big]_1^e=\dfrac{e^2+1}4\approx2.097$.

</details>

**Intermediate.**

3. Compute $\int e^{2x}\cos x\,dx$.
4. Compute $\int(\ln x)^2\,dx$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Loop as in example 3: $\dfrac{e^{2x}(2\cos x+\sin x)}5+C$.
4. $u=(\ln x)^2$, $dv=dx$, then use example 1: $x(\ln x)^2-2x\ln x+2x+C$.
{: start="3"}

</details>

**Advanced.**

5. For $J_n=\int_0^1x^ne^x\,dx$, show $J_n=e-nJ_{n-1}$ and compute $J_3$.
6. Use $I_{2n+1}\le I_{2n}\le I_{2n-1}$ (since $0\le\sin x\le1$) and example 4 to prove Wallis's formula $\dfrac\pi2=\displaystyle\lim_{n\to\infty}\frac{2\cdot2\cdot4\cdot4\cdots2n\cdot2n}{1\cdot3\cdot3\cdot5\cdots(2n-1)(2n+1)}$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $u=x^n$, $dv=e^xdx$. $J_0=e-1$, $J_1=1$, $J_2=e-2$, $J_3=6-2e\approx0.563$.
6. Divide by $I_{2n+1}$: $1\le\dfrac{I_{2n}}{I_{2n+1}}\le\dfrac{I_{2n-1}}{I_{2n+1}}=\dfrac{2n+1}{2n}\to1$. Write $I_{2n}$ and $I_{2n+1}$ as products using the reduction formula.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate $\displaystyle\int x^2 e^{-x}\,dx$ and $\displaystyle\int x\arctan x\,dx$.
8. Evaluate $\displaystyle\int \arcsin x\,dx$ and $\displaystyle\int \ln(x^2+1)\,dx$.
9. Evaluate $\displaystyle\int \sin(\ln x)\,dx$ ($x>0$).
10. Derive a reduction formula for $I_n = \displaystyle\int \frac{dx}{(x^2+1)^n}$ ($n\ge 1$) using integration by parts, and use it to compute $I_2$.
11. Evaluate $\displaystyle\int_0^1 x^3\sqrt{1-x^2}\,dx$.
12. Suppose $f$ has a continuous second derivative on $[a,b]$. Prove that:
$$\int_a^b (x-a)(b-x)f''(x)\,dx = (b-a)\big(f(a)+f(b)\big) - 2\int_a^b f(x)\,dx.$$
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. (a) $-(x^2+2x+2)e^{-x}+C$. (b) Set $u=\arctan x$, $dv=x\,dx$ (choose $v=\frac{x^2+1}{2}$): $\dfrac{x^2+1}{2}\arctan x - \dfrac{x}{2} + C$.
8. (a) $x\arcsin x + \sqrt{1-x^2} + C$. (b) $x\ln(x^2+1) - 2x + 2\arctan x + C$.
9. Integrate by parts twice (cyclic form): $\dfrac{x}{2}\big(\sin(\ln x)-\cos(\ln x)\big) + C$.
10. With $u=\dfrac{1}{(x^2+1)^n}$, $dv=dx$: $I_n = \dfrac{x}{(x^2+1)^n} + 2n(I_n - I_{n+1})$, giving $I_{n+1} = \dfrac{x}{2n(x^2+1)^n} + \dfrac{2n-1}{2n}I_n$. For $n=1$: $I_2 = \dfrac{x}{2(x^2+1)} + \dfrac{1}{2}\arctan x + C$.
11. Set $u=x^2$, $dv=x\sqrt{1-x^2}\,dx$: $\left[-\dfrac{x^2}{3}(1-x^2)^{3/2}\right]_0^1 + \dfrac{2}{3}\int_0^1 x(1-x^2)^{3/2}\,dx = \dfrac{2}{15}$.
12. First IBP with $u=(x-a)(b-x)$, $dv=f''(x)\,dx$ (boundary terms vanish) yields $\int_a^b(2x-a-b)f'(x)\,dx$. Second IBP with $u=2x-a-b$, $dv=f'(x)\,dx$ yields $(b-a)(f(a)+f(b)) - 2\int_a^b f(x)\,dx$.
{: start="7"}

</details>

## Demidovich Corner: Reduction Formulas for $\int \tan^m x\,dx$

In Demidovich (Ch. 4, Sec. 7, Example 5 & Sec. 11), powers of $\tan x$ are reduced via $\tan^2 x = \sec^2 x - 1$, while $I_n = \int \dfrac{dx}{(x^2 + a^2)^n}$ uses integration by parts.

<div class="textbook-example" markdown="1">
**Demidovich Example.** Evaluate $\int \tan^5 x\,dx$.

Splitting $\tan^5 x = \tan^3 x(\sec^2 x - 1)$ yields:
$$\int \tan^5 x\,dx = \int \tan^3 x\,d(\tan x) - \int \tan x(\sec^2 x - 1)\,dx = \frac{\tan^4 x}{4} - \frac{\tan^2 x}{2} - \ln\lvert\cos x\rvert + C.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\int u\,dv=uv-\int v\,du$ is the product rule read backwards.
- Choose $u$ to simplify on differentiation (logarithms, inverse trig, polynomials first) and $dv$ integrable.
- Polynomial times exponential or trig: repeat until the polynomial is gone.
- Exponential times trig: integrate by parts twice, then solve for $I$.
- Reduction formulas lower the exponent, e.g. $I_n=\tfrac{n-1}nI_{n-2}$.
</div>
