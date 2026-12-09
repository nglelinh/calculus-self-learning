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

- explain why a positive series converges if and only if its partial sums are bounded above;
- use the integral test to prove that the $p$-series converges if and only if $p>1$, and bound the remainder $R_N$;
- use the comparison and limit comparison tests against two standard benchmarks: $p$-series and geometric series;
- use d'Alembert's ratio test and Cauchy's root test for terms with factorials or $n$-th powers, and recognise when they are inconclusive ($\rho=1$);
- select an appropriate test for each type of term and apply them to the Robbins–Monro conditions in machine learning.

</div>

## 1. Opening problem: Knowing convergence without computing the sum

In lesson 07_02 we computed exact sums for geometric and telescoping series. In practice, however, **very few series have a closed-form sum**. For example:
- When training a machine learning model with **stochastic gradient descent (SGD)**, convergence theorems (the Robbins–Monro conditions) require the learning-rate schedule $\eta_n > 0$ to satisfy simultaneously:

  $$\sum_{n=1}^\infty \eta_n = \infty \qquad \text{and} \qquad \sum_{n=1}^\infty \eta_n^2 < \infty.$$

  If we choose $\eta_n = \dfrac{1}{n}$, or $\eta_n = \dfrac{1}{\sqrt{n}}$, or $\eta_n = \dfrac{1}{n\ln n}$, how can we check these conditions quickly without evaluating the sums?
- Or when approximating $\sum_{n=1}^\infty \dfrac{1}{n^3}$ to within $10^{-3}$, how many initial terms do we need to add?

For a positive series ($a_n \ge 0$), the sequence of partial sums $S_N = a_1 + \dots + a_N$ is always **increasing**. By the monotone convergence theorem (lesson 07_01), the question "does the series converge?" reduces to a single question: **is the sequence of partial sums $(S_N)$ bounded above?** Every test in this lesson is a clever way to answer that question.

## 2. Geometric intuition: Three ways to test for an "upper ceiling"

![Integral test for sum 1/n^2]({{ site.baseurl }}/img/chapter07/07_03_integral_comparison_test.svg)
*Each rectangle $1/n^2$ fits beneath $1/x^2$ on $[n-1, n]$, proving convergence of $\sum 1/n^2$.*

To tell whether an infinitely ascending staircase ($S_N$) stays below a finite ceiling, we have three natural geometric intuitions:

1. **Comparing with area under a curve (Integral test):** View each term $a_n = f(n)$ as the area of a rectangle of width $1$ and height $f(n)$. When $f(x)$ is positive and decreasing, these rectangles hug the graph $y = f(x)$ tightly — so the sum of the staircase $\sum f(n)$ and the continuous area $\int_1^\infty f(x)\,dx$ must **both be finite or both be infinite**.
2. **Measuring against a standard ruler (Comparison tests):** If your series is smaller than a known convergent series (like $\sum \tfrac{1}{n^2}$ or $\sum r^n$), its partial sums cannot break through the ceiling. Far out at infinity, keeping only the "dominant" terms in numerator and denominator is enough to guess the series' behaviour.
3. **Checking exponential shrinkage (Ratio & Root tests):** If from some point onward each term is roughly $\rho < 1$ times the previous term ($a_{n+1} \approx \rho a_n$), then the tail shrinks like a geometric series of ratio $\rho$, and must be bounded!

## 3. Pattern discovery: Numerical experiment with three representative series

<div class="textbook-example" markdown="1">
**Experiment 1.** Observe the partial sums $S_N$ and consecutive ratios $\dfrac{a_{N+1}}{a_N}$ of three positive series:
- Series 1: $\sum \dfrac{1}{n}$ (harmonic series, $p=1$)
- Series 2: $\sum \dfrac{1}{n^2}$ ($p$-series, $p=2$)
- Series 3: $\sum \dfrac{2^n}{n!}$

