---
layout: post
title: "Real numbers, inequalities and absolute value"
chapter: '00'
order: 1
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Absolute value as distance, the triangle inequality, inequalities with absolute values, supremum and infimum."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- interpret $\lvert x-a\rvert<r$ as "the distance from $x$ to $a$ is less than $r$" and switch fluently to the interval form $(a-r,\,a+r)$;
- solve equations and inequalities containing absolute values using distance intuition or the interval-splitting method;
- state, prove, and apply the triangle inequality to error estimates in analysis;
- distinguish the maximum ($\max$) from the supremum ($\sup$), find the $\sup$ and $\inf$ of a set of numbers, and verify them using the $\varepsilon$ criterion.

</div>

## 1. Opening problem: Why do we need the language of distance and the tightest upper bound?

Let us begin with a scenario from a precision machine shop. A lathe produces steel shafts with a nominal diameter of $20\text{ mm}$ and an allowable tolerance of $\pm 0.05\text{ mm}$. An engineer quickly inspects $5$ sample shafts and records the measured diameters:

| Sample shaft | Shaft 1 | Shaft 2 | Shaft 3 | Shaft 4 | Shaft 5 |
|---|---|---|---|---|---|
| Diameter $d$ (mm) | $19.96$ | $20.04$ | $20.07$ | $19.95$ | $20.01$ |
| Deviation $\lvert d - 20\rvert$ (mm) | $0.04$ | $0.04$ | $0.07$ | $0.05$ | $0.01$ |

**Questions:**
1. How can we express the "within-spec" condition for any shaft using a single compact inequality, without splitting it into two separate conditions ("at least $19.95$" and "at most $20.05$")?
2. If we connect two parts in series and each part has an error of at most $0.05\text{ mm}$, what is the maximum possible combined error?
3. Suppose we refine the grinding process at each step $n = 1, 2, 3, \dots$ so that the diameter reaches $d_n = 20 - \tfrac{0.1}{n}\text{ mm}$. This sequence of diameters approaches $20\text{ mm}$ arbitrarily closely without ever hitting $20\text{ mm}$ exactly—so what set-theoretic role does the number $20$ play when the set of values $\lbrace d_n\rbrace $ *has no largest element*?

Answering these three questions means mastering the three main parts of this opening lesson: **absolute value (distance)**, **the triangle inequality (error accumulation)**, and **the supremum $\sup$ (tightest upper bound)**. All of Calculus—from the limit definition $\lvert f(x)-L\rvert<\varepsilon$ whenever $\lvert x-a\rvert<\delta$ in Chapter 1 to series error bounds in Chapter 8—is written in this exact language.

## 2. Geometric intuition: Absolute value as distance on the number line

![Distance abs(x - a) < delta and supremum/infimum]({{ site.baseurl }}/img/chapter00/00_01_abs_inequality_sup.svg)
*Distance $\lvert x - a\rvert < \delta$ on the real line (top) and $\inf S = 1$, $\sup S = 3 \notin S$ for $S = [1, 3)$ (bottom).*

The set $\mathbb{R}$ of real numbers consists of the rationals ($\tfrac{1}{2}$, $-3$, $0.75$) and the irrationals ($\sqrt{2}$, $\pi$, $e$), pictured as all points filling a continuous straight line (the number line). On $\mathbb{R}$ we have two fundamental order rules:
- if $a<b$ then $a+c<b+c$ for all $c\in\mathbb{R}$ (shifting the number line preserves order);
- if $a<b$ and $c>0$ then $ac<bc$; if $c<0$ then $ac>bc$ (multiplying by a negative number flips the number line and reverses the inequality).

Before writing algebraic formulas, view $\lvert x-a\rvert$ geometrically: **$\lvert x-a\rvert$ is the distance from point $x$ to point $a$ on the number line**, regardless of whether $x$ lies to the left or to the right of $a$. Therefore, the condition $\lvert x-a\rvert < r$ ($r>0$) means: stand at the center $a$, move left at most $r$ and move right at most $r$—you obtain precisely the open interval $(a-r,\, a+r)$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Absolute value).** For $x\in\mathbb{R}$,

$$\lvert x\rvert=\begin{cases}x, & x\ge 0,\\ -x, & x<0.\end{cases}$$

