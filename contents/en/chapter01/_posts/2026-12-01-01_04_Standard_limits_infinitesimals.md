---
layout: post
title: "Standard limits, infinitesimals and infinitely large quantities"
chapter: '01'
order: 4
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Proof that sin x / x tends to 1, the limit (1 + 1/x)^x = e, equivalent infinitesimals, o and O notation, and replacing equivalents when computing limits."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson, you will be able to:

- explain *why* the algebraic techniques of lesson 01_03 cannot resolve $\frac{\sin x}{x}$ or $1^\infty$ forms;
- prove $\lim_{x\to0}\dfrac{\sin x}{x}=1$ using unit-circle geometry and the squeeze theorem;
- apply $\lim_{x\to\infty}\left(1+\tfrac{1}{x}\right)^x=e$ to $1^\infty$ indeterminate forms;
- compare the convergence rates of two infinitesimals using $\sim$, $o$, and $O$ notation;
- replace equivalent infinitesimals validly in products and quotients, and explain *why* they cannot be replaced arbitrarily in sums or differences.

</div>

## 1. Opening problem: Simple pendulum motion and the small-angle approximation

The equation of motion for a simple pendulum of length $L$ is $\theta''=-\tfrac{g}{L}\sin\theta$. In introductory physics, to solve this equation and obtain the simple harmonic period $T = 2\pi\sqrt{L/g}$, one replaces $\sin\theta$ directly by $\theta$.

How accurate is that replacement? For $\theta=10^\circ\approx0.17453\text{ rad}$, $\sin\theta\approx0.17365$—an error of only about $0.5\%$.

Similarly, in finance, if you deposit $1$ unit at an annual interest rate $r = 10\%$ compounded $n$ times per year, your balance at year's end is $\left(1 + \frac{0.1}{n}\right)^n$. As $n$ grows to millions (continuous compounding), a $1^\infty$ indeterminate form appears: the base $1 + \frac{0.1}{n} \to 1$ while the exponent $n \to \infty$.

**Question:** In lesson 01_03, we resolved $\frac{0}{0}$ forms by factoring or multiplying by a conjugate. Yet $\dfrac{\sin\theta}{\theta}$ is neither a polynomial nor a radical expression, and $\left(1+\frac{r}{n}\right)^n$ has the form $1^\infty$. How do we establish these two foundational limits and turn them into rapid calculation tools for a whole class of transcendental limits?

## 2. Geometric intuition: The unit circle and rates of approach to 0

![Unit circle bounds for sin(x)/x]({{ site.baseurl }}/img/chapter01/01_04_sinx_over_x.svg)
*Geometric inequality $\sin x < x < \tan x$ on the unit circle (left) and $\frac{\sin x}{x} \to 1$ as $x \to 0$ (right).*

1. **Geometry of $\frac{\sin x}{x}$:** Look at the unit circle of radius $1$ centered at $O$. For a very small acute angle $x$, the circular arc $AP$ has length $x$, the vertical segment $PH$ (height) has length $\sin x$, and the tangent segment $AT$ has length $\tan x$. As the angle $x$ closes toward $0$, the arc $x$ becomes nearly vertical and practically coincides with the chord/altitude $\sin x$—which is why $\frac{\sin x}{x}$ approaches $1$. In terms of area, triangle $OAP$ always sits inside sector $OAP$, which in turn sits inside triangle $OAT$.
2. **Intuition of "rate of approach to $0$":** As $x \to 0$, the quantities $x$, $\sin x$, $x^2$, and $1 - \cos x$ all tend to $0$ (we call them **infinitesimals**). Yet they approach $0$ at different speeds: $\sin x$ vanishes *in step* with $x$, whereas $1 - \cos x$ vanishes *much faster* (in step with $\frac{x^2}{2}$).

