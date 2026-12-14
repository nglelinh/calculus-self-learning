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

**Learning objectives.** After this lesson, you will be able to:

- explain *why* the algebraic limit laws allow rapid calculation without returning to an $\varepsilon$–$\delta$ proof every time;
- resolve $\tfrac{0}{0}$ and $\infty-\infty$ indeterminate forms by factoring or multiplying by a conjugate;
- apply the squeeze theorem to a bounded function multiplied by an infinitesimal;
- compute one-sided limits and limits at infinity (paying attention to the sign of square roots as $x\to -\infty$), and determine vertical and horizontal asymptotes.

</div>

## 1. Opening problem: Terminal velocity of a skydiver

A skydiver of mass $m = 70\text{ kg}$ falls through air with drag proportional to velocity (drag coefficient $k = 14\text{ kg/s}$, gravitational acceleration $g = 9.8\text{ m/s}^2$). From mechanics, her velocity at time $t$ seconds is:

$$
v(t)=\frac{mg}{k}\left(1-e^{-kt/m}\right).
$$

**Question:** After falling for a long time (very large $t$), does the skydiver's speed keep increasing forever, or does it approach a steady threshold? If we had to use the $\varepsilon$–$\delta$ definition (lesson 01_02) from scratch for every complicated expression such as $\lim_{t\to\infty} v(t)$ or $\lim_{x\to 2}\dfrac{x^3-8}{x^2-4}$, the work would be far too heavy.

We need a set of "algebraic rules" to break a large expression into smaller pieces with known limits, while also handling three common extensions:
- **$\frac{0}{0}$ and $\infty-\infty$ indeterminate forms:** where direct substitution fails to give a number.
- **Oscillating factors or factors without individual limits:** such as $x^2\sin\frac{1}{x}$ as $x \to 0$.
- **One-sided limits and limits at infinity:** to describe jump/corner points, vertical asymptotes, and long-run behavior ($t \to \infty$).

## 2. Geometric intuition and core ideas

![Squeeze theorem for x^2 sin(1/x)]({{ site.baseurl }}/img/chapter01/01_03_squeeze_theorem.svg)
*The graph of $f(x) = x^2\sin(1/x)$ is squeezed between $-x^2$ and $x^2$, forcing $\lim_{x\to 0} f(x) = 0$.*

1. **Algebra of limits:** If as $x \to a$, $f(x)$ approaches $L$ and $g(x)$ approaches $M$, then the sum $f(x)+g(x)$ naturally approaches $L+M$, the product approaches $LM$, and the quotient approaches $L/M$ (provided the denominator does not approach $0$).
2. **Squeeze intuition:** Imagine walking continuously between two friends $g(x)$ and $h(x)$ ($g(x) \le f(x) \le h(x)$). If both friends pass through the exact same doorway at height $L$, you have no choice but to pass through height $L$ too—even if you bounce back and forth wildly between them along the way!
3. **One-sided and infinite behavior:** When a graph breaks at $x = a$, we examine the left branch ($x \to a^-$) and right branch ($x \to a^+$) separately. As $x \to \pm\infty$, a graph that flattens onto a horizontal line $y = L$ has a **horizontal asymptote**; when $f(x) \to \pm\infty$ near $x = a$, the graph shoots vertically along the wall $x = a$, called a **vertical asymptote**.

## 3. Basic limit laws and the squeeze theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Limit laws).** Suppose $\lim_{x\to a}f(x)=L$ and $\lim_{x\to a}g(x)=M$ (both limits exist and are finite). Then

1. $\lim_{x\to a}\big(f(x)\pm g(x)\big)=L\pm M$;
2. $\lim_{x\to a}c\,f(x)=cL$;
3. $\lim_{x\to a}f(x)g(x)=LM$;
4. $\lim_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac{L}{M}$ if $M\ne0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (sum rule).** Let $\varepsilon>0$. There exist $\delta_1>0$ such that $0<\lvert x-a\rvert<\delta_1\Rightarrow\lvert f(x)-L\rvert<\tfrac{\varepsilon}{2}$ and $\delta_2>0$ such that $0<\lvert x-a\rvert<\delta_2\Rightarrow\lvert g(x)-M\rvert<\tfrac{\varepsilon}{2}$. For $\delta=\min(\delta_1,\delta_2)$ and $0<\lvert x-a\rvert<\delta$:

$$\lvert(f+g)(x)-(L+M)\rvert\le\lvert f(x)-L\rvert+\lvert g(x)-M\rvert<\varepsilon .$$

