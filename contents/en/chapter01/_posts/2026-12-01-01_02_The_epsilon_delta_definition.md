---
layout: post
title: "The ε–δ definition of a limit"
chapter: '01'
order: 2
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "The precise definition of a limit, choosing δ in terms of ε for linear and quadratic functions, uniqueness of limits."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain *why* the intuitive notion of "arbitrarily close" must be formalized as an $\varepsilon$–$\delta$ error game;
- state the $\varepsilon$–$\delta$ definition of $\lim_{x\to a}f(x)=L$ and interpret it using horizontal and vertical bands;
- prove limits of linear, quadratic, and simple rational functions by choosing $\delta$ in terms of $\varepsilon$;
- prove that a limit, if it exists, is unique using the triangle inequality;
- prove that a limit does not exist by negating the $\varepsilon$–$\delta$ definition.

</div>

## 1. Opening problem: From engineering tolerance to a precise definition

A PT100 temperature sensor has resistance $R(T)=100(1+0.00385\,T)$ ohms at temperature $T$ (°C). A measuring circuit requires $R(T)$ to stay within $0.1\,\Omega$ of its standard value at $25\,^\circ\text{C}$. How tightly must the temperature $T$ be controlled around $25\,^\circ\text{C}$?

We solve the error inequality directly:

$$
\lvert R(T)-R(25)\rvert=0.385\,\lvert T-25\rvert<0.1\iff\lvert T-25\rvert<\frac{0.1}{0.385}\approx0.26 .
$$

Here:
- **The allowed output error** is $\varepsilon = 0.1\,\Omega$;
- **The resulting input tolerance** is $\delta \approx 0.26\,^\circ\text{C}$.

If the circuit becomes even more demanding, say $\varepsilon = 0.001\,\Omega$, we simply tighten $\delta = \frac{0.001}{0.385} \approx 0.0026\,^\circ\text{C}$.

In lesson 01_01, we said $\lim_{x\to a}f(x)=L$ means "$f(x)$ is arbitrarily close to $L$ when $x$ is sufficiently close to $a$." Yet the phrases *"arbitrarily close"* and *"sufficiently close"* are too vague for rigorous mathematics: is $0.1$ close enough, or must it be $10^{-9}$? The nineteenth-century answer of Cauchy and Weierstrass was to turn those two phrases into a **dialogue between two numbers, $\varepsilon$ and $\delta$**: for *every* error threshold $\varepsilon > 0$ you name, I can always supply a corresponding input tolerance $\delta > 0$.

## 2. Geometric intuition: The horizontal-band, vertical-band game

{% include reel.html src="01_02_gioi_han_epsilon_delta.mp4" caption="The ε–δ definition of a limit: for every ε band around L, there exists a δ corridor around a (Vietnamese narration)." %}

![Epsilon-delta band definition]({{ site.baseurl }}/img/chapter01/01_02_epsilon_delta.svg)
*Horizontal tolerance band $(L-\varepsilon, L+\varepsilon)$ and matching vertical band $(a-\delta, a+\delta)$ in the $\varepsilon\text{--}\delta$ definition.*

Think of the $\varepsilon$–$\delta$ definition as a two-player game on the graph of $y = f(x)$:

1. **The challenger picks $\varepsilon > 0$:** They draw a **horizontal band** $(L - \varepsilon,\, L + \varepsilon)$ centered on the line $y = L$. Their demand: *"Keep the graph inside this horizontal corridor!"*
2. **You respond with $\delta > 0$:** You draw a **vertical band** $(a - \delta,\, a + \delta)$ around $x = a$ (with the single line $x = a$ punched out).
3. **The winning condition:** Every piece of the graph inside the vertical band (excluding $x = a$) must fall completely inside the horizontal band. If you can do this for *every* $\varepsilon > 0$, no matter how small, you win—the limit is indeed $L$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Limit).** Let $f$ be defined on an open interval containing $a$, except possibly at $a$. We say $f$ has limit $L$ as $x$ approaches $a$, written $\lim_{x\to a}f(x)=L$, if

