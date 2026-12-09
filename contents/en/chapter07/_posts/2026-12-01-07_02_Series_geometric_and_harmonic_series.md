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

- define the sum of an infinite series through the limit of its sequence of partial sums;
- recognise and compute exact sums of geometric and telescoping series;
- use the necessary condition $a_n\to 0$ to detect divergent series quickly, and understand why the converse fails;
- prove that the harmonic series diverges (Oresme's grouping argument) and estimate its partial sums $S_N \approx \ln N$;
- compute the present value of an annuity, the discounted return in reinforcement learning, and the total distance of a bouncing ball.

</div>

## 1. Opening problem: Does adding infinitely many positive numbers always give infinity?

Consider three real-world situations:
1. **Physics:** A rubber ball is dropped from a height of $2\text{ m}$. Each time it hits the ground, it rebounds to $80\%$ of its previous height — theoretically, it bounces *infinitely many times*. Must the total distance travelled be infinite?
2. **Finance:** A scholarship fund promises to pay $10$ million VND at the end of every year *forever* (a perpetuity), at an annual discount rate of $8\%$. How much money must we place in the fund today to sustain that endless promise?
3. **Machine learning (Reinforcement Learning):** An agent receives a reward $r_k$ at each step $k$, with future rewards discounted by a factor $\gamma < 1$. Is the total discounted return $\sum_{k=0}^\infty \gamma^k r_k$ finite?

All three problems ask us to add **infinitely many** terms. Everyday intuition suggests that "adding positive numbers forever must grow to infinity." Yet reality is subtler: some infinite sums converge cleanly to a finite number, while others whose terms shrink very close to $0$ still grow without bound!

## 2. Geometric intuition: Halving a square vs. stacking blocks over a table edge

![Geometric vs harmonic series]({{ site.baseurl }}/img/chapter07/07_02_geometric_harmonic_series.svg)
*Geometric terms $(1/2)^{n-1}$ (blue) sum to $2$, whereas harmonic terms $1/n$ (red) decay too slowly and diverge.*

To see that remarkable boundary, picture two contrasting images:

1. **Halving the unit square (Geometric series):** Take a square sheet of paper of area $1$. Cut off half ($\tfrac{1}{2}$), then half of what remains ($\tfrac{1}{4}$), then $\tfrac{1}{8}, \tfrac{1}{16}, \dots$ Even after infinitely many cuts, all the pieces put together **never exceed the original sheet**:

   $$\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \dots = 1.$$

2. **Stacking blocks over a table edge (Harmonic series):** If you stack identical blocks of length $1$ so that the top block overhangs by $\tfrac{1}{2}$, the second by $\tfrac{1}{4}$, the third by $\tfrac{1}{6}$, ..., the $n$-th by $\tfrac{1}{2n}$, the total overhang past the table edge is $\tfrac{1}{2}\left(1 + \tfrac{1}{2} + \tfrac{1}{3} + \dots + \tfrac{1}{n}\right)$. Astonishingly, this overhang has **no upper bound**: given enough blocks, you can make the stack reach as far out as you like!
{: start="2"}

The difference lies in how finite sums accumulate: we never "add infinitely many numbers at once," but rather track the **sequence of partial sums** $S_1, S_2, S_3, \dots$ as we add one term at a time.

## 3. Pattern discovery: Numerical experiment with two classical series

<div class="textbook-example" markdown="1">
**Experiment 1.** Compare the partial sums $S_N = \sum_{n=1}^N a_n$ of two series whose terms both tend to $0$:
- Series A (geometric): $a_n = \left(\dfrac{1}{2}\right)^n$
- Series B (harmonic): $a_n = \dfrac{1}{n}$

| Terms summed $N$ | $1$ | $5$ | $10$ | $100$ | $1000$ | $10^6$ |
|---|---|---|---|---|---|---|
| Partial sum Series A | $0.5000$ | $0.9688$ | $0.9990$ | $1 - 2^{-100}$ | $\approx 1$ | $\approx 1$ |
| Partial sum Series B | $1.0000$ | $2.2833$ | $2.9290$ | $5.1874$ | $7.4855$ | $14.3927$ |

Answer the following $4$ exploratory questions from the table above:
1. Why does Series A practically "freeze" at $1$ by $N = 10$, while Series B keeps creeping upward?
2. From $N = 10$ to $N = 100$ (multiplying the number of terms by $10$), how much does the partial sum of Series B increase? How much from $N = 100$ to $N = 1000$?
3. What function is suggested by adding a fixed amount every time $N$ is multiplied by $10$?
4. If the general term satisfies $a_n \to 0$, can we immediately conclude that the series converges?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. The terms of Series A decay exponentially ($2^{-n}$), leaving a negligible tail. The terms $\tfrac{1}{n}$ of Series B decay too slowly, so the tail still accumulates significantly.
2. From $10 \to 100$: increase is $5.1874 - 2.9290 \approx 2.258$. From $100 \to 1000$: increase is $7.4855 - 5.1874 \approx 2.298$. Notice that $\ln(10) \approx 2.3026$!
3. Additive growth under multiplication of $N$ is the hallmark of the **natural logarithm** $\ln N$. In fact $S_N \approx \ln N + 0.5772$, which grows to $\infty$ (albeit very slowly).
4. **No!** $a_n \to 0$ is only a *necessary* condition, never a *sufficient* one.

</details>
</div>

## 4. Formal definitions and theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Series and partial sums).** For a sequence $(a_n)$, the **$N$-th partial sum** is $S_N=a_1+a_2+\dots+a_N$. The series $\sum_{n=1}^\infty a_n$ **converges** with sum $S$ if $S_N\to S$; otherwise it **diverges**.
</div>

If $\sum a_n=A$ and $\sum b_n=B$ converge, then $\sum(\alpha a_n+\beta b_n)=\alpha A+\beta B$ (by the limit laws for partial sums). Moreover, removing or adding finitely many initial terms does not change whether a series converges (though it may change the sum).

Two basic families whose sums can be found explicitly by algebra are **geometric series** and **telescoping series**:

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Geometric series).** For $a\ne 0$, the series $\sum_{n=0}^\infty ar^n$ converges if and only if $\lvert r\rvert < 1$, and then:

$$\sum_{n=0}^\infty ar^n=\frac{a}{1-r}.$$

</div>

When faced with any series, the first and cheapest check is whether its general term tends to $0$:

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Term test / Necessary condition).** If $\sum a_n$ converges, then $\lim_{n\to\infty} a_n = 0$. Equivalently (contrapositive): if $a_n\not\to 0$, the series **diverges**.
</div>

However, the most famous boundary example shows that $a_n \to 0$ is not enough:

<div class="textbook-theorem" markdown="1">
**Theorem 3 (The harmonic series diverges).** $\displaystyle\sum_{n=1}^\infty\frac{1}{n}=\infty$, even though $\dfrac{1}{n}\to 0$.
</div>

## 5. Proof and mathematical essence: Why does it work?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1 (Geometric series).** For $r\ne 1$: write $S_N=a+ar+\dots+ar^N$ and multiply by $r$: $rS_N=ar+\dots+ar^{N+1}$. Subtracting cancels all middle terms:

$$(1-r)S_N=a(1-r^{N+1}) \implies S_N=a\,\frac{1-r^{N+1}}{1-r}.$$

When $\lvert r\rvert < 1$, $r^{N+1}\to 0$ so $S_N\to\dfrac{a}{1-r}$. When $\lvert r\rvert \ge 1$, the term $ar^N$ does not tend to $0$, so the series diverges by Theorem 2.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2 (Term test).** If $S_N \to S$ (finite), then $S_{N-1} \to S$. Hence $a_N = S_N - S_{N-1} \to S - S = 0$.
</div>

**Why can a series with $a_n \to 0$ still diverge?** Theorem 2 only says that $a_n$ must shrink toward $0$ so that partial sums stop taking big jumps. But if the step sizes shrink *too slowly*, adding infinitely many small steps can still push the sum past every bound! Nicole Oresme's classic grouping proof makes this transparent:

<div class="textbook-proof" markdown="1">
**Proof of Theorem 3 (Oresme, 14th century).** Group the terms of the harmonic series into blocks of lengths $1, 1, 2, 4, 8, \dots$ (powers of $2$):

$$1+\frac{1}{2}+\left(\frac{1}{3}+\frac{1}{4}\right)+\left(\frac{1}{5}+\frac{1}{6}+\frac{1}{7}+\frac{1}{8}\right)+\dots \ge 1+\frac{1}{2}+\frac{2}{4}+\frac{4}{8}+\dots$$

