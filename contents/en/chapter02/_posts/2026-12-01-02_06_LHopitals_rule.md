---
layout: post
title: "L'Hôpital's rule and indeterminate forms"
chapter: '02'
order: 6
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Resolving 0/0 and ∞/∞ with derivatives, reducing 0·∞, ∞ − ∞, 1^∞, 0^0, ∞^0 to them; comparing the growth of ln x, x^a and e^x; when the rule does not apply."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state L'Hôpital's rule and prove the $\tfrac00$ case with Cauchy's theorem;
- resolve the forms $\tfrac00$, $\tfrac\infty\infty$, $0\cdot\infty$, $\infty-\infty$, $1^\infty$, $0^0$, $\infty^0$;
- compare growth rates $\ln x\ll x^a\ll e^x$;
- recognise when the rule does not apply or leads to circular reasoning.

</div>

## Why this lesson

Relativistic kinetic energy is $K=mc^2\left(\dfrac1{\sqrt{1-v^2/c^2}}-1\right)$. When the speed $v$ is small compared with the speed of light $c$, this should be close to Newton's $\tfrac12mv^2$. Checking that means computing a $\tfrac00$ limit. Equivalent infinitesimals (lesson 01_04) can do it, but L'Hôpital's rule is more mechanical and covers more forms.

## L'Hôpital's rule

