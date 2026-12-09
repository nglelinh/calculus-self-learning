---
layout: post
title: "Curve sketching"
chapter: '03'
order: 3
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "A complete procedure: domain, vertical, horizontal and oblique asymptotes, variation table, convexity and inflection points; applied to the Lennard-Jones potential and the logistic curve."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain *why* analytic curve sketching is needed before plotting with software;
- find vertical, horizontal, and oblique asymptotes $y = ax + b$ using two limits or polynomial division;
- carry out the complete curve-sketching procedure (variation table, convexity, inflection points) and sketch the right shape without a computer;
- read scientific information off a graph: equilibrium position and binding energy (Lennard-Jones potential) and the point of fastest growth (logistic curve).

</div>

## 1. Opening Problem: The Viewing-Window Trap of Plotting Software

Graphing software is powerful, but it draws only the viewing window you specify. Consider the graph of $f(x) = \dfrac{x^2}{x-1}$ in two different windows:

| Viewing window | What appears on screen | What is hidden? |
|---|---|---|
| $[-100, 100] \times [-100, 100]$ | Looks like two straight rays meeting at a line | Completely hides the local max $(0,0)$, local min $(2,4)$, and vertical asymptote gap $x=1$ |
| $[0.9,\ 1.1] \times [-50, 50]$ | Looks like two nearly vertical columns | Hides the oblique asymptote $y = x + 1$ and both extrema |

**Question:** If a computer can be "blind" to the structure of a graph when the scale is poorly chosen, how can we know every key feature (asymptotes, peaks, valleys, inflection points) in advance so we can choose the right window — or sketch the curve accurately by hand?

The answer is **analytic curve sketching**: using limits, $f'$, and $f''$ to build the complete "skeleton" of the graph before putting pen to paper.

## 2. Geometric Intuition: Four Layers of Information in a Graph

![Curve sketching for f(x) = x + 1/x]({{ site.baseurl }}/img/chapter03/03_03_curve_sketching.svg)
*Full sketch of $f(x) = x + \frac{1}{x}$ combining vertical asymptote $x=0$, slant asymptote $y=x$, and extrema.*

To understand the complete shape of $y = f(x)$, we peel back the graph in four layers from coarse to fine:

1. **Boundary walls and behaviour at infinity (Asymptotes):** Lines that act as impassable "walls" (vertical asymptotes) or "guide rails" that the graph approaches as $x \to \pm\infty$ (horizontal and oblique asymptotes).
2. **Rising, falling, peaks, and valleys (Sign of $f'$):** The variation table summarises all intervals of increase and decrease and the locations of extrema.
3. **Curvature and turning direction (Sign of $f''$):** Even while rising, a graph may bend upward like a bowl ($f'' > 0$) or downward like a dome ($f'' < 0$), switching curvature at inflection points.
4. **Symmetry and anchor points (Parity, intercepts):** Even functions are symmetric about the $y$-axis and odd functions about the origin $O$, cutting the work in half.

## 3. Definitions, Theorems, and Procedure

<div class="textbook-definition" markdown="1">
**Definition 1 (Oblique asymptote).** The line $y = ax + b$ is called an *oblique asymptote* (or slant asymptote) of $f$ as $x \to +\infty$ if:

$$\lim_{x \to +\infty} \big(f(x) - ax - b\big) = 0.$$

The definition for $x \to -\infty$ is analogous. (When $a = 0$, this reduces to a horizontal asymptote $y = b$.)
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Formula for oblique asymptotes).** The line $y = ax + b$ is an oblique asymptote of $f$ as $x \to +\infty$ if and only if both of the following limits exist and are finite:

$$a = \lim_{x \to +\infty} \frac{f(x)}{x}, \qquad b = \lim_{x \to +\infty} \big(f(x) - ax\big).$$

The same holds as $x \to -\infty$.
</div>

