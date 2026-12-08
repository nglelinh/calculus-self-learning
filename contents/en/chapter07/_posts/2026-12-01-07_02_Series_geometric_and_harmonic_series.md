---
layout: post
title: "Series, geometric series and the harmonic series"
chapter: '07'
order: 2
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "Partial sums and convergence of series, the sum of a geometric series, telescoping series, the term test and the divergence of the harmonic series."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- define the sum of a series through its sequence of partial sums;
- sum geometric and telescoping series;
- use the term test $a_n\to0$ to show that a series diverges;
- prove that the harmonic series diverges and estimate its partial sums;
- compute the present value of an annuity and the discounted return in reinforcement learning.

</div>

## Why this lesson

A ball bounces infinitely many times; is the total distance finite? An allowance paid every year for ever is worth how much today? A reinforcement learning agent receives a reward at each step, each later step multiplied by $\gamma<1$; what is the total reward? All three questions are sums of **infinitely many** terms.

## Series and partial sums

<div class="textbook-definition" markdown="1">
**Definition 1 (Series).** For a sequence $(a_n)$, the $N$-th partial sum is $S_N=a_1+a_2+\dots+a_N$. The series $\sum_{n=1}^\infty a_n$ **converges** with sum $S$ if $S_N\to S$; otherwise it **diverges**.
</div>

If $\sum a_n=A$ and $\sum b_n=B$, then $\sum(\alpha a_n+\beta b_n)=\alpha A+\beta B$ (limit laws for partial sums). Removing or adding finitely many terms does not change convergence.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Geometric series).** For $a\ne0$, the series $\sum_{n=0}^\infty ar^n$ converges if and only if $\lvert r\rvert<1$, and then

$$\sum_{n=0}^\infty ar^n=\frac a{1-r} .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $r\ne1$: $S_N=a+ar+\dots+ar^N$ and $rS_N=ar+\dots+ar^{N+1}$. Subtracting, $(1-r)S_N=a(1-r^{N+1})$, so $S_N=a\dfrac{1-r^{N+1}}{1-r}$. When $\lvert r\rvert<1$, $r^{N+1}\to0$ and $S_N\to\dfrac a{1-r}$. When $\lvert r\rvert\ge1$, $ar^N$ does not tend to 0, so the series diverges (theorem 2).
</div>

<div class="textbook-example" markdown="1">
**Example 1.**

- $0.999\ldots=\dfrac9{10}+\dfrac9{100}+\dots=\dfrac{9/10}{1-1/10}=1$.
- $\sum_{n=1}^\infty\dfrac1{n(n+1)}$: since $\dfrac1{n(n+1)}=\dfrac1n-\dfrac1{n+1}$, the partial sums **telescope**: $S_N=1-\dfrac1{N+1}\to1$.
</div>

## The term test and the harmonic series

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Term test).** If $\sum a_n$ converges, then $a_n\to0$. Equivalently: if $a_n\not\to0$, the series diverges.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $a_n=S_n-S_{n-1}\to S-S=0$.
</div>

The converse is **false**: $a_n\to0$ is not enough for convergence.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (The harmonic series diverges).** $\displaystyle\sum_{n=1}^\infty\frac1n=\infty$, even though $\dfrac1n\to0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof (Oresme, 14th century).** Group the terms in blocks of $1,1,2,4,8,\dots$:

$$1+\tfrac12+\left(\tfrac13+\tfrac14\right)+\left(\tfrac15+\dots+\tfrac18\right)+\dots\ge1+\tfrac12+\tfrac24+\tfrac48+\dots$$

The block $\left(\tfrac1{2^{k-1}+1}+\dots+\tfrac1{2^k}\right)$ has $2^{k-1}$ terms, each $\ge\tfrac1{2^k}$, so the block is $\ge\tfrac12$. Hence $S_{2^k}\ge1+\tfrac k2\to\infty$. The partial sums increase, so $S_N\to\infty$.
</div>

