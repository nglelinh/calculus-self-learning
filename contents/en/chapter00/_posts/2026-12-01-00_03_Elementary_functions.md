---
layout: post
title: "Elementary functions"
chapter: '00'
order: 3
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Polynomials, exponentials, logarithms, trigonometric, inverse trigonometric and hyperbolic functions: domains, graphs and the formulas used throughout the course."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- identify and state the domain, range, and graph shape of the basic elementary function families;
- apply the rules of exponentials and logarithms to solve equations and simplify expressions;
- explain why the domains of inverse trigonometric functions must be restricted and simplify expressions such as $\cos(\arcsin x)$;
- connect hyperbolic functions, sigmoid, tanh, and ReLU in machine learning to the same elementary exponential foundation.

</div>

## 1. Opening problem: Drug decay table and the vocabulary of Calculus

A drug injected into the bloodstream has its concentration halved every $6$ hours (a half-life of $6\text{ h}$). If the initial concentration is $C_0$, the table below records the percentage of drug remaining in the blood over time $t$:

| Time $t$ (hours) | $0$ | $6$ | $12$ | $18$ | $24$ |
|---|---|---|---|---|---|
| Remaining fraction $C(t)/C_0$ | $100\%$ | $50\%$ | $25\%$ | $12.5\%$ | $6.25\%$ |

This decay law is described by the exponential function $C(t) = C_0 \cdot 2^{-t/6}$.

**Questions:**
1. A physician needs to know how long it takes for the drug concentration to drop to exactly $10\%$ of the initial dose (i.e., $2^{-t/6} = 0.1$). From the table, we only know the answer lies between $18$ and $24$ hours—how do we find the exact number?
2. Almost every function encountered in Calculus—from projectile trajectories and harmonic oscillations to neural-network activation functions—is assembled from a very short list of "building blocks." What are these families of functions, and how are they symmetrically related to one another?

To answer these questions, we need to master the system of **elementary functions**—the core vocabulary of the entire course.

## 2. Geometric intuition: The unit circle, exponential growth, and the hyperbola

![Exponential, logarithm, and inverse sine]({{ site.baseurl }}/img/chapter00/00_03_elementary_functions.svg)
*Reflection across $y = x$ for $e^x$ and $\ln x$ (left), and restricted $\sin x$ on $[-\pi/2, \pi/2]$ with $\arcsin x$ (right).*

Before diving into individual formulas, picture the four characteristic "shapes" of the basic function families:
- **Polynomials and rational functions:** When $\lvert x\rvert$ is very large, a polynomial $p(x)=a_nx^n+\dots+a_0$ is completely dominated by its leading term $a_nx^n$. Meanwhile, a rational function $\tfrac{p(x)}{q(x)}$ can have "holes" or vertical asymptotes wherever the denominator $q(x)=0$.
- **Exponentials $a^x$ and logarithms $\log_a x$:** An exponential $a^x$ ($a>1$) grows explosively to the right and hugs the $x$-axis to the left (always positive). Reflecting the graph of $a^x$ across the diagonal $y=x$ immediately produces the graph of $\log_a x$, which grows ever more slowly and is defined only for $x>0$.
- **The unit circle and trigonometry:** A point moving at steady speed around the circle $x^2+y^2=1$ at angle $t$ (measured in **radians**) has coordinates $(\cos t, \sin t)$, generating eternal periodic waves. In calculus, angles are *always* measured in radians because only then does the arc length on the unit circle equal the angle $t$, giving the clean derivative $(\sin x)' = \cos x$ (Chapter 2).
- **The hyperbola branch and hyperbolic functions:** Just as $(\cos t, \sin t)$ traces the circle $x^2+y^2=1$, the pair $(\cosh t, \sinh t)$ traces the right branch of the hyperbola $x^2-y^2=1$—the natural shape of a heavy cable hanging between two poles.

## 3. Precise definitions and theorems: Families of elementary functions

