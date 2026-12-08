---
layout: post
title: "Limit laws, one-sided limits and limits at infinity"
chapter: '01'
order: 3
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Sum, product and quotient rules, the squeeze theorem, left and right limits, limits as x tends to infinity, and asymptotes."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute limits with the sum, product and quotient rules without going back to ε–δ;
- remove a $\tfrac00$ form by factoring or multiplying by a conjugate;
- use the squeeze theorem for a bounded function times an infinitesimal;
- compute one-sided limits and limits at infinity, and find vertical and horizontal asymptotes.

</div>

## Why this lesson

A skydiver falls with velocity $v(t)=\dfrac{mg}{k}\left(1-e^{-kt/m}\right)$ when air resistance is proportional to velocity. With $m=70$ kg, $g=9.8$ m/s², $k=14$ kg/s, what velocity does she approach for large $t$? We need $\lim_{t\to\infty}v(t)$. Writing an ε–δ proof for every such limit would be far too long. This lesson gives rules for computing quickly.

## The basic rules

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Limit laws).** Suppose $\lim_{x\to a}f(x)=L$ and $\lim_{x\to a}g(x)=M$. Then

1. $\lim_{x\to a}\big(f(x)\pm g(x)\big)=L\pm M$;
2. $\lim_{x\to a}c\,f(x)=cL$;
3. $\lim_{x\to a}f(x)g(x)=LM$;
4. $\lim_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac LM$ if $M\ne0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sum rule).** Let $\varepsilon>0$. There is $\delta_1$ with $0<\lvert x-a\rvert<\delta_1\Rightarrow\lvert f(x)-L\rvert<\tfrac\varepsilon2$ and $\delta_2$ with $0<\lvert x-a\rvert<\delta_2\Rightarrow\lvert g(x)-M\rvert<\tfrac\varepsilon2$. For $\delta=\min(\delta_1,\delta_2)$ and $0<\lvert x-a\rvert<\delta$:

$$\lvert(f+g)(x)-(L+M)\rvert\le\lvert f(x)-L\rvert+\lvert g(x)-M\rvert<\varepsilon .$$

The product and quotient rules are proved similarly, using $fg-LM=f(g-M)+M(f-L)$ and the fact that $f$ is bounded near $a$.
</div>

Consequence: for a polynomial $p$, $\lim_{x\to a}p(x)=p(a)$; for a rational function $\tfrac pq$ with $q(a)\ne0$, the limit is $\tfrac{p(a)}{q(a)}$. You may substitute directly. Only when substitution gives $\tfrac00$ do you need to transform.

<div class="textbook-example" markdown="1">
**Example 1.** Compute $\lim_{x\to2}\dfrac{x^3-8}{x^2-4}$.

Substituting $x=2$ gives $\tfrac00$. Factor: $x^3-8=(x-2)(x^2+2x+4)$, $x^2-4=(x-2)(x+2)$. For $x\ne2$:

$$\frac{x^3-8}{x^2-4}=\frac{x^2+2x+4}{x+2}\ \xrightarrow{x\to2}\ \frac{12}{4}=3 .$$

</div>

## The squeeze theorem

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Squeeze theorem).** Suppose $g(x)\le f(x)\le h(x)$ for all $x\ne a$ near $a$, and $\lim_{x\to a}g(x)=\lim_{x\to a}h(x)=L$. Then $\lim_{x\to a}f(x)=L$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $\varepsilon>0$. Choose $\delta>0$ small enough that for $0<\lvert x-a\rvert<\delta$ the squeeze inequalities hold, $L-\varepsilon<g(x)$, and $h(x)<L+\varepsilon$. Then $L-\varepsilon<g(x)\le f(x)\le h(x)<L+\varepsilon$, i.e. $\lvert f(x)-L\rvert<\varepsilon$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Compute $\lim_{x\to0}x^2\sin\dfrac1x$.