Each block $\left(\tfrac{1}{2^{k-1}+1}+\dots+\tfrac{1}{2^k}\right)$ has $2^{k-1}$ terms, each $\ge \tfrac{1}{2^k}$, so the block sum is always $\ge 2^{k-1}\cdot\tfrac{1}{2^k} = \tfrac{1}{2}$. Therefore:

$$S_{2^k} \ge 1 + \frac{k}{2} \to \infty.$$

The partial sums $(S_N)$ increase and are unbounded above, so $S_N \to \infty$.
</div>

The harmonic series diverges extremely slowly: $S_N\approx\ln N+0.5772$ (the Euler–Mascheroni constant; lesson 07_03 explains where $\ln N$ comes from). One million terms give only $S_{10^6}\approx 14.39$.

<div class="textbook-example" markdown="1">
**Example 1 (Geometric & telescoping series).**

- **Repeating decimals:** $0.999\ldots=\dfrac{9}{10}+\dfrac{9}{100}+\dots=\dfrac{9/10}{1-1/10}=1$. Not "approximately $1$", but literally equal to $1$ by the limit of partial sums!
- **Telescoping series:** Evaluate $\sum_{n=1}^\infty\dfrac{1}{n(n+1)}$. Decompose $\dfrac{1}{n(n+1)}=\dfrac{1}{n}-\dfrac{1}{n+1}$; adjacent terms cancel in pairs:

  $$S_N = \left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \dots + \left(\frac{1}{N} - \frac{1}{N+1}\right) = 1 - \frac{1}{N+1} \to 1.$$

</div>

## Short video

{% include reel.html src="harmonic-stacking.mp4" caption="Stacking blocks over a table edge: the overhang is half the harmonic sum and grows without bound; the comparison with ∫ dx/x and Euler's constant 0.5772, the series 1/n² converging to π²/6, the alternating series converging to ln 2, dropping every number containing the digit 9 making it converge (≈ 22.92), and keeping only primes 1/p still diverging like ln(ln n) (silent video, about 3 minutes 5 seconds)." %}

## 6. Applications

From the geometric series formula $\sum_{n=0}^\infty ar^n = \dfrac{a}{1-r}$, a wide range of real problems involving discounting and proportional decay can be solved cleanly.

### Group A – Economics and Machine Learning (Discounting over time)

- **Economics: Annuities and perpetuities.** You receive $P$ at the end of each year for $n$ years, with annual interest rate $i$. The present value is a finite geometric sum with ratio $r = \tfrac{1}{1+i}$:

  $$PV=\sum_{k=1}^n\frac{P}{(1+i)^k}=P\,\frac{1-(1+i)^{-n}}{i}.$$

  With $P=10$ million, $i=8\%$, $n=10$: $PV\approx 67.10$ million. As $n\to\infty$ (the perpetuity in the opening problem): $PV=\tfrac{P}{i}=\tfrac{10}{0.08}=125$ million VND.
- **Machine learning: Discounting in reinforcement learning.** The discounted return is $G=\sum_{k=0}^\infty\gamma^k r_k$. If every $\lvert r_k\rvert\le R$ and $0\le\gamma<1$, then $\lvert G\rvert\le\dfrac{R}{1-\gamma}$. With $\gamma=0.9$ and reward $1$ at every step, $G=10$: $\tfrac{1}{1-\gamma}$ is often called the agent's "effective horizon".

### Group B – Computer Science and Physics (Proportional decay)

- **Computer science: Divide-and-conquer algorithms.** If each level of recursion operates on half the data of the previous level (for example, quickselect for the median in the average/good case), the total work is $n+\tfrac{n}{2}+\tfrac{n}{4}+\dots\le 2n$: linear time $O(n)$, rather than $O(n\log n)$.
- **Physics: A bouncing ball.** Returning to the opening problem: a ball dropped from $2\text{ m}$ rebounds to $80\%$ of its previous height each time. Aside from the initial $2\text{ m}$ drop, every bounce travels both up and down, so the total distance is:

  $$S = 2 + 2\sum_{k=1}^\infty 2\cdot 0.8^k = 2 + 2\cdot\frac{1.6}{1 - 0.8} = 18\text{ m}.$$

  Infinitely many bounces, yet a total distance of exactly $18\text{ m}$!

## 7. Exercises and extensions

The exercises are organised into **5 tiers of mathematical proficiency**, followed by supplementary Demidovich-style problems.