The harmonic series diverges very slowly: $S_N\approx\ln N+0.5772$ (the Euler–Mascheroni constant; lesson 07_03 explains the $\ln N$). A million terms give only $S_{10^6}\approx14.39$.

## Short video

{% include reel.html src="harmonic-stacking.mp4" caption="Stacking blocks over a table edge: the overhang is half the harmonic sum and grows without bound; the comparison with ∫ dx/x and Euler's constant 0.5772, the series 1/n² converging to π²/6, the alternating series converging to ln 2, dropping every number containing the digit 9 making it converge (≈ 22.92), and keeping only primes 1/p still diverging like ln(ln n) (silent video, about 3 minutes 5 seconds)." %}

## Applications

**Economics: annuities.** You receive $P$ at the end of each year for $n$ years, with interest rate $i$ per year. The present value is a finite geometric sum with ratio $\tfrac1{1+i}$:

$$PV=\sum_{k=1}^n\frac P{(1+i)^k}=P\,\frac{1-(1+i)^{-n}}i .$$

With $P=10$ million, $i=8\%$, $n=10$: $PV\approx67.10$ million. As $n\to\infty$ (a perpetuity): $PV=\tfrac Pi=125$ million.

**Machine learning: discounting in reinforcement learning.** The discounted return is $G=\sum_{k=0}^\infty\gamma^kr_k$. If every $\lvert r_k\rvert\le R$ and $0\le\gamma<1$, then $\lvert G\rvert\le\dfrac R{1-\gamma}$. With $\gamma=0.9$ and reward 1 at every step, $G=10$: $\tfrac1{1-\gamma}$ is often called the agent's "effective horizon".

**Computer science: divide and conquer.** If each level of recursion works on half the data of the previous one (e.g. quickselect for the median in the good case), the total work is $n+\tfrac n2+\tfrac n4+\dots\le2n$: linear.

**Physics: a bouncing ball.** Dropped from 2 m, rebounding to 80% each time. Distance $=2+2\sum_{k=1}^\infty2\cdot0.8^k=2+2\cdot\dfrac{1.6}{0.2}=18$ m: infinitely many bounces but a finite distance.

## Exercises

**Basic.**

1. Compute $\sum_{n=0}^\infty\left(\tfrac23\right)^n$ and $\sum_{n=1}^\infty3\left(-\tfrac12\right)^n$.
2. Write $0.272727\ldots$ as a fraction.

<details markdown="1">
<summary>Answers</summary>

1. $3$; $3\cdot\dfrac{-1/2}{1+1/2}=-1$.
2. $\dfrac{27}{100}\cdot\dfrac1{1-1/100}=\dfrac{27}{99}=\dfrac3{11}$.

</details>

**Intermediate.**

3. Compute $\sum_{n=1}^\infty\dfrac1{n^2+3n+2}$.
4. Show that $\sum\dfrac n{n+1}$ and $\sum\ln\left(1+\dfrac1n\right)$ diverge.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\dfrac1{(n+1)(n+2)}=\dfrac1{n+1}-\dfrac1{n+2}$ telescopes: the sum is $\tfrac12$.
4. $\tfrac n{n+1}\to1\ne0$. For the second, $a_n\to0$ but the partial sums telescope: $S_N=\ln(N+1)\to\infty$.
{: start="3"}

</details>

**Advanced.**

