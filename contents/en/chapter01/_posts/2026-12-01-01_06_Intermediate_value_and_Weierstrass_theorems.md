---
layout: post
title: "The intermediate value theorem and the Weierstrass theorem"
chapter: '01'
order: 6
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "A continuous function on a closed interval takes every intermediate value and attains its maximum and minimum; the bisection method; an introduction to uniform continuity."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain *why* continuity on a closed interval $[a, b]$ guarantees the existence of roots and extrema before searching for them numerically;
- state the intermediate value theorem and prove it using the supremum ($\sup$);
- use Bolzano's corollary to prove that an equation has a root and bracket the root via the bisection method;
- state the Weierstrass extreme value theorem and construct counterexamples when any hypothesis (closed, bounded, continuous) is dropped;
- distinguish continuity from uniform continuity using $x^2$ on $[0,1]$ and $\tfrac{1}{x}$ on $(0,1]$.

</div>

## 1. Opening problem: Guaranteeing a root before searching

The equation $x^3+x-1=0$ has no simple closed-form formula for its root. Yet we easily compute $f(0)=-1<0$ and $f(1)=1>0$. A practical question arises in both pure mathematics and numerical programming: if we write a root-finding algorithm on $[0, 1]$, how do we know for sure that the equation **has at least one root** so the algorithm does not run in vain?

Similarly, in economics, a firm has a continuous profit function $\Pi(q)$ over its capacity range $q \in [0, q_{\max}]$. How can we be certain that an **absolute maximum** profit output $q^*$ exists before searching for it with derivatives in Chapter 3?

Both existence questions are settled completely by three cornerstone theorems about continuous functions on a closed interval $[a, b]$: the **Intermediate Value Theorem**, the **Weierstrass Theorem**, and **Cantor's Theorem**.

## 2. Geometric intuition: Crossing the river without jumping and the safe closed interval

![Intermediate Value and Weierstrass Theorems]({{ site.baseurl }}/img/chapter01/01_06_ivt_weierstrass.svg)
*A continuous function on $[a, b]$ changing sign crosses zero at $c$ (IVT) and attains global max $M$ and min $m$ (Weierstrass).*

1. **Intermediate value (Bolzano–Cauchy theorem):** Picture the $x$-axis as a river. The graph of a continuous function $f$ starts on the lower bank ($f(a) < 0$) and ends on the upper bank ($f(b) > 0$). Because it cannot "leap" across the river (there are no jump discontinuities), the path is *forced* to cross the $x$-axis at some point $c \in (a, b)$.
2. **Weierstrass (Extrema on a closed interval):** If you walk continuously along a finite trail that includes both its starting and ending points ($[a, b]$), you cannot climb to infinite height (the path is bounded), nor can you approach a peak that has been "punched out" and miss it (the trail is continuous and includes both endpoints). Hence there must be both a highest step and a lowest step.
3. **Uniform continuity:** For $f(x) = \frac{1}{x}$ on $(0, 1]$, the closer you get to $0$ the steeper the curve becomes, so the tolerance $\delta$ must shrink toward $0$ depending on position $a$. On a closed interval $[a, b]$, by contrast, a continuous function cannot grow infinitely steep anywhere, so **one shared $\delta$** works at every point on the interval.

## 3. The intermediate value theorem and the role of completeness

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Intermediate value theorem).** Let $f$ be continuous on $[a,b]$ and let $y$ lie between $f(a)$ and $f(b)$. Then there exists $c\in[a,b]$ such that $f(c)=y$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Consider the case $f(a)<y<f(b)$ (the remaining cases are analogous or trivial). Set $S=\lbrace x\in[a,b]\mid f(x)<y\rbrace$. The set $S$ is nonempty (it contains $a$) and bounded above by $b$, so by the completeness of $\mathbb{R}$, $c=\sup S\in[a,b]$ exists.

- Suppose $f(c)<y$. Then $c\ne b$. By continuity at $c$, there exists $\delta>0$ such that $f(x)<y$ for all $x\in[c,c+\delta)\cap[a,b]$. These points belong to $S$ and exceed $c$, contradicting $c=\sup S$.
- Suppose $f(c)>y$. Then $c\ne a$. By continuity, there exists $\delta>0$ such that $f(x)>y$ for all $x\in(c-\delta,c]$. Thus no point of $S$ lies in $(c-\delta,c]$, and every point of $S$ is $\le c$; hence $c-\delta$ is an upper bound of $S$ strictly smaller than $c$, a contradiction.

