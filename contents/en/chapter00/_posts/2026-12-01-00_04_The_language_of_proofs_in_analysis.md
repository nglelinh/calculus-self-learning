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

- read and interpret statements with multiple quantifiers $\forall$ (for all) and $\exists$ (there exists), and explain why swapping quantifiers changes the meaning;
- negate a statement with nested quantifiers accurately without confusion;
- choose and carry out proofs by contrapositive, contradiction, and mathematical induction;
- write a complete proof of the form "let $\varepsilon>0$, choose $\delta=\dots$" following the scratch-work-backwards, write-up-forwards workflow.

</div>

## 1. Opening problem: Reading the blueprint of an Analysis definition

Look at the definition of "the sequence $(a_n)$ converges to $L$" from Chapter 7 (and its $\varepsilon$–$\delta$ sibling in Chapter 1):

$$\forall\varepsilon>0\ \ \exists N\ \ \forall n\ge N:\quad \lvert a_n-L\rvert<\varepsilon .$$

In control engineering, a system stability specification has the exact same structure: *"For every allowable output error $\varepsilon > 0$, there exists an input tolerance $\delta > 0$ such that every input deviation smaller than $\delta$ keeps the output deviation smaller than $\varepsilon$."*

**Questions:**
1. The formula above has $3$ quantifiers in a row ($\forall$, $\exists$, $\forall$). If we swap $\forall\varepsilon$ and $\exists N$, does the meaning change?
2. To prove that a sequence does *not* converge to $L$ (or that a system is *not* stable), what opposite statement must we prove?
3. In practice, students lose marks in Chapters 1 and 7 mainly not from miscomputing derivatives or integrals, but from misreading or mis-negating multi-quantifier statements like this. How do we turn reading, negating, and proving such statements into a reliable skill?

## 2. Two-player game intuition: Quantifiers and their order

![Two-player quantifier game]({{ site.baseurl }}/img/chapter00/00_04_quantifier_game.svg)
*Quantifier order matters: $\forall\varepsilon > 0, \exists\delta > 0$ ($\delta$ depends on $\varepsilon$) versus $\exists\delta > 0, \forall\varepsilon > 0$ (fixed $\delta$).*

The most intuitive way to understand a multi-quantifier statement is to imagine a **two-player challenge game** between an **Adversary** (who picks $\forall$) and **You** (who picks $\exists$):
- The statement $\forall x\ \exists y:\ y > x$ means: the Adversary chooses any number $x$ first, and then You choose $y$ so that $y > x$. You **always win** because you can wait for the Adversary's $x$ and pick $y = x + 1$ ($y$ is allowed to depend on $x$).
- The statement $\exists y\ \forall x:\ y > x$ means: You must lock in a *fixed* number $y$ *first*, and then the Adversary chooses $x$ to beat it. You **always lose** because the Adversary simply picks $x = y + 1$.

In the $\varepsilon$–$\delta$ definition ($\forall\varepsilon>0\ \exists\delta>0\dots$), placing $\forall\varepsilon$ before $\exists\delta$ means **the Adversary sets the error challenge $\varepsilon$ first, and then You choose $\delta$ depending on $\varepsilon$** (such as $\delta = \varepsilon/3$ or $\delta = \min(1, \varepsilon/5)$).

## 3. Precise definitions and theorems: Quantifiers, negation, contrapositive, and induction

<div class="textbook-definition" markdown="1">
**Definition 1 (Quantifiers).** Let $P(x)$ be a statement depending on a variable $x$ in a set $X$.

- $\forall x\in X:\ P(x)$ means $P(x)$ is true for every $x$ in $X$.
- $\exists x\in X:\ P(x)$ means there is at least one $x$ in $X$ that makes $P(x)$ true.
</div>

### Negating statements with multiple quantifiers

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Negation rules).**

$$\neg\big(\forall x:\ P(x)\big)\iff \exists x:\ \neg P(x),\qquad \neg\big(\exists x:\ P(x)\big)\iff \forall x:\ \neg P(x).$$

Also $\neg(P\wedge Q)\iff\neg P\vee\neg Q$, $\neg(P\vee Q)\iff\neg P\wedge\neg Q$, and $\neg(P\Rightarrow Q)\iff P\wedge\neg Q$.
</div>