$$\forall\varepsilon>0\ \ \exists\delta>0\ \ \forall x:\quad 0<\lvert x-a\rvert<\delta\ \Rightarrow\ \lvert f(x)-L\rvert<\varepsilon .$$

</div>

The condition $0 < \lvert x - a\rvert$ removes the point $x = a$, matching the intuition from lesson 01_01 that $f(a)$ has no effect on the limit.

## 3. Exploring how to choose $\delta$ in terms of $\varepsilon$

For a linear function, finding $\delta$ only requires dividing by the slope. For a nonlinear function like $f(x) = x^2$, however, the slope changes with position—how do we choose $\delta$ safely?

<div class="textbook-example" markdown="1">
**Experiment 1 (Hunting for $\delta$ in $\lim_{x\to 3} x^2 = 9$).** We need $\lvert x^2 - 9\rvert = \lvert x - 3\rvert\,\lvert x + 3\rvert < \varepsilon$. The table below compares two strategies for picking $\delta$ as $\varepsilon$ shrinks:

| $\varepsilon$ | Actual $\delta_{\max}$ (right side $x > 3$) | Safe formula $\delta = \min\left(1, \dfrac{\varepsilon}{7}\right)$ | $\lvert x^2 - 9\rvert$ at $x = 3 + \delta$ |
|---|---|---|---|
| $1.0$ | $\sqrt{10} - 3 \approx 0.1623$ | $0.1429$ | $0.8776 < 1.0$ |
| $0.1$ | $\sqrt{9.1} - 3 \approx 0.0166$ | $0.0143$ | $0.0860 < 0.1$ |
| $0.01$ | $\sqrt{9.01} - 3 \approx 0.001666$ | $0.001429$ | $0.00857 < 0.01$ |

Answer these $3$ exploration questions for yourself:
1. Why does column 3 use $\delta = \min\left(1, \dfrac{\varepsilon}{7}\right)$ instead of just $\dfrac{\varepsilon}{7}$? If $\varepsilon = 14$, what happens if we pick $\delta = \dfrac{14}{7} = 2$?
2. Where does the $7$ in the denominator come from? Could we replace the $1$ in $\min(1, \dots)$ with $0.5$, and if so, what would the denominator become?
3. If someone chooses a $\delta$ equal to half the value in column 3, is the proof still valid?

<details markdown="1">
<summary>Analysis of the experiment</summary>

1. If $\varepsilon = 14$ and we picked $\delta = 2$, then at $x = 4.9$ ($0 < \lvert x - 3\rvert < 2$), we get $\lvert 4.9^2 - 9\rvert = 15.01 > 14$—failure! Taking $\min(1, \dots)$ forces $\lvert x - 3\rvert < 1$ first so that $2 < x < 4$, guaranteeing $\lvert x + 3\rvert < 7$.
2. The number $7$ is an upper bound for $\lvert x + 3\rvert$ when $\lvert x - 3\rvert < 1$. If we assume $\lvert x - 3\rvert < 0.5$ instead, then $2.5 < x < 3.5 \implies \lvert x + 3\rvert < 6.5$, so $\delta = \min\left(0.5,\, \dfrac{\varepsilon}{6.5}\right)$ is completely valid!
3. Yes! In the $\varepsilon$–$\delta$ game, whenever a $\delta$ wins, every smaller $\delta' \in (0, \delta)$ (a narrower vertical band) also wins. We never need the *largest* possible $\delta$, only **one** $\delta > 0$ that works.

</details>
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Linear function).** Prove $\lim_{x\to3}(2x+1)=7$.

*Scratch.* $\lvert(2x+1)-7\rvert=2\lvert x-3\rvert$. To make this less than $\varepsilon$, we need $\lvert x-3\rvert<\varepsilon/2$.

