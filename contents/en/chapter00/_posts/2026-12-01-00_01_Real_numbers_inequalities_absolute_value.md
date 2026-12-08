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

- read $\lvert x-a\rvert<r$ as "the distance from $x$ to $a$ is less than $r$" and switch to the interval form $(a-r,\,a+r)$;
- solve equations and inequalities with absolute values by splitting into cases;
- state and prove the triangle inequality;
- find the supremum and infimum of a set of numbers and check them with the ε criterion.

</div>

## Why this lesson

A factory turns shafts with nominal diameter 20 mm. A shaft passes inspection if its diameter $d$ is off by at most 0.05 mm. In short: $\lvert d-20\rvert\le 0.05$, that is $19.95\le d\le 20.05$.

The whole course uses sentences of exactly this kind. The definition of a limit in chapter 1 reads "$\lvert f(x)-L\rvert<\varepsilon$ whenever $\lvert x-a\rvert<\delta$". If you read absolute values as distances without effort, chapter 1 becomes much easier.

## Real numbers and absolute value

The set $\mathbb{R}$ of real numbers contains the rationals ($\tfrac12$, $-3$, $0.75$) and the irrationals ($\sqrt2$, $\pi$, $e$). It has addition, multiplication and the order $<$ you know from school. Two rules are used constantly:

- if $a<b$ then $a+c<b+c$ for every $c$;
- if $a<b$ and $c>0$ then $ac<bc$; if $c<0$ then $ac>bc$ (the inequality flips).

<div class="textbook-definition" markdown="1">
**Definition 1 (Absolute value).** For $x\in\mathbb{R}$,

$$\lvert x\rvert=\begin{cases}x, & x\ge 0,\\ -x, & x<0.\end{cases}$$

The number $\lvert x-a\rvert$ is the *distance* between $x$ and $a$ on the number line.
</div>

Directly from the definition: $\lvert x\rvert\ge0$; $\lvert x\rvert=0\iff x=0$; $\lvert xy\rvert=\lvert x\rvert\,\lvert y\rvert$; $\sqrt{x^2}=\lvert x\rvert$; $-\lvert x\rvert\le x\le\lvert x\rvert$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Absolute value and intervals).** Let $r>0$. Then

$$\lvert x-a\rvert<r \iff a-r<x<a+r,$$

and $\lvert x-a\rvert>r \iff x<a-r$ or $x>a+r$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $x\ge a$ then $\lvert x-a\rvert=x-a$, so $\lvert x-a\rvert<r\iff x<a+r$; together with $x\ge a>a-r$ this gives $a-r<x<a+r$. If $x<a$ then $\lvert x-a\rvert=a-x$, so $\lvert x-a\rvert<r\iff x>a-r$; together with $x<a<a+r$ we again get $a-r<x<a+r$. The second part is proved the same way: for $x\ge a$ the condition becomes $x>a+r$, for $x<a$ it becomes $x<a-r$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Triangle inequality).** For all $a,b\in\mathbb{R}$,

$$\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** We have $-\lvert a\rvert\le a\le\lvert a\rvert$ and $-\lvert b\rvert\le b\le\lvert b\rvert$. Adding,

$$-(\lvert a\rvert+\lvert b\rvert)\le a+b\le\lvert a\rvert+\lvert b\rvert .$$

By Theorem 1 (with $\le$), this says $\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Remark.** The form used most in analysis is $\lvert x-z\rvert\le\lvert x-y\rvert+\lvert y-z\rvert$: going from $x$ to $z$ through $y$ is never shorter than going straight. Put $a=x-y$, $b=y-z$ in Theorem 2.
</div>

## Solving inequalities with absolute values

General method: find the points where each expression inside an absolute value is zero, split the line into intervals there, and drop the absolute values on each interval.

<div class="textbook-example" markdown="1">
**Example 1.** Solve $\lvert 2x-3\rvert\le5$.

By Theorem 1: $-5\le 2x-3\le 5$. Add 3: $-2\le 2x\le 8$. Divide by 2: $-1\le x\le 4$. Solution set $[-1,4]$.

Check: $x=4$ gives $\lvert 5\rvert=5$ (equality), $x=5$ gives $\lvert 7\rvert=7>5$ (rejected).
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Solve $\lvert x-1\rvert+\lvert x+2\rvert=5$.

Split points: $x=1$ and $x=-2$.

- $x\ge1$: $(x-1)+(x+2)=5$, so $2x+1=5$, $x=2$. Satisfies $x\ge1$.
- $-2\le x<1$: $(1-x)+(x+2)=5$, so $3=5$. No solution.
- $x<-2$: $(1-x)+(-x-2)=5$, so $-2x-1=5$, $x=-3$. Satisfies $x<-2$.