## 3. Two standard limits: $\dfrac{\sin x}{x}$ and the number $e$

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $\displaystyle\lim_{x\to0}\frac{\sin x}{x}=1$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Consider $0<x<\tfrac{\pi}{2}$ on the unit circle with center $O$, $A=(1,0)$, $P=(\cos x,\sin x)$, and $T=(1,\tan x)$ where ray $OP$ meets the tangent line at $A$. Compare three areas: triangle $OAP$ lies inside sector $OAP$, which lies inside triangle $OAT$. Therefore

$$\frac{\sin x}{2}<\frac{x}{2}<\frac{\tan x}{2} .$$

Dividing by $\tfrac{\sin x}{2}>0$ and taking reciprocals gives $\cos x<\dfrac{\sin x}{x}<1$. As $x\to0^+$, $\cos x\to1$, so by the squeeze theorem $\tfrac{\sin x}{x}\to1$. Because $\tfrac{\sin(-x)}{-x}=\tfrac{\sin x}{x}$ (an even function), the left-hand limit is also $1$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.**

- $\lim_{x\to0}\dfrac{\sin 3x}{x}=\lim_{x\to0}3\cdot\dfrac{\sin 3x}{3x}=3$.
- $\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\lim_{x\to0}\dfrac{2\sin^2(x/2)}{x^2}=\lim_{x\to0}\dfrac{1}{2}\left(\dfrac{\sin(x/2)}{x/2}\right)^2=\dfrac{1}{2}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (The number $e$).** $\displaystyle\lim_{x\to\infty}\left(1+\frac{1}{x}\right)^x=e\approx2.71828$, and equivalently $\displaystyle\lim_{t\to0}(1+t)^{1/t}=e$.
</div>

Chapter 7 proves that the sequence $\left(1+\tfrac{1}{n}\right)^n$ is increasing and bounded above (via Bernoulli's inequality), so it converges; its limit is *defined* to be the constant $e$. Here we use that result.

Important consequences (using the continuity of $\ln$ and $e^x$, lesson 01_05):

$$
\lim_{x\to0}\frac{\ln(1+x)}{x}=\lim_{x\to0}\ln(1+x)^{1/x}=\ln e=1,\qquad \lim_{x\to0}\frac{e^x-1}{x}=1 .
$$

The second limit follows immediately by setting $t=e^x-1$: then $x=\ln(1+t)$ and $\dfrac{e^x-1}{x}=\dfrac{t}{\ln(1+t)}\to1$.

<div class="textbook-example" markdown="1">
**Example 2.** Compute $\lim_{x\to\infty}\left(1+\dfrac{2}{x}\right)^x$.

Set $u=x/2$: $\left(1+\tfrac{2}{x}\right)^x=\left[\left(1+\tfrac{1}{u}\right)^u\right]^2\to e^2\approx7.389$. In general, $\left(1+\tfrac{a}{x}\right)^x\to e^a$.
</div>

## 4. Infinitesimals, $o$ and $O$ notation, and replacing equivalents

<div class="textbook-definition" markdown="1">
**Definition 1.** A function $\alpha(x)$ is an *infinitesimal* as $x\to a$ if $\lim_{x\to a}\alpha(x)=0$, and *infinitely large* if $\lvert\alpha(x)\rvert\to\infty$. For two infinitesimals $\alpha,\beta$ as $x\to a$:

- $\alpha\sim\beta$ (*equivalent*) if $\lim_{x\to a}\dfrac{\alpha}{\beta}=1$;
- $\alpha=o(\beta)$ ($\alpha$ is of *higher order* than $\beta$) if $\lim_{x\to a}\dfrac{\alpha}{\beta}=0$;
- $\alpha=O(\beta)$ if $\left\lvert\dfrac{\alpha}{\beta}\right\rvert$ is bounded near $a$.
</div>

Standard equivalent infinitesimals as $x\to0$ follow directly from Theorem 1 and the corollaries of Theorem 2:

| Infinitesimal as $x \to 0$ | Equivalent infinitesimal |
|---|---|
| $\sin x$, $\tan x$, $\arcsin x$, $\arctan x$ | $x$ |
| $1-\cos x$ | $\tfrac{x^2}{2}$ |
| $\ln(1+x)$, $e^x-1$ | $x$ |
| $(1+x)^\alpha-1$ | $\alpha x$ |

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Replacing equivalents in products and quotients).** If $\alpha\sim\alpha_1$ and $\beta\sim\beta_1$ as $x\to a$, then $\lim\dfrac{\alpha}{\beta}=\lim\dfrac{\alpha_1}{\beta_1}$ (whenever the right-hand limit exists).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write $\dfrac{\alpha}{\beta}=\dfrac{\alpha}{\alpha_1}\cdot\dfrac{\alpha_1}{\beta_1}\cdot\dfrac{\beta_1}{\beta}$. The first and last factors tend to $1$, so by the product rule the limit equals $\lim\dfrac{\alpha_1}{\beta_1}$.
</div>

