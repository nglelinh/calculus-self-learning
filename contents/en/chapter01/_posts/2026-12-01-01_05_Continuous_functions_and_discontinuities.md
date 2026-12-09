---
layout: post
title: "Continuous functions and types of discontinuity"
chapter: '01'
order: 5
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Continuity at a point, one-sided continuity, continuity of sums, products, compositions and elementary functions; removable, first-kind and second-kind discontinuities."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain *why* continuity requires the actual value $f(a)$ to match the limiting value $\lim_{x\to a}f(x)$;
- test continuity at a point using the three conditions and in $\varepsilon$–$\delta$ form;
- use the continuity of elementary functions and compositions to pass limits inside functions;
- find parameter values that make a piecewise function continuous at a junction point;
- classify discontinuities accurately: removable, first kind (jump), and second kind.

</div>

## 1. Opening problem: Tiered electricity tariffs

Suppose electricity is billed in tiers: the first $50\text{ kWh}$ at $2000\text{ VND/kWh}$, and anything above $50\text{ kWh}$ at $2100\text{ VND/kWh}$ (illustrative figures). The total bill for $x\text{ kWh}$ is:

$$
T(x)=\begin{cases}2000x, & 0\le x\le50,\\ 100\,000+2100(x-50), & x>50.\end{cases}
$$

Using $49.9\text{ kWh}$ or $50.1\text{ kWh}$ changes the bill by only a few hundred VND: the graph of $T(x)$ bends slightly at $x = 50$ without breaking—we say $T$ is **continuous** at $x = 50$.

By contrast, look at the **marginal price** (the price of the next kilowatt-hour): just below $50\text{ kWh}$ it is $2000\text{ VND}$, and just past $50\text{ kWh}$ it jumps to $2100\text{ VND}$—a **jump discontinuity**.

**Question:** In lesson 01_01, we emphasized that $\lim_{x\to a} f(x)$ ignores $f(a)$. In everyday life and engineering, however, we usually want *no surprises at $x = a$*: small changes in input should produce only small changes in output. How do we formulate this "no-break" property rigorously and classify the different ways a break can occur?

## 2. Geometric intuition: "No breaks" and matching at $a$

![Three types of discontinuities]({{ site.baseurl }}/img/chapter01/01_05_discontinuities.svg)
*Three classic discontinuities: (1) removable, (2) jump, and (3) infinite.*

Everyday intuition pictures a continuous function on an interval as a curve you can **"draw in one stroke without lifting your pen from the paper."** That picture works well for standard elementary functions, yet to handle all functions (including rapidly oscillating ones), we tie it directly to limits:

- $\lim_{x\to a} f(x)$ is the height the graph **promises** to reach as you approach $a$ from both sides.
- $f(a)$ is the **actual** height of the point sitting right at $x = a$.

Continuity at $a$ simply means **the promise matches the reality**: no hole, no jump, no vertical asymptote, and no wild oscillation.

<div class="textbook-definition" markdown="1">
**Definition 1 (Continuity).** A function $f$ is *continuous at* $a$ if all three conditions hold:

1. $f(a)$ is defined;
2. $\lim_{x\to a}f(x)$ exists;
3. $\lim_{x\to a}f(x)=f(a)$.

In $\varepsilon$–$\delta$ form: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-f(a)\rvert<\varepsilon$. A function $f$ is *right-continuous* at $a$ if $\lim_{x\to a^+}f(x)=f(a)$, and *left-continuous* if $\lim_{x\to a^-}f(x)=f(a)$. A function is continuous on an interval if it is continuous at every point of the interval (using one-sided continuity at the endpoints of a closed interval).
</div>

Compared with the definition of a limit (lesson 01_02), only two things change: $L$ is replaced by $f(a)$, and the condition $x\ne a$ is dropped (because at $x = a$, $\lvert f(a) - f(a)\rvert = 0 < \varepsilon$ holds automatically).