The working rule is compact: scan from left to right, flip every $\forall$ to $\exists$ and every $\exists$ to $\forall$, then negate the final conclusion (remembering that the negation of $<$ is $\ge$, and the negation of $P\Rightarrow Q$ is "$P$ holds yet $Q$ fails").

<div class="textbook-example" markdown="1">
**Example 1.** Negate "the sequence $a_n$ converges to $L$":

$$\exists\varepsilon>0\ \ \forall N\ \ \exists n\ge N:\quad \lvert a_n-L\rvert\ge\varepsilon .$$

In words: there is an error threshold $\varepsilon$ such that no matter how far you go, some later term still differs from $L$ by at least $\varepsilon$.

Application: the sequence $a_n=(-1)^n$ does not converge to $1$. Choose $\varepsilon=1$. Given any $N$, pick an odd $n\ge N$. Then $\lvert a_n-1\rvert=\lvert-1-1\rvert=2\ge1$.
</div>

### Contrapositive and contradiction

<div class="textbook-lemma" markdown="1">
**Lemma 1 (Contrapositive).** $P\Rightarrow Q$ is equivalent to $\neg Q\Rightarrow\neg P$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $P\Rightarrow Q$ is false only when $P$ is true and $Q$ is false. $\neg Q\Rightarrow\neg P$ is false only when $\neg Q$ is true and $\neg P$ is false—that is, again when $Q$ is false and $P$ is true. The two statements fail in the exact same case, so they are equivalent.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Contrapositive).** Prove: for an integer $n$, if $n^2$ is even then $n$ is even.

Prove the contrapositive: if $n$ is odd then $n^2$ is odd. Writing $n=2k+1$, we get $n^2=4k^2+4k+1=2(2k^2+2k)+1$, which is odd.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $\sqrt2$ is irrational.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** By contradiction. Suppose $\sqrt2=\tfrac pq$ with $p,q$ positive integers in lowest terms. Squaring gives $p^2=2q^2$, so $p^2$ is even; by Example 2, $p$ is even, say $p=2m$. Substituting gives $4m^2=2q^2$, so $q^2=2m^2$, meaning $q$ is also even. Thus both $p$ and $q$ are even, contradicting that the fraction is in lowest terms.
</div>

### Mathematical induction

To prove $P(n)$ for all $n\ge n_0$: verify $P(n_0)$ (base case), then prove $P(n)\Rightarrow P(n+1)$ for all $n\ge n_0$ (inductive step).

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Bernoulli's inequality).** For $x\ge-1$ and every integer $n\ge1$,

$$(1+x)^n\ge1+nx .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $n=1$ both sides are equal. Assume $(1+x)^n\ge1+nx$. Since $1+x\ge0$, multiplying both sides by $1+x$ preserves the inequality:

$$(1+x)^{n+1}\ge(1+nx)(1+x)=1+(n+1)x+nx^2\ge1+(n+1)x .$$

Thus the inequality holds for $n+1$.
</div>

Bernoulli's inequality is used in Chapter 7 to prove $q^n\to0$ when $0<q<1$ and that the sequence $(1+1/n)^n$ is increasing.

## 4. Mathematical essence: Why must $\varepsilon$–$\delta$ proofs be drafted backwards and written forwards?

A newcomer to Analysis often wonders: *"Why does the textbook solution suddenly set $\delta = \varepsilon/3$ or $\delta = \min(1, \varepsilon/5)$ as if pulling the right guess out of thin air?"*

The secret lies in separating **the discovery process (scratch work)** from **the presentation (write-up)**:
1. **Scratch work (working backwards from the goal):** Start from the output inequality $\lvert f(x) - L\rvert < \varepsilon$ and manipulate it algebraically to see what condition on $\lvert x - a\rvert$ is *sufficient* to imply it. That reveals the formula for $\delta$.
2. **Write-up (working forwards from the hypothesis):** In the formal proof, we must start with "Let $\varepsilon > 0$ be arbitrary. Set $\delta = \dots$", then assume $\lvert x - a\rvert < \delta$ and deduce $\lvert f(x) - L\rvert < \varepsilon$.

<div class="textbook-example" markdown="1">
**Example 3.** Prove: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-2\rvert<\delta\Rightarrow\lvert 3x-6\rvert<\varepsilon$.

*Scratch work.* We need $\lvert3x-6\rvert=3\lvert x-2\rvert<\varepsilon$, i.e., $\lvert x-2\rvert<\varepsilon/3$. So choose $\delta=\varepsilon/3$.

