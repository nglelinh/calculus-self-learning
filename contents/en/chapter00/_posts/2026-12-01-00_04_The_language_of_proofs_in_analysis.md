---
layout: post
title: "The language of proofs in analysis"
chapter: '00'
order: 4
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "The quantifiers for all and there exists, negating statements with several quantifiers, contrapositive, contradiction and induction: getting ready for ε–δ."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- read and write statements with $\forall$ (for all) and $\exists$ (there exists), and see that the order of quantifiers changes the meaning;
- negate a statement with several quantifiers mechanically and correctly;
- prove statements by contrapositive, contradiction and induction;
- write a short proof of the form "let $\varepsilon>0$, choose $\delta=\dots$".

</div>

## Why this lesson

Here is the definition of "the sequence $a_n$ converges to $L$" from chapter 7:

$$\forall\varepsilon>0\ \ \exists N\ \ \forall n\ge N:\quad \lvert a_n-L\rvert<\varepsilon .$$

It has three quantifiers in a row. To prove that a sequence does *not* converge, you must negate exactly this statement. Students lose most marks in chapters 1 and 7 by misreading or mis-negating statements like this, not by computing.

## Quantifiers and their order

<div class="textbook-definition" markdown="1">
**Definition 1 (Quantifiers).** Let $P(x)$ be a statement depending on a variable $x$ in a set $X$.

- $\forall x\in X:\ P(x)$ means $P(x)$ is true for every $x$ in $X$.
- $\exists x\in X:\ P(x)$ means at least one $x$ in $X$ makes $P(x)$ true.
</div>

Order matters. Compare, for $x,y\in\mathbb{R}$:

- $\forall x\ \exists y:\ y>x$. True: given $x$, take $y=x+1$. Here $y$ may depend on $x$.
- $\exists y\ \forall x:\ y>x$. False: no real number exceeds every real number.

In the ε–δ definition, "$\forall\varepsilon\ \exists\delta$" lets $\delta$ depend on $\varepsilon$. That is why we write things like $\delta=\varepsilon/3$ or $\delta=\min(1,\varepsilon/5)$.

## Negation

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Negation rules).**

$$\neg\big(\forall x:\ P(x)\big)\iff \exists x:\ \neg P(x),\qquad \neg\big(\exists x:\ P(x)\big)\iff \forall x:\ \neg P(x).$$

Also $\neg(P\wedge Q)\iff\neg P\vee\neg Q$, $\neg(P\vee Q)\iff\neg P\wedge\neg Q$, and $\neg(P\Rightarrow Q)\iff P\wedge\neg Q$.
</div>

Working rule: go from left to right, turn each $\forall$ into $\exists$ and each $\exists$ into $\forall$, then negate the final condition. The negation of $<$ is $\ge$.

<div class="textbook-example" markdown="1">
**Example 1.** Negate "the sequence $a_n$ converges to $L$":

$$\exists\varepsilon>0\ \ \forall N\ \ \exists n\ge N:\quad \lvert a_n-L\rvert\ge\varepsilon .$$

In words: there is an error $\varepsilon$ such that however far you go, some later term is at least $\varepsilon$ away from $L$.

Use it: $a_n=(-1)^n$ does not converge to 1. Take $\varepsilon=1$. Given any $N$, pick an odd $n\ge N$. Then $\lvert a_n-1\rvert=\lvert-1-1\rvert=2\ge1$.
</div>

## Contrapositive and contradiction

<div class="textbook-lemma" markdown="1">
**Lemma 1 (Contrapositive).** $P\Rightarrow Q$ is equivalent to $\neg Q\Rightarrow\neg P$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $P\Rightarrow Q$ is false only when $P$ is true and $Q$ false. $\neg Q\Rightarrow\neg P$ is false only when $\neg Q$ is true and $\neg P$ false, i.e. again when $Q$ is false and $P$ true. The two statements fail in exactly the same case, so they are equivalent.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Contrapositive).** Prove: for an integer $n$, if $n^2$ is even then $n$ is even.

