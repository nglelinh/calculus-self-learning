---
layout: post
title: "Improper integrals"
chapter: '05'
order: 5
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "Integrals over infinite intervals and of unbounded functions: definition by limits, p-integrals, comparison tests and absolute convergence."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- define improper integrals of type 1 (infinite limits) and type 2 (unbounded integrands) through limits;
- know when $\int_1^\infty x^{-p}\,dx$ and $\int_0^1x^{-p}\,dx$ converge;
- decide convergence with the comparison test, the limit comparison test and absolute convergence;
- compute escape velocity, the present value of a perpetuity and the Laplace transforms of simple functions.

</div>

## Why this lesson

The probability that a waiting time exceeds 10 minutes is the integral of the density from 10 to infinity. The work needed to send a satellite away from Earth for good is the integral of gravity out to infinity. In lesson 04_03 we saw that $\int_{-1}^1\frac{dx}{x^2}$ gives an absurd answer because the integrand is unbounded. The Riemann integral is defined only for bounded functions on finite intervals; this lesson extends it with limits.

## Definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Improper integrals).**

**Type 1.** If $f$ is integrable on $[a,b]$ for every $b>a$:

$$\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^bf(x)\,dx .$$

Similarly for $\int_{-\infty}^b$. For $\int_{-\infty}^\infty f$, pick any $c$ and require both $\int_{-\infty}^cf$ and $\int_c^\infty f$ to converge.

**Type 2.** If $f$ is integrable on $[a,c]$ for every $c<b$ but unbounded near $b$:

$$\int_a^bf(x)\,dx=\lim_{c\to b^-}\int_a^cf(x)\,dx .$$

Similarly when $f$ is unbounded near $a$, or near an interior point (then split there).

If the limit exists and is finite, the integral **converges**; otherwise it **diverges**.
</div>

<div class="textbook-example" markdown="1">
**Example 1.**

- $\int_0^\infty e^{-x}\,dx=\lim_{b\to\infty}\bigl(1-e^{-b}\bigr)=1$.
- $\int_{-\infty}^\infty\dfrac{dx}{1+x^2}=\lim_{b\to\infty}\arctan b-\lim_{a\to-\infty}\arctan a=\dfrac\pi2+\dfrac\pi2=\pi$.
- $\int_0^1\ln x\,dx=\lim_{c\to0^+}\Big[x\ln x-x\Big]_c^1=-1-\lim_{c\to0^+}(c\ln c-c)=-1$ (since $c\ln c\to0$, lesson 02_06).
- $\int_{-1}^1\dfrac{dx}{x^2}$: split at 0; $\int_0^1\dfrac{dx}{x^2}=\lim_{c\to0^+}\left(\dfrac1c-1\right)=\infty$. Divergent.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Both infinite ends separately.** $\int_{-b}^bx\,dx=0$ for every $b$, but $\int_0^\infty x\,dx=\infty$, so $\int_{-\infty}^\infty x\,dx$ diverges. The symmetric limit $\lim_{b\to\infty}\int_{-b}^b$ is called the Cauchy principal value; it is not the definition of the improper integral.
</div>

## p-integrals

<div class="textbook-theorem" markdown="1">
**Theorem 1.**

- $\displaystyle\int_1^\infty\frac{dx}{x^p}$ converges if and only if $p>1$, and then equals $\dfrac1{p-1}$.
- $\displaystyle\int_0^1\frac{dx}{x^p}$ converges if and only if $p<1$, and then equals $\dfrac1{1-p}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $p\ne1$: $\int_1^bx^{-p}\,dx=\dfrac{b^{1-p}-1}{1-p}$. As $b\to\infty$, $b^{1-p}\to0$ if $p>1$ and $\to\infty$ if $p<1$. For $p=1$: $\int_1^b\frac{dx}x=\ln b\to\infty$. The second part is similar with $\int_c^1x^{-p}\,dx=\dfrac{1-c^{1-p}}{1-p}$ as $c\to0^+$: $c^{1-p}\to0$ exactly when $p<1$; for $p=1$ we get $-\ln c\to\infty$.
</div>

Remember: at infinity the function must decay **faster** than $1/x$; near 0 it must blow up **slower** than $1/x$. The function $1/x$ diverges at both ends.

## Comparison tests

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Comparison).** Suppose $0\le f(x)\le g(x)$ for $x\ge a$, with $f,g$ integrable on every $[a,b]$.

- If $\int_a^\infty g$ converges, so does $\int_a^\infty f$.
- If $\int_a^\infty f$ diverges, so does $\int_a^\infty g$.

