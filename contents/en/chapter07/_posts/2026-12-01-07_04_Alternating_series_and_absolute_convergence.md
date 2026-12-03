---
layout: post
title: "Alternating series, absolute and conditional convergence"
chapter: '07'
order: 4
owner: Nguyen Le Linh
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "The Leibniz test with proof and error bound; absolute convergence implies convergence; conditionally convergent series."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state and prove the Leibniz test for alternating series;
- estimate the error when truncating an alternating series;
- distinguish absolute and conditional convergence;
- prove that absolute convergence implies convergence.

</div>

## Why this lesson

The harmonic series $1+\tfrac12+\tfrac13+\cdots$ diverges. But with alternating signs, $1-\tfrac12+\tfrac13-\tfrac14+\cdots$, the terms cancel and the partial sums oscillate around a fixed value, $\ln2\approx0.6931$. Many important expansions (such as $e^{-1}$, $\sin x$, $\arctan x$) are alternating, and for them there is a very simple error estimate.

## The Leibniz test

<div class="textbook-definition" markdown="1">
**Definition.** An **alternating** series has the form $\sum_{n\ge1}(-1)^{n+1}b_n=b_1-b_2+b_3-\cdots$ with $b_n>0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Leibniz).** If $b_n$ decreases and $b_n\to0$, the series $\sum(-1)^{n+1}b_n$ converges to a sum $S$, and for every $N$:

$$|S-S_N|\le b_{N+1},$$

and $S-S_N$ has the sign of the first omitted term.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Consider the even partial sums: $S_{2m+2}=S_{2m}+(b_{2m+1}-b_{2m+2})\ge S_{2m}$, so $(S_{2m})$ increases. Also $S_{2m}=b_1-(b_2-b_3)-\cdots-(b_{2m-2}-b_{2m-1})-b_{2m}\le b_1$. By the monotone convergence theorem, $S_{2m}\to S$. Since $S_{2m+1}=S_{2m}+b_{2m+1}$ and $b_{2m+1}\to0$, also $S_{2m+1}\to S$. Hence $S_N\to S$.

Likewise the odd partial sums decrease, so $S_{2m}\le S\le S_{2m+1}$ for all $m$: $S$ always lies between two consecutive partial sums. Therefore $\vert S-S_N\vert \le\vert S_{N+1}-S_N\vert =b_{N+1}$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 ($1/e$).** Chapter 8 shows that $\dfrac1e=\sum_{n\ge0}\dfrac{(-1)^n}{n!}=1-1+\tfrac12-\tfrac16+\tfrac1{24}-\tfrac1{120}+\cdots$. The sum up to $n=5$:

$$S=1-1+0.5-0.16667+0.04167-0.00833=0.36667 .$$

The error is at most the next term, $\tfrac1{720}\approx0.00139$. In fact $\tfrac1e=0.367879$, an error of $0.00121$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (How many terms).** To compute $\sum_{n\ge1}\dfrac{(-1)^{n+1}}{n^4}$ with error below $10^{-4}$ we need $\tfrac1{(N+1)^4}<10^{-4}$, i.e. $N+1>10$, so $N=10$ terms. For $1-\tfrac12+\tfrac13-\cdots$ the same accuracy needs $N\ge10^4$ terms: conditionally convergent series often converge very slowly.
</div>

## Absolute and conditional convergence

<div class="textbook-definition" markdown="1">
**Definition.** A series $\sum a_n$ **converges absolutely** if $\sum\vert a_n\vert $ converges. A series that converges but not absolutely is **conditionally convergent**.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** Absolute convergence implies convergence.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** We have $0\le a_n+\vert a_n\vert \le2\vert a_n\vert $. By comparison, $\sum(a_n+\vert a_n\vert )$ converges. So $\sum a_n=\sum(a_n+\vert a_n\vert )-\sum\vert a_n\vert $ is a difference of two convergent series.
</div>

<div class="textbook-example" markdown="1">
**Example 3.**