The product rule does not apply, since $\sin\tfrac1x$ has no limit. But $-1\le\sin\tfrac1x\le1$, so $-x^2\le x^2\sin\tfrac1x\le x^2$. Both bounds tend to 0, so the limit is 0. General pattern: a bounded function times a function tending to 0 tends to 0.
</div>

## One-sided limits

<div class="textbook-definition" markdown="1">
**Definition 1 (Right and left limits).** $\lim_{x\to a^+}f(x)=L$ if for every $\varepsilon>0$ there is $\delta>0$ with $a<x<a+\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$. The left limit $\lim_{x\to a^-}$ is defined the same way with $a-\delta<x<a$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3.** $\lim_{x\to a}f(x)=L$ if and only if both one-sided limits exist and equal $L$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** Let $f(x)=x^2$ for $x<1$ and $f(x)=3-2x$ for $x\ge1$. Then $\lim_{x\to1^-}f(x)=1$ and $\lim_{x\to1^+}f(x)=1$, so $\lim_{x\to1}f(x)=1$. If the right branch were $3-x$ instead, the right limit would be 2, different from the left limit, and there would be no limit at 1.
</div>

## Limits at infinity and asymptotes

$\lim_{x\to\infty}f(x)=L$ means: for every $\varepsilon>0$ there is $N$ with $x>N\Rightarrow\lvert f(x)-L\rvert<\varepsilon$. The line $y=L$ is then a *horizontal asymptote*. If $f(x)\to\pm\infty$ as $x\to a^+$ or $x\to a^-$, the line $x=a$ is a *vertical asymptote*.

Technique for rational functions: divide numerator and denominator by the highest power in the denominator and use $\tfrac1{x^k}\to0$.

<div class="textbook-example" markdown="1">
**Example 4.**

- $\lim_{x\to\infty}\dfrac{3x^2-x}{2x^2+5}=\lim_{x\to\infty}\dfrac{3-1/x}{2+5/x^2}=\dfrac32$.
- $f(x)=\dfrac{2x+1}{x-1}$ has horizontal asymptote $y=2$ (since $\tfrac{2+1/x}{1-1/x}\to2$) and vertical asymptote $x=1$: as $x\to1^+$ the numerator $\to3$ and the denominator $\to0^+$, so $f\to+\infty$; as $x\to1^-$, $f\to-\infty$.
- $\lim_{x\to\infty}\left(\sqrt{x^2+x}-x\right)$ has the form $\infty-\infty$. Multiply by the conjugate:

$$\sqrt{x^2+x}-x=\frac{x}{\sqrt{x^2+x}+x}=\frac{1}{\sqrt{1+1/x}+1}\to\frac12 .$$

</div>

## Applications

**Physics: terminal velocity.** Since $e^{-kt/m}\to0$ as $t\to\infty$, $\lim_{t\to\infty}v(t)=\dfrac{mg}{k}=\dfrac{70\cdot9.8}{14}=49$ m/s (about 176 km/h). The line $v=49$ is a horizontal asymptote of the velocity graph.

**Economics: long-run average cost.** A workshop has fixed cost 5000 (thousand VND) and variable cost 20 per item. Average cost is $\bar C(q)=\dfrac{5000+20q}{q}=20+\dfrac{5000}q$. As $q\to\infty$, $\bar C\to20$: the more you produce, the smaller the share of fixed cost per item, but the average never drops below the variable cost.

## Exercises

**Basic.**

1. Compute $\lim_{x\to-1}\dfrac{x^2+3x+2}{x+1}$.
2. Compute $\lim_{x\to\infty}\dfrac{5x^3-2}{x^3+4x}$.

<details markdown="1">
<summary>Answers</summary>

1. $\dfrac{(x+1)(x+2)}{x+1}=x+2\to1$.
2. $5$.

</details>

**Intermediate.**