**Tier 1 – Computational.**

1. Compute $\sum_{n=0}^\infty\left(\tfrac{2}{3}\right)^n$ and $\sum_{n=1}^\infty 3\left(-\tfrac{1}{2}\right)^n$.
2. Write $0.272727\ldots$ as a reduced fraction.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $\dfrac{1}{1-2/3} = 3$; $3\cdot\dfrac{-1/2}{1+1/2}=-1$.
2. $\dfrac{27}{100}\cdot\dfrac{1}{1-1/100}=\dfrac{27}{99}=\dfrac{3}{11}$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\sum_{n=1}^\infty\dfrac{1}{n^2+3n+2}$.
4. Show that $\sum\dfrac{n}{n+1}$ and $\sum\ln\left(1+\dfrac{1}{n}\right)$ diverge.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $\dfrac{1}{(n+1)(n+2)}=\dfrac{1}{n+1}-\dfrac{1}{n+2}$ telescopes: $S_N = \dfrac{1}{2} - \dfrac{1}{N+2} \to \dfrac{1}{2}$.
4. For $\sum\tfrac{n}{n+1}$: $\tfrac{n}{n+1}\to 1\ne 0$, so it diverges by the term test. For the second series: even though $a_n = \ln(1+\tfrac{1}{n}) \to 0$, the partial sums telescope: $S_N=\sum_{n=1}^N \bigl(\ln(n+1)-\ln n\bigr) = \ln(N+1)\to\infty$, so it diverges.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. A geometric random variable $X$ (the number of trials until the first success, with success probability $p\in(0,1]$) has $P(X=k)=p(1-p)^{k-1}$. Show that the probabilities sum to $1$ and the expectation is $E[X]=\sum_{k\ge 1}kp(1-p)^{k-1}=\dfrac{1}{p}$.
6. For $\lvert x\rvert < 1$, compute $\sum_{k=1}^\infty kx^k$, and deduce $\sum_{k\ge 1}\dfrac{k}{2^k}$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. The probabilities form a geometric series with ratio $q=1-p$: $\sum_{k\ge 1}pq^{k-1}=\dfrac{p}{1-q}=1$. With $T=\sum_{k\ge 1} kq^{k-1}$, $T-qT=\sum_{k\ge 0}q^k=\tfrac{1}{1-q}$, so $T=\tfrac{1}{(1-q)^2}=\tfrac{1}{p^2}$ and $E[X]=pT=\tfrac{1}{p}$.
6. The same multiply-by-$x$-and-subtract trick gives $\sum_{k=1}^\infty kx^k=\dfrac{x}{(1-x)^2}$. Substituting $x=\tfrac{1}{2}$ yields $2$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Rate of decay)* A student writes: "Since $\lim_{n\to\infty}\dfrac{1}{\sqrt{n}} = 0$, the series $\sum_{n=1}^\infty \dfrac{1}{\sqrt{n}}$ converges." Identify the logical flaw in this argument and prove that the series actually diverges (hint: compare with the harmonic series).
8. *(Critical thinking)* Consider $\sum_{n=1}^\infty \dfrac{1}{1000n}$. Since the factor $1/1000$ is so small, are its partial sums bounded? Roughly how many terms are needed for the partial sum to exceed $10$ (estimate using $S_N \approx \ln N$)?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. The flaw is confusing a *necessary* condition ($a_n \to 0$) with a *sufficient* one. Moreover, $\dfrac{1}{\sqrt{n}} \ge \dfrac{1}{n}$ for all $n \ge 1$, so the partial sums of $\sum \dfrac{1}{\sqrt{n}}$ exceed those of the harmonic series and tend to $\infty$.
8. Not bounded! Multiplying by a nonzero constant ($\tfrac{1}{1000}$) does not alter divergence. To have $\tfrac{1}{1000} H_N > 10 \iff H_N > 10000 \iff \ln N \approx 10000$, we need roughly $N \approx e^{10000}$ terms — far more than the number of atoms in the observable universe, yet mathematically the series still diverges to $\infty$!
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading)* Look up the **Kempner series**: if you take the harmonic series $\sum \tfrac{1}{n}$ and **delete every term whose denominator contains the digit $9$** (such as $\tfrac{1}{9}, \tfrac{1}{19}, \tfrac{1}{90}, \dots$), the remaining series surprisingly **converges** to about $22.92$! Explain why deleting a single digit is enough to reverse convergence completely (hint: count how many $k$-digit integers contain no $9$: there are $8 \cdot 9^{k-1}$ of them, and each reciprocal is $\le 10^{-(k-1)}$).
{: start="9"}