<div class="textbook-definition" markdown="1">
**Definition 1 (Elementary function).** The *basic elementary functions* are: constants, $x^\alpha$, $a^x$, $\log_a x$, $\sin x$, $\cos x$, $\tan x$, $\cot x$, and the inverses $\arcsin x$, $\arccos x$, $\arctan x$. An *elementary function* is any function obtained from the basic elementary functions by finitely many additions, subtractions, multiplications, divisions, and compositions.
</div>

For example, $f(x)=\dfrac{e^{-x^2}\sin 3x}{1+\ln(1+x^2)}$ is elementary. So is $\lvert x\rvert=\sqrt{x^2}$.

### Polynomials and rational functions

A polynomial of degree $n$, $p(x)=a_nx^n+\dots+a_1x+a_0$ with $a_n\ne0$, is defined on $\mathbb{R}$ and has at most $n$ real roots. A rational function $\dfrac{p(x)}{q(x)}$ is defined wherever $q(x)\ne0$. For example, $\dfrac{x^2-1}{x-1}$ equals $x+1$ for $x\ne1$ but is undefined at $x=1$ (Chapter 1 will show that its limit as $x\to 1$ is $2$).

### Exponentials and logarithms

For $a>0$, $a\ne1$: $a^x$ is defined on $\mathbb{R}$, always positive, increasing if $a>1$ and decreasing if $0<a<1$. The most important base in calculus is $e\approx2.71828$ (Chapter 1 defines $e$ as the limit of $(1+1/n)^n$).

<div class="textbook-definition" markdown="1">
**Definition 2 (Logarithm).** For $a>0$, $a\ne1$, the function $\log_a:(0,\infty)\to\mathbb{R}$ is the inverse of $x\mapsto a^x$:

$$\log_a y=x\iff a^x=y .$$

We write $\ln x=\log_e x$ (the natural logarithm).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Logarithm rules).** For $u,v>0$ and $r\in\mathbb{R}$:

$$\ln(uv)=\ln u+\ln v,\qquad \ln\frac uv=\ln u-\ln v,\qquad \ln u^r=r\ln u,\qquad \log_a u=\frac{\ln u}{\ln a}.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** Set $p=\ln u$ and $q=\ln v$, so $u=e^p$ and $v=e^q$. Then $uv=e^pe^q=e^{p+q}$, hence $\ln(uv)=p+q$. The quotient rule follows similarly from $e^p/e^q=e^{p-q}$. For powers: $u^r=(e^p)^r=e^{rp}$, so $\ln u^r=rp$. Finally, if $\log_a u=x$ then $a^x=u$; taking $\ln$ of both sides gives $x\ln a=\ln u$, so $x=\ln u/\ln a$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Solve $2^{x+1}=5\cdot3^x$.

Take $\ln$ of both sides: $(x+1)\ln2=\ln5+x\ln3$. Rearrange: $x(\ln2-\ln3)=\ln5-\ln2$. Thus

$$x=\frac{\ln(5/2)}{\ln(2/3)}\approx\frac{0.9163}{-0.4055}\approx-2.260 .$$

Check: $2^{-1.260}\approx0.418$ and $5\cdot3^{-2.260}\approx5\cdot0.0835\approx0.418$.
</div>

### Trigonometric and inverse trigonometric functions

On the unit circle, the point at angle $t$ (in radians) is $(\cos t,\sin t)$. Hence $\sin^2t+\cos^2t=1$, both functions have period $2\pi$, and $\tan t=\sin t/\cos t$ has period $\pi$ and is undefined at $t=\tfrac\pi2+k\pi$.

<div class="textbook-definition" markdown="1">
**Definition 3 (Inverse trigonometric functions).**

- $\arcsin:[-1,1]\to[-\tfrac\pi2,\tfrac\pi2]$ is the inverse of $\sin$ on $[-\tfrac\pi2,\tfrac\pi2]$.
- $\arccos:[-1,1]\to[0,\pi]$ is the inverse of $\cos$ on $[0,\pi]$.
- $\arctan:\mathbb{R}\to(-\tfrac\pi2,\tfrac\pi2)$ is the inverse of $\tan$ on $(-\tfrac\pi2,\tfrac\pi2)$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.**

