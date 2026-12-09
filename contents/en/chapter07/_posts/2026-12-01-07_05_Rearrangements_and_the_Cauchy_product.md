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

- see why infinite addition is not automatically commutative: rearranging terms can change the sum of a conditionally convergent series;
- understand the intuition and greedy algorithm behind Riemann's rearrangement theorem;
- prove that the sum of an absolutely convergent series is invariant under any rearrangement (Dirichlet's theorem);
- multiply two series using the Cauchy product, know when it converges to the product (Mertens' theorem), and see a counterexample without absolute convergence.

</div>

## 1. Opening problem: Is infinite addition commutative?

For any finite sum, we take $a + b = b + a$ for granted: changing the order of addition never changes the result. Now consider two situations in modern computing and analysis:
1. **Parallel summation on a GPU:** When thousands of threads sum an infinite (or huge) series using different grouping orders, will the result always converge to the same value?
2. **Multiplying two infinite series:** We want to multiply two series expansions $\left(\sum_{n=0}^\infty a_n\right)\left(\sum_{n=0}^\infty b_n\right)$ just like two polynomials — expanding all products $a_i b_j$ and grouping along diagonals $i + j = n$. Will the new sum equal the product $AB$ of the original sums?

One of the most startling discoveries of 19th-century analysis is that **commutativity can collapse completely for infinite series**, unless the series converges *absolutely*!

## 2. Geometric intuition: Two infinite warehouses

![Rearrangement of conditionally convergent series]({{ site.baseurl }}/img/chapter07/07_05_rearrangement_cauchy.svg)
*Reordering a conditionally convergent series (two positive terms per negative) shifts its sum from $\ln 2$ to $\frac{3}{2}\ln 2$.*

Why can merely reordering terms alter a sum? Picture a conditionally convergent series like $1 - \tfrac{1}{2} + \tfrac{1}{3} - \tfrac{1}{4} + \cdots$ as **two warehouses of terms**:
- **The positive warehouse** contains $1, \tfrac{1}{3}, \tfrac{1}{5}, \tfrac{1}{7}, \dots$ (whose sum is $+\infty$!).
- **The negative warehouse** contains $-\tfrac{1}{2}, -\tfrac{1}{4}, -\tfrac{1}{6}, -\tfrac{1}{8}, \dots$ (whose sum is $-\infty$!).

Both warehouses hold an infinite supply, yet individual bricks in each warehouse shrink toward $0$. You can therefore act as a "greedy controller": to steer the running sum to any target $L$ you wish (say $L = 1.5$, $L = -100$, or even $+\infty$), simply draw from the positive warehouse until you just cross above $L$, then draw from the negative warehouse until you just dip below $L$, and repeat forever!

By contrast, for an **absolutely convergent** series ($\sum \lvert a_n\rvert < \infty$), both warehouses are **finite**: past some index $N$, the entire remaining tail cannot shift the sum by more than $\varepsilon$, no matter how you scramble the order!

## 3. Pattern discovery: The "1 positive – 2 negative" experiment

<div class="textbook-example" markdown="1">
**Experiment 1.** We know the original alternating harmonic series has sum $S = 1 - \tfrac{1}{2} + \tfrac{1}{3} - \tfrac{1}{4} + \cdots = \ln 2 \approx 0.693147$. Now, without adding or removing a single term, we merely **reorder** them: take $1$ positive term followed by $2$ negative terms:

$$\left(1-\frac{1}{2}\right)-\frac{1}{4}+\left(\frac{1}{3}-\frac{1}{6}\right)-\frac{1}{8}+\left(\frac{1}{5}-\frac{1}{10}\right)-\frac{1}{12}+\cdots$$

Let $T_k$ be the sum after $k$ groups (each group has $3$ terms: $1$ positive and $2$ negative):

| Groups $k$ | $1$ | $2$ | $5$ | $10$ | $100$ | $200\,000$ |
|---|---|---|---|---|---|---|
| Sum $T_k$ | $0.25000$ | $0.29167$ | $0.32826$ | $0.33725$ | $0.34574$ | $0.346573$ |

Answer the following $4$ exploratory questions from the experiment above:
1. Simplify the bracketed expression $\left(\dfrac{1}{2k-1} - \dfrac{1}{2(2k-1)}\right)$ and pair it with $-\dfrac{1}{4k}$: what multiple of the original series is the new series?
2. What fraction of $\ln 2 \approx 0.693147$ is the value $0.346573$?
3. Was any term of the original series omitted or repeated in this new ordering?
4. If we replaced the series with the absolutely convergent series $1 - \dfrac{1}{4} + \dfrac{1}{9} - \dfrac{1}{16} + \cdots$, could the "1 positive – 2 negative" trick change its sum?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. Each bracket simplifies to $\dfrac{1}{2(2k-1)}$, so the new series is:

   $$\frac{1}{2} - \frac{1}{4} + \frac{1}{6} - \frac{1}{8} + \cdots = \frac{1}{2}\left(1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots\right) = \frac{1}{2}\ln 2.$$

2. Exactly **half** of the original sum ($\tfrac{1}{2}\ln 2 \approx 0.346574$).
3. No term is omitted or repeated! Every positive term $\tfrac{1}{2k-1}$ appears once, and every negative term $-\tfrac{1}{2m}$ appears once (in the first or second negative slot of its group).
4. **No!** Because $1 + \tfrac{1}{4} + \tfrac{1}{9} + \cdots < \infty$, the sum after any rearrangement stays strictly unchanged (Dirichlet's theorem).
{: start="2"}

</details>
</div>

## 4. Formal definitions and theorems

### Rearrangements: Riemann and Dirichlet

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Riemann's rearrangement theorem).** If $\sum a_n$ **converges conditionally**, then for every $L$ (including any finite real number as well as $+\infty$ or $-\infty$), there exists a rearrangement of its terms that converges (or diverges to $\pm\infty$) to $L$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Dirichlet).** If $\sum a_n$ **converges absolutely**, then every rearrangement of its terms converges absolutely and has the **same sum**.
</div>

### The Cauchy product of two series

To multiply two series $\sum_{n\ge 0} a_n$ and $\sum_{n\ge 0} b_n$, collect products $a_k b_{n-k}$ with the same index sum $n$, just as when multiplying polynomials:

<div class="textbook-definition" markdown="1">
**Definition 1 (Cauchy product).** The **Cauchy product** of $\sum_{n\ge 0}a_n$ and $\sum_{n\ge 0}b_n$ is the series $\sum_{n\ge 0}c_n$ with general term:

$$c_n = \sum_{k=0}^n a_k b_{n-k} = a_0 b_n + a_1 b_{n-1} + \dots + a_n b_0.$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Mertens).** If $\sum_{n=0}^\infty a_n = A$ **converges absolutely** and $\sum_{n=0}^\infty b_n = B$ converges (possibly only conditionally), then the Cauchy product $\sum_{n=0}^\infty c_n$ converges with sum $AB$. (If both converge absolutely, so does the Cauchy product.)
</div>

## 5. Proof and mathematical essence: Why does it work?

<div class="textbook-proof" markdown="1">
**Proof sketch of Theorem 1 (Riemann).** Split the terms into positive terms $p_1, p_2, \dots$ and negative terms $-q_1, -q_2, \dots$ (with $p_k, q_k > 0$). Because $\sum a_n$ converges while $\sum\lvert a_n\rvert =\infty$, both $\sum p_k$ and $\sum q_k$ must **diverge** to $+\infty$ (if either converged, their finite difference would force the other to converge, making $\sum\lvert a_n\rvert$ converge — a contradiction!), and $p_k, q_k \to 0$.

Apply the greedy algorithm for a finite target $L$:
1. Add positive terms $p_k$ one by one until the partial sum first exceeds $L$; stop.
2. Add negative terms $-q_k$ one by one until the partial sum first drops below $L$; stop.
3. Repeat these two steps forever.

Since $\sum p_k = \infty$ and $\sum q_k = \infty$, the process never gets stuck. At each turn, the partial sum lies within the last term added of $L$; since $p_k, q_k \to 0$, the partial sums converge to $L$!
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Reaching $L = 1.5$ from the alternating harmonic series).** Apply the greedy algorithm to $1-\tfrac{1}{2}+\tfrac{1}{3}-\cdots$ with target $L=1.5$:

- Take positives: $1+\tfrac{1}{3}+\tfrac{1}{5}=1.5333>1.5$; stop.
- Take negatives: $-\tfrac{1}{2}$ gives $1.0333<1.5$; stop.
- Take positives: $+\tfrac{1}{7}+\tfrac{1}{9}+\tfrac{1}{11}+\tfrac{1}{13}+\tfrac{1}{15}$ gives $1.5218>1.5$; stop.
- Take negatives: $-\tfrac{1}{4}$ gives $1.2718<1.5$; and so on.

The oscillations around $1.5$ shrink to $0$.
</div>

{% include interactive-frame.html path="interactives/chapter07/rearrangement-en.html" title="Rearranging to reach a sum L" description="Choose L; the greedy rearrangement drives the partial sums to L." height="700px" %}

{% include reel.html src="riemann-rearrangement.mp4" caption="Rearranging the alternating harmonic series: partial sums jump back and forth around the target L; change L and the same terms converge to a different number; the pattern of p positive and q negative terms giving ln 2 + ½ ln(p/q), partial sums climbing to infinity, why the positive and negative parts both diverge, and the absolutely convergent series 1 − 1/4 + 1/9 − … whose sum does not change (silent video, about 3 minutes 30 seconds)." %}

<div class="textbook-proof" markdown="1">
**Proof sketch of Theorem 2 (Dirichlet).** Let $\sum_{n=1}^\infty a_n = S$ (converging absolutely) and let $(a_{\sigma(n)})$ be any rearrangement. Given $\varepsilon>0$, choose $N$ large enough that the tail satisfies $\sum_{n>N}\lvert a_n\rvert < \varepsilon$. Because $\sigma$ is a bijection, for $M$ sufficiently large the partial sum $\tilde{S}_M$ of the rearranged series contains all of $a_1, \dots, a_N$. Then $\tilde{S}_M - S_N$ consists solely of terms with original index $> N$, so:

$$\lvert \tilde{S}_M - S_N\rvert \le \sum_{n>N}\lvert a_n\rvert < \varepsilon.$$

Since $S_N$ is also arbitrarily close to $S$ for large $N$, it follows that $\tilde{S}_M \to S$.
</div>

**Essence of the Cauchy product and the role of absolute convergence:**
Why does Mertens' theorem still require at least *one* series to converge absolutely? In the infinite grid of products $a_i b_j$, ordinary multiplication $\left(\sum_{i=0}^N a_i\right)\left(\sum_{j=0}^N b_j\right)$ sums over **squares** $[0, N]\times[0, N]$, whereas the Cauchy product $\sum_{n=0}^N c_n$ sums over **triangles** $i+j \le N$. Passing from squares to triangles is a *rearrangement / regrouping* of the terms $a_i b_j$ — without absolute convergence, the difference between the square and the triangle need not tend to $0$ (see Example 4 below)!

<div class="textbook-example" markdown="1">
**Example 2 (Squaring the geometric series).** For $\lvert x\rvert < 1$, square $\sum_{n\ge 0} x^n = \dfrac{1}{1-x}$ (which converges absolutely). The Cauchy product has $c_n=\sum_{k=0}^n x^k x^{n-k}=(n+1)x^n$, so by Mertens' theorem:

$$\sum_{n=0}^\infty (n+1)x^n = \frac{1}{(1-x)^2}.$$

At $x=\tfrac{1}{2}$, we get $\sum_{n=0}^\infty (n+1)2^{-n}=4$, completely consistent with $\sum_{k=1}^\infty k 2^{-k}=2$ in lesson 07_02 (since $\sum_{n=0}^\infty 2^{-n} = 2$).
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Exponent law $e^a e^b = e^{a+b}$).** Let $E(a)=\sum_{n=0}^\infty \tfrac{a^n}{n!}$ (chapter 8 shows $E(a)=e^a$). By the ratio test, this series converges absolutely for every $a\in\mathbb{R}$. By the binomial theorem, the Cauchy product of $E(a)$ and $E(b)$ has coefficients:

$$c_n = \sum_{k=0}^n \frac{a^k}{k!}\frac{b^{n-k}}{(n-k)!} = \frac{1}{n!}\sum_{k=0}^n \binom{n}{k} a^k b^{n-k} = \frac{(a+b)^n}{n!}.$$

Hence $E(a)E(b)=E(a+b)$: the algebraic law $e^a e^b = e^{a+b}$ follows directly from the Cauchy product!
</div>

<div class="textbook-example" markdown="1">
**Example 4 (Counterexample without absolute convergence).** Take two identical series $a_n=b_n=\dfrac{(-1)^n}{\sqrt{n+1}}$ ($n\ge 0$). Both converge by the Leibniz test, yet only **conditionally**. Their Cauchy product has coefficients:

$$c_n = (-1)^n \sum_{k=0}^n \frac{1}{\sqrt{(k+1)(n-k+1)}}.$$

By AM–GM, $\sqrt{(k+1)(n-k+1)}\le \dfrac{(k+1)+(n-k+1)}{2}=\dfrac{n+2}{2}$, so each term in the sum is $\ge \dfrac{2}{n+2}$. With $n+1$ terms:

$$\lvert c_n\rvert \ge \frac{2(n+1)}{n+2} \to 2 \ne 0.$$

The general term does not tend to $0$: the Cauchy product **diverges** even though both factor series converge!
</div>