The product and quotient rules are proved similarly, using the identity $fg-LM=f(g-M)+M(f-L)$ and the fact that $f$ is bounded near $a$.
</div>

**Important point ("Why does this matter?"):** Theorem 1 requires *both* $\lim f(x)$ and $\lim g(x)$ to exist and be finite before splitting the limit. Forgetting this hypothesis leads to errors: for instance, with $f(x) = \frac{1}{x}$ and $g(x) = x$, $\lim_{x\to 0}\big(f(x)g(x)\big) = 1$, yet we cannot split this into $(\lim_{x\to 0}\frac{1}{x})(\lim_{x\to 0} x)$ because $\lim_{x\to 0}\frac{1}{x}$ does not exist finitely!

Direct consequence: for any polynomial $p$, $\lim_{x\to a}p(x)=p(a)$; for any rational function $\tfrac{p}{q}$ with $q(a)\ne0$, the limit is $\tfrac{p(a)}{q(a)}$. You may substitute directly; only when substitution yields $\tfrac{0}{0}$ do you need to transform the expression algebraically first.

<div class="textbook-example" markdown="1">
**Example 1.** Compute $\lim_{x\to2}\dfrac{x^3-8}{x^2-4}$.

Substituting $x=2$ gives $\tfrac{0}{0}$. Factor: $x^3-8=(x-2)(x^2+2x+4)$ and $x^2-4=(x-2)(x+2)$. For $x\ne2$:

$$\frac{x^3-8}{x^2-4}=\frac{x^2+2x+4}{x+2}\ \xrightarrow{x\to2}\ \frac{12}{4}=3 .$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Squeeze theorem).** Suppose $g(x)\le f(x)\le h(x)$ for all $x\ne a$ near $a$, and $\lim_{x\to a}g(x)=\lim_{x\to a}h(x)=L$. Then $\lim_{x\to a}f(x)=L$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $\varepsilon>0$. Choose $\delta>0$ small enough that for $0<\lvert x-a\rvert<\delta$ the squeeze inequalities hold, $L-\varepsilon<g(x)$, and $h(x)<L+\varepsilon$. Then $L-\varepsilon<g(x)\le f(x)\le h(x)<L+\varepsilon$, i.e., $\lvert f(x)-L\rvert<\varepsilon$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Compute $\lim_{x\to0}x^2\sin\dfrac{1}{x}$.

The product rule does not apply, because $\sin\tfrac{1}{x}$ oscillates and has no limit as $x \to 0$. However, $-1\le\sin\tfrac{1}{x}\le1$, so $-x^2\le x^2\sin\tfrac{1}{x}\le x^2$. Both bounding functions tend to $0$, so the limit is $0$. General pattern: **a bounded function multiplied by a function tending to $0$ always tends to $0$**.
</div>

## 4. One-sided limits, limits at infinity, and asymptotes

<div class="textbook-definition" markdown="1">
**Definition 1 (Right- and left-hand limits).** $\lim_{x\to a^+}f(x)=L$ if for every $\varepsilon>0$ there is $\delta>0$ such that $a<x<a+\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$. The left-hand limit $\lim_{x\to a^-}f(x)=L$ is defined analogously with $a-\delta<x<a$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3.** $\lim_{x\to a}f(x)=L$ if and only if both one-sided limits exist and equal $L$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** Let $f(x)=x^2$ for $x<1$ and $f(x)=3-2x$ for $x\ge1$. Then $\lim_{x\to1^-}f(x)=1$ and $\lim_{x\to1^+}f(x)=1$, so $\lim_{x\to1}f(x)=1$. If the right branch were $3-x$ instead, the right-hand limit would be $2$, differing from the left-hand limit, and no limit would exist at $1$.
</div>

### Limits at infinity and asymptotes

$\lim_{x\to+\infty}f(x)=L$ means: for every $\varepsilon>0$ there exists $N$ such that $x>N\Rightarrow\lvert f(x)-L\rvert<\varepsilon$. The line $y=L$ is then a **horizontal asymptote** (and similarly as $x\to -\infty$). If $f(x)\to\pm\infty$ as $x\to a^+$ or $x\to a^-$, the line $x=a$ is a **vertical asymptote**.

Technique for rational functions: divide numerator and denominator by the highest power of $x$ in the denominator and use $\tfrac{1}{x^k}\to0$.

**Important caution as $x \to -\infty$:** Because $\sqrt{x^2} = \lvert x\rvert$, we have $\sqrt{x^2} = x$ when $x > 0$, but $\sqrt{x^2} = -x$ when $x < 0$ ($x \to -\infty$)! This is the single most common sign error when finding horizontal asymptotes involving radicals.