Therefore $f(c)=y$.
</div>

**Mathematical essence ("Why did we need $\sup S$?"):**
The proof relies on the **completeness axiom of the real numbers $\mathbb{R}$**: every nonempty set bounded above has a least upper bound $\sup S$. If we worked only over the rationals $\mathbb{Q}$, the theorem would **collapse**! For example, $f(x) = x^2 - 2$ is continuous on $\mathbb{Q}$ with $f(1) = -1 < 0$ and $f(2) = 2 > 0$, yet no rational number $c \in \mathbb{Q}$ satisfies $f(c) = 0$ (since $\sqrt{2} \notin \mathbb{Q}$). Completeness of $\mathbb{R}$ is what "fills in" every gap on the number line so a continuous curve cannot slip through.

<div class="textbook-theorem" markdown="1">
**Corollary 1 (Bolzano).** If $f$ is continuous on $[a,b]$ and $f(a)f(b)<0$, then $f(x)=0$ has a root in $(a,b)$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Show that $\cos x=x$ has a root in $(0,1)$.

Let $g(x)=\cos x-x$, which is continuous on $[0, 1]$. We have $g(0)=1>0$ and $g(1)=\cos 1-1\approx-0.4597<0$. By Corollary 1, the equation has at least one root in $(0, 1)$.
</div>

## 4. Numerical experiments and exploration: The bisection method

Corollary 1 immediately yields a remarkably reliable root-finding algorithm: **bisection**.

<div class="textbook-example" markdown="1">
**Experiment 1 (Bracketing the root of $f(x)=x^3+x-1$ on $[0,1]$).** At each step, take the midpoint $c = \dfrac{a+b}{2}$ and keep the half-interval on which $f$ changes sign:

| Step | Bracket interval | Midpoint $c$ | $f(c)$ | Interval length |
|---|---|---|---|---|
| $1$ | $[0,\,1]$ | $0.5$ | $-0.375$ | $0.5$ |
| $2$ | $[0.5,\,1]$ | $0.75$ | $0.171875$ | $0.25$ |
| $3$ | $[0.5,\,0.75]$ | $0.625$ | $-0.130859$ | $0.125$ |
| $4$ | $[0.625,\,0.75]$ | $0.6875$ | $0.012451$ | $0.0625$ |
| $5$ | $[0.625,\,0.6875]$ | $0.65625$ | $-0.061127$ | $0.03125$ |
| $6$ | $[0.65625,\,0.6875]$ | $0.671875$ | $-0.024830$ | $0.015625$ |

After $6$ steps, the root is guaranteed to lie in $[0.671875,\,0.6875]$ (the true root is $x\approx0.682328$; since $f$ is strictly increasing, this root is unique).

Answer these $3$ exploration questions for yourself:
1. After $n$ bisection steps starting from $[a, b]$, what is the maximum possible error? How many steps are needed on $[0, 1]$ to guarantee an error below $10^{-6}$?
2. If $f$ changes sign on $[0, 1]$ and actually has **three** distinct roots, which root will bisection find?
3. If $f$ is **not continuous** on $[0, 1]$ (for instance, $f(x) = -1$ for $x < 0.5$ and $f(x) = 1$ for $x \ge 0.5$), will the bisection algorithm detect that something is wrong?

<details markdown="1">
<summary>Analysis of the experiment</summary>

1. After $n$ steps, the interval length is $(b-a)2^{-n}$. On $[0, 1]$: $2^{-n} < 10^{-6} \iff 2^n > 10^6 \implies n = 20$ steps ($2^{20} = 1\,048\,576$).
2. At each step, the half-interval with a sign change is retained (if both halves change sign or the midpoint is a root, the algorithm follows a fixed branch), so it converges to **one** root inside the interval rather than finding all roots.
3. No! Bisection still narrows the bracket down to $0.5$—where $f$ jumps in sign without ever equaling $0$. Checking **continuity** before running bisection is therefore mandatory.

</details>
</div>

