---
layout: post
title: "Limits of functions: intuition"
chapter: '01'
order: 1
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Estimating limits with tables and graphs; a limit describes the values of a function near a, not the value at a."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain *why* the concept of a limit is needed when analyzing instantaneous rates of change and $0/0$ indeterminate points;
- estimate $\lim_{x\to a}f(x)$ using a table of values taken from both sides of $a$ and from a graph;
- explain why the limit at $a$ does not depend on the value $f(a)$, even when $f(a)$ is undefined;
- recognize three situations where a limit fails to exist: differing one-sided behaviors, unbounded growth, and oscillation;
- identify when a computer-generated table of values can mislead you due to rapid oscillation or floating-point cancellation.

</div>

## 1. Opening problem: Why do we need limits?

Let us begin with a familiar physical situation. A ball in free fall covers a distance $s(t) = 4.9t^2$ meters after $t$ seconds. We want to find the **instantaneous velocity** of the ball at the exact instant $t = 2\text{ s}$.

Computing the average velocity from $t = 2$ to $t = 2 + h$ gives:

$$
v_{\text{avg}}(h) = \frac{s(2+h)-s(2)}{h}=\frac{4.9(4+4h+h^2)-19.6}{h}=19.6+4.9h \quad (h \ne 0).
$$

**Question:** Why can we not simply substitute $h = 0$ to obtain the instantaneous velocity, yet still know with certainty that the velocity at $t = 2$ must be $19.6\text{ m/s}$?

If we set $h = 0$ at the outset, the expression $\dfrac{s(2)-s(2)}{0} = \dfrac{0}{0}$ is completely meaningless. Instead, observe the table of values as $h$ approaches $0$ from both sides (just before and just after $t = 2$):

| $h$ (s) | $-0.1$ | $-0.01$ | $-0.001$ | $0.001$ | $0.01$ | $0.1$ |
|---|---|---|---|---|---|---|
| $v_{\text{avg}}(h)$ (m/s) | $19.11$ | $19.551$ | $19.5951$ | $19.6049$ | $19.649$ | $20.09$ |

As $\lvert h\rvert$ grows smaller, the average velocity closes in on $19.6$. We say the *instantaneous* velocity at $t=2$ is $19.6\text{ m/s}$, and write $\lim_{h\to0}(19.6+4.9h)=19.6$.

Across science and engineering, direct substitution repeatedly fails for three fundamental reasons:
- **Instantaneous rates of change:** every instantaneous quantity (velocity, acceleration, electric current, slope of a tangent line) produces a $\frac{0}{0}$ form if we try to set the time or space interval to $0$ (Chapter 2).
- **"Hole" or boundary points:** a physical formula or economic model may be undefined at an isolated point, even though its behavior immediately around that point is completely regular.
- **Infinite processes:** computing the area of a curved region by summing infinitely many thin strips (Chapter 4) or adding infinitely many terms of a series (Chapter 7) requires the language of "approaching" rather than "equaling."

This is why the **limit of a function** was created.

## 2. Geometric intuition: "Holes" on a graph and the neighborhood view

![Limit at a removable hole]({{ site.baseurl }}/img/chapter01/01_01_limit_hole.svg)
*The function $f(x) = \frac{x^2-1}{x-1}$ has a hole at $(1, 2)$, yet approaches $L = 2$ from both sides.*

Before introducing formal notation, picture the graph of $y = f(x)$ as a road on the coordinate plane.

Imagine walking along the graph from both the left ($x < a$) and the right ($x > a$) toward the horizontal position $x = a$. The limit $\lim_{x\to a} f(x) = L$ answers a single question: **"As you step arbitrarily close to $x = a$, what height $y$ are you heading toward?"**

The key insight of this intuition is: **the answer does not depend on whether the road at the exact point $x = a$ has a hole punched in it, or has been lifted to a different height.** As long as points immediately on both sides of $a$ converge to the same height $L$, the limit is still $L$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Limit, intuitive form).** Let $f$ be defined near $a$ (possibly except at $a$ itself). We write

$$\lim_{x\to a}f(x)=L$$

if $f(x)$ can be made arbitrarily close to $L$ whenever $x$ is sufficiently close to $a$ and $x\ne a$.
</div>

Two principles to keep firmly in mind from the start:
- **Exclude $x = a$:** only points with $x \ne a$ matter, so the value $f(a)$ (whether it exists or not, whether it equals $2$ or $100$) has no effect whatsoever on the limit.
- **Both sides must agree:** as $x$ approaches $a$ from the left ($x < a$) and from the right ($x > a$), the values must head toward the same single number $L$.

<div class="textbook-example" markdown="1">
**Example 1.** Estimate $\lim_{x\to1}\dfrac{x^2-1}{x-1}$.

The function is undefined at $x=1$ (substituting $x=1$ yields $\frac{0}{0}$). Table of values on both sides of $1$:

