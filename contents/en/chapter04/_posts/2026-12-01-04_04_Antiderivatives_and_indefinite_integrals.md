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

- explain the geometric intuition of a family of antiderivatives and the role of the "on an interval" condition;
- define an antiderivative and prove that two antiderivatives on an interval differ by a constant;
- use the table of basic antiderivatives, linearity, and the rule for $\int f(ax+b)\,dx$;
- check an answer by differentiating it;
- solve initial value problems: position from acceleration, revenue from marginal revenue.

</div>

## 1. Opening Problem: Recovering a Trajectory from Acceleration

A ball is thrown straight upward from the ground with initial velocity $20\text{ m/s}$, under gravitational acceleration $a(t) = -9.8\text{ m/s}^2$.

The Newton–Leibniz formula in lesson 04_03 lets us compute $G(b) - G(a)$ once an antiderivative $G$ is known. Here, however, we want the **height formula $s(t)$ at every time $t$** so we can find when the ball reaches its peak.

This problem requires **working backward from the derivative to the original function**: from acceleration $a(t)$ to velocity $v(t)$, and from velocity $v(t)$ to position $s(t)$. This lesson builds the theoretical foundation, the basic "lookup table," and the core rules for that process (stronger techniques like substitution and integration by parts appear in Chapter 5).

## 2. Geometric Intuition: A Family of Parallel Curves

![Family of antiderivatives F(x) = x^2 + C]({{ site.baseurl }}/img/chapter04/04_04_antiderivative_family.svg)
*Antiderivatives $x^2 + C$ differ by a vertical shift and share the exact same slope at every $x$.*

Knowing the derivative $F\'(x) = f(x)$ means that at every abscissa $x$, we know the **tangent slope** of the graph $y = F(x)$.

Imagine sketching one curve $y = F(x)$ that matches all those slopes. If we shift this entire curve vertically up or down by any amount $C$ to obtain $y = F(x) + C$, the tangent slope at every $x$ **does not change at all**.

Therefore, antidifferentiation does not return a single curve; it returns an **infinite family of vertically parallel curves** (differing by a constant $C$). Supplying an *initial condition* $(x_0, y_0)$ selects the **unique curve** in that family passing through $(x_0, y_0)$.

## 3. Discovering Patterns: The Constant $C$ and the Disconnected-Domain Trap

Compare the following two situations:

| Function $f(x)$ | Domain considered | Candidate antiderivatives | Observation |
|---|---|---|---|
| $f(x) = 2x$ | Interval $\mathbb{R}$ | $F_1(x) = x^2$, $F_2(x) = x^2 + 3$, $F_3(x) = x^2 - 5$ | All have derivative $2x$; the difference between any two is always **one single constant** |
| $g(x) = \dfrac{1}{x}$ | $\mathbb{R}\setminus\{0\} = (-\infty, 0) \cup (0, \infty)$ | $G_1(x) = \ln\lvert x\rvert$; $G_2(x) = \begin{cases} \ln x & x>0 \\ \ln(-x) + 5 & x<0 \end{cases}$ | Both have derivative $\dfrac{1}{x}$ for all $x \ne 0$, yet $G_2(x) - G_1(x)$ is not a single constant! |

Answer these $3$ discovery questions:
1. How can you verify with certainty whether an antiderivative formula $\int f(x)\,dx = F(x) + C$ is right or wrong?
2. Why must we always add $+ C$ in the table of indefinite integrals?
3. Why can $G_2(x) - G_1(x)$ for $g(x) = \dfrac{1}{x}$ equal $0$ to the right of $0$ while equaling $5$ to the left of $0$?

<details markdown="1">
<summary>Hints for analyzing the discovery questions</summary>

1. Simply differentiate $F(x)$: if $F\'(x) = f(x)$ on the interval under consideration, the formula is correct.
2. Because the derivative of any constant is $0$, $F(x) + C$ is an antiderivative of $f(x)$ for every $C \in \mathbb{R}$.
3. Because the domain $\mathbb{R}\setminus\{0\}$ is **split into two pieces** at $x = 0$—it is not a single connected interval! Lagrange's mean value theorem cannot bridge across the break at $x = 0$, so each branch can take its own independent vertical shift.