## 5. The Weierstrass theorem and uniform continuity

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Weierstrass extreme value theorem).** If $f$ is continuous on $[a,b]$, then $f$ is bounded and attains a maximum and a minimum on $[a,b]$: there exist $x_1,x_2\in[a,b]$ such that $f(x_1)\le f(x)\le f(x_2)$ for all $x\in[a,b]$.
</div>

The proof requires the Bolzano–Weierstrass theorem on convergent subsequences, so it waits until Chapter 7. What matters most here is understanding **why not even a single hypothesis can be dropped**:

- *Not closed (open interval):* $f(x)=x$ is continuous on $(0,1)$ but attains neither a maximum nor a minimum (approaching $1$ and $0$ without ever reaching them).
- *Unbounded interval:* $f(x)=x$ is continuous on $[0,\infty)$ but has no maximum.
- *Not continuous:* $f(x)=\tfrac{1}{x}$ for $x\in(0,1]$ with $f(0)=0$ is defined on the closed interval $[0,1]$ but is unbounded.

Combining Theorems 1 and 2: **the image of a closed interval $[a,b]$ under a continuous function is a closed interval $[m,M]$**, where $m$ and $M$ are the minimum and maximum of $f$ on $[a, b]$.

### Uniform continuity

In the definition of continuity at $a$, $\delta$ may depend on both $\varepsilon$ and the point $a$. For $f(x)=\tfrac{1}{x}$ on $(0,1]$, the graph grows steeper near $0$, so $\delta$ must shrink continuously. **Uniform continuity** demands a single $\delta$ that works across every point of $I$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Uniform continuity).** $f$ is *uniformly continuous* on a set $I$ if

$$\forall\varepsilon>0\ \exists\delta>0\ \forall x,y\in I:\ \lvert x-y\rvert<\delta\Rightarrow\lvert f(x)-f(y)\rvert<\varepsilon .$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (Distinguishing continuity from uniform continuity).**

- $f(x)=x^2$ on $[0,1]$: $\lvert x^2-y^2\rvert=\lvert x+y\rvert\,\lvert x-y\rvert\le2\lvert x-y\rvert$. Choose $\delta=\tfrac{\varepsilon}{2}$ (independent of position). Thus $x^2$ is uniformly continuous on $[0,1]$.
- $f(x)=\tfrac{1}{x}$ on $(0,1]$: take $x=\tfrac{1}{n}$ and $y=\tfrac{1}{n+1}$. Then $\lvert x-y\rvert=\tfrac{1}{n(n+1)}\to0$, yet $\lvert f(x)-f(y)\rvert=1$. For $\varepsilon=1$, no single $\delta$ works everywhere. Thus $\frac{1}{x}$ is continuous on $(0, 1]$ but **not** uniformly continuous.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Cantor).** Every function continuous on a closed, bounded interval $[a,b]$ is uniformly continuous there.
</div>

Cantor's theorem is proved in Chapter 7 and is the reason every continuous function on a closed interval is Riemann integrable (Chapter 4).

### Interactive illustration

Select $\frac{1}{x}$ in the interactive tool below to watch the largest admissible $\delta$ drop toward $0$ as $a \to 0$:

{% include interactive-frame.html path="interactives/chapter01/epsilon-delta-en.html" title="Continuity and uniform continuity" description="Pick 1/x and watch the largest δ drop to 0 as a → 0 (right panel)." height="760px" %}

## 6. Applications

### Group A – Scientific computing: Bisection is the most reliable root finder
The `bisect` routine in numerical libraries (such as `scipy.optimize.bisect`) implements Experiment 1 verbatim. Although it converges more slowly than Newton's method (Chapter 3), bisection **always converges** whenever $f$ is continuous and changes sign at the endpoints, so it is routinely used to bracket a root safely before accelerating with Newton's method.

### Group B – Physics: Two antipodal points with the same temperature
On any great circle around the Earth (such as the equator), there always exist two diametrically opposite points at the **exact same temperature**. Let $T(\theta)$ be the temperature at angle $\theta$ (continuous and $2\pi$-periodic), and set $g(\theta)=T(\theta)-T(\theta+\pi)$. Then $g(\pi)=T(\pi)-T(2\pi)=-g(0)$. If $g(0)=0$, we are done; otherwise $g(0)$ and $g(\pi)$ have opposite signs, so by Corollary 1 there exists $\theta\in(0,\pi)$ such that $g(\theta)=0$, i.e., $T(\theta)=T(\theta+\pi)$.