## 3. Preservation of continuity and "passing limits inside"

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Algebra of continuous functions).** If $f$ and $g$ are continuous at $a$, then so are $f\pm g$ and $fg$, and $f/g$ is continuous at $a$ provided $g(a)\ne0$.
</div>

Theorem 1 follows immediately from the limit laws (lesson 01_03).

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Composition).** If $g$ is continuous at $a$ and $f$ is continuous at $g(a)$, then $f\circ g$ is continuous at $a$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $\varepsilon>0$. Since $f$ is continuous at $b=g(a)$, there is $\eta>0$ such that $\lvert y-b\rvert<\eta\Rightarrow\lvert f(y)-f(b)\rvert<\varepsilon$. Since $g$ is continuous at $a$, for this $\eta$ there is $\delta>0$ such that $\lvert x-a\rvert<\delta\Rightarrow\lvert g(x)-b\rvert<\eta$. Combining the two gives $\lvert x-a\rvert<\delta\Rightarrow\lvert f(g(x))-f(g(a))\rvert<\varepsilon$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3.** Every elementary function is continuous at every point of its domain.
</div>

We accept Theorem 3 without a complete proof: for $\sin$, use $\lvert\sin x-\sin a\rvert=2\left\lvert\cos\tfrac{x+a}{2}\sin\tfrac{x-a}{2}\right\rvert\le\lvert x-a\rvert$; for $e^x$ and $\ln$, use monotonicity; the remaining elementary functions follow from Theorems 1 and 2 together with the fact that the inverse of a continuous strictly monotone function is continuous.

**Mathematical essence ("Why can we pass $\lim$ inside a continuous function?"):**
If $f$ is continuous at $L = \lim_{x\to a} g(x)$, the exact argument of Theorem 2 shows that:

$$\lim_{x\to a} f\big(g(x)\big) = f\!\left(\lim_{x\to a} g(x)\right).$$

Thanks to this rule, we can "push" $\lim$ through continuous outer functions such as $\sqrt{\cdot}$, $\ln(\cdot)$, $\exp(\cdot)$, and $\sin(\cdot)$ to evaluate composite limits in a single step.

<div class="textbook-example" markdown="1">
**Example 1.** Compute $\lim_{x\to0}\sqrt{\dfrac{\sin x}{x}+3}$.

The outer function $u\mapsto\sqrt{u+3}$ is continuous at $u=1$, and $\tfrac{\sin x}{x}\to1$. By the rule above, the limit is $\sqrt{1+3}=2$. This is the same principle used with $\ln$ in lesson 01_04.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Find $a$ so that the following function is continuous on $\mathbb{R}$:

$$f(x)=\begin{cases}\dfrac{x^2-4}{x-2}, & x\ne2,\\ a, & x=2.\end{cases}$$

For $x\ne2$, $f(x)=x+2$ is continuous. At $x=2$: $\lim_{x\to2}f(x)=4$, so we need $a=f(2)=4$.

Likewise, the electricity bill $T$ from Section 1 is continuous at $50$, since $\lim_{x\to50^-}T=2000\cdot50=100\,000$ and $\lim_{x\to50^+}T=100\,000+0=100\,000=T(50)$.
</div>

## 4. Exploring and classifying discontinuities

When a function fails to be continuous at $a$, the severity of the "break" varies: sometimes it is just a missing pinhole (easily patched), sometimes the graph splits into two steps, and sometimes it blows up to infinity.

<div class="textbook-example" markdown="1">
**Experiment 1 (Identifying types of breaks at $x = 0$).** Examine the behavior of these $4$ functions near $x = 0$:

| Function | $\lim_{x\to 0^-} f(x)$ | $\lim_{x\to 0^+} f(x)$ | $f(0)$ | Can it be "patched" by setting $f(0)$? |
|---|---|---|---|---|
| $f_1(x) = \dfrac{\sin x}{x}$ | $1$ | $1$ | Undefined | ? |
| $f_2(x) = \dfrac{\lvert x\rvert}{x}$ | $-1$ | $1$ | Undefined | ? |
| $f_3(x) = \dfrac{1}{1 + e^{1/x}}$ | $1$ | $0$ | Undefined | ? |
| $f_4(x) = \sin\dfrac{1}{x}$ | Does not exist | Does not exist | Undefined | ? |

Answer these $3$ exploration questions for yourself:
1. Which function becomes continuous simply by assigning an appropriate value to $f(0)$?
2. What do $f_2$ and $f_3$ have in common despite having very different formulas?
3. Why can no choice of $f_4(0)$ ever make $f_4$ continuous at $0$?

<details markdown="1">
<summary>Analysis of the experiment</summary>

1. Only $f_1(x) = \frac{\sin x}{x}$: both sides approach $1$, so setting $f_1(0) = 1$ patches the hole!
2. Both $f_2$ and $f_3$ have **finite one-sided limits that exist but are unequal** (both create a finite jump at $0$ that cannot be patched by a single point).
3. Neither one-sided limit of $f_4$ exists (it oscillates endlessly across $[-1, 1]$), so no single value $f_4(0)$ can match its neighborhood.

</details>
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Types of discontinuity).** Suppose $f$ is not continuous at $a$ (but is defined near $a$).

- $a$ is a *removable* discontinuity if $\lim_{x\to a}f(x)$ exists (finite) but differs from $f(a)$, or $f(a)$ is undefined.
- $a$ is a discontinuity of the *first kind* if both one-sided limits exist and are finite, but differ. The difference $f(a^+)-f(a^-)$ is the *jump*.
- All other cases (at least one one-sided limit fails to exist or is infinite) are discontinuities of the *second kind*.
</div>

Some textbooks classify removable discontinuities as a subtype of the first kind, since both one-sided limits also exist and are finite there.

<div class="textbook-example" markdown="1">
**Example 3.** Classify the discontinuity at $x=0$ (and at every integer $n$ for the floor function).

1. $f(x)=\dfrac{\sin x}{x}$: the limit is $1$ and $f(0)$ is undefined. Removable: setting $f(0)=1$ makes $f$ continuous.
2. $f(x)=\dfrac{\lvert x\rvert}{x}$: $f(0^+)=1$, $f(0^-)=-1$. First kind, jump $2$.
3. $f(x)=\dfrac{1}{x}$: $f(0^+)=+\infty$. Second kind.
4. $f(x)=\sin\dfrac{1}{x}$: neither one-sided limit exists (oscillation). Second kind.
5. $f(x)=\lfloor x\rfloor$ (floor) at every integer $n$: $f(n^-)=n-1$, $f(n^+)=n=f(n)$. First kind, right-continuous.
</div>

## 5. Interactive illustration

Select the step function or hole function in the $\varepsilon$–$\delta$ interactive tool below to see directly why no $\delta > 0$ works at a discontinuity:

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta-en.html" title="Continuity via ε–δ" description="Pick the step function to see that no δ works at a jump." height="760px" %}

## 6. Applications

### Group A – Economics: Fairness of tiered tariffs
The electricity bill $T(x)$ from Section 1 is continuous at $x = 50$, while the marginal price (price of the next kWh) has a first-kind discontinuity at $50\text{ kWh}$ with a jump of $100\text{ VND/kWh}$. By contrast, if a tariff charged the *entire* consumption at the rate of the highest tier reached, $T(x)$ would jump from $100\,000\text{ VND}$ to $50\cdot2100=105\,000\text{ VND}$ the moment usage passed $50\text{ kWh}$—using $0.1\text{ kWh}$ more would add nearly $5000\text{ VND}$! Continuity of $T(x)$ is the mathematical condition that makes a tiered tariff fair.