**Mathematical essence ("Why can we not replace equivalents in a difference?"):**
By definition, $\alpha \sim \beta$ is equivalent to $\dfrac{\alpha - \beta}{\beta} \to 0$, meaning $\alpha = \beta + o(\beta)$—the discrepancy between $\alpha$ and $\beta$ is merely a higher-order remainder.
- In a **product or quotient**, the leading term $\beta$ acts as a factor, so the remainder $o(\beta)$ is completely negligible.
- In a **difference** $\alpha_1 - \alpha_2$ where $\alpha_1 \sim x$ and $\alpha_2 \sim x$, however, the two leading terms $x - x$ cancel to $0$, leaving the entire value of the limit inside the discarded remainder $o(x)$!

<div class="textbook-example" markdown="1">
**Example 3.**

- $\lim_{x\to0}\dfrac{\sin 3x}{\tan 5x}=\lim_{x\to0}\dfrac{3x}{5x}=\dfrac{3}{5}$.
- $\lim_{x\to0}\dfrac{1-\cos 4x}{x\sin x}=\lim_{x\to0}\dfrac{(4x)^2/2}{x\cdot x}=8$.
- $\lim_{x\to0}\dfrac{\ln(1+2x)}{e^{3x}-1}=\lim_{x\to0}\dfrac{2x}{3x}=\dfrac{2}{3}$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Caution: do not replace equivalents inside a difference.** For $\lim_{x\to0}\dfrac{\tan x-\sin x}{x^3}$, replacing $\tan x\sim x$ and $\sin x\sim x$ turns the numerator into $0$ and gives the wrong answer $0$. The right way is to factor first: $\tan x-\sin x=\tan x\,(1-\cos x)\sim x\cdot\dfrac{x^2}{2}$, so the limit is $\dfrac{1}{2}$. A calculator at $x=0.01$ gives $0.500013$.
</div>

## 5. Numerical experiments and exploration

<div class="textbook-example" markdown="1">
**Experiment 1 (Comparing rates of vanishing near $x = 0$).** Observe the table of values for the following infinitesimals as $x$ approaches $0$:

| $x$ | $\sin x$ | $1 - \cos x$ | $\dfrac{x^2}{2}$ | $\tan x - \sin x$ |
|---|---|---|---|---|
| $0.5$ | $0.479426$ | $0.122417$ | $0.125000$ | $0.066877$ |
| $0.1$ | $0.099833$ | $0.004996$ | $0.005000$ | $0.000501$ |
| $0.01$ | $0.0099998$ | $0.000050$ | $0.000050$ | $0.0000005$ |