### Group C – Economics: Guaranteeing an optimal output exists
A profit function $\Pi(q)$ continuous in output $q\in[0,q_{\max}]$ is guaranteed to attain its maximum at some output level in $[0, q_{\max}]$ (Theorem 2). This existence guarantee is the theoretical prerequisite before locating the optimum using derivatives in Chapter 3.

## 7. Exercises and extensions

The exercises are organized into **5 levels of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory.

**Tier 1 – Computational.**

1. Show that $x^5-3x+1=0$ has a root in $(0,1)$.
2. Does $f(x)=\tfrac{1}{x^2}$ on $[-1,1]\setminus\lbrace 0\rbrace$ have a maximum? Why is there no contradiction with Theorem 2?

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $f(0)=1>0$, $f(1)=-1<0$, and the polynomial is continuous on $[0, 1]$, so it has a root in $(0, 1)$.
2. No maximum (it is unbounded). The domain is not a closed interval and the function is undefined at $0$.

</details>

**Tier 2 – Conceptual.**

3. Perform $4$ bisection steps for $\cos x=x$ on $[0,1]$. Which interval contains the root?
4. Prove that every polynomial of odd degree has at least one real root.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. Midpoints: $0.5$ ($g>0$), $0.75$ ($g<0$), $0.625$ ($g>0$), $0.6875$ ($g>0$). The root lies in $[0.6875,\,0.75]$ (true root $\approx0.7391$).
4. With leading coefficient $a_n>0$: $p(x)\to+\infty$ as $x\to+\infty$ and $\to-\infty$ as $x\to-\infty$. Pick $b$ sufficiently large with $p(b)>0$ and $a$ sufficiently negative with $p(a)<0$, then apply Corollary 1 on $[a, b]$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Let $f:[0,1]\to[0,1]$ be continuous. Prove there exists $c$ with $f(c)=c$ (a fixed point).
6. Prove that $f(x)=\sqrt{x}$ is uniformly continuous on $[0,\infty)$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. Consider $g(x)=f(x)-x$: $g(0)=f(0)\ge0$, $g(1)=f(1)-1\le0$. If either equals $0$, we are done; otherwise they have opposite signs, so apply Corollary 1.
6. Show $\lvert\sqrt{x}-\sqrt{y}\rvert\le\sqrt{\lvert x-y\rvert}$ (square both sides, assuming $x\ge y$). For any $\varepsilon>0$, choose $\delta=\varepsilon^2$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* Consider $f(x) = x^2$ on the entire real line $\mathbb{R}$. It is continuous everywhere and has no vertical asymptotes. Is $f(x) = x^2$ **uniformly continuous** on $\mathbb{R}$? Explain why this does not contradict Cantor's theorem.
8. *(Critiquing Weierstrass)* Can there exist a continuous function $f: [0, 1] \to (0, 1)$ whose image $f([0, 1])$ is the entire open interval $(0, 1)$?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. **Not** uniformly continuous on $\mathbb{R}$! Take $x_n = n + \frac{1}{n}$ and $y_n = n$: $\lvert x_n - y_n\rvert = \frac{1}{n} \to 0$, yet $\lvert x_n^2 - y_n^2\rvert = 2 + \frac{1}{n^2} > 2$. There is no contradiction with Cantor's theorem because $\mathbb{R}$ is **not a closed, bounded interval**.
8. **Impossible!** By Theorems 1 and 2, the image of the closed interval $[0, 1]$ under a continuous function must be a closed interval $[m, M]$ (including both $m$ and $M$), never the open interval $(0, 1)$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(The mountain climber puzzle)* At $7\text{:}00\text{ a.m.}$, a hiker starts from the base of a mountain and reaches the summit at $5\text{:}00\text{ p.m.}$ (resting or varying speed at will). The next day, she starts from the summit at $7\text{:}00\text{ a.m.}$ and descends along the exact same trail, arriving at the base at $5\text{:}00\text{ p.m.}$ Use the intermediate value theorem to prove that there is at least one time of day at which she is at the **exact same elevation** on both days!
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Let $h_1(t)$ and $h_2(t)$ be her elevations at time $t \in [7, 17]$ on the ascent day and descent day (both continuous functions of time $t$). Consider $d(t) = h_1(t) - h_2(t)$: at $t = 7$, $d(7) = 0 - H < 0$; at $t = 17$, $d(17) = H - 0 > 0$. By the intermediate value theorem, there exists $t^* \in (7, 17)$ such that $h_1(t^*) = h_2(t^*)$.
{: start="9"}

