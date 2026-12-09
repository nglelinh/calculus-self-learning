---
layout: post
title: "Uniform convergence and Fourier series (introduction)"
chapter: '08'
order: 5
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "Pointwise and uniform convergence of sequences of functions; the Weierstrass M-test; uniform limits preserve continuity and integrals; the Fourier series of a square wave and the Gibbs phenomenon."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- distinguish pointwise and uniform convergence of a sequence of functions;
- use the Weierstrass M-test to prove that a series of functions converges uniformly;
- know that uniform convergence lets limits pass through continuity and integrals;
- compute the Fourier coefficients of a square wave and explain the Gibbs phenomenon.

</div>

## Why this lesson

In lesson 08_04 we swapped "integral" and "infinite sum". Such swaps are not always valid. This lesson gives a safe condition, uniform convergence, and then introduces a second very important kind of series of functions: Fourier series, which write a periodic function as a sum of $\sin$ and $\cos$ waves.

## Pointwise and uniform convergence

![Fourier series and Gibbs phenomenon]({{ site.baseurl }}/img/chapter08/08_05_fourier_gibbs.svg)
*Fourier partial sums of a square wave exhibit a persistent $\approx 9\%$ Gibbs overshoot near the jump discontinuity.*

<div class="textbook-definition" markdown="1">
**Definition.** A sequence of functions $f_n$ on a set $I$:

**converges pointwise** to $f$ if $f_n(x)\to f(x)$ for each $x\in I$;

**converges uniformly** to $f$ if $\displaystyle\sup_{x\in I}\vert f_n(x)-f(x)\vert \to0$, that is, for every $\varepsilon>0$ there is $N$ (independent of $x$) with $\vert f_n(x)-f(x)\vert <\varepsilon$ for all $n\ge N$ and all $x\in I$.
</div>

Picture: uniform convergence means that for large $n$ the whole graph of $f_n$ lies in a "tube" of width $2\varepsilon$ around the graph of $f$.

<div class="textbook-example" markdown="1">
**Example 1.** $f_n(x)=x^n$ on $[0,1]$ converges pointwise to $f(x)=0$ for $x<1$ and $f(1)=1$. The limit is **not continuous**, although every $f_n$ is. The convergence is not uniform: $\sup_{[0,1)}x^n=1$ for every $n$. On $[0,0.9]$ it converges uniformly to 0, since $\sup=0.9^n\to0$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (An integral that cannot be swapped).** $f_n(x)=nxe^{-nx^2}$ on $[0,1]$ converges pointwise to 0, but $\int_0^1f_n\,dx=\tfrac{1-e^{-n}}2\to\tfrac12\ne0$. The peak of $f_n$ has height $\sqrt{n/2}\,e^{-1/2}$, ever taller and narrower.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f_n\to f$ uniformly on $[a,b]$ and every $f_n$ is continuous, then $f$ is continuous and $\displaystyle\int_a^bf_n\,dx\to\int_a^bf\,dx$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** *Continuity.* Given $\varepsilon>0$, choose $n$ with $\sup\vert f_n-f\vert <\tfrac\varepsilon3$. Since $f_n$ is continuous at $x_0$, there is $\delta$ with $\vert f_n(x)-f_n(x_0)\vert <\tfrac\varepsilon3$ when $\vert x-x_0\vert <\delta$. Then

$$|f(x)-f(x_0)|\le|f(x)-f_n(x)|+|f_n(x)-f_n(x_0)|+|f_n(x_0)-f(x_0)|<\varepsilon .$$

*Integrals.* $\left\lvert\int_a^b(f_n-f)\right\rvert\le(b-a)\sup\vert f_n-f\vert \to0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Weierstrass M-test).** If $\vert u_n(x)\vert \le M_n$ for all $x\in I$ and $\sum M_n$ converges, then $\sum u_n(x)$ converges uniformly (and absolutely) on $I$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** The series converges absolutely at each $x$ by comparison. The remainder satisfies $\left\lvert\sum_{n>N}u_n(x)\right\rvert\le\sum_{n>N}M_n$, a number independent of $x$ that tends to 0.
</div>

**Consequence for power series.** If $\sum c_nx^n$ has radius $R$ and $0<r<R$, then on $[-r,r]$ we have $\vert c_nx^n\vert \le\vert c_n\vert r^n=M_n$ with $\sum M_n$ convergent. So a power series converges uniformly on every closed interval inside its interval of convergence: this is why the computations of lesson 08_04 are valid.

## The Fourier series of a square wave