| $N$ | $S_N$ of $\sum \frac{1}{n}$ | $S_N$ of $\sum \frac{1}{n^2}$ | $S_N$ of $\sum \frac{2^n}{n!}$ | Ratio $\frac{a_{N+1}}{a_N}$ (Series 2) | Ratio $\frac{a_{N+1}}{a_N}$ (Series 3) |
|---|---|---|---|---|---|
| $1$ | $1.0000$ | $1.0000$ | $2.0000$ | $0.2500$ | $1.0000$ |
| $5$ | $2.2833$ | $1.4636$ | $6.2667$ | $0.6944$ | $0.3333$ |
| $10$ | $2.9290$ | $1.5498$ | $6.3889$ | $0.8264$ | $0.1818$ |
| $50$ | $4.4992$ | $1.6251$ | $6.3891$ | $0.9612$ | $0.0392$ |
| $100$ | $5.1874$ | $1.6350$ | $6.3891$ | $0.9803$ | $0.0198$ |

Answer the following $4$ exploratory questions from the table above:
1. Both Series 2 ($\sum 1/n^2$) and Series 3 ($\sum 2^n/n!$) converge, but how differently do their partial sums settle down?
2. What does the ratio $\dfrac{a_{N+1}}{a_N}$ approach for Series 3? What about for Series 2?
3. For Series 1 ($\sum 1/n$), the ratio $\dfrac{a_{N+1}}{a_N} = \dfrac{N}{N+1}$ also tends to $1$, just like Series 2! Can the limit of the ratio alone distinguish convergence from divergence across the family $\sum 1/n^p$?
4. In the table, roughly how far is Series 2 from its exact limit $\pi^2/6 \approx 1.64493$ at $N = 100$? How can we estimate that remainder?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. Series 3 essentially reaches its limit ($e^2 - 1 \approx 6.389056$) by $N = 10$; meanwhile Series 2 has only reached $1.6350$ at $N = 100$ (still about $0.01$ below $\pi^2/6 \approx 1.6449$).
2. Series 3: $\dfrac{2}{N+1} \to 0$. Series 2: $\left(\dfrac{N}{N+1}\right)^2 \to 1$.
3. **No!** Every $p$-series ($\sum 1/n^p$) has $\lim \dfrac{a_{n+1}}{a_n} = 1$, even though $p=1$ diverges while $p=2$ converges. The ratio $\rho = 1$ is the "blind spot" of d'Alembert's ratio test.
4. The error at $N=100$ is $R_{100} \approx 0.00995 \approx \dfrac{1}{100} = \int_{100}^\infty \dfrac{dx}{x^2}$. The integral test gives an exact remainder bound!

</details>
</div>

## 4. Formal definitions and theorems

### The integral test and $p$-series

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Integral test).** Let $f$ be continuous, positive, and decreasing on $[1,\infty)$, and $a_n=f(n)$. Then $\sum_{n=1}^\infty a_n$ and $\int_1^\infty f(x)\,dx$ both converge or both diverge. When they converge, the remainder $R_N=\sum_{n>N}a_n$ satisfies:

$$\int_{N+1}^\infty f(x)\,dx\le R_N\le\int_N^\infty f(x)\,dx.$$

</div>

<div class="textbook-theorem" markdown="1">
**Corollary ($p$-series).** $\displaystyle\sum_{n=1}^\infty\frac{1}{n^p}$ converges if and only if $p>1$ (compare with $\int_1^\infty x^{-p}\,dx$, lesson 05_05).
</div>

The integral test also explains why $\sum_{n\le N}\tfrac{1}{n}\approx\ln N$. A famous result of Euler states that $\sum_{n=1}^\infty\tfrac{1}{n^2}=\tfrac{\pi^2}{6}\approx 1.645$ (we will see why in chapter 8).

### Comparison tests

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Direct comparison).** Suppose $0\le a_n\le b_n$ for all sufficiently large $n$: if $\sum b_n$ converges, so does $\sum a_n$; if $\sum a_n$ diverges, so does $\sum b_n$.

**Theorem 3 (Limit comparison).** If $a_n,b_n>0$ and $\lim_{n\to\infty}\dfrac{a_n}{b_n} = L\in(0,\infty)$, then $\sum a_n$ and $\sum b_n$ both converge or both diverge.
</div>

### The ratio and root tests