The number $\lvert x-a\rvert$ is the *distance* between $x$ and $a$ on the number line.
</div>

Several properties follow immediately from the definition: $\lvert x\rvert\ge0$; $\lvert x\rvert=0\iff x=0$; $\lvert xy\rvert=\lvert x\rvert\,\lvert y\rvert$; $\sqrt{x^2}=\lvert x\rvert$; $-\lvert x\rvert\le x\le\lvert x\rvert$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Absolute value and intervals).** Let $r>0$. Then

$$\lvert x-a\rvert<r \iff a-r<x<a+r,$$

and $\lvert x-a\rvert>r \iff x<a-r$ or $x>a+r$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $x\ge a$ then $\lvert x-a\rvert=x-a$, so $\lvert x-a\rvert<r\iff x<a+r$; combining with $x\ge a>a-r$ gives $a-r<x<a+r$. If $x<a$ then $\lvert x-a\rvert=a-x$, so $\lvert x-a\rvert<r\iff x>a-r$; combining with $x<a<a+r$ again gives $a-r<x<a+r$. The second part is proved identically: for $x\ge a$ the condition becomes $x>a+r$, and for $x<a$ it becomes $x<a-r$.
</div>

## 3. Mathematical essence: The triangle inequality and interval splitting

Why is $\lvert a+b\rvert \le \lvert a\rvert + \lvert b\rvert$ called the *triangle inequality*, and why does it appear everywhere in analysis?

Intuitively, if you travel from position $x$ to $z$ by stopping at an intermediate point $y$, the total distance $\lvert x-y\rvert + \lvert y-z\rvert$ is never shorter than going straight $\lvert x-z\rvert$. In the plane or higher-dimensional space, three points $x, y, z$ form a triangle, and the sum of two side lengths is always at least the third side; on the $1$-dimensional real line, the triangle is "flattened" onto a line:
- if $a$ and $b$ have the **same sign** (moving in the same direction), the two segments add end-to-end, so $\lvert a+b\rvert = \lvert a\rvert + \lvert b\rvert$;
- if $a$ and $b$ have **opposite signs** (moving in opposite directions and backtracking), they partially cancel, so $\lvert a+b\rvert < \lvert a\rvert + \lvert b\rvert$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Triangle inequality).** For all $a,b\in\mathbb{R}$,

$$\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** We have $-\lvert a\rvert\le a\le\lvert a\rvert$ and $-\lvert b\rvert\le b\le\lvert b\rvert$. Adding the two inequalities gives

$$-(\lvert a\rvert+\lvert b\rvert)\le a+b\le\lvert a\rvert+\lvert b\rvert .$$

By Theorem 1 (in the $\le$ form), this means $\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Remark.** The form used most often in analysis is $\lvert x-z\rvert\le\lvert x-y\rvert+\lvert y-z\rvert$: to show $x$ is close to $z$, it suffices to show $x$ is close to $y$ and $y$ is close to $z$ (inserting an intermediate point $y$). Setting $a=x-y$ and $b=y-z$ in Theorem 2 yields this immediately.
</div>

When solving an equation or inequality with multiple absolute values, we cannot apply Theorem 1 directly. The essence of the **interval-splitting method** is: find the points where each expression inside an absolute value equals $0$ (these are the points where signs can change), partition the number line into subintervals; on each subinterval, the sign of every expression is fixed, so we can remove the absolute value bars and solve ordinary polynomials.

<div class="textbook-example" markdown="1">
**Example 1.** Solve $\lvert 2x-3\rvert\le5$.

By Theorem 1: $-5\le 2x-3\le 5$. Add $3$: $-2\le 2x\le 8$. Divide by $2$: $-1\le x\le 4$. Solution set: $[-1,4]$.

Check: $x=4$ gives $\lvert 5\rvert=5$ (equality holds), and $x=5$ gives $\lvert 7\rvert=7>5$ (rejected).
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Solve $\lvert x-1\rvert+\lvert x+2\rvert=5$.

Split points: $x=1$ and $x=-2$.

- $x\ge1$: the equation becomes $(x-1)+(x+2)=5$, i.e., $2x+1=5$, $x=2$. Satisfies $x\ge1$.
- $-2\le x<1$: it becomes $(1-x)+(x+2)=5$, i.e., $3=5$. No solution.
- $x<-2$: it becomes $(1-x)+(-x-2)=5$, i.e., $-2x-1=5$, $x=-3$. Satisfies $x<-2$.