<div class="textbook-example" markdown="1">
**Example 4.**

- $\lim_{x\to\infty}\dfrac{3x^2-x}{2x^2+5}=\lim_{x\to\infty}\dfrac{3-1/x}{2+5/x^2}=\dfrac{3}{2}$.
- $f(x)=\dfrac{2x+1}{x-1}$ has horizontal asymptote $y=2$ (since $\tfrac{2+1/x}{1-1/x}\to2$) and vertical asymptote $x=1$: as $x\to1^+$ the numerator $\to3$ and the denominator $\to0^+$, so $f\to+\infty$; as $x\to1^-$, $f\to-\infty$.
- $\lim_{x\to+\infty}\left(\sqrt{x^2+x}-x\right)$ has the indeterminate form $\infty-\infty$. Multiply by the conjugate:

$$\sqrt{x^2+x}-x=\frac{x}{\sqrt{x^2+x}+x}=\frac{1}{\sqrt{1+1/x}+1}\to\frac{1}{2} .$$

</div>

## 5. Discovering patterns through numerical tables

<div class="textbook-example" markdown="1">
**Experiment 1 (The race between powers as $x \to \infty$).** Compare the values of three rational functions as $x$ grows large:

| $x$ | $A(x) = \dfrac{3x^2 - x}{2x^2 + 5}$ | $B(x) = \dfrac{x^3 - x}{2x^2 + 5}$ | $C(x) = \dfrac{5x + 1}{2x^2 + 5}$ |
|---|---|---|---|
| $10$ | $1.4146$ | $4.8293$ | $0.2488$ |
| $100$ | $1.4986$ | $49.9825$ | $0.0250$ |
| $1000$ | $1.4999$ | $499.9983$ | $0.0025$ |

Answer these $3$ exploration questions for yourself:
1. How do the degrees of the numerator and denominator determine the limit of $\dfrac{P(x)}{Q(x)}$ as $x \to \infty$?
2. If we evaluate $A(x) = \dfrac{3x^2 - x}{2x^2 + 5}$ as $x \to -\infty$, does the limit change? What about $\dfrac{\sqrt{9x^4 + 1}}{2x^2 + 5}$ and $\dfrac{\sqrt{9x^2 + 1}}{2x + 5}$ as $x \to -\infty$?
3. Can we claim that a function's graph *never* crosses its horizontal asymptote?

<details markdown="1">
<summary>Analysis of the experiment</summary>

1. If $\deg P < \deg Q$ (like $C(x)$): the limit is $0$. If $\deg P = \deg Q$ (like $A(x)$): the limit is the ratio of the leading coefficients ($3/2$). If $\deg P > \deg Q$ (like $B(x)$): the function tends to $\pm\infty$.
2. For the rational function $A(x)$, both $x \to +\infty$ and $x \to -\infty$ give $3/2$. For $\dfrac{\sqrt{9x^4+1}}{2x^2+5}$, dividing by $x^2 > 0$ still gives $3/2$. However, for $\dfrac{\sqrt{9x^2+1}}{2x+5}$ as $x \to -\infty$: the numerator has $\sqrt{x^2} = -x > 0$, so dividing numerator and denominator by $x < 0$ yields $\dfrac{-\sqrt{9+1/x^2}}{2+5/x} \to -\dfrac{3}{2}$!
3. **No!** A horizontal asymptote only describes behavior as $x \to \pm\infty$; at finite values of $x$, a graph can certainly cross its horizontal asymptote (even infinitely many times, as $y = \dfrac{\sin x}{x}$ crosses the $x$-axis $y = 0$ at every $x = k\pi$).

</details>
</div>

## 6. Applications

### Group A – Physics: Terminal velocity
Returning to the skydiver problem in Section 1: since $e^{-kt/m}\to0$ as $t\to\infty$, applying the difference and constant-multiple laws gives

$$\lim_{t\to\infty}v(t)=\frac{mg}{k}(1 - 0)=\frac{70\cdot9.8}{14}=49\text{ m/s}$$

(about $176\text{ km/h}$). The line $v=49$ is a **horizontal asymptote** of the velocity graph: air drag gradually balances gravity, so the speed saturates rather than growing forever.

### Group B – Economics: Long-run average cost
A workshop has a fixed cost of $5000$ (thousand VND) and a variable cost of $20$ per item. The average cost per item when producing $q$ units is:

$$\bar C(q)=\frac{5000+20q}{q}=20+\frac{5000}{q}.$$