<div class="textbook-theorem" markdown="1">
**Theorem 1 (L'Hôpital).** Let $f,g$ be differentiable on an interval around $a$ (except possibly at $a$), with $g\'(x)\ne0$ there. Suppose $\lim_{x\to a}f(x)=\lim_{x\to a}g(x)=0$, or both tend to $\pm\infty$. If $\lim_{x\to a}\dfrac{f\'(x)}{g\'(x)}=L$ (finite or $\pm\infty$), then

$$\lim_{x\to a}\frac{f(x)}{g(x)}=L .$$

The result also holds for one-sided limits and for $x\to\pm\infty$.
</div>

<div class="textbook-proof" markdown="1">
**Proof ($\tfrac00$, $x\to a^+$, finite $L$).** Set $f(a)=g(a)=0$; then $f,g$ are continuous on $[a,x]$ for $x$ near $a$. By Cauchy's theorem (lesson 02_05) there is $c\in(a,x)$ with

$$\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{f'(c)}{g'(c)} .$$

As $x\to a^+$, $c\to a^+$, so the right side tends to $L$. The left limit is similar.
</div>

<div class="textbook-example" markdown="1">
**Example 1 ($\tfrac00$).**

- $\lim_{x\to0}\dfrac{e^x-1-x}{x^2}=\lim_{x\to0}\dfrac{e^x-1}{2x}=\lim_{x\to0}\dfrac{e^x}{2}=\dfrac12$. The rule is used twice; each time check that the form is still $\tfrac00$.
- $\lim_{x\to0}\dfrac{x-\sin x}{x^3}=\lim\dfrac{1-\cos x}{3x^2}=\lim\dfrac{\sin x}{6x}=\dfrac16$. This agrees with exercise 5 of lesson 01_04.
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($\tfrac\infty\infty$: comparing growth).**

- $\lim_{x\to\infty}\dfrac{x^2}{e^x}=\lim\dfrac{2x}{e^x}=\lim\dfrac2{e^x}=0$. In general $\dfrac{x^n}{e^x}\to0$ for every $n$.
- $\lim_{x\to\infty}\dfrac{\ln x}{x^a}=\lim\dfrac{1/x}{ax^{a-1}}=\lim\dfrac1{ax^a}=0$ for every $a>0$.

So as $x\to\infty$: $\ln x\ll x^a\ll e^x$ (every positive power beats the logarithm, the exponential beats every power).
</div>

## Other indeterminate forms

Reduce to $\tfrac00$ or $\tfrac\infty\infty$:

| form | transformation |
|---|---|
| $0\cdot\infty$ | $fg=\dfrac{f}{1/g}$ or $\dfrac{g}{1/f}$ |
| $\infty-\infty$ | common denominator or conjugate |
| $1^\infty$, $0^0$, $\infty^0$ | $f^g=e^{g\ln f}$; find the limit of $g\ln f$ |

<div class="textbook-example" markdown="1">
**Example 3.**

- $0\cdot\infty$: $\lim_{x\to0^+}x\ln x=\lim\dfrac{\ln x}{1/x}=\lim\dfrac{1/x}{-1/x^2}=\lim(-x)=0$.
- $0^0$: $\lim_{x\to0^+}x^x=e^{\lim x\ln x}=e^0=1$. With $x=0.01$: $0.01^{0.01}\approx0.955$.
- $\infty-\infty$: $\lim_{x\to0}\left(\dfrac1x-\dfrac1{\sin x}\right)=\lim\dfrac{\sin x-x}{x\sin x}=\lim\dfrac{\cos x-1}{\sin x+x\cos x}=\lim\dfrac{-\sin x}{2\cos x-x\sin x}=0$.
- $1^\infty$: $\lim_{x\to0}(1+2x)^{1/x}$. The logarithm is $\dfrac{\ln(1+2x)}x\to\lim\dfrac{2/(1+2x)}1=2$, so the limit is $e^2$.
</div>

## When the rule does not apply

<div class="content-box warning-box textbook-block" markdown="1">
**Caution.**

1. *The form must be indeterminate.* $\lim_{x\to0}\dfrac{x+1}{x+2}=\dfrac12$, but differentiating numerator and denominator would give $1$, which is wrong.
2. *The limit of $f\'/g\'$ may fail to exist while the limit of $f/g$ exists.* $\lim_{x\to\infty}\dfrac{x+\sin x}{x}=1$ (divide by $x$), but $\dfrac{1+\cos x}{1}$ oscillates. The rule is only a sufficient condition.
3. *Circular reasoning.* Using L'Hôpital on $\lim\dfrac{\sin x}x$ needs $(\sin x)\'=\cos x$, whose proof (lesson 02_02) uses $\lim\dfrac{\sin x}x=1$. For the standard limits, use the direct proofs of lesson 01_04.
</div>

## Interactive

{% include interactive-frame.html path="interactives/chapter02/lhopital-limit-en.html" title="f/g and f′/g′ near a" description="Zoom in at a: f and g look like two lines." height="700px" %}

## Applications

**Physics: relativity reduces to Newton.** Let $u=\tfrac{v^2}{c^2}$. Then $\dfrac{K}{\tfrac12mv^2}=\dfrac{(1-u)^{-1/2}-1}{u/2}$. As $u\to0$ this is $\tfrac00$, and L'Hôpital gives $\dfrac{\tfrac12(1-u)^{-3/2}}{1/2}\to1$. So $K\approx\tfrac12mv^2$ when $v\ll c$. For a satellite at $8$ km/s, $u\approx7\cdot10^{-10}$ and the two formulas practically coincide.

**Computer science: algorithm complexity.** From Example 2: $\dfrac{n\log n}{n^2}=\dfrac{\log n}{n}\to0$, so an $O(n\log n)$ sort eventually beats an $O(n^2)$ one. But "eventually" can be far away: $x^{0.1}$ overtakes $\ln x$ only for $x>3.4\cdot10^{15}$; at $x=10^6$ we still have $\ln x\approx13.8>x^{0.1}\approx3.98$. A limit only describes behaviour for very large $x$.

## Exercises

**Basic.**

1. Compute $\lim_{x\to0}\dfrac{\tan x-x}{x^3}$.
2. Compute $\lim_{x\to\infty}\dfrac{\ln(x^2+1)}{x}$.

<details markdown="1">
<summary>Answers</summary>

1. $\dfrac{1/\cos^2x-1}{3x^2}=\dfrac{\tan^2x}{3x^2}\to\dfrac13$.
2. $\dfrac{2x/(x^2+1)}{1}\to0$.

</details>

**Intermediate.**

3. Compute $\lim_{x\to0^+}x^{\sin x}$.
4. Compute $\lim_{x\to1}\left(\dfrac{x}{x-1}-\dfrac1{\ln x}\right)$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\sin x\ln x\sim x\ln x\to0$, so the limit is $1$.
4. Common denominator: $\dfrac{x\ln x-x+1}{(x-1)\ln x}$. L'Hôpital twice: $\dfrac{\ln x}{\ln x+1-1/x}\to\dfrac{1/x}{1/x+1/x^2}\to\dfrac12$.
{: start="3"}

</details>

**Advanced.**

5. Compute $\lim_{x\to0}\left(\dfrac{\sin x}x\right)^{1/x^2}$.
6. Prove L'Hôpital's rule for $x\to\infty$ (form $\tfrac00$) by substituting $x=\tfrac1t$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. The logarithm is $\dfrac{\ln(\sin x/x)}{x^2}$. Use $\ln(1+u)\sim u$ with $u=\tfrac{\sin x}x-1\sim-\tfrac{x^2}6$: you get $-\tfrac16$, so the limit is $e^{-1/6}\approx0.846$.
6. $F(t)=f(1/t)$, $G(t)=g(1/t)$, $t\to0^+$. $\dfrac{F\'(t)}{G\'(t)}=\dfrac{-f\'(1/t)/t^2}{-g\'(1/t)/t^2}=\dfrac{f\'(x)}{g\'(x)}$.
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 2)

Ten Differentiation problems from Demidovich (Ch. 2, Sec. 1–9):

1. Differentiate $y = \ln\left(x + \sqrt{x^2 + a^2}\right)$.
2. Find $y'$ for $y = x^{\sin x}$ ($x > 0$).
3. Find $y'_x$ implicitly for $x^3 + y^3 - 3axy = 0$.
4. Find $y'_x$ and $y''_{xx}$ for the cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$.
5. Find the angle of intersection at the origin between $y = \tan x$ and $y = 2x$.
6. Use Leibniz's rule to find $(x^2 e^{2x})^{(n)}$.
7. Approximate $\sqrt[3]{1.03}$ using a first-order differential.
8. Verify Rolle's theorem for $f(x) = (x - 1)(x - 2)(x - 3)$ on $[1, 3]$.
9. Evaluate $\lim_{x\to 0}\dfrac{e^x - e^{-x} - 2x}{x - \sin x}$.
10. Evaluate $\lim_{x\to 0^+} x^x$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 2)</summary>

1. $1/\sqrt{x^2 + a^2}$.
2. $x^{\sin x}\left(\cos x\ln x + \tfrac{\sin x}{x}\right)$.
3. $(ay - x^2)/(y^2 - ax)$.
4. $\cot(t/2)$ and $-1/(4a\sin^4(t/2))$.
5. $\arctan(1/3)$.
6. $2^n e^{2x}\left(x^2 + nx + \tfrac{n(n-1)}{4}\right)$.
7. $1.01$.
8. $x = 2 \pm \sqrt{3}/3$.
9. $2$.
10. $1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\tfrac00$ or $\tfrac\infty\infty$: $\lim\tfrac fg=\lim\tfrac{f\'}{g\'}$ if the right side exists. Proved with Cauchy's theorem.
- $0\cdot\infty$: rewrite as a quotient. $\infty-\infty$: common denominator. $1^\infty$, $0^0$, $\infty^0$: write $f^g=e^{g\ln f}$.
- $\ln x\ll x^a\ll e^x$ as $x\to\infty$.
- Check the form before each use; the rule is only sufficient; avoid circular arguments with the standard limits.
</div>
