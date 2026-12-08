---
layout: post
title: "Standard limits, infinitesimals and infinitely large quantities"
chapter: '01'
order: 4
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Proof that sin x / x tends to 1, the limit (1 + 1/x)^x = e, equivalent infinitesimals, o and O notation, and replacing equivalents when computing limits."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- prove $\lim_{x\to0}\dfrac{\sin x}x=1$ with the squeeze theorem;
- use $\lim_{x\to\infty}\left(1+\tfrac1x\right)^x=e$ for $1^\infty$ forms;
- compare infinitesimals with $\sim$, $o$ and $O$;
- replace equivalent infinitesimals in products and quotients, and know why not in sums.

</div>

## Why this lesson

The pendulum equation is $\theta\'\'=-\tfrac gL\sin\theta$. High-school physics replaces $\sin\theta$ by $\theta$ and gets simple harmonic motion with period $2\pi\sqrt{L/g}$. How good is that replacement? For $\theta=10^\circ\approx0.17453$ rad, $\sin\theta\approx0.17365$, an error of about $0.5\%$. The underlying reason is $\sin\theta/\theta\to1$ as $\theta\to0$: the two are *equivalent infinitesimals*. This lesson proves that limit and builds a computing method on it.

## The limit sin x / x

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $\displaystyle\lim_{x\to0}\frac{\sin x}{x}=1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Take $0<x<\tfrac\pi2$ on the unit circle with centre $O$, $A=(1,0)$, $P=(\cos x,\sin x)$, and $T=(1,\tan x)$ where ray $OP$ meets the tangent at $A$. Compare three areas: triangle $OAP$ lies inside sector $OAP$, which lies inside triangle $OAT$. So

$$\frac{\sin x}2<\frac x2<\frac{\tan x}2 .$$

Divide by $\tfrac{\sin x}2>0$ and take reciprocals: $\cos x<\dfrac{\sin x}x<1$. As $x\to0^+$, $\cos x\to1$, so by the squeeze theorem $\tfrac{\sin x}x\to1$. The function $\tfrac{\sin x}x$ is even, so the left limit is also 1.
</div>

<div class="textbook-example" markdown="1">
**Example 1.**

- $\lim_{x\to0}\dfrac{\sin3x}{x}=\lim_{x\to0}3\cdot\dfrac{\sin 3x}{3x}=3$.
- $\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\lim_{x\to0}\dfrac{2\sin^2(x/2)}{x^2}=\lim_{x\to0}\dfrac12\left(\dfrac{\sin(x/2)}{x/2}\right)^2=\dfrac12$.
</div>

## The number e

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $\displaystyle\lim_{x\to\infty}\left(1+\frac1x\right)^x=e\approx2.71828$, and equivalently $\displaystyle\lim_{t\to0}(1+t)^{1/t}=e$.
</div>

Chapter 7 proves that the sequence $\left(1+\tfrac1n\right)^n$ is increasing and bounded above (using Bernoulli's inequality), so it converges; its limit is *defined* to be $e$. Here we use the result.

Consequences (using continuity of $\ln$ and $e^x$, lesson 01_05):

$$
\lim_{x\to0}\frac{\ln(1+x)}x=\lim_{x\to0}\ln(1+x)^{1/x}=\ln e=1,\qquad \lim_{x\to0}\frac{e^x-1}x=1 .
$$

For the second, put $t=e^x-1$; then $x=\ln(1+t)$ and $\dfrac{e^x-1}x=\dfrac t{\ln(1+t)}\to1$.

<div class="textbook-example" markdown="1">
**Example 2.** Compute $\lim_{x\to\infty}\left(1+\dfrac2x\right)^x$.

Put $u=x/2$: $\left(1+\tfrac2x\right)^x=\left[\left(1+\tfrac1u\right)^u\right]^2\to e^2\approx7.389$. In general $\left(1+\tfrac ax\right)^x\to e^a$.
</div>

## Infinitesimals and infinitely large quantities

<div class="textbook-definition" markdown="1">
**Definition 1.** $\alpha(x)$ is an *infinitesimal* as $x\to a$ if $\lim_{x\to a}\alpha(x)=0$, and *infinitely large* if $\lvert\alpha(x)\rvert\to\infty$. For infinitesimals $\alpha,\beta$ as $x\to a$:

- $\alpha\sim\beta$ (*equivalent*) if $\lim\dfrac\alpha\beta=1$;
- $\alpha=o(\beta)$ ($\alpha$ is of *higher order* than $\beta$) if $\lim\dfrac\alpha\beta=0$;
- $\alpha=O(\beta)$ if $\left\lvert\dfrac\alpha\beta\right\rvert$ is bounded near $a$.
</div>

Equivalences as $x\to0$ that follow from the above:

| infinitesimal | equivalent to |
|---|---|
| $\sin x$, $\tan x$, $\arcsin x$, $\arctan x$ | $x$ |
| $1-\cos x$ | $\tfrac{x^2}2$ |
| $\ln(1+x)$, $e^x-1$ | $x$ |
| $(1+x)^\alpha-1$ | $\alpha x$ |

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Replacing equivalents).** If $\alpha\sim\alpha_1$ and $\beta\sim\beta_1$ as $x\to a$, then $\lim\dfrac{\alpha}{\beta}=\lim\dfrac{\alpha_1}{\beta_1}$ (whenever the right side exists).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $\dfrac\alpha\beta=\dfrac\alpha{\alpha_1}\cdot\dfrac{\alpha_1}{\beta_1}\cdot\dfrac{\beta_1}\beta$. The first and last factors tend to 1, so by the product rule the limit equals $\lim\dfrac{\alpha_1}{\beta_1}$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.**

