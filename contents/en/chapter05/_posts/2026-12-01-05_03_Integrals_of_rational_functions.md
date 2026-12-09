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

- explain partial fraction decomposition as "finding a common denominator in reverse";
- reduce a rational function to a proper one (numerator degree strictly below denominator degree) by polynomial division;
- decompose a proper rational function into partial fractions (simple roots, repeated roots, irreducible quadratics) and find the coefficients efficiently;
- integrate all types of partial fractions and solve the logistic equation.

</div>

## 1. Opening problem: Bounded growth

When a new technology product launches in a market with at most $M$ potential customers, the growth rate of the number of users $P(t)$ is proportional to both the current user base $P$ and the remaining untapped share $(1 - P/M)$:

$$\frac{dP}{dt} = kP\left(1 - \frac{P}{M}\right).$$

**Question:** To find an explicit formula for $P(t)$, we separate variables and must evaluate the integral:

$$\int \frac{M\,dP}{P(M-P)} = \int k\,dt.$$

Substituting $u = P(M-P)$ fails to cancel the numerator because $du = (M - 2P)\,dP$, while integration by parts only makes the rational expression more complicated. How do we find an antiderivative of a fraction whose denominator is a product $P(M-P)$?

This situation arises constantly in differential equations, Laplace transforms of electrical circuits, and after trigonometric or irrational substitutions (Lesson 05_04). Remarkably, **every rational function $\dfrac{P(x)}{Q(x)}$ has an elementary antiderivative**, obtained by a fixed algebraic procedure.

## 2. Algebraic intuition: Common denominator in reverse

![Partial fraction decomposition of 1/(x^2 - 1)]({{ site.baseurl }}/img/chapter05/05_03_partial_fractions.svg)
*Decomposing $\frac{1}{x^2-1} = \frac{1/2}{x-1} - \frac{1/2}{x+1}$ isolates each vertical asymptote.*

In school algebra, we are used to **combining fractions over a common denominator**—merging simple fractions into a single bulky one:

$$\frac{1}{P} + \frac{1}{M - P} = \frac{(M - P) + P}{P(M - P)} = \frac{M}{P(M - P)}.$$

To integrate, we go **in reverse**: we split a fraction with a higher-degree denominator into a sum of "atomic building blocks" (partial fractions), each having only *one* factor in its denominator:
- If the denominator is $(x-a)$, the antiderivative gives $\ln\lvert x-a\rvert$.
- If the denominator is $(x-a)^k$ ($k \ge 2$), the antiderivative gives a power $-\dfrac{1}{(k-1)(x-a)^{k-1}}$.
- If the denominator is an irreducible quadratic $x^2 + px + q$, splitting the numerator along the derivative of the denominator produces $\ln(x^2+px+q)$ and $\arctan$.

In other words, rather than wrestling with a high-degree polynomial denominator all at once, we **divide and conquer** into linear and quadratic denominators.

## 3. Discovering the decomposition pattern

<div class="textbook-example" markdown="1">
**Exploratory experiment.** Consider three proper rational functions (with $\deg Q = 3$ or $2$):

| Type of denominator $Q(x)$ | Sample rational function | Trial decomposition | Number of unknown coefficients |
|---|---|---|---|
| Simple real roots | $\dfrac{x+5}{(x-1)(x+2)}$ | $\dfrac{A}{x-1} + \dfrac{B}{x+2}$ | $2$ ($A, B$) |
| Repeated real root | $\dfrac{x+3}{x(x-1)^2}$ | $\dfrac{A}{x} + \dfrac{B}{x-1} + \dfrac{C}{(x-1)^2}$ | $3$ ($A, B, C$) |
| Irreducible quadratic | $\dfrac{2x+3}{(x+1)(x^2+2x+5)}$ | $\dfrac{A}{x+1} + \dfrac{Bx+C}{x^2+2x+5}$ | $3$ ($A, B, C$) |