Answer these $3$ exploration questions for yourself:
1. When $x$ shrinks by a factor of $10$ (from $0.1 \to 0.01$), by roughly what factor does $\sin x$ shrink, and by what factor do $1 - \cos x$ and $\tan x - \sin x$ shrink?
2. Why is $1 - \cos x$ so close to $x^2/2$ that at $x = 0.01$ the two columns match to $6$ decimal places?
3. If a function $f(x)$ satisfies $\lim_{x\to 0} \dfrac{f(x)}{x^3} = \dfrac{1}{2}$, can we conclude that $f(x) \sim \dfrac{x^3}{2}$ and $f(x) = o(x^2)$?

<details markdown="1">
<summary>Analysis of the experiment</summary>

1. When $x$ shrinks by $10$: $\sin x$ shrinks by $10$ (order $1$); $1 - \cos x$ shrinks by $10^2 = 100$ (order $2$); $\tan x - \sin x$ shrinks by $10^3 = 1000$ (order $3$, since $\tan x - \sin x \sim \frac{x^3}{2}$).
2. Because $1 - \cos x - \frac{x^2}{2} = o(x^2)$ (in fact roughly $-\frac{x^4}{24}$): at $x = 0.01$, the error is only about $4\cdot 10^{-10}$, far smaller than $5\cdot 10^{-5}$.
3. **Yes!** $\lim_{x\to 0}\dfrac{f(x)}{x^3/2} = 1 \implies f(x) \sim \dfrac{x^3}{2}$. At the same time, $\lim_{x\to 0}\dfrac{f(x)}{x^2} = \lim_{x\to 0}\dfrac{f(x)}{x^3}\cdot x = \dfrac{1}{2}\cdot 0 = 0 \implies f(x) = o(x^2)$.

</details>
</div>

## 6. Short video

{% include reel.html src="squeeze-sinx-over-x.mp4" caption="Squeezing sin x / x: three nested areas on the unit circle give cos x < sin x / x < 1, and both ends of the squeeze go to 1 as x → 0; squeezing the wild oscillation x · sin(1/x), using the result to get (1 − cos x)/x² → 1/2, squeezing at infinity sin x / x → 0, the error of sin x ≈ x being about x³/6, and the corollary tan x / x → 1 (silent video, about 3 minutes 10 seconds)." %}

## 7. Applications

### Group A – Physics: The small-angle approximation
In the simple pendulum problem from Section 1, $\sin\theta=\theta+o(\theta)$ as $\theta\to0$. For $\theta=0.1\text{ rad}$, $\theta-\sin\theta\approx0.000167$, a relative error of just $0.17\%$. Chapter 8 (Taylor expansions) gives an even sharper estimate: $\theta-\sin\theta\approx\theta^3/6$.

### Group B – Economics & Finance: Continuous compounding
Deposit $1$ unit at annual interest rate $r$, compounded $n$ times per year; after one year the balance is $\left(1+\tfrac{r}{n}\right)^n$. As $n\to\infty$, by Example 2 this tends to $e^r$. With $r=10\%$:

| Compounding | Yearly ($n=1$) | Monthly ($n=12$) | Daily ($n=365$) | Continuous ($n\to\infty$) |
|---|---|---|---|---|
| Amount | $1.1$ | $1.104713$ | $1.105156$ | $e^{0.1}\approx1.105171$ |

More frequent compounding yields more, but the gain is capped above by $e^r$—the foundational formula of continuous-time financial pricing.

## 8. Exercises and extensions

The exercises are organized into **5 levels of mathematical proficiency**: Computational, Conceptual, Analytical, Comparative, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\lim_{x\to0}\dfrac{\tan 2x}{x}$.
2. Compute $\lim_{x\to\infty}\left(1-\dfrac{3}{x}\right)^x$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $2$.
2. $e^{-3}$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\lim_{x\to0}\dfrac{\sqrt{1+x}-1}{\sin x}$.
4. Compute $\lim_{x\to0}(1+\sin x)^{1/x}$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $\sqrt{1+x}-1\sim\tfrac{x}{2}$ and $\sin x\sim x$, so the limit is $\tfrac{1}{2}$.
4. The logarithm of the expression is $\dfrac{\ln(1+\sin x)}{x}\sim\dfrac{\sin x}{x}\to1$, so the limit is $e$.
{: start="3"}