*Write-up.* Let $\varepsilon>0$. Set $\delta=\varepsilon/3>0$. If $\lvert x-2\rvert<\delta$, then $\lvert3x-6\rvert=3\lvert x-2\rvert<3\delta=\varepsilon$.

With concrete numbers: $\varepsilon=0.03$ gives $\delta=0.01$. Taking $x=2.009$: $\lvert3x-6\rvert=0.027<0.03$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Remark.** The reader only sees the *forward write-up*, but the author always has to do the *backward scratch work* first. Never try to memorize formulas for $\delta$—always work backwards from $\lvert f(x) - L\rvert < \varepsilon$.
</div>

## 5. Numerical experiment and discovery

<div class="textbook-example" markdown="1">
**Experiment 1.** Let us test the $\varepsilon$–$\delta$ game directly for $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-2\rvert<\delta \implies \lvert 3x-6\rvert<\varepsilon$ (using the rule $\delta = \varepsilon/3$):

| Adversary's $\varepsilon$ | Your $\delta = \varepsilon/3$ | Test $x$ with $\lvert x-2\rvert < \delta$ | Output error $\lvert 3x-6\rvert$ | Passes $< \varepsilon$? |
|---|---|---|---|---|
| $0.3$ | $0.1$ | $2.08$ | $0.24$ | Yes ($0.24 < 0.3$) |
| $0.03$ | $0.01$ | $2.009$ | $0.027$ | Yes ($0.027 < 0.03$) |
| $0.001$ | $0.00033\dots$ | $1.9998$ | $0.0006$ | Yes ($0.0006 < 0.001$) |

Answer the following $4$ discovery questions from the table above:
1. If you fix $\delta = 0.01$ for every round instead of $\delta = \varepsilon/3$, in which row of the table will you "lose" (i.e., there exists $x$ with $\lvert x-2\rvert < 0.01$ yet $\lvert 3x-6\rvert \ge \varepsilon$)?
2. If you choose $\delta = \varepsilon/6$ (half of $\varepsilon/3$), is the proof still valid?
3. Why can we never choose $\delta$ equal to $0$?
4. For the statement "the sequence $a_n = (-1)^n$ converges to $1$", why does the Adversary only need a single number $\varepsilon = 1$ to beat You for every $N$?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. In row 3 ($\varepsilon = 0.001$): if $\delta = 0.01$ is kept fixed, the Adversary picks $x = 2.005$ (which satisfies $\lvert x-2\rvert = 0.005 < 0.01$) yet $\lvert 3x-6\rvert = 0.015 \ge 0.001$. That is why $\delta$ **must** depend on $\varepsilon$.
2. Still valid! If $\lvert x-2\rvert < \varepsilon/6$, then $\lvert 3x-6\rvert < \varepsilon/2 < \varepsilon$. In an $\varepsilon$–$\delta$ proof, $\delta$ does not need to be as large as possible—only small enough.
3. If $\delta = 0$, the condition $0 < \lvert x-2\rvert < \delta$ becomes vacuous, giving no control over nearby points around $2$.
4. Because in the negated statement $\exists\varepsilon>0\ \forall N\ \exists n\ge N:\ \lvert a_n-1\rvert \ge \varepsilon$, the leading quantifier is $\exists\varepsilon$, so finding just *one* counterexample value $\varepsilon = 1$ suffices to refute convergence.

</details>
</div>

## 6. Applications

Quantifier reasoning, proof by contradiction, and $\varepsilon$–$\delta$ estimates appear directly in algorithms and systems engineering.

### Group A – Machine learning and algorithm verification

- **One counterexample refutes a "for all":** Consider the claim *"gradient descent decreases the loss for every learning rate $\eta>0$"* (of the form $\forall\eta>0$). To refute it, by the Negation Rules we only need to exhibit **one** value of $\eta$ for which the algorithm diverges.
  Take $f(x)=x^2$. The update is $x_{k+1}=x_k-\eta f'(x_k)=x_k-2\eta x_k=(1-2\eta)x_k$. With $\eta=1.5$, the factor is $-2$: starting from $x_0=1$ gives $1, -2, 4, -8,\dots$ and $f(x_k)=4^k$ grows without bound. The true statement must restrict the quantifier: for $0<\eta<1$, $\lvert1-2\eta\rvert<1$ and $x_k\to0$.

