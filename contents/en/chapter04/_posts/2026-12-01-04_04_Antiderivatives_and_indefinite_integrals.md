---
layout: post
title: "Antiderivatives and indefinite integrals"
chapter: '04'
order: 4
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "Antiderivatives, the family of antiderivatives on an interval, the table of basic antiderivatives, initial value problems, and functions with no elementary antiderivative."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- define an antiderivative and prove that two antiderivatives on an interval differ by a constant;
- use the table of basic antiderivatives, linearity and the rule for $\int f(ax+b)\,dx$;
- check an answer by differentiating it;
- solve initial value problems: position from acceleration, revenue from marginal revenue.

</div>

## Why this lesson

The Newton–Leibniz formula (lesson 04_03) turns a definite integral into the search for an antiderivative. This lesson builds the "lookup table" and the simplest rules. Stronger techniques (substitution, integration by parts) come in chapter 5.

## Antiderivatives

<div class="textbook-definition" markdown="1">
**Definition 1 (Antiderivative, indefinite integral).** $F$ is an antiderivative of $f$ on an interval $I$ if $F\'(x)=f(x)$ for every $x\in I$. The set of all antiderivatives of $f$ on $I$ is written

$$\int f(x)\,dx=F(x)+C,$$

the indefinite integral of $f$; $C$ is an arbitrary constant.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $F$ and $G$ are both antiderivatives of $f$ on an interval $I$, then $G=F+C$ for some constant $C$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $(G-F)\'=f-f=0$ on $I$. For $x_1<x_2$ in $I$, the mean value theorem (lesson 02_05) gives $(G-F)(x_2)-(G-F)(x_1)=0\cdot(x_2-x_1)=0$. So $G-F$ is constant on $I$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**$I$ must be an interval.** On $\mathbb R\setminus\lbrace0\rbrace$, the function $F(x)=\ln\lvert x\rvert$ for $x>0$ and $F(x)=\ln\lvert x\rvert+5$ for $x<0$ still has $F\'=1/x$, but it is not of the form $\ln\lvert x\rvert+C$ with one common constant. When we write $\int\frac{dx}x=\ln\lvert x\rvert+C$, we mean on each of $(0,\infty)$ and $(-\infty,0)$ separately.
</div>

## Table of basic antiderivatives

Check each row by differentiating the right-hand side.

| $f(x)$ | $\int f(x)\,dx$ |
|---|---|
| $x^\alpha$ ($\alpha\ne-1$) | $\dfrac{x^{\alpha+1}}{\alpha+1}+C$ |
| $\dfrac1x$ | $\ln\lvert x\rvert+C$ |
| $e^x$ | $e^x+C$ |
| $a^x$ ($a>0$, $a\ne1$) | $\dfrac{a^x}{\ln a}+C$ |
| $\sin x$ | $-\cos x+C$ |
| $\cos x$ | $\sin x+C$ |
| $\dfrac1{\cos^2x}$ | $\tan x+C$ |
| $\dfrac1{\sin^2x}$ | $-\cot x+C$ |
| $\dfrac1{\sqrt{1-x^2}}$ | $\arcsin x+C$ |
| $\dfrac1{1+x^2}$ | $\arctan x+C$ |

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Simple rules).**

1. Linearity: $\int\bigl(\alpha f+\beta g\bigr)\,dx=\alpha\int f\,dx+\beta\int g\,dx$.
2. If $\int f(x)\,dx=F(x)+C$ and $a\ne0$, then $\int f(ax+b)\,dx=\dfrac1aF(ax+b)+C$.
</div>

Both follow directly from the differentiation rules: $\bigl(\tfrac1aF(ax+b)\bigr)\'=\tfrac1aF\'(ax+b)\cdot a=f(ax+b)$.

<div class="textbook-example" markdown="1">
**Example 1.**

- $\int\left(3x^2-\dfrac4x+e^x\right)dx=x^3-4\ln\lvert x\rvert+e^x+C$.
- $\int\dfrac{(x+1)^2}{\sqrt x}\,dx=\int\bigl(x^{3/2}+2x^{1/2}+x^{-1/2}\bigr)dx=\tfrac25x^{5/2}+\tfrac43x^{3/2}+2x^{1/2}+C$.
- $\int\tan^2x\,dx=\int\left(\dfrac1{\cos^2x}-1\right)dx=\tan x-x+C$.
- $\int\cos(3x+1)\,dx=\tfrac13\sin(3x+1)+C$ and $\int e^{-2x}\,dx=-\tfrac12e^{-2x}+C$.
</div>

## Initial value problems

Knowing the derivative and one value of a function determines the function: the constant $C$ is chosen to match the condition.

<div class="textbook-example" markdown="1">
**Example 2.** Find $f$ with $f\'(x)=6x-2$ and $f(1)=4$.

$f(x)=3x^2-2x+C$. From $f(1)=3-2+C=4$ we get $C=3$. So $f(x)=3x^2-2x+3$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Vertical throw).** A ball is thrown up from the ground at 20 m/s; the acceleration is $a(t)=-9.8$ m/s².

$v(t)=\int a\,dt=-9.8t+C_1$, and $v(0)=20$ gives $v(t)=20-9.8t$. $s(t)=\int v\,dt=20t-4.9t^2+C_2$, and $s(0)=0$ gives $C_2=0$.

The ball is highest when $v=0$, at $t=\tfrac{20}{9.8}\approx2.04$ s, with height $s=\tfrac{20^2}{2\cdot9.8}\approx20.4$ m.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Not every function has an elementary antiderivative.** $e^{-x^2}$, $\dfrac{\sin x}x$, $\sin(x^2)$, $\dfrac1{\ln x}$ are continuous, so they have antiderivatives (theorem 1 of lesson 04_03), but these cannot be written with finitely many operations on elementary functions. Then we use numerical integration (lesson 04_05) or series (chapter 8).
</div>