Solutions: $x=-3$ or $x=2$. Geometric meaning: the sum of distances from $x$ to $1$ and to $-2$ is $5$, while those two points are $3$ units apart, so $x$ must lie outside $[-2,1]$, one unit beyond either endpoint.
</div>

## 4. Supremum, infimum, and the completeness of $\mathbb{R}$

In elementary algebra we are used to the maximum ($\max$) and minimum ($\min$). However, many sets in analysis have no largest element! For instance, the set $A=\lbrace 1-\tfrac1n \mid n=1,2,3,\dots\rbrace =\lbrace 0,\ \tfrac12,\ \tfrac23,\ \tfrac34,\dots\rbrace $ is bounded above by $1$ (every element is less than $1$), yet every element of $A$ is strictly exceeded by another element of $A$. The number $1$ acts as the "tightest upper barrier"—the concept of supremum ($\sup$) captures this role precisely.

<div class="textbook-definition" markdown="1">
**Definition 2 (Upper bound, supremum).** Let $A\subset\mathbb{R}$ be nonempty.

- A number $M$ is an *upper bound* of $A$ if $x\le M$ for all $x\in A$. When an upper bound exists, we say $A$ is *bounded above*.
- A number $s$ is the *supremum* (least upper bound) of $A$, written $s=\sup A$, if $s$ is an upper bound and every upper bound $M$ satisfies $s\le M$.

Lower bounds and the infimum $\inf A$ are defined analogously with the inequalities reversed.
</div>

<div class="textbook-theorem" markdown="1">
**Supremum axiom (completeness of $\mathbb{R}$).** Every nonempty subset of $\mathbb{R}$ that is bounded above has a supremum in $\mathbb{R}$.
</div>