**Theorem 3 (Limit comparison).** If $f,g>0$ and $\displaystyle\lim_{x\to\infty}\frac{f(x)}{g(x)}=L\in(0,\infty)$, then $\int_a^\infty f$ and $\int_a^\infty g$ both converge or both diverge.

**Theorem 4 (Absolute convergence).** If $\int_a^\infty\lvert f\rvert$ converges, so does $\int_a^\infty f$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (theorem 2).** $F(b)=\int_a^bf$ is increasing in $b$ because $f\ge0$, and $F(b)\le\int_a^bg\le\int_a^\infty g$. An increasing function that is bounded above has a finite limit as $b\to\infty$ (completeness of $\mathbb R$, lesson 00_01). The second part is the contrapositive of the first.
</div>

Theorem 3 follows from theorem 2: for large $x$, $\tfrac L2g\le f\le2Lg$. Theorem 4: $0\le f+\lvert f\rvert\le2\lvert f\rvert$; apply theorem 2, then subtract $\int\lvert f\rvert$.

<div class="textbook-example" markdown="1">
**Example 2.**

- $\int_1^\infty e^{-x^2}\,dx$ converges: for $x\ge1$, $e^{-x^2}\le e^{-x}$ and $\int_1^\infty e^{-x}$ converges.
- $\int_1^\infty\dfrac{1+\sin^2x}x\,dx$ diverges: the integrand is $\ge\dfrac1x$.
- $\int_1^\infty\dfrac{dx}{\sqrt{x^3+1}}$ converges: limit comparison with $x^{-3/2}$ ($p=\tfrac32>1$), the ratio tends to 1.
- $\int_1^\infty\dfrac{\sin x}{x^2}\,dx$ converges absolutely: $\left\lvert\dfrac{\sin x}{x^2}\right\rvert\le\dfrac1{x^2}$.
</div>

{% include interactive-frame.html path="interactives/chapter05/improper-integral-en.html" title="Improper integrals of 1/xᵖ" description="Push the limit outward and move p across 1." height="680px" %}

## Short video

{% include reel.html src="gabriel-horn.mp4" caption="Gabriel's horn: finite volume π but infinite surface area, plus the paint-thickness paradox resolved; why the volume is π (discs of area π/x²), the p = 1 boundary for 1/x^p, the fatter horn y = 1/√x with infinite volume, how slowly ln X grows (area 100 needs X ≈ 8 million), and the harmonic series, a relative of ∫ dx/x (silent video, about 3 minutes 12 seconds)." %}

## Applications

**Physics: escape velocity.** The work to move a mass $m$ from the Earth's surface (radius $R$) to infinity is

$$W=\int_R^\infty\frac{GMm}{r^2}\,dr=\frac{GMm}R .$$

Setting the kinetic energy $\tfrac12mv^2=W$ and using $g=GM/R^2$: $v=\sqrt{2gR}=\sqrt{2\cdot9.8\cdot6.37\cdot10^6}\approx11.2$ km/s.

**Economics: a perpetuity.** A perpetual bond pays $R=100$ million VND/year, continuous interest $r=8\%$: $PV=\int_0^\infty Re^{-rt}\,dt=\dfrac Rr=1250$ million VND. Compare 688.3 million for 10 years (lesson 05_01).

**Engineering: the Laplace transform.** $\mathcal L\lbrace f\rbrace(s)=\int_0^\infty e^{-st}f(t)\,dt$. For example $\mathcal L\lbrace e^{at}\rbrace(s)=\int_0^\infty e^{-(s-a)t}\,dt=\dfrac1{s-a}$, convergent for $s>a$. The Differential equations course uses this transform to solve linear equations.

**Machine learning and probability.** A density must satisfy $\int_{-\infty}^\infty p=1$, an improper integral. The Cauchy distribution $p(x)=\dfrac1{\pi(1+x^2)}$ satisfies it (example 1), but $\int_{-\infty}^\infty\lvert x\rvert p(x)\,dx$ diverges (limit comparison with $1/x$): the Cauchy distribution has no mean, so its sample averages do not converge.

## Exercises

**Basic.**

1. Compute $\int_1^\infty\dfrac{dx}{x^3}$ and $\int_0^1\dfrac{dx}{\sqrt x}$.
2. Compute $\int_0^\infty xe^{-x^2}\,dx$. Decide whether $\int_2^\infty\dfrac{dx}{x\ln x}$ converges.

<details markdown="1">
<summary>Answers</summary>

1. $\tfrac12$; $2$.
2. $\Big[-\tfrac12e^{-x^2}\Big]_0^\infty=\tfrac12$. $\int_2^b\dfrac{dx}{x\ln x}=\ln\ln b-\ln\ln2\to\infty$: divergent.