## Applications

**Economics: from marginal revenue to demand.** Marginal revenue $R\'(q)=100-0.4q$ (thousand VND) and $R(0)=0$. Then $R(q)=100q-0.2q^2$, and the corresponding price is $p=R/q=100-0.2q$: integrating marginal revenue recovers the demand curve.

**Machine learning: softplus is an antiderivative of the sigmoid.** The sigmoid is $\sigma(x)=\dfrac{1}{1+e^{-x}}=\dfrac{e^x}{1+e^x}$. Since $\bigl(\ln(1+e^x)\bigr)\'=\dfrac{e^x}{1+e^x}$,

$$\int\sigma(x)\,dx=\ln(1+e^x)+C .$$

The function $\ln(1+e^x)$ is called softplus, a smooth activation function close to ReLU $\max(0,x)$.

**Physics.** Example 3: acceleration → velocity → position, each step an antiderivative with an initial condition.

## Exercises

**Basic.**

1. Compute $\int\left(5x^4-3\sqrt x+\dfrac2x\right)dx$.
2. Compute $\int(2\sin x+3\cos x)\,dx$ and $\int\dfrac{dx}{2x+5}$.

<details markdown="1">
<summary>Answers</summary>

1. $x^5-2x^{3/2}+2\ln\lvert x\rvert+C$.
2. $-2\cos x+3\sin x+C$; $\tfrac12\ln\lvert2x+5\rvert+C$.

</details>

**Intermediate.**

3. Compute $\int\dfrac{dx}{x^2(1+x^2)}$ (hint: $\dfrac1{x^2(1+x^2)}=\dfrac1{x^2}-\dfrac1{1+x^2}$).
4. Compute $\int\sin^2x\,dx$ with the power-reduction formula.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $-\dfrac1x-\arctan x+C$.
4. $\sin^2x=\dfrac{1-\cos2x}2$, so $\int\sin^2x\,dx=\dfrac x2-\dfrac{\sin2x}4+C$.
{: start="3"}

</details>

**Advanced.**

5. Find $f$ with $f\'\'(x)=12x$, $f\'(0)=-2$, $f(0)=1$.
6. Find $F$ on $\mathbb R\setminus\lbrace0\rbrace$ with $F\'(x)=\dfrac1x$, $F(1)=0$ and $F(-1)=5$. Why does this not contradict theorem 1?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $f\'(x)=6x^2-2$, $f(x)=2x^3-2x+1$.
6. $F(x)=\ln x$ for $x>0$ and $F(x)=\ln(-x)+5$ for $x<0$. Theorem 1 applies only on an interval; this domain consists of two disjoint intervals, each with its own constant.
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Evaluate $\displaystyle\int \frac{(1+\sqrt{x})^3}{\sqrt{x}}\,dx$ ($x>0$).
8. Evaluate $\displaystyle\int \frac{dx}{\sin^2 x\cos^2 x}$.
9. Evaluate $\displaystyle\int \frac{x^4}{1+x^2}\,dx$.
10. Evaluate $\displaystyle\int \frac{e^{3x}+1}{e^x+1}\,dx$.
11. Evaluate $\displaystyle\int \cos^4 x\,dx$ using power-reduction identities.
12. Find the curve $y=f(x)$ passing through $(1,2)$ whose tangent slope at any point with $x>0$ is $3\sqrt{x}-\dfrac{2}{x^2}$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. Expand the numerator: $\int\big(x^{-1/2}+3+3x^{1/2}+x\big)\,dx = 2\sqrt{x}+3x+2x^{3/2}+\dfrac{x^2}{2}+C = \dfrac{1}{2}(1+\sqrt{x})^4+C_1$.
8. Use $1=\sin^2 x+\cos^2 x$: $\int\left(\dfrac{1}{\cos^2 x}+\dfrac{1}{\sin^2 x}\right)dx = \tan x - \cot x + C = -2\cot 2x + C$.
9. Polynomial division gives $\dfrac{x^4}{1+x^2}=x^2-1+\dfrac{1}{1+x^2}$, yielding $\dfrac{x^3}{3}-x+\arctan x+C$.
10. Factor $e^{3x}+1=(e^x+1)(e^{2x}-e^x+1)$, so the integral is $\int(e^{2x}-e^x+1)\,dx=\dfrac{1}{2}e^{2x}-e^x+x+C$.
11. $\cos^4 x = \left(\dfrac{1+\cos 2x}{2}\right)^2 = \dfrac{3}{8}+\dfrac{1}{2}\cos 2x+\dfrac{1}{8}\cos 4x$, giving $\dfrac{3}{8}x+\dfrac{1}{4}\sin 2x+\dfrac{1}{32}\sin 4x+C$.
12. $f(x)=\int\left(3x^{1/2}-2x^{-2}\right)dx=2x^{3/2}+\dfrac{2}{x}+C$. Using $f(1)=2$ gives $C=-2$, so $f(x)=2x^{3/2}+\dfrac{2}{x}-2$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $F$ is an antiderivative of $f$ if $F\'=f$; on an interval every antiderivative has the form $F+C$.
- Learn the table of basic antiderivatives and always check by differentiating.
- $\int f(ax+b)\,dx=\tfrac1aF(ax+b)+C$.
- Initial value problems: take an antiderivative, then use the initial condition to find $C$.
- Some continuous functions, such as $e^{-x^2}$, have no elementary antiderivative.
</div>