- $\lim_{x\to0}\dfrac{\sin3x}{\tan5x}=\lim_{x\to0}\dfrac{3x}{5x}=\dfrac35$.
- $\lim_{x\to0}\dfrac{1-\cos4x}{x\sin x}=\lim_{x\to0}\dfrac{(4x)^2/2}{x\cdot x}=8$.
- $\lim_{x\to0}\dfrac{\ln(1+2x)}{e^{3x}-1}=\dfrac{2x}{3x}=\dfrac23$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Caution: do not replace equivalents inside a difference.** For $\lim_{x\to0}\dfrac{\tan x-\sin x}{x^3}$, replacing $\tan x\sim x$ and $\sin x\sim x$ makes the numerator 0 and gives the wrong answer 0. Correctly: $\tan x-\sin x=\tan x\,(1-\cos x)\sim x\cdot\dfrac{x^2}2$, so the limit is $\dfrac12$. A computer with $x=0.01$ gives $0.500013$.
</div>

## Short video

{% include reel.html src="squeeze-sinx-over-x.mp4" caption="Squeezing sin x / x: three nested areas on the unit circle give cos x < sin x / x < 1, and both ends of the squeeze go to 1 as x → 0; squeezing the wild oscillation x · sin(1/x), using the result to get (1 − cos x)/x² → 1/2, squeezing at infinity sin x / x → 0, the error of sin x ≈ x being about x³/6, and the corollary tan x / x → 1 (silent video, about 3 minutes 10 seconds)." %}

## Applications

**Physics: the small-angle approximation.** $\sin\theta=\theta+o(\theta)$ as $\theta\to0$. For $\theta=0.1$ rad, $\theta-\sin\theta\approx0.000167$, a relative error of $0.17\%$. Chapter 8 gives a sharper estimate: $\theta-\sin\theta\approx\theta^3/6$.

**Economics: continuous compounding.** Deposit 1 unit at annual rate $r$, compounded $n$ times a year; after a year you have $\left(1+\tfrac rn\right)^n$. As $n\to\infty$, by Example 2 this tends to $e^r$. With $r=10\%$:

| compounding | yearly | monthly | daily | continuous |
|---|---|---|---|---|
| amount | 1.1 | 1.104713 | 1.105156 | $e^{0.1}\approx1.105171$ |

More frequent compounding pays more, but the gain is capped by $e^r$.

## Exercises

**Basic.**

1. Compute $\lim_{x\to0}\dfrac{\tan 2x}{x}$.
2. Compute $\lim_{x\to\infty}\left(1-\dfrac3x\right)^x$.

<details markdown="1">
<summary>Answers</summary>

1. $2$.
2. $e^{-3}$.

</details>

**Intermediate.**

3. Compute $\lim_{x\to0}\dfrac{\sqrt{1+x}-1}{\sin x}$.
4. Compute $\lim_{x\to0}(1+\sin x)^{1/x}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\sqrt{1+x}-1\sim\tfrac x2$ and $\sin x\sim x$, so the limit is $\tfrac12$.
4. The logarithm of the expression is $\dfrac{\ln(1+\sin x)}x\sim\dfrac{\sin x}x\to1$, so the limit is $e$.
{: start="3"}

</details>

**Advanced.**

