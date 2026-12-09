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

- explain the $\varepsilon$–$N$ intuition of the limit of a sequence and apply the definition to simple examples;
- compute limits of sequences using the algebraic limit laws, the squeeze theorem, and the function-limit bridge;
- use the monotone convergence theorem to prove that a recursive sequence converges before solving the fixed-point equation;
- analyse the convergence conditions for compound interest, a bouncing ball, and gradient descent on a quadratic function.

</div>

## 1. Opening problem: Does a sequence truly "settle down"?

Let us begin with a classical computational problem: how can a computer find $\sqrt{2}$ using only addition, subtraction, multiplication, and division? The Babylonian method (which is also Newton's method for $x^2 - 2 = 0$) starts with a rough guess $a_1 = 1$ and repeatedly applies the update rule:

$$a_{n+1} = \frac{1}{2}\left(a_n + \frac{2}{a_n}\right) = \frac{a_n}{2} + \frac{1}{a_n}.$$

Look at the first $5$ values of the sequence:

| Step $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $a_n$ | $1.000000$ | $1.500000$ | $1.416667$ | $1.414216$ | $1.414214$ |
| Error $\lvert a_n - \sqrt{2}\rvert$ | $4.14 \cdot 10^{-1}$ | $8.58 \cdot 10^{-2}$ | $2.45 \cdot 10^{-3}$ | $2.12 \cdot 10^{-6}$ | $1.59 \cdot 10^{-12}$ |

After just $4$ iterations, the error is already smaller than $10^{-11}$! Not only root-finding algorithms, but also Newton's method (lesson 03_05), gradient descent in machine learning, and periodic compound interest all generate a **sequence** $a_1, a_2, a_3, \dots$

Two natural questions arise immediately:
1. How can we **prove rigorously** that a sequence actually approaches a fixed value $L$ (rather than drifting away or oscillating unexpectedly when $n$ is huge)?
2. If we only know a recursive rule $a_{n+1} = g(a_n)$ without knowing the limit $L$ in advance, how can we tell whether the limit exists at all?

And in the following lessons, even the notion of an infinite sum (a series) will be defined through the limit of the sequence of partial sums.

## 2. Geometric intuition: The $\varepsilon$-tube and the "challenge–response" game

![Monotone bounded sequence converging to L]({{ site.baseurl }}/img/chapter07/07_01_monotone_bounded_seq.svg)
*An increasing sequence bounded above by $L = \sup\{a_n\}$ eventually enters every $\varepsilon$-band around $L$.*

Picture the terms $a_1, a_2, a_3, \dots$ as points hopping along the real number line, and $L$ as the target point.

Saying $a_n \to L$ does **not** mean that $a_n$ ever has to equal $L$, nor does it mean that every term is close to $L$. The exact idea is a game between two players:
- **The challenger** picks an arbitrarily narrow "tolerance tube" around $L$ of radius $\varepsilon > 0$, namely the open interval $(L - \varepsilon, L + \varepsilon)$.
- **You** must produce a threshold index $N$ such that **from $n > N$ onward**, the entire tail $a_{N+1}, a_{N+2}, \dots$ is trapped inside the tube $(L - \varepsilon, L + \varepsilon)$.

Only **finitely many** initial terms are allowed to lie outside the tube. If you can win this game for *every* $\varepsilon > 0$ (whether $\varepsilon = 10^{-3}$ or $10^{-100}$), then the sequence genuinely converges to $L$.

By contrast, the sequence $a_n = (-1)^n$ hops back and forth between $-1$ and $1$ forever: if we choose a tube of radius $\varepsilon = 0.5$ around any point $L$, infinitely many terms always remain outside the tube, so the sequence **diverges**.

## 3. Pattern discovery: Numerical experiment with three types of sequences

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider three sequences with very different behaviours:
- $a_n = \dfrac{n+1}{2n-1}$
- $b_n = \left(1 + \dfrac{1}{n}\right)^n$
- $c_n = (-1)^n + \dfrac{1}{n}$

| $n$ | $1$ | $2$ | $5$ | $10$ | $100$ | $1000$ |
|---|---|---|---|---|---|---|
| $a_n$ | $2.0000$ | $1.0000$ | $0.6667$ | $0.5789$ | $0.5075$ | $0.5008$ |
| $b_n$ | $2.0000$ | $2.2500$ | $2.4883$ | $2.5937$ | $2.7048$ | $2.7169$ |
| $c_n$ | $0.0000$ | $1.5000$ | $-0.8000$ | $1.1000$ | $1.0100$ | $1.0010$ |

Answer the following $4$ exploratory questions from the table above:
1. What value does $a_n$ approach? From which index $n$ onward does $\lvert a_n - 0.5\rvert < 0.01$ hold?
2. Is $b_n$ increasing or decreasing? Does it grow without bound to $\infty$?
3. For $c_n$, both $n=100$ and $n=1000$ give values close to $1$; does $c_n$ converge to $1$?
4. Do we need to know the number $e \approx 2.71828$ in advance to conclude that $b_n$ converges?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. $a_n \to 0.5$. Since $\left\lvert \dfrac{n+1}{2n-1} - \dfrac{1}{2}\right\rvert = \dfrac{3}{2(2n-1)} < 0.01 \iff 2n-1 > 150 \iff n \ge 76$.
2. $b_n$ is strictly increasing yet bounded above (always less than $3$), approaching the constant $e \approx 2.71828$.
3. **No!** Because $100$ and $1000$ are both even, $c_{100}$ and $c_{1000}$ are close to $1$, but for $n = 1001$ (odd) we have $c_{1001} \approx -0.999$. The sequence keeps oscillating between $-1$ and $1$, so it diverges.
4. **No!** Knowing that $b_n$ is increasing and bounded above is already enough to guarantee convergence (Theorem 2 below).

</details>
</div>

## 4. Formal definitions and theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Limit of a sequence).** The sequence $(a_n)$ has limit $L$, written $\lim_{n\to\infty}a_n=L$ or $a_n\to L$, if for every $\varepsilon>0$ there exists $N$ such that $\lvert a_n-L\rvert<\varepsilon$ for all $n>N$. A sequence with a finite limit **converges**; otherwise it **diverges**.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Prove from the definition that $\dfrac{n+1}{2n-1}\to\dfrac{1}{2}$.

We have $\left\lvert\dfrac{n+1}{2n-1}-\dfrac{1}{2}\right\rvert=\dfrac{3}{2(2n-1)}$. For this expression to be smaller than $\varepsilon$ it suffices that $2n-1>\dfrac{3}{2\varepsilon}$, so choose $N=\dfrac{3}{4\varepsilon}+\dfrac{1}{2}$. Whenever $n>N$, the inequality $\lvert a_n - \tfrac{1}{2}\rvert < \varepsilon$ holds.
</div>

The limit laws for sums, differences, products, and quotients and the squeeze theorem (lessons 01_03, 01_04) hold for sequences with the same proofs. Here is one more very convenient bridge to continuous-variable calculus:

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Bridge to function limits).** If $\lim_{x\to\infty}f(x)=L$ and $a_n=f(n)$, then $a_n\to L$. Moreover, if $a_n\to L$ and $g$ is continuous at $L$, then $g(a_n)\to g(L)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Standard limits).**

