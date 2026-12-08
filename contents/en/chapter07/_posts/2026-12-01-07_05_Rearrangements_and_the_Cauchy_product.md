---
layout: post
title: "Rearrangements and the Cauchy product"
chapter: '07'
order: 5
lang: en
categories:
- chapter07
lesson_type: optional
excerpt: "Riemann's rearrangement theorem for conditionally convergent series; absolutely convergent series can be rearranged freely; the Cauchy product and Mertens' theorem."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** This optional lesson helps you:

- see that rearranging terms can change the sum of a conditionally convergent series;
- understand the algorithm behind Riemann's rearrangement theorem;
- know that the sum of an absolutely convergent series does not depend on the order;
- multiply two series with the Cauchy product and know when the product converges correctly.

</div>

## Why this lesson

For finite sums addition is commutative: changing the order does not change the result. For infinite series this **can fail**. It is not only a theoretical matter: when a program adds terms in parallel in a different order, or when we multiply two power series (chapter 8), we need to know when rearranging is allowed.

## A surprising example

We know $1-\tfrac12+\tfrac13-\tfrac14+\cdots=\ln2$. Rearrange it: after each positive term take two negative terms.

$$\left(1-\tfrac12\right)-\tfrac14+\left(\tfrac13-\tfrac16\right)-\tfrac18+\left(\tfrac15-\tfrac1{10}\right)-\tfrac1{12}+\cdots$$

Each bracket is $\tfrac1{2k-1}-\tfrac1{2(2k-1)}=\tfrac1{2(2k-1)}$, so the new series equals

$$\tfrac12-\tfrac14+\tfrac16-\tfrac18+\cdots=\tfrac12\left(1-\tfrac12+\tfrac13-\cdots\right)=\tfrac12\ln2\approx0.3466 .$$

The same terms in a different order, and the sum is halved. (Computing 200000 groups gives $0.346573$.)

## Riemann's rearrangement theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Riemann).** If $\sum a_n$ converges conditionally, then for every real $L$ (and also $\pm\infty$) there is a rearrangement of its terms whose sum is $L$.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** Split into positive terms $p_1,p_2,\dots$ and negative terms $-q_1,-q_2,\dots$. Since $\sum a_n$ converges but $\sum\vert a_n\vert =\infty$, both $\sum p_k$ and $\sum q_k$ diverge (if one converged, so would the other, and then $\sum\vert a_n\vert $ would converge), and $p_k,q_k\to0$.

Greedy algorithm: take positive terms until the sum exceeds $L$; then negative terms until it drops below $L$; repeat. Each sub-series diverges, so $L$ can always be crossed; at each turn the sum is within the last term taken of $L$, and these terms tend to 0. So the partial sums tend to $L$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Reaching 1.5).** For $1-\tfrac12+\tfrac13-\cdots$ and $L=1.5$:

- $1+\tfrac13+\tfrac15=1.5333>1.5$; stop.
- $-\tfrac12$: $1.0333<1.5$; stop.
- $+\tfrac17+\tfrac19+\tfrac1{11}+\tfrac1{13}+\tfrac1{15}$: $1.5218>1.5$; stop.
- $-\tfrac14$: $1.2718$; and so on.

The oscillations around $1.5$ shrink because the terms shrink.
</div>

{% include interactive-frame.html path="interactives/chapter07/rearrangement-en.html" title="Rearranging to reach a sum L" description="Choose L; the greedy rearrangement drives the partial sums to L." height="700px" %}

{% include reel.html src="riemann-rearrangement.mp4" caption="Rearranging the alternating harmonic series: partial sums jump back and forth around the target L; change L and the same terms converge to a different number; the pattern of p positive and q negative terms giving ln 2 + ½ ln(p/q), partial sums climbing to infinity, why the positive and negative parts both diverge, and the absolutely convergent series 1 − 1/4 + 1/9 − … whose sum does not change (silent video, about 3 minutes 30 seconds)." %}

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Dirichlet).** If $\sum a_n$ converges absolutely, every rearrangement converges to the same sum.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** Given $\varepsilon>0$, pick $N$ with $\sum_{n>N}\vert a_n\vert <\varepsilon$. After enough terms, a rearrangement contains all of $a_1,\dots,a_N$. The difference between its partial sum and $S_N$ consists only of terms with index above $N$, so its absolute value is below $\varepsilon$.
</div>