</details>

## Demidovich Problem Set (Chapter 1)

Ten classic Limits & Continuity problems from Demidovich (Ch. 1, Sec. 3–5):

1. Evaluate $\lim_{x\to\infty}\dfrac{(2x-3)^{20}(3x+2)^{30}}{(2x+1)^{50}}$.
2. Evaluate $\lim_{x\to 2}\dfrac{x^3 - 8}{x^2 - 4}$.
3. Evaluate $\lim_{x\to\infty}\left(\sqrt{x^2 + ax} - \sqrt{x^2 + bx}\right)$.
4. Evaluate $\lim_{x\to 0}\dfrac{\sqrt{1 + \tan x} - \sqrt{1 + \sin x}}{x^3}$.
5. Evaluate $\lim_{x\to 0}\dfrac{1 - \cos x\sqrt{\cos 2x}}{x^2}$.
6. Evaluate $\lim_{x\to\infty}\left(\dfrac{x^2 + 1}{x^2 - 1}\right)^{x^2}$.
7. Evaluate $\lim_{x\to 0}\dfrac{a^x - b^x}{x}$ ($a, b > 0$).
8. Find $a$ so that $f(x) = \begin{cases} \dfrac{\sin 3x}{x}, & x \ne 0 \\\\ a, & x = 0 \end{cases}$ is continuous at $x = 0$.
9. Classify the discontinuity of $f(x) = \dfrac{1}{1 + e^{1/x}}$ at $x = 0$.
10. Prove that $x^5 - 3x = 1$ has at least one real root in $(1, 2)$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 1)</summary>

1. Leading coefficients: $\left(\tfrac{3}{2}\right)^{30}$.
2. $\lim_{x\to 2}\dfrac{(x-2)(x^2+2x+4)}{(x-2)(x+2)} = \dfrac{12}{4} = 3$.
3. Multiply by the conjugate: $\dfrac{(a-b)x}{\sqrt{x^2+ax}+\sqrt{x^2+bx}} \to \dfrac{a-b}{2}$.
4. $\dfrac{\tan x - \sin x}{x^3(\sqrt{1+\tan x}+\sqrt{1+\sin x})} \sim \dfrac{x^3/2}{2x^3} = \dfrac{1}{4}$.
5. $\ln(\cos x\sqrt{\cos 2x}) \sim -\tfrac{x^2}{2} - \tfrac{1}{2}(2x^2) = -\tfrac{3}{2}x^2 \implies \dfrac{3}{2}$.
6. $\left(1 + \dfrac{2}{x^2-1}\right)^{x^2} \to e^2$.
7. $\ln a - \ln b = \ln\dfrac{a}{b}$.
8. $a = \lim_{x\to 0}\dfrac{\sin 3x}{x} = 3$.
9. $\lim_{x\to 0^+} f(x) = 0$, $\lim_{x\to 0^-} f(x) = 1$: discontinuity of the first kind (jump $1$).
10. $g(1) = -3 < 0$, $g(2) = 25 > 0$, and $g$ is continuous, so a root exists in $(1, 2)$ by the Bolzano–Cauchy theorem.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Intermediate value theorem:** A continuous function on $[a,b]$ attains every value between $f(a)$ and $f(b)$ (proved via the completeness $\sup$ property of $\mathbb{R}$). If $f(a)f(b)<0$, a root exists in $(a,b)$; $n$ bisection steps give error $\le (b-a)2^{-n}$.
- **Weierstrass theorem:** A continuous function on a closed, bounded interval $[a,b]$ attains both its maximum and minimum. Dropping any one of the three hypotheses yields a counterexample.
- **Uniform continuity & Cantor:** Uniform continuity requires a single $\delta$ across all points ($\tfrac{1}{x}$ on $(0,1]$ is not uniformly continuous); every continuous function on a closed, bounded interval $[a,b]$ is uniformly continuous.
</div>