*Proof.* Let $\varepsilon>0$ and choose $\delta=\varepsilon/2$. If $0<\lvert x-3\rvert<\delta$, then $\lvert(2x+1)-7\rvert=2\lvert x-3\rvert<2\delta=\varepsilon$.

With $\varepsilon=0.01$: $\delta=0.005$. Any linear function $mx+b$ ($m\ne0$) allows $\delta=\varepsilon/\lvert m\rvert$: the steeper the line, the narrower the vertical band.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Quadratic function).** Prove $\lim_{x\to3}x^2=9$.

*Scratch.* $\lvert x^2-9\rvert=\lvert x-3\rvert\,\lvert x+3\rvert$. The factor $\lvert x+3\rvert$ varies with $x$, so we bound it first. If $\lvert x-3\rvert<1$, then $2<x<4$, so $\lvert x+3\rvert<7$. Then $\lvert x^2-9\rvert<7\lvert x-3\rvert$, and $\lvert x-3\rvert<\varepsilon/7$ suffices.

*Proof.* Let $\varepsilon>0$ and choose $\delta=\min\left(1,\tfrac{\varepsilon}{7}\right)$. If $0<\lvert x-3\rvert<\delta$, then $\lvert x-3\rvert<1$, so $\lvert x+3\rvert<7$, and

$$\lvert x^2-9\rvert=\lvert x-3\rvert\,\lvert x+3\rvert<\frac{\varepsilon}{7}\cdot7=\varepsilon .$$

With $\varepsilon=0.01$: $\delta\approx0.00143$. Check $x=3.0014$: $x^2=9.00840196$, off by $0.0084<0.01$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Function with a hole).** Prove $\lim_{x\to1}\dfrac{x^2-1}{x-1}=2$.

For $x\ne1$, $\dfrac{x^2-1}{x-1}-2=(x+1)-2=x-1$. Let $\varepsilon>0$ and choose $\delta=\varepsilon$. If $0<\lvert x-1\rvert<\delta$, then the error is $\lvert x-1\rvert<\varepsilon$. The condition $x\ne1$ (from $0<\lvert x-1\rvert$) is precisely what permits canceling $(x-1)$. This also proves Theorem 1 of lesson 01_01 in this case.
</div>

## 4. Mathematical essence: Uniqueness and proving non-existence

A natural question arises: can a function simultaneously approach two distinct limits $L \ne M$ as $x \to a$? Intuition says no—and the $\varepsilon$–$\delta$ definition proves it with a single clever choice of $\varepsilon$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Limits are unique).** If $\lim_{x\to a}f(x)=L$ and $\lim_{x\to a}f(x)=M$, then $L=M$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $L\ne M$. Set $\varepsilon=\tfrac{\lvert L-M\rvert}{2}>0$ (half the distance between the two numbers). There exists $\delta_1>0$ such that $0<\lvert x-a\rvert<\delta_1\Rightarrow\lvert f(x)-L\rvert<\varepsilon$, and $\delta_2>0$ such that $0<\lvert x-a\rvert<\delta_2\Rightarrow\lvert f(x)-M\rvert<\varepsilon$. Pick any $x$ with $0<\lvert x-a\rvert<\min(\delta_1,\delta_2)$. By the triangle inequality,

$$\lvert L-M\rvert\le\lvert L-f(x)\rvert+\lvert f(x)-M\rvert<2\varepsilon=\lvert L-M\rvert,$$

a contradiction. Hence $L = M$.
</div>

**A subtle point to remember:** Here the two horizontal bands $(L-\varepsilon, L+\varepsilon)$ and $(M-\varepsilon, M+\varepsilon)$ are completely disjoint because $\varepsilon = \frac{\lvert L-M\rvert}{2}$. A single value $f(x)$ cannot lie inside two disjoint bands at once! It is specifically the quantifier order $\forall\varepsilon\ \exists\delta$ that makes this work: reversing it to $\exists\delta\ \forall\varepsilon$ would collapse the definition to something trivial (satisfied only by constant functions).

### Negating the definition: When does a limit fail to exist?