| $x$ | $0.9$ | $0.99$ | $0.999$ | $1.001$ | $1.01$ | $1.1$ |
|---|---|---|---|---|---|---|
| $f(x)$ | $1.9$ | $1.99$ | $1.999$ | $2.001$ | $2.01$ | $2.1$ |

The limit is $2$. Geometrically: for all $x \ne 1$, $\dfrac{x^2-1}{x-1}=\dfrac{(x-1)(x+1)}{x-1}=x+1$. The graph is the line $y=x+1$ with a circular hole at $(1,2)$—both sides of the line point straight into the hole $(1, 2)$.
</div>

## 3. Mathematical essence: Why is "simplify, then substitute" valid?

In Example 1, we canceled the factor $(x-1)$ from the numerator and denominator and then substituted $x = 1$ into $x + 1$. Why is this algebraic step mathematically valid when the original function is not even defined at $x = 1$?

The answer lies in the following theorem:

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Limits depend only on nearby values).** If $f(x)=g(x)$ for all $x\ne a$ in an open interval containing $a$, and $\lim_{x\to a}g(x)=L$, then $\lim_{x\to a}f(x)=L$.
</div>

**Why it holds:** The definition of a limit inspects only points $x \ne a$ in a neighborhood around $a$. On the set $x \ne a$, the two functions $f(x) = \dfrac{x^2-1}{x-1}$ and $g(x) = x + 1$ produce *the exact same value at every point*. Therefore, if $g(x)$ approaches $2$ as $x \to 1$, $f(x)$ is forced to approach $2$ as well. Lesson 01_02 proves this rigorously using $\varepsilon$–$\delta$ notation.

### Three scenarios where a limit fails to exist

Walking toward $x = a$ from both sides does not always converge to a single finite height. There are three common ways $\lim_{x\to a} f(x)$ can fail to exist:

<div class="textbook-example" markdown="1">
**Example 2.** None of these three functions has a limit at $0$:

1. **The two sides approach different levels (a jump):** $f(x)=\dfrac{\lvert x\rvert}{x}$ equals $1$ when $x>0$ and $-1$ when $x<0$. The two sides head toward different numbers, so there is no common limit.
2. **Unbounded growth or decay:** $f(x)=\dfrac{1}{x^2}$ grows without bound as $x\to0$ ($x=0.01$ gives $10\,000$). We write $\lim_{x\to0}\tfrac{1}{x^2}=+\infty$, but this is notation for "grows beyond every bound," not a finite limit.
3. **Endless oscillation:** $f(x)=\sin\dfrac{\pi}{x}$. At $x=\tfrac{1}{n}$ the value is $\sin(n\pi)=0$; at $x=\tfrac{2}{4n+1}$ the value is $\sin\left(\tfrac{(4n+1)\pi}{2}\right)=1$. Both sequences of inputs tend to $0$, yet the function values keep bouncing between $0$ and $1$ forever.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Caution: tables can mislead.** For $f(x)=\sin\tfrac{\pi}{x}$, testing only $x=0.1,\ 0.01,\ 0.001$ gives $0$ every single time, making it dangerously easy to guess that the limit is $0$. A table of values is only an intuitive hint; reliable conclusions must come from algebraic manipulation or the definition.
</div>

## 4. Numerical experiments and exploration

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider $f(x) = \dfrac{\sin x}{x}$ ($x$ in radians) near $x = 0$. We build a table of values as $x \to 0^+$:

| $x$ | $0.5$ | $0.1$ | $0.01$ | $0.001$ |
|---|---|---|---|---|
| $\dfrac{\sin x}{x}$ | $0.958851$ | $0.998334$ | $0.999983$ | $0.9999998$ |

Try answering these $3$ exploration questions yourself:
1. Why is it unnecessary to build a separate table for $x < 0$?
2. Observe the rate at which the values approach $1$: when $x$ decreases by a factor of $10$ (from $0.1 \to 0.01 \to 0.001$), by roughly what factor does the discrepancy $1 - \dfrac{\sin x}{x}$ shrink?
3. If you forget to switch your calculator to **radians** and leave it in **degrees**, approximately what value will you get at $x = 0.001$?

<details markdown="1">
<summary>Analysis of the experiment</summary>

1. Because $\sin(-x) = -\sin x$, we have $\dfrac{\sin(-x)}{-x} = \dfrac{\sin x}{x}$: it is an even function, so symmetric points on both sides give identical values.
2. The discrepancies are $1.666\cdot 10^{-3} \to 1.667\cdot 10^{-5} \to 1.667\cdot 10^{-7}$: each time $x$ shrinks by $10$, the discrepancy shrinks by roughly $100$ (i.e., it is proportional to $x^2$; later we will see $1 - \frac{\sin x}{x} \approx \frac{x^2}{6}$).
3. In degree mode, $\sin(x^\circ) = \sin\left(\frac{\pi x}{180}\right)$, so the ratio approaches $\frac{\pi}{180} \approx 0.017453$ instead of $1$. In calculus, trigonometric functions always use radians.

