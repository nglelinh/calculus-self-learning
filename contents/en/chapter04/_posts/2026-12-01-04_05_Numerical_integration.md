---
layout: post
title: "Numerical integration"
chapter: '04'
order: 5
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The midpoint, trapezoidal and Simpson rules; error bounds in terms of the step size, and how to choose the number of subintervals for a given accuracy."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- approximate integrals with the midpoint, trapezoidal and Simpson rules;
- use the error bounds to choose the number of subintervals $n$;
- explain why the trapezoidal error shrinks like $h^2$ and Simpson's like $h^4$;
- compute the AUC of an ROC curve and the Gini coefficient from discrete data.

</div>

## Why this lesson

$\int_0^1e^{-x^2}\,dx$ appears in probability (the normal distribution) but has no elementary antiderivative (lesson 04_04). Often a function is known only through a table of measurements. In both cases we need approximation formulas and to know how large the error can be.

## Three rules

Split $[a,b]$ into $n$ equal pieces with step $h=\dfrac{b-a}n$, $x_i=a+ih$, $y_i=f(x_i)$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Quadrature rules).**

- Midpoint: $M_n=h\sum_{i=1}^nf\!\left(\dfrac{x_{i-1}+x_i}2\right)$.
- Trapezoidal: $T_n=h\left(\dfrac{y_0}2+y_1+y_2+\dots+y_{n-1}+\dfrac{y_n}2\right)=\dfrac{L_n+R_n}2$.
- Simpson ($n$ even): $S_n=\dfrac h3\bigl(y_0+4y_1+2y_2+4y_3+\dots+2y_{n-2}+4y_{n-1}+y_n\bigr)$.
</div>

The trapezoidal rule replaces the graph on each piece by a line segment. Simpson's rule replaces the graph on each pair of pieces $[x_{2k},x_{2k+2}]$ by the parabola through three points.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Simpson is exact for cubics).** For every polynomial $p$ of degree at most 3,

$$\int_{-h}^{h}p(x)\,dx=\frac h3\bigl(p(-h)+4p(0)+p(h)\bigr).$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Both sides are linear in $p$, so it suffices to check $p=1,x,x^2,x^3$. For $p=1$ both sides equal $2h$. For $p=x$ and $p=x^3$ (odd functions) both sides are 0. For $p=x^2$ the left side is $\tfrac{2h^3}3$ and the right side is $\tfrac h3(h^2+0+h^2)=\tfrac{2h^3}3$.
</div>

Simpson's rule is built to be exact for parabolas, but by symmetry it is exact for cubics too. That is why its error is so much smaller.

## Error bounds

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Errors).** Suppose $\lvert f\'\'\rvert\le K_2$ and $\lvert f^{(4)}\rvert\le K_4$ on $[a,b]$. Then

$$\lvert E_T\rvert\le\frac{K_2(b-a)h^2}{12},\qquad\lvert E_M\rvert\le\frac{K_2(b-a)h^2}{24},\qquad\lvert E_S\rvert\le\frac{K_4(b-a)h^4}{180},$$

where $E$ is the difference between the exact and the approximate value.
</div>

The proof uses Taylor expansion (chapter 8); we accept the result. Practical consequence: doubling $n$ cuts the trapezoidal and midpoint errors by about 4, and Simpson's error by about 16.

<div class="textbook-example" markdown="1">
**Example 1.** Approximate $\int_0^1e^{-x^2}\,dx$ with $n=4$, $h=0.25$.

| $x_i$ | 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|---|
| $y_i=e^{-x_i^2}$ | 1 | 0.93941 | 0.77880 | 0.56978 | 0.36788 |

- $T_4=0.25\,(0.5+0.93941+0.77880+0.56978+0.18394)\approx0.742983$.
- $S_4=\dfrac{0.25}3\bigl(1+4\cdot0.93941+2\cdot0.77880+4\cdot0.56978+0.36788\bigr)\approx0.746853$.