</details>

## 4. Formal Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Antiderivative, indefinite integral).** $F$ is an antiderivative of $f$ on an interval $I$ if $F\'(x)=f(x)$ for every $x\in I$. The set of all antiderivatives of $f$ on $I$ is written

$$\int f(x)\,dx=F(x)+C,$$

and is called the indefinite integral of $f$; $C$ is an arbitrary constant.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Uniqueness up to a constant on an interval).** If $F$ and $G$ are both antiderivatives of $f$ on an interval $I$, then $G=F+C$ for some constant $C$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**$I$ must be an interval.** On $\mathbb R\setminus\lbrace0\rbrace$, the function $F(x)=\ln\lvert x\rvert$ for $x>0$ and $F(x)=\ln\lvert x\rvert+5$ for $x<0$ still satisfies $F\'=1/x$, yet it is not of the form $\ln\lvert x\rvert+C$ with a single common constant. When we write $\int\frac{dx}x=\ln\lvert x\rvert+C$, we mean separately on $(0,\infty)$ or on $(-\infty,0)$.
</div>

### Table of basic antiderivatives

Every row below can be checked directly by differentiating the right-hand side.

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

## 5. Proofs and Mathematical Essence: Why Does It Work?

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Put $H = G - F$. On the interval $I$, $H\' = G\' - F\' = f - f = 0$. For any two points $x_1 < x_2$ in $I$, Lagrange's mean value theorem (lesson 02_05) gives:

$$H(x_2) - H(x_1) = H\'(c)(x_2 - x_1) = 0 \cdot (x_2 - x_1) = 0.$$

Thus $H(x_2) = H(x_1)$ for all $x_1, x_2 \in I$, meaning $G - F$ is constant on $I$.

**Proof of Theorem 2.** Linearity follows directly from linearity of differentiation. Rule (2) is verified by the chain rule:

$$\bigl(\tfrac1aF(ax+b)\bigr)\'=\tfrac1aF\'(ax+b)\cdot a=f(ax+b).$$
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Using the basic table and simple rules).**

- $\int\left(3x^2-\dfrac4x+e^x\right)dx=x^3-4\ln\lvert x\rvert+e^x+C$.
- $\int\dfrac{(x+1)^2}{\sqrt x}\,dx=\int\bigl(x^{3/2}+2x^{1/2}+x^{-1/2}\bigr)dx=\tfrac25x^{5/2}+\tfrac43x^{3/2}+2x^{1/2}+C$.
- $\int\tan^2x\,dx=\int\left(\dfrac1{\cos^2x}-1\right)dx=\tan x-x+C$.
- $\int\cos(3x+1)\,dx=\tfrac13\sin(3x+1)+C$ and $\int e^{-2x}\,dx=-\tfrac12e^{-2x}+C$.
</div>

### Initial value problems

Knowing the derivative and one value of the function determines a unique function from the family: the constant $C$ is chosen to match the condition.

<div class="textbook-example" markdown="1">
**Example 2.** Find $f$ with $f\'(x)=6x-2$ and $f(1)=4$.

Antidifferentiating gives $f(x)=3x^2-2x+C$. From $f(1)=3-2+C=4$ we get $C=3$. Hence $f(x)=3x^2-2x+3$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Solving the opening problem: Vertical throw).** A ball is thrown upward from the ground at $20\text{ m/s}$; acceleration is $a(t)=-9.8\text{ m/s}^2$.

- $v(t)=\int a\,dt=-9.8t+C_1$; the condition $v(0)=20 \implies v(t)=20-9.8t$.
- $s(t)=\int v\,dt=20t-4.9t^2+C_2$; the condition $s(0)=0 \implies C_2=0$.

The ball reaches its highest point when $v(t)=0$, at $t=\tfrac{20}{9.8}\approx2.04\text{ s}$, achieving a maximum height of $s=\tfrac{20^2}{2\cdot9.8}\approx20.4\text{ m}$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Not every function has an elementary antiderivative.** The functions $e^{-x^2}$, $\dfrac{\sin x}x$, $\sin(x^2)$, and $\dfrac1{\ln x}$ are continuous and therefore certainly *have* antiderivatives (by Theorem 1 of lesson 04_03), but those antiderivatives cannot be written using finitely many operations on elementary functions. In such cases we use numerical integration (lesson 04_05) or power series (Chapter 8).
</div>

