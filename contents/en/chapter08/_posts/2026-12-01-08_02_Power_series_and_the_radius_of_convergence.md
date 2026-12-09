---
layout: post
title: "Power series and the radius of convergence"
chapter: '08'
order: 2
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "Power series, Abel's lemma, the radius and interval of convergence; checking the endpoints; why 1/(1+x²) expands only for |x|<1."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- recognise a power series centred at $a$;
- prove that a power series converges on an interval (Abel's lemma);
- find the radius of convergence with the ratio or root test;
- check the two endpoints separately to get the interval of convergence.

</div>

## Why this lesson

Lesson 08_01 used Taylor polynomials of finite degree. Letting the degree go to infinity gives a **power series**, a "polynomial of infinite degree". Unlike a polynomial, a power series may converge only for some values of $x$. Before using an expansion we must know where it holds.

## Power series

![Disk of convergence for 1/(1+x^2)]({{ site.baseurl }}/img/chapter08/08_02_radius_of_convergence.svg)
*Although $\frac{1}{1+x^2}$ is smooth on $\mathbb{R}$, its Maclaurin series stops at $R = 1$ due to complex poles at $z = \pm i$.*

<div class="textbook-definition" markdown="1">
**Definition.** A **power series centred at $a$** is a series of the form

$$\sum_{n=0}^\infty c_n(x-a)^n=c_0+c_1(x-a)+c_2(x-a)^2+\cdots$$

with constant coefficients $c_n$. Each $x$ gives a numerical series; the set of $x$ where it converges is the **domain of convergence**.
</div>

A familiar example: the geometric series $\sum x^n=\tfrac1{1-x}$ converges exactly when $\vert x\vert <1$ (lesson 07_02).

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Abel's lemma).** If $\sum c_nx_0^n$ converges for some $x_0\ne0$, then $\sum c_nx^n$ converges absolutely for every $\vert x\vert <\vert x_0\vert $.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Since $\sum c_nx_0^n$ converges, $c_nx_0^n\to0$ and so is bounded: $\vert c_nx_0^n\vert \le M$. For $\vert x\vert <\vert x_0\vert $ let $q=\tfrac{\vert x\vert }{\vert x_0\vert }<1$. Then $\vert c_nx^n\vert =\vert c_nx_0^n\vert \,q^n\le Mq^n$. The geometric series $\sum Mq^n$ converges; use the comparison test.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary (Radius of convergence).** For every power series $\sum c_n(x-a)^n$ there is a number $R\in[0,\infty]$, the **radius of convergence**, such that the series converges absolutely for $\vert x-a\vert <R$ and diverges for $\vert x-a\vert >R$. At the endpoints $x=a\pm R$ it may converge or diverge.
</div>

Indeed, let $R$ be the supremum of the $\vert x-a\vert $ where the series converges; Abel's lemma gives convergence inside, and outside the series diverges by the definition of $R$.

## Finding the radius

Apply the ratio test to $\vert c_n(x-a)^n\vert $: the ratio is $\left\lvert\tfrac{c_{n+1}}{c_n}\right\rvert\vert x-a\vert $. So

$$\text{if }\left\lvert\frac{c_{n+1}}{c_n}\right\rvert\to L\text{ then }R=\frac1L\qquad(R=\infty\text{ if }L=0,\ R=0\text{ if }L=\infty).$$

Similarly, if $\sqrt[n]{\vert c_n\vert }\to L$ then $R=\tfrac1L$ (the Cauchy–Hadamard formula uses $\limsup$ and always holds).

<div class="textbook-example" markdown="1">
**Example 1.**

- $\sum\dfrac{x^n}{n!}$: $\tfrac{c_{n+1}}{c_n}=\tfrac1{n+1}\to0$, $R=\infty$: convergent for every $x$.
- $\sum n!\,x^n$: the ratio is $n+1\to\infty$, $R=0$: convergent only at $x=0$.
- $\sum\dfrac{x^n}{n}$: $R=1$. At $x=1$: the harmonic series, divergent. At $x=-1$: alternating, convergent. Domain $[-1,1)$.
- $\sum\dfrac{x^n}{n^2}$: $R=1$, absolutely convergent at both endpoints. Domain $[-1,1]$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A centre other than 0).** $\displaystyle\sum_{n\ge1}\frac{(x-2)^n}{n\,3^n}$. The ratio is $\tfrac{n}{3(n+1)}\to\tfrac13$, so $R=3$: convergent for $-1<x<5$. At $x=5$: $\sum\tfrac1n$ diverges. At $x=-1$: $\sum\tfrac{(-1)^n}n$ converges. Domain $[-1,5)$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Only even powers).** $\sum\dfrac{x^{2n}}{4^n}$. The odd coefficients are 0, so the ratio $\tfrac{c_{n+1}}{c_n}$ cannot be used; apply the ratio test to the terms themselves: $\tfrac{x^2}4<1$ when $\vert x\vert <2$. It is a geometric series with ratio $\tfrac{x^2}4$ and sum $\tfrac4{4-x^2}$; at $x=\pm2$ the terms equal 1 and it diverges. Domain $(-2,2)$.
</div>

