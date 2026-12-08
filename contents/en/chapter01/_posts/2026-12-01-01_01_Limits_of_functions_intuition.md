---
layout: post
title: "Limits of functions: intuition"
chapter: '01'
order: 1
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Estimating limits with tables and graphs; a limit describes the values of a function near a, not the value at a."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- estimate $\lim_{x\to a}f(x)$ from a table of values taken on both sides of $a$;
- explain why the limit at $a$ does not depend on $f(a)$, even when $f(a)$ is undefined;
- recognise three ways a limit can fail to exist: different one-sided values, blow-up, oscillation;
- know when a table of values misleads you.

</div>

## Why this lesson

A ball in free fall covers $s(t)=4.9t^2$ metres after $t$ seconds. Its average velocity from $t=2$ to $t=2+h$ is

$$
\frac{s(2+h)-s(2)}{h}=\frac{4.9(4+4h+h^2)-19.6}{h}=19.6+4.9h .
$$

| $h$ | 0.1 | 0.01 | 0.001 |
|---|---|---|---|
| average velocity (m/s) | 20.09 | 19.649 | 19.6049 |

You cannot set $h=0$, since dividing by 0 is meaningless. But as $h$ shrinks the result gets closer to 19.6. We say the *instantaneous* velocity at $t=2$ is $19.6$ m/s and write $\lim_{h\to0}(19.6+4.9h)=19.6$. All of chapter 2 on derivatives rests on this idea.

## Limits: the idea

<div class="textbook-definition" markdown="1">
**Definition 1 (Limit, intuitive form).** Let $f$ be defined near $a$ (possibly not at $a$ itself). We write

$$\lim_{x\to a}f(x)=L$$

if $f(x)$ is as close to $L$ as we like whenever $x$ is close enough to $a$ and $x\ne a$.
</div>

"As close as we like" and "close enough" are made precise with ε and δ in the next lesson. Two points to remember now:

- only $x\ne a$ matter, so the value $f(a)$ (if any) has no effect on the limit;
- $x$ approaches $a$ from both sides.

<div class="textbook-example" markdown="1">
**Example 1.** Estimate $\lim_{x\to1}\dfrac{x^2-1}{x-1}$.

The function is undefined at $x=1$. Table:

| $x$ | 0.9 | 0.99 | 0.999 | 1.001 | 1.01 | 1.1 |
|---|---|---|---|---|---|---|
| $f(x)$ | 1.9 | 1.99 | 1.999 | 2.001 | 2.01 | 2.1 |

The limit is 2. Reason: for $x\ne1$, $\dfrac{x^2-1}{x-1}=\dfrac{(x-1)(x+1)}{x-1}=x+1$. The graph is the line $y=x+1$ with a hole at $(1,2)$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Limits depend only on nearby values).** If $f(x)=g(x)$ for all $x\ne a$ in an interval containing $a$, and $\lim_{x\to a}g(x)=L$, then $\lim_{x\to a}f(x)=L$.
</div>

This is immediate from Definition 1, which only looks at $x\ne a$. Lesson 01_02 proves it with ε–δ. It justifies the "simplify, then substitute" step in Example 1.

<div class="textbook-example" markdown="1">
**Example 2.** Estimate $\lim_{x\to0}\dfrac{\sin x}{x}$ ($x$ in radians).

| $x$ | 0.1 | 0.01 | 0.001 |
|---|---|---|---|
| $\dfrac{\sin x}{x}$ | 0.998334 | 0.999983 | 0.9999998 |

The function is even, so negative $x$ give the same values. The limit looks like 1. A table is not a proof; lesson 01_04 proves it with the squeeze theorem.
</div>

## When a limit does not exist

<div class="textbook-example" markdown="1">
**Example 3.** These three functions have no limit at $0$.

1. $f(x)=\dfrac{\lvert x\rvert}{x}$: equals $1$ for $x>0$ and $-1$ for $x<0$. The two sides approach different numbers.
2. $f(x)=\dfrac1{x^2}$: as $x\to0$, $f(x)$ grows without bound ($x=0.01$ gives $10\,000$). We write $\lim_{x\to0}\tfrac1{x^2}=+\infty$, but that means "grows without bound", not a finite limit.
3. $f(x)=\sin\dfrac{\pi}{x}$: at $x=\tfrac1n$ the value is $\sin(n\pi)=0$; at $x=\tfrac2{4n+1}$ it is $\sin\left(\tfrac{(4n+1)\pi}2\right)=1$. Both sequences of points tend to 0, but the values keep jumping between 0 and 1.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Caution: tables can mislead.** For $f(x)=\sin\tfrac\pi x$, trying only $x=0.1,\ 0.01,\ 0.001$ gives $0$ every time, and you would wrongly guess the limit is 0. A table is only a hint. Conclusions must come from algebra or the definition.
</div>

## Interactive

{% include interactive-frame.html path="interactives/chapter01/limit-table-en.html" title="A table of values approaching a" description="Pick a function and watch f(x) as x approaches a from both sides." height="640px" %}

## Applications

**Physics: instantaneous velocity.** Done at the start: instantaneous velocity is the limit of average velocity as the time interval shrinks to 0.