- $r^n\to 0$ if $\lvert r\rvert<1$; $r^n\to\infty$ if $r>1$; $(-1)^n$ diverges (oscillating between $\pm 1$).
- $\dfrac{\ln n}{n}\to 0$: applying L'Hôpital's rule to the continuous function gives $\lim_{x\to\infty}\dfrac{\ln x}{x}=\lim_{x\to\infty}\dfrac{1/x}{1}=0$.
- $n^{1/n}=e^{\ln n/n}\to e^0=1$ (using the continuity of $e^x$).
- $\left(1+\dfrac{r}{n}\right)^n\to e^r$, because $n\ln(1+\tfrac{r}{n})\to r$ (lesson 01_04).
</div>

When there is no closed-form formula $a_n = f(n)$ (especially for recursive sequences), the strongest tool is monotonicity combined with boundedness:

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Monotone convergence).** An increasing sequence ($a_n \le a_{n+1}$) that is bounded above ($a_n \le M$) converges, and its limit is $\sup_n a_n$. Likewise, a decreasing sequence bounded below converges (to $\inf_n a_n$).
</div>

## 5. Proof and mathematical essence: Why are monotonicity + boundedness enough?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2.** Since the set $\lbrace a_n\rbrace$ is bounded above, by the completeness axiom of the real numbers (lesson 00_01) it has a least upper bound $L=\sup a_n$. Let $\varepsilon>0$ be arbitrary. Because $L-\varepsilon$ is strictly smaller than the least upper bound $L$, $L-\varepsilon$ cannot be an upper bound; hence there is an index $N$ such that $a_N>L-\varepsilon$. Since the sequence is increasing, for all $n>N$ we have:

$$L-\varepsilon<a_N\le a_n\le L,$$

which means $\lvert a_n-L\rvert<\varepsilon$. Thus $a_n \to L$.
</div>

**Subtle points to remember ("Why does it work?"):**
1. **Role of the completeness of $\mathbb{R}$:** If we lived only in the rational numbers $\mathbb{Q}$, the $\sqrt{2}$-approximating sequence in Section 1 would still be monotone and bounded, yet it would *not* have a limit in $\mathbb{Q}$! Theorem 2 holds precisely because $\mathbb{R}$ has "no gaps".
2. **Strategy for recursive sequences $a_{n+1} = g(a_n)$:** If $g$ is continuous and we know $a_n \to L$, taking limits on both sides gives $L = g(L)$ (the limit is a **fixed point** of $g$). Theorem 2 lets us prove that $L$ *exists* without having to guess $L$ beforehand.

<div class="textbook-example" markdown="1">
**Example 3 (Nested radicals).** Consider $a_1=\sqrt{2}$, $a_{n+1}=\sqrt{2+a_n}$, i.e. $\sqrt{2},\ \sqrt{2+\sqrt{2}},\ \sqrt{2+\sqrt{2+\sqrt{2}}},\dots$

- **Bounded above by $2$:** $a_1=\sqrt{2}<2$. If $a_n<2$, then $a_{n+1}=\sqrt{2+a_n}<\sqrt{4}=2$. By induction, $a_n<2$ for all $n$.
- **Strictly increasing:** $a_{n+1}^2-a_n^2=2+a_n-a_n^2=(2-a_n)(1+a_n)>0$ (since $0 < a_n < 2$). Because $a_n > 0$, it follows that $a_{n+1} > a_n$.

By Theorem 2, the sequence converges to some limit $L > 0$. Taking limits in the recurrence gives $L=\sqrt{2+L} \implies L^2-L-2=0 \implies L=2$ (discarding $L=-1$). Numerically, $a_7\approx 1.99985$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Warning: Prove convergence before solving $L = g(L)$!** For $a_{n+1}=2a_n$ with $a_1=1$, rushing to solve the fixed-point equation $L=2L$ yields $L=0$, yet the actual sequence is $1,2,4,8,\dots \to \infty$. The equation $L = g(L)$ gives the value of the limit only **assuming the limit exists**.
</div>

## 6. Applications

### Group A – Finance and Physics (Discrete iterative processes)

- **Economics: Compound interest and continuous compounding.** Deposit $100$ million VND at a nominal rate of $8\%$ per year, compounded $n$ times a year: after one year you have $100\left(1+\tfrac{0.08}{n}\right)^n$ million. Compounded monthly ($n=12$): $108.30$ million. As $n\to\infty$ (continuous compounding): $100e^{0.08}\approx 108.33$ million. Compounding even more frequently cannot grow your money without bound; it is capped by the standard limit $e^r$ (the difference between monthly and continuous compounding is only about $29$ thousand VND).
- **Physics: A bouncing ball.** A ball dropped from $2\text{ m}$ rebounds to $80\%$ of its previous height on each bounce: the height after the $n$-th bounce is $h_n=2\cdot 0.8^n\to 0$. Although the heights tend to $0$, finding the *total distance* travelled requires summing infinitely many terms $h_n$ — which leads to geometric series in lesson 07_02.

### Group B – Machine Learning and Optimisation

- **When does gradient descent converge?** Consider minimising the quadratic function $f(x)=\tfrac{a}{2}x^2$ ($a>0$, minimum at $x=0$). Gradient descent with learning rate $\eta > 0$ updates:

  $$x_{n+1} = x_n - \eta f'(x_n) = (1-\eta a)x_n \implies x_n = (1-\eta a)^n x_0.$$

  This is a geometric sequence with ratio $r = 1 - \eta a$. It converges to $0$ if and only if $\lvert 1-\eta a\rvert < 1$, that is:

  $$0 < \eta < \frac{2}{a}.$$

  For instance, when $a=2$, choosing $\eta = 0.5$ gives $r = 0$ (reaching the minimum in $1$ step); choosing $\eta = 0.9$ gives $x_n = (-0.8)^n x_0$ (damped oscillation to $0$); but choosing $\eta = 1.1 > \tfrac{2}{2}=1$ gives $x_n = (-1.2)^n x_0$ (oscillating and blowing up to infinity!). This is the mathematical reason why "too large a learning rate" causes the loss to diverge when training neural networks.

