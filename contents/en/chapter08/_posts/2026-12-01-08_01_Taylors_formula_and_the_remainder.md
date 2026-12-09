---
layout: post
title: "Taylor's formula and the remainder"
chapter: '08'
order: 1
lang: en
categories:
- chapter08
lesson_type: required
excerpt: "Taylor polynomials of degree n, the Lagrange and Peano forms of the remainder, and error estimates for polynomial approximation."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- write the Taylor polynomial of degree $n$ of a function at a point;
- state and prove Taylor's formula with the Lagrange remainder;
- estimate the error of the approximation and choose a degree that reaches a given accuracy;
- use the Peano remainder to compute limits.

</div>

## Why this lesson

The linear approximation $f(x)\approx f(a)+f\'(a)(x-a)$ (lesson 02_04) matches the value and the slope at $a$. To do better we also match the curvature, then higher derivatives. The result is a polynomial, something a computer evaluates with additions and multiplications. The key question is: **how wrong is it?** Taylor's formula answers that.

## Taylor polynomials

![Taylor polynomials approximating sin(x)]({{ site.baseurl }}/img/chapter08/08_01_taylor_polynomials.svg)
*Increasing Taylor degree ($T_1 \to T_3 \to T_5$) hugs $\sin x$ over a progressively wider interval around $0$.*

<div class="textbook-definition" markdown="1">
**Definition.** Let $f$ have derivatives up to order $n$ at $a$. The **Taylor polynomial of degree $n$** of $f$ at $a$ is

$$T_n(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k=f(a)+f'(a)(x-a)+\frac{f''(a)}{2!}(x-a)^2+\cdots+\frac{f^{(n)}(a)}{n!}(x-a)^n .$$

When $a=0$ it is called the **Maclaurin** polynomial. The difference $R_n(x)=f(x)-T_n(x)$ is the **remainder**.
</div>

The coefficients $\tfrac{f^{(k)}(a)}{k!}$ are chosen so that $T_n^{(k)}(a)=f^{(k)}(a)$ for $k=0,\dots,n$: the $k$-th derivative of $(x-a)^k$ is $k!$, and the other terms vanish at $a$.

<div class="textbook-example" markdown="1">
**Example 1.** For $f(x)=e^x$ every derivative is $e^x$, equal to 1 at 0, so $T_n(x)=1+x+\tfrac{x^2}{2!}+\cdots+\tfrac{x^n}{n!}$. For $f(x)=\sin x$ the derivatives at 0 cycle through $0,1,0,-1$, so $T_5(x)=x-\tfrac{x^3}{6}+\tfrac{x^5}{120}$ (and $T_6=T_5$).
</div>

## The Lagrange remainder

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Taylor).** If $f$ has derivatives up to order $n+1$ on an interval containing $a$ and $x$, there is $c$ between $a$ and $x$ with

$$f(x)=T_n(x)+\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Fix $x$ and set, for $t$ between $a$ and $x$,

$$\varphi(t)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(t)}{k!}(x-t)^k,\qquad \psi(t)=(x-t)^{n+1}.$$

Then $\varphi(x)=0$, $\varphi(a)=R_n(x)$, $\psi(x)=0$, $\psi(a)=(x-a)^{n+1}$. When we differentiate $\varphi$ the terms cancel in pairs (a telescoping sum), leaving $\varphi\'(t)=-\dfrac{f^{(n+1)}(t)}{n!}(x-t)^n$. Also $\psi\'(t)=-(n+1)(x-t)^n$. By Cauchy's mean value theorem (lesson 02_05) there is $c$ between $a$ and $x$ with

$$\frac{\varphi(a)-\varphi(x)}{\psi(a)-\psi(x)}=\frac{\varphi'(c)}{\psi'(c)}=\frac{f^{(n+1)}(c)}{(n+1)!},$$

that is, $R_n(x)=\dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$.
</div>

For $n=0$ this is the mean value theorem $f(x)-f(a)=f\'(c)(x-a)$. The practical consequence: if $\vert f^{(n+1)}\vert \le M$ between $a$ and $x$, then

$$|R_n(x)|\le\frac{M}{(n+1)!}|x-a|^{n+1}.$$