## 6. Applications

Through the lens of "recovering the original function from its rate of change," antiderivatives appear throughout data science, economics, and physics:

### Group A – Physics (Inverse Dynamics Problems)

As in Example 3: acceleration $\to$ velocity $\to$ position—each step is an antidifferentiation paired with an initial condition ($v(0)$ and $s(0)$) to pin down a unique physical trajectory.

### Group B – Economics & Machine Learning

- **Economics (From marginal revenue to the demand curve):** A product's marginal revenue is $R\'(q)=100-0.4q$ (thousand VND), with $R(0)=0$. Antidifferentiating gives total revenue $R(q)=100q-0.2q^2$, from which the corresponding unit price is $p=\dfrac{R(q)}{q}=100-0.2q$: integrating marginal revenue recovers the demand curve.
- **Machine learning (Softplus as an antiderivative of the Sigmoid):** The sigmoid function $\sigma(x)=\dfrac{1}{1+e^{-x}}=\dfrac{e^x}{1+e^x}$ plays a central role in binary classification. Since $\bigl(\ln(1+e^x)\bigr)\'=\dfrac{e^x}{1+e^x}$, we have:

  $$\int\sigma(x)\,dx=\ln(1+e^x)+C .$$

  The function $\ln(1+e^x)$ is called **softplus**, a smooth (everywhere differentiable) activation function closely approximating ReLU $\max(0, x)$.

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\int\left(5x^4-3\sqrt x+\dfrac2x\right)dx$.
2. Compute $\int(2\sin x+3\cos x)\,dx$ and $\int\dfrac{dx}{2x+5}$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $x^5-2x^{3/2}+2\ln\lvert x\rvert+C$.
2. $-2\cos x+3\sin x+C$; $\tfrac12\ln\lvert2x+5\rvert+C$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\int\dfrac{dx}{x^2(1+x^2)}$ (hint: $\dfrac1{x^2(1+x^2)}=\dfrac1{x^2}-\dfrac1{1+x^2}$).
4. Compute $\int\sin^2x\,dx$ using the power-reduction identity.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $-\dfrac1x-\arctan x+C$.
4. $\sin^2x=\dfrac{1-\cos2x}2$, so $\int\sin^2x\,dx=\dfrac x2-\dfrac{\sin2x}4+C$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Find $f$ given $f\'\'(x)=12x$, $f\'(0)=-2$, and $f(0)=1$.
6. Find $F$ defined on $\mathbb R\setminus\lbrace0\rbrace$ with $F\'(x)=\dfrac1x$, $F(1)=0$, and $F(-1)=5$. Why does this not contradict Theorem 1?
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $f\'(x)=6x^2-2$, $f(x)=2x^3-2x+1$.
6. $F(x)=\ln x$ for $x>0$ and $F(x)=\ln(-x)+5$ for $x<0$. Theorem 1 applies only on a single interval; this domain consists of two disjoint intervals, each with its own constant.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* A student writes $\int \dfrac{dx}{x} = \ln x + C$ (forgetting the absolute value) and uses it to find an antiderivative on $(-\infty, 0)$. Where is the mistake, and what is the correct formula on $(-\infty, 0)$?
8. *(Verification)* Three students compute $\int \sin x\cos x\,dx$ in three different ways and obtain three answers: Student A gets $\dfrac{1}{2}\sin^2 x + C$, Student B gets $-\dfrac{1}{2}\cos^2 x + C$, and Student C gets $-\dfrac{1}{4}\cos 2x + C$. Who is right and who is wrong? Explain.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. On $(-\infty, 0)$, $x < 0$ so $\ln x$ is undefined! Writing $\ln\lvert x\rvert + C$, for $x < 0$ we have $\lvert x\rvert = -x$, and $(\ln(-x))\' = \dfrac{-1}{-x} = \dfrac{1}{x}$.
8. **All three are right!** The derivatives of all three functions equal $\sin x\cos x$. They differ only by constants: $\dfrac{1}{2}\sin^2 x - \left(-\dfrac{1}{2}\cos^2 x\right) = \dfrac{1}{2}$, and $-\dfrac{1}{4}\cos 2x = \dfrac{1}{2}\sin^2 x - \dfrac{1}{4}$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* Calculus exhibits a striking asymmetry: the derivative of *every* elementary function is elementary (following mechanical rules), whereas the antiderivative of an elementary function is very often **not** elementary (like $e^{-x^2}$ or $\dfrac{\sin x}{x}$). Read about **Liouville's theorem (in differential algebra)** to see how mathematics proves that $e^{-x^2}$ can never have an elementary antiderivative!
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Liouville's theorem (1835) states that if $f(x)e^{g(x)}$ has an elementary antiderivative (with $f, g$ rational functions and $g$ non-constant), then there exists a rational function $R(x)$ such that $R\'(x) + R(x)g\'(x) = f(x)$. For $e^{-x^2}$, the equation $R\'(x) - 2xR(x) = 1$ has no rational solution (comparing degrees or poles at infinity leads to a contradiction).
{: start="9"}