Answer the following $3$ exploratory questions:
1. In row 2, why can't we write $\dfrac{A}{x} + \dfrac{C}{(x-1)^2}$ for the factor $(x-1)^2$, without including $\dfrac{B}{x-1}$? Test $\dfrac{x+3}{x(x-1)^2}$ to see whether $A$ and $C$ exist if $\dfrac{B}{x-1}$ is omitted.
2. In row 3, why must the numerator over $x^2+2x+5$ be linear ($Bx+C$) rather than a constant $B$?
3. Across all rows, how does the **number of unknown coefficients** on the right-hand side relate to the **degree of the denominator $\deg Q$**?

<details markdown="1">
<summary>Exploratory analysis hints</summary>

1. If we omit $\frac{B}{x-1}$ and combine $\frac{A}{x} + \frac{C}{(x-1)^2} = \frac{A(x-1)^2 + Cx}{x(x-1)^2}$, we only have $2$ unknowns $A, C$ to match the $3$ coefficients of a degree-$2$ polynomial ($0\cdot x^2 + 1\cdot x + 3$). Setting $x=0 \implies A=3$ and $x=1 \implies C=4$, but the $x^2$-coefficient is $A = 3 \ne 0$: no solution! The term $\frac{B}{x-1}$ is essential to provide the $3$rd degree of freedom ($B = -3$).
2. Because $(x^2+2x+5)$ is an irreducible degree-$2$ factor over $\mathbb{R}$; the remainder upon dividing by a quadratic can have degree $1$, i.e. $Bx+C$ ($2$ degrees of freedom).
3. **The number of unknown coefficients always equals $\deg Q$!** Clearing denominators turns finding the coefficients into solving a system of $\deg Q$ linear equations in $\deg Q$ unknowns.

</details>
</div>

## 4. Formal definition and theorem

<div class="textbook-definition" markdown="1">
**Definition 1 (Proper rational function and polynomial division).** A rational function $\dfrac{P(x)}{Q(x)}$ is called **proper** if $\deg P < \deg Q$. If $\deg P \ge \deg Q$, polynomial long division always yields:

$$\frac{P(x)}{Q(x)} = S(x) + \frac{R(x)}{Q(x)}, \qquad \text{with } \deg R < \deg Q.$$

The quotient polynomial $S(x)$ integrates immediately by the power rule, leaving only the proper rational function $\dfrac{R(x)}{Q(x)}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Partial fraction decomposition).** Every real polynomial $Q(x)$ factors into a product of linear factors $(x-a)^k$ and irreducible quadratic factors $(x^2+px+q)^m$ ($p^2-4q<0$). When $\deg R<\deg Q$:

- Each factor $(x-a)^k$ of $Q$ contributes the terms:
  $$\frac{A_1}{x-a}+\frac{A_2}{(x-a)^2}+\dots+\frac{A_k}{(x-a)^k}.$$
- Each irreducible factor $(x^2+px+q)^m$ contributes the terms:
  $$\frac{B_1x+C_1}{x^2+px+q}+\dots+\frac{B_mx+C_m}{(x^2+px+q)^m}.$$

Then $\dfrac{R(x)}{Q(x)}$ equals the sum of all these terms for a **unique** set of real constants $A_i, B_j, C_j$.
</div>

## 5. Mathematical essence and computational workflow

**Why does the decomposition always exist uniquely and always integrate?**
From linear algebra, the space of polynomials $R(x)$ with degree less than $n = \deg Q$ is an $n$-dimensional vector space. After clearing denominators, the numerators of the $n$ partial fractions form $n$ linearly independent polynomials (because distinct factors of $Q$ are coprime), so they form a **basis** for that $n$-dimensional space. Hence every $R(x)$ of degree $< n$ has a **unique** representation!