## 6. Applications

### Group A – Probability and Statistics (Discrete convolution)

- **Sum of two independent random variables:** If $X, Y$ are independent non-negative integer-valued random variables, the probability that $X+Y$ equals $n$ is:

  $$P(X+Y=n) = \sum_{k=0}^n P(X=k)\,P(Y=n-k).$$

  This is precisely the Cauchy product (discrete **convolution**) of the probability series $\sum P(X=k)$ and $\sum P(Y=m)$ (both converge absolutely since terms are non-negative and sum to $1$). For instance, if $X\sim\text{Poisson}(\lambda)$ and $Y\sim\text{Poisson}(\mu)$, the same calculation as Example 3 shows $X+Y\sim\text{Poisson}(\lambda+\mu)$.

### Group B – Computational Science (Parallel summation)

- **Numerical stability on GPUs and distributed computing:** When a GPU or distributed system sums millions of numbers in a binary-tree order that varies across execution threads, even finite sums can differ slightly due to floating-point rounding. For infinite approximations involving conditionally convergent series, changing the summation order can ruin the result altogether; in numerical practice, engineers therefore reformulate problems (such as Ewald summation or term grouping) into **absolutely convergent** series before parallelising.

## 7. Exercises and extensions

The exercises are organised into **5 tiers of mathematical proficiency**, followed by the **Demidovich Problem Set (Chapter 7)**.