Negating Definition 1 (lesson 00_04): $\lim_{x\to a}f(x)\ne L$ when

$$\exists\varepsilon>0\ \ \forall\delta>0\ \ \exists x:\ 0<\lvert x-a\rvert<\delta\ \text{and}\ \lvert f(x)-L\rvert\ge\varepsilon .$$

In other words, to prove that no limit exists, we only need to exhibit **one fixed threshold $\varepsilon > 0$** such that no matter how narrow the challenger's vertical band $\delta$ is, some point inside it pushes $f(x)$ outside the horizontal band.

<div class="textbook-example" markdown="1">
**Example 4.** The sign function $\operatorname{sgn}x$ ($1$ for $x>0$, $-1$ for $x<0$, $0$ at $x=0$) has no limit at $0$.

Suppose the limit were $L$. Take $\varepsilon=1$. For any $\delta>0$, the two points $x=\pm\tfrac{\delta}{2}$ satisfy $0<\lvert x\rvert<\delta$ and have values $1$ and $-1$. If both were strictly within $1$ of $L$, then $2=\lvert1-(-1)\rvert\le\lvert1-L\rvert+\lvert L+1\rvert<2$, which is impossible. Thus at least one point has $\lvert f(x)-L\rvert\ge1$.
</div>

## 5. Interactive illustration and visual video

Use the interactive tool and video below to observe how $\delta$ shrinks as $\varepsilon$ decreases, and to see when the $\varepsilon$–$\delta$ game fails:

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta-en.html" title="Finding δ for a given ε" description="Shrink ε and watch the largest admissible δ." height="760px" %}

{% include reel.html src="epsilon-delta-game.mp4" caption="The ε–δ game for x² at 2: each round ε shrinks and δ follows; for a jump no δ wins; a function with a hole (x² − 4)/(x − 2) that still has limit 4, the squeezed oscillation 4 + 2(x − 2) sin(1/(x − 2)) with δ = ε/2, the undamped oscillation 4 + sin(1/(x − 2)) with no limit, and a written proof with δ = min(1, ε/5) (silent video, about 3 minutes 11 seconds)." %}

## 6. Applications

### Group A – Measurement engineering and sensor calibration
The PT100 sensor problem at the start is one step of verifying $\lim_{T\to25}R(T)=R(25)$ with $\varepsilon=0.1$. Because $R(T)$ is linear with sensitivity (slope) $0.385\,\Omega/^\circ\text{C}$, every output error requirement $\varepsilon$ of the measuring circuit translates directly into a temperature control tolerance $\delta=\varepsilon/0.385$. In hardware design, the ratio $\varepsilon/\delta$ is the sensor's error amplification factor.

### Group B – Machine learning: Lipschitz sensitivity and model robustness
If a model $f$ satisfies $\lvert f(x)-f(y)\rvert\le K\lvert x-y\rvert$ (with Lipschitz constant $K > 0$), then for any output tolerance $\varepsilon$ we can always choose $\delta=\varepsilon/K$. Research on the adversarial robustness of neural networks uses this exact idea: if the network's Lipschitz constant $K$ is kept small, small perturbations ($\delta$) to an input image cannot shift the output probabilities by more than $\varepsilon$.

## 7. Exercises and extensions

**Tier 1 – Computational.**

1. Prove $\lim_{x\to2}(5x-2)=8$. What is $\delta$ for $\varepsilon=0.1$?
2. Prove $\lim_{x\to a}c=c$ for a constant $c$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $\lvert(5x-2)-8\rvert=5\lvert x-2\rvert$; choose $\delta=\varepsilon/5$. For $\varepsilon=0.1$: $\delta=0.02$.
2. $\lvert c-c\rvert=0<\varepsilon$ for every $x$; any $\delta$ works, e.g., $\delta=1$.

</details>

**Tier 2 – Conceptual.**