**The 5-step curve-sketching procedure:**
1. **Domain and general properties:** Find the domain, check for even/odd symmetry or periodicity (if any), and find the axis intercepts.
2. **Asymptotes:** Find vertical asymptotes (at boundary points or infinite discontinuities of the domain) and horizontal or oblique asymptotes as $x \to \pm\infty$.
3. **Monotonicity and extrema ($f'$):** Compute $f'$, find critical points, and build a **variation table** showing the sign of $f'$, directional arrows, extrema, and limits at endpoints/asymptotes.
4. **Convexity and inflection points ($f''$):** Compute $f''$ and examine its sign to determine intervals of convexity ($f'' > 0$), concavity ($f'' < 0$), and inflection points.
5. **Sketch the graph:** Plot key points, draw the asymptotes as dashed lines first, and trace the curve smoothly following the variation table and concavity.

## 4. Mathematical Essence and Proofs ("Why Does It Work?")

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.**
- *(Forward direction)* If $\lim_{x \to +\infty} \big(f(x) - ax - b\big) = 0$, divide the expression inside the limit by $x$ (since $\frac{1}{x} \to 0$):
  $$\lim_{x \to +\infty} \left(\frac{f(x)}{x} - a - \frac{b}{x}\right) = 0 \implies \lim_{x \to +\infty} \frac{f(x)}{x} = a.$$
  And clearly $\lim_{x \to +\infty} \big(f(x) - ax\big) = \lim_{x \to +\infty} \big[(f(x) - ax - b) + b\big] = b$.
- *(Converse)* Conversely, if $a = \lim_{x \to +\infty} \frac{f(x)}{x}$ and $b = \lim_{x \to +\infty} (f(x) - ax)$ are finite, then $\lim_{x \to +\infty} (f(x) - ax - b) = b - b = 0$.
</div>

**Subtle points to remember:**
- **Different asymptotes at $+\infty$ and $-\infty$:** For rational functions, the oblique asymptote at $+\infty$ and $-\infty$ is the same line. However, for radical functions such as $f(x) = \sqrt{x^2 + 2x}$, as $x \to +\infty$ we have $\sqrt{x^2} = x$ giving $y = x + 1$, whereas as $x \to -\infty$ we have $\sqrt{x^2} = -x$ giving $y = -x - 1$!
- **A local maximum can be smaller than a local minimum:** When a vertical asymptote splits the graph into separate branches (like $\frac{x^2}{x-1}$), the peak of the left branch can sit well below the trough of the right branch.
- **A graph *can* cross its horizontal or oblique asymptote:** Asymptotes describe behaviour as $x \to \pm\infty$; they do not forbid the graph from crossing them at finite $x$ (for example, $y = \frac{\sin x}{x}$ crosses its horizontal asymptote $y = 0$ infinitely many times!).

## 5. Worked Examples and Exploratory Experiments

<div class="textbook-example" markdown="1">
**Example 1 (Rational function with an oblique asymptote).** Study $f(x) = \dfrac{x^2}{x-1}$.

- *Domain:* $x \ne 1$. Intercept: $(0, 0)$.
- *Asymptotes:* As $x \to 1^\pm$, $f(x) \to \pm\infty$, so $x = 1$ is a vertical asymptote. Polynomial division gives:
  $$f(x) = x + 1 + \frac{1}{x-1},$$
  so $\lim_{x \to \pm\infty} \big(f(x) - (x+1)\big) = 0$: the line $y = x + 1$ is an oblique asymptote on both sides (Theorem 1 likewise gives $a = 1$, $b = 1$).
- *Derivative & Variation Table:* $f'(x) = 1 - \dfrac{1}{(x-1)^2} = \dfrac{x(x-2)}{(x-1)^2}$.

| $x$ | $(-\infty,0)$ | $0$ | $(0,1)$ | $1$ | $(1,2)$ | $2$ | $(2,\infty)$ |
|---|---|---|---|---|---|---|---|
| $f'$ | $+$ | $0$ | $-$ | undef. | $-$ | $0$ | $+$ |
| $f$ | incr. | local max $0$ | decr. | | decr. | local min $4$ | incr. |

- *Convexity:* $f''(x) = \dfrac{2}{(x-1)^3}$: concave for $x < 1$, convex for $x > 1$. No inflection point because $x = 1$ is not in the domain.

The graph has two branches: the left branch lies below the oblique asymptote with a peak at $(0, 0)$; the right branch lies above it with a trough at $(2, 4)$. Note that the local maximum $0$ is smaller than the local minimum $4$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Skewed bell-shaped exponential).** Study $f(x) = x e^{-x^2/2}$.