The exact value is $0.746824$. Errors:

| $n$ | $T_n$ | $M_n$ | $S_n$ |
|---|---|---|---|
| 4 | $-3.8\cdot10^{-3}$ | $+1.9\cdot10^{-3}$ | $+3.1\cdot10^{-5}$ |
| 8 | $-9.6\cdot10^{-4}$ | $+4.8\cdot10^{-4}$ | $+2.0\cdot10^{-6}$ |

(The table lists approximation minus exact value.) Doubling $n$: the trapezoidal error drops by 4, Simpson's by 16. The midpoint error is about half the trapezoidal error, with the opposite sign.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Choosing $n$).** How many subintervals are needed to compute $\ln2=\int_1^2\dfrac{dx}x$ with error below $10^{-4}$?

$f\'\'=\dfrac2{x^3}\le2$ on $[1,2]$. Trapezoidal: $\lvert E_T\rvert\le\dfrac{2\cdot1\cdot h^2}{12}=\dfrac1{6n^2}<10^{-4}$ when $n^2>1667$, i.e. $n\ge41$.

$f^{(4)}=\dfrac{24}{x^5}\le24$. Simpson: $\lvert E_S\rvert\le\dfrac{24}{180n^4}=\dfrac2{15n^4}<10^{-4}$ when $n^4>1334$, i.e. $n\ge7$; $n$ must be even, so $n=8$.
</div>

{% include interactive-frame.html path="interactives/chapter04/numerical-integration-en.html" title="Comparing the numerical rules" description="Left, midpoint, trapezoid and Simpson, with the error against n on log–log axes." height="680px" %}

## Applications

**Machine learning: the AUC of an ROC curve.** A classifier gives the points (false positive rate, true positive rate): $(0,0)$, $(0.1,0.5)$, $(0.3,0.75)$, $(0.6,0.9)$, $(1,1)$. The steps are uneven, so apply the trapezoid on each piece:

$$\text{AUC}=0.1\cdot\tfrac{0+0.5}2+0.2\cdot\tfrac{0.5+0.75}2+0.3\cdot\tfrac{0.75+0.9}2+0.4\cdot\tfrac{0.9+1}2=0.7775 .$$

A random classifier has AUC $0.5$ and a perfect one has AUC $1$. This is also how `sklearn.metrics.auc` computes it.

**Economics: the Gini coefficient.** The Lorenz curve $L(p)$ gives the share of income held by the poorest fraction $p$ of the population. The Gini coefficient is $G=1-2\int_0^1L(p)\,dp$. With data $L(0)=0$, $L(0.2)=0.05$, $L(0.4)=0.15$, $L(0.6)=0.30$, $L(0.8)=0.52$, $L(1)=1$, the trapezoidal rule with $h=0.2$ gives

$$\int_0^1L\approx0.2\left(\tfrac{0+1}2+0.05+0.15+0.30+0.52\right)=0.304,\qquad G\approx1-0.608=0.392 .$$

**Physics.** For the velocity table in lesson 04_01, the trapezoidal rule gives distance $T_5=\dfrac{L_5+R_5}2=520$ m.

## Exercises

**Basic.**

1. Compute $T_4$ and $S_4$ for $\int_0^2x^3\,dx$. Compare with the exact value 4.
2. Compute $T_4$ and $S_4$ for $\int_0^\pi\sin x\,dx$. Compare with the exact value 2.

<details markdown="1">
<summary>Answers</summary>

1. $h=0.5$, $y=0,\ 0.125,\ 1,\ 3.375,\ 8$. $T_4=0.5(0+0.125+1+3.375+4)=4.25$. $S_4=\tfrac{0.5}3(0+0.5+2+13.5+8)=4$: exact, by theorem 1.
2. $T_4\approx1.8961$, $S_4\approx2.0046$.

</details>