A $2\pi$-periodic function can (under suitable conditions) be written as

$$f(x)=\frac{a_0}2+\sum_{n=1}^\infty\big(a_n\cos nx+b_n\sin nx\big),\qquad a_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos nx\,dx,\quad b_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\sin nx\,dx .$$

The coefficient formulas come from orthogonality: $\int_{-\pi}^{\pi}\sin mx\sin nx\,dx=0$ for $m\ne n$ and $\pi$ for $m=n$ (likewise for $\cos$, and $\int\sin mx\cos nx=0$). Multiplying both sides by $\sin nx$ and integrating leaves only the $n$-th term.

<div class="textbook-example" markdown="1">
**Example 3 (The square wave).** Let $f(x)=-1$ on $(-\pi,0)$ and $f(x)=1$ on $(0,\pi)$, repeated periodically. The function is odd, so $a_n=0$, and

$$b_n=\frac2\pi\int_0^\pi\sin nx\,dx=\frac{2}{n\pi}(1-\cos n\pi)=\begin{cases}\dfrac4{n\pi}&n\text{ odd}\\0&n\text{ even.}\end{cases}$$

So

$$f(x)=\frac4\pi\left(\sin x+\frac{\sin3x}3+\frac{\sin5x}5+\cdots\right).$$

At $x=\tfrac\pi2$: $1=\tfrac4\pi\left(1-\tfrac13+\tfrac15-\cdots\right)$, the Leibniz series for $\tfrac\pi4$ from lesson 08_04 again.
</div>

**The Gibbs phenomenon.** Every partial sum is continuous while the square wave jumps at $x=0$. By theorem 1 the series cannot converge uniformly on an interval containing the jump. What the graph shows: near the jump the partial sums always overshoot to about $1.179$ (about $9\%$ of the jump of 2), however many terms we take. The overshoot gets narrower, not lower. (A computation with 50 odd terms gives a maximum of $1.1790$.)

{% include interactive-frame.html path="interactives/chapter08/fourier-partial-sums-en.html" title="Fourier partial sums and the Gibbs phenomenon" description="Add harmonics; compare the square wave (not uniform) with the triangle wave (uniform)." height="720px" %}

## Applications

**Sound and signals.** A musical note is a sum of a fundamental frequency and its harmonics $2f,3f,\dots$; the Fourier coefficients determine the timbre. A square wave has only odd harmonics with amplitudes $\tfrac1n$ and sounds "buzzy", like a clarinet. A low-pass filter removes the high harmonics, i.e. truncates the Fourier series.

**Machine learning: positional encoding.** A transformer encodes the position $p$ of a token by the vector $\big(\sin(\omega_kp),\cos(\omega_kp)\big)_k$ with many frequencies $\omega_k$, the same idea as a Fourier series: different frequencies describe position at different scales.

## Exercises

**Basic.**

1. Does $f_n(x)=\tfrac{x}{n}$ converge uniformly on $[0,1]$? On $\mathbb R$?
2. Show that $\sum\dfrac{\sin nx}{n^2}$ converges uniformly on $\mathbb R$ and that its sum is continuous.

<details markdown="1">
<summary>Answers</summary>

1. On $[0,1]$: $\sup=\tfrac1n\to0$, uniform. On $\mathbb R$: $\sup=\infty$, not uniform (though it converges pointwise to 0).
2. The M-test with $M_n=\tfrac1{n^2}$; theorem 1.

</details>

**Intermediate.**

3. Find the Fourier series of $f(x)=x$ on $(-\pi,\pi)$.
4. Use exercise 3 at $x=\tfrac\pi2$ to recover the Leibniz series.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $f$ is odd, $b_n=\tfrac2\pi\int_0^\pi x\sin nx\,dx=\tfrac{2(-1)^{n+1}}n$. So $x=2\left(\sin x-\tfrac{\sin2x}2+\tfrac{\sin3x}3-\cdots\right)$.
4. $\sin\tfrac{n\pi}2$ is $1,0,-1,0,\dots$: $\tfrac\pi2=2\left(1-\tfrac13+\tfrac15-\cdots\right)$.
{: start="3"}

</details>

**Advanced.**