Analytically, the following $4$-step procedure guarantees the integration of any rational function:
1. If $\deg P\ge\deg Q$, perform polynomial division: $\dfrac{P}{Q}=S(x)+\dfrac{R(x)}{Q(x)}$ with $\deg R<\deg Q$.
2. Factor the denominator $Q(x)$ into linear and irreducible quadratic factors over $\mathbb{R}$.
3. Write $\dfrac{R}{Q}$ as a sum of partial fractions (Theorem 1), clear denominators, and solve for the coefficients (by substituting roots of the denominator—*Heaviside's cover-up method*—and comparing coefficients of powers of $x$).
4. Integrate term by term using the two foundational templates:
   - $\displaystyle\int\frac{dx}{x-a}=\ln\lvert x-a\rvert+C$, and $\displaystyle\int\frac{dx}{(x-a)^k}=-\frac{1}{(k-1)(x-a)^{k-1}}+C$ ($k\ge 2$).
   - For an irreducible quadratic denominator, split the numerator as $(\text{constant}) \times (\text{derivative of the denominator}) + \text{constant}$, then complete the square for the remainder:
     $$\int\frac{dx}{(x+\alpha)^2+\beta^2}=\frac{1}{\beta}\arctan\frac{x+\alpha}{\beta}+C.$$

<div class="textbook-example" markdown="1">
**Example 1 (Simple roots).** Evaluate $\displaystyle\int\frac{x+5}{x^2+x-2}\,dx$.

The denominator is $(x-1)(x+2)$. Write $\dfrac{x+5}{(x-1)(x+2)}=\dfrac{A}{x-1}+\dfrac{B}{x+2}$, so $x+5=A(x+2)+B(x-1)$.
- At $x=1$: $6=3A \implies A=2$.
- At $x=-2$: $3=-3B \implies B=-1$.

Therefore:
$$\int\frac{x+5}{x^2+x-2}\,dx=2\ln\lvert x-1\rvert-\ln\lvert x+2\rvert+C .$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (Repeated root).** Evaluate $\displaystyle\int\frac{x^2+1}{x(x-1)^2}\,dx$.

Write $\dfrac{x^2+1}{x(x-1)^2}=\dfrac{A}{x}+\dfrac{B}{x-1}+\dfrac{C}{(x-1)^2}$, giving $x^2+1=A(x-1)^2+Bx(x-1)+Cx$.
- At $x=0$: $1 = A$.
- At $x=1$: $2 = C$.
- Comparing coefficients of $x^2$: $1 = A+B \implies B = 0$.

Therefore:
$$\int\frac{x^2+1}{x(x-1)^2}\,dx=\ln\lvert x\rvert-\frac{2}{x-1}+C .$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Irreducible quadratic and division).**

- $\displaystyle\int\frac{dx}{x^2+2x+5}=\int\frac{dx}{(x+1)^2+4}=\frac{1}{2}\arctan\frac{x+1}{2}+C$.
- $\displaystyle\int\frac{x^3}{x^2+1}\,dx$: numerator degree ($3$) $\ge$ denominator degree ($2$), so divide first to get $x-\dfrac{x}{x^2+1}$. The integral is $\dfrac{x^2}{2}-\dfrac{1}{2}\ln(x^2+1)+C$.
</div>

{% include interactive-frame.html path="interactives/chapter05/partial-fractions-en.html" title="Partial fraction decomposition" description="Change the numerator and the roots of the denominator and follow each step." height="760px" %}

<div class="content-box warning-box textbook-block" markdown="1">
**Common mistakes.** (1) Forgetting polynomial division when $\deg P \ge \deg Q$: Theorem 1 is **completely invalid** if $\deg P \ge \deg Q$. (2) Omitting lower-power terms for a repeated root: for $(x-a)^3$, you must include all of $\frac{A_1}{x-a} + \frac{A_2}{(x-a)^2} + \frac{A_3}{(x-a)^3}$. (3) Forgetting the factor $2$ or $\frac{1}{\beta}$ when integrating $\frac{dx}{(x+\alpha)^2+\beta^2}$.
</div>

## 6. Applications

Partial fraction decomposition is the direct bridge from integral calculus to growth modelling and signal processing.

### Group A – Biology, Economics, and Machine Learning

**The logistic model and the sigmoid function.** Return to the opening problem $\dfrac{dP}{dt}=kP\left(1-\dfrac{P}{M}\right)$. Separating variables:

$$\int\frac{M\,dP}{P(M-P)}=\int k\,dt.$$

Decomposing $\dfrac{M}{P(M-P)}=\dfrac{1}{P}+\dfrac{1}{M-P}$ gives:

$$\ln\frac{P}{M-P}=kt+c \implies P(t)=\frac{M}{1+Ae^{-kt}},\qquad A=\frac{M-P(0)}{P(0)} .$$

In **machine learning**, setting $M=1$, $A=1$, and $k=1$ yields the **sigmoid activation function** $\sigma(t)=\dfrac{1}{1+e^{-t}}$ used in logistic regression and neural networks. Its derivative $\sigma'=\sigma(1-\sigma)$ is precisely the original logistic equation.

### Group B – Engineering and Control

**Inverse Laplace transforms.** In RLC circuit analysis and automatic control systems, the frequency-domain response in $s$ is often a rational function, such as $Y(s)=\dfrac{1}{(s+1)(s+2)}$. Partial fraction decomposition gives:

$$Y(s) = \frac{1}{s+1}-\frac{1}{s+2}.$$

Each simple fraction $\dfrac{1}{s+a}$ corresponds in the time domain to a decaying exponential $e^{-at}$, so the output signal is $y(t)=e^{-t}-e^{-2t}$ (studied in detail in the Differential Equations course).

## 7. Exercises and extensions

The exercises are organised across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\int\dfrac{dx}{x(x+1)}$.
2. Compute $\displaystyle\int_2^3\frac{dx}{x^2-1}$.

<details markdown="1">
<summary>Answers for Tier 1</summary>

1. $\dfrac{1}{x}-\dfrac{1}{x+1}$: $\ln\left\lvert\dfrac{x}{x+1}\right\rvert+C$.
2. $\dfrac{1}{2}\Big[\ln\dfrac{x-1}{x+1}\Big]_2^3=\dfrac{1}{2}\left(\ln\dfrac{1}{2}-\ln\dfrac{1}{3}\right)=\dfrac{1}{2}\ln\dfrac{3}{2}\approx 0.2027$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\int\dfrac{2x+3}{x^2+2x+2}\,dx$.
4. Compute $\int\dfrac{dx}{x^3+x}$.
{: start="3"}

<details markdown="1">
<summary>Answers for Tier 2</summary>

3. Split $2x+3=(2x+2)+1$: $\ln(x^2+2x+2)+\arctan(x+1)+C$.
4. $\dfrac{1}{x(x^2+1)}=\dfrac{1}{x}-\dfrac{x}{x^2+1}$: $\ln\lvert x\rvert-\tfrac{1}{2}\ln(x^2+1)+C$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Compute $\int\dfrac{dx}{x^4-1}$.
6. In the logistic model with carrying capacity $M=1000$, $P(0)=100$, and $P(5)=500$, find $k$ and the time when $P=900$.
{: start="5"}

<details markdown="1">
<summary>Hints for Tier 3</summary>

5. $x^4-1=(x-1)(x+1)(x^2+1)$ and $\dfrac{1}{x^4-1}=\dfrac{1}{4}\cdot\dfrac{1}{x-1}-\dfrac{1}{4}\cdot\dfrac{1}{x+1}-\dfrac{1}{2}\cdot\dfrac{1}{x^2+1}$. Answer: $\dfrac{1}{4}\ln\left\lvert\dfrac{x-1}{x+1}\right\rvert-\dfrac{1}{2}\arctan x+C$.
6. $A=\dfrac{1000-100}{100}=9$. $P(5)=500$ gives $9e^{-5k}=1$, so $k=\tfrac{\ln 9}{5}\approx 0.439$. $P=900$ when $9e^{-kt}=\tfrac{1}{9}$, i.e. $t=\tfrac{\ln 81}{k}=10$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Choosing a method)* When evaluating $\displaystyle\int \frac{2x}{x^2+1}\,dx$ and $\displaystyle\int \frac{x}{x^4+1}\,dx$, should you immediately apply the full partial fraction procedure, or is there a faster route?
8. *(Critical thinking)* A student decomposes $\dfrac{x^2}{x^2-1} = \dfrac{A}{x-1} + \dfrac{B}{x+1}$, plugs in $x=1$ and $x=-1$ to get $A = \frac{1}{2}$ and $B = -\frac{1}{2}$, and writes the antiderivative as $\frac{1}{2}\ln\lvert\frac{x-1}{x+1}\rvert + C$. Where is the mistake and why?
{: start="7"}

