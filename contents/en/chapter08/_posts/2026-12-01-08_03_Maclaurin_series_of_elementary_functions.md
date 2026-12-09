---
layout: post
title: "Maclaurin series of elementary functions"
chapter: '08'
order: 3
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "Taylor series and when they equal the function; the expansions of e^x, sin x, cos x, ln(1+x), (1+x)^α; Euler's formula and computational uses."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write the Taylor series of a function and know when it converges to that function;
- remember and prove the expansions of $e^x$, $\sin x$, $\cos x$, $\ln(1+x)$, $(1+x)^\alpha$;
- combine known expansions by substitution, multiplication and addition;
- use expansions to compute approximate values.

</div>

## Why this lesson

A pocket calculator does not "know" $\sin$ or $\ln$; it only adds and multiplies. Maclaurin expansions turn elementary functions into power series, and the five expansions in this lesson are a table every engineer uses all the time.

## Taylor series

![Maclaurin polynomials for e^x]({{ site.baseurl }}/img/chapter08/08_03_maclaurin_exp_cos.svg)
*Maclaurin polynomials $T_1, T_2, T_3$ approximate $e^x$ near $0$ and converge everywhere on $\mathbb{R}$.*

<div class="textbook-definition" markdown="1">
**Definition.** If $f$ has derivatives of all orders at $a$, the **Taylor series** of $f$ at $a$ is $\displaystyle\sum_{n=0}^\infty\frac{f^{(n)}(a)}{n!}(x-a)^n$. When $a=0$ it is the **Maclaurin series**.
</div>

The Taylor series equals $f(x)$ exactly when the remainder $R_n(x)\to0$ (lesson 08_01). This is not automatic: the function $f(x)=e^{-1/x^2}$ (with $f(0)=0$) has all derivatives at 0 equal to 0, so its Maclaurin series is the zero series, which differs from $f$ at every $x\ne0$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If there is $M$ with $\vert f^{(n)}(t)\vert \le M$ for all $n$ and all $t$ in an interval $I$ containing $a$, then the Taylor series of $f$ converges to $f(x)$ for every $x\in I$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By theorem 1 of lesson 08_01, $\vert R_n(x)\vert \le\dfrac{M\vert x-a\vert ^{n+1}}{(n+1)!}$. For every number $r$, $\tfrac{r^{n}}{n!}\to0$ (it is the term of the convergent series $\sum\tfrac{r^n}{n!}$, lesson 07_03). So $R_n(x)\to0$.
</div>

## The five basic expansions

<div class="content-box insight-box textbook-block" markdown="1">
**Table of Maclaurin series.**

$$e^x=\sum_{n=0}^\infty\frac{x^n}{n!}=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots\qquad(x\in\mathbb R)$$

$$\sin x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n+1}}{(2n+1)!}=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\qquad(x\in\mathbb R)$$

$$\cos x=\sum_{n=0}^\infty\frac{(-1)^nx^{2n}}{(2n)!}=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots\qquad(x\in\mathbb R)$$

$$\ln(1+x)=\sum_{n=1}^\infty\frac{(-1)^{n+1}x^n}{n}=x-\frac{x^2}2+\frac{x^3}3-\cdots\qquad(-1<x\le1)$$

$$(1+x)^\alpha=\sum_{n=0}^\infty\binom\alpha nx^n=1+\alpha x+\frac{\alpha(\alpha-1)}{2!}x^2+\cdots\qquad(|x|<1)$$

with $\binom\alpha n=\dfrac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}$.
</div>

**Why.** For $e^x$: on $[-r,r]$ every derivative is bounded by $e^r$; use theorem 1. For $\sin$, $\cos$: every derivative is bounded by 1. For $\ln(1+x)$: the derivatives $f^{(n)}(0)=(-1)^{n+1}(n-1)!$ give the coefficients; the easiest proof that the series converges to the function is by integrating the geometric series, in lesson 08_04. For $(1+x)^\alpha$: the coefficients come from $f^{(n)}(0)=\alpha(\alpha-1)\cdots(\alpha-n+1)$; the ratio of coefficients $\tfrac{\alpha-n}{n+1}\to-1$, so $R=1$ (when $\alpha$ is not a natural number). When $\alpha$ is a natural number the series stops and we get the binomial theorem.