- $\arcsin\left(\sin\tfrac{5\pi}6\right)=\arcsin\tfrac12=\tfrac\pi6$, not $\tfrac{5\pi}6$, because $\tfrac{5\pi}6$ lies outside $[-\tfrac\pi2,\tfrac\pi2]$.
- Simplify $\cos(\arcsin x)$ for $x\in[-1,1]$. Let $\theta=\arcsin x\in[-\tfrac\pi2,\tfrac\pi2]$, so $\cos\theta\ge0$ and $\cos\theta=\sqrt{1-\sin^2\theta}=\sqrt{1-x^2}$.
- $\arctan1=\tfrac\pi4$, $\arctan(-\sqrt3)=-\tfrac\pi3$.
</div>

### Hyperbolic functions

<div class="textbook-definition" markdown="1">
**Definition 4 (Hyperbolic functions).**

$$\sinh x=\frac{e^x-e^{-x}}2,\qquad \cosh x=\frac{e^x+e^{-x}}2,\qquad \tanh x=\frac{\sinh x}{\cosh x}.$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $\cosh^2x-\sinh^2x=1$ for all $x$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\cosh^2x-\sinh^2x=(\cosh x-\sinh x)(\cosh x+\sinh x)=e^{-x}\cdot e^{x}=1$.
</div>

## 4. Mathematical essence: Why must we restrict the domain of inverse trigonometric functions?

Because trigonometric functions are periodic, a horizontal line $y = \tfrac{1}{2}$ cuts the graph of $\sin x$ infinitely many times (at $\tfrac{\pi}{6}, \tfrac{5\pi}{6}, \tfrac{13\pi}{6}, \dots$), so $\sin x$ is **not injective** on $\mathbb{R}$ and cannot have a global inverse.

To invert it, we must cut out a strictly monotone "piece" of the graph that covers the entire range $[-1, 1]$ (for $\sin, \cos$) or $(-\infty, +\infty)$ (for $\tan$):
- For $\sin x$, $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$ is the interval centered at $0$ on which $\sin x$ increases strictly from $-1$ to $1$. That is why $\arcsin x$ always returns an angle in $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$, and $\cos(\arcsin x) \ge 0$ always takes the plus sign: $\sqrt{1-x^2}$.
- For $\cos x$, on $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$ the function is even (not injective), so we choose $[0, \pi]$—where $\cos x$ decreases strictly from $1$ down to $-1$.

Similarly, the identity $\cosh^2 x - \sinh^2 x = 1$ is simply an algebraic consequence of $e^x \cdot e^{-x} = 1$, allowing $\cosh x$ and $\sinh x$ to play the role of "cosine and sine on the hyperbola."

## 5. Numerical experiment and discovery

<div class="textbook-example" markdown="1">
**Experiment 1.** The table below compares the growth rates of five representative elementary functions: the polynomial $x^2$, exponential $2^x$, natural logarithm $\ln x$, hyperbolic $\sinh x$, and sigmoid $\sigma(x) = \tfrac{1}{1+e^{-x}}$:

| $x$ | $x^2$ | $2^x$ | $\ln x$ | $\sinh x$ | $\sigma(x) = \tfrac{1}{1+e^{-x}}$ |
|---|---|---|---|---|---|
| $0$ | $0$ | $1$ | undefined | $0$ | $0.5000$ |
| $1$ | $1$ | $2$ | $0$ | $1.1752$ | $0.7311$ |
| $2$ | $4$ | $4$ | $0.6931$ | $3.6269$ | $0.8808$ |
| $5$ | $25$ | $32$ | $1.6094$ | $74.2032$ | $0.9933$ |
| $10$ | $100$ | $1024$ | $2.3026$ | $11013.23$ | $0.99995$ |