Prove the contrapositive: if $n$ is odd then $n^2$ is odd. Write $n=2k+1$; then $n^2=4k^2+4k+1=2(2k^2+2k)+1$ is odd.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $\sqrt2$ is irrational.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By contradiction. Suppose $\sqrt2=\tfrac pq$ with $p,q$ positive integers and the fraction in lowest terms. Squaring, $p^2=2q^2$, so $p^2$ is even, hence $p$ is even by Example 2, $p=2m$. Then $4m^2=2q^2$, i.e. $q^2=2m^2$, so $q$ is even too. Both $p$ and $q$ are even, contradicting lowest terms.
</div>

## Mathematical induction

To prove $P(n)$ for all $n\ge n_0$: check $P(n_0)$ (base case), then prove $P(n)\Rightarrow P(n+1)$ for all $n\ge n_0$ (inductive step).

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Bernoulli's inequality).** For $x\ge-1$ and every integer $n\ge1$,

$$(1+x)^n\ge1+nx .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $n=1$ both sides are equal. Assume $(1+x)^n\ge1+nx$. Since $1+x\ge0$, multiplying by $1+x$ keeps the direction:

$$(1+x)^{n+1}\ge(1+nx)(1+x)=1+(n+1)x+nx^2\ge1+(n+1)x .$$

So the inequality holds for $n+1$.
</div>

Bernoulli's inequality is used in chapter 7 to prove $q^n\to0$ for $0<q<1$ and that $(1+1/n)^n$ is increasing.

## A first ε–δ proof

<div class="textbook-example" markdown="1">
**Example 3.** Prove: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-2\rvert<\delta\Rightarrow\lvert 3x-6\rvert<\varepsilon$.

*Scratch work.* We need $\lvert3x-6\rvert=3\lvert x-2\rvert<\varepsilon$, i.e. $\lvert x-2\rvert<\varepsilon/3$. So choose $\delta=\varepsilon/3$.

*Write-up.* Let $\varepsilon>0$. Set $\delta=\varepsilon/3>0$. If $\lvert x-2\rvert<\delta$ then $\lvert3x-6\rvert=3\lvert x-2\rvert<3\delta=\varepsilon$.

With numbers: $\varepsilon=0.03$ gives $\delta=0.01$. Take $x=2.009$: $\lvert3x-6\rvert=0.027<0.03$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Remark.** An ε–δ proof always has two parts: scratch work (going backwards from the goal to find $\delta$) and the write-up (going forwards from the chosen $\delta$). The reader only needs the write-up, but the writer must do the scratch work first.
</div>

## Applications

**Machine learning: one counterexample refutes a "for all".** The claim "gradient descent decreases the loss for every learning rate $\eta>0$" has the form $\forall\eta$. One $\eta$ is enough to refute it.

Take $f(x)=x^2$. The update is $x_{k+1}=x_k-\eta f\'(x_k)=x_k-2\eta x_k=(1-2\eta)x_k$. With $\eta=1.5$ the factor is $-2$: from $x_0=1$ we get $-2,\ 4,\ -8,\dots$ and $f(x_k)=4^k$ grows without bound. The correct statement needs a condition: for $0<\eta<1$, $\lvert1-2\eta\rvert<1$ and $x_k\to0$.

**Engineering: tolerance specifications.** "For every allowed output error $\varepsilon$ there is an input tolerance $\delta$" is how an engineer says a system is stable. If the output is $y=3x$, the input tolerance must be three times smaller than the output tolerance, exactly as in Example 3.

## Exercises

**Basic.**

1. Negate: "Every student in the class has at least one test scored 10."
2. Is $\forall x\in\mathbb{R}\ \exists y\in\mathbb{R}:\ x+y=0$ true? What about $\exists y\ \forall x:\ x+y=0$?

<details markdown="1">
<summary>Answers</summary>

1. Some student in the class has no test scored 10.
2. The first is true (take $y=-x$). The second is false.

</details>

**Intermediate.**