</details>
</div>

A table is not a proof; lesson 01_04 rigorously proves $\lim_{x\to0}\dfrac{\sin x}{x} = 1$ using the squeeze theorem. Use the interactive tool below to test your intuition across a variety of functions:

{% include interactive-frame.html path="interactives/chapter01/limit-table-en.html" title="A table of values approaching a" description="Pick a function and watch f(x) as x approaches a from both sides." height="640px" %}

## 5. Applications

### Group A – Physics: Instantaneous velocity and rates of change
Every problem that measures an instantaneous rate of change reduces to the limit of a difference quotient $\dfrac{s(t+h)-s(t)}{h}$ as $h \to 0$. As seen in the opening problem with $s(t) = 4.9t^2$, canceling $h \ne 0$ gives an instantaneous velocity at $t = 2$ of exactly $19.6\text{ m/s}$—laying the direct foundation for the derivative in Chapter 2.

### Group B – Scientific computing: Floating-point cancellation
We know (lesson 01_04) that $\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\tfrac{1}{2}$. Yet in 64-bit floating-point arithmetic on a computer, evaluating the original formula directly at $x = 10^{-8}$ returns $0$ instead of $0.5$! The reason is that $\cos(10^{-8}) \approx 1 - 5\cdot 10^{-17}$ exceeds the roughly $10^{-16}$ precision of 64-bit numbers, so the machine rounds $\cos(10^{-8})$ to exactly $1$, making the numerator $1 - \cos x = 0$.

The natural fix is to rewrite the expression algebraically before computing: using $1-\cos x=2\sin^2\tfrac{x}{2}$ yields the accurate result $0.5$. A computer-generated table is trustworthy only when the formula avoids subtracting two nearly equal numbers.

## 6. Exercises and extensions

The exercises are organized into **5 levels of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory.

**Tier 1 – Computational.**

1. Make a table with $x=\pm0.1,\ \pm0.01,\ \pm0.001$ to estimate $\lim_{x\to0}\dfrac{\sqrt{x+9}-3}{x}$.
2. Compute $\lim_{x\to3}\dfrac{x^2-9}{x-3}$ by simplifying.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. At $x=0.001$, the value is $0.166662$. The limit is $\tfrac{1}{6}\approx0.1667$. Multiply by the conjugate: $\dfrac{\sqrt{x+9}-3}{x}=\dfrac{1}{\sqrt{x+9}+3}\to\dfrac{1}{6}$.
2. $x+3\to6$.

</details>

**Tier 2 – Conceptual.**

3. Estimate $\lim_{x\to0}\dfrac{2^x-1}{x}$ with a table and compare the result with $\ln 2$.
4. Let $f(x)=x^2$ for $x\ne2$ and $f(2)=10$. Find $\lim_{x\to2}f(x)$ and $f(2)$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $x=0.001$ gives $0.69339$; the limit is $\ln 2\approx0.69315$.
4. The limit is $4$, while $f(2)=10$. The limit ignores the value at the point itself.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Show that $\lim_{x\to0}\cos\dfrac{1}{x}$ does not exist by choosing two sequences $x_n\to0$ that yield different values.
6. A table with $x=10^{-1},\dots,10^{-6}$ shows $\dfrac{1-\cos x}{x^2}$ near $0.5$. Why does a computer return $0$ at $x=10^{-9}$? Propose a numerically stable formula.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $x_n=\tfrac{1}{2n\pi}$ gives $\cos=1$; $x_n=\tfrac{1}{(2n+1)\pi}$ gives $\cos=-1$.
6. $\cos(10^{-9})=1-5\cdot10^{-19}$, which lies below the roughly $10^{-16}$ precision of 64-bit numbers and rounds to $1$. Use $\dfrac{2\sin^2(x/2)}{x^2}$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* A student evaluates $f(x) = \sin(1000\pi x)$ on a calculator at $x = 0.1,\ 0.01,\ 0.001$, sees $0$ every time, and concludes that $\lim_{x\to 0} \sin(1000\pi x) = 0$. Is the conclusion right or wrong? What is dangerous about the student's reasoning?
8. *(Comparing two concepts)* Compare the difference between "$\lim_{x\to a} f(x)$ does not exist because the two sides differ" and "$\lim_{x\to a} f(x) = +\infty$." Can $+\infty$ be treated as a real number that $f(x)$ approaches?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. The conclusion $\lim_{x\to 0}\sin(1000\pi x) = 0$ happens to be **correct** (since $\lvert\sin(1000\pi x)\rvert \le \lvert 1000\pi x\rvert \to 0$), but **the reasoning from the table is invalid**! The sample points $0.1,\ 0.01,\ 0.001$ accidentally land on multiples of $\pi$, missing all values between wave peaks (for instance, at $x = 0.0005$ the function equals $1$!). For $\sin(\pi/x)$, the exact same sampling method leads to a completely false conclusion.
8. When the two sides differ (as in $\lvert x\rvert/x$), the function values remain bounded but jump at $a$; by contrast, $\lim_{x\to a} f(x) = +\infty$ describes a function growing past every given positive real number. The symbol $+\infty$ is **not** a real number; it is simply convenient notation for a specific way a finite limit fails to exist due to unbounded growth.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Exploration)* Consider the modified Dirichlet function defined by $f(x) = x$ if $x$ is rational and $f(x) = 0$ if $x$ is irrational. Using neighborhood intuition, predict $\lim_{x\to 0} f(x)$ and $\lim_{x\to 1} f(x)$ (remember that every open interval contains both rational and irrational numbers).
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. At $x = 0$: both the rational branch ($x$) and the irrational branch ($0$) are squeezed toward $0$, so $\lim_{x\to 0} f(x) = 0$. At $x = 1$: rational points near $1$ give values near $1$, whereas irrational points near $1$ always give $0$, so $\lim_{x\to 1} f(x)$ does not exist!
{: start="9"}