</details>

**Intermediate.**

3. Decide convergence: $\int_1^\infty\dfrac{dx}{x^2+\sqrt x}$ and $\int_1^\infty\dfrac{2+\cos x}{\sqrt x}\,dx$.
4. Compute $\displaystyle\int_0^\infty\frac{dx}{\sqrt x\,(1+x)}$ (improper at both ends).
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Converges, since the integrand is $\le\tfrac1{x^2}$. Diverges, since the integrand is $\ge\tfrac1{\sqrt x}$ ($p=\tfrac12$).
4. $u=\sqrt x$, $dx=2u\,du$: $\int_0^\infty\dfrac{2\,du}{1+u^2}=\pi$.
{: start="3"}

</details>

**Advanced.**

5. For which $p$ does $\int_2^\infty\dfrac{dx}{x(\ln x)^p}$ converge?
6. Show that $\mathcal L\lbrace t\rbrace(s)=\int_0^\infty te^{-st}\,dt=\dfrac1{s^2}$ for $s>0$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $u=\ln x$ gives $\int_{\ln2}^\infty\dfrac{du}{u^p}$: convergent exactly when $p>1$.
6. By parts with $u=t$ (as for the mean of the exponential distribution in lesson 05_02), using $be^{-sb}\to0$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate $\displaystyle\int_0^\infty \frac{dx}{(1+x^2)^2}$ and $\displaystyle\int_0^1 \ln x\,dx$.
8. Determine whether $\displaystyle\int_0^\infty \frac{\sin^2 x}{x^2}\,dx$ converges.
9. Find all $\alpha\in\mathbb{R}$ for which $\displaystyle\int_0^1 \frac{dx}{x^\alpha (1-x)^{1-\alpha}}$ converges.
10. Show that $\displaystyle\int_1^\infty \frac{\sin x}{x}\,dx$ converges conditionally, but not absolutely.
11. Compute the Cauchy principal value of $\displaystyle\int_{-1}^2 \frac{dx}{x}$ and explain why the ordinary improper integral diverges.
12. Evaluate $\displaystyle\int_0^\infty e^{-ax}\cos(bx)\,dx$ for $a>0$, $b\in\mathbb{R}$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. (a) $\left[\dfrac{x}{2(1+x^2)}+\dfrac{1}{2}\arctan x\right]_0^\infty = \dfrac{\pi}{4}$. (b) $\lim_{\varepsilon\to 0^+}[x\ln x - x]_\varepsilon^1 = -1$.
8. At $x=0$, $\lim_{x\to 0}\dfrac{\sin^2 x}{x^2}=1$ (removable singularity). On $[1,\infty)$, $0\le\dfrac{\sin^2 x}{x^2}\le\dfrac{1}{x^2}$, so it converges.
9. At $x=0^+$ we need $\alpha<1$; at $x=1^-$ we need $1-\alpha<1 \iff \alpha>0$. Thus it converges if and only if $0<\alpha<1$.
10. Integration by parts gives $\int_1^B\dfrac{\sin x}{x}\,dx = \left[-\dfrac{\cos x}{x}\right]_1^B - \int_1^B\dfrac{\cos x}{x^2}\,dx$, which converges as $B\to\infty$. Meanwhile $\int_{k\pi}^{(k+1)\pi}\dfrac{\lvert\sin x\rvert}{x}\,dx \ge \dfrac{2}{(k+1)\pi}$, so absolute convergence fails.
11. The ordinary integral diverges since $\int_0^2\dfrac{dx}{x}=\infty$. Cauchy principal value: $\lim_{\varepsilon\to 0^+}\left(\int_{-1}^{-\varepsilon}\dfrac{dx}{x}+\int_{\varepsilon}^2\dfrac{dx}{x}\right)=\ln 2$.
12. Integrating by parts twice yields $\dfrac{a}{a^2+b^2}$ since $a>0$ kills the upper limit.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- An improper integral is the limit of ordinary integrals as a limit of integration goes to infinity or to a point where the integrand is unbounded.
- $\int_1^\infty x^{-p}$ converges for $p>1$; $\int_0^1x^{-p}$ converges for $p<1$.
- Compare with $x^{-p}$ or $e^{-x}$; use limit comparison for functions "of the same size"; absolute convergence implies convergence.
- $\int_{-\infty}^\infty$ needs both halves to converge; the symmetric limit is not enough.
- Applications: escape velocity, perpetuities, the Laplace transform, normalising densities.
</div>