3. Negate: $\forall\varepsilon>0\ \exists\delta>0\ \forall x:\ \lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$.
4. Prove by induction: $1+2+\dots+n=\dfrac{n(n+1)}2$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\exists\varepsilon>0\ \forall\delta>0\ \exists x:\ \lvert x-a\rvert<\delta$ and $\lvert f(x)-L\rvert\ge\varepsilon$.
4. Base case $n=1$ holds. Step: $\dfrac{n(n+1)}2+(n+1)=\dfrac{(n+1)(n+2)}2$.
{: start="3"}

</details>

**Advanced.**

5. Prove that $\sqrt3$ is irrational.
6. Prove: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-1\rvert<\delta\Rightarrow\lvert x^2-1\rvert<\varepsilon$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. As in Theorem 2, using: if $3\mid p^2$ then $3\mid p$ (check $p=3k+1$ and $p=3k+2$).
6. $\lvert x^2-1\rvert=\lvert x-1\rvert\,\lvert x+1\rvert$. If $\lvert x-1\rvert<1$ then $0<x<2$, so $\lvert x+1\rvert<3$. Choose $\delta=\min(1,\varepsilon/3)$.
{: start="5"}

</details>

## Demidovich Problem Set (Chapter 0)

Ten foundational analysis problems from B. P. Demidovich (*Problems in Mathematical Analysis*, Ch. 1, Sec. 1–2):

1. Prove $\lvert x + y\rvert \le \lvert x\rvert + \lvert y\rvert$ and deduce $\lvert\lvert x\rvert - \lvert y\rvert\rvert \le \lvert x - y\rvert$.
2. Solve the inequality $\lvert 2x - 5\rvert < 3$.
3. Find the domain of $y = \sqrt{x^2 - 4} + \dfrac{1}{\ln(5 - x)}$.
4. Find the range of $y = \dfrac{x}{1 + x^2}$.
5. Determine the parity of $f(x) = \ln\dfrac{1 + x}{1 - x}$.
6. Find the fundamental period of $f(x) = \sin 3x + \cos\dfrac{x}{2}$.
7. Find the inverse of $y = \dfrac{e^x - e^{-x}}{2}$.
8. Prove by induction: $1^2 + 2^2 + \dots + n^2 = \dfrac{n(n+1)(2n+1)}{6}$.
9. Prove Bernoulli's inequality: $(1 + x)^n \ge 1 + nx$ for $x \ge -1$, $n \in \mathbb{N}$.
10. For $f(x) = \dfrac{x - 1}{x + 1}$, compute $f(f(x))$ and $f^{(4)}(x)$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 0)</summary>

1. Square both sides using $xy \le \lvert xy\rvert$; then write $x = (x-y)+y$ and swap $x,y$.
2. $1 < x < 4$.
3. $D = (-\infty, -2] \cup [2, 4) \cup (4, 5)$.
4. $\left[-\tfrac{1}{2}, \tfrac{1}{2}\right]$.
5. $f(-x) = -f(x)$ on $(-1, 1)$: odd function.
6. $\text{lcm}(2\pi/3, 4\pi) = 4\pi$.
7. $x = \ln(y + \sqrt{y^2 + 1})$.
8. Base $n=1$; add $(k+1)^2$ in the inductive step.
9. Multiply $(1+kx)(1+x) = 1 + (k+1)x + kx^2 \ge 1 + (k+1)x$.
10. $f(f(x)) = -1/x$, so $f^{(4)}(x) = x$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\forall x\ \exists y$ lets $y$ depend on $x$; swapping quantifiers can change the meaning.
- Negation: swap $\forall\leftrightarrow\exists$ from left to right and negate the final condition; $\neg(P\Rightarrow Q)$ is $P\wedge\neg Q$.
- Contrapositive: prove $\neg Q\Rightarrow\neg P$. Contradiction: assume the opposite and reach an impossibility.
- Induction: base case and step $P(n)\Rightarrow P(n+1)$. Bernoulli's inequality $(1+x)^n\ge1+nx$.
- ε–δ proofs: scratch work to find $\delta$, then write forwards.
</div>
