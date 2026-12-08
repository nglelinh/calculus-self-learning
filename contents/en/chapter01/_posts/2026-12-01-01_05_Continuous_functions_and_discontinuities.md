---
layout: post
title: "Continuous functions and types of discontinuity"
chapter: '01'
order: 5
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Continuity at a point, one-sided continuity, continuity of sums, products, compositions and elementary functions; removable, first-kind and second-kind discontinuities."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- check continuity at a point with three conditions;
- use continuity of elementary functions and compositions to compute limits by substitution;
- find parameters that make a piecewise function continuous;
- classify discontinuities: removable, first kind (jump), second kind.

</div>

## Why this lesson

Suppose electricity is billed in tiers: the first 50 kWh at 2000 VND/kWh, anything above 50 kWh at 2100 VND/kWh (illustrative figures). The bill for $x$ kWh is

$$
T(x)=\begin{cases}2000x, & 0\le x\le50,\\ 100\,000+2100(x-50), & x>50.\end{cases}
$$

Using 49.9 kWh or 50.1 kWh changes the bill by only a few hundred VND: $T$ has no jump, $T$ is *continuous*. But the price of the next kWh jumps from 2000 to 2100 at $x=50$. Telling these two behaviours apart is what this lesson is about.

## Continuity at a point

<div class="textbook-definition" markdown="1">
**Definition 1 (Continuity).** $f$ is *continuous at* $a$ if all three hold:

1. $f(a)$ is defined;
2. $\lim_{x\to a}f(x)$ exists;
3. $\lim_{x\to a}f(x)=f(a)$.

In ε–δ form: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-f(a)\rvert<\varepsilon$. $f$ is *right-continuous* at $a$ if $\lim_{x\to a^+}f(x)=f(a)$, *left-continuous* if $\lim_{x\to a^-}f(x)=f(a)$. $f$ is continuous on an interval if it is continuous at every point of it (one-sided at the endpoints of a closed interval).
</div>

Compared with the definition of a limit, $L$ is replaced by $f(a)$ and the condition $x\ne a$ is dropped.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Operations on continuous functions).** If $f,g$ are continuous at $a$, then so are $f\pm g$ and $fg$, and $f/g$ is continuous at $a$ if $g(a)\ne0$.
</div>

Theorem 1 follows at once from the limit laws (lesson 01_03).

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Composition).** If $g$ is continuous at $a$ and $f$ is continuous at $g(a)$, then $f\circ g$ is continuous at $a$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $\varepsilon>0$. Since $f$ is continuous at $b=g(a)$, there is $\eta>0$ with $\lvert y-b\rvert<\eta\Rightarrow\lvert f(y)-f(b)\rvert<\varepsilon$. Since $g$ is continuous at $a$, for this $\eta$ there is $\delta>0$ with $\lvert x-a\rvert<\delta\Rightarrow\lvert g(x)-b\rvert<\eta$. Combining: $\lvert x-a\rvert<\delta\Rightarrow\lvert f(g(x))-f(g(a))\rvert<\varepsilon$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3.** Every elementary function is continuous at every point of its domain.
</div>

We accept Theorem 3 without a full proof: for $\sin$, use $\lvert\sin x-\sin a\rvert=2\left\lvert\cos\tfrac{x+a}2\sin\tfrac{x-a}2\right\rvert\le\lvert x-a\rvert$; for $e^x$ and $\ln$, use monotonicity; the rest follow from Theorems 1 and 2 and the fact that the inverse of a continuous monotone function is continuous.

<div class="textbook-example" markdown="1">
**Example 1.** Compute $\lim_{x\to0}\sqrt{\dfrac{\sin x}{x}+3}$.

The function $u\mapsto\sqrt{u+3}$ is continuous at $u=1$, and $\tfrac{\sin x}x\to1$. By the argument of Theorem 2 the limit is $\sqrt{1+3}=2$. This is the rule "move the limit inside a continuous function" used in lesson 01_04 with $\ln$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Find $a$ so that this function is continuous on $\mathbb{R}$:

$$f(x)=\begin{cases}\dfrac{x^2-4}{x-2}, & x\ne2,\\ a, & x=2.\end{cases}$$

For $x\ne2$, $f(x)=x+2$ is continuous. At $x=2$: $\lim_{x\to2}f(x)=4$. We need $a=f(2)=4$.

Likewise the bill $T$ above is continuous at $50$, since $\lim_{x\to50^-}T=2000\cdot50=100\,000$ and $\lim_{x\to50^+}T=100\,000+0=100\,000=T(50)$.
</div>

## Classifying discontinuities

<div class="textbook-definition" markdown="1">
**Definition 2 (Types of discontinuity).** Suppose $f$ is not continuous at $a$ (but is defined near $a$).

- $a$ is a *removable* discontinuity if $\lim_{x\to a}f(x)$ exists (finite) but differs from $f(a)$, or $f(a)$ is undefined.
- $a$ is a discontinuity of the *first kind* if both one-sided limits exist and are finite but differ. The difference $f(a^+)-f(a^-)$ is the *jump*.
- All other cases (at least one one-sided limit fails to exist or is infinite) are discontinuities of the *second kind*.
</div>

Some books count removable discontinuities as first kind, since both one-sided limits also exist and are finite there.

<div class="textbook-example" markdown="1">
**Example 3.** Classify the discontinuity at $x=0$.

1. $f(x)=\dfrac{\sin x}x$: the limit is 1 and $f(0)$ is undefined. Removable: setting $f(0)=1$ makes $f$ continuous.
2. $f(x)=\dfrac{\lvert x\rvert}x$: $f(0^+)=1$, $f(0^-)=-1$. First kind, jump 2.
3. $f(x)=\dfrac1x$: $f(0^+)=+\infty$. Second kind.
4. $f(x)=\sin\dfrac1x$: neither one-sided limit exists (oscillation). Second kind.
5. $f(x)=\lfloor x\rfloor$ (floor) at every integer $n$: $f(n^-)=n-1$, $f(n^+)=n=f(n)$. First kind, right-continuous.
</div>

## Interactive

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta-en.html" title="Continuity via ε–δ" description="Pick the step function to see that no δ works at a jump." height="760px" %}

## Applications

**Economics: tiered tariffs.** The bill $T(x)$ is continuous, but the marginal price (price of the next kWh) has a first-kind discontinuity at 50 kWh with jump 100 VND/kWh. If instead the tariff charged the *whole* consumption at the price of the highest tier reached, $T$ would jump from $100\,000$ to $50\cdot2100=105\,000$ just after 50 kWh, and using $0.1$ kWh more would add almost 5000 VND. Continuity of $T$ is what makes a tiered tariff fair.

**Machine learning: why the step function was dropped.** The first neural network (the perceptron) used the step activation $H(x)=1$ for $x\ge0$, $0$ for $x<0$, which has a first-kind discontinuity at 0. Gradient-based training needs small weight changes to cause small output changes, so $H$ was replaced by the continuous sigmoid (lesson 00_03).

## Exercises

**Basic.**

1. Where is $f(x)=\dfrac{x^2-x}{x}$ discontinuous, and of what kind?
2. Find $a$ so that $f(x)=\begin{cases}ax+1, & x<1\\\\ x^2+2, & x\ge1\end{cases}$ is continuous at 1.

<details markdown="1">
<summary>Answers</summary>

1. At $x=0$, removable (the limit is $-1$).
2. $a+1=3$, $a=2$.

</details>

**Intermediate.**

3. Classify the discontinuity of $f(x)=\dfrac{1}{1+e^{1/x}}$ at $x=0$.
4. Find $a,b$ so that $f(x)=\begin{cases}x+a, & x<0\\\\ \cos x, & 0\le x\le\pi\\\\ bx, & x>\pi\end{cases}$ is continuous on $\mathbb{R}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $x\to0^+$: $e^{1/x}\to\infty$, $f\to0$. $x\to0^-$: $e^{1/x}\to0$, $f\to1$. First kind, jump $-1$.
4. At 0: $a=1$. At $\pi$: $b\pi=-1$, $b=-\tfrac1\pi$.
{: start="3"}

