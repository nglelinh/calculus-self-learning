---
layout: post
title: "Convergence tests for positive series"
chapter: '07'
order: 3
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "The comparison, limit comparison, integral, ratio and root tests for series with positive terms; p-series and how to choose a test."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- use the integral test to show that the $p$-series converges exactly when $p>1$, and estimate the remainder;
- use the comparison and limit comparison tests against $p$-series or geometric series;
- use the ratio and root tests for terms with factorials or $n$-th powers;
- choose a suitable test for each kind of term.

</div>

## Why this lesson

Very few series can be summed exactly like the geometric series. Usually we just need to know whether a series converges and then approximate its sum by computer. For a positive series $a_n\ge0$ the partial sums increase, so by the monotone convergence theorem (lesson 07_01): **a positive series converges if and only if its partial sums are bounded above**. Every test in this lesson rests on this remark.

## The integral test

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Integral test).** Let $f$ be continuous, positive and decreasing on $[1,\infty)$, and $a_n=f(n)$. Then $\sum a_n$ and $\int_1^\infty f(x)\,dx$ both converge or both diverge. When they converge, the remainder $R_N=\sum_{n>N}a_n$ satisfies

$$\int_{N+1}^\infty f(x)\,dx\le R_N\le\int_N^\infty f(x)\,dx .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Since $f$ decreases, $f(n+1)\le f(x)\le f(n)$ on $[n,n+1]$. Integrating: $a_{n+1}\le\int_n^{n+1}f\le a_n$. Summing from $n=1$ to $N-1$: $S_N-a_1\le\int_1^Nf\le S_{N-1}$. If the integral converges, $S_N\le a_1+\int_1^\infty f$ is bounded; if it diverges, $S_{N-1}\ge\int_1^Nf\to\infty$. The remainder estimate is the same argument on $[N,\infty)$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary ($p$-series).** $\displaystyle\sum_{n=1}^\infty\frac1{n^p}$ converges if and only if $p>1$ (compare $\int_1^\infty x^{-p}\,dx$, lesson 05_05).
</div>

The integral test also explains why $\sum_{n\le N}\tfrac1n\approx\ln N$. A famous result (Euler): $\sum\tfrac1{n^2}=\tfrac{\pi^2}6\approx1.645$; chapter 8 shows why.

## Comparison

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Comparison).** If $0\le a_n\le b_n$ for all large $n$: if $\sum b_n$ converges so does $\sum a_n$; if $\sum a_n$ diverges so does $\sum b_n$.

**Theorem 3 (Limit comparison).** If $a_n,b_n>0$ and $\dfrac{a_n}{b_n}\to L\in(0,\infty)$, the two series both converge or both diverge.
</div>

The proofs are as for improper integrals (lesson 05_05): the partial sums of $\sum a_n$ are bounded by those of $\sum b_n$. Tip: keep the "dominant" terms of numerator and denominator to guess the comparison series.

<div class="textbook-example" markdown="1">
**Example 1.**

- $\sum\dfrac1{n^2+1}$ converges: $\dfrac1{n^2+1}<\dfrac1{n^2}$.
- $\sum\dfrac1{\sqrt n}$ diverges: a $p$-series with $p=\tfrac12$.
- $\sum\dfrac{2n+3}{n^3-n+5}$ converges: limit comparison with $\dfrac{2n}{n^3}=\dfrac2{n^2}$, the ratio tends to 1.
- $\sum\dfrac{\ln n}{n^2}$ converges: for large $n$, $\ln n\le\sqrt n$, so the term is $\le\dfrac1{n^{3/2}}$.
</div>

## The ratio and root tests

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Ratio test, d'Alembert).** Let $a_n>0$ with $\dfrac{a_{n+1}}{a_n}\to\rho$. If $\rho<1$ the series converges; if $\rho>1$ it diverges; if $\rho=1$ the test is inconclusive.

**Theorem 5 (Root test, Cauchy).** Let $a_n\ge0$ with $\sqrt[n]{a_n}\to\rho$. Same conclusions.
</div>

<div class="textbook-proof" markdown="1">
**Proof (theorem 4, case $\rho<1$).** Pick $q$ with $\rho<q<1$. There is $N$ with $\dfrac{a_{n+1}}{a_n}<q$ for $n\ge N$, so $a_{N+k}<a_Nq^k$. The geometric series $\sum a_Nq^k$ converges; use comparison. If $\rho>1$, $a_n$ increases from some index on and does not tend to 0.
</div>