Answer the following $4$ discovery questions from the table above:
1. At $x=2$, $2^x$ and $x^2$ are both $4$, but when $x$ increases to $10$, how does the gap between $2^x$ and $x^2$ change?
2. Why is $\sinh(10)$ more than $10$ times larger than $2^{10}$, even though both grow exponentially?
3. Compare the $\ln x$ and $\sigma(x)$ columns as $x$ goes from $5$ to $10$: both grow very slowly, yet how do they differ fundamentally?
4. At $x = 0$, why is $\sigma(0) = 0.5$, and does $\sigma(x)$ ever reach $1$?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. At $x = 10$, $2^{10} = 1024$ outpaces $10^2 = 100$ by more than a factor of $10$. Exponentials outgrow every polynomial for sufficiently large $x$.
2. Because $\sinh x = \tfrac{e^x - e^{-x}}{2} \approx \tfrac{1}{2}e^x$, and the base $e \approx 2.718 > 2$, so $e^{10}$ is far larger than $2^{10}$.
3. $\ln x$ grows slowly but is **unbounded above** (tends to $+\infty$); $\sigma(x)$ is **bounded in $(0, 1)$** and approaches the horizontal asymptote $y = 1$.
4. $\sigma(0) = \tfrac{1}{1+e^0} = \tfrac{1}{2} = 0.5$. Since $e^{-x} > 0$ for all $x$, the denominator $1 + e^{-x} > 1$, so $\sigma(x) < 1$ always holds (it approaches $1$ without ever reaching it).

</details>
</div>

## Short video

{% include reel.html src="unit-circle-trig.mp4" caption="A point moving on the unit circle traces the sine and cosine graphs; tan θ as the height on the tangent line x = 1, the special angles 30°, 45°, 60°, amplitude A sin θ and the phase shift sin(θ − π/4), and negative angles: sin(−θ) = −sin θ, cos(−θ) = cos θ (silent video, about 3 minutes 1 second)." %}

## 6. Applications

The elementary function families connect theoretical mathematics directly to biomedicine, structural engineering, and artificial intelligence.

### Group A – Life sciences and engineering

- **Pharmacology: half-life (opening problem):** With $C(t)=C_0\,2^{-t/6}$, the condition $C(t)=0.1\,C_0$ gives $2^{-t/6} = 0.1$. Taking $\ln$ of both sides yields $-\tfrac{t}{6}\ln2=\ln0.1$, so

$$t=\dfrac{6\ln10}{\ln2}\approx\dfrac{6\cdot2.3026}{0.6931}\approx19.9\text{ hours}.$$

- **Structural engineering (Catenary):** A power cable or chain hanging freely under gravity between two poles takes the shape $y=a\cosh(x/a)$ (a *catenary*), rather than a parabola as is often mistakenly assumed.

### Group B – Machine learning and statistics

Three common activation functions in neural networks are elementary functions built from exponentials and absolute values:
- **Sigmoid:** $\sigma(x)=\dfrac1{1+e^{-x}}$, taking values in $(0,1)$, used to turn raw outputs into probabilities;
- **Hyperbolic tangent:** $\tanh x$, taking values in $(-1,1)$, symmetric around $0$. The two are directly related by $\sigma(x)=\tfrac12\left(1+\tanh\tfrac x2\right)$;
- **ReLU:** $\operatorname{ReLU}(x)=\max(0,x)=\tfrac12(x+\lvert x\rvert)$, enabling fast gradient computation and reducing saturation.

Verify the relation between $\sigma$ and $\tanh$:

$$\tanh\frac{x}{2}=\frac{e^{x/2}-e^{-x/2}}{e^{x/2}+e^{-x/2}}=\frac{1-e^{-x}}{1+e^{-x}} \implies \frac{1}{2}\left(1+\tanh\frac{x}{2}\right)=\frac{1}{2}\cdot\frac{2}{1+e^{-x}}=\sigma(x).$$

The inverse of the sigmoid is the **logit** function in logistic regression: $\sigma^{-1}(p)=\ln\dfrac{p}{1-p}$ ($0<p<1$). For example, at probability $p=0.9$: $\sigma^{-1}(0.9) = \ln 9\approx2.197$.

## 7. Exercises and extensions

The exercises are organized across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory & Extension, followed by Demidovich-style synthesis problems.

**Tier 1 – Computational.**

