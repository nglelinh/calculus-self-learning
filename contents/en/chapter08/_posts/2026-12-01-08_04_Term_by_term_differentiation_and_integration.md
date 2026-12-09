---
layout: post
title: "Term-by-term differentiation and integration"
chapter: '08'
order: 4
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "Differentiating and integrating power series term by term inside the interval of convergence; the arctan series and computing π; integrals without elementary antiderivatives; summing numerical series."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- differentiate and integrate power series term by term, knowing that the radius of convergence is unchanged;
- derive the expansions of $\ln(1+x)$ and $\arctan x$ from the geometric series;
- approximate integrals without elementary antiderivatives, such as $\int_0^1e^{-x^2}dx$;
- sum numerical series such as $\sum\tfrac n{2^n}$ and $\sum\tfrac1{n2^n}$.

</div>

## Why this lesson

The antiderivative of $e^{-x^2}$ (the normal curve of statistics) or of $\tfrac{\sin x}x$ cannot be written with elementary functions (lesson 04_04). Their expansions can, and integrating a power series is as easy as integrating a polynomial. This lesson makes that rigorous.

## The main theorem

![Term-by-term integration for arctan(x)]({{ site.baseurl }}/img/chapter08/08_04_term_by_term_ops.svg)
*Term-by-term integration of $\frac{1}{1+t^2}$ yields the power series for $\arctan x$.*

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Suppose $f(x)=\sum_{n=0}^\infty c_n(x-a)^n$ has radius of convergence $R>0$. Then on $(a-R,a+R)$:

1. $f$ is differentiable and $f\'(x)=\sum_{n=1}^\infty nc_n(x-a)^{n-1}$;
2. $\displaystyle\int_a^xf(t)\,dt=\sum_{n=0}^\infty\frac{c_n}{n+1}(x-a)^{n+1}$;

and both new series have radius of convergence $R$.
</div>

<div class="textbook-proof" markdown="1">
**Proof sketch.** *The radius.* Take $0<\vert x-a\vert <r<R$. Since $\sum\vert c_n\vert r^n$ converges, $\vert c_n\vert r^n\le M$. Then $\vert nc_n(x-a)^{n-1}\vert \le\tfrac Mr\,n\,q^{n-1}$ with $q=\tfrac{\vert x-a\vert }r<1$, and $\sum nq^{n-1}$ converges (ratio test). Conversely, $\vert c_n(x-a)^n\vert \le\vert x-a\vert \cdot\vert nc_n(x-a)^{n-1}\vert $ for $n\ge1$, so the derived series cannot converge where the original diverges. The same argument works for the integrated series.

*The derivative really is the derived series.* We must swap a limit and an infinite sum; this is valid because a power series converges uniformly on every interval $[a-r,a+r]$ with $r<R$ (lesson 08_05). So term-by-term integration is valid, and the derivative part follows from the fundamental theorem of calculus applied to the derived series.
</div>

Consequence: $f$ has derivatives of all orders and $c_n=\tfrac{f^{(n)}(a)}{n!}$. So **every power series is the Taylor series of its sum**, and the expansion is unique: however it is found, the coefficients are the same.

## New expansions from the geometric series

<div class="textbook-example" markdown="1">
**Example 1 ($\ln(1+x)$).** For $\vert t\vert <1$, $\tfrac1{1+t}=\sum(-1)^nt^n$. Integrating from 0 to $x$:

$$\ln(1+x)=\sum_{n=0}^\infty\frac{(-1)^nx^{n+1}}{n+1}=x-\frac{x^2}2+\frac{x^3}3-\cdots,\qquad|x|<1 .$$

At $x=1$ the series converges by Leibniz, and Abel's theorem (which we accept) says the sum equals the limit of the function: $\ln2=1-\tfrac12+\tfrac13-\cdots$, as in lesson 07_04.
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($\arctan x$ and $\pi$).** Integrating $\tfrac1{1+t^2}=\sum(-1)^nt^{2n}$:

$$\arctan x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1}}{2n+1}=x-\frac{x^3}3+\frac{x^5}5-\cdots,\qquad|x|\le1 .$$