For the $p$-series, $\tfrac{a_{n+1}}{a_n}=\left(\tfrac n{n+1}\right)^p\to1$ for every $p$: the ratio test cannot tell $p>1$ from $p\le1$.

<div class="textbook-example" markdown="1">
**Example 2.**

- $\sum\dfrac{2^n}{n!}$: $\dfrac{a_{n+1}}{a_n}=\dfrac2{n+1}\to0$, convergent (the sum is $e^2-1$, chapter 8).
- $\sum\dfrac{n!}{n^n}$: $\dfrac{a_{n+1}}{a_n}=\left(\dfrac n{n+1}\right)^n\to\dfrac1e<1$, convergent.
- $\sum\left(\dfrac n{2n+1}\right)^n$: $\sqrt[n]{a_n}=\dfrac n{2n+1}\to\dfrac12$, convergent.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Choosing a test.**

1. Terms do not tend to 0? Divergent at once.
2. A ratio of powers of $n$ (with roots or $\ln$)? Comparison or limit comparison with a $p$-series.
3. Contains $n!$, $a^n$, $n^n$? Ratio test.
4. The whole term is an $n$-th power? Root test.
5. The term is $f(n)$ with $f$ easy to integrate (like $\tfrac1{n\ln n}$)? Integral test.
</div>

{% include interactive-frame.html path="interactives/chapter07/series-tests-en.html" title="Convergence tests" description="Partial sums, ratio, n-th root and comparison with 1/nᵖ." height="700px" %}

## Applications

**Machine learning: the Robbins–Monro conditions.** Stochastic gradient descent converges (under suitable assumptions) when the learning rates satisfy $\sum\eta_n=\infty$ and $\sum\eta_n^2<\infty$. The schedule $\eta_n=\tfrac1n$ satisfies both (the harmonic series diverges, $\sum\tfrac1{n^2}$ converges). The schedule $\eta_n=\tfrac1{\sqrt n}$ fails the second condition, and so does a constant learning rate.

**Computation: error estimates.** How many terms make $\sum\tfrac1{n^3}$ accurate to $10^{-3}$? By theorem 1, $R_N\le\int_N^\infty\tfrac{dx}{x^3}=\tfrac1{2N^2}<10^{-3}$ when $N\ge23$.

**Computer science: expected number of steps.** A randomised algorithm stops at step $k$ with probability $2^{-k}$. The mean number of steps $\sum\tfrac k{2^k}$ converges by the ratio test ($\rho=\tfrac12$) and equals 2 (exercise 6 of lesson 07_02).

## Exercises

**Basic.**

1. Decide convergence: $\sum\dfrac1{n^3+n}$, $\sum\dfrac1{2n-1}$.
2. Decide convergence: $\sum\dfrac{n^2}{3^n}$, $\sum\dfrac{(2n)!}{(n!)^2}$.

<details markdown="1">
<summary>Answers</summary>

1. Convergent (compare $\tfrac1{n^3}$); divergent (limit comparison with $\tfrac1n$).
2. Ratio $\to\tfrac13$: convergent. Ratio $\dfrac{(2n+2)(2n+1)}{(n+1)^2}\to4$: divergent.

</details>

**Intermediate.**

3. Decide convergence: $\sum_{n\ge2}\dfrac1{n\ln n}$ and $\sum_{n\ge2}\dfrac1{n(\ln n)^2}$.
4. For fixed $k$, show that $\sum\dfrac{n^k}{e^n}$ converges.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Integral test: $\int\tfrac{dx}{x\ln x}=\ln\ln x\to\infty$, divergent; $\int\tfrac{dx}{x(\ln x)^2}=-\tfrac1{\ln x}$ converges, so the series converges.
4. Ratio $\left(\tfrac{n+1}n\right)^k\tfrac1e\to\tfrac1e<1$.
{: start="3"}

</details>

**Advanced.**