3. Prove $\lim_{x\to2}\dfrac{1}{x}=\dfrac{1}{2}$.
4. Prove $\lim_{x\to-1}(x^2+x)=0$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $\left\lvert\tfrac{1}{x}-\tfrac{1}{2}\right\rvert=\dfrac{\lvert x-2\rvert}{2\lvert x\rvert}$. If $\lvert x-2\rvert<1$, then $x>1$, so this is $<\tfrac{1}{2}\lvert x-2\rvert$. Choose $\delta=\min(1,2\varepsilon)$.
4. $\lvert x^2+x\rvert=\lvert x+1\rvert\,\lvert x\rvert$. If $\lvert x+1\rvert<1$, then $\lvert x\rvert<2$. Choose $\delta=\min(1,\varepsilon/2)$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Prove $\lim_{x\to4}\sqrt x=2$.
6. Prove: if $\lim_{x\to a}f(x)=L>0$, then there exists $\delta>0$ such that $f(x)>\tfrac{L}{2}$ for all $0<\lvert x-a\rvert<\delta$ (sign preservation).
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $\lvert\sqrt x-2\rvert=\dfrac{\lvert x-4\rvert}{\sqrt x+2}\le\dfrac{\lvert x-4\rvert}{2}$. Choose $\delta=\min(4,2\varepsilon)$ so that $x>0$.
6. Apply the definition with $\varepsilon=\tfrac{L}{2}$: $f(x)>L-\tfrac{L}{2}$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* When proving $\lim_{x\to 2}\dfrac{1}{x} = \dfrac{1}{2}$ (Exercise 3), why can we assume $\lvert x - 2\rvert < 1$ beforehand, yet we **cannot** assume $\lvert x - 2\rvert < 3$?
8. *(Comparing quantifier order)* Consider the statement with reversed quantifiers: *"$\exists\delta > 0\ \forall\varepsilon > 0\ \forall x: 0 < \lvert x - a\rvert < \delta \Rightarrow \lvert f(x) - L\rvert < \varepsilon$"*. What very special property must $f$ satisfy for this statement to hold?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. Assuming $\lvert x - 2\rvert < 3$ puts $x$ in $(-1, 5)$, which includes $x = 0$—where $\dfrac{1}{x}$ is undefined and unbounded! The auxiliary bound $\lvert x - a\rvert < r$ must be small enough to stay clear of all singularities (such as $x = 0$).
8. For a fixed $\delta > 0$, $\lvert f(x) - L\rvert < \varepsilon$ must hold for *every* $\varepsilon > 0$, forcing $\lvert f(x) - L\rvert = 0$, i.e., $f(x) \equiv L$ (a constant function) on $(a-\delta, a+\delta)\setminus\lbrace a\rbrace$. The reversed statement is far too restrictive to capture the concept of a limit.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Exploration)* Generalize Example 1: if $f$ satisfies the Lipschitz condition $\lvert f(x) - f(a)\rvert \le K\lvert x - a\rvert$ for all $x$ near $a$ (with constant $K > 0$), prove $\lim_{x\to a} f(x) = f(a)$ with a single-line choice of $\delta$. Conversely, does $f(x) = \sqrt{x}$ at $a = 0$ (approached from the right, $x \ge 0$) satisfy a Lipschitz condition, and what is $\delta$ in terms of $\varepsilon$?
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. For any $\varepsilon > 0$, choose $\delta = \varepsilon/K$: whenever $\lvert x - a\rvert < \delta$, $\lvert f(x) - f(a)\rvert \le K\lvert x - a\rvert < K\delta = \varepsilon$. For $f(x) = \sqrt{x}$ at $0^+$: the ratio $\frac{\sqrt{x}-0}{x-0} = \frac{1}{\sqrt{x}} \to +\infty$, so **no** finite Lipschitz constant $K$ exists; nevertheless, the right-hand limit is still $0$ by choosing $\delta = \varepsilon^2$.
{: start="9"}

</details>

**Synthesis (Demidovich style).**

