---
layout: post
title: "Integrals of rational functions"
chapter: '05'
order: 3
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "Polynomial division, partial fraction decomposition, and integrating each kind of term: simple real roots, repeated roots, irreducible quadratic factors."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- reduce a rational function to a proper one (numerator degree below denominator degree) by polynomial division;
- decompose it into partial fractions and find the coefficients;
- integrate partial fractions, including those with an irreducible quadratic denominator;
- solve the logistic equation with partial fractions.

</div>

## Why this lesson

Rational functions $\dfrac{P(x)}{Q(x)}$ appear when solving separable differential equations (the logistic model), in inverse Laplace transforms, and after many substitutions (lesson 05_04). Every rational function can be integrated in elementary terms by a fixed procedure.

## The procedure

1. If $\deg P\ge\deg Q$, divide: $\dfrac PQ=S(x)+\dfrac{R(x)}{Q(x)}$ with $\deg R<\deg Q$.
2. Factor $Q$ into linear factors $(x-a)^k$ and irreducible quadratics $(x^2+px+q)^m$ ($p^2-4q<0$).
3. Write $\dfrac RQ$ as a sum of partial fractions (theorem 1) and find the coefficients.
4. Integrate term by term.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Partial fraction decomposition).** Let $\deg R<\deg Q$. Each factor $(x-a)^k$ of $Q$ contributes the terms

$$\frac{A_1}{x-a}+\frac{A_2}{(x-a)^2}+\dots+\frac{A_k}{(x-a)^k},$$

each irreducible factor $(x^2+px+q)^m$ contributes

$$\frac{B_1x+C_1}{x^2+px+q}+\dots+\frac{B_mx+C_m}{(x^2+px+q)^m},$$

and $\dfrac RQ$ equals the sum of all these terms for unique constants.
</div>

The proof uses linear algebra on spaces of polynomials; we accept the result. To find the coefficients, clear denominators, then substitute convenient values of $x$ (roots of the denominator) or compare coefficients.

**Basic integrals.**

- $\int\dfrac{dx}{x-a}=\ln\lvert x-a\rvert+C$, $\int\dfrac{dx}{(x-a)^k}=-\dfrac{1}{(k-1)(x-a)^{k-1}}+C$ ($k\ge2$).
- For an irreducible quadratic denominator, split the numerator into (constant) × derivative of the denominator + constant, then complete the square: $\int\dfrac{dx}{(x+\alpha)^2+\beta^2}=\dfrac1\beta\arctan\dfrac{x+\alpha}\beta+C$.

<div class="textbook-example" markdown="1">
**Example 1 (Simple roots).** $\displaystyle\int\frac{x+5}{x^2+x-2}\,dx$. The denominator is $(x-1)(x+2)$. Write $\dfrac{x+5}{(x-1)(x+2)}=\dfrac A{x-1}+\dfrac B{x+2}$, i.e. $x+5=A(x+2)+B(x-1)$. At $x=1$: $6=3A$, $A=2$. At $x=-2$: $3=-3B$, $B=-1$. So

$$\int\frac{x+5}{x^2+x-2}\,dx=2\ln\lvert x-1\rvert-\ln\lvert x+2\rvert+C .$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (Repeated root).** $\displaystyle\int\frac{x^2+1}{x(x-1)^2}\,dx$. Write $\dfrac Ax+\dfrac B{x-1}+\dfrac C{(x-1)^2}$: $x^2+1=A(x-1)^2+Bx(x-1)+Cx$. $x=0$: $A=1$. $x=1$: $C=2$. Coefficient of $x^2$: $1=A+B$, $B=0$. So

$$\int\frac{x^2+1}{x(x-1)^2}\,dx=\ln\lvert x\rvert-\frac2{x-1}+C .$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Irreducible quadratic and division).**

- $\displaystyle\int\frac{dx}{x^2+2x+5}=\int\frac{dx}{(x+1)^2+4}=\frac12\arctan\frac{x+1}2+C$.
- $\displaystyle\int\frac{x^3}{x^2+1}\,dx$: division gives $x-\dfrac x{x^2+1}$, so the integral is $\dfrac{x^2}2-\dfrac12\ln(x^2+1)+C$.
</div>

{% include interactive-frame.html path="interactives/chapter05/partial-fractions-en.html" title="Partial fraction decomposition" description="Change the numerator and the roots of the denominator and follow each step." height="760px" %}

## Applications

**Biology and economics: the logistic model.** A quantity $P(t)$ (a population, the users of a product) grows by $\dfrac{dP}{dt}=kP\left(1-\dfrac PM\right)$ with carrying capacity $M$. Separating variables: $\displaystyle\int\frac{M\,dP}{P(M-P)}=\int k\,dt$. With $\dfrac M{P(M-P)}=\dfrac1P+\dfrac1{M-P}$ we get $\ln\dfrac P{M-P}=kt+c$, i.e.

$$P(t)=\frac{M}{1+Ae^{-kt}},\qquad A=\frac{M-P(0)}{P(0)} .$$

**Machine learning.** With $M=1$, $A=1$, $k=1$ this is the sigmoid $\sigma(t)=\dfrac1{1+e^{-t}}$ used in logistic regression. Its derivative $\sigma\'=\sigma(1-\sigma)$ is exactly the logistic equation.

**Engineering: inverse Laplace transforms.** In circuits and control systems a solution often looks like $Y(s)=\dfrac{1}{(s+1)(s+2)}=\dfrac1{s+1}-\dfrac1{s+2}$; each term $\dfrac1{s+a}$ corresponds to $e^{-at}$, so $y(t)=e^{-t}-e^{-2t}$ (Differential equations course).