5. Use the integral test to show $1.6\le\sum_{n=1}^\infty\tfrac1{n^2}\le1.7$ from the first 3 terms only.
6. Show that $\ln(N+1)\le\sum_{n=1}^N\tfrac1n\le1+\ln N$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $S_3=1+\tfrac14+\tfrac19\approx1.3611$. The remainder satisfies $\int_4^\infty\tfrac{dx}{x^2}=\tfrac14\le R_3\le\int_3^\infty\tfrac{dx}{x^2}=\tfrac13$. The sum lies in $[1.611,\ 1.695]$.
6. From the proof of theorem 1 with $f=\tfrac1x$: $\int_1^{N+1}\tfrac{dx}x\le S_N\le1+\int_1^N\tfrac{dx}x$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Test convergence using limit comparison: $\displaystyle\sum_{n=1}^\infty \sin\frac{1}{n^2}$ and $\displaystyle\sum_{n=1}^\infty \frac{\sqrt{n+1}-\sqrt{n}}{n}$.
8. Test convergence using the Root Test: $\displaystyle\sum_{n=1}^\infty \left(\frac{n}{2n+1}\right)^n$ and $\displaystyle\sum_{n=1}^\infty \left(1+\frac{1}{n}\right)^{-n^2}$.
9. Test convergence of $\displaystyle\sum_{n=1}^\infty \frac{n!}{n^n}$ using the Ratio Test.
10. For which $p\in\mathbb{R}$ does $\displaystyle\sum_{n=3}^\infty \frac{1}{n\ln n(\ln\ln n)^p}$ converge?
11. Test convergence of $\displaystyle\sum_{n=1}^\infty \frac{1\cdot 3\cdot 5\cdots(2n-1)}{2\cdot 4\cdot 6\cdots(2n)}\cdot\frac{1}{2n+1}$.
12. Suppose $\sum a_n$ ($a_n>0$) converges. Prove that $\displaystyle\sum \frac{a_n}{1+a_n}$ and $\displaystyle\sum \frac{\sqrt{a_n}}{n}$ also converge.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. (a) $\sin(1/n^2)\sim 1/n^2$, convergent. (b) $\dfrac{\sqrt{n+1}-\sqrt{n}}{n}=\dfrac{1}{n(\sqrt{n+1}+\sqrt{n})}\sim \dfrac{1}{2n^{3/2}}$, convergent.
8. (a) $\sqrt[n]{a_n}=\dfrac{n}{2n+1}\to \dfrac{1}{2}<1$, convergent. (b) $\sqrt[n]{a_n}=\left(1+\dfrac{1}{n}\right)^{-n}\to e^{-1}<1$, convergent.
9. $\dfrac{a_{n+1}}{a_n}=\left(\dfrac{n}{n+1}\right)^n \to \dfrac{1}{e} < 1$, so the series converges.
10. By the Integral Test with $u=\ln\ln x$, it converges if and only if $p>1$.
11. $\dfrac{a_n}{a_{n+1}}=\dfrac{(2n+2)(2n+3)}{(2n+1)^2}$, so $n\left(\dfrac{a_n}{a_{n+1}}-1\right)\to \dfrac{3}{2}>1$; by Raabe's test the series converges.
12. (a) $\dfrac{a_n}{1+a_n}\le a_n$, convergent. (b) $\dfrac{\sqrt{a_n}}{n}\le \dfrac{1}{2}\left(a_n+\dfrac{1}{n^2}\right)$; since both $\sum a_n$ and $\sum\dfrac{1}{n^2}$ converge, $\sum\dfrac{\sqrt{a_n}}{n}$ converges.
{: start="7"}

</details>

## Demidovich Corner: Raabe's Test When Ratio Test Gives $1$

When D'Alembert's ratio test is inconclusive ($\lim \dfrac{a_{n+1}}{a_n} = 1$), Demidovich (Ch. 8, Sec. 1) applies **Raabe's test**: compute $R = \lim_{n\to\infty} n\left(\dfrac{a_n}{a_{n+1}} - 1\right)$. The series **converges** if $R > 1$ and **diverges** if $R < 1$.

<div class="textbook-example" markdown="1">
**Demidovich Example.** Test the series $\sum_{n=1}^\infty \left(\dfrac{(2n-1)!!}{(2n)!!}\right)^2$.

Here $\dfrac{a_n}{a_{n+1}} = \left(\dfrac{2n+2}{2n+1}\right)^2 \to 1$ (ratio test is inconclusive). Raabe's limit gives:
$$R = \lim_{n\to\infty} n\left(\frac{4n^2 + 8n + 4}{4n^2 + 4n + 1} - 1\right) = \lim_{n\to\infty} \frac{n(4n + 3)}{4n^2 + 4n + 1} = 1.$$
By Wallis's product $a_n \sim \dfrac{1}{\pi n}$, so the series **diverges** by limit comparison with $\sum \dfrac{1}{n}$.
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A positive series converges if and only if its partial sums are bounded.
- Integral test: $\sum f(n)$ and $\int_1^\infty f$ behave alike; the $p$-series converges exactly when $p>1$; the remainder lies between two integrals.
- Comparison and limit comparison: match against a $p$-series or a geometric series.
- Ratio and root tests: $\rho<1$ converges, $\rho>1$ diverges, $\rho=1$ inconclusive; suited to factorials and $n$-th powers.
</div>
