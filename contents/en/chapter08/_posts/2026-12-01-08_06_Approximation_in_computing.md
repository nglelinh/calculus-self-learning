---
layout: post
title: "Approximation in computing"
chapter: '08'
order: 6
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "How computers evaluate exp and sin: range reduction, polynomials, Horner's scheme; floating-point numbers, rounding and truncation error; catastrophic cancellation and how to avoid it."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain the steps a numerical library uses to evaluate $e^x$ and $\sin x$;
- evaluate polynomials with Horner's scheme;
- distinguish truncation error (from cutting a series) and rounding error (from floating-point numbers);
- choose a sensible step $h$ for numerical derivatives, and recognise and avoid catastrophic cancellation.

</div>

## Why this lesson

The previous lessons gave series that converge to exact values. But a computer can add only finitely many terms, and every operation rounds to about 16 digits. Understanding these two sources of error prevents very real bugs: a machine learning model producing `NaN`, a numerical derivative that is completely wrong, a root of a quadratic that is off by 25%.

## How a computer evaluates $e^x$

![Taylor truncation error decay on log10 scale]({{ site.baseurl }}/img/chapter08/08_06_numerical_approx_error.svg)
*Taylor truncation error for $e^1$ decays super-exponentially with polynomial degree $n$ on a $\log_{10}$ scale.*

Truncating $\sum\tfrac{x^n}{n!}$ directly is a poor idea for large $\vert x\vert $: it needs many terms, and large terms cause errors. Libraries use three steps.

1. **Range reduction.** Write $x=k\ln2+r$ with $k$ an integer and $\vert r\vert \le\tfrac{\ln2}2\approx0.347$. Then $e^x=2^k e^r$, and multiplying by $2^k$ in binary just adds to the exponent.
2. **A polynomial on a small interval.** On $\vert r\vert \le0.347$ the Taylor polynomial of degree 11 has error at most $\tfrac{e^{0.347}\,0.347^{12}}{12!}\approx9\times10^{-15}$, close to machine precision. (Real libraries use a slightly lower-degree "minimax" polynomial whose error is uniform over the interval.)
3. **Horner's scheme.** Evaluate $p(r)=c_0+c_1r+\cdots+c_nr^n$ as $c_0+r(c_1+r(c_2+\cdots+r\,c_n))$: only $n$ multiplications and $n$ additions.

<div class="textbook-example" markdown="1">
**Example 1.** $x=10$: $k=\operatorname{round}(10/\ln2)=14$, $r=10-14\ln2=0.29594$. The degree-11 Taylor polynomial of $e^r$ times $2^{14}=16384$ gives $22026.4657948067$, matching $e^{10}$ to 15 digits.
</div>

For $\sin x$, reduce modulo $\tfrac\pi2$: $x=k\tfrac\pi2+r$ with $\vert r\vert \le\tfrac\pi4$, then use $\pm\sin r$ or $\pm\cos r$ according to $k$ modulo 4.

## Floating-point numbers and rounding error

A `double` (IEEE 754) has the form $\pm1.b_1b_2\dots b_{52}\times2^e$. The gap between 1 and the next `double` is the **machine epsilon** $\varepsilon=2^{-52}\approx2.2\times10^{-16}$. Each operation returns the exact result rounded, with relative error at most $\tfrac\varepsilon2$.

<div class="textbook-example" markdown="1">
**Example 2.** In Python, `0.1 + 0.2` gives `0.30000000000000004`, because $0.1$ has no exact binary representation. And `1e16 + 1 - 1e16` gives `0.0`: at magnitude $10^{16}$ consecutive doubles are 2 apart, so the 1 is "swallowed". In `float16` (used to train neural networks), $\varepsilon\approx9.8\times10^{-4}$, so $1+0.0004$ rounds to 1.
</div>

## Truncation and rounding error together

The numerical derivative $D(h)=\tfrac{f(x+h)-f(x)}h$ has two errors.

- **Truncation:** by Taylor, $D(h)-f\'(x)=\tfrac h2f\'\'(c)$, which shrinks as $h$ shrinks.
- **Rounding:** $f(x+h)$ and $f(x)$ are each off by about $\varepsilon\vert f(x)\vert $; dividing by $h$ gives an error of about $\tfrac{2\varepsilon\vert f(x)\vert }h$, which grows as $h$ shrinks.

