---
layout: post
title: "The ε–δ definition of a limit"
chapter: '01'
order: 2
owner: Nguyen Le Linh
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "The precise definition of a limit, choosing δ in terms of ε for linear and quadratic functions, uniqueness of limits."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the ε–δ definition of $\lim_{x\to a}f(x)=L$ and explain it with horizontal and vertical bands;
- prove limits of linear, quadratic and simple rational functions by choosing δ in terms of ε;
- prove that a limit, if it exists, is unique;
- prove that a limit does not exist by negating the definition.

</div>

## Why this lesson

A PT100 temperature sensor has resistance $R(T)=100(1+0.00385\,T)$ ohms at temperature $T$ (°C). A measuring circuit needs $R$ to be within $0.1\,\Omega$ of $R(25)$. How tightly must the temperature be held around 25°C?

$$
\lvert R(T)-R(25)\rvert=0.385\,\lvert T-25\rvert<0.1\iff\lvert T-25\rvert<\frac{0.1}{0.385}\approx0.26 .
$$

The allowed output error is $\varepsilon=0.1$; the input tolerance found is $\delta\approx0.26$. The definition of a limit demands that this can be done for *every* $\varepsilon>0$, however small.

## The definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Limit).** Let $f$ be defined on an open interval containing $a$, except possibly at $a$. We say $f$ has limit $L$ as $x$ tends to $a$, written $\lim_{x\to a}f(x)=L$, if

$$\forall\varepsilon>0\ \ \exists\delta>0\ \ \forall x:\quad 0<\lvert x-a\rvert<\delta\ \Rightarrow\ \lvert f(x)-L\rvert<\varepsilon .$$

</div>

Picture: draw the horizontal band $(L-\varepsilon,L+\varepsilon)$ around $L$. You must find a vertical band $(a-\delta,a+\delta)$ around $a$ such that the part of the graph inside the vertical band (excluding $x=a$) lies entirely inside the horizontal band. An opponent picks $\varepsilon$; you answer with $\delta$. The condition $0<\lvert x-a\rvert$ removes the point $x=a$, matching "we don't care about $f(a)$".

## Choosing δ in terms of ε

<div class="textbook-example" markdown="1">
**Example 1.** Prove $\lim_{x\to3}(2x+1)=7$.

*Scratch.* $\lvert(2x+1)-7\rvert=2\lvert x-3\rvert$. To make this less than $\varepsilon$ we need $\lvert x-3\rvert<\varepsilon/2$.

*Proof.* Let $\varepsilon>0$ and choose $\delta=\varepsilon/2$. If $0<\lvert x-3\rvert<\delta$ then $\lvert(2x+1)-7\rvert=2\lvert x-3\rvert<2\delta=\varepsilon$.

With $\varepsilon=0.01$: $\delta=0.005$. A linear function $mx+b$ ($m\ne0$) always allows $\delta=\varepsilon/\lvert m\rvert$: the steeper the line, the narrower the vertical band.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Prove $\lim_{x\to3}x^2=9$.

*Scratch.* $\lvert x^2-9\rvert=\lvert x-3\rvert\,\lvert x+3\rvert$. The factor $\lvert x+3\rvert$ varies with $x$, so bound it first. If $\lvert x-3\rvert<1$ then $2<x<4$, so $\lvert x+3\rvert<7$. Then $\lvert x^2-9\rvert<7\lvert x-3\rvert$, and $\lvert x-3\rvert<\varepsilon/7$ suffices.

*Proof.* Let $\varepsilon>0$ and choose $\delta=\min\left(1,\tfrac\varepsilon7\right)$. If $0<\lvert x-3\rvert<\delta$ then $\lvert x-3\rvert<1$, so $\lvert x+3\rvert<7$, and

$$\lvert x^2-9\rvert=\lvert x-3\rvert\,\lvert x+3\rvert<\frac{\varepsilon}7\cdot7=\varepsilon .$$

With $\varepsilon=0.01$: $\delta\approx0.00143$. Check $x=3.0014$: $x^2=9.00840196$, off by $0.0084<0.01$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** Prove $\lim_{x\to1}\dfrac{x^2-1}{x-1}=2$.

For $x\ne1$, $\dfrac{x^2-1}{x-1}-2=(x+1)-2=x-1$. Let $\varepsilon>0$ and choose $\delta=\varepsilon$. If $0<\lvert x-1\rvert<\delta$ then the error is $\lvert x-1\rvert<\varepsilon$. The condition $x\ne1$ (from $0<\lvert x-1\rvert$) is what allows the cancellation. This is also the proof of Theorem 1 of lesson 01_01 in this case.
</div>

## Uniqueness

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Limits are unique).** If $\lim_{x\to a}f(x)=L$ and $\lim_{x\to a}f(x)=M$ then $L=M$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $L\ne M$. Let $\varepsilon=\tfrac{\lvert L-M\rvert}2>0$. There is $\delta_1$ with $0<\lvert x-a\rvert<\delta_1\Rightarrow\lvert f(x)-L\rvert<\varepsilon$, and $\delta_2$ with $0<\lvert x-a\rvert<\delta_2\Rightarrow\lvert f(x)-M\rvert<\varepsilon$. Take $x$ with $0<\lvert x-a\rvert<\min(\delta_1,\delta_2)$. By the triangle inequality,

