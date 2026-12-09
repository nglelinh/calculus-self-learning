---
layout: post
title: "Alternating series, absolute and conditional convergence"
chapter: '07'
order: 4
lang: en
categories:
- chapter07
lesson_type: required
excerpt: "The Leibniz test with proof and error bound; absolute convergence implies convergence; conditionally convergent series."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain the "shrinking pendulum" intuition of an alternating series on the number line;
- state and prove the Leibniz test and bound the truncation error $\lvert S - S_N\rvert \le b_{N+1}$ immediately;
- distinguish clearly between **absolute convergence** and **conditional convergence**;
- prove that absolute convergence implies convergence and apply the ratio/root tests to series with arbitrary signs.

</div>

## 1. Opening problem: Can sign cancellation rescue a divergent series?

In lesson 07_02 we saw that the harmonic series $1+\tfrac{1}{2}+\tfrac{1}{3}+\cdots$ diverges to infinity. Now imagine a real physical problem: along an infinitely long straight line sit alternating positive and negative ions spaced a distance $d$ apart. The electrostatic potential energy of a reference ion is proportional to:

$$1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \frac{1}{5} - \cdots$$

The terms are no longer all positive; they **alternate** in sign, plus then minus. Many important expansions in analysis and numerical computing (such as $e^{-1}$, $\sin x$, $\arctan x$) also have this alternating form.

Two core questions arise:
1. Is the cancellation between positive and negative terms enough to make the alternating harmonic series converge to a finite value?
2. If a series converges only thanks to "plus–minus balancing" rather than converging when absolute values are taken, how does it differ from an absolutely convergent series?

## 2. Geometric intuition: A shrinking pendulum on the number line

![Alternating harmonic partial sums]({{ site.baseurl }}/img/chapter07/07_04_alternating_series.svg)
*Partial sums $S_n$ of $1 - \frac{1}{2} + \frac{1}{3} - \cdots$ oscillate inward around $\ln 2 \approx 0.693$.*

Imagine standing at $0$ on the real number line and taking steps according to the alternating series $b_1 - b_2 + b_3 - b_4 + \cdots$ (with $b_n > 0$ decreasing to $0$):
- Step 1: Move right by $b_1$ to $S_1 = b_1$.
- Step 2: Step back left by $b_2 < b_1$, so $S_2 = b_1 - b_2$ stays to the right of $0$ ($0 < S_2 < S_1$).
- Step 3: Move right by $b_3 < b_2$, so $S_3$ lands between $S_2$ and $S_1$ ($S_2 < S_3 < S_1$).
- Step 4: Step back left by $b_4 < b_3$, so $S_4$ lands between $S_2$ and $S_3$ ($S_2 < S_4 < S_3 < S_1$).

At every step, you reverse direction and **never leave the interval formed by the previous two stops**. The nested intervals $[S_2, S_1] \supset [S_2, S_3] \supset [S_4, S_3] \supset \cdots$ have lengths $b_2, b_3, b_4, \dots \to 0$, so they squeeze down onto **a single unique limit point $S$**! Moreover, because $S$ is always trapped between $S_N$ and $S_{N+1}$, the distance from your current stop $S_N$ to the target $S$ can never exceed the very next step size $b_{N+1}$.

## 3. Pattern discovery: Numerical experiment with the alternating harmonic series

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider the alternating harmonic series $S = 1 - \dfrac{1}{2} + \dfrac{1}{3} - \dfrac{1}{4} + \cdots$ (whose exact sum is known to be $S = \ln 2 \approx 0.693147$). Observe the partial sums $S_N$:

| $N$ | $1$ | $2$ | $3$ | $4$ | $5$ | $10$ | $100$ |
|---|---|---|---|---|---|---|---|
| $S_N$ | $1.00000$ | $0.50000$ | $0.83333$ | $0.58333$ | $0.78333$ | $0.64563$ | $0.68817$ |
| Error $S - S_N$ | $-0.30685$ | $+0.19315$ | $-0.14019$ | $+0.10981$ | $-0.09019$ | $+0.04751$ | $+0.00498$ |
| Next term $b_{N+1}$ | $0.50000$ | $0.33333$ | $0.25000$ | $0.20000$ | $0.16667$ | $0.09091$ | $0.00990$ |