{% include interactive-frame.html path="interactives/chapter08/radius-of-convergence-en.html" title="Radius and interval of convergence" description="Increase N: inside the interval the partial sums settle, outside they blow up." height="720px" %}

## Applications

**Why $\tfrac1{1+x^2}$ expands only for $\vert x\vert <1$.** The function $\tfrac1{1+x^2}=\sum(-1)^nx^{2n}$ is smooth on all of $\mathbb R$, yet the series converges only for $\vert x\vert <1$. The reason lies in the complex numbers: $1+x^2=0$ at $x=\pm i$, at distance exactly 1 from the centre 0. The radius of convergence is the distance from the centre to the nearest "bad point" in the complex plane. In numerical work this explains why higher-degree Taylor polynomials of $\tfrac1{1+x^2}$ get worse for $\vert x\vert >1$.

**Probability: generating functions.** For a random variable taking values $0,1,2,\dots$ with probabilities $p_n$, the probability generating function $G(s)=\sum p_ns^n$ has radius at least 1 because $\sum p_n=1$. For example the geometric distribution $p_n=(1-p)p^n$ gives $G(s)=\tfrac{1-p}{1-ps}$, with $R=\tfrac1p>1$.

## Exercises

**Basic.**

1. Find the domain of convergence: $\sum\dfrac{x^n}{2^n}$, $\sum n x^n$.
2. Find the domain of convergence: $\sum\dfrac{(x+1)^n}{\sqrt n}$.

<details markdown="1">
<summary>Answers</summary>

1. $(-2,2)$; $(-1,1)$ (at $\pm1$ the terms do not tend to 0).
2. $R=1$, centre $-1$. At $x=0$: $\sum\tfrac1{\sqrt n}$ diverges; at $x=-2$: alternating, convergent. Domain $[-2,0)$.

</details>

**Intermediate.**

3. Find the radius of $\sum\dfrac{(2n)!}{(n!)^2}x^n$ and of $\sum\dfrac{n^n}{n!}x^n$.
4. Show that if $\sum c_nx^n$ has radius $R$ then $\sum c_nx^{2n}$ has radius $\sqrt R$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Ratio $\tfrac{(2n+2)(2n+1)}{(n+1)^2}\to4$, $R=\tfrac14$. Ratio $\left(1+\tfrac1n\right)^n\to e$, $R=\tfrac1e$.
4. $\sum c_n(x^2)^n$ converges when $x^2<R$ and diverges when $x^2>R$.
{: start="3"}

</details>

**Advanced.**

