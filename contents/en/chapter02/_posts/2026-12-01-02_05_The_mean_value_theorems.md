---
layout: post
title: "The mean value theorems"
chapter: '02'
order: 5
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "The theorems of Fermat, Rolle, Lagrange and Cauchy with proofs; consequences for constant and monotone functions; proving inequalities with the mean value theorem."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain the bridge between the *instantaneous* rate ($f'(c)$) and the *average* change over an interval ($\frac{f(b)-f(a)}{b-a}$);
- state and prove the chain of four theorems: Fermat, Rolle, Lagrange, and Cauchy;
- deduce from the sign of $f'$ whether $f$ is constant, strictly monotone, or Lipschitz continuous;
- apply Lagrange's mean value theorem to prove classic inequalities such as $\lvert\sin a - \sin b\rvert \le \lvert a - b\rvert$ and $\dfrac{x}{1+x} < \ln(1+x) < x$.

</div>

## 1. Opening Problem: Did the Car Definitely Speed?

A $15\text{ km}$ stretch of expressway has license-plate cameras at both the entry and exit gates (with a speed limit of $90\text{ km/h}$). A car passes the first camera at $8{:}00$ and the second camera at $8{:}09$ — taking exactly $9$ minutes ($0.15$ hours), for an average speed of $\dfrac{15}{0.15} = 100\text{ km/h}$.

Upon receiving a ticket, the driver protests: *"Both cameras only recorded timestamps, not instantaneous speed; when I passed each camera, I was driving at exactly $80\text{ km/h}$!"*

The question is: **Is it possible for a car to travel $15\text{ km}$ in $9$ minutes without its speedometer ever reading $100\text{ km/h}$ along the way?**

Intuition says no — and mathematics provides a rigorous guarantee: if position $s(t)$ varies continuously and has an instantaneous velocity at every moment, then **there must exist at least one instant $c$ at which the instantaneous velocity $s'(c)$ equals the average velocity $100\text{ km/h}$**. This is the content of **Lagrange's Mean Value Theorem** — the most important bridge between *local information* ($f'$) and *global behavior* ($f$).

## 2. Geometric Intuition: Chords and Parallel Tangents

![Mean Value Theorem]({{ site.baseurl }}/img/chapter02/02_05_mvt_rolle.svg)
*Mean Value Theorem: at least one point $c \in (a, b)$ has a tangent parallel to the secant chord.*

Observe the geometric progression from a hilltop to a tilted chord:

1. **Flat hilltop (Fermat):** If a smooth curve reaches a highest peak (local maximum) or lowest valley (local minimum) at an interior point $c$, the tangent at $c$ cannot tilt upward or downward — it must be **horizontal** ($f'(c) = 0$).
2. **Equal endpoints force a peak or valley in between (Rolle):** If a smooth string connects two points at the same height $f(a) = f(b)$, the string is either completely flat or must bulge up to a highest point or sag down to a lowest point at some interior $c \in (a, b)$ — where the tangent is horizontal ($f'(c) = 0$).
3. **Tilting the coordinate frame (Lagrange):** If $f(a) \ne f(b)$, connect the endpoints with a **chord** of slope $\dfrac{f(b)-f(a)}{b-a}$. If we tilt the page so that this chord becomes horizontal, the situation reduces directly to Rolle's theorem! The point where the tangent is parallel to the chord is precisely where $f'(c) = \dfrac{f(b)-f(a)}{b-a}$.

{% include reel.html src="mean-value-theorem.mp4" caption="The mean value theorem: a car covers 120 km in 2 hours, so at some moment the speedometer reads exactly 60 km/h, where the tangent is parallel to the secant; for x² the point c sits exactly in the middle, |x| has a corner so the theorem fails, the estimate |sin b − sin a| ≤ |b − a|, and estimating √101 by hand (silent video, about 3 minutes 5 seconds)." %}

## 3. Discovering Patterns Through Test Cases

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider three functions on $[-1, 1]$ that share the same endpoint values $f(-1) = f(1) = 1$:

| Function | $f(-1)$ and $f(1)$ | Differentiable on $(-1, 1)$? | Point $c \in (-1, 1)$ with $f'(c) = 0$ |
|---|---|---|---|
| $f_1(x) = x^2$ | $1$ and $1$ | Yes ($f_1'(x) = 2x$) | $c = 0$ (unique) |
| $f_2(x) = \cos(\pi x) + 2$ | $1$ and $1$ | Yes ($f_2'(x) = -\pi\sin(\pi x)$) | $c = 0$ (on $[-2, 2]$ there are $3$ points) |
| $f_3(x) = \lvert x\rvert$ | $1$ and $1$ | **No** (corner at $x = 0$) | **None** ($f_3' = \pm 1 \ne 0$) |

Answer the following $3$ exploratory questions:
1. Rolle's theorem guarantees *at least one* point $c$, but must $c$ be unique?
2. If we drop the hypothesis *"differentiable on the open interval $(a, b)$"* (as in $f_3(x) = \lvert x\rvert$), does the conclusion still hold?
3. Does the theorem require $f$ to be differentiable at the endpoints $a$ and $b$? (Hint: test $f(x) = \sqrt{1 - x^2}$ on $[-1, 1]$.)

<details markdown="1">
<summary>Experiment analysis</summary>

1. **Not unique:** If a function oscillates up and down repeatedly (like $\cos(\pi x)$ on $[-2, 2]$), it can have many peaks and valleys, and hence multiple points $c$.
2. **No:** $f_3(x) = \lvert x\rvert$ is continuous on $[-1, 1]$ with $f_3(-1) = f_3(1)$, yet lacking differentiability at $0$ leaves no point with a horizontal tangent.
3. **Not needed at $a, b$:** The semicircle $f(x) = \sqrt{1 - x^2}$ has vertical tangents at $\pm 1$ (not differentiable at the endpoints), yet it is continuous on $[-1, 1]$ and differentiable on $(-1, 1)$, so $c = 0$ still satisfies $f'(0) = 0$.

</details>
</div>

## 4. Formal Theorems

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Fermat).** If $f$ attains a local maximum or minimum at an interior point $c$ and $f$ is differentiable at $c$, then $f'(c) = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Rolle).** If $f$ is continuous on $[a, b]$, differentiable on $(a, b)$, and $f(a) = f(b)$, then there exists $c \in (a, b)$ such that $f'(c) = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Lagrange — Mean Value Theorem).** If $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, then there exists $c \in (a, b)$ such that:

$$f'(c) = \frac{f(b) - f(a)}{b - a}, \qquad \text{or equivalently} \qquad f(b) - f(a) = f'(c)(b - a).$$
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 1 (From the derivative to global behavior).** Let $f$ be differentiable on an interval $I$.

1. If $f'(x) = 0$ for all $x \in I$, then $f$ is constant on $I$.
2. If $f'(x) > 0$ for all $x \in I$, then $f$ is strictly increasing on $I$ (similarly, $f' < 0$ implies strictly decreasing).
3. If $\lvert f'(x)\rvert \le K$ on $I$, then $\lvert f(x) - f(y)\rvert \le K\lvert x - y\rvert$ for all $x, y \in I$ (Lipschitz condition).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Cauchy — Extended Mean Value Theorem).** If $f, g$ are continuous on $[a, b]$, differentiable on $(a, b)$, and $g'(x) \ne 0$ on $(a, b)$, then there exists $c \in (a, b)$ such that:

$$\frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)}.$$
</div>

## 5. Proofs and Mathematical Essence

The four theorems form a tight deductive ladder: **Weierstrass (01_06) + Fermat $\implies$ Rolle $\implies$ Lagrange & Cauchy**.

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1 (Fermat).** Suppose $f$ has a local maximum at $c$: $f(c+h) \le f(c)$ for sufficiently small $\lvert h\rvert$. For $h > 0$, $\dfrac{f(c+h) - f(c)}{h} \le 0$, so $f'(c) = f'_+(c) \le 0$. For $h < 0$, the difference quotient is $\ge 0$, so $f'(c) = f'_-(c) \ge 0$. Combining both gives $f'(c) = 0$. The local minimum case is analogous.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2 (Rolle).** By the Weierstrass theorem (lesson 01_06), $f$ attains a maximum $M$ and a minimum $m$ on the closed interval $[a, b]$. If $M = m$, then $f$ is constant and $f' = 0$ everywhere. If $M > m$, at least one of $M$ or $m$ differs from $f(a) = f(b)$, so it is attained at an interior point $c \in (a, b)$. By Fermat's theorem, $f'(c) = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 3 (Lagrange).** Consider the vertical difference between the curve and the chord joining its endpoints:

$$g(x) = f(x) - f(a) - \frac{f(b) - f(a)}{b - a}(x - a).$$

The function $g$ is continuous on $[a, b]$, differentiable on $(a, b)$, and satisfies $g(a) = g(b) = 0$. By Rolle's theorem there exists $c \in (a, b)$ with $g'(c) = 0$, i.e., $f'(c) = \dfrac{f(b) - f(a)}{b - a}$.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Corollary 1.** For any $x < y$ in $I$, Lagrange's theorem gives $f(y) - f(x) = f'(c)(y - x)$ with $c \in (x, y)$. If $f' = 0$, then $f(y) = f(x)$. If $f' > 0$, then $f(y) > f(x)$. If $\lvert f'\rvert \le K$, then $\lvert f(y) - f(x)\rvert \le K(y - x)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 4 (Cauchy).** First, $g(b) \ne g(a)$, because equality would imply $g'(c) = 0$ somewhere by Rolle's theorem, contradicting the hypothesis. Define the auxiliary function:

$$h(x) = \big(f(b) - f(a)\big)g(x) - \big(g(b) - g(a)\big)f(x).$$

Direct evaluation gives $h(a) = f(b)g(a) - g(b)f(a) = h(b)$. By Rolle's theorem there exists $c \in (a, b)$ with $h'(c) = 0$, meaning $\big(f(b) - f(a)\big)g'(c) = \big(g(b) - g(a)\big)f'(c)$. Dividing both sides by $g'(c)\big(g(b) - g(a)\big)$ completes the proof.
</div>

**Subtle points to remember:**
- Corollary 1.1 (*"$f' = 0$ on an interval $\implies f$ is constant"*) is the reason any two antiderivatives of the same function on an interval differ only by a constant (Chapter 4). Note the keyword **"on an interval"**: if the domain is split into two disconnected intervals (such as $f(x) = \operatorname{sgn}(x)$ on $\mathbb{R}\setminus\{0\}$), $f'$ is still $0$ everywhere yet $f$ is not constant on its whole domain!
- Lagrange's theorem is the special case of Cauchy's theorem with $g(x) = x$. And Cauchy's theorem is the key to proving L'Hôpital's rule in the next lesson.

<div class="textbook-example" markdown="1">
**Example 1 (Finding $c$ in Lagrange's theorem).** For $f(x) = x^3$ on $[0, 2]$: the chord slope is $\dfrac{8 - 0}{2 - 0} = 4$. Solving $f'(c) = 3c^2 = 4$ gives $c = \dfrac{2}{\sqrt{3}} \approx 1.1547 \in (0, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Proving inequalities via Lagrange's theorem).**

- **$\lvert\sin a - \sin b\rvert \le \lvert a - b\rvert$:** Since $\lvert(\sin x)'\rvert = \lvert\cos x\rvert \le 1$, this follows immediately from Corollary 1.3.
- **$\dfrac{x}{1+x} < \ln(1+x) < x$ for $x > 0$:** Apply Lagrange's theorem to $\ln t$ on $[1, 1+x]$: $\ln(1+x) - \ln 1 = \dfrac{1}{c}\cdot x$ with $1 < c < 1+x$. Since $\dfrac{1}{1+x} < \dfrac{1}{c} < 1$, multiplying by $x > 0$ yields the inequality. (Test $x = 0.5$: $0.333 < 0.405 < 0.5$.)
- **$e^x \ge 1 + x$ for all $x \in \mathbb{R}$:** For $x > 0$, $e^x - 1 = e^c x > x$ (since $e^c > 1$); for $x < 0$, $e^x - 1 = e^c x$ with $c \in (x, 0)$, where $e^c < 1$ and $x < 0$ again give $e^c x > x$.
</div>

## 6. Applications

### Group A – Traffic: Average-Speed Cameras

Return to the opening problem: the car's position $s(t)$ is differentiable in time, with $s(0.15) - s(0) = 15\text{ km}$. By Lagrange's Mean Value Theorem, there exists at least one instant $c \in (0, 0.15)$ such that:

$$s'(c) = \frac{15}{0.15} = 100\text{ km/h}.$$

Even if the car passed both cameras at $80\text{ km/h}$, it must have reached at least $100\text{ km/h}$ somewhere in between to make up the time.

### Group B – Machine Learning: Lipschitz Constants and Neural Network Stability

Corollary 1.3 gives an explicit formula for the **Lipschitz constant** (introduced in lesson 01_02): $K = \sup\lvert f'\rvert$. For the sigmoid activation $\sigma$, we saw in lesson 02_02 that $0 < \sigma'(x) = \sigma(x)(1-\sigma(x)) \le \dfrac{1}{4}$, so:

$$\lvert\sigma(x) - \sigma(y)\rvert \le \frac{1}{4}\lvert x - y\rvert.$$

A multilayer neural network has a Lipschitz constant bounded above by the product of the Lipschitz constants of its individual layers. If that product grows too large, a tiny perturbation to an input image can be amplified into a completely wrong prediction (adversarial examples). *Spectral normalization* controls the norm of each layer's weight matrix to keep this product small, stabilizing GANs and classifiers.

## 7. Exercises and Extensions

The exercises are organized across **5 tiers of mathematical proficiency**, followed by a Demidovich-style synthesis set.

**Tier 1 – Computational.**

1. Find $c$ in Lagrange's mean value theorem for $f(x) = x^2 - 3x$ on $[1, 4]$.
2. Check the hypotheses of Rolle's theorem for $f(x) = \lvert x\rvert$ on $[-1, 1]$. Does the conclusion hold?

<details markdown="1">
<summary>Answers (Tier 1)</summary>

1. Chord slope: $\dfrac{4 - (-2)}{3} = 2$. Solving $2c - 3 = 2$ gives $c = 2.5$.
2. $f$ is not differentiable at $0$; there is no $c$ with $f'(c) = 0$. The differentiability hypothesis is essential.

</details>

**Tier 2 – Conceptual.**

3. Prove that $\lvert\arctan a - \arctan b\rvert \le \lvert a - b\rvert$ for all $a, b \in \mathbb{R}$.
4. Prove that the equation $x^5 + x - 1 = 0$ has exactly one real root.
{: start="3"}

<details markdown="1">
<summary>Answers (Tier 2)</summary>

3. $\lvert(\arctan x)'\rvert = \dfrac{1}{1+x^2} \le 1$, so the result follows from Corollary 1.3.
4. At least one root exists by the Intermediate Value Theorem ($f(0) = -1 < 0$, $f(1) = 1 > 0$). If there were two roots, Rolle's theorem would give $f'(c) = 5c^4 + 1 = 0$, which is impossible.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Prove that $\sqrt{1 + x} < 1 + \dfrac{x}{2}$ for all $x > 0$.
6. Let $f$ be differentiable on $\mathbb{R}$ with $f'(x) = f(x)$ for all $x$. Prove that $f(x) = Ce^x$ for some constant $C$.
{: start="5"}

<details markdown="1">
<summary>Hints (Tier 3)</summary>

5. Apply Lagrange's theorem to $\sqrt{t}$ on $[1, 1+x]$: $\sqrt{1+x} - 1 = \dfrac{x}{2\sqrt{c}} < \dfrac{x}{2}$ (since $c > 1$).
6. Consider $g(x) = f(x)e^{-x}$: $g'(x) = f'(x)e^{-x} - f(x)e^{-x} = 0$ for all $x \in \mathbb{R}$, so $g$ is a constant $C$ by Corollary 1.1.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Critical thinking)* Consider $f(x) = \dfrac{1}{x}$ on $[-1, 1]$. Since $f(-1) = -1$ and $f(1) = 1$, the chord slope is $\dfrac{1 - (-1)}{1 - (-1)} = 1$. Yet $f'(x) = -\dfrac{1}{x^2} < 0$ for all $x \ne 0$, never equaling $1$! Does this contradict Lagrange's Mean Value Theorem?
8. *(Choosing a method)* In Cauchy's theorem, why can we not obtain $\dfrac{f(b)-f(a)}{g(b)-g(a)} = \dfrac{f'(c)}{g'(c)}$ by applying Lagrange's theorem separately to $f$ (getting $f'(c_1)$) and to $g$ (getting $g'(c_2)$) and dividing the two?
{: start="7"}

<details markdown="1">
<summary>Hints (Tier 4)</summary>

7. **No contradiction:** $f(x) = \dfrac{1}{x}$ is neither continuous nor even defined at $x = 0 \in [-1, 1]$, violating the continuity hypothesis of Lagrange's theorem.
8. Because applying Lagrange's theorem separately to $f$ and $g$ generally produces **two different points** $c_1 \ne c_2$, so $\dfrac{f'(c_1)}{g'(c_2)}$ is not evaluated at *the same point* $c$ as Cauchy's theorem guarantees. (For example, on $[0, 1]$ with $f(x) = x^2$ and $g(x) = x^3$, $c_1 = \tfrac{1}{2}$ while $c_2 = \tfrac{1}{\sqrt{3}}$.)
{: start="7"}

</details>

**Tier 5 – Exploratory & Extensions.**

9. *(Further reading)* Look up the **Mean Value Theorem for Integrals** (Chapter 4) and **Darboux's Theorem**: even though $f'$ need not be continuous (like $f(x) = x^2\sin\tfrac{1}{x}$ in lesson 02_01), if $f$ is differentiable on $[a, b]$, then $f'$ still satisfies the intermediate value property — taking every value between $f'(a)$ and $f'(b)$!
{: start="9"}

**Synthesis (Demidovich style).**

7. Check the hypotheses of Rolle's theorem for $f(x) = \sqrt[3]{x^2} - 1$ on $[-1, 1]$ and explain the outcome.
8. Use Lagrange's mean value theorem to prove $\dfrac{x}{1 + x} < \ln(1 + x) < x$ for all $x > 0$.
9. Prove that $\lvert \sin a - \sin b\rvert \le \lvert a - b\rvert$ for all $a, b \in \mathbb{R}$.
10. Find $c$ in Cauchy's mean value theorem for $f(x) = x^3$, $g(x) = x^2 + 1$ on $[1, 2]$.
11. Prove that $e^x = 1 + 2x$ has exactly two real roots.
12. Let $f$ be differentiable on $\mathbb{R}$ with $\lvert f'(x)\rvert \le M$ for all $x \in \mathbb{R}$. Prove that $f$ satisfies the Lipschitz condition $\lvert f(x) - f(y)\rvert \le M\lvert x - y\rvert$ for all $x, y \in \mathbb{R}$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $f$ is continuous on $[-1, 1]$ and $f(-1) = f(1) = 0$, but $f'(x) = \tfrac{2}{3x^{1/3}}$ does not exist at $x = 0$, so Rolle's theorem does not apply (indeed $f'(x) \ne 0$ for all $x \ne 0$).
8. Apply Lagrange's theorem to $\ln t$ on $[1, 1+x]$: $\ln(1+x) = \tfrac{x}{c}$ with $1 < c < 1+x$, hence $\tfrac{x}{1+x} < \tfrac{x}{c} < x$.
9. Obvious when $a = b$; when $a \ne b$, Lagrange gives $\sin a - \sin b = (\cos c)(a - b)$, and taking absolute values with $\lvert\cos c\rvert \le 1$ finishes the proof.
10. $\dfrac{f(2)-f(1)}{g(2)-g(1)} = \dfrac{7}{3}$ and $\dfrac{f'(c)}{g'(c)} = \dfrac{3c^2}{2c} = \dfrac{3c}{2}$, yielding $c = \dfrac{14}{9} \in (1, 2)$.
11. Set $h(x) = e^x - 1 - 2x$. $h(0) = 0$; $h(1) = e - 3 < 0$ and $h(2) = e^2 - 5 > 0$, giving at least one more root in $(1, 2)$. If there were $3$ or more roots, Rolle's theorem would imply $h'(x) = e^x - 2 = 0$ has at least $2$ roots, which is impossible.
12. For $x \ne y$, Lagrange's theorem gives $c$ between $x$ and $y$ such that $\lvert f(x) - f(y)\rvert = \lvert f'(c)\rvert\,\lvert x - y\rvert \le M\lvert x - y\rvert$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Ladder of theorems:** Fermat (differentiable extremum $\implies f' = 0$) $\to$ Rolle ($f(a) = f(b) \implies f'(c) = 0$) $\to$ Lagrange ($f(b) - f(a) = f'(c)(b - a)$) $\to$ Cauchy ($\tfrac{f(b)-f(a)}{g(b)-g(a)} = \tfrac{f'(c)}{g'(c)}$).
- **From local to global on an interval $I$:** $f' = 0 \implies$ constant; $f' > 0 \implies$ strictly increasing; $\lvert f'\rvert \le K \implies$ Lipschitz with constant $K$.
- **Proof techniques:** Use Rolle's theorem to count roots of equations; use Lagrange's theorem to prove inequalities by bounding $f'(c)$.
</div>