### Group B – Machine learning: Why the step activation was replaced
The earliest neural network (the perceptron) used the step activation $H(x)=1$ for $x\ge0$ and $0$ for $x<0$, which has a first-kind discontinuity at $0$. Training via gradient descent requires small changes in weights to produce small changes in output (requiring continuity and smoothness), so modern models replaced $H$ with the continuous sigmoid (lesson 00_03) or the continuous ReLU.

## 7. Exercises and extensions

The exercises are organized into **5 levels of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory.

**Tier 1 – Computational.**

1. Where is $f(x)=\dfrac{x^2-x}{x}$ discontinuous, and of what kind?
2. Find $a$ so that $f(x)=\begin{cases}ax+1, & x<1\\\\ x^2+2, & x\ge1\end{cases}$ is continuous at $1$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. At $x=0$, removable (the limit is $-1$).
2. $a+1=3$, so $a=2$.

</details>

**Tier 2 – Conceptual.**

3. Classify the discontinuity of $f(x)=\dfrac{1}{1+e^{1/x}}$ at $x=0$.
4. Find $a,b$ so that $f(x)=\begin{cases}x+a, & x<0\\\\ \cos x, & 0\le x\le\pi\\\\ bx, & x>\pi\end{cases}$ is continuous on $\mathbb{R}$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. As $x\to0^+$: $e^{1/x}\to\infty$, so $f\to0$. As $x\to0^-$: $e^{1/x}\to0$, so $f\to1$. First kind, jump $-1$.
4. At $0$: $a=1$. At $\pi$: $b\pi=-1$, so $b=-\tfrac{1}{\pi}$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Prove that the Dirichlet function $D(x)=1$ for rational $x$, $0$ for irrational $x$, is discontinuous everywhere.
6. Prove that $g(x)=x\,D(x)$ is continuous at exactly one point.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. Every open interval contains both rationals and irrationals. Take $\varepsilon=\tfrac{1}{2}$: for every $\delta>0$, some $x$ in $(a-\delta,a+\delta)$ has $\lvert D(x)-D(a)\rvert=1$.
6. At $0$: $\lvert g(x)\rvert\le\lvert x\rvert$, so take $\delta=\varepsilon$. At $a\ne0$: rationals near $a$ give values near $a$, while irrationals give $0$, so no limit exists.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* A student claims: *"The function $f(x) = \dfrac{1}{x}$ is discontinuous at $x = 0$, so it is not continuous on its domain."* Is this statement true or false according to Theorem 3?
8. *(Critiquing compositions and sums)* If $f$ and $g$ are both **discontinuous** at $0$, must their sum $f(x) + g(x)$ or composition $f(g(x))$ also be discontinuous at $0$? Give illustrative examples.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. **False!** The domain of $f(x) = \frac{1}{x}$ is $\mathbb{R}\setminus\lbrace 0\rbrace$, which does not include $x = 0$. On its domain $\mathbb{R}\setminus\lbrace 0\rbrace$, $f(x)$ is continuous at every point (exactly as Theorem 3 states). The point $x = 0$ is a discontinuity of the second kind because $f$ is defined in a punctured neighborhood of $0$ but undefined at $0$.
8. **Not necessarily!** For a sum, take $f(x) = D(x)$ (Dirichlet function) and $g(x) = -D(x)$: both are discontinuous everywhere, yet $f(x)+g(x) \equiv 0$ is continuous on all of $\mathbb{R}$. For a composition, take $f(x) = 1$ ($x \ne 0$), $f(0) = 0$ and $g(x) = 1$ ($x \ne 0$), $g(0) = 2$: both are discontinuous at $0$, yet $f(g(x)) \equiv 1$ is continuous at $0$!
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Thomae's "popcorn" function)* Consider $T(x) = 0$ if $x$ is irrational, and $T(p/q) = \dfrac{1}{q}$ if $x = p/q$ is in lowest terms ($q > 0$, with $T(0) = 1$). Explore which points in $(0, 1)$ are points of continuity of $T(x)$ and which are points of discontinuity!
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Surprising result: $T(x)$ is **discontinuous at every rational number** (since every neighborhood of $p/q$ contains irrationals where $T = 0$), yet **continuous at every irrational number**! Why: for any $\varepsilon > 0$, there are only *finitely many* reduced fractions in $(0, 1)$ with denominator $q \le 1/\varepsilon$. Around an irrational number $a$, we can choose $\delta > 0$ small enough that $(a-\delta, a+\delta)$ avoids all those small-denominator fractions; every remaining point satisfies $T(x) < \varepsilon$.
{: start="9"}