### Group B – Systems engineering and tolerance specifications

- **Input–output tolerance specification (opening problem):** The sentence *"For every allowable output error $\varepsilon$, there exists an input tolerance $\delta$..."* is literally the definition of continuity for a system's transfer function. If a linear amplifier has output $y=3x$ near the operating point $x=2$, then as Example 3 showed, the input tolerance $\delta$ must be at least $3$ times smaller than the allowable output error $\varepsilon$.

## 7. Exercises and extensions

The exercises are organized across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory & Extension.

**Tier 1 – Computational.**

1. Negate the statement: "Every student in the class has at least one test scored 10."
2. Is $\forall x\in\mathbb{R}\ \exists y\in\mathbb{R}:\ x+y=0$ true? What about $\exists y\ \forall x:\ x+y=0$?

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. Some student in the class has no test scored 10.
2. The first statement is true (choose $y=-x$). The second statement is false.

</details>

**Tier 2 – Conceptual.**

3. Negate: $\forall\varepsilon>0\ \exists\delta>0\ \forall x:\ \lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$.
4. Prove by induction: $1+2+\dots+n=\dfrac{n(n+1)}2$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $\exists\varepsilon>0\ \forall\delta>0\ \exists x:\ \lvert x-a\rvert<\delta$ and $\lvert f(x)-L\rvert\ge\varepsilon$.
4. Base case $n=1$ holds. Inductive step: $\dfrac{n(n+1)}2+(n+1)=\dfrac{(n+1)(n+2)}2$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Prove that $\sqrt3$ is irrational.
6. Prove: $\forall\varepsilon>0\ \exists\delta>0:\ \lvert x-1\rvert<\delta\Rightarrow\lvert x^2-1\rvert<\varepsilon$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. Proceed as in Theorem 2, using: if $3\mid p^2$ then $3\mid p$ (check $p=3k+1$ and $p=3k+2$).
6. $\lvert x^2-1\rvert=\lvert x-1\rvert\,\lvert x+1\rvert$. If $\lvert x-1\rvert<1$, then $0<x<2$, so $\lvert x+1\rvert<3$. Choose $\delta=\min(1,\varepsilon/3)$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Strategic choice)* When should you use a **contrapositive** proof ($\neg Q \Rightarrow \neg P$) and when should you use a proof by **contradiction** (assuming $P \wedge \neg Q$ to derive a contradiction)? Compare them using the two examples: "if $n^2$ is even then $n$ is even" and "$\sqrt{2}$ is irrational."
8. *(Critical thinking)* In Problem 6 ($\lvert x-1\rvert < \delta \Rightarrow \lvert x^2 - 1\rvert < \varepsilon$), a student writes as scratch work: "$\lvert x^2 - 1\rvert = \lvert x-1\rvert\lvert x+1\rvert < \varepsilon \implies \lvert x-1\rvert < \dfrac{\varepsilon}{\lvert x+1\rvert}$", and concludes: "Choose $\delta = \dfrac{\varepsilon}{\lvert x+1\rvert}$." Where is the error in this choice of $\delta$?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. Use **contrapositive** when the statement has a clear $P \Rightarrow Q$ form and the negated conclusion $\neg Q$ gives a direct algebraic formula leading to $\neg P$ (like $n$ odd $\implies n^2$ odd). Use **contradiction** when the conclusion is not naturally an implication (like $\sqrt{2}$ is irrational) or when you need to draw a contradiction from any consequence of assuming the opposite.
8. It is wrong because the quantifier order is $\forall\varepsilon>0\ \exists\delta>0\ \forall x$, meaning $\delta$ may depend only on $\varepsilon$ (and the center $a=1$), **never on the variable $x$**! We must bound $\lvert x+1\rvert$ from above by a constant (such as $3$ by also requiring $\lvert x-1\rvert < 1$).
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading — Induction paradox when the base case is missing)* Consider the obviously false statement: *"Every natural number $n \ge 1$ equals $n + 1$."* A student writes the inductive step: *"Assume $P(n)$ holds, i.e., $n = n+1$. Adding $1$ to both sides gives $n+1 = n+2$, so $P(n+1)$ holds!"* This inductive step is completely valid logically, so why is the statement still false? Also, look up the classic flaw in the *"All horses are the same color"* paradox (the breakdown in stepping from $n=1$ to $n=2$).
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. The inductive step $P(n) \Rightarrow P(n+1)$ is valid (because the premise $P(n)$ is always false, making the implication vacuously true), but the **base case** $P(1)$ ($1 = 2$) is false, so the dominoes never start falling. In the "all horses are the same color" paradox, the inductive step relies on overlapping two sets of size $n-1$, whose intersection is **empty** when $n = 2$, breaking the link from $n=1$ to $n=2$.
{: start="9"}