**Tier 1 – Computational.**

1. Compute the Cauchy product of $\sum_{n\ge 0} x^n$ and $\sum_{n\ge 0}(-1)^n x^n$ for $\lvert x\rvert < 1$, and verify that it matches $\dfrac{1}{1-x^2}$.
2. Using Riemann's algorithm, write the first $6$ terms of a rearrangement of $1-\tfrac{1}{2}+\tfrac{1}{3}-\cdots$ converging to $L = 0$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $c_n=x^n\sum_{k=0}^n(-1)^k$, which is $x^n$ for even $n$ and $0$ for odd $n$: $\sum_{m\ge 0} x^{2m}=\dfrac{1}{1-x^2}$.
2. $1$ (above $0$); $-\tfrac{1}{2}, -\tfrac{1}{4}, -\tfrac{1}{6}, -\tfrac{1}{8}$ (partial sums $0.5,\ 0.25,\ 0.0833,\ -0.0417$, stopping once below $0$); $+\tfrac{1}{3}$ ($0.2917$). The first six terms: $1,\ -\tfrac{1}{2},\ -\tfrac{1}{4},\ -\tfrac{1}{6},\ -\tfrac{1}{8},\ \tfrac{1}{3}$.

</details>

**Tier 2 – Conceptual.**

3. Show that rearranging a convergent positive series does not change its sum.
4. Square the series $\sum_{n\ge 0}\dfrac{x^n}{n!}$ via the Cauchy product and check that the result equals $\sum_{n\ge 0}\dfrac{(2x)^n}{n!}$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. A convergent positive series converges absolutely ($\lvert a_n\rvert = a_n$); apply Theorem 2 (Dirichlet) directly.
4. $c_n=\dfrac{x^n}{n!}\sum_{k=0}^n\binom{n}{k}=\dfrac{x^n 2^n}{n!}=\dfrac{(2x)^n}{n!}$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Rearrange $1-\tfrac{1}{2}+\tfrac{1}{3}-\cdots$ as "two positive terms then one negative": $1+\tfrac{1}{3}-\tfrac{1}{2}+\tfrac{1}{5}+\tfrac{1}{7}-\tfrac{1}{4}+\cdots$. Using the harmonic asymptotic $H_n = \sum_{k\le n}\tfrac{1}{k}=\ln n+\gamma+o(1)$, prove that the new sum is $\tfrac{3}{2}\ln 2$.
6. In the proof of Theorem 1 (Riemann), explain rigorously why both $\sum p_k$ and $\sum q_k$ must diverge.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. After $n$ blocks, the partial sum is $\sum_{k=1}^{2n}\tfrac{1}{2k-1}-\sum_{k=1}^n\tfrac{1}{2k}=\left(H_{4n}-\tfrac{1}{2}H_{2n}\right)-\tfrac{1}{2}H_n$. Substituting $H_m = \ln m + \gamma + o(1)$, the $\gamma$ constants cancel: $\ln(4n) - \tfrac{1}{2}\ln(2n) - \tfrac{1}{2}\ln n + o(1) = \ln 4 - \tfrac{1}{2}\ln 2 = \tfrac{3}{2}\ln 2$.
6. Let $P_N, Q_N$ be the sums of the positive parts and magnitudes of the negative parts among the first $N$ terms: $\sum_{n\le N}a_n=P_N-Q_N$ and $\sum_{n\le N}\lvert a_n\rvert =P_N+Q_N$. If either $\sum p_k$ or $\sum q_k$ converged, the convergence of $P_N - Q_N$ would force the other to converge too, making $\sum\lvert a_n\rvert$ converge — contradicting conditional convergence.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Comparative)* Compare the $3$ cases when taking the Cauchy product of two convergent series $\sum a_n = A$ and $\sum b_n = B$: (i) both conditionally convergent; (ii) one absolutely convergent, one conditionally convergent; (iii) both absolutely convergent. How do convergence and the value of the Cauchy product differ in each case?
8. *(Critical thinking)* For the alternating harmonic series $1 - \tfrac{1}{2} + \tfrac{1}{3} - \tfrac{1}{4} + \cdots$, suppose we only **swap each adjacent pair** (giving $-\tfrac{1}{2} + 1 - \tfrac{1}{4} + \tfrac{1}{3} - \cdots$). Does the sum change? Why or why not? (Hint: compare the $2m$-th partial sums before and after swapping.)
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. (i) The Cauchy product can diverge (Example 4); (ii) By Mertens' theorem, the Cauchy product converges to $AB$ (though possibly only conditionally); (iii) The Cauchy product converges absolutely to $AB$.
8. **Unchanged!** For every $m$, the even partial sums $S_{2m}$ of both series are identical (only the order inside each finite pair of $2$ terms changed), while odd partial sums differ by only $a_{2m+1}$ or $a_{2m+2} \to 0$. To alter the sum of a conditionally convergent series, a permutation must displace terms by *unbounded* distances.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading)* In Experiment 1 ("1 positive – 2 negative") we obtained $\tfrac{1}{2}\ln 2 = \ln 2 + \tfrac{1}{2}\ln\tfrac{1}{2}$, and in Exercise 5 ("2 positive – 1 negative") we obtained $\tfrac{3}{2}\ln 2 = \ln 2 + \tfrac{1}{2}\ln 2$. Generalise this: if you take **$p$ positive terms followed by $q$ negative terms** repeatedly from the alternating harmonic series, prove that the new sum is always $\ln 2 + \dfrac{1}{2}\ln\dfrac{p}{q}$! Also look up **Abel's theorem for the Cauchy product**: even if both $\sum a_n = A$ and $\sum b_n = B$ are only conditionally convergent, *if* their Cauchy product $\sum c_n$ happens to converge, its sum must still equal $AB$.
{: start="9"}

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

