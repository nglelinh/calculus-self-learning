---
layout: post
title: "Convex and concave functions, inflection points"
chapter: '03'
order: 2
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Convexity via chords, the test f'' ≥ 0, inflection points, Jensen's inequality and AM–GM; convex loss functions and risk aversion."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain the geometric meaning of convex and concave functions via chords and tangent lines;
- prove that $f'' \ge 0$ on an interval implies $f$ is convex, and use the sign of $f''$ to find intervals of convexity, concavity, and inflection points;
- state and prove Jensen's inequality and derive classical inequalities such as AM–GM;
- explain why convex loss functions guarantee finding a global optimum in machine learning and why concave functions model risk aversion in economics.

</div>

## 1. Opening Problem: Why Are People Risk-Averse?

A person who currently has $100$ million VND is offered a fair coin-toss game:
- Tails: their wealth drops to $50$ million VND.
- Heads: their wealth rises to $150$ million VND.

In terms of average monetary payoff, the expected value of the game is $\frac{1}{2}(50) + \frac{1}{2}(150) = 100$ million VND — completely fair. Yet experiments show that most people **refuse** to play.

Economics explains this phenomenon using a **utility function** $u(w) = \ln w$ (where $w$ is wealth in million VND):

| Wealth $w$ (million VND) | $50$ | $100$ | $150$ |
|---|---|---|---|
| Utility $u(w) = \ln w$ | $3.912$ | $4.605$ | $5.011$ |

Look at the table: moving from $100$ million to $150$ million increases utility by only $0.406$; but dropping from $100$ million to $50$ million loses $0.693$ in utility. Losing $50$ million *hurts more* than gaining $50$ million *pleases*!

Both $y = w$ and $u(w) = \ln w$ are increasing functions ($u' > 0$). What makes the difference is the **curvature** of the graph — which is measured by the second derivative $f''$.

## 2. Geometric Intuition: Chords, Tangents, and Curvature

![Convexity, chord, and inflection point]({{ site.baseurl }}/img/chapter03/03_02_convexity_jensen.svg)
*A convex curve ($f'' > 0$) lies below its secant chord and changes concavity at the inflection point ($f'' = 0$).*

Observe the two ways a graph can bend on an interval $I$:

1. **Rate of change of slope:** For $f(x) = x^2$ or $e^x$, as we move to the right, the tangent line gets steeper upward ($f'$ increases, i.e. $f'' \ge 0$) — the graph curves upward like an open bowl. Conversely, for $\ln x$ or $\sqrt{x}$, the slope decreases ($f'$ decreases, i.e. $f'' \le 0$) — the graph curves downward like a dome.
2. **The chord test:** Join any two points $(x, f(x))$ and $(y, f(y))$ on the graph with a straight line segment (a chord). If the chord always lies *above* (or on) the graph, the function is **convex**; if the chord lies *below* the graph, the function is **concave**.
3. **The tangent test:** For a differentiable convex function, the graph always lies *above* every one of its tangent lines; for a concave function, the graph lies *below* every one of its tangent lines.
4. **Transition points (inflection points):** Places where the curve switches from dome-shaped (concave) to bowl-shaped (convex), or vice versa, resembling the S-shape of a growth curve.

## 3. Definitions and Precise Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Convex and concave functions).** A function $f$ is called *convex* on an interval $I$ if for all $x, y \in I$ and all $t \in [0, 1]$:

$$f\big(tx + (1-t)y\big) \le t f(x) + (1-t)f(y).$$

Geometrically, the chord joining any two points on the graph lies above the graph. A function $f$ is called *concave* if $-f$ is convex (i.e. the inequality reverses to $\ge$).
</div>

*Note on terminology:* Some school textbooks use the opposite convention (calling an upward-bending function "concave upward"). In this course, we follow the international standard of optimisation and machine learning: $x^2$ and $e^x$ are **convex**; $\ln x$ and $\sqrt{x}$ are **concave**.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Second derivative test for convexity).** Let $f$ be twice differentiable on an interval $I$. If $f''(x) \ge 0$ for all $x \in I$, then $f$ is convex on $I$; if $f''(x) \le 0$ for all $x \in I$, then $f$ is concave on $I$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Inflection point).** A point $c$ where $f$ is continuous and changes from convex to concave (or from concave to convex) as $x$ passes through $c$ is called an *inflection point*. If $f''(c)$ exists at an inflection point, then necessarily $f''(c) = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Jensen's inequality).** If $f$ is convex on an interval $I$, $x_1, \dots, x_n \in I$, and weights $\lambda_i \ge 0$ satisfy $\lambda_1 + \dots + \lambda_n = 1$, then:

$$f\Big(\sum_{i=1}^n \lambda_i x_i\Big) \le \sum_{i=1}^n \lambda_i f(x_i).$$

If $f$ is concave on $I$, the inequality reverses ($\ge$).
</div>

## 4. Mathematical Essence and Proofs ("Why Does It Work?")

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Take $x < z < y$ in $I$ and write $z = tx + (1-t)y$ with $t \in (0, 1)$. Then $z - x = (1-t)(y-x)$ and $y - z = t(y-x)$.

By the Mean Value Theorem, there exist $\xi_1 \in (x, z)$ and $\xi_2 \in (z, y)$ such that:

$$\frac{f(z) - f(x)}{z - x} = f'(\xi_1), \qquad \frac{f(y) - f(z)}{y - z} = f'(\xi_2).$$

Since $f'' \ge 0$ on $I$, $f'$ is increasing, which implies $f'(\xi_1) \le f'(\xi_2)$. Therefore:

$$\frac{f(z) - f(x)}{(1-t)(y-x)} \le \frac{f(y) - f(z)}{t(y-x)}.$$

Multiplying both sides by $t(1-t)(y-x) > 0$ and simplifying yields $f(z) \le t f(x) + (1-t)f(y)$. Thus $f$ is convex.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2 (Jensen's inequality).** We prove this by induction on $n$. The base case $n = 2$ is Definition 1.

Assume the inequality holds for $n$ points. Consider $n+1$ points with $\lambda_{n+1} < 1$ (if $\lambda_{n+1} = 1$, the inequality is trivial). Set $s = 1 - \lambda_{n+1} = \lambda_1 + \dots + \lambda_n > 0$ and $y = \sum_{i=1}^n \frac{\lambda_i}{s} x_i \in I$ (since this is a convex combination of points in the interval $I$). Then $\sum_{i=1}^{n+1} \lambda_i x_i = sy + \lambda_{n+1} x_{n+1}$. Applying Definition 1 and then the induction hypothesis:

$$f(sy + \lambda_{n+1}x_{n+1}) \le s f(y) + \lambda_{n+1} f(x_{n+1}) \le s \sum_{i=1}^n \frac{\lambda_i}{s} f(x_i) + \lambda_{n+1} f(x_{n+1}) = \sum_{i=1}^{n+1} \lambda_i f(x_i).$$
</div>

**Subtle points to remember:**
- **Why is $f''(c) = 0$ not sufficient for an inflection point?** An inflection point requires $f''$ to **change sign** across $c$ (from convex to concave or vice versa). For instance, $f(x) = x^4$ has $f''(0) = 0$, yet $f''(x) = 12x^2 \ge 0$ on both sides, so $x^4$ is convex on all of $\mathbb{R}$ and *has no inflection point*.
- **Convexity goes beyond differentiability:** The chord definition does not require $f$ to be differentiable! For example, $f(x) = \lvert x\rvert$ is not differentiable at $0$, yet it is a textbook convex function because the chord joining any two points always lies above its V-shaped graph.

## 5. Worked Examples and Exploratory Experiments

<div class="textbook-example" markdown="1">
**Example 1.** Find the intervals of convexity, concavity, and inflection points of $f(x) = x^4 - 4x^3$.

We have $f'(x) = 4x^3 - 12x^2$ and $f''(x) = 12x^2 - 24x = 12x(x - 2)$.

| $x$ | $(-\infty, 0)$ | $(0, 2)$ | $(2, \infty)$ |
|---|---|---|---|
| $f''$ | $+$ | $-$ | $+$ |
| $f$ | convex | concave | convex |

The graph has two inflection points: $(0, 0)$ and $(2, -16)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Proving AM–GM via Jensen).** The function $\ln x$ is concave on $(0, \infty)$ because $(\ln x)'' = -\dfrac{1}{x^2} < 0$. Applying Jensen's inequality with $\lambda_i = \dfrac{1}{n}$ to $x_1, \dots, x_n > 0$:

$$\ln\!\left(\frac{x_1 + \dots + x_n}{n}\right) \ge \frac{\ln x_1 + \dots + \ln x_n}{n} = \ln\sqrt[n]{x_1 \cdots x_n}.$$

Since $\ln$ is strictly increasing, it follows that $\dfrac{x_1 + \dots + x_n}{n} \ge \sqrt[n]{x_1 \cdots x_n}$. For $x_1 = 2, x_2 = 8$: arithmetic mean $5 \ge$ geometric mean $4$.
</div>

<div class="textbook-example" markdown="1">
**Exploratory Experiment.** Compare the midpoint value $f\!\left(\dfrac{a+b}{2}\right)$ against the average of the endpoint values $\dfrac{f(a)+f(b)}{2}$ for several familiar functions:

| Function $f(x)$ | Interval $[a, b]$ | $f\!\left(\dfrac{a+b}{2}\right)$ | $\dfrac{f(a)+f(b)}{2}$ | Comparison & Sign of $f''$ |
|---|---|---|---|---|
| $x^2$ | $[1, 3]$ | $4$ | $5$ | $f\!\left(\frac{a+b}{2}\right) < \frac{f(a)+f(b)}{2}$ ($f'' > 0$) |
| $e^x$ | $[0, 2]$ | $e \approx 2.718$ | $\frac{1+e^2}{2} \approx 4.195$ | $f\!\left(\frac{a+b}{2}\right) < \frac{f(a)+f(b)}{2}$ ($f'' > 0$) |
| $\ln x$ | $[1, 3]$ | $\ln 2 \approx 0.693$ | $\frac{\ln 3}{2} \approx 0.549$ | $f\!\left(\frac{a+b}{2}\right) > \frac{f(a)+f(b)}{2}$ ($f'' < 0$) |
| $\sin x$ | $[0, \pi]$ | $\sin(\frac{\pi}{2}) = 1$ | $\frac{0+0}{2} = 0$ | $f\!\left(\frac{a+b}{2}\right) > \frac{f(a)+f(b)}{2}$ ($f'' \le 0$) |

Answer the following three exploratory questions:
1. When is the difference $\dfrac{f(a)+f(b)}{2} - f\!\left(\dfrac{a+b}{2}\right)$ (known as the *Jensen gap*) positive, and when is it negative?
2. If we consider $\sin x$ on $[0, 2\pi]$ with $a = 0, b = 2\pi$, does Jensen's inequality still hold? Why or why not?
3. For optimising a differentiable function $f(x)$, if $f$ is convex, what is every point satisfying $f'(x^*) = 0$?

<details markdown="1">
<summary>Experiment Analysis Hints</summary>

1. The Jensen gap is always $\ge 0$ for convex functions ($f'' \ge 0$) and $\le 0$ for concave functions ($f'' \le 0$).
2. It no longer holds on $[0, 2\pi]$, because $\sin x$ is concave on $[0, \pi]$ but convex on $[\pi, 2\pi]$ — it is neither purely convex nor purely concave across $[0, 2\pi]$.
3. If $f$ is differentiable and convex, its graph lies entirely above the horizontal tangent at $x^*$, so $f(y) \ge f(x^*)$ for all $y$ — meaning $x^*$ is a **global minimum**!

</details>
</div>

## Short video

{% include reel.html src="convexity-chord-jensen.mp4" caption="A chord above the graph means convex: the sign of f″, the inflection of x³ − 3x² + 2, x⁴ without an inflection, tangents under the graph, Jensen and AM–GM, risk aversion and convex losses (silent video, 3 min 16 s)." %}

## 6. Applications

From the chord definition and Jensen's inequality, convexity and concavity serve as a common language across behavioural economics and modern machine learning.

### Group A – Economics: Risk Aversion

Returning to the opening game with $u(w) = \ln w$, the expected utility of the game is:

$$\frac{1}{2}\ln 50 + \frac{1}{2}\ln 150 = \ln\sqrt{7500} \approx \ln 86.6 < \ln 100.$$