</details>

**Synthesis (Demidovich style).**

7. Evaluate $\lim_{x\to 2}\dfrac{x^3 - 8}{x^2 - 4}$.
8. Evaluate $\lim_{x\to 0}\dfrac{\sqrt[3]{1 + x} - 1}{x}$ by rationalizing the cube root.
9. Let $f(x) = \dfrac{\lvert x - 3\rvert}{x - 3}$. Find the one-sided limits as $x \to 3^+$ and $x \to 3^-$, and conclude whether $\lim_{x\to 3} f(x)$ exists.
10. Let $f(x) = \sin\dfrac{\pi}{x}$. Find two sequences $x_n \to 0$ and $y_n \to 0$ such that $f(x_n) \to 0$ while $f(y_n) \to 1$, proving that $\lim_{x\to 0}\sin\dfrac{\pi}{x}$ does not exist.
11. For $n \in \mathbb{N}^*$, evaluate $\lim_{x\to 1}\dfrac{x^n - 1}{x - 1}$ by factoring the numerator.
12. In numerical computing, why does $g(x) = \sqrt{x^2 + 1} - x$ suffer from catastrophic cancellation at $x = 10^9$? Rewrite $g(x)$ in a stable form and estimate $g(10^9)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Cancel $(x - 2)$: $\lim_{x\to 2}\dfrac{x^2 + 2x + 4}{x + 2} = \dfrac{12}{4} = 3$.
8. Use $a - b = \dfrac{a^3 - b^3}{a^2 + ab + b^2}$: $\dfrac{1}{\sqrt[3]{(1+x)^2} + \sqrt[3]{1+x} + 1} \to \dfrac{1}{3}$.
9. As $x \to 3^+$, $f(x) = 1 \to 1$; as $x \to 3^-$, $f(x) = -1 \to -1$. The one-sided limits differ, so $\lim_{x\to 3} f(x)$ does not exist.
10. Take $x_n = \dfrac{1}{n} \to 0$ giving $\sin(n\pi) = 0$, and $y_n = \dfrac{2}{4n + 1} \to 0$ giving $\sin\left(2n\pi + \tfrac{\pi}{2}\right) = 1$.
11. Factor $x^n - 1 = (x - 1)(x^{n-1} + x^{n-2} + \dots + 1)$, cancel $(x-1)$, and let $x \to 1$ to obtain $n$.
12. At $x = 10^9$, $\sqrt{x^2 + 1}$ rounds to $x$ in 64-bit floating point, losing significant digits. Multiply by the conjugate: $g(x) = \dfrac{1}{\sqrt{x^2 + 1} + x}$, giving $g(10^9) \approx 5\cdot 10^{-10}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Intuitive meaning:** $\lim_{x\to a}f(x)=L$ means $f(x)$ approaches $L$ as $x$ approaches $a$ from both sides ($x\ne a$); the value $f(a)$ has no effect on the limit.
- **Basis for simplification:** Two functions that agree for all $x \ne a$ near $a$ share the same limit at $a$ (Theorem 1), justifying simplifying $0/0$ forms before substituting.
- **Three cases of non-existence:** the two sides approach different numbers, the function grows or decays without bound ($\pm\infty$), or it oscillates endlessly ($\sin(\pi/x)$).
- **Practical vigilance:** Tables only suggest a trend; they can mislead when sample points hit oscillation nodes or when floating-point cancellation occurs upon subtracting nearly equal numbers.
</div>