5. A geometric random variable $X$ (the number of trials until the first success, success probability $p$) has $P(X=k)=p(1-p)^{k-1}$. Show the probabilities add to 1 and $E[X]=\sum_{k\ge1}kp(1-p)^{k-1}=\dfrac1p$.
6. For $\lvert x\rvert<1$, compute $\sum_{k=1}^\infty kx^k$ and deduce $\sum_{k\ge1}\dfrac k{2^k}$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. A geometric series with ratio $q=1-p$. With $T=\sum kq^{k-1}$: $T-qT=\sum_{k\ge0}q^k=\tfrac1{1-q}$, so $T=\tfrac1{(1-q)^2}=\tfrac1{p^2}$ and $E[X]=pT=\tfrac1p$.
6. The same trick: $\sum kx^k=\dfrac x{(1-x)^2}$. With $x=\tfrac12$ the sum is 2.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate the telescoping series $\displaystyle\sum_{n=1}^\infty \frac{1}{n(n+1)(n+2)}$.
8. Evaluate $\displaystyle\sum_{n=1}^\infty \frac{2^n + 3^n}{6^n}$ and $\displaystyle\sum_{n=1}^\infty \arctan\frac{1}{n^2+n+1}$.
9. Test for convergence: $\displaystyle\sum_{n=1}^\infty \frac{\sqrt{n+1}-\sqrt{n}}{\sqrt{n}}$ and $\displaystyle\sum_{n=1}^\infty \left(\sqrt{n+1}-\sqrt{n}\right)$.
10. A ball is dropped from $10\text{ m}$ and rebounds to $\dfrac{3}{4}$ of its previous height on each bounce. Find the total distance traveled.
11. (Olivier's theorem) Prove that if $\sum a_n$ converges with $a_n\ge 0$ decreasing, then $\displaystyle\lim_{n\to\infty} n a_n = 0$.
12. Prove that the generalized harmonic series $\displaystyle\sum_{n=1}^\infty \frac{1}{an+b}$ ($a>0$, $b\ge 0$) diverges by comparison with $\sum \dfrac{1}{n}$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. $\dfrac{1}{n(n+1)(n+2)}=\dfrac{1}{2}\left(\dfrac{1}{n(n+1)}-\dfrac{1}{(n+1)(n+2)}\right)$, so $S_N=\dfrac{1}{2}\left(\dfrac{1}{2}-\dfrac{1}{(N+1)(N+2)}\right)\to \dfrac{1}{4}$.
8. (a) Split into $\sum(1/3)^n + \sum(1/2)^n = \dfrac{1}{2}+1=\dfrac{3}{2}$. (b) Use $\arctan\dfrac{1}{n^2+n+1}=\arctan(n+1)-\arctan n$: $S_N=\arctan(N+1)-\dfrac{\pi}{4}\to \dfrac{\pi}{4}$.
9. (a) $\dfrac{\sqrt{n+1}-\sqrt{n}}{\sqrt{n}}=\dfrac{1}{\sqrt{n}(\sqrt{n+1}+\sqrt{n})} \ge \dfrac{1}{2(n+1)}$, divergent. (b) $S_N=\sqrt{N+1}-1\to\infty$, divergent even though $a_n\to 0$.
10. $S = 10 + 2\cdot 10\sum_{k=1}^\infty \left(\dfrac{3}{4}\right)^k = 10 + 60 = 70\text{ m}$.
11. Since $\sum a_n$ converges, $S_{2n}-S_n = a_{n+1}+\dots+a_{2n}\to 0$. Monotonicity gives $S_{2n}-S_n \ge n a_{2n}\ge 0$, so $2n a_{2n}\to 0$ (and similarly $(2n+1)a_{2n+1}\to 0$).
12. For $n\ge 1$, $\dfrac{1}{an+b}\ge \dfrac{1}{(a+b)n}$, so the series diverges by comparison with the harmonic series.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\sum a_n=\lim S_N$; a series converges when its partial sums converge.
- Geometric series: $\sum_{n\ge0}ar^n=\tfrac a{1-r}$ for $\lvert r\rvert<1$, divergent for $\lvert r\rvert\ge1$.
- Telescoping: write $a_n=b_n-b_{n+1}$, then $S_N=b_1-b_{N+1}$.
- If $a_n\not\to0$ the series diverges; but $a_n\to0$ is not enough: the harmonic series diverges, $S_N\approx\ln N$.
- Annuities, discounted rewards and bouncing balls are all geometric series.
</div>
