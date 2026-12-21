---
layout: post
title: "Area and Riemann sums"
chapter: '04'
order: 1
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "Approximating the area under a graph with rectangles (left, right and midpoint sums) and watching the sums converge as the number of rectangles grows."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain *why* the problem of accumulating a varying quantity leads to Riemann sums and signed area;
- partition $[a,b]$ and form the left, right, and midpoint Riemann sums of a function;
- evaluate Riemann sums using the formulas for $\sum i$, $\sum i^2$ and take the limit as $n\to\infty$;
- bound the area of a monotone function between the left and right sums, and choose $n$ for a given accuracy;
- approximate distance from a velocity table and total cost from marginal cost.

</div>

## 1. Opening Problem: Measuring Distance When Velocity Varies

A car's speedometer is recorded every $10$ seconds during the first $50$ seconds:

| $t$ (s) | 0 | 10 | 20 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|
| $v$ (m/s) | 0 | 6 | 10 | 13 | 15 | 16 |

**Question:** How far does the car travel in $50$ seconds?

If the velocity were constant, the distance would simply be $\text{velocity} \times \text{time}$. Here, however, the velocity increases from $0$ to $16\text{ m/s}$, so we cannot multiply a single constant number by $50$.

The most natural strategy is:
1. Divide the $50$-second interval into $5$ short subintervals of length $\Delta t = 10\text{ s}$.
2. On each subinterval, treat the velocity as nearly constant and pick a representative value (such as the velocity at the start or end of the subinterval).
3. Add up the small distances.

The derivative answers the question *"at a given instant, how fast is a quantity changing?"*. The integral answers the reverse question: **"over a given interval, how much of that quantity accumulates?"**.

## 2. Geometric Intuition: From Rectangles to Area Under a Curve

![Riemann sum for f(x) = x^2 on [0, 1]]({{ site.baseurl }}/img/chapter04/04_01_riemann_sums.svg)
*Midpoint Riemann rectangles ($n=6$) under $y = x^2$ on $[0, 1]$, converging to $\frac{1}{3}$ as $n \to \infty$.*

On the velocity–time graph $v(t)$, each product "$\text{velocity} \times \text{time}$" is the **area of a rectangle** of width $\Delta t$ and height equal to the representative velocity. Thus, the total distance is approximated by the total area of the rectangles, and the true distance is the **area under the curve** $v(t)$.

When we divide $[a, b]$ into $n$ equal subintervals of width $\Delta x = \dfrac{b-a}{n}$, with partition points $x_i = a + i\Delta x$, there are three natural ways to choose the height of each rectangle on $[x_{i-1}, x_i]$:

1. **Left sum ($L_n$):** Use the height at the left endpoint $f(x_{i-1})$. If the function is increasing, the rectangles lie completely *below* the curve.
2. **Right sum ($R_n$):** Use the height at the right endpoint $f(x_i)$. If the function is increasing, the rectangles extend *above* the curve.
3. **Midpoint sum ($M_n$):** Use the height at the midpoint $\dfrac{x_{i-1}+x_i}{2}$. The excess area on one half of a subinterval partially cancels the missing area on the other half.

*Note on sign:* If $f \ge 0$, each term $f(\xi_i)\Delta x_i$ is the actual area of a rectangle. If $f$ takes negative values (below the horizontal axis), the corresponding term is negative: a Riemann sum measures **signed area** (regions above the axis are added, regions below are subtracted).

{% include interactive-frame.html path="interactives/chapter04/riemann-sum-en.html" title="Riemann sums" description="Pick a function, n and the sample points; compare the sum with the exact integral." height="720px" %}

## 3. Discovering Patterns: Convergence Experiment and Guiding Questions

<div class="textbook-example" markdown="1">
**Example 1 (Experiment with $y = x^2$ on $[0, 1]$).** First we compute by hand for $n = 4$: $\Delta x = 0.25$, and the partition points are $0,\ 0.25,\ 0.5,\ 0.75,\ 1$.

- $L_4=0.25\,(0^2+0.25^2+0.5^2+0.75^2)=\dfrac{0+1+4+9}{64}=0.21875$.
- $R_4=0.25\,(0.25^2+0.5^2+0.75^2+1^2)=\dfrac{1+4+9+16}{64}=0.46875$.
- $M_4=0.25\,(0.125^2+0.375^2+0.625^2+0.875^2)=\dfrac{1+9+25+49}{256}=0.328125$.