By Jensen's inequality for concave functions, this holds for **every** concave utility function and every risky gamble: the expected utility is always less than the utility of the expected payoff. The player values the $50/150$ gamble the same as a guaranteed $86.6$ million VND, and would therefore pay up to $13.4$ million VND in insurance to avoid the risk.

### Group B – Machine Learning: Convex Loss Functions

In linear regression, the squared loss function $L(w) = \sum_{i=1}^n (y_i - w x_i)^2$ has second derivative $L''(w) = 2\sum_{i=1}^n x_i^2 \ge 0$, so it is **convex**. As proved in Exercises 5–6 below, for a differentiable convex function, every stationary point $L'(w^*) = 0$ is a **global minimum**.

That is why linear regression and logistic regression are always guaranteed to find the best solution via gradient descent, whereas deep neural networks (whose loss functions are non-convex, with many local minima and saddle points) have no such guarantee.

## 7. Exercises and Extensions

The exercises are structured across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory, followed by a Demidovich synthesis set.

**Tier 1 – Computational.**

1. Find the intervals of convexity/concavity and the inflection points of $f(x) = x^3 - 6x^2 + 5$.
2. On which intervals is $f(x) = e^{-x^2}$ convex?

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $f''(x) = 6x - 12$. Concave on $(-\infty, 2)$, convex on $(2, \infty)$, inflection point $(2, -11)$.
2. $f''(x) = (4x^2 - 2)e^{-x^2} \ge 0$ when $\lvert x\rvert \ge \tfrac{1}{\sqrt{2}}$. Convex on $(-\infty, -\tfrac{1}{\sqrt{2}})$ and $(\tfrac{1}{\sqrt{2}}, \infty)$.

</details>

**Tier 2 – Conceptual.**

3. Use Jensen's inequality for $f(x) = x^2$ to prove $\left(\dfrac{a+b+c}{3}\right)^2 \le \dfrac{a^2+b^2+c^2}{3}$.
4. Prove that the sigmoid function $\sigma(x) = \dfrac{1}{1+e^{-x}}$ is convex on $(-\infty, 0)$ and concave on $(0, \infty)$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $x^2$ is convex ($f'' = 2 > 0$); apply Jensen with $\lambda_i = \tfrac{1}{3}$.
4. $\sigma'' = \sigma(1-\sigma)(1-2\sigma)$. The factor $1 - 2\sigma$ is positive when $x < 0$ ($\sigma < \tfrac{1}{2}$) and negative when $x > 0$. Inflection point $(0, \tfrac{1}{2})$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Prove: a differentiable convex function lies above each of its tangent lines, i.e. $f(y) \ge f(x) + f'(x)(y - x)$ for all $x, y$.
6. Deduce from Exercise 5: if $f$ is differentiable and convex and $f'(x^*) = 0$, then $x^*$ is a global minimum.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. From the chord definition: $\dfrac{f(x + t(y-x)) - f(x)}{t} \le f(y) - f(x)$ for $t \in (0, 1]$; let $t \to 0^+$.
6. Substitute $x = x^*$ into the inequality from Exercise 5: $f(y) \ge f(x^*) + 0 = f(x^*)$ for all $y$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Method selection)* When should you use the chord criterion ($f(tx + (1-t)y) \le tf(x) + (1-t)f(y)$) instead of checking $f'' \ge 0$ to prove that a function is convex?
8. *(Critical evaluation)* A student claims: *"The function $f(x) = x^4$ has $f''(0) = 0$, so $(0,0)$ is an inflection point; meanwhile, $g(x) = \lvert x\rvert$ has no second derivative, so it cannot be convex."* Refute both parts of this claim.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. Use the chord criterion when the function is not differentiable (such as $\lvert x\rvert$ or $\max(f_1, f_2)$) or when $f$ is a sum or composition of convex functions where computing $f''$ would be tedious.
8. Both claims are false: (a) $f''(0) = 0$ is only a necessary condition when $f''$ exists; for $x^4$, $f''(x) = 12x^2 \ge 0$ does not change sign across $0$, so $(0,0)$ is not an inflection point. (b) Convexity is defined via chords and does not require differentiability; for $g(x) = \lvert x\rvert$, the triangle inequality gives $\lvert tx + (1-t)y\rvert \le t\lvert x\rvert + (1-t)\lvert y\rvert$, so $g$ is convex on $\mathbb{R}$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Further reading)* A function is called **strictly convex** if $f''(x) > 0$ on an interval $I$ (or strict inequality $<$ in Definition 1 for $x \ne y$, $t \in (0,1)$). Prove that if $f$ is strictly convex, then $f'(x) = 0$ has *at most one* solution, meaning the global minimum (if it exists) is **unique**. Apply this idea to explain the role of the Ridge regularisation term ($\lambda w^2$) in machine learning.
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. If there were two distinct minima $x_1 \ne x_2$ with the same value $m$, then at the midpoint $x_0 = \frac{x_1+x_2}{2}$, strict convexity gives $f(x_0) < \frac{f(x_1)+f(x_2)}{2} = m$, contradicting the fact that $m$ is the minimum value. In Ridge regression, adding $\lambda w^2$ ($\lambda > 0$) increases $L''(w)$ by $2\lambda > 0$, making the loss function strictly convex and guaranteeing a unique optimal solution.
{: start="9"}