</details>

## Demidovich Problem Set (Chapter 0)

Ten foundational analysis problems from B. P. Demidovich (*Problems in Mathematical Analysis*, Ch. 1, Sec. 1–2):

1. Prove $\lvert x + y\rvert \le \lvert x\rvert + \lvert y\rvert$ and deduce $\lvert\lvert x\rvert - \lvert y\rvert\rvert \le \lvert x - y\rvert$.
2. Solve the inequality $\lvert 2x - 5\rvert < 3$.
3. Find the domain of $y = \sqrt{x^2 - 4} + \dfrac{1}{\ln(5 - x)}$.
4. Find the range of $y = \dfrac{x}{1 + x^2}$.
5. Determine the parity of $f(x) = \ln\dfrac{1 + x}{1 - x}$.
6. Find the fundamental period of $f(x) = \sin 3x + \cos\dfrac{x}{2}$.
7. Find the inverse of $y = \dfrac{e^x - e^{-x}}{2}$ (the $\sinh x$ function).
8. Prove by induction: $1^2 + 2^2 + \dots + n^2 = \dfrac{n(n+1)(2n+1)}{6}$.
9. Prove Bernoulli's inequality: $(1 + x)^n \ge 1 + nx$ for all $x \ge -1$ and $n \in \mathbb{N}$.
10. For $f(x) = \dfrac{x - 1}{x + 1}$, compute $f(f(x))$ and $f(f(f(f(x))))$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 0)</summary>

1. Square both sides using $xy \le \lvert xy\rvert$; then substitute $x = (x-y)+y$ and swap $x,y$.
2. $-3 < 2x - 5 < 3 \iff 1 < x < 4$.
3. We need $x^2 \ge 4$, $5 - x > 0$, and $5 - x \ne 1$, so $D = (-\infty, -2] \cup [2, 4) \cup (4, 5)$.
4. $\lvert y\rvert = \dfrac{\lvert x\rvert}{1+x^2} \le \dfrac{1}{2}$, so $y \in \left[-\tfrac{1}{2}, \tfrac{1}{2}\right]$.
5. $f(-x) = \ln\dfrac{1-x}{1+x} = -f(x)$ on $(-1, 1)$: odd function.
6. The period of $\sin 3x$ is $\tfrac{2\pi}{3}$ and of $\cos\tfrac{x}{2}$ is $4\pi \implies$ fundamental period $T = 4\pi$.
7. $e^{2x} - 2ye^x - 1 = 0 \implies e^x = y + \sqrt{y^2 + 1} \implies x = \ln(y + \sqrt{y^2+1})$.
8. Check $n=1$; in the inductive step add $(k+1)^2$ to $\tfrac{k(k+1)(2k+1)}{6}$.
9. True for $n=1$; multiplying by $(1+x) \ge 0$ gives $(1+x)^{k+1} \ge (1+kx)(1+x) = 1+(k+1)x+kx^2 \ge 1+(k+1)x$.
10. $f(f(x)) = -\dfrac{1}{x}$, so $f^{(4)}(x) = f(f(-1/x)) = x$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Quantifiers & order:** $\forall x\ \exists y$ lets $y$ depend on $x$; swapping quantifiers completely changes the meaning of a statement.
- **Negation:** scan from left to right, swap $\forall\leftrightarrow\exists$, and negate the final condition; $\neg(P\Rightarrow Q)$ is equivalent to $P\wedge\neg Q$.
- **Proof techniques:** contrapositive ($\neg Q\Rightarrow\neg P$), contradiction (assuming the opposite to derive an impossibility), and induction (base case + inductive step $P(n)\Rightarrow P(n+1)$).
- **$\varepsilon$–$\delta$ workflow:** always do scratch work backwards from $\lvert f(x)-L\rvert<\varepsilon$ to find a $\delta$ depending only on $\varepsilon$, then write the proof forwards from the chosen $\delta$.
</div>