## 7. Exercises and extensions

The exercises are organised into **5 tiers of mathematical proficiency**, followed by supplementary Demidovich-style problems.

**Tier 1 – Computational.**

1. Find $\lim\dfrac{3n^2+1}{n^2-n}$ and $\lim\dfrac{(-1)^n}{n}$.
2. Find $\lim\dfrac{n}{2^n}$ and $\lim\left(1+\dfrac{2}{n}\right)^n$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $3$; $0$ (squeeze between $\pm\tfrac{1}{n}$).
2. $0$ (L'Hôpital on $x/2^x$); $e^2$.

</details>

**Tier 2 – Conceptual.**

3. Let $a_1=0$, $a_{n+1}=\sqrt{6+a_n}$. Show that the sequence converges and find its limit.
4. Prove from the $\varepsilon$–$N$ definition that $\dfrac{1}{n^2}\to 0$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. By induction $0\le a_n<3$, and the sequence increases since $a_{n+1}^2 - a_n^2 = 6+a_n-a_n^2=(3-a_n)(2+a_n)>0$. By Theorem 2 it converges; the limit satisfies $L^2=6+L$, so $L=3$.
4. Given $\varepsilon>0$, take $N=1/\sqrt{\varepsilon}$; for $n>N$, $\tfrac{1}{n^2}<\varepsilon$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Fibonacci sequence: $F_1=F_2=1$, $F_{n+2}=F_{n+1}+F_n$. Assuming $r_n=F_{n+1}/F_n$ converges, prove that the limit is the golden ratio $\varphi=\tfrac{1+\sqrt{5}}{2}$.
6. Let $a_1=1$, $a_{n+1}=\dfrac{a_n}{2}+\dfrac{1}{a_n}$ (Newton's method for $x^2=2$). Show that $a_n\ge\sqrt{2}$ for all $n\ge 2$, the sequence decreases from $n=2$ onward, and deduce $a_n\to\sqrt{2}$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. Divide $F_{n+2}=F_{n+1}+F_n$ by $F_{n+1}$ to get $r_{n+1}=1+\tfrac{1}{r_n}$. Taking limits gives $L=1+\tfrac{1}{L}$, so $L^2-L-1=0$ with $L>0$, yielding $L=\varphi$.
6. By AM–GM, $\tfrac{a}{2}+\tfrac{1}{a}\ge 2\sqrt{\tfrac{1}{2}}=\sqrt{2}$ for all $a>0$. When $a_n\ge\sqrt{2}$, $a_{n+1}-a_n=\tfrac{2-a_n^2}{2a_n}\le 0$. Decreasing and bounded below by $\sqrt{2}$, the sequence converges; the limit satisfies $L=\tfrac{L}{2}+\tfrac{1}{L} \implies L=\sqrt{2}$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Rate of decay)* Order the following sequences from slowest to fastest convergence to $0$ as $n\to\infty$: $\dfrac{1}{\ln n}$, $\dfrac{1}{n}$, $\dfrac{n}{2^n}$, $\dfrac{1}{n!}$. Explain briefly.
8. *(Critical thinking)* Are the following two statements true or false? If false, provide a counterexample:
   - (a) "Every bounded sequence converges."
   - (b) "If $\lim_{n\to\infty}(a_{n+1} - a_n) = 0$, then the sequence $(a_n)$ converges."
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. From slowest to fastest: $\dfrac{1}{\ln n} \gg \dfrac{1}{n} \gg \dfrac{n}{2^n} \gg \dfrac{1}{n!}$ (logarithms grow slowest, followed by polynomials, exponentials, and factorials, so their reciprocals decay in the opposite order).
8. Both are **false**:
   - (a) $a_n = (-1)^n$ is bounded in $[-1, 1]$ yet diverges.
   - (b) $a_n = \sqrt{n}$ has $a_{n+1}-a_n = \dfrac{1}{\sqrt{n+1}+\sqrt{n}} \to 0$, yet $a_n \to \infty$ (other classic counterexamples are $a_n = \ln n$ or the harmonic sums $H_n$).
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading)* Look up the notion of a **Cauchy sequence** (for every $\varepsilon > 0$, there exists $N$ such that $\lvert a_m - a_n\rvert < \varepsilon$ for all $m, n > N$). Why does every Cauchy sequence in $\mathbb{R}$ converge (without needing to know the limit $L$ beforehand)? Also check on the table in Section 1 how the error of Newton's method $a_{n+1} = \tfrac{1}{2}(a_n + 2/a_n)$ shrinks quadratically ($e_{n+1} \approx C e_n^2$ — quadratic convergence).
{: start="9"}