As production scales up ($q\to\infty$), $\dfrac{5000}{q} \to 0$ so $\bar C(q)\to20$: the more you produce, the smaller the share of fixed cost per item, yet the average cost never drops below the horizontal asymptote $20$ (the variable cost).

## 7. Exercises and extensions

The exercises are organized into **5 levels of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\lim_{x\to-1}\dfrac{x^2+3x+2}{x+1}$.
2. Compute $\lim_{x\to\infty}\dfrac{5x^3-2}{x^3+4x}$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $\dfrac{(x+1)(x+2)}{x+1}=x+2\to1$.
2. $5$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\lim_{x\to0}\dfrac{\sqrt{1+x}-\sqrt{1-x}}{x}$.
4. Find the asymptotes of $f(x)=\dfrac{x^2}{x^2-4}$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. Multiply by the conjugate: $\dfrac{2x}{x(\sqrt{1+x}+\sqrt{1-x})}\to\dfrac{2}{2}=1$.
4. Horizontal asymptote $y=1$; vertical asymptotes $x=2$ and $x=-2$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Compute $\lim_{x\to\infty}\dfrac{\sin x}{x}$ and explain why it does not contradict $\lim_{x\to0}\dfrac{\sin x}{x}=1$.
6. Prove the product rule in Theorem 1. Hint: first show that $f$ is bounded near $a$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $\left\lvert\tfrac{\sin x}{x}\right\rvert\le\tfrac{1}{x}\to0$ (for $x>0$), so the limit is $0$. The two limits are taken at different places ($x\to\infty$ versus $x\to0$).
6. With $\varepsilon=1$, near $a$ we have $\lvert f(x)\rvert<\lvert L\rvert+1$. Then $\lvert fg-LM\rvert\le\lvert f\rvert\,\lvert g-M\rvert+\lvert M\rvert\,\lvert f-L\rvert$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* A student computes $\lim_{x\to -\infty}\left(\sqrt{x^2 + x} + x\right)$ by immediately dividing by $x$ to get $\sqrt{1 + 1/x} + 1 \to 2$. Where is the mistake, and what is the correct limit?
8. *(Critiquing a rule)* Let $f(x) = \dfrac{1}{x}$ and $g(x) = -\dfrac{1}{x} + 5$. We have $\lim_{x\to 0}\big(f(x) + g(x)\big) = 5$, yet why can we not write $\lim_{x\to 0}(f+g) = \lim_{x\to 0}f + \lim_{x\to 0}g$?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. As $x \to -\infty$, $x < 0$ so $\sqrt{x^2 + x} = -x\sqrt{1 + 1/x}$ (not $+x\sqrt{1+1/x}$), and the original expression has the indeterminate form $(+\infty) + (-\infty)$! Multiply by the conjugate: $\dfrac{x}{\sqrt{x^2 + x} - x} = \dfrac{x}{-x\sqrt{1 + 1/x} - x} = \dfrac{1}{-\sqrt{1+1/x} - 1} \to -\dfrac{1}{2}$.
8. Because neither $\lim_{x\to 0} f(x)$ nor $\lim_{x\to 0} g(x)$ exists finitely, the hypotheses of Theorem 1 are not satisfied.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Exploring oblique asymptotes)* When the degree of the numerator exceeds the degree of the denominator by exactly $1$, as in $f(x) = \dfrac{x^2 + 3x + 5}{x + 1}$, the graph has no horizontal asymptote but approaches a slanted line $y = ax + b$ as $x \to \pm\infty$ (called an **oblique** or **slant asymptote**). Perform polynomial division to find $y = ax + b$ and prove that $\lim_{x\to\infty}\big(f(x) - (ax+b)\big) = 0$.
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Polynomial division gives $f(x) = x + 2 + \dfrac{3}{x + 1}$. Since $\lim_{x\to\pm\infty}\dfrac{3}{x+1} = 0$, the graph approaches the line $y = x + 2$, which is the oblique asymptote.
{: start="9"}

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
- **Algebraic rules:** The limit of a sum, product, or quotient is the sum, product, or quotient of the limits *provided* the component limits exist finitely and any denominator is nonzero.
- **Resolving indeterminacies:** For $\tfrac{0}{0}$, factor or multiply by a conjugate; for $\infty-\infty$ involving radicals, multiply by a conjugate.
- **Squeeze theorem:** A bounded function multiplied by a function tending to $0$ always tends to $0$.
- **One-sided & infinite limits:** A two-sided limit exists iff both one-sided limits are equal. Horizontal asymptotes come from $x \to \pm\infty$ (remember $\sqrt{x^2} = -x$ for $x < 0$); vertical asymptotes occur where the function tends to $\pm\infty$.
</div>