The total $E(h)\approx\tfrac h2\vert f\'\'\vert +\tfrac{2\varepsilon\vert f\vert }h$ is smallest at $h=2\sqrt{\varepsilon\vert f\vert /\vert f\'\'\vert }$, of order $\sqrt\varepsilon\approx10^{-8}$.

<div class="textbook-example" markdown="1">
**Example 3.** For $f=e^x$ at $x=1$, the error of $D(h)$ against $e$:

| $h$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ | $10^{-10}$ | $10^{-12}$ |
|---|---|---|---|---|---|
| error | $1.4\times10^{-4}$ | $1.4\times10^{-6}$ | $6.6\times10^{-9}$ | $1.5\times10^{-6}$ | $4.3\times10^{-4}$ |

Making $h$ smaller than $10^{-8}$ makes the result **worse**.
</div>

## Catastrophic cancellation

Subtracting two nearly equal numbers wipes out the leading correct digits and leaves only rounding "noise". The cure: transform the formula before computing, often with a Taylor expansion or an algebraic identity.

<div class="textbook-example" markdown="1">
**Example 4.**

- $1-\cos x$ at $x=10^{-8}$: the machine gives $0$, because $\cos x$ rounds to 1. Using $2\sin^2\tfrac x2$ (or $\tfrac{x^2}2$ by Taylor) gives the correct $5\times10^{-17}$.
- $\ln(1+x)$ and $e^x-1$ at $x=10^{-10}$: the direct formulas are wrong in the 8th digit. The functions `log1p` and `expm1` use Taylor expansions for small $x$ and are accurate.
- The small root of $x^2-10^8x+1=0$: the formula $\tfrac{b-\sqrt{b^2-4}}2$ gives $7.45\times10^{-9}$, 25% off. Rewriting it as $\tfrac{2}{b+\sqrt{b^2-4}}$ gives the correct $10^{-8}$.
- $e^{-20}$ from the series $\sum\tfrac{(-20)^n}{n!}$: the terms grow to about $4\times10^7$ and then cancel, giving $7.2\times10^{-10}$, off by a factor of 3. Computing $\tfrac1{e^{20}}$ (a series of positive terms) gives the correct $2.061\times10^{-9}$.
</div>

## Applications

**Machine learning: the log-sum-exp trick.** Softmax needs $\log\sum_ie^{x_i}$. With $x_i=1000$, $e^{1000}$ overflows to infinity. Let $m=\max x_i$ and use $\log\sum e^{x_i}=m+\log\sum e^{x_i-m}$: every exponent is $\le0$, so nothing overflows. Likewise, libraries compute the cross-entropy loss with `log1p` and `logsumexp` instead of the direct formula.

**Engineering: low-precision training.** Training in `float16`/`bfloat16` is faster and uses less memory, but the large $\varepsilon$ swallows small updates (example 2). So a `float32` copy of the weights is kept and the loss is multiplied by a scale factor (loss scaling).

## Exercises

**Basic.**

1. Write $p(x)=2x^3-3x^2+4x-5$ in Horner form and compute $p(2)$.
2. For $x=10^{-5}$, why is $\sqrt{1+x}-1$ inaccurate? Rewrite the formula.

<details markdown="1">
<summary>Answers</summary>

1. $-5+x(4+x(-3+2x))$; $p(2)=-5+2(4+2\cdot1)=7$.
2. It subtracts two numbers close to 1. Write $\tfrac{x}{\sqrt{1+x}+1}\approx\tfrac x2$.

</details>

**Intermediate.**

3. For the central difference $\tfrac{f(x+h)-f(x-h)}{2h}$ the truncation error is $\tfrac{h^2}6f\'\'\'(c)$. Of what order is the optimal $h$?
4. To compute $\sin x$ for $\vert x\vert \le\tfrac\pi4$ to $10^{-16}$ with a Taylor polynomial, what degree is needed?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Balance $h^2$ against $\tfrac\varepsilon h$: $h\sim\varepsilon^{1/3}\approx6\times10^{-6}$, with error of order $\varepsilon^{2/3}\approx4\times10^{-11}$.
4. We need $\tfrac{(\pi/4)^{n+1}}{(n+1)!}<10^{-16}$. Since $T_{15}=T_{16}$ (only odd powers), the error of $T_{15}$ is at most $\tfrac{(\pi/4)^{17}}{17!}\approx4.6\times10^{-17}$. Degree 15 suffices.
{: start="3"}