1. Compute $\log_2 48-\log_2 3$ and $e^{2\ln3}$.
2. Compute $\arccos(-\tfrac12)$ and $\arctan\tfrac1{\sqrt3}$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $\log_2 16=4$; $e^{\ln 9}=9$.
2. $\tfrac{2\pi}3$; $\tfrac\pi6$.

</details>

**Tier 2 – Conceptual.**

3. Solve $e^{2x}-3e^x+2=0$.
4. Simplify $\tan(\arccos x)$ for $0<x\le1$.
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. Set $u=e^x>0$: $u^2-3u+2=0$, so $u=1$ or $u=2$. Hence $x=0$ or $x=\ln2$.
4. With $\theta=\arccos x\in[0,\tfrac\pi2)$: $\sin\theta=\sqrt{1-x^2}$, so $\tan\theta=\dfrac{\sqrt{1-x^2}}{x}$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Prove that $\sinh$ is injective and find its inverse: $\operatorname{arsinh}x=\ln\left(x+\sqrt{x^2+1}\right)$.
6. Prove $\arctan x+\arctan\tfrac1x=\tfrac\pi2$ for $x>0$.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $\sinh$ is the sum of two strictly increasing functions, $\tfrac12e^x$ and $-\tfrac12e^{-x}$. Solve $y=\tfrac{e^x-e^{-x}}2$: set $u=e^x$ to get $u^2-2yu-1=0$, and take the positive root $u=y+\sqrt{y^2+1}$.
6. Set $\theta=\arctan x\in(0,\tfrac\pi2)$. Then $\tan(\tfrac\pi2-\theta)=\cot\theta=\tfrac1x$, and $\tfrac\pi2-\theta\in(0,\tfrac\pi2)$, so $\arctan\tfrac1x=\tfrac\pi2-\theta$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Strategic choice)* In a neural network, when should you use $\sigma(x)$ at the output layer, and when should you use $\tanh x$ or $\operatorname{ReLU}(x)$ in hidden layers? Explain based on the range of each function.
8. *(Critical thinking)* A student writes: "Since $\arccos$ is the inverse of $\cos$, $\arccos(\cos x) = x$ for all $x \in \mathbb{R}$." Is this statement true or false? Check its values at $x = -\tfrac{\pi}{3}$ and $x = \tfrac{4\pi}{3}$.
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. Use $\sigma(x) \in (0, 1)$ at the output layer when representing binary classification probabilities. In hidden layers, $\tanh x \in (-1, 1)$ is zero-centered and helps keep activations balanced between negative and positive values, while $\operatorname{ReLU}(x) \in [0, +\infty)$ avoids signal saturation for large positive inputs and is very fast to compute.
8. False: $\arccos(\cos x) = x$ holds only when $x \in [0, \pi]$. At $x = -\tfrac{\pi}{3}$, $\arccos(\cos(-\tfrac{\pi}{3})) = \arccos(\tfrac{1}{2}) = \tfrac{\pi}{3} \ne -\tfrac{\pi}{3}$. At $x = \tfrac{4\pi}{3}$, $\arccos(\cos\tfrac{4\pi}{3}) = \arccos(-\tfrac{1}{2}) = \tfrac{2\pi}{3} \ne \tfrac{4\pi}{3}$.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading — Euler's formula and the trig–hyperbolic bridge)* In complex analysis, Euler's formula $e^{i\theta} = \cos\theta + i\sin\theta$ lets us write $\cos\theta = \dfrac{e^{i\theta} + e^{-i\theta}}{2}$ and $\sin\theta = \dfrac{e^{i\theta} - e^{-i\theta}}{2i}$. Compare these two formulas with the definitions of $\cosh x$ and $\sinh x$, and explain why substituting $\theta = ix$ turns the trigonometric identity $\cos^2\theta + \sin^2\theta = 1$ directly into the hyperbolic identity $\cosh^2 x - \sinh^2 x = 1$.
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Substituting $\theta = ix$ into $\cos\theta = \tfrac{e^{i\theta}+e^{-i\theta}}{2}$ gives $\cos(ix) = \tfrac{e^{-x}+e^x}{2} = \cosh x$. Similarly, $\sin(ix) = \tfrac{e^{-x}-e^x}{2i} = i\sinh x$. Hence $\cos^2(ix) + \sin^2(ix) = 1$ becomes $\cosh^2 x + i^2\sinh^2 x = \cosh^2 x - \sinh^2 x = 1$!
{: start="9"}