**Why is this axiom so important?** The rational numbers $\mathbb{Q}$ *lack* this property: the set $\lbrace q\in\mathbb{Q}\mid q^2<2\rbrace $ is bounded above by $2$, but its "tightest upper bound" is $\sqrt2\notin\mathbb{Q}$—the rational number line has a "hole" at $\sqrt{2}$. The completeness of $\mathbb{R}$ guarantees that the real number line has no holes, and every main part theorem of Calculus I (the intermediate value theorem, Weierstrass's extreme value theorem, convergence of bounded monotone sequences) stands on this foundation.

How do we prove that a number $s$ is $\sup A$ without checking infinitely many other upper bounds $M$? The idea is completely intuitive: if $s$ is the *tightest* upper bound, then stepping inward by any arbitrarily small distance $\varepsilon > 0$ (down to $s-\varepsilon$) must immediately hit at least one element of $A$ (otherwise $s-\varepsilon$ would already be a smaller upper bound than $s$!).

<div class="textbook-lemma" markdown="1">
**Lemma 1 ($\varepsilon$ criterion for $\sup$).** Let $s$ be an upper bound of $A$. Then $s=\sup A$ if and only if for every $\varepsilon>0$ there exists $x\in A$ such that $x>s-\varepsilon$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** ($\Rightarrow$) Let $\varepsilon>0$. Since $s-\varepsilon<s$ and $s$ is the least upper bound, $s-\varepsilon$ is not an upper bound. Thus there exists $x\in A$ with $x>s-\varepsilon$.

($\Leftarrow$) Suppose there is an upper bound $M<s$. Taking $\varepsilon=s-M>0$, there exists $x\in A$ with $x>s-\varepsilon=M$, contradicting that $M$ is an upper bound. Hence every upper bound is $\ge s$, so $s=\sup A$.
</div>

## 5. Numerical experiment and discovery

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider the set $A = \lbrace x_n = 1 - \tfrac{1}{n} \mid n \in \mathbb{N}^*\rbrace $. The table below records $x_n$ and its distance to $1$ as $n$ grows:

| $n$ | $1$ | $2$ | $10$ | $100$ | $1000$ | $1001$ |
|---|---|---|---|---|---|---|
| $x_n = 1 - \tfrac{1}{n}$ | $0$ | $0.5$ | $0.9$ | $0.99$ | $0.999$ | $0.999001$ |
| Distance $1 - x_n$ | $1$ | $0.5$ | $0.1$ | $0.01$ | $0.001$ | $0.000999$ |

Answer the following $4$ discovery questions from the table above:
1. Is there any element of $A$ greater than or equal to $1$?
2. If someone proposes $0.999$ as an upper bound of $A$, which value in the table refutes that proposal?
3. For any threshold $\varepsilon = 0.001$ (or even smaller), how large must we choose $n$ so that $x_n > 1 - \varepsilon$?
4. From this experiment, must $\sup A$ necessarily belong to $A$?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. No: since $\tfrac{1}{n} > 0$ for all $n \ge 1$, $x_n < 1$ always holds. Thus $1$ is an upper bound of $A$.
2. At $n = 1001$, we have $x_{1001} = 0.999001 > 0.999$, so $0.999$ cannot be an upper bound of $A$.
3. We want $1 - \tfrac{1}{n} > 1 - \varepsilon \iff \tfrac{1}{n} < \varepsilon \iff n > \tfrac{1}{\varepsilon}$. For $\varepsilon = 0.001$, any $n \ge 1001$ suffices.
4. **No.** Here $1 = \sup A$ yet $1 \notin A$. Conversely, $0 = \inf A$ does belong to $A$ (at $n=1$).

</details>
</div>

<div class="textbook-example" markdown="1">
**Example 3.** For $A=\lbrace 1-\tfrac1n\mid n\ge1\rbrace $, prove that $\sup A=1$ and $\inf A=0$.

- $1$ is an upper bound because $1-\tfrac1n<1$.
- Let $\varepsilon>0$. Choose an integer $n>\tfrac1\varepsilon$; then $\tfrac1n<\varepsilon$, so $1-\tfrac1n>1-\varepsilon$. By Lemma 1, $\sup A=1$. Notice $1\notin A$: a supremum need not be attained.
- $0=1-\tfrac11\in A$ and every element is $\ge0$, so $\inf A=0$, and this time the infimum is attained (it is the minimum).

Numerical check: for $\varepsilon=0.001$, choosing $n=1001$ gives $1-\tfrac1{1001}\approx0.999001>0.999$.
</div>

## 6. Applications

The language of distance, the triangle inequality, and suprema appears directly in both hardware engineering and data science.

### Group A – Metrology and engineering tolerances

- **Shaft inspection (opening problem):** The within-spec condition in Section 1 is written compactly as $\lvert d - 20\rvert \le 0.05$. Among the $5$ measured samples, Shaft 3 has $\lvert 20.07 - 20\rvert = 0.07 > 0.05$ and is rejected, while the remaining four pass (Shaft 4 lies right on the boundary). If grinding follows $d_n = 20 - \tfrac{0.1}{n}$, then $20 = \sup \lbrace d_n \rbrace $ is the target dimension the process approaches.
- **Series resistor tolerances:** A resistor labeled $100\,\Omega\pm5\%$ has a true resistance $R$ satisfying $\lvert R-100\rvert\le5$. Two such resistors in series give an equivalent resistance $R_1+R_2$. By the triangle inequality,

$$\lvert (R_1+R_2)-200\rvert\le\lvert R_1-100\rvert+\lvert R_2-100\rvert\le 10 .$$

The absolute errors add up to $10\,\Omega$, while the relative error remains $10/200=5\%$.

### Group B – Machine learning and optimization

- **Gradient clipping:** When training deep neural networks, gradients can explode and destabilize weights. Practitioners replace a gradient $g$ by $\operatorname{clip}(g)=\max(-c,\min(g,c))$ to enforce $\lvert\operatorname{clip}(g)\rvert\le c$. With threshold $c=1$: $g=3.2$ is clipped to $1$, while $g=-0.4$ is left unchanged since it already lies in $[-1, 1]$.
- **Approximation error bound ($\sup$-norm):** To measure the worst-case deviation between a predicted function $\hat{f}(x)$ and a true function $f(x)$ over a domain $D$, we use the uniform norm $\sup_{x\in D}\lvert \hat{f}(x) - f(x)\rvert$—the supremum of all pointwise errors across $x$.

## 7. Exercises and extensions

The exercises are organized across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory & Extension, followed by a Demidovich-style synthesis set.

**Tier 1 – Computational.**

1. Solve $\lvert x+4\rvert<3$.
2. Write the set $\lbrace x\mid \lvert x-7\rvert\le 0.5\rbrace $ as a closed interval.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $-3<x+4<3$, so $-7<x<-1$.
2. $[6.5,\ 7.5]$.

</details>

**Tier 2 – Conceptual.**

3. Solve $\lvert x-2\rvert>\lvert x+1\rvert$.
4. Find $\sup B$ and $\inf B$ for $B=\lbrace \tfrac{n}{n+1}\mid n\ge1\rbrace $. Do they belong to $B$?
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. Both sides are nonnegative, so we can square: $x^2-4x+4>x^2+2x+1$, i.e., $-6x>-3$, $x<\tfrac12$. (Geometrically: $x$ is closer to $-1$ than to $2$, so it lies to the left of the midpoint $\tfrac12$.)
4. $\inf B=\tfrac12\in B$ (at $n=1$), $\sup B=1\notin B$. For $\varepsilon>0$, choose $n>\tfrac1\varepsilon$, since $1-\tfrac{n}{n+1}=\tfrac1{n+1}<\varepsilon$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Prove $\big\lvert\lvert a\rvert-\lvert b\rvert\big\rvert\le\lvert a-b\rvert$.
6. Let $A,B$ be nonempty and bounded above, and let $A+B=\lbrace a+b\mid a\in A,\ b\in B\rbrace $. Prove $\sup(A+B)=\sup A+\sup B$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. Write $a=(a-b)+b$ and apply Theorem 2: $\lvert a\rvert-\lvert b\rvert\le\lvert a-b\rvert$. Swapping $a$ and $b$ gives $\lvert b\rvert-\lvert a\rvert\le\lvert a-b\rvert$.
6. $\sup A+\sup B$ is an upper bound of $A+B$. Given $\varepsilon>0$, pick $a>\sup A-\varepsilon/2$ and $b>\sup B-\varepsilon/2$; then $a+b>\sup A+\sup B-\varepsilon$. Apply Lemma 1.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Strategic choice)* When does $\sup A$ coincide with $\max A$, and when does $\sup A$ exist without $\max A$ existing? Give an example of each case.
8. *(Critical thinking)* A student writes: "Since $\lvert a+b\rvert \le \lvert a\rvert + \lvert b\rvert$, replacing $b$ by $-b$ gives $\lvert a-b\rvert \le \lvert a\rvert - \lvert b\rvert$." Where is the flaw in this reasoning? Correct the inequality and provide a specific numerical counterexample.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. $\sup A = \max A$ if and only if $\sup A \in A$ (for example, $A = [0, 1]$ has $\sup A = \max A = 1$). When $\sup A \notin A$, $\max A$ does not exist (for example, $A = (0, 1)$ or $A = \lbrace 1 - \tfrac{1}{n}\rbrace $ has $\sup A = 1$ but no maximum).
8. The flaw is that $\lvert -b\rvert = \lvert b\rvert$, not $-\lvert b\rvert$. Replacing $b$ by $-b$ in $\lvert a+b\rvert \le \lvert a\rvert + \lvert b\rvert$ only yields $\lvert a-b\rvert \le \lvert a\rvert + \lvert b\rvert$. Counterexample: $a = 1, b = -2$ gives $\lvert 1 - (-2)\rvert = 3$, whereas $\lvert 1\rvert - \lvert -2\rvert = -1$. The valid inequality in the reverse direction is $\lvert a-b\rvert \ge \big\lvert\lvert a\rvert - \lvert b\rvert\big\rvert$.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading — Archimedean property)* Using the supremum axiom of $\mathbb{R}$, prove that the set of natural numbers $\mathbb{N}$ is not bounded above—that is, for every $x \in \mathbb{R}$, there exists $n \in \mathbb{N}$ such that $n > x$. Deduce why for every $\varepsilon > 0$ we can always choose $n \in \mathbb{N}^*$ such that $\tfrac{1}{n} < \varepsilon$ (the fact used in Example 3).
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Suppose for contradiction that $\mathbb{N}$ is bounded above. By the supremum axiom, $s = \sup\mathbb{N}$ exists. Applying Lemma 1 with $\varepsilon = 1$, there exists $n \in \mathbb{N}$ such that $n > s - 1 \implies n + 1 > s$. But $n + 1 \in \mathbb{N}$, contradicting that $s$ is an upper bound of $\mathbb{N}$. For $\varepsilon > 0$, applying this result to $x = \tfrac{1}{\varepsilon}$ gives $n > \tfrac{1}{\varepsilon} \iff \tfrac{1}{n} < \varepsilon$.
{: start="9"}