</details>

**Tier 3 – Analytical.**

5. Compute $\lim_{x\to0}\dfrac{x-\sin x}{x^3}$ using $\sin x=3\sin\tfrac{x}{3}-4\sin^3\tfrac{x}{3}$. (The answer is verified again with Taylor series in Chapter 8.)
6. Prove: if $\alpha\sim\beta$ as $x\to a$, then $\alpha-\beta=o(\beta)$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. Assuming the limit $L$ exists, write $x-\sin x=3\left(\tfrac{x}{3}-\sin\tfrac{x}{3}\right)+4\sin^3\tfrac{x}{3}$ and divide by $x^3$: the first term tends to $\tfrac{L}{9}$ and the second to $\tfrac{4}{27}$. Thus $L=\tfrac{L}{9}+\tfrac{4}{27}$, giving $L=\tfrac{1}{6}$.
6. $\dfrac{\alpha-\beta}{\beta}=\dfrac{\alpha}{\beta}-1\to0$.
{: start="5"}

</details>

**Tier 4 – Comparative.**

7. *(Critical thinking)* A student evaluates $\lim_{x\to 0}\dfrac{e^x - 1 - x}{x^2}$ by substituting $e^x - 1 \sim x$, obtaining a numerator of $x - x = 0$, and concludes the limit is $0$. Where is the flaw in this reasoning? (The true limit is $\frac{1}{2}$.)
8. *(Comparing rates)* As $x \to 0^+$, order the following infinitesimals from *slowest to fastest approach to $0$*: $\sqrt{x}$, $\sin x$, $1 - \cos x$, $x\ln(1+x^2)$. Justify using $o(\cdot)$ notation.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. The error is replacing the equivalent infinitesimal $e^x - 1 \sim x$ inside the **difference** $(e^x - 1) - x$: the leading $x$ terms cancel out, erasing the quadratic term $\frac{x^2}{2}$ in $e^x - 1 = x + \frac{x^2}{2} + o(x^2)$.
8. From slowest to fastest: $\sqrt{x}$ (order $1/2$), $\sin x$ (order $1$), $1 - \cos x$ (order $2$), $x\ln(1+x^2)$ (order $3$). We have $x\ln(1+x^2) = o(1-\cos x)$, $1-\cos x = o(\sin x)$, and $\sin x = o(\sqrt{x})$.
{: start="7"}

</details>

**Tier 5 – Exploratory.**

9. *(Exploration)* Without using L'Hôpital's rule or Taylor series, use Exercise 5 ($x - \sin x \sim \frac{x^3}{6}$) to evaluate $\lim_{x\to 0}\dfrac{\sin x - x\cos x}{x^3}$.
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Write $\sin x - x\cos x = (\sin x - x) + x(1 - \cos x)$. Dividing by $x^3$: the first term $\dfrac{\sin x - x}{x^3} \to -\dfrac{1}{6}$, and the second term $\dfrac{1 - \cos x}{x^2} \to \dfrac{1}{2}$. Adding them gives $-\dfrac{1}{6} + \dfrac{1}{2} = \dfrac{1}{3}$. (Splitting a sum is completely valid here because *both* terms have finite limits!)
{: start="9"}

</details>

**Synthesis (Demidovich style).**