</details>

**Synthesis level (Demidovich style).**

10. Find the fundamental (smallest positive) period of $f(x) = \cos\dfrac{x}{2} - \sin\dfrac{x}{3}$.
11. Solve the equation $\sinh x = 2\cosh x - 2$.
12. Simplify $\sin(2\arctan x)$ ($x \in \mathbb{R}$) and $\cos(2\arccos x)$ ($\lvert x\rvert \le 1$) in terms of $x$.
13. Find the domain and range of $f(x) = \arcsin\left(\dfrac{2x}{1 + x^2}\right)$.
14. Solve the equation $\log_2(x - 1) + \log_4(x + 1)^2 = 2$.
15. Prove $\cosh(x + y) = \cosh x\cosh y + \sinh x\sinh y$ and find the logarithmic formula for $\operatorname{artanh} x$ on $(-1, 1)$.
{: start="10"}

<details markdown="1">
<summary>Answers & Hints</summary>

10. The period of $\cos\tfrac{x}{2}$ is $4\pi$, and that of $\sin\tfrac{x}{3}$ is $6\pi$. Their least common multiple is $T = 12\pi$.
11. Using the definitions: $\tfrac{e^x - e^{-x}}{2} = e^x + e^{-x} - 2 \iff e^{2x} - 4e^x + 3 = 0 \iff e^x \in \lbrace 1, 3\rbrace $, so $x = 0$ or $x = \ln 3$.
12. Set $\theta = \arctan x$: $\sin 2\theta = \dfrac{2\tan\theta}{1 + \tan^2\theta} = \dfrac{2x}{1 + x^2}$. Set $\varphi = \arccos x$: $\cos 2\varphi = 2\cos^2\varphi - 1 = 2x^2 - 1$.
13. Since $\left\lvert\dfrac{2x}{1+x^2}\right\rvert \le 1$ for all $x \in \mathbb{R}$ and the fraction attains every value in $[-1, 1]$, the domain is $\mathbb{R}$ and the range is $\left[-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right]$.
14. Condition: $x > 1$. Then $\log_4(x+1)^2 = \log_2(x+1)$, so the equation becomes $\log_2(x^2 - 1) = 2 \iff x^2 = 5$, giving $x = \sqrt{5}$.
15. Expanding $\cosh x\cosh y + \sinh x\sinh y = \tfrac{1}{4}(e^{x+y} + e^{-x-y} + e^{x-y} + e^{y-x} + e^{x+y} + e^{-x-y} - e^{x-y} - e^{y-x}) = \cosh(x+y)$. Solving $x = \tfrac{e^y - e^{-y}}{e^y + e^{-y}}$ gives $e^{2y} = \tfrac{1+x}{1-x}$, so $\operatorname{artanh} x = \tfrac{1}{2}\ln\dfrac{1+x}{1-x}$.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Elementary functions:** built from polynomials, power functions, exponentials, logarithms, trigonometric, and inverse trigonometric functions via finitely many arithmetic operations and compositions.
- **Exponentials & logarithms:** $\ln$ is the inverse of $e^x$, turning products into sums ($\ln(uv)=\ln u+\ln v$) and powers into products ($\ln u^r=r\ln u$).
- **Inverse trigonometric functions:** require restricted domains to ensure injectivity: $\arcsin$ takes values in $[-\tfrac\pi2,\tfrac\pi2]$, $\arccos$ in $[0,\pi]$, and $\arctan$ in $(-\tfrac\pi2,\tfrac\pi2)$.
- **Hyperbolic & machine learning:** $\cosh^2x-\sinh^2x=1$; the activation functions sigmoid, $\tanh$, and ReLU are all elementary functions.
</div>