## Exercises

**Basic.**

1. Compute $\int\dfrac{dx}{x(x+1)}$.
2. Compute $\displaystyle\int_2^3\frac{dx}{x^2-1}$.

<details markdown="1">
<summary>Answers</summary>

1. $\dfrac1x-\dfrac1{x+1}$: $\ln\left\lvert\dfrac x{x+1}\right\rvert+C$.
2. $\dfrac12\Big[\ln\dfrac{x-1}{x+1}\Big]_2^3=\dfrac12\left(\ln\dfrac12-\ln\dfrac13\right)=\dfrac12\ln\dfrac32\approx0.2027$.

</details>

**Intermediate.**

3. Compute $\int\dfrac{2x+3}{x^2+2x+2}\,dx$.
4. Compute $\int\dfrac{dx}{x^3+x}$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $2x+3=(2x+2)+1$: $\ln(x^2+2x+2)+\arctan(x+1)+C$.
4. $\dfrac1{x(x^2+1)}=\dfrac1x-\dfrac x{x^2+1}$: $\ln\lvert x\rvert-\tfrac12\ln(x^2+1)+C$.
{: start="3"}

</details>

**Advanced.**

5. Compute $\int\dfrac{dx}{x^4-1}$.
6. In the logistic model with $M=1000$, $P(0)=100$, $P(5)=500$, find $k$ and the time when $P=900$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $x^4-1=(x-1)(x+1)(x^2+1)$ and $\dfrac1{x^4-1}=\dfrac14\cdot\dfrac1{x-1}-\dfrac14\cdot\dfrac1{x+1}-\dfrac12\cdot\dfrac1{x^2+1}$. Answer $\dfrac14\ln\left\lvert\dfrac{x-1}{x+1}\right\rvert-\dfrac12\arctan x+C$.
6. $A=9$. $P(5)=500$ gives $9e^{-5k}=1$, $k=\tfrac{\ln9}5\approx0.439$. $P=900$ when $9e^{-kt}=\tfrac19$, i.e. $t=\tfrac{\ln81}k=10$.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate $\displaystyle\int \frac{x^3+1}{x^2-3x+2}\,dx$.
8. Evaluate $\displaystyle\int \frac{dx}{x(x+1)^2}$.
9. Evaluate $\displaystyle\int \frac{dx}{x^3+1}$.
10. Evaluate $\displaystyle\int \frac{dx}{x^4+1}$ (hint: factor $x^4+1 = (x^2-\sqrt{2}x+1)(x^2+\sqrt{2}x+1)$).
11. Evaluate $\displaystyle\int \frac{x^2\,dx}{(x^2+1)^2}$.
12. Evaluate $\displaystyle\int \frac{dx}{(x^2+2x+2)^2}$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. Polynomial division and partial fractions give $x+3-\dfrac{2}{x-1}+\dfrac{9}{x-2}$, so $\dfrac{x^2}{2}+3x-2\ln\lvert x-1\rvert+9\ln\lvert x-2\rvert+C$.
8. $\dfrac{1}{x(x+1)^2}=\dfrac{1}{x}-\dfrac{1}{x+1}-\dfrac{1}{(x+1)^2}$, yielding $\ln\left\lvert\dfrac{x}{x+1}\right\rvert + \dfrac{1}{x+1} + C$.
9. $\dfrac{1}{x^3+1}=\dfrac{1}{3}\left(\dfrac{1}{x+1}-\dfrac{x-2}{x^2-x+1}\right)$, giving $\dfrac{1}{3}\ln\lvert x+1\rvert - \dfrac{1}{6}\ln(x^2-x+1) + \dfrac{1}{\sqrt{3}}\arctan\dfrac{2x-1}{\sqrt{3}} + C$.
10. $\dfrac{1}{x^4+1}=\dfrac{1}{2\sqrt{2}}\left(\dfrac{x+\sqrt{2}}{x^2+\sqrt{2}x+1}-\dfrac{x-\sqrt{2}}{x^2-\sqrt{2}x+1}\right)$, yielding $\dfrac{1}{4\sqrt{2}}\ln\dfrac{x^2+\sqrt{2}x+1}{x^2-\sqrt{2}x+1} + \dfrac{1}{2\sqrt{2}}\big(\arctan(\sqrt{2}x+1)+\arctan(\sqrt{2}x-1)\big)+C$.
11. Write $\dfrac{x^2}{(x^2+1)^2}=\dfrac{1}{x^2+1}-\dfrac{1}{(x^2+1)^2}$ to get $\dfrac{1}{2}\arctan x - \dfrac{x}{2(x^2+1)} + C$.
12. Set $u=x+1$: $\int\dfrac{du}{(u^2+1)^2}=\dfrac{x+1}{2(x^2+2x+2)}+\dfrac{1}{2}\arctan(x+1)+C$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Divide first if the numerator degree is not below the denominator degree.
- Simple root $a$: a term $\tfrac A{x-a}$; root of multiplicity $k$: $\tfrac{A_1}{x-a}+\dots+\tfrac{A_k}{(x-a)^k}$; irreducible quadratic: $\tfrac{Bx+C}{x^2+px+q}$.
- Find coefficients by substituting the roots of the denominator, then compare the remaining coefficients.
- The integrals give $\ln$, rational terms and $\arctan$.
- The logistic equation is solved by partial fractions; the solution is the sigmoid.
</div>
