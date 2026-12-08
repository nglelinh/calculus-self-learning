---
layout: post
title: "Sequences and their limits"
chapter: '07'
order: 1
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "The definition of the limit of a sequence, limit laws, the monotone convergence theorem and recursive sequences."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the $\varepsilon$–$N$ definition of the limit of a sequence and use it on simple examples;
- compute limits of sequences with the limit laws, the squeeze theorem and limits of the corresponding functions;
- use the monotone convergence theorem to show that a recursive sequence converges and find its limit;
- analyse the convergence of gradient descent on a quadratic.

</div>

## Why this lesson

Newton's method (lesson 03_05), gradient descent and periodic compound interest all produce **sequences** $a_1,a_2,a_3,\dots$ The question is always: does the sequence approach some value, and how fast? Series (the following lessons) are also defined through the sequence of partial sums.

## Limits of sequences

<div class="textbook-definition" markdown="1">
**Definition 1 (Limit of a sequence).** The sequence $(a_n)$ has limit $L$, written $\lim_{n\to\infty}a_n=L$ or $a_n\to L$, if for every $\varepsilon>0$ there is $N$ such that $\lvert a_n-L\rvert<\varepsilon$ for all $n>N$. A sequence with a finite limit **converges**; otherwise it **diverges**.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $\dfrac{n+1}{2n-1}\to\dfrac12$. We have $\left\lvert\dfrac{n+1}{2n-1}-\dfrac12\right\rvert=\dfrac{3}{2(2n-1)}$. For this to be below $\varepsilon$ it suffices that $2n-1>\dfrac3{2\varepsilon}$, so take $N=\dfrac3{4\varepsilon}+\dfrac12$.
</div>

The limit laws for sums, differences, products and quotients and the squeeze theorem (lessons 01_03, 01_04) hold for sequences with the same proofs. One more useful bridge:

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $\lim_{x\to\infty}f(x)=L$ and $a_n=f(n)$, then $a_n\to L$. If $a_n\to L$ and $g$ is continuous at $L$, then $g(a_n)\to g(L)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Standard limits).**

- $r^n\to0$ if $\lvert r\rvert<1$; $r^n\to\infty$ if $r>1$; $(-1)^n$ diverges (it oscillates between $\pm1$).
- $\dfrac{\ln n}n\to0$: L'Hôpital gives $\lim_{x\to\infty}\frac{\ln x}x=\lim\frac{1/x}1=0$.
- $n^{1/n}=e^{\ln n/n}\to e^0=1$.
- $\left(1+\dfrac rn\right)^n\to e^r$, because $n\ln(1+\tfrac rn)\to r$ (lesson 01_04).
</div>

## Monotone bounded sequences

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Monotone convergence).** An increasing sequence that is bounded above converges, and its limit is $\sup_na_n$. Likewise a decreasing sequence bounded below converges.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The set $\lbrace a_n\rbrace$ is bounded above, so it has a least upper bound $L=\sup a_n$ (completeness axiom, lesson 00_01). Let $\varepsilon>0$. Since $L-\varepsilon$ is not an upper bound, there is $N$ with $a_N>L-\varepsilon$. The sequence is increasing, so for $n>N$: $L-\varepsilon<a_N\le a_n\le L$, i.e. $\lvert a_n-L\rvert<\varepsilon$.
</div>

The theorem shows convergence without knowing the limit in advance. For a recursive sequence $a_{n+1}=g(a_n)$ with $g$ continuous, if $a_n\to L$ then $L=g(L)$: the limit is a fixed point.

<div class="textbook-example" markdown="1">
**Example 3.** $a_1=\sqrt2$, $a_{n+1}=\sqrt{2+a_n}$, i.e. $\sqrt2,\ \sqrt{2+\sqrt2},\ \sqrt{2+\sqrt{2+\sqrt2}},\dots$

- Bounded above by 2: $a_1<2$, and if $a_n<2$ then $a_{n+1}<\sqrt4=2$.
- Increasing: $a_{n+1}^2-a_n^2=2+a_n-a_n^2=(2-a_n)(1+a_n)>0$.

By theorem 2, $a_n\to L$ with $L=\sqrt{2+L}$, i.e. $L^2-L-2=0$, $L=2$ (discard $L=-1$). Numerically $a_7\approx1.99985$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Prove convergence first.** For $a_{n+1}=2a_n$, $a_1=1$, the equation $L=2L$ gives $L=0$, yet the sequence $1,2,4,8,\dots$ goes to infinity. The fixed-point equation gives the limit only **if** the limit exists.
</div>

## Applications

**Economics: compound interest.** Deposit 100 million VND at 8% per year, compounded $n$ times a year: after one year you have $100\left(1+\tfrac{0.08}n\right)^n$ million. Monthly ($n=12$): $108.30$ million. As $n\to\infty$ (continuous compounding): $100e^{0.08}\approx108.33$ million. The difference is only about 29 thousand VND.

**Machine learning: when gradient descent converges.** For $f(x)=\tfrac a2x^2$ ($a>0$), the step $x_{n+1}=x_n-\eta f\'(x_n)=(1-\eta a)x_n$ gives $x_n=(1-\eta a)^nx_0$. The sequence converges to the minimum 0 exactly when $\lvert1-\eta a\rvert<1$, i.e. $0<\eta<\tfrac2a$. A learning rate above $\tfrac2a$ makes the iterates oscillate and diverge. This is why "too large a learning rate" makes the loss blow up.

**Physics: a bouncing ball.** A ball dropped from 2 m rebounds to 80% of its previous height each time: $h_n=2\cdot0.8^n\to0$. The total distance is a geometric series (lesson 07_02).

## Exercises

**Basic.**