Solutions: $x=-3$ or $x=2$. Geometrically: the distances from $x$ to $1$ and to $-2$ add up to 5, while those two points are 3 apart, so $x$ lies outside $[-2,1]$, one unit beyond an endpoint.
</div>

## Supremum and infimum

The set $A=\lbrace 1-\tfrac1n \mid n=1,2,3,\dots\rbrace =\lbrace 0,\ \tfrac12,\ \tfrac23,\ \tfrac34,\dots\rbrace $ has no largest element: every element is beaten by another. Yet every element is below 1, and 1 is the "tightest" upper bound. The supremum captures exactly this.

<div class="textbook-definition" markdown="1">
**Definition 2 (Upper bound, supremum).** Let $A\subset\mathbb{R}$ be nonempty.

- $M$ is an *upper bound* of $A$ if $x\le M$ for all $x\in A$. If one exists, $A$ is *bounded above*.
- $s$ is the *supremum* (least upper bound) of $A$, written $s=\sup A$, if $s$ is an upper bound and $s\le M$ for every upper bound $M$.

Lower bounds and the infimum $\inf A$ are defined the same way with the inequalities reversed.
</div>

<div class="textbook-theorem" markdown="1">
**Completeness axiom.** Every nonempty subset of $\mathbb{R}$ that is bounded above has a supremum in $\mathbb{R}$.
</div>

The rationals $\mathbb{Q}$ fail this: $\lbrace q\in\mathbb{Q}\mid q^2<2\rbrace $ is bounded above, but its would-be supremum is $\sqrt2\notin\mathbb{Q}$. All the big theorems of Calculus I (intermediate value, Weierstrass, convergence of monotone sequences) rest on this axiom.

<div class="textbook-lemma" markdown="1">
**Lemma 1 (ε criterion for the supremum).** Let $s$ be an upper bound of $A$. Then $s=\sup A$ if and only if for every $\varepsilon>0$ there is $x\in A$ with $x>s-\varepsilon$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** ($\Rightarrow$) Let $\varepsilon>0$. Since $s-\varepsilon<s$ and $s$ is the least upper bound, $s-\varepsilon$ is not an upper bound, so some $x\in A$ has $x>s-\varepsilon$.

($\Leftarrow$) Suppose an upper bound $M<s$ exists. Take $\varepsilon=s-M>0$; then some $x\in A$ has $x>s-\varepsilon=M$, contradicting that $M$ is an upper bound. So every upper bound is $\ge s$, i.e. $s=\sup A$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** For $A=\lbrace 1-\tfrac1n\mid n\ge1\rbrace $, show $\sup A=1$ and $\inf A=0$.

- $1$ is an upper bound since $1-\tfrac1n<1$.
- Let $\varepsilon>0$. Choose an integer $n>\tfrac1\varepsilon$; then $\tfrac1n<\varepsilon$, so $1-\tfrac1n>1-\varepsilon$. By Lemma 1, $\sup A=1$. Note $1\notin A$: a supremum need not be attained.
- $0=1-\tfrac11\in A$ and every element is $\ge0$, so $\inf A=0$, and this time it is attained (it is the minimum).

Numerically: for $\varepsilon=0.001$, $n=1001$ gives $1-\tfrac1{1001}\approx0.999001>0.999$.
</div>

## Applications

**Tolerances in engineering.** A resistor labelled $100\,\Omega\pm5\%$ has true value $R$ with $\lvert R-100\rvert\le5$. Two of them in series give $R_1+R_2$, and by the triangle inequality

$$\lvert (R_1+R_2)-200\rvert\le\lvert R_1-100\rvert+\lvert R_2-100\rvert\le 10 .$$

Absolute errors add up; the relative error stays $10/200=5\%$.

**Machine learning: gradient clipping.** When training a neural network one often replaces a gradient $g$ by $\operatorname{clip}(g)=\max(-c,\min(g,c))$, which guarantees $\lvert\operatorname{clip}(g)\rvert\le c$. With $c=1$: $g=3.2$ becomes $1$; $g=-0.4$ is unchanged.

## Exercises

**Basic.**

1. Solve $\lvert x+4\rvert<3$.
2. Write $\lbrace x\mid \lvert x-7\rvert\le 0.5\rbrace $ as an interval.

<details markdown="1">
<summary>Answers</summary>

1. $-3<x+4<3$, so $-7<x<-1$.
2. $[6.5,\ 7.5]$.

</details>

**Intermediate.**

3. Solve $\lvert x-2\rvert>\lvert x+1\rvert$.
4. Find $\sup$ and $\inf$ of $B=\lbrace \tfrac{n}{n+1}\mid n\ge1\rbrace $. Do they belong to $B$?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. Both sides are nonnegative, so square: $x^2-4x+4>x^2+2x+1$, i.e. $-6x>-3$, $x<\tfrac12$. (Geometrically: $x$ is closer to $-1$ than to $2$, i.e. left of the midpoint $\tfrac12$.)
4. $\inf B=\tfrac12\in B$ ($n=1$), $\sup B=1\notin B$. For $\varepsilon>0$ take $n>\tfrac1\varepsilon$, since $1-\tfrac{n}{n+1}=\tfrac1{n+1}<\varepsilon$.
{: start="3"}