</details>

**Advanced.**

5. Prove that the Dirichlet function $D(x)=1$ for rational $x$, $0$ for irrational $x$, is discontinuous everywhere.
6. Prove that $g(x)=x\,D(x)$ is continuous at exactly one point.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Every interval contains rationals and irrationals. Take $\varepsilon=\tfrac12$: for every $\delta$ some $x$ in $(a-\delta,a+\delta)$ has $\lvert D(x)-D(a)\rvert=1$.
6. At 0: $\lvert g(x)\rvert\le\lvert x\rvert$, take $\delta=\varepsilon$. At $a\ne0$: rationals near $a$ give values near $a$, irrationals give 0, so there is no limit.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Find $a, b$ so that $f(x) = \begin{cases} \dfrac{\sin ax}{x}, & x < 0 \\ 2, & x = 0 \\ b\cos x + 1, & x > 0 \end{cases}$ is continuous at $x = 0$.
8. Find and classify all discontinuities of $f(x) = \dfrac{x - 2}{x^2 - 4}$.
9. Classify the discontinuity at $x = 0$ of $f(x) = \arctan\dfrac{1}{x}$.
10. Let $f(x) = x\left\lfloor\dfrac{1}{x}\right\rfloor$ for $x \ne 0$ ($\lfloor u\rfloor$ is the floor of $u$). Find $\lim_{x\to 0} f(x)$ and state whether $f(0)$ can be defined to make $f$ continuous at $0$.
11. What kind of discontinuity does $f(x) = \sin\dfrac{1}{x}$ ($x \ne 0$), $f(0) = 0$ have at $x = 0$? Explain.
12. Prove: if $f$ is continuous at $a$, then $\lvert f\rvert$ is continuous at $a$. Give a counterexample showing the converse fails.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $\lim_{x\to 0^-} f(x) = a$, $f(0) = 2$, $\lim_{x\to 0^+} f(x) = b + 1$. We need $a = 2$ and $b = 1$.
8. At $x = 2$: $\lim_{x\to 2} f(x) = \tfrac{1}{4}$ (removable discontinuity). At $x = -2$: $\lim_{x\to -2^\pm} f(x) = \mp\infty$ (discontinuity of the second kind).
9. $\lim_{x\to 0^+} f(x) = \tfrac{\pi}{2}$, $\lim_{x\to 0^-} f(x) = -\tfrac{\pi}{2}$: jump discontinuity (first kind) with jump $\pi$.
10. From $\tfrac{1}{x} - 1 < \lfloor \tfrac{1}{x}\rfloor \le \tfrac{1}{x}$ we get $1 - x < f(x) \le 1$ (for $x > 0$) and $1 \le f(x) < 1 - x$ (for $x < 0$). By the squeeze theorem, $\lim_{x\to 0} f(x) = 1$, so setting $f(0) = 1$ makes $f$ continuous at $0$.
11. Discontinuity of the second kind (essential), because neither one-sided limit exists as $x \to 0^\pm$ (the function oscillates between $-1$ and $1$).
12. $\big\lvert\lvert f(x)\rvert - \lvert f(a)\rvert\big\rvert \le \lvert f(x) - f(a)\rvert \to 0$. Converse fails for $f(x) = 1$ ($x \ge 0$), $f(x) = -1$ ($x < 0$): $\lvert f\rvert \equiv 1$ is continuous at $0$, while $f$ is not.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $f$ is continuous at $a$: $f(a)$ is defined and $\lim_{x\to a}f(x)=f(a)$.
- Sums, products, quotients (nonzero denominator) and compositions of continuous functions are continuous. Elementary functions are continuous on their domains, so limits are computed by substitution.
- Removable: the limit exists but differs from $f(a)$. First kind: finite, different one-sided limits. Second kind: everything else.
</div>