Answer the following $4$ exploratory questions from the table above:
1. On which side of $\ln 2$ do the odd partial sums ($S_1, S_3, S_5$) lie? On which side do the even partial sums ($S_2, S_4, S_{10}, S_{100}$) lie?
2. Compare $\lvert S - S_N\rvert$ with the next term $b_{N+1}$ in each column: does the error ever exceed $b_{N+1}$?
3. How is the sign of $S - S_N$ related to the sign of the first omitted term $(-1)^N b_{N+1}$?
4. At $N = 100$, the error is still around $0.005$! Why does this series converge so slowly compared to $\sum \tfrac{(-1)^{n+1}}{n^4}$?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. Odd partial sums are always greater than $\ln 2$ and decreasing; even partial sums are always less than $\ln 2$ and increasing.
2. $\lvert S - S_N\rvert$ is always smaller than (in fact, roughly half of) $b_{N+1}$ for every $N$.
3. $S - S_N$ always has the **same sign** as the first omitted term (when $N$ is even we omit $+b_{N+1} > 0$, so $S - S_N > 0$; when $N$ is odd we omit $-b_{N+1} < 0$, so $S - S_N < 0$).
4. Because $b_{N+1} = \dfrac{1}{N+1}$ decays very slowly (to guarantee error $< 10^{-4}$ takes $N \approx 10^4$ terms). This is typical of *conditionally convergent* series.

</details>
</div>

## 4. Formal definitions and theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Alternating series).** An **alternating series** has the form $\sum_{n\ge 1}(-1)^{n+1}b_n=b_1-b_2+b_3-\cdots$ (or the negative of all terms) with $b_n>0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Leibniz test).** If $(b_n)$ is positive, decreasing ($b_{n+1}\le b_n$), and $\lim_{n\to\infty} b_n = 0$, then the alternating series $\sum_{n=1}^\infty (-1)^{n+1}b_n$ converges to a sum $S$. Moreover, for every $N$:

$$\lvert S-S_N\rvert \le b_{N+1},$$

and the remainder $S-S_N$ has the same sign as the first omitted term.
</div>

When a series does not necessarily alternate regularly (for example $\sum \dfrac{\sin n}{n^2}$), we have a more general tool based on term magnitudes:

<div class="textbook-definition" markdown="1">
**Definition 2 (Absolute and conditional convergence).** A series $\sum a_n$ **converges absolutely** if the series of absolute values $\sum \lvert a_n\rvert$ converges. A series $\sum a_n$ that converges while $\sum \lvert a_n\rvert$ diverges is **conditionally convergent**.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Absolute convergence implies convergence).** If $\sum \lvert a_n\rvert$ converges, then $\sum a_n$ also converges, and $\left\lvert \sum a_n\right\rvert \le \sum \lvert a_n\rvert$.
</div>

## 5. Proof and mathematical essence: Why does it work?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1 (Leibniz).** Consider the sequence of even partial sums $(S_{2m})$:

$$S_{2m+2}=S_{2m}+(b_{2m+1}-b_{2m+2})\ge S_{2m},$$

since $b_n$ is decreasing so $b_{2m+1}-b_{2m+2}\ge 0$. Thus $(S_{2m})$ is increasing. On the other hand, grouping in pairs from the second term gives:

$$S_{2m}=b_1-(b_2-b_3)-\cdots-(b_{2m-2}-b_{2m-1})-b_{2m}\le b_1.$$

By the monotone convergence theorem (lesson 07_01), $(S_{2m})$ converges to a limit $S$. Since $S_{2m+1}=S_{2m}+b_{2m+1}$ and $b_{2m+1}\to 0$, the odd partial sums $(S_{2m+1})$ also converge to $S$. Because both the even and odd subsequences tend to $S$, the full sequence $(S_N)$ converges to $S$.

Furthermore, since $(S_{2m})$ increases to $S$ and $(S_{2m+1})$ decreases to $S$, we have $S_{2m}\le S\le S_{2m+1}$ for all $m$: $S$ always lies between two consecutive partial sums. Therefore $\lvert S-S_N\rvert \le\lvert S_{N+1}-S_N\rvert =b_{N+1}$, and the sign of $S-S_N$ matches the sign of $S_{N+1}-S_N = (-1)^N b_{N+1}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2 (Absolute convergence $\implies$ Convergence).** For every $n$, we have $0\le a_n+\lvert a_n\rvert \le 2\lvert a_n\rvert$. Since $\sum \lvert a_n\rvert$ converges, by comparison for positive series, $\sum(a_n+\lvert a_n\rvert)$ converges. Rewriting:

$$a_n = \bigl(a_n + \lvert a_n\rvert\bigr) - \lvert a_n\rvert.$$