- Odd function, defined on $\mathbb{R}$, intercept $(0, 0)$. As $x \to \pm\infty$, $f(x) \to 0$ (horizontal asymptote $y = 0$).
- $f'(x) = (1 - x^2)e^{-x^2/2}$: increasing on $(-1, 1)$, decreasing on $(-\infty, -1)$ and $(1, \infty)$. Local maximum $f(1) = e^{-1/2} \approx 0.607$, local minimum $f(-1) \approx -0.607$.
- $f''(x) = (x^3 - 3x)e^{-x^2/2} = x(x^2 - 3)e^{-x^2/2}$ changes sign at $0, \pm\sqrt{3}$, yielding three inflection points: $(0, 0)$ and $(\pm\sqrt{3},\ \pm\sqrt{3}e^{-3/2}) \approx (\pm 1.732,\ \pm 0.386)$.
</div>

<div class="textbook-example" markdown="1">
**Exploratory Experiment (Parameter-dependent variation).** Consider the family of functions $f_k(x) = x^3 - kx$ for parameter $k \in \mathbb{R}$:

| Parameter $k$ | Roots of $f'_k(x) = 3x^2 - k$ | Number of extrema | Inflection point | Overall shape |
|---|---|---|---|---|
| $k < 0$ | No real roots | $0$ | $(0, 0)$ | Strictly increasing, bends through inflection point |
| $k = 0$ | Double root $x = 0$ | $0$ | $(0, 0)$ | Strictly increasing, horizontal tangent at $0$ |
| $k > 0$ | $x = \pm\sqrt{k/3}$ | $2$ (1 max, 1 min) | $(0, 0)$ | Has peak and trough, symmetric about $(0, 0)$ |

Answer these three exploratory questions (and verify them in the interactive below):
1. As you drag $k$ from negative through $0$ to positive, from which point does the maximum–minimum pair "emerge"?
2. How does the horizontal distance between the local maximum and local minimum change when $k$ is multiplied by $4$?
3. Does the inflection point $(0, 0)$ move as $k$ changes? Why or why not?

<details markdown="1">
<summary>Experiment Analysis Hints</summary>

1. They split apart directly from the inflection point $(0, 0)$ at the threshold $k = 0$ (a *bifurcation*).
2. Their $x$-coordinates are $\pm\sqrt{k/3}$, so when $k$ increases by a factor of $4$, the distance between the two extrema doubles.
3. It does not move: $f''_k(x) = 6x$ is independent of $k$, so the inflection point stays fixed at $(0, 0)$.

</details>
</div>

## Interactive

{% include interactive-frame.html path="interactives/chapter03/curve-sketch-en.html" title="Variation table and graph" description="Drag k to create or remove extrema; the variation table follows." height="760px" %}

## 6. Applications

Curve sketching is not just for drawing neat pictures — in science, each special point on a graph carries a concrete physical or economic meaning.

### Group A – Physics and Chemistry: The Lennard-Jones Potential

The interaction between two noble-gas atoms separated by distance $r > 0$ is modelled by the Lennard-Jones potential:

$$V(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right], \qquad r > 0.$$

Quick curve analysis:
- As $r \to 0^+$: the $r^{-12}$ term dominates, so $V(r) \to +\infty$ (intense repulsion when atoms are pushed too close).
- As $r \to \infty$: $V(r) \to 0^-$ (horizontal asymptote $V = 0$; attraction fades to $0$).
- Derivative: $V'(r) = \dfrac{4\varepsilon}{r}\left[-12\left(\dfrac{\sigma}{r}\right)^{12} + 6\left(\dfrac{\sigma}{r}\right)^6\right] = 0 \iff \left(\dfrac{\sigma}{r}\right)^6 = \dfrac{1}{2}$, i.e. $r^* = 2^{1/6}\sigma \approx 1.122\sigma$.
- Minimum value: $V(r^*) = 4\varepsilon\left(\frac{1}{4} - \frac{1}{2}\right) = -\varepsilon$.

Thus, simply by reading the graph: **the $r$-coordinate of the minimum $r^*$ is the equilibrium separation** between the two atoms, and **the depth of the well $-\varepsilon$ is the binding energy** required to pull them apart!

### Group B – Economics and Biology: The Logistic Growth Curve

The number of users of a new product (or population size in a limited environment) often follows the logistic curve:

$$P(t) = \frac{K}{1 + A e^{-rt}}, \qquad K, A, r > 0.$$