</details>

**Supplementary Exercises (Demidovich Style).**

10. Evaluate $\displaystyle\int \frac{(1+\sqrt{x})^3}{\sqrt{x}}\,dx$ ($x>0$).
11. Evaluate $\displaystyle\int \frac{dx}{\sin^2 x\cos^2 x}$.
12. Evaluate $\displaystyle\int \frac{x^4}{1+x^2}\,dx$.
13. Evaluate $\displaystyle\int \frac{e^{3x}+1}{e^x+1}\,dx$.
14. Evaluate $\displaystyle\int \cos^4 x\,dx$ using power-reduction identities.
15. Find the curve $y=f(x)$ passing through $(1,2)$ whose tangent slope at any point with $x>0$ is $3\sqrt{x}-\dfrac{2}{x^2}$.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints</summary>

10. Expand the numerator: $\int\big(x^{-1/2}+3+3x^{1/2}+x\big)\,dx = 2\sqrt{x}+3x+2x^{3/2}+\dfrac{x^2}{2}+C = \dfrac{1}{2}(1+\sqrt{x})^4+C_1$.
11. Use $1=\sin^2 x+\cos^2 x$: $\int\left(\dfrac{1}{\cos^2 x}+\dfrac{1}{\sin^2 x}\right)dx = \tan x - \cot x + C = -2\cot 2x + C$.
12. Polynomial division gives $\dfrac{x^4}{1+x^2}=x^2-1+\dfrac{1}{1+x^2}$, yielding $\dfrac{x^3}{3}-x+\arctan x+C$.
13. Factor $e^{3x}+1=(e^x+1)(e^{2x}-e^x+1)$, so the integral is $\int(e^{2x}-e^x+1)\,dx=\dfrac{1}{2}e^{2x}-e^x+x+C$.
14. $\cos^4 x = \left(\dfrac{1+\cos 2x}{2}\right)^2 = \dfrac{3}{8}+\dfrac{1}{2}\cos 2x+\dfrac{1}{8}\cos 4x$, giving $\dfrac{3}{8}x+\dfrac{1}{4}\sin 2x+\dfrac{1}{32}\sin 4x+C$.
15. $f(x)=\int\left(3x^{1/2}-2x^{-2}\right)dx=2x^{3/2}+\dfrac{2}{x}+C$. Using $f(1)=2$ gives $C=-2$, so $f(x)=2x^{3/2}+\dfrac{2}{x}-2$.
{: start="10"}

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Geometric essence:** $F$ is an antiderivative of $f$ on an interval $I$ if $F\' = f$; the family $F(x) + C$ is a family of curves parallel along the vertical axis.
- **Role of "on an interval":** Any two antiderivatives on *the same interval* differ by a constant $C$. If the domain is disconnected (like $\mathbb{R}\setminus\{0\}$), each branch has its own constant.
- **Foundational tools:** Master the basic antiderivative table, linearity, the rule $\int f(ax+b)\,dx = \frac{1}{a}F(ax+b)+C$, and always verify by differentiating.
- **Initial value problems & elementary limits:** Use initial conditions to determine $C$; remember that many continuous functions (like $e^{-x^2}$) have antiderivatives that cannot be expressed in elementary form.
</div>