5. Give power series whose domains of convergence are $(-1,1)$, $(-1,1]$ and $[-1,1]$.
6. Find the radius of the expansion of $\tfrac1{x^2-4x+5}$ at $a=0$ without computing coefficients.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\sum x^n$; $\sum\tfrac{(-1)^nx^n}{n}$; $\sum\tfrac{x^n}{n^2}$.
6. The denominator vanishes at $x=2\pm i$, at distance $\sqrt5$ from 0. So $R=\sqrt5$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Find the radius and interval (domain) of convergence of $\displaystyle\sum_{n=1}^{\infty} \frac{x^n}{n^2 \cdot 3^n}$.
8. Find the domain of convergence of $\displaystyle\sum_{n=1}^{\infty} \frac{(x - 2)^n}{\sqrt{n}}$.
9. Find the radius of convergence of $\displaystyle\sum_{n=1}^{\infty} \frac{n!}{n^n}\,x^n$.
10. Find the radius of convergence of $\displaystyle\sum_{k=0}^{\infty} \frac{x^{2k}}{4^k}$ and $\displaystyle\sum_{n=1}^{\infty} \left(1 + \frac{1}{n}\right)^{n^2} x^n$.
11. Find the domain of convergence of $\displaystyle\sum_{n=1}^{\infty} \frac{(2x + 1)^n}{n \cdot 5^n}$.
12. Suppose $\displaystyle\sum_{n=0}^{\infty} a_n (x - 1)^n$ converges at $x = -3$ and diverges at $x = 6$. Determine what can be concluded at $x = 4$, $x = -4$, and $x = 7$ (definitely converges, definitely diverges, or inconclusive).
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $R = 3$; at $x = \pm 3$ the series becomes $\sum \frac{(\pm 1)^n}{n^2}$, which converges absolutely $\implies [-3, 3]$.
8. $R = 1$, center $a = 2$, open interval $(1, 3)$. At $x = 3$, $\sum \frac{1}{\sqrt{n}}$ diverges; at $x = 1$, $\sum \frac{(-1)^n}{\sqrt{n}}$ converges by the alternating series test $\implies [1, 3)$.
9. $\frac{a_{n+1}}{a_n} = \left(\frac{n}{n+1}\right)^n = \frac{1}{(1+1/n)^n} \to \frac{1}{e}$, so $R = e$.
10. First series: set $t = x^2$; it converges for $\lvert t\rvert < 4 \iff \lvert x\rvert < 2$, so $R = 2$. Second series: $\sqrt[n]{\lvert a_n\rvert} = (1 + \frac{1}{n})^n \to e$, so $R = \frac{1}{e}$.
11. $\lvert 2x+1\rvert < 5$ gives $-3 < x < 2$. At $x = -3$ we get $\sum \frac{(-1)^n}{n}$ (converges); at $x = 2$ we get $\sum \frac{1}{n}$ (diverges) $\implies [-3, 2)$.
12. Center $a = 1$: convergence at $-3$ gives $R \ge \lvert -3-1\rvert = 4$; divergence at $6$ gives $R \le \lvert 6-1\rvert = 5$. At $x = 4$ ($\lvert 4-1\rvert = 3 < 4 \le R$): definitely converges absolutely. At $x = 7$ ($\lvert 7-1\rvert = 6 > 5 \ge R$): definitely diverges. At $x = -4$ ($\lvert -4-1\rvert = 5$): inconclusive, since $R$ may be $4$ or $5$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- A power series $\sum c_n(x-a)^n$ converges absolutely for $\vert x-a\vert <R$ and diverges for $\vert x-a\vert >R$ (Abel's lemma).
- $R=\tfrac1L$ with $L=\lim\left\lvert\tfrac{c_{n+1}}{c_n}\right\rvert$ or $L=\lim\sqrt[n]{\vert c_n\vert }$.
- The endpoints must be checked separately with the tests of chapter 7.
- $R$ equals the distance from the centre to the nearest singularity in the complex plane.
</div>