Now increase the number of subintervals $n$ and observe the table:

| $n$ | $L_n$ | $R_n$ | $M_n$ |
|---|---|---|---|
| 4 | 0.21875 | 0.46875 | 0.328125 |
| 10 | 0.285 | 0.385 | 0.3325 |
| 100 | 0.32835 | 0.33835 | 0.333325 |

Answer these $4$ discovery questions from the table above:
1. What value are all three columns approaching?
2. For the same $n$, why do we always have $L_n < \dfrac{1}{3} < R_n$?
3. When $n$ increases by a factor of $10$ (from $10$ to $100$), by what factor does $R_n - L_n$ decrease?
4. Why does $M_n$ stay much closer to the target value than $L_n$ and $R_n$?

<details markdown="1">
<summary>Hints for analyzing the experiment</summary>

1. All three columns approach $\dfrac{1}{3} \approx 0.333333\dots$
2. Because $f(x) = x^2$ is **increasing** on $[0, 1]$, the value at the left endpoint is always the minimum on each subinterval and the value at the right endpoint is always the maximum, so the true area is trapped between $L_n$ and $R_n$.
3. At $n = 10$: $R_{10} - L_{10} = 0.1$; at $n = 100$: $R_{100} - L_{100} = 0.01$. The difference decreases by a factor of $10$, inversely proportional to $n$.
4. For the midpoint sum $M_n$, the excess area and the missing area on each subinterval nearly cancel each other out, causing the error to shrink much faster.

</details>
</div>

## 4. Formal Definitions and Theorems

Building on the rectangular partitioning intuition and the convergence behavior observed above, we state the general definition of a partition and a Riemann sum (without requiring the subintervals to have equal lengths).

<div class="textbook-definition" markdown="1">
**Definition 1 (Partition, Riemann sum).** A partition of $[a,b]$ is a sequence of points $a=x_0<x_1<\dots<x_n=b$. Put $\Delta x_i=x_i-x_{i-1}$ and choose sample points $\xi_i\in[x_{i-1},x_i]$. The sum

$$S=\sum_{i=1}^n f(\xi_i)\,\Delta x_i$$

is called the Riemann sum of $f$ for this partition and these sample points.
</div>

For a uniform partition: $\Delta x=\dfrac{b-a}n$, $x_i=a+i\Delta x$. The three common choices of sample points are:
- left sum $L_n$: $\xi_i=x_{i-1}$;
- right sum $R_n$: $\xi_i=x_i$;
- midpoint sum $M_n$: $\xi_i=\dfrac{x_{i-1}+x_i}2$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Upper and lower bounds for monotone functions).** Let $f$ be increasing on $[a,b]$ and let $A$ be the signed area under its graph. For the uniform partition into $n$ subintervals,

$$L_n\le A\le R_n,\qquad R_n-L_n=\frac{\bigl(f(b)-f(a)\bigr)(b-a)}n .$$

For a decreasing function $f$, swap the roles of $L_n$ and $R_n$.
</div>

## 5. Proofs and Mathematical Essence: Why Does It Work?

### Why is $R_n - L_n$ so simple?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** On $[x_{i-1},x_i]$ we have $f(x_{i-1})\le f(x)\le f(x_i)$, so the region under the graph on this subinterval contains the rectangle of height $f(x_{i-1})$ and lies inside the rectangle of height $f(x_i)$. Summing over all $n$ subintervals gives $L_n\le A\le R_n$.

Consider the difference:
$$R_n-L_n=\Delta x\sum_{i=1}^n\bigl(f(x_i)-f(x_{i-1})\bigr)=\Delta x\,\bigl(f(x_n)-f(x_0)\bigr)=\frac{b-a}n\bigl(f(b)-f(a)\bigr).$$
All intermediate terms $f(x_1), f(x_2), \dots, f(x_{n-1})$ cancel pairwise (a telescoping sum).
</div>

**Geometric meaning:** The difference $R_n - L_n$ is the total area of the "error boxes" trapped between the lower staircase and the upper staircase. Sliding all these error boxes horizontally into a single vertical column on the right stacks them neatly into **one rectangle** of width $\Delta x = \dfrac{b-a}{n}$ and height $f(b) - f(a)$!

Consequence: for a monotone function, the error of $L_n$ or $R_n$ is at most $\dfrac{\lvert f(b)-f(a)\rvert(b-a)}n$, shrinking like $1/n$.