As the difference of two convergent series, $\sum a_n$ must converge!
</div>

**Subtle points to remember ("Two worlds of convergence"):**
- **Absolute convergence** is *robust*: the magnitudes $\lvert a_n\rvert$ themselves shrink fast enough to give a finite sum, no matter how the signs fluctuate. Consequently, the ratio and root tests (lesson 07_03) applied to $\lvert a_n\rvert$ show that $\sum a_n$ converges absolutely when $\rho < 1$ (and diverges when $\rho > 1$, since $a_n \not\to 0$).
- **Conditional convergence** is *fragile*: the positive terms alone sum to $+\infty$ and the negative terms alone sum to $-\infty$ (as we will see in lesson 07_05), yet their alternating order cancels the two infinities to produce a finite limit! For that exact reason, merely changing the order of addition in a conditionally convergent series can change its sum to any number whatsoever (Riemann's theorem, lesson 07_05).

<div class="textbook-example" markdown="1">
**Example 1 ($1/e$).** Chapter 8 shows that $\dfrac{1}{e}=\sum_{n\ge 0}\dfrac{(-1)^n}{n!}=1-1+\tfrac{1}{2}-\tfrac{1}{6}+\tfrac{1}{24}-\tfrac{1}{120}+\cdots$. Summing up to $n=5$:

$$S_5 = 1-1+0.5-0.16667+0.04167-0.00833=0.36667.$$

By Theorem 1, the error is at most the next term $\tfrac{1}{6!}=\tfrac{1}{720}\approx 0.00139$. In fact $\tfrac{1}{e}\approx 0.367879$, so the true error is $0.00121 < 0.00139$ and positive (matching the sign of $+\tfrac{1}{720}$).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (How many terms?).** To compute $\sum_{n\ge 1}\dfrac{(-1)^{n+1}}{n^4}$ with error below $10^{-4}$, we need $\tfrac{1}{(N+1)^4}<10^{-4}$, i.e. $N+1>10$, so $N=10$ terms suffice. By contrast, for the alternating harmonic series $1-\tfrac{1}{2}+\tfrac{1}{3}-\cdots$, the Leibniz bound requires $N\ge 10^4$ terms for the same accuracy!
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Classifying absolute vs. conditional convergence).**

- $\sum\dfrac{(-1)^n}{n^2}$ **converges absolutely** (since $\sum \tfrac{1}{n^2}$ converges, $p=2>1$).
- $\sum\dfrac{(-1)^{n+1}}{n}$ **converges conditionally**: it converges by Leibniz (sum $\ln 2$), yet its absolute series is the divergent harmonic series.
- $\sum\dfrac{\sin n}{n^2}$ (signs not regularly alternating): $\left\lvert\dfrac{\sin n}{n^2}\right\rvert\le\dfrac{1}{n^2}$, so it **converges absolutely** (and hence converges).
- **General alternating $p$-series:** $\sum\dfrac{(-1)^n}{n^p}$ converges absolutely for $p>1$, conditionally for $0<p\le 1$, and diverges for $p\le 0$ (terms do not tend to $0$).
</div>

## 6. Applications

### Group A – Solid-State Physics (Ionic crystal lattices)

- **Crystal potential energy (The Madelung constant):** Returning to the opening problem, in a 1D chain of alternating positive and negative ions spaced $d$ apart, the electrostatic potential energy of one ion is proportional to:

  $$M_{1\text{D}} = 2\left(1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots\right) = 2\ln 2 \approx 1.3863.$$

  This series converges conditionally. When extended to realistic 3D crystal lattices (such as table salt, NaCl), the analogous sums become **extremely sensitive to the order of summation** (summing over expanding cubes versus expanding spheres can give different answers or diverge!). Solid-state physicists therefore developed **Ewald summation**, which splits the series into two rapidly and absolutely convergent parts.

### Group B – Numerical Computing (A free error estimate)

- **Accuracy of Taylor approximations:** When a function has an alternating expansion with terms decreasing in magnitude to $0$, such as $\sin x = x - \dfrac{x^3}{3!} + \dfrac{x^5}{5!} - \cdots$ for $\lvert x\rvert \le 1$, Theorem 1 immediately bounds the error without needing higher derivatives:

  $$\lvert \sin x - x\rvert \le \frac{\lvert x\rvert^3}{6}.$$

  For $x = 0.1\text{ rad}$, the small-angle approximation $\sin x \approx x$ is guaranteed to have error below $\tfrac{0.001}{6} \approx 1.67 \times 10^{-4}$.