<div class="textbook-theorem" markdown="1">
**Theorem 4 (D'Alembert – Ratio test).** Let $a_n>0$ with $\lim_{n\to\infty}\dfrac{a_{n+1}}{a_n} = \rho$. If $\rho<1$ the series converges; if $\rho>1$ it diverges; if $\rho=1$ the test is inconclusive.

**Theorem 5 (Cauchy – Root test).** Let $a_n\ge 0$ with $\lim_{n\to\infty}\sqrt[n]{a_n} = \rho$. The same conclusions hold: $\rho<1$ converges, $\rho>1$ diverges, $\rho=1$ is inconclusive.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Quick strategy for choosing a test.**

1. Terms $a_n$ do not tend to $0$? **Divergent at once** (Term test, lesson 07_02).
2. A ratio of powers of $n$ (possibly with roots or $\ln$)? **Comparison** or **limit comparison** with a $p$-series (keep the dominant terms in numerator and denominator).
3. Contains factorials $n!$, exponentials $a^n$, or $n^n$? **Ratio test (d'Alembert)**.
4. The entire term is an $n$-th power, $(u_n)^n$? **Root test (Cauchy)**.
5. The term is $f(n)$ with $f$ positive, decreasing, and easy to integrate (like $\tfrac{1}{n\ln n}$)? **Integral test**.
</div>

## 5. Proof and mathematical essence: Why does it work?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1 (Integral test).** Since $f$ decreases on $[n, n+1]$, we have $f(n+1)\le f(x)\le f(n)$. Integrating over $[n, n+1]$ gives:

$$a_{n+1}\le\int_n^{n+1}f(x)\,dx\le a_n.$$

Summing from $n=1$ to $N-1$ sandwiches the integral between partial sums:

$$S_N-a_1\le\int_1^N f(x)\,dx\le S_{N-1}.$$

If $\int_1^\infty f$ converges, then $S_N\le a_1+\int_1^\infty f$ is bounded above, so $\sum a_n$ converges. If the integral diverges to $\infty$, then $S_{N-1}\ge\int_1^N f\to\infty$, so the series diverges. The remainder estimate for $R_N = \sum_{n=N+1}^\infty a_n$ follows by the exact same argument on $[N, \infty)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 4 (D'Alembert, cases $\rho<1$ and $\rho>1$).**
- When $\rho<1$: pick $q$ strictly between $\rho$ and $1$ ($\rho<q<1$). By the definition of a limit, there is an index $N$ with $\dfrac{a_{n+1}}{a_n}<q$ for all $n\ge N$. Multiplying repeatedly yields $a_{N+k}<a_N q^k$ for all $k \ge 0$. Since $\sum_{k=0}^\infty a_N q^k$ is a convergent geometric series ($0 < q < 1$), $\sum a_n$ converges by direct comparison.
- When $\rho>1$: from some index $N$ onward $\dfrac{a_{n+1}}{a_n} > 1$, so $(a_n)$ is strictly increasing and $a_n > a_N > 0$, which cannot tend to $0$. The series diverges by the term test.
</div>

**Subtle point to remember ("Why is $\rho = 1$ inconclusive?"):**
Both d'Alembert's ratio test and Cauchy's root test are secretly **comparing $\sum a_n$ against a geometric series $\sum q^n$**. They are remarkably sharp when terms decay (or grow) exponentially or factorially, but too coarse for polynomial decay $1/n^p$:

$$\frac{a_{n+1}}{a_n} = \left(\frac{n}{n+1}\right)^p \to 1 \quad \text{for every } p \in \mathbb{R}!$$

Thus, whenever $\rho = 1$, we must switch to comparison with a $p$-series, the integral test, or a finer test (such as Raabe's test at the end of this lesson).

<div class="textbook-example" markdown="1">
**Example 1 (Comparison and limit comparison).**

- $\sum\dfrac{1}{n^2+1}$ converges: $\dfrac{1}{n^2+1}<\dfrac{1}{n^2}$ ($p$-series with $p=2$).
- $\sum\dfrac{1}{\sqrt{n}}$ diverges: a $p$-series with $p=\tfrac{1}{2}\le 1$.
- $\sum\dfrac{2n+3}{n^3-n+5}$ converges: keeping the dominant terms in numerator ($2n$) and denominator ($n^3$), limit comparison with $b_n = \dfrac{2n}{n^3}=\dfrac{2}{n^2}$ gives $\dfrac{a_n}{b_n}\to 1\in(0,\infty)$.
- $\sum\dfrac{\ln n}{n^2}$ converges: for large $n$, $\ln n\le\sqrt{n}$ (since $\tfrac{\ln n}{\sqrt{n}}\to 0$), so $\dfrac{\ln n}{n^2}\le\dfrac{1}{n^{3/2}}$ ($p$-series with $p=\tfrac{3}{2}>1$).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Ratio and root tests).**

- $\sum\dfrac{2^n}{n!}$: $\dfrac{a_{n+1}}{a_n}=\dfrac{2}{n+1}\to 0 < 1$, convergent (the sum is $e^2-1$, chapter 8).
- $\sum\dfrac{n!}{n^n}$: $\dfrac{a_{n+1}}{a_n}=\dfrac{(n+1)!}{(n+1)^{n+1}}\cdot\dfrac{n^n}{n!}=\left(\dfrac{n}{n+1}\right)^n\to\dfrac{1}{e}<1$, convergent.
- $\sum\left(\dfrac{n}{2n+1}\right)^n$: $\sqrt[n]{a_n}=\dfrac{n}{2n+1}\to\dfrac{1}{2}<1$, convergent.
</div>

{% include interactive-frame.html path="interactives/chapter07/series-tests-en.html" title="Convergence tests" description="Partial sums, ratio, n-th root and comparison with 1/nᵖ." height="700px" %}

## 6. Applications

### Group A – Machine Learning and Randomised Algorithms

- **Machine learning: The Robbins–Monro conditions for SGD.** Returning to the opening problem: stochastic gradient descent converges (under suitable assumptions on the loss function) when the learning-rate schedule $(\eta_n)$ satisfies $\sum\eta_n=\infty$ (so the iterates can travel far enough to reach the minimum) and $\sum\eta_n^2<\infty$ (so random gradient noise dies down).
  - The schedule $\eta_n=\tfrac{1}{n}$ satisfies both: $\sum \tfrac{1}{n} = \infty$ (harmonic series) and $\sum \tfrac{1}{n^2} < \infty$ ($p=2$).
  - The schedule $\eta_n=\tfrac{1}{\sqrt{n}}$ fails the second condition ($\sum \tfrac{1}{n} = \infty$).
  - A constant learning rate $\eta_n = c > 0$ also fails the second condition (the iterates bounce around the minimum instead of settling).
- **Computer science: Expected number of steps.** A randomised algorithm terminates at step $k$ with probability $2^{-k}$. The expected number of steps is $\sum_{k=1}^\infty \tfrac{k}{2^k}$, which converges by the ratio test ($\rho=\tfrac{1}{2}<1$) and equals $2$ (exercise 6 of lesson 07_02).

### Group B – Numerical Computation (Truncation error control)

- **Error estimate when summing an infinite series:** How many terms make $\sum_{n=1}^\infty \tfrac{1}{n^3}$ accurate to within $10^{-3}$?
  By Theorem 1 with $f(x) = x^{-3}$:

  $$R_N \le \int_N^\infty \frac{dx}{x^3} = \left[-\frac{1}{2x^2}\right]_N^\infty = \frac{1}{2N^2}.$$

  For $\dfrac{1}{2N^2} < 10^{-3} \iff N^2 > 500 \implies N \ge 23$. Summing just the first $23$ terms guarantees an error below $10^{-3}$.

## 7. Exercises and extensions

The exercises are organised into **5 tiers of mathematical proficiency**, followed by supplementary problems and a Demidovich corner.

**Tier 1 – Computational.**

1. Decide convergence: $\sum\dfrac{1}{n^3+n}$, $\sum\dfrac{1}{2n-1}$.
2. Decide convergence: $\sum\dfrac{n^2}{3^n}$, $\sum\dfrac{(2n)!}{(n!)^2}$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. Convergent (compare with $\tfrac{1}{n^3}$); divergent (limit comparison with $\tfrac{1}{n}$).
2. Ratio $\to\tfrac{1}{3}<1$: convergent. Ratio $\dfrac{(2n+2)(2n+1)}{(n+1)^2}\to 4>1$: divergent.

</details>

**Tier 2 – Conceptual.**

3. Decide convergence: $\sum_{n\ge 2}\dfrac{1}{n\ln n}$ and $\sum_{n\ge 2}\dfrac{1}{n(\ln n)^2}$.
4. For fixed $k$, prove that $\sum\dfrac{n^k}{e^n}$ converges.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. Integral test: $\int_2^\infty\tfrac{dx}{x\ln x}=\ln\ln x\big\vert _2^\infty=\infty$, divergent; $\int_2^\infty\tfrac{dx}{x(\ln x)^2}=-\tfrac{1}{\ln x}\big\vert _2^\infty=\tfrac{1}{\ln 2}$ converges, so the series converges.
4. Ratio $\left(\tfrac{n+1}{n}\right)^k\tfrac{1}{e}\to\tfrac{1}{e}<1$, convergent by d'Alembert's ratio test.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Use the integral test to show $1.6\le\sum_{n=1}^\infty\tfrac{1}{n^2}\le 1.7$ from the first $3$ terms only.
6. Prove that $\ln(N+1)\le\sum_{n=1}^N\tfrac{1}{n}\le 1+\ln N$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $S_3=1+\tfrac{1}{4}+\tfrac{1}{9}\approx 1.3611$. The remainder satisfies $\int_4^\infty\tfrac{dx}{x^2}=\tfrac{1}{4}\le R_3\le\int_3^\infty\tfrac{dx}{x^2}=\tfrac{1}{3}$. Hence the sum lies in $[1.611,\ 1.695]$.
6. From the proof of Theorem 1 with $f=\tfrac{1}{x}$: $\int_1^{N+1}\tfrac{dx}{x}\le S_N\le 1+\int_1^N\tfrac{dx}{x}$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Choosing a test)* State the most suitable convergence test (no full calculation required) for each series: (a) $\sum \dfrac{n^3+1}{n^5+2n}$; (b) $\sum \dfrac{3^n n!}{n^n}$; (c) $\sum \left(\dfrac{2n+1}{3n+2}\right)^n$; (d) $\sum \dfrac{\arctan n}{n^2}$.
8. *(Critical thinking)* A student claims: "If $\dfrac{a_{n+1}}{a_n} < 1$ for all $n \ge 1$, then the positive series $\sum a_n$ must converge." Is this true or false? Explain clearly the difference between $\dfrac{a_{n+1}}{a_n} < 1$ and $\lim_{n\to\infty}\dfrac{a_{n+1}}{a_n} = \rho < 1$.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. (a) Limit comparison with $1/n^2$ (converges); (b) D'Alembert ratio test ($\rho = 3/e > 1$, diverges); (c) Cauchy root test ($\rho = 2/3 < 1$, converges); (d) Direct comparison $\dfrac{\arctan n}{n^2} < \dfrac{\pi/2}{n^2}$ (converges).
8. **False!** The harmonic series $a_n = \dfrac{1}{n}$ has $\dfrac{a_{n+1}}{a_n} = \dfrac{n}{n+1} < 1$ for all $n$, yet diverges. Requiring $\lim \dfrac{a_{n+1}}{a_n} = \rho < 1$ forces the ratio to stay bounded away from $1$ (below a fixed $q < 1$), whereas merely being $< 1$ allows the ratio to approach $1$ too fast for the terms to shrink exponentially.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading)* Is there a final sharp boundary between convergence and divergence? Examine the logarithmic scale of series:
{: start="9"}

   $$\sum \frac{1}{n}, \quad \sum \frac{1}{n\ln n}, \quad \sum \frac{1}{n\ln n \ln(\ln n)}, \quad \sum \frac{1}{n\ln n \ln(\ln n)\ln(\ln\ln n)}, \dots$$

   Using the integral test, show that every series in this chain **diverges** (ever more slowly), whereas raising the last factor in the denominator to the power $1 + \varepsilon$ (for any $\varepsilon > 0$) makes it **converge**! There is no "slowest divergent series" and no "slowest convergent series".
{: start="9"}

**Supplementary Exercises (Demidovich Style).**

10. Test convergence using limit comparison: $\displaystyle\sum_{n=1}^\infty \sin\frac{1}{n^2}$ and $\displaystyle\sum_{n=1}^\infty \frac{\sqrt{n+1}-\sqrt{n}}{n}$.
11. Test convergence using the Root Test: $\displaystyle\sum_{n=1}^\infty \left(\frac{n}{2n+1}\right)^n$ and $\displaystyle\sum_{n=1}^\infty \left(1+\frac{1}{n}\right)^{-n^2}$.
12. Test convergence of $\displaystyle\sum_{n=1}^\infty \frac{n!}{n^n}$ using the Ratio Test.
13. For which $p\in\mathbb{R}$ does $\displaystyle\sum_{n=3}^\infty \frac{1}{n\ln n(\ln\ln n)^p}$ converge?
14. Test convergence of $\displaystyle\sum_{n=1}^\infty \frac{1\cdot 3\cdot 5\cdots(2n-1)}{2\cdot 4\cdot 6\cdots(2n)}\cdot\frac{1}{2n+1}$.
15. Suppose $\sum a_n$ ($a_n>0$) converges. Prove that $\displaystyle\sum \frac{a_n}{1+a_n}$ and $\displaystyle\sum \frac{\sqrt{a_n}}{n}$ also converge.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints</summary>

10. (a) $\sin(1/n^2)\sim 1/n^2$, convergent. (b) $\dfrac{\sqrt{n+1}-\sqrt{n}}{n}=\dfrac{1}{n(\sqrt{n+1}+\sqrt{n})}\sim \dfrac{1}{2n^{3/2}}$, convergent.
11. (a) $\sqrt[n]{a_n}=\dfrac{n}{2n+1}\to \dfrac{1}{2}<1$, convergent. (b) $\sqrt[n]{a_n}=\left(1+\dfrac{1}{n}\right)^{-n}\to e^{-1}<1$, convergent.
12. $\dfrac{a_{n+1}}{a_n}=\left(\dfrac{n}{n+1}\right)^n \to \dfrac{1}{e} < 1$, so the series converges.
13. By the Integral Test with $u=\ln\ln x$, it converges if and only if $p>1$.
14. $\dfrac{a_n}{a_{n+1}}=\dfrac{(2n+2)(2n+3)}{(2n+1)^2}$, so $n\left(\dfrac{a_n}{a_{n+1}}-1\right)\to \dfrac{3}{2}>1$; by Raabe's test the series converges.
15. (a) $\dfrac{a_n}{1+a_n}\le a_n$, convergent. (b) $\dfrac{\sqrt{a_n}}{n}\le \dfrac{1}{2}\left(a_n+\dfrac{1}{n^2}\right)$; since both $\sum a_n$ and $\sum\dfrac{1}{n^2}$ converge, $\sum\dfrac{\sqrt{a_n}}{n}$ converges.
{: start="10"}

</details>

## Demidovich Corner: Raabe's Test When Ratio Test Gives $1$

When d'Alembert's ratio test is inconclusive ($\lim \dfrac{a_{n+1}}{a_n} = 1$), Demidovich (Ch. 8, Sec. 1) applies **Raabe's test**: compute $R = \lim_{n\to\infty} n\left(\dfrac{a_n}{a_{n+1}} - 1\right)$. The series **converges** if $R > 1$ and **diverges** if $R < 1$.

<div class="textbook-example" markdown="1">
**Demidovich Example.** Test the series $\sum_{n=1}^\infty \left(\dfrac{(2n-1)!!}{(2n)!!}\right)^2$.

Here $\dfrac{a_n}{a_{n+1}} = \left(\dfrac{2n+2}{2n+1}\right)^2 \to 1$ (ratio test is inconclusive). Raabe's limit gives:

$$R = \lim_{n\to\infty} n\left(\frac{4n^2 + 8n + 4}{4n^2 + 4n + 1} - 1\right) = \lim_{n\to\infty} \frac{n(4n + 3)}{4n^2 + 4n + 1} = 1.$$

By Wallis's product $a_n \sim \dfrac{1}{\pi n}$, so the series **diverges** by limit comparison with $\sum \dfrac{1}{n}$.
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Foundational principle:** A positive series ($a_n\ge 0$) converges if and only if its sequence of partial sums is bounded above.
- **Integral test & $p$-series:** $\sum f(n)$ and $\int_1^\infty f(x)\,dx$ behave alike; $\sum 1/n^p$ converges $\iff p>1$; the remainder $R_N$ is sandwiched between $\int_{N+1}^\infty f$ and $\int_N^\infty f$.
- **Comparison & limit comparison:** Match against a $p$-series (ratios, roots, $\ln$) or a geometric series.
- **Ratio (d'Alembert) & Root (Cauchy):** Measure exponential shrinkage ($\rho<1$ converges, $\rho>1$ diverges); inconclusive at $\rho=1$ (such as every $p$-series).
</div>