</details>

**Advanced.**

5. Why does Python's `math.exp(-20)` give the right answer while the direct series does not? Explain using the steps of "How a computer evaluates $e^x$".
6. The sample variance computed as $\tfrac1n\sum x_i^2-\bar x^2$ gives $0$ instead of $\tfrac23$ for the data $10^9+1,\ 10^9+2,\ 10^9+3$ (with other data it can even be negative). Explain, and suggest a stable method.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Range reduction: $-20=-29\ln2+r$ with small $\vert r\vert $; the series for $e^r$ has no cancellation, and multiplying by $2^{-29}$ is exact.
6. Two nearly equal numbers of size $10^{18}$ are subtracted and all correct digits are lost. Subtract the mean first, $\tfrac1n\sum(x_i-\bar x)^2$, or use Welford's algorithm.
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 8)

Ten Power Series, Taylor Expansion, and Fourier Series problems from Demidovich (Ch. 8, Sec. 2–4):

1. Find the interval of convergence of $\sum_{n=1}^\infty \dfrac{x^n}{n \cdot 2^n}$.
2. Find the interval of convergence of $\sum_{n=0}^\infty \dfrac{(x - 3)^n}{n!}$.
3. Expand $f(x) = \ln(1 + 2x)$ in a Maclaurin series up to $x^4$ and state $R$.
4. Expand $f(x) = \dfrac{1}{1 - x - 2x^2}$ in powers of $x$.
5. Evaluate $\lim_{x\to 0}\dfrac{\cos x - e^{-x^2/2}}{x^4}$ via Taylor polynomials.
6. Sum $\sum_{n=1}^\infty n x^{n-1}$ on $(-1, 1)$ via term-by-term differentiation.
7. Sum $\sum_{n=1}^\infty \dfrac{1}{n\cdot 2^n}$ by integrating $\sum_{n=0}^\infty t^n$ on $[0, 1/2]$.
8. Approximate $\int_0^1 e^{-x^2}\,dx$ using the first three terms of its Maclaurin series.
9. Find the Fourier series of $f(x) = x$ on $(-\pi, \pi)$.
10. Use the Fourier series of $f(x) = x^2$ on $[-\pi, \pi]$ to deduce $\sum_{n=1}^\infty \dfrac{1}{n^2} = \dfrac{\pi^2}{6}$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 8)</summary>

1. $[-2, 2)$.
2. $(-\infty, \infty)$.
3. $2x - 2x^2 + \tfrac{8}{3}x^3 - 4x^4 + o(x^4)$, $R = 1/2$.
4. $\sum_{n=0}^\infty \dfrac{2^{n+1}+(-1)^n}{3}x^n$ ($\lvert x\rvert < 1/2$).
5. $1/24 - 1/8 = -1/12$.
6. $(1 - x)^{-2}$.
7. $\ln 2$.
8. $1 - 1/3 + 1/10 = 23/30 \approx 0.767$.
9. $2\sum_{n=1}^\infty \dfrac{(-1)^{n-1}}{n}\sin(nx)$.
10. Set $x = \pi$ in $x^2 = \tfrac{\pi^2}{3} + 4\sum \tfrac{(-1)^n}{n^2}\cos(nx)$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Libraries evaluate $e^x$, $\sin x$ with range reduction, a polynomial on a small interval and Horner's scheme.
- A `double` has $\varepsilon=2^{-52}\approx2.2\times10^{-16}$; each operation has relative error at most $\tfrac\varepsilon2$.
- Truncation error falls as $h$ shrinks while rounding error grows; numerical derivatives are best at $h\sim\sqrt\varepsilon$.
- Avoid subtracting nearly equal numbers: transform the formula, use `log1p`, `expm1`, log-sum-exp.
</div>