5. Parseval's identity says $\tfrac1\pi\int_{-\pi}^{\pi}f^2=\tfrac{a_0^2}2+\sum(a_n^2+b_n^2)$. Apply it to the square wave to compute $\sum\tfrac1{(2k+1)^2}$, then deduce $\sum\tfrac1{n^2}=\tfrac{\pi^2}6$.
6. Show that $\int_{-\pi}^{\pi}\sin mx\sin nx\,dx=0$ for distinct positive integers $m\ne n$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. The left side is 2. The right side is $\tfrac{16}{\pi^2}\sum\tfrac1{(2k+1)^2}$, so $\sum\tfrac1{(2k+1)^2}=\tfrac{\pi^2}8$. With $S=\sum\tfrac1{n^2}$: $S=\tfrac{\pi^2}8+\tfrac S4$, so $S=\tfrac{\pi^2}6$.
6. $\sin mx\sin nx=\tfrac12\big(\cos(m-n)x-\cos(m+n)x\big)$, and $\int_{-\pi}^{\pi}\cos kx\,dx=0$ for $k\ne0$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Consider $f_n(x) = \dfrac{nx}{1 + n^2 x^2}$ on $[0, 1]$. Does it converge pointwise to $0$? Does it converge uniformly on $[0, 1]$?
8. Use the Weierstrass M-test to show that $\displaystyle\sum_{n=1}^{\infty} \frac{\cos(nx)}{n^2 + 1}$ converges uniformly on $\mathbb{R}$, and deduce that its sum is continuous on $\mathbb{R}$.
9. Find the Fourier series of the $2\pi$-periodic extension of $f(x) = \lvert x\rvert$ on $[-\pi, \pi]$.
10. Set $x = 0$ in the Fourier series from Exercise 9 to evaluate $\displaystyle\sum_{k=1}^{\infty} \frac{1}{(2k - 1)^2}$.
11. Let $f$ be the $2\pi$-periodic function given on $[-\pi, \pi)$ by $f(x) = 0$ for $-\pi \le x < 0$ and $f(x) = \pi - x$ for $0 \le x < \pi$. By Dirichlet's theorem, what values does its Fourier series converge to at $x = 0$ and $x = \pi$?
12. Apply Parseval's identity $\dfrac{a_0^2}{2} + \displaystyle\sum_{n=1}^{\infty}(a_n^2 + b_n^2) = \frac{1}{\pi}\int_{-\pi}^{\pi} [f(x)]^2\,dx$ to $f(x) = x$ on $(-\pi, \pi)$ (where $a_n = 0$, $b_n = \dfrac{2(-1)^{n+1}}{n}$) to deduce $\displaystyle\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. It converges pointwise to $0$ for all $x \in [0, 1]$, but not uniformly since $f_n(1/n) = \frac{1}{2} \not\to 0$.
8. $\left\lvert \frac{\cos(nx)}{n^2 + 1}\right\rvert \le \frac{1}{n^2 + 1} < \frac{1}{n^2}$ for all $x \in \mathbb{R}$, and $\sum \frac{1}{n^2}$ converges, so uniform convergence follows by the Weierstrass M-test.
9. Even function so $b_n = 0$; $a_0 = \pi$, $a_n = \frac{2}{\pi}\int_0^\pi x\cos(nx)\,dx = \frac{2((-1)^n - 1)}{\pi n^2}$. Thus $\lvert x\rvert = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=1}^\infty \frac{\cos((2k-1)x)}{(2k-1)^2}$.
10. Continuity at $x = 0$ gives $0 = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=1}^\infty \frac{1}{(2k-1)^2} \implies \sum_{k=1}^\infty \frac{1}{(2k-1)^2} = \frac{\pi^2}{8}$.
11. At $x = 0$: $\frac{f(0^-) + f(0^+)}{2} = \frac{0 + \pi}{2} = \frac{\pi}{2}$. At $x = \pi$: $\frac{f(\pi^-) + f(-\pi^+)}{2} = \frac{0 + 0}{2} = 0$.
12. Left side is $\sum_{n=1}^\infty \frac{4}{n^2}$; right side is $\frac{1}{\pi}\int_{-\pi}^\pi x^2\,dx = \frac{2\pi^2}{3}$. Dividing by $4$ yields $\sum_{n=1}^\infty \frac{1}{n^2} = \frac{\pi^2}{6}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Uniform convergence: $\sup\vert f_n-f\vert \to0$; stronger than pointwise convergence.
- A uniform limit of continuous functions is continuous and can be swapped with integrals.
- M-test: $\vert u_n\vert \le M_n$ with $\sum M_n<\infty$ gives uniform convergence; power series converge uniformly on $[-r,r]$, $r<R$.
- Square wave $=\tfrac4\pi\sum_{n\text{ odd}}\tfrac{\sin nx}n$; near the jump there is the Gibbs phenomenon (an overshoot of about $9\%$).
</div>