Differentiating with respect to time $t$ gives $P' = rP\left(1 - \dfrac{P}{K}\right) > 0$ (always increasing, with horizontal asymptote $P = K$, the carrying capacity of the market) and:

$$P'' = r P'\left(1 - \frac{2P}{K}\right).$$

The inflection point occurs at $P = \dfrac{K}{2}$: when the product reaches **half of the market**, the growth rate $P'$ attains its maximum, after which growth slows down. In practice, businesses watch for signs of passing the inflection point in early data to forecast the saturation market size $K$.

## 7. Exercises and Extensions

The exercises are structured across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory, followed by a Demidovich synthesis set.

**Tier 1 – Computational.**

1. Find the asymptotes of $f(x) = \dfrac{2x^2 + 3x}{x + 1}$.
2. Construct the variation table of $f(x) = x^3 - 3x + 2$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. Vertical asymptote $x = -1$; polynomial division gives $f(x) = 2x + 1 - \dfrac{1}{x+1}$, oblique asymptote $y = 2x + 1$.
2. $f'(x) = 3(x^2 - 1)$. Increasing on $(-\infty, -1)$, decreasing on $(-1, 1)$, increasing on $(1, \infty)$. Local max $f(-1) = 4$, local min $f(1) = 0$.

</details>

**Tier 2 – Conceptual.**

3. Carry out a complete curve study of $f(x) = \dfrac{\ln x}{x}$.
4. Find the oblique asymptotes of $f(x) = \sqrt{x^2 + 2x}$ as $x \to +\infty$ and as $x \to -\infty$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. Domain $x > 0$. As $x \to 0^+$: $f \to -\infty$ (vertical asymptote $x = 0$). As $x \to \infty$: $f \to 0$ (horizontal asymptote $y = 0$). $f'(x) = \dfrac{1 - \ln x}{x^2}$: local max $\tfrac{1}{e}$ at $x = e$. $f''(x) = \dfrac{2\ln x - 3}{x^3}$: inflection point at $x = e^{3/2}$.
4. As $x \to +\infty$: $y = x + 1$. As $x \to -\infty$: $a = \lim\tfrac{f(x)}{x} = -1$, $b = \lim(f(x) + x) = -1$, so $y = -x - 1$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Study $f(x) = x^x$ on $(0, \infty)$, including the limit as $x \to 0^+$.
6. Prove that the graph of any cubic polynomial $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$) has exactly one inflection point and is symmetric about that point.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $x^x \to 1$ as $x \to 0^+$ (lesson 02_06). Minimum at $x = \tfrac{1}{e}$, value $e^{-1/e} \approx 0.692$. $f''(x) = x^x\left[(\ln x + 1)^2 + \tfrac{1}{x}\right] > 0$: convex everywhere on $(0, \infty)$.
6. $f''(x) = 6ax + 2b$ has a unique root $x_0 = -\tfrac{b}{3a}$ and changes sign across it. Shifting the origin to $(x_0, f(x_0))$ via $X = x - x_0$ eliminates the quadratic term, leaving $aX^3 + pX$, an odd function $\implies$ symmetric about $(x_0, f(x_0))$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Method selection)* When finding the oblique asymptote of a rational function whose numerator degree exceeds the denominator degree by $1$ (such as $\frac{x^3}{x^2-1}$), which is faster: using the limit formulas $a, b$ from Theorem 1, or polynomial long division? When are you *forced* to use the limit formulas?
8. *(Critical evaluation)* Someone claims: *"A function's graph approaches its asymptote at infinity, so it is never allowed to cross an asymptote."* For which type of asymptote is this true, and for which types is it false? Give concrete examples.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. For rational functions, **polynomial division** is much faster because it immediately reveals $ax + b$ as well as the remainder (which tells you whether the curve lies above or below the asymptote). For radical or transcendental functions (such as $\sqrt{x^2+2x}$, $x + e^{-x}$, or $x\arctan x$), polynomial division is impossible, so you **must** use the two limits of Theorem 1.
8. For a **vertical asymptote** $x = x_0$, if $x_0$ is outside the domain (e.g., rational or logarithmic functions), the graph cannot cross it. However, for **horizontal or oblique asymptotes**, the graph can certainly cross them finitely or even infinitely many times — for instance, $y = \dfrac{\sin x}{x}$ crosses its horizontal asymptote $y = 0$ at $x = k\pi$ ($k \in \mathbb{Z}\setminus\{0\}$), and $y = x + \dfrac{x}{x^2+1}$ crosses its oblique asymptote $y = x$ at $(0, 0)$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* Traditional variation tables handle only explicit functions $y = f(x)$. Investigate how to analyse **parametric curves** $(x(t), y(t))$ (such as the cycloid $x(t) = t - \sin t,\ y(t) = 1 - \cos t$): how do the signs of $x'(t)$ and $y'(t)$ indicate left/right and up/down motion, and how can a cusp form at a stationary point where $x'(t) = y'(t) = 0$?
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. The tangent slope is $\dfrac{dy}{dx} = \dfrac{y'(t)}{x'(t)}$. When $x'(t) > 0$, the point moves right; when $y'(t) > 0$, it moves upward. At $t = 2k\pi$ on the cycloid, both $x'(t) = 1 - \cos t = 0$ and $y'(t) = \sin t = 0$, creating downward-pointing **cusps** touching the $x$-axis.
{: start="9"}