### Computing exact limits via summation formulas

To turn approximations into exact values as $n \to \infty$, we use two basic summation formulas (proved by induction in lesson 00_04):

$$\sum_{i=1}^n i=\frac{n(n+1)}2,\qquad \sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}6 .$$

<div class="textbook-example" markdown="1">
**Example 2 (Exact area under $y=x^2$ on $[0,1]$).**

With the uniform partition $x_i=i/n$ and $\Delta x = 1/n$:

$$R_n=\sum_{i=1}^n\left(\frac in\right)^2\frac1n=\frac1{n^3}\cdot\frac{n(n+1)(2n+1)}6=\frac{(n+1)(2n+1)}{6n^2}\ \longrightarrow\ \frac26=\frac13 .$$

Similarly, $L_n=\dfrac{(n-1)(2n-1)}{6n^2}\to\dfrac13$. Since $L_n \le A \le R_n$ for all $n$, the squeeze theorem gives the exact area $\dfrac13$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Distance from the velocity table in the opening problem).**

With $\Delta t=10$:
- $L_5=10(0+6+10+13+15)=440\text{ m}$,
- $R_5=10(6+10+13+15+16)=600\text{ m}$.

Since the car accelerates throughout the $50$ seconds (assuming $v(t)$ is increasing), Theorem 1 guarantees that the true distance lies in $[440\text{ m}, 600\text{ m}]$. The average of the two sums gives the estimate $520\text{ m}$ (this is the trapezoidal rule, covered in lesson 04_05).
</div>

## Short video

{% include reel.html src="riemann-sums.mp4" caption="Left, right and midpoint Riemann sums of x² on [0, 2] for n from 4 to 2048, converging to 8/3; the trapezoid rule and Simpson's rule (two errors cancelling), computing the exact limit 8/3 with the sum of squares, signed area with f(x) = x² − 1, and arbitrary sample points still squeezed between the left and right sums (silent video, about 3 minutes 8 seconds)." %}

## 6. Applications

Every real-world problem of the form *"accumulating a rate of change over an interval"* leads to a Riemann sum. We group them into two familiar domains:

### Group A – Natural Sciences & Engineering (Physics)

As in Example 3, distance is the "area" under the velocity–time graph. By the exact same reasoning:
- **Electric charge** flowing through a wire is the area under the current graph $I(t)$ over time.
- **Mechanical work** done by a varying force $F(x)$ moving an object along a path is the area under the $F(x)$ graph over displacement.

### Group B – Economics & Machine Learning

- **Economics (Total cost from marginal cost):** A workshop's marginal cost is $C'(q)=50-0.2q$ (thousand VND per item) for $0\le q\le100$. The additional cost of producing from $0$ to $100$ items is approximated by the midpoint sum with $n=4$, $\Delta q=25$: midpoints $12.5,\ 37.5,\ 62.5,\ 87.5$ give

  $$M_4=25\,(47.5+42.5+37.5+32.5)=4000\ \text{thousand VND}.$$

  For a linear function, the midpoint sum is **exact** (Exercise 5).

- **Machine learning (AUC of the ROC curve):** The area under the ROC curve ($\text{AUC}$) measures the quality of a binary classifier. Because the curve is known only at discrete thresholds, $\text{AUC}$ is computed using a Riemann-type sum (specifically the trapezoidal rule, lesson 04_05).

## 7. Exercises and Extensions

**Tier 1 – Computational.**

1. Compute $L_4$ and $R_4$ for $f(x)=x^3$ on $[0,2]$. The true area is $4$; does it lie between the two sums?
2. Compute $R_n$ for $f(x)=x$ on $[0,1]$ and take the limit as $n\to\infty$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $\Delta x=0.5$. $L_4=0.5(0+0.125+1+3.375)=2.25$, $R_4=0.5(0.125+1+3.375+8)=6.25$. Yes: $2.25\le4\le6.25$, because $x^3$ is increasing.
2. $R_n=\dfrac1{n^2}\cdot\dfrac{n(n+1)}2=\dfrac{n+1}{2n}\to\dfrac12$ (area of a triangle).

</details>

**Tier 2 – Conceptual.**

