---
layout: post
title: "The mean value theorems"
chapter: '02'
order: 5
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "The theorems of Fermat, Rolle, Lagrange and Cauchy with proofs; consequences for constant and monotone functions; proving inequalities with the mean value theorem."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state and prove the theorems of Fermat, Rolle, Lagrange and Cauchy;
- find the point $c$ of the mean value theorem for a given function;
- deduce: $f\'=0$ on an interval means $f$ is constant, $f\'>0$ means $f$ is increasing;
- prove inequalities such as $\lvert\sin a-\sin b\rvert\le\lvert a-b\rvert$ and $\ln(1+x)<x$ with the mean value theorem.

</div>

## Why this lesson

A 15 km stretch of expressway has average-speed cameras at both ends. A car covers it in 9 minutes, an average of 100 km/h, where the limit is 90 km/h. The driver argues he was doing only 80 km/h when passing each camera. The mean value theorem says: if position changes continuously and has a velocity at every moment, then at some moment the instantaneous velocity was exactly 100 km/h. The car broke the limit at least once.

## Fermat's and Rolle's theorems

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Fermat).** If $f$ has a local maximum or minimum at an interior point $c$ and $f$ is differentiable at $c$, then $f\'(c)=0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $f$ has a local maximum at $c$: $f(c+h)\le f(c)$ for small $\lvert h\rvert$. For $h>0$, $\dfrac{f(c+h)-f(c)}h\le0$, so $f\'(c)=f\'_+(c)\le0$. For $h<0$ the quotient is $\ge0$, so $f\'(c)=f\'_-(c)\ge0$. Hence $f\'(c)=0$. Minima are similar.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Rolle).** If $f$ is continuous on $[a,b]$, differentiable on $(a,b)$, and $f(a)=f(b)$, then there is $c\in(a,b)$ with $f\'(c)=0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the Weierstrass theorem (lesson 01_06), $f$ attains a maximum $M$ and minimum $m$ on $[a,b]$. If $M=m$, $f$ is constant and $f\'=0$ everywhere. If $M>m$, at least one of them differs from $f(a)=f(b)$ and is attained at an interior point $c\in(a,b)$. By Theorem 1, $f\'(c)=0$.
</div>

## Lagrange's mean value theorem

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Mean value theorem).** If $f$ is continuous on $[a,b]$ and differentiable on $(a,b)$, there is $c\in(a,b)$ with

$$f'(c)=\frac{f(b)-f(a)}{b-a} .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Subtract the chord: let $g(x)=f(x)-f(a)-\dfrac{f(b)-f(a)}{b-a}(x-a)$. Then $g$ is continuous on $[a,b]$, differentiable on $(a,b)$, and $g(a)=g(b)=0$. Rolle gives $c$ with $g\'(c)=0$, i.e. $f\'(c)=\dfrac{f(b)-f(a)}{b-a}$.
</div>

Geometrically: some tangent is parallel to the chord joining the endpoints. Common form: $f(b)-f(a)=f\'(c)(b-a)$.

<div class="textbook-example" markdown="1">
**Example 1.** For $f(x)=x^3$ on $[0,2]$: chord slope $\tfrac{8-0}{2}=4$. Solve $3c^2=4$: $c=\tfrac2{\sqrt3}\approx1.1547\in(0,2)$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1.** Let $f$ be differentiable on an interval $I$.

1. If $f\'(x)=0$ for all $x\in I$, then $f$ is constant on $I$.
2. If $f\'(x)>0$ for all $x\in I$, then $f$ is strictly increasing on $I$ (similarly $f\'<0$ gives strictly decreasing).
3. If $\lvert f\'(x)\rvert\le K$ on $I$, then $\lvert f(x)-f(y)\rvert\le K\lvert x-y\rvert$ for all $x,y\in I$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $x<y$ in $I$, Theorem 3 gives $f(y)-f(x)=f\'(c)(y-x)$ with $c\in(x,y)$. If $f\'=0$ then $f(y)=f(x)$. If $f\'>0$ then $f(y)>f(x)$. If $\lvert f\'\rvert\le K$ then $\lvert f(y)-f(x)\rvert\le K(y-x)$.
</div>