- $\sum\dfrac{(-1)^n}{n^2}$ converges absolutely.
- $\sum\dfrac{(-1)^{n+1}}n$ converges conditionally: it converges by Leibniz (sum $\ln2$), but its absolute series is the harmonic series.
- $\sum\dfrac{\sin n}{n^2}$ (signs not regularly alternating): $\left\lvert\dfrac{\sin n}{n^2}\right\rvert\le\dfrac1{n^2}$, so it converges absolutely.
- In general, $\sum\dfrac{(-1)^n}{n^p}$ converges absolutely for $p>1$, conditionally for $0<p\le1$, and diverges for $p\le0$.
</div>

The ratio and root tests (lesson 07_03) apply to $\vert a_n\vert $: if $\rho<1$ the series converges absolutely; if $\rho>1$ the terms do not tend to 0 and the series diverges.

The difference between the two kinds of convergence runs deep: lesson 07_05 shows that only absolutely convergent series can be rearranged without changing the sum.

## Applications

**Physics: the energy of a crystal (the Madelung constant).** In a line of alternating positive and negative ions spaced $d$ apart, the potential energy of one ion is proportional to $2\left(1-\tfrac12+\tfrac13-\cdots\right)=2\ln2\approx1.386$. This series converges conditionally; in three-dimensional crystals (such as NaCl) the analogous sums depend on the order of summation, and physicists use special summation methods (Ewald).

**Numerics: a free error estimate.** When a function has an alternating expansion with decreasing terms, such as $\sin x=x-\tfrac{x^3}6+\cdots$ for $\vert x\vert \le1$, theorem 1 gives the error at once: $\vert \sin x-x\vert \le\tfrac{\vert x\vert ^3}6$. For $x=0.1$ the error is below $1.7\times10^{-4}$.

## Exercises

**Basic.**

1. Absolutely convergent, conditionally convergent or divergent: $\sum\dfrac{(-1)^n}{\sqrt n}$, $\sum\dfrac{(-1)^n n}{n+1}$, $\sum\dfrac{(-1)^n}{2^n}$.
2. Compute $\sum_{n\ge1}\dfrac{(-1)^{n+1}}{n^3}$ with error below $0.01$.

<details markdown="1">
<summary>Answers</summary>

1. Conditionally convergent; divergent (terms do not tend to 0); absolutely convergent.
2. We need $\tfrac1{(N+1)^3}<0.01$, so $N=4$: $1-\tfrac18+\tfrac1{27}-\tfrac1{64}\approx0.896$ (true value $0.9015$).

</details>

**Intermediate.**

3. Show that $\sum_{n\ge2}\dfrac{(-1)^n}{\ln n}$ converges conditionally.
4. For which $x$ does $\sum\dfrac{x^n}n$ converge absolutely, conditionally?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\tfrac1{\ln n}$ decreases to 0: convergent by Leibniz. $\tfrac1{\ln n}>\tfrac1n$, so the absolute series diverges.
4. The ratio tends to $\vert x\vert $: absolutely convergent for $\vert x\vert <1$, divergent for $\vert x\vert >1$. At $x=1$ divergent (harmonic); at $x=-1$ conditionally convergent.
{: start="3"}

</details>

**Advanced.**

5. Explain why "$b_n$ decreasing" is needed in the Leibniz test: consider $\tfrac1{\sqrt2-1}-\tfrac1{\sqrt2+1}+\tfrac1{\sqrt3-1}-\tfrac1{\sqrt3+1}+\cdots$.
6. Show that if $\sum a_n$ converges absolutely then $\sum a_n^2$ converges. Is the converse true?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Each pair equals $\dfrac1{\sqrt n-1}-\dfrac1{\sqrt n+1}=\dfrac2{n-1}$; the sum of the pairs diverges like the harmonic series, even though $b_n\to0$.
6. $\vert a_n\vert \to0$, so $\vert a_n\vert <1$ for large $n$ and $a_n^2\le\vert a_n\vert $. The converse fails: $a_n=\tfrac1n$.
{: start="5"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Leibniz: if $b_n$ decreases to 0, $\sum(-1)^{n+1}b_n$ converges and $\vert S-S_N\vert \le b_{N+1}$.
- Absolute convergence ($\sum\vert a_n\vert <\infty$) implies convergence.
- Conditional convergence: convergent but $\sum\vert a_n\vert =\infty$, e.g. $\sum\tfrac{(-1)^{n+1}}n=\ln2$; often slow.
- The ratio and root tests applied to $\vert a_n\vert $ give absolute convergence.
</div>