<div class="textbook-example" markdown="1">
**Example 2 (Computing $e$).** With $x=1$, $n=7$: $T_7(1)=1+1+\tfrac12+\cdots+\tfrac1{5040}=2.718254$. Since $e^c\le e<3$ for $c\in(0,1)$, the error is at most $\tfrac{3}{8!}=7.4\times10^{-5}$. In fact $e-T_7(1)=2.8\times10^{-5}$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Computing $\sin0.5$).** Use $T_5=T_6$ and $\vert \sin^{(7)}\vert \le1$: $\sin0.5\approx0.5-\tfrac{0.125}6+\tfrac{0.03125}{120}=0.4794271$, with error at most $\tfrac{0.5^7}{7!}=1.55\times10^{-6}$. The true value is $0.4794255$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (Computing $\sqrt{1.1}$).** For $f(x)=\sqrt{1+x}$: $f\'(0)=\tfrac12$, $f\'\'(0)=-\tfrac14$, so $T_2(x)=1+\tfrac x2-\tfrac{x^2}8$ and $\sqrt{1.1}\approx1.04875$. We have $f\'\'\'(c)=\tfrac38(1+c)^{-5/2}\le\tfrac38$ for $c>0$, so $\vert R_2(0.1)\vert \le\tfrac{3/8}{6}(0.1)^3=6.25\times10^{-5}$. The true value is $1.0488088$, an error of $5.9\times10^{-5}$.
</div>

## The Peano remainder and limits

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Peano).** If $f$ has continuous derivatives up to order $n$ near $a$, then $f(x)=T_n(x)+o\big((x-a)^n\big)$ as $x\to a$, meaning $\dfrac{R_n(x)}{(x-a)^n}\to0$.
</div>

When $f^{(n+1)}$ is bounded this follows at once from theorem 1. The Peano form replaces repeated use of L'Hôpital's rule:

$$\lim_{x\to0}\frac{\sin x-x}{x^3}=\lim_{x\to0}\frac{-\tfrac{x^3}6+o(x^3)}{x^3}=-\frac16 .$$

{% include interactive-frame.html path="interactives/chapter08/taylor-polynomial-en.html" title="Taylor polynomials and the remainder" description="Pick a function, the centre a and the degree n; the red segment is the remainder at x." height="720px" %}

## Applications

**Physics: the small pendulum.** The pendulum equation $\theta\'\'=-\tfrac gL\sin\theta$ has no elementary solution. For small angles, $\sin\theta\approx\theta$ gives simple harmonic motion with period $2\pi\sqrt{L/g}$. The error is $\vert \sin\theta-\theta\vert \le\tfrac{\theta^3}6$: at $\theta=0.2$ rad (about $11.5^\circ$) the relative error is below $0.7\%$.

**Machine learning: the quadratic approximation and Newton's method.** Near a point $w$, a loss satisfies $L(w+h)\approx L(w)+L\'(w)h+\tfrac12L\'\'(w)h^2$. Minimising this quadratic in $h$ gives $h=-\tfrac{L\'(w)}{L\'\'(w)}$: the Newton step (lesson 03_05). Gradient descent uses the first-order approximation and therefore needs a learning rate; Newton also uses the curvature.

## Exercises

**Basic.**

1. Write $T_3$ of $\ln(1+x)$ at 0.
2. Write $T_4$ of $\cos x$ at 0, and $T_2$ of $\tfrac1x$ at $a=1$.

<details markdown="1">
<summary>Answers</summary>

1. $x-\tfrac{x^2}2+\tfrac{x^3}3$.
2. $1-\tfrac{x^2}2+\tfrac{x^4}{24}$; $1-(x-1)+(x-1)^2$.

</details>

**Intermediate.**

3. What is the smallest degree $n$ for which $T_n(0.1)$ approximates $e^{0.1}$ with error below $10^{-6}$?
4. Compute $\displaystyle\lim_{x\to0}\frac{e^x-1-x}{x^2}$ and $\displaystyle\lim_{x\to0}\frac{1-\cos x}{x^2}$ with Taylor expansions.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. The error is $\le\tfrac{e^{0.1}(0.1)^{n+1}}{(n+1)!}$. For $n=3$: $4.6\times10^{-6}$, not enough; for $n=4$: $9.2\times10^{-8}$. So $n=4$.
4. $\tfrac12$ and $\tfrac12$.
{: start="3"}

</details>

**Advanced.**