**Intermediate.**

3. How large must $n$ be for the trapezoidal rule to compute $\int_0^1e^{-x^2}\,dx$ with error below $10^{-6}$? (Use $\lvert f\'\'\rvert=\lvert(4x^2-2)e^{-x^2}\rvert\le2$ on $[0,1]$.)
4. Show that $T_n=\dfrac{L_n+R_n}2$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\dfrac{2h^2}{12}=\dfrac1{6n^2}<10^{-6}$ when $n\ge409$.
4. $L_n=h(y_0+\dots+y_{n-1})$, $R_n=h(y_1+\dots+y_n)$. Their average is $h\bigl(\tfrac{y_0}2+y_1+\dots+y_{n-1}+\tfrac{y_n}2\bigr)$.
{: start="3"}

</details>

**Advanced.**

5. Show that if $f$ is convex on $[a,b]$ then $T_n\ge\int_a^bf$ (the trapezoidal rule overestimates).
6. Show that $S_{2n}=\dfrac{T_n+2M_n}3$ and check it numerically for $\int_0^1e^{-x^2}\,dx$, $n=4$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. A convex function lies below its chords (lesson 03_02), so on each piece the area under the graph is at most the area of the trapezoid.
6. On $[x_{i-1},x_i]$ with midpoint $m_i$, $S_{2n}$ uses step $h/2$: $\tfrac{h}{6}\bigl(y_{i-1}+4f(m_i)+y_i\bigr)=\tfrac13\cdot\tfrac h2(y_{i-1}+y_i)+\tfrac23\cdot hf(m_i)$. Add up. Numerically: $\tfrac{0.742984+2\cdot0.748747}3\approx0.746826=S_8$.
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 4)

Ten Riemann Sum and Definite Integral problems from Demidovich (Ch. 5, Sec. 1–6):

1. Evaluate $\lim_{n\to\infty}\dfrac{1^2 + 2^2 + \dots + n^2}{n^3}$ as a definite integral.
2. Evaluate $\lim_{n\to\infty}\dfrac{1}{n}\sum_{k=1}^n \sin\dfrac{k\pi}{n}$.
3. Differentiate $F(x) = \int_0^{x^2} e^{-t^2}\,dt$.
4. Evaluate $\lim_{x\to 0}\dfrac{\int_0^x \sin(t^2)\,dt}{x^3}$.
5. Evaluate $\int_0^{\pi/2}\dfrac{\sin x}{\sin x + \cos x}\,dx$.
6. Evaluate $\int_{-a}^a x^3 \cos^2 x\,dx$.
7. Evaluate $\int_0^1 \lvert 2x - 1\rvert\,dx$.
8. Find the average value of $f(x) = \sin^2 x$ on $[0, \pi]$.
9. Bound $\int_0^1 \dfrac{dx}{1 + x^4}$ using monotonicity.
10. Evaluate $\int_1^e \dfrac{\ln x}{x}\,dx$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 4)</summary>

1. $1/3$.
2. $2/\pi$.
3. $2x e^{-x^4}$.
4. $1/3$.
5. $\pi/4$.
6. $0$ (odd integrand).
7. $1/2$.
8. $1/2$.
9. Between $1/2$ and $1$.
10. $1/2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Trapezoidal: $T_n=h\bigl(\tfrac{y_0}2+y_1+\dots+\tfrac{y_n}2\bigr)$; midpoint: $M_n$; Simpson ($n$ even): weights $1,4,2,4,\dots,4,1$ times $h/3$.
- Errors: $T$ and $M$ are of order $h^2$ (need a bound on $f\'\'$); Simpson is of order $h^4$ (needs a bound on $f^{(4)}$) and is exact for cubics.
- Doubling $n$: the $T$ and $M$ errors drop by 4, Simpson's by 16.
- Discrete data with uneven steps (ROC, Lorenz): use the trapezoid on each piece.
</div>