</details>

**Synthesis Level (Demidovich style).**

10. Find the intervals of convexity/concavity and inflection points of $f(x) = \ln(x^2 + 1)$.
11. Find the intervals of convexity/concavity and inflection points of $f(x) = x e^{-x}$.
12. Find $a, b$ so that $y = x^3 + ax^2 + bx$ has an inflection point at $(1, -2)$.
13. Use Jensen's inequality to prove $\sqrt{ab} \le \dfrac{a + b}{2}$ for $a, b > 0$.
14. Prove that for all $x, y \in \left(0, \dfrac{\pi}{2}\right)$, $\dfrac{\sin x + \sin y}{2} \le \sin\!\left(\dfrac{x + y}{2}\right)$.
15. Let $f(x) = x^4 - 4x^3 + 6x^2$. Explain why $f''(x) = 0$ has a root yet the graph of $f$ has no inflection point.
{: start="10"}

<details markdown="1">
<summary>Answers & Hints (Demidovich)</summary>

10. $f''(x) = \dfrac{2(1 - x^2)}{(x^2 + 1)^2}$: convex on $(-1, 1)$, concave on $(-\infty, -1)$ and $(1, +\infty)$; inflection points $(-1, \ln 2)$ and $(1, \ln 2)$.
11. $f''(x) = (x - 2)e^{-x}$: concave on $(-\infty, 2)$, convex on $(2, +\infty)$, inflection point $(2, 2e^{-2})$.
12. $y''(1) = 6 + 2a = 0 \implies a = -3$. Since $(1, -2)$ lies on the curve, $1 - 3 + b = -2 \implies b = 0$.
13. $f(x) = -\ln x$ is convex on $(0, +\infty)$ since $f''(x) = \tfrac{1}{x^2} > 0$. Apply Jensen with $\lambda_1 = \lambda_2 = \tfrac{1}{2}$: $-\ln\tfrac{a+b}{2} \le -\tfrac{\ln a + \ln b}{2} = -\ln\sqrt{ab}$.
14. On $(0, \tfrac{\pi}{2})$, $(\sin x)'' = -\sin x < 0$, so $\sin x$ is concave; apply Jensen's inequality for concave functions.
15. $f''(x) = 12(x - 1)^2 \ge 0$ for all $x \in \mathbb{R}$. Although $f''(1) = 0$, $f''$ does not change sign across $x = 1$, so there is no inflection point.
{: start="10"}

</details>

## 8. Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Convex & concave:** Chords lie above the graph (and tangents lie below) for convex functions; when $f$ is twice differentiable, $f'' \ge 0$ means convex and $f'' \le 0$ means concave.
- **Inflection point:** Where the graph switches from convex to concave (or back); $f'' = 0$ there if it exists, but $f'' = 0$ alone is not enough ($f''$ must change sign).
- **Jensen's inequality:** $f\bigl(\sum \lambda_i x_i\bigr) \le \sum \lambda_i f(x_i)$ for convex $f$ (reversed for concave $f$); immediately yields AM–GM from the concavity of $\ln x$ and explains risk aversion.
- **Power in optimisation:** For differentiable convex functions, every stationary point $f'(x^*) = 0$ is a global minimum — the foundation of linear regression and machine learning.
</div>