</details>

**Advanced.**

5. Prove $\big\lvert\lvert a\rvert-\lvert b\rvert\big\rvert\le\lvert a-b\rvert$.
6. Let $A,B$ be nonempty and bounded above, and $A+B=\lbrace a+b\mid a\in A,\ b\in B\rbrace $. Prove $\sup(A+B)=\sup A+\sup B$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Write $a=(a-b)+b$ and use Theorem 2: $\lvert a\rvert-\lvert b\rvert\le\lvert a-b\rvert$. Swap $a,b$ to get $\lvert b\rvert-\lvert a\rvert\le\lvert a-b\rvert$.
6. $\sup A+\sup B$ is an upper bound of $A+B$. Given $\varepsilon>0$ pick $a>\sup A-\varepsilon/2$, $b>\sup B-\varepsilon/2$; then $a+b>\sup A+\sup B-\varepsilon$. Use Lemma 1.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Solve the inequality $\lvert x^2 - 5x + 6\rvert \le x + 1$.
8. Solve the inequality $\lvert x - 1\rvert + \lvert x - 3\rvert > 4$.
9. Find $\sup A$ and $\inf A$ for $A = \lbrace \dfrac{(-1)^n}{n} + \dfrac{1 - (-1)^n}{2} \mid n \in \mathbb{N}^*\rbrace $.
10. Find $\sup B$ and $\inf B$ for $B = \lbrace \dfrac{m}{m + n} \mid m, n \in \mathbb{N}^*\rbrace $.
11. Prove that for all $a, b \in \mathbb{R}$, $\lvert a + b\rvert + \lvert a - b\rvert \ge \lvert a\rvert + \lvert b\rvert$.
12. Let $A \subset \mathbb{R}$ be nonempty and bounded, and let $c < 0$. Set $cA = \lbrace ca \mid a \in A\rbrace $. Prove that $\sup(cA) = c\inf A$ and $\inf(cA) = c\sup A$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. We need $x \ge -1$, and $-(x+1) \le x^2 - 5x + 6 \le x + 1$. The left inequality $x^2 - 4x + 7 \ge 0$ always holds; the right inequality $x^2 - 6x + 5 \le 0$ gives $1 \le x \le 5$. Solution set: $[1, 5]$.
8. Split at $1$ and $3$: for $x \ge 3$, $2x - 4 > 4 \implies x > 4$; for $1 \le x < 3$, $2 > 4$ (no solution); for $x < 1$, $4 - 2x > 4 \implies x < 0$. Solution set: $(-\infty, 0) \cup (4, +\infty)$.
9. For even $n = 2k$, elements are $\tfrac{1}{2k} \in (0, \tfrac{1}{2}]$; for odd $n = 2k-1$, elements are $1 - \tfrac{1}{2k-1} \in [0, 1)$. Thus $\inf A = 0 \in A$ (at $n=1$) and $\sup A = 1 \notin A$.
10. Every element lies in $(0, 1)$. Fixing $m = 1$ and letting $n \to \infty$ gives $\inf B = 0 \notin B$; fixing $n = 1$ and letting $m \to \infty$ gives $\sup B = 1 \notin B$.
11. By the triangle inequality, $\lvert a+b\rvert + \lvert a-b\rvert \ge \lvert (a+b)+(a-b)\rvert = 2\lvert a\rvert$ and similarly $\ge 2\lvert b\rvert$. Adding both inequalities and dividing by $2$ yields the result.
12. Since $a \ge \inf A$ for all $a \in A$ and $c < 0$, $ca \le c\inf A$, so $c\inf A$ is an upper bound of $cA$. Given $\varepsilon > 0$, choose $a \in A$ with $a < \inf A + \tfrac{\varepsilon}{\lvert c\rvert}$; then $ca > c\inf A - \varepsilon$. Hence $\sup(cA) = c\inf A$; the proof for $\inf(cA)$ is analogous.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\lvert x-a\rvert$ is a distance; $\lvert x-a\rvert<r\iff a-r<x<a+r$.
- The triangle inequality $\lvert a+b\rvert\le\lvert a\rvert+\lvert b\rvert$ is the main estimating tool of the course.
- For equations and inequalities with absolute values, split the line where the inner expressions vanish.
- $\sup A$ is the least upper bound; check it with the ε criterion. Completeness of $\mathbb{R}$ guarantees a supremum for every nonempty set bounded above.
</div>