5. Compute $\lim_{x\to0}\dfrac{x-\sin x}{x^3}$ using $\sin x=3\sin\tfrac x3-4\sin^3\tfrac x3$. (The answer is checked again with Taylor series in chapter 8.)
6. Prove: if $\alpha\sim\beta$ as $x\to a$ then $\alpha-\beta=o(\beta)$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Assume the limit $L$ exists. Write $x-\sin x=3\left(\tfrac x3-\sin\tfrac x3\right)+4\sin^3\tfrac x3$ and divide by $x^3$: the first term tends to $\tfrac L9$, the second to $\tfrac4{27}$. So $L=\tfrac L9+\tfrac4{27}$, i.e. $L=\tfrac16$.
6. $\dfrac{\alpha-\beta}\beta=\dfrac\alpha\beta-1\to0$.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Evaluate $\lim_{x\to 0}\dfrac{1 - \cos 4x}{x\sin 2x}$.
8. Evaluate $\lim_{x\to 0}\dfrac{\ln(1 + 3x^2)}{e^{2x^2} - 1}$.
9. Evaluate $\lim_{x\to +\infty}\left(\dfrac{x + 2}{x - 1}\right)^{2x + 1}$.
10. Evaluate $\lim_{x\to 0}\dfrac{\sqrt[3]{1 + x} - \sqrt{1 - x}}{x}$.
11. Evaluate $\lim_{x\to 0}\dfrac{\tan x - \sin x}{x^3}$.
12. Compare the infinitesimals $f(x) = \sqrt{1 + x^2} - 1$ and $g(x) = 1 - \cos x$ as $x \to 0$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $1 - \cos 4x \sim \tfrac{(4x)^2}{2} = 8x^2$ and $x\sin 2x \sim 2x^2$, so the limit is $4$.
8. $\ln(1 + 3x^2) \sim 3x^2$ and $e^{2x^2} - 1 \sim 2x^2$, so the limit is $\dfrac{3}{2}$.
9. Write $\dfrac{x+2}{x-1} = 1 + \dfrac{3}{x-1}$. The product of the excess and exponent is $(2x+1)\dfrac{3}{x-1} \to 6$, so the limit is $e^6$.
10. Add and subtract $1$: $\dfrac{\sqrt[3]{1+x} - 1}{x} + \dfrac{1 - \sqrt{1-x}}{x} \to \dfrac{1}{3} + \dfrac{1}{2} = \dfrac{5}{6}$.
11. $\tan x - \sin x = \tan x(1 - \cos x) \sim x \cdot \dfrac{x^2}{2} = \dfrac{x^3}{2}$, so the limit is $\dfrac{1}{2}$.
12. $f(x) = \dfrac{x^2}{\sqrt{1 + x^2} + 1} \sim \dfrac{x^2}{2}$ and $g(x) \sim \dfrac{x^2}{2}$, hence $\lim_{x\to 0}\dfrac{f(x)}{g(x)} = 1$: they are equivalent infinitesimals ($f \sim g$) of order $2$.
{: start="7"}

</details>

## Demidovich Corner: $1^\infty$ Forms & Rationalizing $n$-th Roots

In B. P. Demidovich (*Problems in Mathematical Analysis*, Ch. 1, Sec. 3), two signature limit techniques are the **general $1^\infty$ exponential formula** and **substituting $x = t^k$ to clear mixed roots**.

<div class="textbook-example" markdown="1">
**Demidovich Examples.**
1. Evaluate $L = \lim_{x\to\infty}\left(\dfrac{x+a}{x+b}\right)^x$. Writing $\dfrac{x+a}{x+b} = 1 + \dfrac{a-b}{x+b}$ gives:
   $$L = \exp\left(\lim_{x\to\infty} x \cdot \frac{a-b}{x+b}\right) = e^{a-b}.$$
2. Evaluate $\lim_{x\to 1}\dfrac{\sqrt[3]{x}-1}{\sqrt{x}-1}$. Substitute $x = t^6$ ($t \to 1$):
   $$\lim_{t\to 1}\frac{t^2 - 1}{t^3 - 1} = \lim_{t\to 1}\frac{(t-1)(t+1)}{(t-1)(t^2+t+1)} = \frac{2}{3}.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\dfrac{\sin x}x\to1$ (squeezed by areas), $\left(1+\tfrac1x\right)^x\to e$, $\dfrac{\ln(1+x)}x\to1$, $\dfrac{e^x-1}x\to1$.
- Equivalent infinitesimals: $\sin x\sim\tan x\sim\ln(1+x)\sim e^x-1\sim x$, $1-\cos x\sim\tfrac{x^2}2$.
- Replace equivalents in products and quotients; never in sums or differences.
- $1^\infty$ forms: reduce to $\left(1+\tfrac ax\right)^x\to e^a$, or take $\ln$.
</div>