5. Show that $\cos x\ge1-\tfrac{x^2}2$ for all $x$.
6. Prove that $e$ is irrational. Hint: suppose $e=\tfrac pq$ and multiply $e=T_q(1)+R_q(1)$ by $q!$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Let $g(x)=\cos x-1+\tfrac{x^2}2$. Then $g(0)=0$, $g\'(x)=x-\sin x\ge0$ for $x\ge0$, and $g$ is even.
6. $q!\,e$ and $q!\,T_q(1)$ are integers, so $q!\,R_q(1)=q!\tfrac{e^c}{(q+1)!}=\tfrac{e^c}{q+1}$ is an integer. But $0<\tfrac{e^c}{q+1}<\tfrac3{q+1}<1$ for $q\ge2$ (and $e$ is not an integer). Contradiction.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Expand the polynomial $f(x) = x^3 - 2x^2 + 3x + 5$ in powers of $(x - 2)$.
8. Write the $n$-th Taylor polynomial of $f(x) = \dfrac{1}{x}$ at $a = 1$ and give the Lagrange remainder $R_n(x)$.
9. Use the Taylor formula at $0$ for $(1 + x)^{1/3}$ to approximate $\sqrt[3]{1.03}$ with error less than $10^{-5}$.
10. Use the Peano remainder to compute $\displaystyle\lim_{x\to 0}\frac{\tan x - \sin x}{x^3}$.
11. Compute $\displaystyle\lim_{x\to 0}\frac{\ln(1+x) - x + \frac{x^2}{2}}{x^3}$ and $\displaystyle\lim_{x\to 0}\frac{e^x \sin x - x(1+x)}{x^3}$.
12. Prove $x - \dfrac{x^3}{6} < \sin x < x$ for all $x > 0$ using Taylor's formula with the Lagrange remainder.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $f(2) = 11$, $f'(2) = 7$, $f''(2) = 8$, $f'''(2) = 6$, so $f(x) = 11 + 7(x-2) + 4(x-2)^2 + (x-2)^3$.
8. $f^{(k)}(1) = (-1)^k k!$, so $T_n(x) = \sum_{k=0}^n (-1)^k (x-1)^k$ and $R_n(x) = \dfrac{(-1)^{n+1}}{c^{n+2}}(x-1)^{n+1}$ with $c$ between $1$ and $x$.
9. $T_2(x) = 1 + \frac{1}{3}x - \frac{1}{9}x^2$. At $x = 0.03$: $T_2(0.03) = 1.0099$. The remainder satisfies $\lvert R_2(0.03)\rvert = \frac{5}{81(1+c)^{8/3}}(0.03)^3 < 2 \times 10^{-6} < 10^{-5}$.
10. $\tan x = x + \frac{x^3}{3} + o(x^3)$ and $\sin x = x - \frac{x^3}{6} + o(x^3) \implies \frac{\tan x - \sin x}{x^3} = \frac{1}{2} + o(1) \to \frac{1}{2}$.
11. First limit: $\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} + o(x^3) \implies \frac{1}{3}$. Second limit: $e^x\sin x = (1 + x + \frac{x^2}{2} + o(x^2))(x - \frac{x^3}{6} + o(x^3)) = x + x^2 + \frac{x^3}{3} + o(x^3) \implies \frac{1}{3}$.
12. For $x \in (0, \pi)$: $\sin x = x - \frac{\sin c_1}{2}x^2 < x$ and $\sin x = x - \frac{x^3}{6} + \frac{\sin c_2}{24}x^4 > x - \frac{x^3}{6}$ (since $c_1, c_2 \in (0, \pi)$ give $\sin c_i > 0$). For $x \ge \pi$, $\sin x \le 1 < x$ and $x - \frac{x^3}{6} < -2 < \sin x$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $T_n(x)=\sum_{k=0}^n\tfrac{f^{(k)}(a)}{k!}(x-a)^k$ matches $f$ up to the $n$-th derivative at $a$.
- Lagrange: $R_n(x)=\tfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$, so $\vert R_n\vert \le\tfrac{M\vert x-a\vert ^{n+1}}{(n+1)!}$.
- Peano: $R_n=o\big((x-a)^n\big)$, useful for limits.
- Applications: $\sin\theta\approx\theta$ for the pendulum; the quadratic approximation leads to Newton's method.
</div>