</details>

**Synthesis level (Demidovich style).**

10. Solve the inequality $\lvert x^2 - 5x + 6\rvert \le x + 1$.
11. Solve the inequality $\lvert x - 1\rvert + \lvert x - 3\rvert > 4$.
12. Find $\sup A$ and $\inf A$ for $A = \lbrace \dfrac{(-1)^n}{n} + \dfrac{1 - (-1)^n}{2} \mid n \in \mathbb{N}^*\rbrace $.
13. Find $\sup B$ and $\inf B$ for $B = \lbrace \dfrac{m}{m + n} \mid m, n \in \mathbb{N}^*\rbrace $.
14. Prove that for all $a, b \in \mathbb{R}$, $\lvert a + b\rvert + \lvert a - b\rvert \ge \lvert a\rvert + \lvert b\rvert$.
15. Let $A \subset \mathbb{R}$ be nonempty and bounded, and let $c < 0$. Set $cA = \lbrace ca \mid a \in A\rbrace $. Prove that $\sup(cA) = c\inf A$ and $\inf(cA) = c\sup A$.
{: start="10"}

<details markdown="1">
<summary>Answers & Hints</summary>

10. Condition: $x \ge -1$. The inequality is equivalent to $-(x+1) \le x^2 - 5x + 6 \le x + 1$. The left inequality $x^2 - 4x + 7 \ge 0$ always holds; the right inequality $x^2 - 6x + 5 \le 0 \iff 1 \le x \le 5$. Solution set: $[1, 5]$.
11. Split at $1$ and $3$: for $x \ge 3$, $2x - 4 > 4 \iff x > 4$; for $1 \le x < 3$, $2 > 4$ (no solution); for $x < 1$, $4 - 2x > 4 \iff x < 0$. Solution set: $(-\infty, 0) \cup (4, +\infty)$.
12. For even $n = 2k$, elements are $\tfrac{1}{2k} \in (0, \tfrac{1}{2}]$; for odd $n = 2k-1$, elements are $1 - \tfrac{1}{2k-1} \in [0, 1)$. Thus $\inf A = 0 \in A$ (at $n=1$) and $\sup A = 1 \notin A$.
13. Every element lies in $(0, 1)$. Fixing $m=1$ and letting $n \to \infty$ gives $\inf B = 0 \notin B$; fixing $n=1$ and letting $m \to \infty$ gives $\sup B = 1 \notin B$.
14. By the triangle inequality, $\lvert a+b\rvert + \lvert a-b\rvert \ge \lvert (a+b)+(a-b)\rvert = 2\lvert a\rvert$ and similarly $\ge \lvert (a+b)-(a-b)\rvert = 2\lvert b\rvert$. Adding both inequalities and dividing by $2$ yields the result.
15. Since $a \ge \inf A$ for all $a \in A$ and $c < 0$, we have $ca \le c\inf A$, so $c\inf A$ is an upper bound of $cA$. Given $\varepsilon > 0$, there exists $a \in A$ with $a < \inf A + \tfrac{\varepsilon}{\lvert c\rvert}$, giving $ca > c\inf A - \varepsilon$. Thus $\sup(cA) = c\inf A$; the proof for $\inf(cA)$ is analogous.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Distance on the number line:** $\lvert x-a\rvert$ is the distance between $x$ and $a$; $\lvert x-a\rvert<r\iff a-r<x<a+r$.
- **Triangle inequality:** $\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert$ (and $\lvert x-z\rvert\le\lvert x-y\rvert+\lvert y-z\rvert$) is the core error-estimating tool of the entire course.
- **Solving absolute-value inequalities:** split the number line at the zeros of the inner expressions to remove absolute values on each subinterval.
- **Completeness of $\mathbb{R}$:** $\sup A$ is the least upper bound (not necessarily in $A$), verified via the $\varepsilon$ criterion, guaranteeing that every nonempty set bounded above has a supremum.
</div>