## The Cauchy product

To multiply two series, collect the products $a_kb_{n-k}$ with the same index sum, as when multiplying polynomials.

<div class="textbook-definition" markdown="1">
**Definition.** The **Cauchy product** of $\sum_{n\ge0}a_n$ and $\sum_{n\ge0}b_n$ is $\sum_{n\ge0}c_n$ with $c_n=\sum_{k=0}^na_kb_{n-k}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Mertens).** If $\sum a_n=A$ converges absolutely and $\sum b_n=B$ converges, the Cauchy product converges with sum $AB$. (If both converge absolutely, so does the Cauchy product.)
</div>

<div class="textbook-example" markdown="1">
**Example 2.** For $\vert x\vert <1$, square $\sum x^n=\tfrac1{1-x}$: $c_n=\sum_{k=0}^nx^kx^{n-k}=(n+1)x^n$. So

$$\sum_{n\ge0}(n+1)x^n=\frac1{(1-x)^2}.$$

At $x=\tfrac12$: $\sum(n+1)2^{-n}=4$, consistent with $\sum k2^{-k}=2$ in lesson 07_03.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Powers of $e$).** Let $E(a)=\sum\tfrac{a^n}{n!}$ (chapter 8 shows $E(a)=e^a$). The series converges absolutely for every $a$, and by the binomial formula

$$c_n=\sum_{k=0}^n\frac{a^k}{k!}\frac{b^{n-k}}{(n-k)!}=\frac{(a+b)^n}{n!},$$

so $E(a)E(b)=E(a+b)$: the rule $e^ae^b=e^{a+b}$ follows from the Cauchy product.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (A counterexample).** Take $a_n=b_n=\tfrac{(-1)^n}{\sqrt{n+1}}$, convergent by Leibniz but not absolutely. Then $c_n=(-1)^n\sum_{k=0}^n\tfrac1{\sqrt{(k+1)(n-k+1)}}$. By AM-GM, $\sqrt{(k+1)(n-k+1)}\le\tfrac{n+2}2$, so $\vert c_n\vert \ge\tfrac{2(n+1)}{n+2}\to2$. The terms do not tend to 0: the Cauchy product diverges.
</div>

## Applications

**Probability: the sum of two independent variables.** If $X,Y$ are independent with non-negative integer values, $P(X+Y=n)=\sum_kP(X=k)P(Y=n-k)$: exactly a Cauchy product (a convolution). With $X\sim\text{Poisson}(\lambda)$ and $Y\sim\text{Poisson}(\mu)$, example 3 gives $X+Y\sim\text{Poisson}(\lambda+\mu)$.

**Computing: parallel summation.** When a GPU adds millions of numbers in different orders, even for finite data the floating-point results can differ slightly. For conditionally convergent series this becomes a real problem; prefer absolutely convergent representations.

## Exercises

**Basic.**

1. Compute the Cauchy product of $\sum x^n$ and $\sum(-1)^nx^n$ for $\vert x\vert <1$, and check it against $\tfrac1{1-x^2}$.
2. Following Riemann's algorithm, write the first 6 terms of a rearrangement of $1-\tfrac12+\tfrac13-\cdots$ with sum $0$.

<details markdown="1">
<summary>Answers</summary>