<details markdown="1">
<summary>Hints for Tier 4</summary>

7. No heavy factoring is needed! For $\int\frac{2x}{x^2+1}\,dx$, setting $u = x^2+1$ gives $\ln(x^2+1)+C$ immediately. For $\int\frac{x}{x^4+1}\,dx$, setting $u = x^2$ ($du = 2x\,dx$) gives $\frac{1}{2}\arctan(x^2)+C$ right away—much faster than factoring $x^4+1$ into two quadratics!
8. The mistake is that $\deg(x^2) = 2 = \deg(x^2-1)$: polynomial division was skipped! In fact, $\dfrac{x^2}{x^2-1} = 1 + \dfrac{1}{x^2-1} = 1 + \dfrac{1}{2(x-1)} - \dfrac{1}{2(x+1)}$, so the correct antiderivative includes $+x$: $x + \dfrac{1}{2}\ln\left\lvert\dfrac{x-1}{x+1}\right\rvert + C$.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(General Heaviside formula)* Suppose $Q(x)$ has only simple real roots and $Q(a) = 0$ (with $Q'(a) \ne 0$). Prove that the coefficient $A$ of $\dfrac{A}{x-a}$ in the partial fraction decomposition of $\dfrac{R(x)}{Q(x)}$ is always $\dfrac{R(a)}{Q'(a)}$.
10. *(Connection to complex numbers)* Why do irreducible quadratic factors **not exist** over the complex field $\mathbb{C}$, so every partial fraction has the form $\dfrac{A}{(x-z_0)^k}$? If we use complex numbers to write $\dfrac{1}{x^2+1} = \dfrac{1}{2i}\left(\dfrac{1}{x-i} - \dfrac{1}{x+i}\right)$, how does $\ln\dfrac{x-i}{x+i}$ relate to $\arctan x$?
{: start="9"}

<details markdown="1">
<summary>Hints for Tier 5</summary>

9. Write $Q(x) = (x-a)Q_1(x)$ with $Q_1(a) \ne 0$. Differentiating at $a$ gives $Q'(a) = Q_1(a)$. On the other hand, by the cover-up method, $A = \lim_{x\to a}(x-a)\dfrac{R(x)}{Q(x)} = \dfrac{R(a)}{Q_1(a)} = \dfrac{R(a)}{Q'(a)}$.
10. By the Fundamental Theorem of Algebra, every polynomial splits completely into linear factors over $\mathbb{C}$. Euler's formula shows that $\frac{1}{2i}\ln\frac{x-i}{x+i}$ is the complex representation of $\arctan x$ (up to the constant $-\frac{\pi}{2}$).
{: start="9"}

</details>

### Supplementary exercises (Demidovich style)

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
- **Step 1 (Polynomial division):** Always check $\deg P < \deg Q$ before decomposing; otherwise divide to get a quotient and remainder.
- **Step 2 (Decomposition by denominator):** A simple root $a$ contributes $\tfrac{A}{x-a}$; a root of multiplicity $k$ contributes all terms $\tfrac{A_1}{x-a}+\dots+\tfrac{A_k}{(x-a)^k}$; an irreducible quadratic contributes $\tfrac{Bx+C}{x^2+px+q}$.
- **Step 3 (Coefficients & integration):** Substitute the roots of the denominator and compare remaining coefficients; the antiderivative is always a combination of polynomials, $\ln$, rational terms, and $\arctan$.
- **Core applications:** Solving the logistic equation (producing the sigmoid function in machine learning) and inverse Laplace transforms.
</div>