$$\lvert L-M\rvert\le\lvert L-f(x)\rvert+\lvert f(x)-M\rvert<2\varepsilon=\lvert L-M\rvert,$$

a contradiction.
</div>

## Proving that a limit does not exist

Negating Definition 1 (lesson 00_04): $\lim_{x\to a}f(x)\ne L$ when

$$\exists\varepsilon>0\ \ \forall\delta>0\ \ \exists x:\ 0<\lvert x-a\rvert<\delta\ \text{and}\ \lvert f(x)-L\rvert\ge\varepsilon .$$

<div class="textbook-example" markdown="1">
**Example 4.** The sign function $\operatorname{sgn}x$ ($1$ for $x>0$, $-1$ for $x<0$, $0$ at $x=0$) has no limit at 0.

Suppose the limit were $L$. Take $\varepsilon=1$. For any $\delta>0$ the points $x=\pm\tfrac\delta2$ satisfy $0<\lvert x\rvert<\delta$ and have values $1$ and $-1$. If both were within 1 of $L$, then $2=\lvert1-(-1)\rvert\le\lvert1-L\rvert+\lvert L+1\rvert<2$, impossible. So at least one point has $\lvert f(x)-L\rvert\ge1$.
</div>

## Interactive

<!-- TODO Minh hoạ (reuse per PLAN.md, no polyfill.io, checked 2026-12-03): interactive_math/calculus/continuity_uniform_continuity_demo.html (ε–δ, test point x0). Copy into interactives/chapter01/ and embed with include interactive-frame.html. -->
<!-- TODO Minh hoạ (reuse per PLAN.md, no polyfill.io, checked 2026-12-03): interactive_math/real-analysis/continuity_differentiability.html (ε–δ, optimal δ). -->

An ε–δ interactive will be embedded here: shrink $\varepsilon$ and watch the largest admissible $\delta$.

## Short video

<!-- REEL (PLAN.md, chapter 1, priority): epsilon-delta-game. One player offers an ε band around L, the other answers with δ; the ε band shrinks and δ follows. Render on the Mac, then embed with include reel.html src="epsilon-delta-game.mp4". -->

The "ε–δ game" video will be added.

## Applications

**Measurement engineering.** The PT100 problem at the start is one step of proving $\lim_{T\to25}R(T)=R(25)$ with $\varepsilon=0.1$. Since $R$ is linear with slope $0.385$, we can always choose $\delta=\varepsilon/0.385$.

**Machine learning: sensitivity of a model.** A model $f$ with $\lvert f(x)-f(y)\rvert\le K\lvert x-y\rvert$ (Lipschitz constant $K$) allows $\delta=\varepsilon/K$ for every $\varepsilon$. Research on the robustness of neural networks to input noise uses exactly this idea: if $K$ is small, small noise in an input image cannot change the output much.

## Exercises

**Basic.**

1. Prove $\lim_{x\to2}(5x-2)=8$. What is $\delta$ for $\varepsilon=0.1$?
2. Prove $\lim_{x\to a}c=c$ for a constant $c$.

<details markdown="1">
<summary>Answers</summary>

1. $\lvert(5x-2)-8\rvert=5\lvert x-2\rvert$; choose $\delta=\varepsilon/5$. For $\varepsilon=0.1$: $\delta=0.02$.
2. $\lvert c-c\rvert=0<\varepsilon$ for every $x$; any $\delta$ works, e.g. $\delta=1$.

</details>

**Intermediate.**

3. Prove $\lim_{x\to2}\dfrac1x=\dfrac12$.
4. Prove $\lim_{x\to-1}(x^2+x)=0$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\left\lvert\tfrac1x-\tfrac12\right\rvert=\dfrac{\lvert x-2\rvert}{2\lvert x\rvert}$. If $\lvert x-2\rvert<1$ then $x>1$, so this is $<\tfrac12\lvert x-2\rvert$. Choose $\delta=\min(1,2\varepsilon)$.
4. $\lvert x^2+x\rvert=\lvert x+1\rvert\,\lvert x\rvert$. If $\lvert x+1\rvert<1$ then $\lvert x\rvert<2$. Choose $\delta=\min(1,\varepsilon/2)$.
{: start="3"}

</details>

**Advanced.**

5. Prove $\lim_{x\to4}\sqrt x=2$.
6. Prove: if $\lim_{x\to a}f(x)=L>0$ then there is $\delta>0$ with $f(x)>\tfrac L2$ for all $0<\lvert x-a\rvert<\delta$ (sign preservation).
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\lvert\sqrt x-2\rvert=\dfrac{\lvert x-4\rvert}{\sqrt x+2}\le\dfrac{\lvert x-4\rvert}2$. Choose $\delta=\min(4,2\varepsilon)$ so that $x>0$.
6. Use the definition with $\varepsilon=\tfrac L2$: $f(x)>L-\tfrac L2$.
{: start="5"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\lim_{x\to a}f(x)=L$: for every $\varepsilon>0$ there is $\delta>0$ with $0<\lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$.
- Finding δ: write $\lvert f(x)-L\rvert=\lvert x-a\rvert\cdot(\text{factor})$, bound the factor by first assuming $\lvert x-a\rvert<1$, then take $\delta=\min(1,\dots)$.
- Limits are unique. To prove a limit fails to exist, use the negation: one $\varepsilon$ for which every $\delta$ fails.
</div>