1. Find $\lim\dfrac{3n^2+1}{n^2-n}$ and $\lim\dfrac{(-1)^n}n$.
2. Find $\lim\dfrac n{2^n}$ and $\lim\left(1+\dfrac2n\right)^n$.

<details markdown="1">
<summary>Answers</summary>

1. $3$; $0$ (squeeze between $\pm\tfrac1n$).
2. $0$ (L'Hôpital on $x/2^x$); $e^2$.

</details>

**Intermediate.**

3. Let $a_1=0$, $a_{n+1}=\sqrt{6+a_n}$. Show that the sequence converges and find its limit.
4. Prove from the definition that $\dfrac1{n^2}\to0$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. By induction $0\le a_n<3$, and the sequence increases since $6+a_n-a_n^2=(3-a_n)(2+a_n)>0$. The limit satisfies $L^2=6+L$, so $L=3$.
4. Given $\varepsilon>0$ take $N=1/\sqrt\varepsilon$; for $n>N$, $\tfrac1{n^2}<\varepsilon$.
{: start="3"}

</details>

**Advanced.**

5. Fibonacci: $F_1=F_2=1$, $F_{n+2}=F_{n+1}+F_n$. Assuming $r_n=F_{n+1}/F_n$ converges, show that the limit is $\varphi=\tfrac{1+\sqrt5}2$.
6. Let $a_1=1$, $a_{n+1}=\dfrac{a_n}2+\dfrac1{a_n}$ (Newton for $x^2=2$). Show $a_n\ge\sqrt2$ for $n\ge2$, the sequence decreases from $n=2$, and $a_n\to\sqrt2$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $r_{n+1}=1+\tfrac1{r_n}$, so $L=1+\tfrac1L$, $L^2-L-1=0$, $L>0$.
6. AM–GM: $\tfrac{a}2+\tfrac1a\ge2\sqrt{\tfrac12}=\sqrt2$. When $a_n\ge\sqrt2$: $a_{n+1}-a_n=\tfrac{2-a_n^2}{2a_n}\le0$. Decreasing and bounded below; the limit satisfies $L=\tfrac L2+\tfrac1L$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate $\displaystyle\lim_{n\to\infty}\left(\sqrt{n^2+3n+1}-\sqrt{n^2-n+2}\right)$ and $\displaystyle\lim_{n\to\infty}\sqrt[n]{3^n+5^n}$.
8. Evaluate $\displaystyle\lim_{n\to\infty}\left(\frac{n+3}{n-1}\right)^{2n+1}$.
9. Use the Squeeze Theorem to evaluate $\displaystyle\lim_{n\to\infty}\left(\frac{1}{\sqrt{n^2+1}}+\frac{1}{\sqrt{n^2+2}}+\dots+\frac{1}{\sqrt{n^2+n}}\right)$.
10. Let $y_n = \left(1+\dfrac{1}{n}\right)^n$. Using the Binomial Theorem, prove that $(y_n)$ is increasing and bounded above by $3$.
11. Let $a_1 > 0$ and $a_{n+1} = \dfrac{a_n}{1+a_n}$ for all $n\ge 1$. Prove that $a_n\to 0$ (hint: consider $b_n=\dfrac{1}{a_n}$).
12. (Cesàro means) Suppose $\displaystyle\lim_{n\to\infty} a_n = L$. Prove that $\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\dots+a_n}{n} = L$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. (a) Multiply by the conjugate: $\dfrac{4n-1}{\sqrt{n^2+3n+1}+\sqrt{n^2-n+2}}\to 2$. (b) Squeeze: $5\le \sqrt[n]{3^n+5^n}\le 5\sqrt[n]{2}\to 5$.
8. Rewrite as $\left[\left(1+\dfrac{4}{n-1}\right)^{(n-1)/4}\right]^{\frac{4(2n+1)}{n-1}} \to e^8$.
9. $\dfrac{n}{\sqrt{n^2+n}} \le S_n \le \dfrac{n}{\sqrt{n^2+1}}$, and both bounds converge to $1$, so $S_n\to 1$.
10. $y_n = 2+\sum_{k=2}^n \dfrac{1}{k!}\left(1-\dfrac{1}{n}\right)\cdots\left(1-\dfrac{k-1}{n}\right)$. Increasing $n$ adds positive terms and increases each factor, so $(y_n)$ increases; also $y_n \le 2+\sum_{k=2}^n \dfrac{1}{2^{k-1}} < 3$.
11. $b_{n+1}=b_n+1 \implies b_n=\dfrac{1}{a_1}+n-1$, hence $a_n=\dfrac{1}{\frac{1}{a_1}+n-1}\to 0$.
12. Given $\varepsilon>0$, choose $N$ so $\lvert a_k-L\rvert<\varepsilon/2$ for $k>N$. Then $\left\lvert\dfrac{1}{n}\sum_{k=1}^n a_k - L\right\rvert \le \dfrac{1}{n}\sum_{k=1}^N\lvert a_k-L\rvert + \dfrac{\varepsilon}{2} < \varepsilon$ for large $n$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $a_n\to L$: for every $\varepsilon>0$, from some index on, $\lvert a_n-L\rvert<\varepsilon$.
- Limit laws and the squeeze theorem work as for functions; $f(x)\to L$ as $x\to\infty$ implies $f(n)\to L$.
- Standard limits: $r^n\to0$ ($\lvert r\rvert<1$), $\ln n/n\to0$, $n^{1/n}\to1$, $(1+r/n)^n\to e^r$.
- Bounded monotone sequences converge. For recursive sequences: prove convergence first, then solve $L=g(L)$.
- Gradient descent on $\tfrac a2x^2$ converges exactly when $0<\eta<2/a$.
</div>