## 7. Exercises and extensions

The exercises are organised into **5 tiers of mathematical proficiency**, followed by supplementary Demidovich-style problems.

**Tier 1 – Computational.**

1. Classify as absolutely convergent, conditionally convergent, or divergent: $\sum\dfrac{(-1)^n}{\sqrt{n}}$, $\sum\dfrac{(-1)^n n}{n+1}$, $\sum\dfrac{(-1)^n}{2^n}$.
2. Approximate $\sum_{n\ge 1}\dfrac{(-1)^{n+1}}{n^3}$ with error below $0.01$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. Conditionally convergent; divergent (terms do not tend to $0$); absolutely convergent.
2. We need $\tfrac{1}{(N+1)^3}<0.01$, so $N=4$: $S_4 = 1-\tfrac{1}{8}+\tfrac{1}{27}-\tfrac{1}{64}\approx 0.896$ (exact value $0.9015$, actual error $0.0055 < 0.01$).

</details>

**Tier 2 – Conceptual.**

3. Show that $\sum_{n\ge 2}\dfrac{(-1)^n}{\ln n}$ converges conditionally.
4. For which $x\in\mathbb{R}$ does $\sum_{n=1}^\infty\dfrac{x^n}{n}$ converge absolutely, conditionally, or diverge?
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $\tfrac{1}{\ln n}$ is positive and decreases to $0$: convergent by Leibniz. Yet $\tfrac{1}{\ln n}>\tfrac{1}{n}$ for all $n\ge 2$, so the absolute series diverges.
4. The ratio $\left\lvert \dfrac{x^{n+1}/(n+1)}{x^n/n}\right\rvert \to \lvert x\rvert$: absolutely convergent for $\lvert x\rvert < 1$, divergent for $\lvert x\rvert > 1$. At $x=1$ it is the harmonic series (divergent); at $x=-1$ it is the alternating harmonic series (conditionally convergent).
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Explain why the hypothesis "$b_n$ decreasing" is essential in the Leibniz test: examine $\tfrac{1}{\sqrt{2}-1}-\tfrac{1}{\sqrt{2}+1}+\tfrac{1}{\sqrt{3}-1}-\tfrac{1}{\sqrt{3}+1}+\cdots$.
6. Prove that if $\sum a_n$ converges absolutely, then $\sum a_n^2$ converges. Is the converse true?
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. Each pair of consecutive terms combines to $\dfrac{1}{\sqrt{n}-1}-\dfrac{1}{\sqrt{n}+1}=\dfrac{2}{n-1}$, so the sum of pairs diverges like the harmonic series, even though the signs alternate and $b_n\to 0$ (because $b_n$ is not monotone decreasing).
6. Since $\sum\lvert a_n\rvert$ converges, $\lvert a_n\rvert\to 0$, so $\lvert a_n\rvert<1$ for large $n$, giving $a_n^2\le\lvert a_n\rvert$; hence $\sum a_n^2$ converges by comparison. The converse is **false**: take $a_n=\tfrac{1}{n}$ (where $\sum a_n^2$ converges while $\sum a_n$ diverges).
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Critical thinking)* Consider two series:
{: start="7"}

   $$A = \sum_{n=1}^\infty \frac{(-1)^n}{n + (-1)^n \sqrt{n}} \qquad \text{and} \qquad B = \sum_{n=2}^\infty \frac{(-1)^n}{\sqrt{n} + (-1)^n}.$$

   Why cannot the Leibniz test be applied mechanically to $B$ by setting $b_n = \dfrac{1}{\sqrt{n}+(-1)^n}$? Check whether $B$ actually converges or diverges!