**Scientific computing: cancellation when subtracting nearly equal numbers.** We know (lesson 01_04) that $\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\tfrac12$. But in 64-bit floating point, computing it directly at $x=10^{-8}$ gives $0$: the machine rounds $\cos(10^{-8})$ to exactly $1$, so the numerator is 0. Rewriting $1-\cos x=2\sin^2\tfrac x2$ gives $0.5$. A table computed by machine is trustworthy only if the formula does not subtract nearly equal numbers.

## Exercises

**Basic.**

1. Use $x=\pm0.1,\ \pm0.01,\ \pm0.001$ to estimate $\lim_{x\to0}\dfrac{\sqrt{x+9}-3}{x}$.
2. Compute $\lim_{x\to3}\dfrac{x^2-9}{x-3}$ by simplifying.

<details markdown="1">
<summary>Answers</summary>

1. $x=0.001$ gives $0.166662$. The limit is $\tfrac16\approx0.1667$. Multiply by the conjugate: $\dfrac{\sqrt{x+9}-3}{x}=\dfrac{1}{\sqrt{x+9}+3}\to\dfrac16$.
2. $x+3\to6$.

</details>

**Intermediate.**

3. Estimate $\lim_{x\to0}\dfrac{2^x-1}{x}$ with a table and compare with $\ln2$.
4. Let $f(x)=x^2$ for $x\ne2$ and $f(2)=10$. Find $\lim_{x\to2}f(x)$ and $f(2)$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $x=0.001$ gives $0.69339$; the limit is $\ln2\approx0.69315$.
4. The limit is 4, while $f(2)=10$. The limit ignores the value at the point.
{: start="3"}

</details>

**Advanced.**

5. Show that $\lim_{x\to0}\cos\dfrac1x$ does not exist by choosing two sequences $x_n\to0$ giving different values.
6. A table with $x=10^{-1},\dots,10^{-6}$ shows $\dfrac{1-\cos x}{x^2}$ near $0.5$. Why does a computer give $0$ at $x=10^{-9}$? Propose a stable formula.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $x_n=\tfrac1{2n\pi}$ gives $\cos=1$; $x_n=\tfrac1{(2n+1)\pi}$ gives $\cos=-1$.
6. $\cos(10^{-9})=1-5\cdot10^{-19}$, below the roughly $10^{-16}$ precision of 64-bit numbers, so it rounds to 1. Use $\dfrac{2\sin^2(x/2)}{x^2}$.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Evaluate $\lim_{x\to 2}\dfrac{x^3 - 8}{x^2 - 4}$.
8. Evaluate $\lim_{x\to 0}\dfrac{\sqrt[3]{1 + x} - 1}{x}$ by rationalizing the cube root.
9. Let $f(x) = \dfrac{\lvert x - 3\rvert}{x - 3}$. Find the one-sided limits as $x \to 3^+$ and $x \to 3^-$, and conclude whether $\lim_{x\to 3} f(x)$ exists.
10. Let $f(x) = \sin\dfrac{\pi}{x}$. Find two sequences $x_n \to 0$ and $y_n \to 0$ such that $f(x_n) \to 0$ while $f(y_n) \to 1$, proving that $\lim_{x\to 0}\sin\dfrac{\pi}{x}$ does not exist.
11. For $n \in \mathbb{N}^*$, evaluate $\lim_{x\to 1}\dfrac{x^n - 1}{x - 1}$ by factoring the numerator.
12. In numerical computing, why does $g(x) = \sqrt{x^2 + 1} - x$ suffer from catastrophic cancellation at $x = 10^9$? Rewrite $g(x)$ in a stable form and estimate $g(10^9)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Cancel $(x - 2)$: $\lim_{x\to 2}\dfrac{x^2 + 2x + 4}{x + 2} = \dfrac{12}{4} = 3$.
8. Use $a - b = \dfrac{a^3 - b^3}{a^2 + ab + b^2}$: $\dfrac{1}{\sqrt[3]{(1+x)^2} + \sqrt[3]{1+x} + 1} \to \dfrac{1}{3}$.
9. As $x \to 3^+$, $f(x) = 1 \to 1$; as $x \to 3^-$, $f(x) = -1 \to -1$. The one-sided limits differ, so $\lim_{x\to 3} f(x)$ does not exist.
10. Take $x_n = \dfrac{1}{n} \to 0$ giving $\sin(n\pi) = 0$, and $y_n = \dfrac{2}{4n + 1} \to 0$ giving $\sin\left(2n\pi + \tfrac{\pi}{2}\right) = 1$.
11. Factor $x^n - 1 = (x - 1)(x^{n-1} + x^{n-2} + \dots + 1)$, cancel $(x-1)$, and let $x \to 1$ to obtain $n$.
12. At $x = 10^9$, $\sqrt{x^2 + 1}$ rounds to $x$ in 64-bit floating point, losing significant digits. Multiply by the conjugate: $g(x) = \dfrac{1}{\sqrt{x^2 + 1} + x}$, giving $g(10^9) \approx 5\cdot 10^{-10}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\lim_{x\to a}f(x)=L$: $f(x)$ is near $L$ when $x$ is near $a$, $x\ne a$. The value $f(a)$ does not matter.
- Simplifying and then substituting is a valid way to compute limits (Theorem 1).
- A limit fails to exist when the two sides differ, when the function grows without bound, or when it oscillates.
- A table is only a hint and can be wrong because of oscillation or rounding.
</div>