At $x=1$: $\tfrac\pi4=1-\tfrac13+\tfrac15-\cdots$ (the Leibniz series), but 1000 terms give only $\pi\approx3.1406$. Machin's formula $\tfrac\pi4=4\arctan\tfrac15-\arctan\tfrac1{239}$ converges far faster: 5 terms for $\arctan\tfrac15$ and 2 terms for $\arctan\tfrac1{239}$ already give $\pi$ with error $3\times10^{-8}$. Programs that compute trillions of digits of $\pi$ use ideas of the same kind.
</div>

## Integrals without elementary antiderivatives

<div class="textbook-example" markdown="1">
**Example 3.** From $e^{-x^2}=\sum\tfrac{(-1)^nx^{2n}}{n!}$:

$$\int_0^1e^{-x^2}dx=\sum_{n=0}^\infty\frac{(-1)^n}{n!\,(2n+1)}=1-\frac13+\frac1{10}-\frac1{42}+\frac1{216}-\frac1{1320}+\cdots$$

Six terms give $0.746729$; the series alternates, so the error is at most $\tfrac1{6!\cdot13}=1.1\times10^{-4}$. The true value is $0.746824$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (The sine integral).** $\displaystyle\int_0^1\frac{\sin x}x\,dx=\sum_{n=0}^\infty\frac{(-1)^n}{(2n+1)!\,(2n+1)}=1-\frac1{18}+\frac1{600}-\frac1{35280}+\cdots\approx0.946083 .$
</div>

## Summing numerical series

<div class="textbook-example" markdown="1">
**Example 5.** Differentiate $\sum_{n\ge0}x^n=\tfrac1{1-x}$ and multiply by $x$: $\sum_{n\ge1}nx^n=\dfrac x{(1-x)^2}$. At $x=\tfrac12$: $\sum\tfrac n{2^n}=2$.

Put $x=-\tfrac12$ into $\ln(1+x)$ and change sign: $\sum_{n\ge1}\dfrac1{n2^n}=-\ln\left(1-\tfrac12\right)=\ln2$.
</div>

## Applications

**Statistics: the error function.** The probability that a standard normal variable lies in $[-z,z]$ is $\operatorname{erf}(z/\sqrt2)$, where $\operatorname{erf}(x)=\tfrac2{\sqrt\pi}\int_0^xe^{-t^2}dt=\tfrac2{\sqrt\pi}\sum\tfrac{(-1)^nx^{2n+1}}{n!(2n+1)}$. Numerical libraries use this series for small $x$ and an asymptotic expansion for large $x$.

**Probability: the mean of the geometric distribution.** If each trial succeeds with probability $p$, the number of trials $N$ until success has $P(N=n)=(1-p)^{n-1}p$. Its mean is $\sum n(1-p)^{n-1}p=p\cdot\tfrac1{(1-(1-p))^2}=\tfrac1p$, by differentiating the geometric series. For example, rolling a die until a 6 takes 6 rolls on average.

## Exercises

**Basic.**

1. From $\tfrac1{1-x}=\sum x^n$, expand $\tfrac1{(1-x)^2}$ and $\tfrac1{(1-x)^3}$.
2. Expand $\int_0^x\cos(t^2)\,dt$ (a Fresnel integral) up to degree 9.

<details markdown="1">
<summary>Answers</summary>

1. $\sum(n+1)x^n$; $\sum\tfrac{(n+1)(n+2)}2x^n$.
2. $x-\tfrac{x^5}{10}+\tfrac{x^9}{216}-\cdots$.

</details>

**Intermediate.**

3. Compute $\sum_{n\ge1}\dfrac{n^2}{2^n}$.
4. Compute $\displaystyle\int_0^{0.5}\frac{dx}{1+x^4}$ with error below $10^{-4}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Differentiate $\sum nx^n=\tfrac x{(1-x)^2}$ and multiply by $x$: $\sum n^2x^n=\tfrac{x(1+x)}{(1-x)^3}$. At $x=\tfrac12$: $6$.
4. $\sum(-1)^n\tfrac{0.5^{4n+1}}{4n+1}=0.5-0.00625+0.000217-\cdots\approx0.49397$; the next term is $\approx9.4\times10^{-6}$.
{: start="3"}