7. Evaluate $\lim_{x\to 0}\dfrac{1 - \cos 4x}{x\sin 2x}$.
8. Evaluate $\lim_{x\to 0}\dfrac{\ln(1 + 3x^2)}{e^{2x^2} - 1}$.
9. Evaluate $\lim_{x\to +\infty}\left(\dfrac{x + 2}{x - 1}\right)^{2x + 1}$.
10. Evaluate $\lim_{x\to 0}\dfrac{\sqrt[3]{1 + x} - \sqrt{1 - x}}{x}$.
11. Evaluate $\lim_{x\to 0}\dfrac{\tan x - \sin x}{x^3}$.
12. Compare the infinitesimals $f(x) = \sqrt{1 + x^2} - 1$ and $g(x) = 1 - \cos x$ as $x \to 0$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $1 - \cos 4x \sim \tfrac{(4x)^2}{2} = 8x^2$ and $x\sin 2x \sim 2x^2$, so the limit is $4$.
8. $\ln(1 + 3x^2) \sim 3x^2$ and $e^{2x^2} - 1 \sim 2x^2$, so the limit is $\dfrac{3}{2}$.
9. Write $\dfrac{x+2}{x-1} = 1 + \dfrac{3}{x-1}$. The product of the excess and exponent is $(2x+1)\dfrac{3}{x-1} \to 6$, so the limit is $e^6$.
10. Add and subtract $1$: $\dfrac{\sqrt[3]{1+x} - 1}{x} + \dfrac{1 - \sqrt{1-x}}{x} \to \dfrac{1}{3} + \dfrac{1}{2} = \dfrac{5}{6}$.
11. $\tan x - \sin x = \tan x(1 - \cos x) \sim x \cdot \dfrac{x^2}{2} = \dfrac{x^3}{2}$, so the limit is $\dfrac{1}{2}$.
12. $f(x) = \dfrac{x^2}{\sqrt{1 + x^2} + 1} \sim \dfrac{x^2}{2}$ and $g(x) \sim \dfrac{x^2}{2}$, hence $\lim_{x\to 0}\dfrac{f(x)}{g(x)} = 1$: they are equivalent infinitesimals ($f \sim g$) of order $2$.
{: start="7"}

</details>

## Demidovich Corner: $1^\infty$ Forms & Rationalizing $n$-th Roots

In B. P. Demidovich (*Problems in Mathematical Analysis*, Ch. 1, Sec. 3), two signature limit techniques are the **general $1^\infty$ exponential formula** and **substituting $x = t^k$ to clear mixed roots**.

<div class="textbook-example" markdown="1">
**Demidovich Examples.**
1. Evaluate $L = \lim_{x\to\infty}\left(\dfrac{x+a}{x+b}\right)^x$. Writing $\dfrac{x+a}{x+b} = 1 + \dfrac{a-b}{x+b}$ gives:

   $$L = \exp\left(\lim_{x\to\infty} x \cdot \frac{a-b}{x+b}\right) = e^{a-b}.$$

2. Evaluate $\lim_{x\to 1}\dfrac{\sqrt[3]{x}-1}{\sqrt{x}-1}$. Substitute $x = t^6$ ($t \to 1$):
{: start="2"}

   $$\lim_{t\to 1}\frac{t^2 - 1}{t^3 - 1} = \lim_{t\to 1}\frac{(t-1)(t+1)}{(t-1)(t^2+t+1)} = \frac{2}{3}.$$

</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Standard limits:** $\dfrac{\sin x}{x}\to1$ (proved by area squeezing), $\left(1+\tfrac{1}{x}\right)^x\to e$, $\dfrac{\ln(1+x)}{x}\to1$, $\dfrac{e^x-1}{x}\to1$.
- **Equivalent infinitesimals ($x\to 0$):** $\sin x\sim\tan x\sim\ln(1+x)\sim e^x-1\sim x$, $1-\cos x\sim\tfrac{x^2}{2}$, $(1+x)^\alpha - 1 \sim \alpha x$.
- **Safe replacement rule:** Replace equivalents only in **products and quotients**; never replace them arbitrarily in sums or differences (where leading terms may cancel).
- **$1^\infty$ forms:** Write the base as $1 + \alpha(x)$ ($\alpha \to 0$); the limit is $\exp\big(\lim \alpha(x)\cdot\text{exponent}\big)$.
</div>