{% include interactive-frame.html path="interactives/chapter08/taylor-polynomial-en.html" title="Maclaurin polynomials of elementary functions" description="Keep a = 0, raise n and compare sin x, eˣ with ln(1 + x), arctan x." height="720px" %}

## Examples

<div class="textbook-example" markdown="1">
**Example 1 (Computing $\cos0.2$).** $\cos0.2\approx1-\tfrac{0.04}2+\tfrac{0.0016}{24}=0.9800667$. The series alternates with decreasing terms, so the error is at most the next term $\tfrac{0.2^6}{720}=8.9\times10^{-8}$ (lesson 07_04). The true value is $0.98006658$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Computing $\ln2$ quickly).** The series $1-\tfrac12+\tfrac13-\cdots$ converges very slowly: 10 terms give only $0.6456$. Subtract two expansions:

$$\ln\frac{1+x}{1-x}=\ln(1+x)-\ln(1-x)=2\left(x+\frac{x^3}3+\frac{x^5}5+\cdots\right).$$

Choose $x=\tfrac13$ so that $\tfrac{1+x}{1-x}=2$: four terms give $2\left(\tfrac13+\tfrac1{81}+\tfrac1{1215}+\tfrac1{15309}\right)=0.693135$, an error of $1.2\times10^{-5}$ from $\ln2=0.693147$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Combining expansions).** Substitution: $e^{-x^2}=1-x^2+\tfrac{x^4}{2}-\tfrac{x^6}6+\cdots$. Multiplication, up to degree 3:

$$e^x\sin x=\left(1+x+\tfrac{x^2}2+\tfrac{x^3}6\right)\left(x-\tfrac{x^3}6\right)+o(x^3)=x+x^2+\tfrac{x^3}3+o(x^3).$$

</div>

## Euler's formula

Replace $x$ by $ix$ (with $i^2=-1$) in the series for $e^x$ and separate the even and odd parts:

$$e^{ix}=\left(1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots\right)+i\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\right)=\cos x+i\sin x .$$

With $x=\pi$: $e^{i\pi}+1=0$. This formula underlies alternating current, signal processing and Fourier series (lesson 08_05).

## Short video

{% include reel.html src="taylor-hugs-sine.mp4" caption="Maclaurin polynomials of degree 1, 3, 5, …, 17 hug the sine graph in turn, the matching region widening; the polynomials at x = π approaching sin π = 0, coefficients from derivatives at 0 divided by n!, the error bound |x|⁵/5! for P₃, the cosine series with only even powers (and differentiating the sine series term by term), and why the series still converges at x = 10 once n! beats 10ⁿ (silent video, about 3 minutes 8 seconds)." %}

{% include reel.html src="euler-formula-series.mp4" caption="Euler's formula from series: the terms of e^(ix) form a polyline in the complex plane, the real part gives cos, the imaginary part sin, and the end point rotates on the unit circle; multiplication adds angles (giving the angle-sum formulas), the spiral e^((a + i)t) and damped oscillation, the n-th roots of unity, and e^(iπ) + 1 = 0 (silent video, about 3 minutes 3 seconds)." %}

## Applications

**Physics: relativistic kinetic energy.** The kinetic energy of a mass $m$ at speed $v$ is $mc^2(\gamma-1)$ with $\gamma=(1-v^2/c^2)^{-1/2}$. The binomial expansion with $\alpha=-\tfrac12$ gives

$$\gamma=1+\frac12\frac{v^2}{c^2}+\frac38\frac{v^4}{c^4}+\cdots\quad\Rightarrow\quad mc^2(\gamma-1)=\frac12mv^2+\frac38m\frac{v^4}{c^2}+\cdots$$

The first term is Newton's kinetic energy. At $v=0.1c$: $\gamma-1=0.0050378$, and two terms give $0.0050375$.

**Machine learning: activation functions near 0.** Near 0, $\tanh x=x-\tfrac{x^3}3+\cdots$ and the sigmoid $\sigma(x)=\tfrac12+\tfrac x4-\tfrac{x^3}{48}+\cdots$ are almost linear. That is why a deep network with these activations and very small initial weights behaves almost like a linear map.

## Exercises

**Basic.**

1. Write the Maclaurin series of $x\cos x$ and $\dfrac1{1+x}$.
2. Write the first 4 terms of $\sqrt{1+x}$.

<details markdown="1">
<summary>Answers</summary>