**Supplementary Exercises (Demidovich Style).**

10. Evaluate $\displaystyle\lim_{n\to\infty}\left(\sqrt{n^2+3n+1}-\sqrt{n^2-n+2}\right)$ and $\displaystyle\lim_{n\to\infty}\sqrt[n]{3^n+5^n}$.
11. Evaluate $\displaystyle\lim_{n\to\infty}\left(\frac{n+3}{n-1}\right)^{2n+1}$.
12. Use the Squeeze Theorem to evaluate $\displaystyle\lim_{n\to\infty}\left(\frac{1}{\sqrt{n^2+1}}+\frac{1}{\sqrt{n^2+2}}+\dots+\frac{1}{\sqrt{n^2+n}}\right)$.
13. Let $y_n = \left(1+\dfrac{1}{n}\right)^n$. Using the Binomial Theorem, prove that $(y_n)$ is increasing and bounded above by $3$.
14. Let $a_1 > 0$ and $a_{n+1} = \dfrac{a_n}{1+a_n}$ for all $n\ge 1$. Prove that $a_n\to 0$ (hint: consider $b_n=\dfrac{1}{a_n}$).
15. (Stolz–Cesàro theorem for Cesàro means) Suppose $\displaystyle\lim_{n\to\infty} a_n = L$. Prove that $\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\dots+a_n}{n} = L$.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints</summary>

10. (a) Multiply by the conjugate: $\dfrac{4n-1}{\sqrt{n^2+3n+1}+\sqrt{n^2-n+2}}\to \dfrac{4}{2}=2$. (b) Squeeze: $5\le \sqrt[n]{3^n+5^n}\le 5\sqrt[n]{2}\to 5$.
11. Rewrite as $\left[\left(1+\dfrac{4}{n-1}\right)^{(n-1)/4}\right]^{\frac{4(2n+1)}{n-1}} \to e^8$.
12. $\dfrac{n}{\sqrt{n^2+n}} \le S_n \le \dfrac{n}{\sqrt{n^2+1}}$, and both bounds converge to $1$, so $S_n\to 1$.
13. $y_n = 1+1+\sum_{k=2}^n \dfrac{1}{k!}\left(1-\dfrac{1}{n}\right)\cdots\left(1-\dfrac{k-1}{n}\right)$. Increasing $n$ adds positive terms and increases each factor, so $(y_n)$ increases; also $y_n \le 2+\sum_{k=2}^n \dfrac{1}{2^{k-1}} < 3$.
14. $b_{n+1}=\dfrac{1}{a_n}+1=b_n+1 \implies b_n=\dfrac{1}{a_1}+n-1$, hence $a_n=\dfrac{1}{\frac{1}{a_1}+n-1}\to 0$.
15. Given $\varepsilon>0$, choose $N$ so $\lvert a_k-L\rvert<\varepsilon/2$ for $k>N$. Then $\left\lvert\dfrac{1}{n}\sum_{k=1}^n a_k - L\right\rvert \le \dfrac{1}{n}\sum_{k=1}^N\lvert a_k-L\rvert + \dfrac{\varepsilon}{2} < \varepsilon$ for large $n$.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Essence of a limit ($a_n\to L$):** For every tolerance tube $\varepsilon > 0$ around $L$, only finitely many initial terms lie outside; the entire tail from some index $N$ onward stays inside $(L-\varepsilon, L+\varepsilon)$.
- **Computational tools:** Algebraic limit laws, the squeeze theorem, and the continuous-function bridge ($f(x)\to L \implies f(n)\to L$). Standard limits: $r^n\to 0$ ($\lvert r\rvert<1$), $\ln n/n\to 0$, $n^{1/n}\to 1$, $(1+r/n)^n\to e^r$.
- **Recursive sequences:** Bounded monotone sequences always converge (by the completeness of $\mathbb{R}$). Always **prove convergence first**, then solve the fixed-point equation $L=g(L)$.
- **Applications:** Continuous compounding ($e^r$) and the stability condition $0<\eta<2/a$ for gradient descent on a quadratic.
</div>