8. *(Rate of decay)* To compute $\sum_{n=1}^\infty \dfrac{(-1)^{n+1}}{n}$ and $\sum_{n=1}^\infty \dfrac{(-1)^{n+1}}{n^4}$ to within $10^{-4}$, by what factor does the workload differ? Why do their speeds differ so dramatically when both converge by Leibniz?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. For $B$, the sequence $b_n = \dfrac{1}{\sqrt{n}+(-1)^n}$ is not monotone decreasing! Rewrite $\dfrac{(-1)^n}{\sqrt{n}+(-1)^n} = \dfrac{(-1)^n}{\sqrt{n}} - \dfrac{1}{n + (-1)^n\sqrt{n}}$. The first series $\sum \dfrac{(-1)^n}{\sqrt{n}}$ converges by Leibniz, while the second is asymptotic to $\sum \dfrac{1}{n}$ and **diverges**; therefore $B$ **diverges**!
8. The second series needs only $N = 10$ terms, while the first needs $N = 10^4$ terms (a factor of $1000$!). The reason is that the Leibniz error bound is directly proportional to $b_{N+1}$: one decays as $N^{-4}$, the other only as $N^{-1}$.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading)* The Leibniz test only covers regular alternating signs $(-1)^{n+1}$. What if the signs oscillate like $\sin n$ or $\cos(nx)$? Look up **Dirichlet's test** (if the partial sums $\sum_{k=1}^n a_k$ are bounded and $b_n \ge 0$ decreases monotonically to $0$, then $\sum a_n b_n$ converges) — the Leibniz test is simply the special case $a_n = (-1)^{n+1}$! (See also Exercise 15 below for $\sum \dfrac{\sin n}{n}$.)
{: start="9"}

**Supplementary Exercises (Demidovich Style).**

10. Determine whether each series converges absolutely, conditionally, or diverges: $\displaystyle\sum_{n=1}^\infty (-1)^n \frac{n}{n^2+1}$ and $\displaystyle\sum_{n=1}^\infty \frac{\cos(n\alpha)}{n^2}$ ($\alpha\in\mathbb{R}$).
11. For which $p>0$ does $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^p}$ converge absolutely vs. conditionally?
12. How many terms of $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n!}$ are needed to approximate the sum within $10^{-4}$?
13. Determine whether $\displaystyle\sum_{n=2}^\infty \frac{(-1)^n}{n + (-1)^n}$ converges absolutely or conditionally.
14. Prove that if $\sum a_n$ converges absolutely and $(b_n)$ is bounded, then $\sum a_n b_n$ converges absolutely.
15. (Dirichlet's test) Prove that $\displaystyle\sum_{n=1}^\infty \frac{\sin n}{n}$ converges (hint: show $S_n=\sum_{k=1}^n \sin k$ is bounded and apply summation by parts).
{: start="10"}

<details markdown="1">
<summary>Answers and Hints</summary>

10. (a) Conditionally convergent: $b_n=\dfrac{n}{n^2+1}$ decreases to $0$, while $\sum\dfrac{n}{n^2+1}$ diverges. (b) Absolutely convergent since $\left\lvert\dfrac{\cos(n\alpha)}{n^2}\right\rvert\le \dfrac{1}{n^2}$.
11. Absolutely convergent for $p>1$; conditionally convergent for $0<p\le 1$.
12. Error $\lvert R_N\rvert \le \dfrac{1}{(N+1)!}<10^{-4} \iff (N+1)!>10000$. Since $7!=5040$ and $8!=40320$, we need $N\ge 7$.
13. Write $\dfrac{(-1)^n}{n+(-1)^n} = \dfrac{(-1)^n}{n} - \dfrac{1}{n(n+(-1)^n)}$; this is a difference of convergent series, while absolute values behave like $\dfrac{1}{n}$, so it converges conditionally.
14. If $\lvert b_n\rvert \le M$, then $\lvert a_n b_n\rvert \le M\lvert a_n\rvert$, so $\sum a_n b_n$ converges absolutely by comparison.
15. $S_n=\sum_{k=1}^n \sin k = \dfrac{\cos(1/2)-\cos(n+1/2)}{2\sin(1/2)}$ is bounded. Summation by parts gives $\sum_{n=1}^N \dfrac{\sin n}{n} = \dfrac{S_N}{N} + \sum_{n=1}^{N-1} S_n\left(\dfrac{1}{n}-\dfrac{1}{n+1}\right)$, whose right-hand side converges absolutely as $N\to\infty$.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Leibniz test:** If $b_n>0$ decreases monotonically to $0$, then $\sum(-1)^{n+1}b_n$ converges to $S$, the limit lies between consecutive partial sums, and $\lvert S-S_N\rvert \le b_{N+1}$ (with the sign of the first omitted term).
- **Absolute convergence ($\sum\lvert a_n\rvert<\infty$):** Implies ordinary convergence, is robust to arbitrary sign changes and rearrangements, and can be tested by applying the ratio or root test to $\lvert a_n\rvert$.
- **Conditional convergence ($\sum a_n$ converges, $\sum\lvert a_n\rvert=\infty$):** Classic example $\sum\tfrac{(-1)^{n+1}}{n}=\ln 2$; typically converges slowly and is sensitive to summation order.
</div>