</details>

**Advanced.**

5. Find the function $f$ with expansion $\sum_{n\ge0}\dfrac{x^{2n+1}}{2n+1}$ on $(-1,1)$.
6. Show that $y=\sum\tfrac{x^n}{n!}$ satisfies $y\'=y$, $y(0)=1$, and deduce $y=e^x$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Differentiating gives $\sum x^{2n}=\tfrac1{1-x^2}$, so $f(x)=\tfrac12\ln\tfrac{1+x}{1-x}=\operatorname{artanh}x$.
6. Term-by-term differentiation gives the same series back. Let $g=ye^{-x}$: $g\'=0$, $g(0)=1$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Starting from $\dfrac{1}{\sqrt{1 - t^2}} = \displaystyle\sum_{k=0}^{\infty} \frac{(2k)!}{4^k (k!)^2}\,t^{2k}$ ($\lvert t\rvert < 1$), find the Maclaurin series of $\arcsin x$.
8. Sum $\displaystyle\sum_{n=1}^{\infty} n^2 x^n$ for $\lvert x\rvert < 1$ via term-by-term differentiation.
9. Evaluate $\displaystyle\sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n \cdot 2^n}$ and $\displaystyle\sum_{n=0}^{\infty} \frac{1}{(2n+1)\,3^{2n+1}}$.
10. Approximate $\displaystyle\int_0^{1/2} \frac{\ln(1+x)}{x}\,dx$ to within $10^{-3}$ by term-by-term integration.
11. Find the power series of $\displaystyle\int_0^x \frac{\sin t}{t}\,dt$ and estimate $\displaystyle\int_0^1 \frac{\sin t}{t}\,dt$ using the first $3$ terms.
12. Verify that the Bessel function $J_0(x) = \displaystyle\sum_{k=0}^{\infty} \frac{(-1)^k}{(k!)^2}\left(\frac{x}{2}\right)^{2k}$ satisfies $x^2 y'' + x y' + x^2 y = 0$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Integrate term-by-term from $0$ to $x$: $\arcsin x = \sum_{k=0}^\infty \frac{(2k)!}{4^k (k!)^2 (2k+1)} x^{2k+1} = x + \frac{x^3}{6} + \frac{3x^5}{40} + \cdots$
8. Differentiating $\sum_{n=1}^\infty n x^n = \frac{x}{(1-x)^2}$ and multiplying by $x$ yields $\sum_{n=1}^\infty n^2 x^n = \frac{x(1+x)}{(1-x)^3}$.
9. First sum is $\ln(1+x)$ at $x = \frac{1}{2}$, i.e. $\ln\frac{3}{2}$. Second sum is $\frac{1}{2}\ln\frac{1+x}{1-x}$ at $x = \frac{1}{3}$, i.e. $\frac{1}{2}\ln 2$.
10. $\int_0^{1/2} \frac{\ln(1+x)}{x}\,dx = \sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^2 2^n}$. Since the $6$th term is $\frac{1}{36\cdot 64} \approx 4.3\times 10^{-4} < 10^{-3}$, the first $5$ terms give $\approx 0.4487$.
11. $\sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{(2k+1)(2k+1)!}$; at $x=1$, the first $3$ terms give $1 - \frac{1}{18} + \frac{1}{600} \approx 0.9461$.
12. Differentiate term-by-term: $x^2 J_0'' + x J_0' = \sum_{k=1}^\infty \frac{(-1)^k (2k)^2}{(k!)^2 2^{2k}} x^{2k} = \sum_{k=1}^\infty \frac{(-1)^k}{((k-1)!)^2 2^{2k-2}} x^{2k} = -x^2 J_0(x)$ via $m = k - 1$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Inside the interval of convergence a power series can be differentiated and integrated term by term; the radius is unchanged.
- Every power series is the Taylor series of its sum; expansions are unique.
- From the geometric series: $\ln(1+x)$, $\arctan x$, $\sum nx^n=\tfrac x{(1-x)^2}$.
- Integrating series gives values of $\int e^{-x^2}$, $\int\tfrac{\sin x}x$ and the error function.
</div>