3. For $f(x)=x^2$ on $[0,1]$, how large must $n$ be so that $R_n-L_n<0.01$?
4. Write the limit $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac1n\sqrt{\frac in}$ as the area under a graph and guess its value (computed exactly in lesson 04_03).
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $R_n-L_n=\dfrac{(1-0)(1-0)}n=\dfrac1n<0.01$ when $n\ge101$.
4. It is $R_n$ for $f(x)=\sqrt x$ on $[0,1]$. Its value is $\tfrac23$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Prove that for $f(x)=px+q$, the midpoint sum $M_n$ equals the true area for every $n$.
6. Prove that $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac{n}{n^2+i^2}$ is the area under $y=\dfrac1{1+x^2}$ on $[0,1]$. (The value is $\pi/4$, lesson 04_03.)
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. On each subinterval, the trapezoid under the line has area $\Delta x\cdot\dfrac{f(x_{i-1})+f(x_i)}2=\Delta x\,f(\text{midpoint})$ because $f$ is linear.
6. $\dfrac{n}{n^2+i^2}=\dfrac1n\cdot\dfrac1{1+(i/n)^2}$: this is $R_n$ for $\dfrac1{1+x^2}$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* Someone claims: *"The left sum $L_n$ is always less than the true area $A$, and the right sum $R_n$ is always greater than $A$."* When is this statement true, and when is it false? Give a counterexample.
8. *(Critical thinking)* A student partitions $[0, 1]$ into $n$ **unequal** subintervals: the first subinterval is always kept fixed as $[0, 0.5]$, while $[0.5, 1]$ is divided equally into $n-1$ subintervals. As $n \to \infty$, the number of rectangles tends to infinity; does the Riemann sum on this partition converge to the true area under $y = x^2$? Why or why not?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. It is only true when $f$ is **increasing** on $[a, b]$. If $f$ is decreasing (e.g., $f(x) = 1 - x$ on $[0, 1]$), the roles reverse: $R_n < A < L_n$. If $f$ is not monotone (e.g., $f(x) = \sin(\pi x)$ on $[0, 1]$), neither sum is guaranteed to stay above or below $A$.
8. **No.** Even as $n \to \infty$, the subinterval $[0, 0.5]$ keeps a fixed width of $0.5$ that never shrinks to $0$, so the rectangular approximation error on this piece does not vanish. This shows that convergence requires the **largest step size $\max_i \Delta x_i \to 0$** (lesson 04_02), not merely $n \to \infty$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* Explore the concepts of the **upper Darboux sum** $U(f, P)$ and **lower Darboux sum** $L(f, P)$ (where instead of choosing arbitrary sample points $\xi_i$, one takes $\sup$ and $\inf$ of $f$ on each subinterval). Prove that every Riemann sum for a partition $P$ is trapped between $L(f, P)$ and $U(f, P)$. What does this suggest for the general definition of the integral in lesson 04_02? (See [Darboux sums and the integrability criterion]({{ '/contents/en/chapter04/04_02_The_definite_integral_and_its_properties/' | relative_url }}#darboux-sums) in lesson 04_02.)
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. For every $\xi_i \in [x_{i-1}, x_i]$, we always have $\inf_{[x_{i-1},x_i]} f \le f(\xi_i) \le \sup_{[x_{i-1},x_i]} f$. Multiplying by $\Delta x_i > 0$ and summing yields $L(f, P) \le S(f, P, \xi) \le U(f, P)$. Whenever $U(f, P) - L(f, P) \to 0$, every Riemann sum is squeezed to the exact same unique limit!
{: start="9"}

</details>

**Supplementary Exercises (Demidovich Style).**

10. Evaluate $\displaystyle\lim_{n\to\infty}\frac{1}{n^4}\sum_{i=1}^n i^3$ by interpreting it as a Riemann sum of $f(x)=x^3$ on $[0,1]$.
11. For $f(x)=e^x$ on $[0,1]$ with a uniform partition of $n$ subintervals, find an explicit closed form for $R_n$ using a geometric series and compute $\displaystyle\lim_{n\to\infty} R_n$.
12. Express $\displaystyle\lim_{n\to\infty}\sum_{i=1}^{n-1}\frac{1}{\sqrt{n^2-i^2}}$ as a definite integral on $[0,1]$ and state its geometric meaning.
13. For $f(x)=x^2$ on $[0,1]$ with $n$ equal subintervals, show that $M_n < \dfrac{1}{3} < T_n$, where $T_n=\dfrac{L_n+R_n}{2}$ is the trapezoidal sum, and compute $T_n - M_n$ in terms of $n$.
14. Evaluate $\displaystyle\lim_{n\to\infty}\frac{1}{n}\sum_{i=1}^n \sin\frac{i\pi}{n}$ by relating it to the area under a curve on $[0,1]$.
15. Use the monotonicity of $f(x)=\dfrac{1}{1+x}$ on $[0,1]$ to prove the inequality:
$$\frac{1}{n+1}+\frac{1}{n+2}+\dots+\frac{1}{2n} < \ln 2 < \frac{1}{n}+\frac{1}{n+1}+\dots+\frac{1}{2n-1}.$$
{: start="10"}

<details markdown="1">
<summary>Answers and Hints</summary>

10. Rewrite as $\dfrac{1}{n}\sum_{i=1}^n \left(\dfrac{i}{n}\right)^3 = R_n \to \int_0^1 x^3\,dx = \dfrac{1}{4}$. (Direct summation via $\sum_{i=1}^n i^3 = \dfrac{n^2(n+1)^2}{4}$ agrees.)
11. With $\Delta x=\dfrac{1}{n}$, $R_n=\dfrac{1}{n}\sum_{i=1}^n e^{i/n}=\dfrac{1}{n}\cdot\dfrac{e^{1/n}(e-1)}{e^{1/n}-1}$. Since $n(e^{1/n}-1)\to 1$ and $e^{1/n}\to 1$, we get $R_n\to e-1$.
12. Factor out $\dfrac{1}{n}$: $\dfrac{1}{n}\sum_{i=1}^{n-1}\dfrac{1}{\sqrt{1-(i/n)^2}}\to \int_0^1 \dfrac{dx}{\sqrt{1-x^2}}=\dfrac{\pi}{2}$ (the area of a quarter unit disc, or $\arcsin 1$).
13. Direct computation gives $T_n=\dfrac{1}{3}+\dfrac{1}{6n^2}$ and $M_n=\dfrac{1}{3}-\dfrac{1}{12n^2}$, hence $M_n < \dfrac{1}{3} < T_n$ and $T_n-M_n=\dfrac{1}{4n^2}$.
14. This is $R_n$ for $f(x)=\sin(\pi x)$ on $[0,1]$, so the limit is $\int_0^1 \sin(\pi x)\,dx = \dfrac{2}{\pi}$.
15. Since $f(x)=\dfrac{1}{1+x}$ is decreasing on $[0,1]$, $R_n < \int_0^1 \dfrac{dx}{1+x} = \ln 2 < L_n$, where $R_n = \sum_{i=1}^n \dfrac{1}{n+i}$ and $L_n = \sum_{i=0}^{n-1} \dfrac{1}{n+i}$.
{: start="10"}

</details>

## Demidovich Corner: Limits of Sums via Definite Integrals

In Demidovich (Ch. 5, Sec. 2, Problems 1520+), limits of $n$-term sums are evaluated by factoring out $\dfrac{1}{n}$ to form a Riemann sum on $[0, 1]$:
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n f\!\left(\frac{k}{n}\right) = \int_0^1 f(x)\,dx.$$

<div class="textbook-example" markdown="1">
**Demidovich Example.** Evaluate $\lim_{n\to\infty}\left(\dfrac{1}{n+1} + \dfrac{1}{n+2} + \dots + \dfrac{1}{2n}\right)$.

Factoring out $\dfrac{1}{n}$ gives:
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n \frac{1}{1 + \tfrac{k}{n}} = \int_0^1 \frac{dx}{1 + x} = \Big[\ln(1+x)\Big]_0^1 = \ln 2.$$
</div>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Core idea:** The derivative measures instantaneous rate of change; a Riemann sum $\sum f(\xi_i)\Delta x_i$ accumulates that change into the signed area under a graph.
- **Three basic rules:** Left sum $L_n$, right sum $R_n$, and midpoint sum $M_n$ correspond to three sample-point choices; the midpoint sum is usually more accurate due to error cancellation on each half-interval.
- **Monotone functions:** The true area lies between $L_n$ and $R_n$, which differ by $\dfrac{\lvert f(b)-f(a)\rvert(b-a)}{n}$ (shrinking as $O(n^{-1})$).
- **Exact limits:** Combining uniform partitions with $\sum i$ and $\sum i^2$ formulas yields exact areas and evaluates Demidovich-style limits of sums.
</div>