3. Compute $\lim_{x\to0}\dfrac{\sqrt{1+x}-\sqrt{1-x}}{x}$.
4. Find the asymptotes of $f(x)=\dfrac{x^2}{x^2-4}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Multiply by the conjugate: $\dfrac{2x}{x(\sqrt{1+x}+\sqrt{1-x})}\to\dfrac22=1$.
4. Horizontal asymptote $y=1$; vertical asymptotes $x=2$ and $x=-2$.
{: start="3"}

</details>

**Advanced.**

5. Compute $\lim_{x\to\infty}\dfrac{\sin x}{x}$ and explain why it does not contradict $\lim_{x\to0}\dfrac{\sin x}x=1$.
6. Prove the product rule in Theorem 1. Hint: first show that $f$ is bounded near $a$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\left\lvert\tfrac{\sin x}x\right\rvert\le\tfrac1x\to0$, so the limit is 0. The two limits are taken at different places ($x\to\infty$ and $x\to0$).
6. With $\varepsilon=1$, near $a$ we have $\lvert f(x)\rvert<\lvert L\rvert+1$. Then $\lvert fg-LM\rvert\le\lvert f\rvert\,\lvert g-M\rvert+\lvert M\rvert\,\lvert f-L\rvert$.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Evaluate $\lim_{x\to +\infty}\left(\sqrt{x^2 + 3x} - x\right)$.
8. Evaluate $\lim_{x\to -\infty}\dfrac{2x + \sqrt{x^2 + 1}}{3x - 1}$.
9. Evaluate $\lim_{x\to 1}\left(\dfrac{1}{x - 1} - \dfrac{3}{x^3 - 1}\right)$.
10. Use the squeeze theorem to evaluate $\lim_{x\to +\infty}\dfrac{x + \cos x}{x - \sin x}$.
11. Find the one-sided limits $\lim_{x\to 2^+} e^{1/(x - 2)}$ and $\lim_{x\to 2^-} e^{1/(x - 2)}$.
12. Find all vertical and horizontal asymptotes of $f(x) = \dfrac{\sqrt{4x^2 + 1}}{x - 1}$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Multiply by the conjugate: $\dfrac{3x}{\sqrt{x^2 + 3x} + x} = \dfrac{3}{\sqrt{1 + 3/x} + 1} \to \dfrac{3}{2}$.
8. For $x < 0$, $\sqrt{x^2 + 1} = -x\sqrt{1 + 1/x^2}$. Divide numerator and denominator by $x$: $\dfrac{2 - \sqrt{1 + 1/x^2}}{3 - 1/x} \to \dfrac{2 - 1}{3} = \dfrac{1}{3}$.
9. Combine fractions: $\dfrac{x^2 + x - 2}{x^3 - 1} = \dfrac{(x - 1)(x + 2)}{(x - 1)(x^2 + x + 1)} \to \dfrac{3}{3} = 1$.
10. For $x > 1$, $\dfrac{x - 1}{x + 1} \le \dfrac{x + \cos x}{x - \sin x} \le \dfrac{x + 1}{x - 1}$. Both bounds tend to $1$, so the limit is $1$.
11. As $x \to 2^+$, $\tfrac{1}{x-2} \to +\infty \implies e^{1/(x-2)} \to +\infty$. As $x \to 2^-$, $\tfrac{1}{x-2} \to -\infty \implies e^{1/(x-2)} \to 0$.
12. Vertical asymptote $x = 1$. As $x \to +\infty$, $f(x) \to 2$; as $x \to -\infty$, $f(x) \to -2$. Thus there are two horizontal asymptotes $y = 2$ and $y = -2$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The limit of a sum, product or quotient is the sum, product or quotient of the limits (nonzero denominator). For polynomials and rational functions, substitute unless you get $\tfrac00$.
- $\tfrac00$: factor or multiply by a conjugate. $\infty-\infty$ with roots: multiply by a conjugate.
- Squeeze theorem: a bounded function times a function tending to 0 tends to 0.
- A limit exists iff the two one-sided limits are equal. Horizontal asymptote: limit at infinity; vertical asymptote: the function tends to $\pm\infty$.
</div>