1. $\dfrac{1}{2}$.
2. $\dfrac{1}{2}$.
3. $\dfrac{1}{4}$.
4. D'Alembert: $\dfrac{a_{n+1}}{a_n} = \left(\dfrac{n}{n+1}\right)^n \to \dfrac{1}{e} < 1$: converges.
5. Cauchy root test: $\dfrac{n}{2n+1} \to \dfrac{1}{2} < 1$: converges.
6. Integral test $\int_2^\infty \dfrac{dx}{x\ln x} = \infty$: diverges.
7. $\left\lvert\dfrac{\sin n}{n^2}\right\rvert \le \dfrac{1}{n^2}$: absolutely convergent.
8. Conditionally convergent (converges by Leibniz, while $\sum n^{-1/2}$ diverges).
9. Absolutely convergent.
10. Converges iff $p > 1$, diverges for $p \le 1$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Essence of rearrangements:** A conditionally convergent series has both its positive and negative parts diverging to $\pm\infty$, so it can be rearranged to reach any sum $L$ (Riemann). By contrast, an absolutely convergent series has an invariant sum under every permutation (Dirichlet).
- **Cauchy product ($c_n=\sum_{k=0}^n a_k b_{n-k}$):** Mertens' theorem guarantees convergence to $AB$ when at least one of the two series converges absolutely (giving $e^a e^b = e^{a+b}$ and discrete probability convolutions).
- **Warning:** If both series are only conditionally convergent, the Cauchy product can diverge completely. In parallel computing, always prefer absolutely convergent representations.
</div>