Corollary 1.1 is why two antiderivatives of the same function differ by a constant (chapter 4).

<div class="textbook-example" markdown="1">
**Example 2 (Inequalities).**

- $\lvert\sin a-\sin b\rvert\le\lvert a-b\rvert$: since $\lvert(\sin)\'\rvert=\lvert\cos\rvert\le1$, by Corollary 1.3.
- For $x>0$: $\dfrac x{1+x}<\ln(1+x)<x$. Apply the mean value theorem to $\ln$ on $[1,1+x]$: $\ln(1+x)-\ln1=\dfrac1c\cdot x$ with $1<c<1+x$. Since $\dfrac1{1+x}<\dfrac1c<1$, the inequality follows. For $x=0.5$: $0.333<0.405<0.5$.
- $e^x\ge1+x$ for all $x$: for $x>0$, $e^x-1=e^cx>x$; for $x<0$, $e^x-1=e^cx$ with $c\in(x,0)$, $e^c<1$ and $x<0$, so $e^cx>x$.
</div>

## Cauchy's mean value theorem

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Cauchy).** If $f,g$ are continuous on $[a,b]$, differentiable on $(a,b)$, and $g\'(x)\ne0$ on $(a,b)$, then there is $c\in(a,b)$ with

$$\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(c)}{g'(c)} .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** $g(b)\ne g(a)$, otherwise Rolle would give a zero of $g\'$. Let $h(x)=\big(f(b)-f(a)\big)g(x)-\big(g(b)-g(a)\big)f(x)$. Directly, $h(a)=f(b)g(a)-g(b)f(a)=h(b)$. Rolle gives $c$ with $h\'(c)=0$, i.e. $\big(f(b)-f(a)\big)g\'(c)=\big(g(b)-g(a)\big)f\'(c)$. Divide by $g\'(c)\big(g(b)-g(a)\big)$.
</div>

Lagrange is the special case $g(x)=x$. Cauchy is the key to proving L'Hôpital's rule in the next lesson.

## Short video

{% include reel.html src="mean-value-theorem.mp4" caption="The mean value theorem: a car covers 120 km in 2 hours, so at some moment the speedometer reads exactly 60 km/h, where the tangent is parallel to the secant; for x² the point c sits exactly in the middle, |x| has a corner so the theorem fails, the estimate |sin b − sin a| ≤ |b − a|, and estimating √101 by hand (silent video, about 3 minutes 5 seconds)." %}

## Applications

**Traffic: average-speed cameras.** As at the start: position $s(t)$ is differentiable, $s(9\text{ min})-s(0)=15$ km, so some $c$ has $s\'(c)=\tfrac{15}{0.15}=100$ km/h.

**Machine learning: Lipschitz constants from derivatives.** Corollary 1.3 gives the Lipschitz constant used in lesson 01_02: $K=\sup\lvert f\'\rvert$. For example $\lvert\sigma\'\rvert\le\tfrac14$, so $\lvert\sigma(x)-\sigma(y)\rvert\le\tfrac14\lvert x-y\rvert$. A multilayer network has Lipschitz constant at most the product of the layers' constants; "spectral normalization" keeps this product small to stabilise training.

## Exercises

**Basic.**

1. Find $c$ in the mean value theorem for $f(x)=x^2-3x$ on $[1,4]$.
2. Check the hypotheses of Rolle's theorem for $f(x)=\lvert x\rvert$ on $[-1,1]$. Does the conclusion hold?

<details markdown="1">
<summary>Answers</summary>

1. Chord: $\tfrac{4-(-2)}{3}=2$. $2c-3=2$, $c=2.5$.
2. $f$ is not differentiable at 0; there is no $c$ with $f\'(c)=0$. Differentiability is needed.

</details>

**Intermediate.**

3. Prove $\lvert\arctan a-\arctan b\rvert\le\lvert a-b\rvert$.
4. Prove that $x^5+x-1=0$ has exactly one real root.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\lvert(\arctan x)\'\rvert=\tfrac1{1+x^2}\le1$.
4. A root exists by the intermediate value theorem ($f(0)=-1$, $f(1)=1$). Two roots would give, by Rolle, $f\'(c)=5c^4+1=0$, impossible.
{: start="3"}

</details>

**Advanced.**

5. Prove $\sqrt{1+x}<1+\dfrac x2$ for $x>0$.
6. Let $f$ be differentiable on $\mathbb{R}$ with $f\'(x)=f(x)$ for all $x$. Prove $f(x)=Ce^x$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Mean value theorem for $\sqrt t$ on $[1,1+x]$: $\sqrt{1+x}-1=\dfrac{x}{2\sqrt c}<\dfrac x2$.
6. Let $g(x)=f(x)e^{-x}$: $g\'=f\'e^{-x}-fe^{-x}=0$, so $g$ is constant.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Check the hypotheses of Rolle's theorem for $f(x) = \sqrt[3]{x^2} - 1$ on $[-1, 1]$ and explain the outcome.
8. Use the Lagrange mean value theorem to prove $\dfrac{x}{1 + x} < \ln(1 + x) < x$ for all $x > 0$.
9. Prove that $\lvert \sin a - \sin b\rvert \le \lvert a - b\rvert$ for all $a, b \in \mathbb{R}$.
10. Find $c$ in Cauchy's mean value theorem for $f(x) = x^3$, $g(x) = x^2 + 1$ on $[1, 2]$.
11. Prove that $e^x = 1 + 2x$ has exactly two real roots.
12. Let $f$ be differentiable on $\mathbb{R}$ with $\lvert f\'(x)\rvert \le M$ for all $x \in \mathbb{R}$. Prove that $f$ is Lipschitz continuous: $\lvert f(x) - f(y)\rvert \le M\lvert x - y\rvert$ for all $x, y \in \mathbb{R}$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $f$ is continuous on $[-1, 1]$ and $f(-1) = f(1) = 0$, but $f\'(x) = \tfrac{2}{3x^{1/3}}$ does not exist at $x = 0$. Thus Rolle's theorem does not apply (indeed $f\'(x) \ne 0$ for all $x \ne 0$).
8. Apply Lagrange's theorem to $\ln t$ on $[1, 1+x]$: $\ln(1+x) = \tfrac{x}{c}$ for some $1 < c < 1+x$, hence $\tfrac{x}{1+x} < \tfrac{x}{c} < x$.
9. Obvious if $a = b$; if $a \ne b$, Lagrange's theorem gives $\sin a - \sin b = (\cos c)(a - b)$, and $\lvert\cos c\rvert \le 1$.
10. $\dfrac{f(2)-f(1)}{g(2)-g(1)} = \dfrac{7}{3}$ and $\dfrac{f\'(c)}{g\'(c)} = \dfrac{3c^2}{2c} = \dfrac{3c}{2}$, so $c = \dfrac{14}{9} \in (1, 2)$.
11. Set $h(x) = e^x - 1 - 2x$. Note $h(0) = 0$, $h(1) = e - 3 < 0$, and $h(2) = e^2 - 5 > 0$, so there is a second root in $(1, 2)$. Three or more roots would imply at least two roots of $h\'(x) = e^x - 2 = 0$ by Rolle's theorem, which is impossible.
12. For $x \ne y$, Lagrange's theorem gives $c$ between $x$ and $y$ such that $\lvert f(x) - f(y)\rvert = \lvert f\'(c)\rvert\,\lvert x - y\rvert \le M\lvert x - y\rvert$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Fermat: an interior extremum where $f$ is differentiable has $f\'=0$.
- Rolle: $f(a)=f(b)$ gives $c$ with $f\'(c)=0$. Lagrange: $f(b)-f(a)=f\'(c)(b-a)$. Cauchy: $\dfrac{f(b)-f(a)}{g(b)-g(a)}=\dfrac{f\'(c)}{g\'(c)}$.
- Consequences: $f\'=0$ means constant; $f\'>0$ means strictly increasing; $\lvert f\'\rvert\le K$ means $\lvert f(x)-f(y)\rvert\le K\lvert x-y\rvert$.
- To prove an inequality: apply the mean value theorem, then bound $f\'(c)$.
</div>