</details>

**Synthesis Level (Demidovich style).**

10. Find all asymptotes of $f(x) = \dfrac{x^3}{x^2 - 1}$.
11. Find all asymptotes of $f(x) = \sqrt{x^2 - 2x + 5}$.
12. Determine monotonicity, extrema, asymptotes, and convexity of $f(x) = x + \dfrac{4}{x}$.
13. Find the extrema, asymptotes, and inflection points of $f(x) = x^2 e^{-x^2}$.
14. Find $m$ so that the oblique asymptote of $y = \dfrac{x^2 + mx + 1}{x - 1}$ passes through $(2, 5)$.
15. Using the curve analysis of $f(x) = x^3 - 3x$, determine the number of real roots of $x^3 - 3x = m$ in terms of the parameter $m$.
{: start="10"}

<details markdown="1">
<summary>Answers & Hints (Demidovich)</summary>

10. Vertical asymptotes $x = 1$ and $x = -1$. Writing $f(x) = x + \dfrac{x}{x^2 - 1}$ gives the oblique asymptote $y = x$ as $x \to \pm\infty$.
11. No vertical asymptotes. $f(x) = \sqrt{(x - 1)^2 + 4}$: oblique asymptotes $y = x - 1$ as $x \to +\infty$ and $y = -x + 1$ as $x \to -\infty$.
12. Vertical asymptote $x = 0$, oblique asymptote $y = x$. $f'(x) = 1 - \tfrac{4}{x^2}$: local max $-4$ at $x = -2$, local min $4$ at $x = 2$. $f''(x) = \tfrac{8}{x^3}$: concave on $(-\infty, 0)$, convex on $(0, +\infty)$.
13. Even function, horizontal asymptote $y = 0$. $f'(x) = 2x(1 - x^2)e^{-x^2}$: local min $0$ at $0$, local max $e^{-1}$ at $\pm 1$. $f''(x) = 2(2x^4 - 5x^2 + 1)e^{-x^2}$ gives $4$ inflection points at $x = \pm\sqrt{\tfrac{5 \pm \sqrt{17}}{4}}$.
14. Polynomial division gives $y = x + (m + 1) + \dfrac{m + 2}{x - 1}$, so the oblique asymptote is $y = x + m + 1$. Passing through $(2, 5)$ yields $5 = 2 + m + 1 \implies m = 2$.
15. Local max $f(-1) = 2$, local min $f(1) = -2$. If $\lvert m\rvert > 2$: $1$ root; $\lvert m\rvert = 2$: $2$ roots; $\lvert m\rvert < 2$: $3$ roots.
{: start="10"}

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Oblique asymptotes:** $a = \lim_{x\to\pm\infty}\tfrac{f(x)}{x}$, $b = \lim_{x\to\pm\infty}(f(x) - ax)$; watch out for $+\infty$ and $-\infty$ giving different lines (especially with radicals).
- **5-step procedure:** Domain & symmetry $\to$ Asymptotes $\to$ $f'$ & variation table $\to$ $f''$ (convexity, inflection points) $\to$ Sketch graph.
- **Reading meaning from a graph:** Equilibrium is a potential energy minimum ($V' = 0$); the point of fastest logistic growth is the inflection point ($P = K/2$).
</div>