1. $c_n=x^n\sum_{k=0}^n(-1)^k$, which is $x^n$ for even $n$ and 0 for odd $n$: $\sum x^{2m}=\tfrac1{1-x^2}$.
2. $1$ (above 0); $-\tfrac12,-\tfrac14,-\tfrac16,-\tfrac18$ (sums $0.5,\ 0.25,\ 0.0833,\ -0.0417$, stopping once below 0); $+\tfrac13$ ($0.2917$). The first six terms: $1,-\tfrac12,-\tfrac14,-\tfrac16,-\tfrac18,\tfrac13$.

</details>

**Intermediate.**

3. Show that rearranging a convergent positive series does not change its sum.
4. Square the series $\sum\tfrac{x^n}{n!}$ and check the result against $\sum\tfrac{(2x)^n}{n!}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. A convergent positive series converges absolutely; apply theorem 2.
4. $c_n=\tfrac{x^n}{n!}\sum_k\binom nk=\tfrac{(2x)^n}{n!}$.
{: start="3"}

</details>

**Advanced.**

5. Rearrange $1-\tfrac12+\tfrac13-\cdots$ as two positive terms then one negative: $1+\tfrac13-\tfrac12+\tfrac15+\tfrac17-\tfrac14+\cdots$. Use $\sum_{k\le n}\tfrac1k=\ln n+\gamma+o(1)$ to show the sum is $\tfrac32\ln2$.
6. In the proof of theorem 1, explain why $\sum p_k$ and $\sum q_k$ both diverge.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. After $n$ blocks the sum is $\sum_{k\le 2n}\tfrac1{2k-1}-\sum_{k\le n}\tfrac1{2k}=\left(H_{4n}-\tfrac12H_{2n}\right)-\tfrac12H_n\to\ln4-\tfrac12\ln2=\tfrac32\ln2$.
6. $\sum_{n\le N}a_n=P_N-Q_N$ and $\sum_{n\le N}\vert a_n\vert =P_N+Q_N$. If one of $P_N,Q_N$ converged, the convergent difference would force the other to converge, contradicting $\sum\vert a_n\vert =\infty$.
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 7)

Ten Sequence and Infinite Series problems from Demidovich (Ch. 8, Sec. 1):

1. Evaluate $\lim_{n\to\infty}\left(\sqrt{n^2 + n} - n\right)$.
2. Evaluate $\lim_{n\to\infty}\dfrac{1 + 2 + \dots + n}{n^2}$.
3. Sum the telescoping series $\sum_{n=1}^\infty \dfrac{1}{n(n+1)(n+2)}$.
4. Test $\sum_{n=1}^\infty \dfrac{n!}{n^n}$ for convergence.
5. Test $\sum_{n=1}^\infty \left(\dfrac{n}{2n+1}\right)^n$ for convergence.
6. Test $\sum_{n=2}^\infty \dfrac{1}{n\ln n}$ for convergence.
7. Test $\sum_{n=1}^\infty \dfrac{\sin n}{n^2}$ for convergence.
8. Classify $\sum_{n=1}^\infty \dfrac{(-1)^{n-1}}{\sqrt{n}}$ (absolute vs. conditional convergence).
9. Classify $\sum_{n=1}^\infty \dfrac{(-1)^{n-1}}{n^2}$.
10. Find all $p$ for which $\sum_{n=2}^\infty \dfrac{1}{n(\ln n)^p}$ converges.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 7)</summary>

1. $1/2$.
2. $1/2$.
3. $1/4$.
4. Ratio test limit $1/e < 1$: converges.
5. Root test limit $1/2 < 1$: converges.
6. Integral test: diverges.
7. Absolutely convergent.
8. Conditionally convergent.
9. Absolutely convergent.
10. Converges iff $p > 1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A conditionally convergent series can be rearranged to any sum (Riemann).
- The sum of an absolutely convergent series does not depend on the order (Dirichlet).
- The Cauchy product $c_n=\sum a_kb_{n-k}$ converges to $AB$ when at least one series converges absolutely (Mertens); e.g. $e^ae^b=e^{a+b}$.
- Without absolute convergence the Cauchy product can diverge.
</div>