7. Use the $\varepsilon$–$\delta$ definition to prove $\lim_{x\to 3}(x^2 - 4x + 5) = 2$.
8. Use the $\varepsilon$–$\delta$ definition to prove $\lim_{x\to 1}\dfrac{x}{x + 1} = \dfrac{1}{2}$.
9. Find an explicit $\delta > 0$ corresponding to $\varepsilon = 0.01$ for $\lim_{x\to 2} x^3 = 8$.
10. Use the $\varepsilon$–$\delta$ definition to prove $\lim_{x\to 0} x\sin\dfrac{1}{x} = 0$.
11. Let $f(x) = 1$ for $x > 0$ and $f(x) = 0$ for $x \le 0$. Prove directly from the $\varepsilon$–$\delta$ definition that $\lim_{x\to 0} f(x)$ does not exist.
12. Prove local boundedness: if $\lim_{x\to a} f(x) = L$ is finite, then there exist $\delta > 0$ and $M > 0$ such that $\lvert f(x)\rvert \le M$ for all $0 < \lvert x - a\rvert < \delta$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $\lvert (x^2 - 4x + 5) - 2\rvert = \lvert x - 3\rvert\,\lvert x - 1\rvert$. If $\lvert x - 3\rvert < 1$, then $2 < x < 4$, so $\lvert x - 1\rvert < 3$. Choose $\delta = \min(1, \varepsilon/3)$.
8. $\left\lvert\dfrac{x}{x+1} - \dfrac{1}{2}\right\rvert = \dfrac{\lvert x - 1\rvert}{2\lvert x + 1\rvert}$. If $\lvert x - 1\rvert < 1$, then $x > 0$, so $\lvert x + 1\rvert > 1$. Choose $\delta = \min(1, 2\varepsilon)$.
9. $\lvert x^3 - 8\rvert = \lvert x - 2\rvert\,\lvert x^2 + 2x + 4\rvert$. When $\lvert x - 2\rvert < 1$, $1 < x < 3$ so $x^2 + 2x + 4 < 19$. Take $\delta = \dfrac{0.01}{19} = \dfrac{1}{1900} \approx 5.26\cdot 10^{-4}$.
10. $\left\lvert x\sin\dfrac{1}{x} - 0\right\rvert \le \lvert x\rvert$. For any $\varepsilon > 0$, choose $\delta = \varepsilon$.
11. Suppose the limit is $L$. Take $\varepsilon = \tfrac{1}{2}$. For any $\delta > 0$, pick $x_1 = \tfrac{\delta}{2} > 0$ ($f(x_1) = 1$) and $x_2 = -\tfrac{\delta}{2} < 0$ ($f(x_2) = 0$). Since $1 = \lvert 1 - 0\rvert \le \lvert 1 - L\rvert + \lvert L - 0\rvert$, at least one difference is $\ge \tfrac{1}{2}$, a contradiction.
12. Apply the definition with $\varepsilon = 1$: there exists $\delta > 0$ such that $\lvert f(x) - L\rvert < 1$ for $0 < \lvert x - a\rvert < \delta$. By the triangle inequality, $\lvert f(x)\rvert < \lvert L\rvert + 1 = M$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **The $\varepsilon$–$\delta$ definition:** For every output error $\varepsilon > 0$, there exists an input tolerance $\delta > 0$ such that $0<\lvert x-a\rvert<\delta\Rightarrow\lvert f(x)-L\rvert<\varepsilon$ (the vertical band forces the graph inside the horizontal band).
- **Technique for finding $\delta$:** Factor $\lvert f(x)-L\rvert=\lvert x-a\rvert\cdot(\text{factor})$, impose an auxiliary condition $\lvert x-a\rvert<r$ (often $r = 1$, avoiding all singularities) to bound the factor by a constant $C$, and take $\delta=\min\left(r, \frac{\varepsilon}{C}\right)$.
- **Uniqueness & Negation:** Limits are unique by the triangle inequality. To prove a limit does not exist, exhibit one fixed $\varepsilon > 0$ for which every $\delta > 0$ fails.
</div>