</details>

**Synthesis (Demidovich style).**

7. Find $a, b$ so that $f(x) = \begin{cases} \dfrac{\sin ax}{x}, & x < 0 \\\\ 2, & x = 0 \\\\ b\cos x + 1, & x > 0 \end{cases}$ is continuous at $x = 0$.
8. Find and classify all discontinuities of $f(x) = \dfrac{x - 2}{x^2 - 4}$.
9. Classify the discontinuity at $x = 0$ of $f(x) = \arctan\dfrac{1}{x}$.
10. Let $f(x) = x\left\lfloor\dfrac{1}{x}\right\rfloor$ for $x \ne 0$ ($\lfloor u\rfloor$ is the floor of $u$). Find $\lim_{x\to 0} f(x)$ and state whether $f(0)$ can be defined to make $f$ continuous at $0$.
11. What kind of discontinuity does $f(x) = \sin\dfrac{1}{x}$ ($x \ne 0$), $f(0) = 0$ have at $x = 0$? Explain.
12. Prove: if $f$ is continuous at $a$, then $\lvert f\rvert$ is continuous at $a$. Give a counterexample showing the converse fails.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $\lim_{x\to 0^-} f(x) = a$, $f(0) = 2$, $\lim_{x\to 0^+} f(x) = b + 1$. We need $a = 2$ and $b = 1$.
8. At $x = 2$: $\lim_{x\to 2} f(x) = \tfrac{1}{4}$ (removable discontinuity). At $x = -2$: $\lim_{x\to -2^\pm} f(x) = \mp\infty$ (discontinuity of the second kind).
9. $\lim_{x\to 0^+} f(x) = \tfrac{\pi}{2}$, $\lim_{x\to 0^-} f(x) = -\tfrac{\pi}{2}$: jump discontinuity (first kind) with jump $\pi$.
10. From $\tfrac{1}{x} - 1 < \lfloor \tfrac{1}{x}\rfloor \le \tfrac{1}{x}$ we get $1 - x < f(x) \le 1$ (for $x > 0$) and $1 \le f(x) < 1 - x$ (for $x < 0$). By the squeeze theorem, $\lim_{x\to 0} f(x) = 1$, so setting $f(0) = 1$ makes $f$ continuous at $0$.
11. Discontinuity of the second kind (essential), because neither one-sided limit exists as $x \to 0^\pm$ (the function oscillates between $-1$ and $1$).
12. $\big\lvert\lvert f(x)\rvert - \lvert f(a)\rvert\big\rvert \le \lvert f(x) - f(a)\rvert \to 0$. Converse fails for $f(x) = 1$ ($x \ge 0$), $f(x) = -1$ ($x < 0$): $\lvert f\rvert \equiv 1$ is continuous at $0$, while $f$ is not.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Three conditions for continuity at $a$:** $f(a)$ is defined, $\lim_{x\to a}f(x)$ exists, and $\lim_{x\to a}f(x)=f(a)$.
- **Preservation of continuity:** Sums, products, quotients (nonzero denominator), and compositions of continuous functions are continuous. Elementary functions are continuous on their domains, allowing limits to pass inside continuous functions.
- **Three types of discontinuity:** *Removable* (finite limit exists but differs from $f(a)$ or $f(a)$ is missing); *First kind* (finite, unequal one-sided limits forming a jump); *Second kind* (at least one side is infinite or fails to exist due to oscillation).
</div>