1. $x-\tfrac{x^3}2+\tfrac{x^5}{24}-\cdots$; $1-x+x^2-x^3+\cdots$ ($\vert x\vert <1$).
2. $1+\tfrac x2-\tfrac{x^2}8+\tfrac{x^3}{16}$.

</details>

**Intermediate.**

3. Compute $\displaystyle\lim_{x\to0}\frac{x-\ln(1+x)}{x^2}$ and $\displaystyle\lim_{x\to0}\frac{\sin x-x\cos x}{x^3}$.
4. Compute $e^{-0.5}$ with error below $10^{-3}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\tfrac12$; $-\tfrac16+\tfrac12=\tfrac13$.
4. Alternating series: $1-0.5+0.125-0.020833+0.002604=0.60677$, next term $0.00026$. The true value is $0.60653$.
{: start="3"}

</details>

**Advanced.**

5. Show that every derivative of $f(x)=e^{-1/x^2}$ ($f(0)=0$) at 0 is 0.
6. Use Euler's formula to derive $\cos(a+b)$ and $\sin(a+b)$ from $e^{i(a+b)}=e^{ia}e^{ib}$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. For $x\ne0$, by induction $f^{(n)}(x)=P_n(1/x)e^{-1/x^2}$ with $P_n$ a polynomial. With $t=1/x$, $t^ke^{-t^2}\to0$. At 0 use the definition of the derivative and the same limit.
6. Multiply $(\cos a+i\sin a)(\cos b+i\sin b)$ and compare real and imaginary parts.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Find the Maclaurin series of $\cosh x = \dfrac{e^x + e^{-x}}{2}$ and $\sinh x = \dfrac{e^x - e^{-x}}{2}$, along with their radii of convergence.
8. Expand $f(x) = \dfrac{1}{\sqrt{1 - x^2}}$ as a Maclaurin series up to the $x^6$ term using the binomial series.
9. Expand $f(x) = \ln\dfrac{1 + x}{1 - x}$ as a Maclaurin series and state its interval of convergence.
10. Expand $f(x) = \dfrac{x}{1 - 3x + 2x^2}$ as a power series around $x = 0$ (give the general term and the first $4$ terms).
11. Expand $f(x) = e^x \cos x$ up to $x^4$ by multiplying series or using Euler's formula.
12. Compute $f^{(10)}(0)$ for $f(x) = x^2 e^{-x^2}$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $\cosh x = \sum_{k=0}^\infty \frac{x^{2k}}{(2k)!}$ and $\sinh x = \sum_{k=0}^\infty \frac{x^{2k+1}}{(2k+1)!}$, both with $R = \infty$.
8. Apply $(1+u)^{-1/2} = 1 - \frac{1}{2}u + \frac{3}{8}u^2 - \frac{5}{16}u^3 + \cdots$ with $u = -x^2$: $1 + \frac{1}{2}x^2 + \frac{3}{8}x^4 + \frac{5}{16}x^6 + \cdots$ ($R = 1$).
9. $\ln(1+x) - \ln(1-x) = 2\sum_{k=0}^\infty \frac{x^{2k+1}}{2k+1}$, convergent on $(-1, 1)$.
10. Partial fractions give $\frac{1}{1-2x} - \frac{1}{1-x} = \sum_{n=1}^\infty (2^n - 1)x^n = x + 3x^2 + 7x^3 + 15x^4 + \cdots$ ($R = \frac{1}{2}$).
11. $e^x \cos x = \operatorname{Re}\big(e^{(1+i)x}\big) = 1 + x - \frac{x^3}{3} - \frac{x^4}{6} + \cdots$
12. $x^2 e^{-x^2} = \sum_{k=0}^\infty \frac{(-1)^k}{k!} x^{2k+2}$. The $x^{10}$ coefficient corresponds to $k = 4$, giving $\frac{1}{4!} = \frac{1}{24}$, so $f^{(10)}(0) = \frac{10!}{24} = 151200$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A Taylor series equals the function when $R_n\to0$; uniformly bounded derivatives suffice.
- $e^x$, $\sin x$, $\cos x$ converge on $\mathbb R$; $\ln(1+x)$ on $(-1,1]$; $(1+x)^\alpha$ for $\vert x\vert <1$.
- Substitute, multiply and subtract known expansions instead of computing derivatives.
- $e^{ix}=\cos x+i\sin x$.
</div>