**Supplementary Exercises (Demidovich Style).**

10. Evaluate the telescoping series $\displaystyle\sum_{n=1}^\infty \frac{1}{n(n+1)(n+2)}$.
11. Evaluate $\displaystyle\sum_{n=1}^\infty \frac{2^n + 3^n}{6^n}$ and $\displaystyle\sum_{n=1}^\infty \arctan\frac{1}{n^2+n+1}$.
12. Test for convergence: $\displaystyle\sum_{n=1}^\infty \frac{\sqrt{n+1}-\sqrt{n}}{\sqrt{n}}$ and $\displaystyle\sum_{n=1}^\infty \left(\sqrt{n+1}-\sqrt{n}\right)$.
13. A ball is dropped from $10\text{ m}$ and rebounds to $\dfrac{3}{4}$ of its previous height on each bounce. Find the total distance travelled until it comes to rest.
14. (Olivier's theorem) Prove that if $\sum a_n$ converges with $a_n\ge 0$ decreasing, then $\displaystyle\lim_{n\to\infty} n a_n = 0$.
15. Prove that the generalised harmonic series $\displaystyle\sum_{n=1}^\infty \frac{1}{an+b}$ ($a>0$, $b\ge 0$) diverges by comparison with $\sum \dfrac{1}{n}$.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints</summary>

10. $\dfrac{1}{n(n+1)(n+2)}=\dfrac{1}{2}\left(\dfrac{1}{n(n+1)}-\dfrac{1}{(n+1)(n+2)}\right)$, so $S_N=\dfrac{1}{2}\left(\dfrac{1}{2}-\dfrac{1}{(N+1)(N+2)}\right)\to \dfrac{1}{4}$.
11. (a) Split into $\sum(1/3)^n + \sum(1/2)^n = \dfrac{1}{2}+1=\dfrac{3}{2}$. (b) Use $\arctan\dfrac{1}{n^2+n+1}=\arctan(n+1)-\arctan n$: $S_N=\arctan(N+1)-\dfrac{\pi}{4}\to \dfrac{\pi}{4}$.
12. (a) $\dfrac{\sqrt{n+1}-\sqrt{n}}{\sqrt{n}}=\dfrac{1}{\sqrt{n}(\sqrt{n+1}+\sqrt{n})} \ge \dfrac{1}{2(n+1)}$, divergent. (b) $S_N=\sqrt{N+1}-1\to\infty$, divergent even though $a_n\to 0$.
13. $S = 10 + 2\cdot 10\sum_{k=1}^\infty \left(\dfrac{3}{4}\right)^k = 10 + 20\cdot 3 = 70\text{ m}$.
14. Since $\sum a_n$ converges, $S_{2n}-S_n = a_{n+1}+\dots+a_{2n}\to 0$. Monotonicity gives $S_{2n}-S_n \ge n a_{2n}\ge 0$, so $2n a_{2n}\to 0$ (and similarly $(2n+1)a_{2n+1}\to 0$).
15. For $n\ge 1$, $\dfrac{1}{an+b}\ge \dfrac{1}{(a+b)n}$, so the series diverges by comparison with the harmonic series.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Essence of a series:** $\sum a_n$ is the limit of the sequence of partial sums $S_N = a_1 + \dots + a_N$, not an instantaneous sum of infinitely many numbers.
- **Two directly summable families:** Geometric series $\sum_{n\ge 0}ar^n=\tfrac{a}{1-r}$ for $\lvert r\rvert<1$ (divergent for $\lvert r\rvert\ge 1$); telescoping series write $a_n=b_n-b_{n+1}$ so $S_N=b_1-b_{N+1}$.
- **Pitfall to avoid:** $a_n \to 0$ is only a *necessary* condition (if $a_n\not\to 0$, the series diverges immediately), not a *sufficient* one: the harmonic series $\sum \tfrac{1}{n}$ diverges with $S_N \approx \ln N$.
- **Applications:** Annuities/perpetuities, discounted rewards in reinforcement learning, divide-and-conquer algorithms, and bouncing balls all reduce to geometric series.
</div>
