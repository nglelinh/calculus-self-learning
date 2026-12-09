---
layout: post
title: "Improper integrals"
chapter: '05'
order: 5
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "Integrals over infinite intervals and of unbounded functions: definition by limits, p-integrals, comparison tests and absolute convergence."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain intuitively why an unbounded region can still enclose a finite area;
- define improper integrals of type 1 (infinite limits) and type 2 (unbounded integrands) through limits;
- state precisely when $\int_1^\infty x^{-p}\,dx$ and $\int_0^1 x^{-p}\,dx$ converge;
- test convergence using the comparison test, limit comparison test, and absolute convergence, and distinguish them from the Cauchy principal value;
- compute escape velocity, the present value of a perpetuity, and Laplace transforms of simple functions.

</div>

## 1. Opening problem: Launching a satellite and the trap $\int_{-1}^1 x^{-2}\,dx$

In many real-world problems, either the interval of integration or the integrand itself no longer fits inside a finite rectangle:
1. **Aerospace:** To launch a satellite of mass $m$ from Earth's surface (radius $R$) completely free of Earth's gravity out to infinity, the work required is $W = \displaystyle\int_R^\infty \frac{GMm}{r^2}\,dr$. The upper limit is $+\infty$!
2. **An old paradox from Lesson 04_03:** Blindly applying Newton–Leibniz to $\displaystyle\int_{-1}^1 \frac{dx}{x^2}$ yields $\left[-\dfrac{1}{x}\right]_{-1}^1 = -1 - 1 = -2 < 0$, even though $\dfrac{1}{x^2} > 0$ everywhere!

**Question:** The Riemann integral (Chapter 4) is defined only for *bounded* functions on *finite* intervals. When a limit of integration runs to $\pm\infty$ or the integrand blows up to $\infty$ at a point, how do we define the integral rigorously and tell when the resulting area is finite?

## 2. Geometric intuition: A thin tail and a narrow chimney

![Improper integrals: 1/x^2 converges while 1/x diverges]({{ site.baseurl }}/img/chapter05/05_05_improper_integral.svg)
*On $[1, \infty)$, the area under $1/x^2$ (green) converges to $1$, whereas $1/x$ (red) diverges.*

Picture two ways a geometric region can "stretch to infinity" yet still hold a finite area:

1. **An infinitely long tail (Type 1, domain $[1, \infty)$):** The area under $y = \dfrac{1}{x^p}$ from $1$ to $\infty$ extends endlessly to the right. If the curve hugs the horizontal axis **fast enough** ($p > 1$, e.g. $1/x^2$), the incremental area out in the tail shrinks so rapidly that the total remains finite. Conversely, if it decays too slowly ($p \le 1$, such as $1/x$), area keeps accumulating without bound.
2. **An infinitely tall chimney (Type 2, domain $(0, 1]$):** Near $x = 0$, the graph $y = \dfrac{1}{x^p}$ shoots vertically toward $\infty$. If the chimney's width narrows toward the vertical axis fast enough as we climb ($p < 1$, e.g. $1/\sqrt{x}$), the area stays finite! Conversely, if the chimney is too "wide" ($p \ge 1$, such as $1/x$ or $1/x^2$), the area is $+\infty$—which is why $\int_{-1}^1 \frac{dx}{x^2}$ in Lesson 04_03 could never equal $-2$.

Notice that the boundary curve $y = \dfrac{1}{x}$ ($p=1$) is symmetric across the line $y = x$: it diverges at **both ends**!

## 3. Discovering the pattern through data tables

<div class="textbook-example" markdown="1">
**Exploratory experiment.** To see how fast $\displaystyle\int_1^b \frac{dx}{x^p}$ converges or diverges as $b$ grows very large, examine the table below:

| Upper limit $b$ | $p = 0.5$ ($\int_1^b x^{-0.5}\,dx = 2\sqrt{b}-2$) | $p = 1$ ($\int_1^b x^{-1}\,dx = \ln b$) | $p = 2$ ($\int_1^b x^{-2}\,dx = 1 - 1/b$) |
|---|---|---|---|
| $10$ | $4.3246$ | $2.3026$ | $0.9000$ |
| $10^3$ | $61.2456$ | $6.9078$ | $0.9990$ |
| $10^6$ | $1998.0000$ | $13.8155$ | $0.999999$ |

Answer the following $3$ exploratory questions:
1. In the $p = 1$ column, why do we still conclude that the integral diverges to $+\infty$ even though at $b = 10^6$ it has only reached $13.8155$ (growing agonisingly slowly)?
2. Compare with the domain $(0, 1]$: why does the convergence condition for $\int_0^1 x^{-p}\,dx$ flip to $p < 1$ (instead of $p > 1$)?
3. When we cannot find an elementary antiderivative for $\int_1^\infty e^{-x^2}\,dx$, how can we use a simpler function (like $e^{-x}$) to be certain it converges?

<details markdown="1">
<summary>Exploratory analysis hints</summary>

1. Because $\lim_{b\to\infty} \ln b = +\infty$: no matter how slowly it grows (reaching $\ln b = 100$ requires $b \approx 2.7 \times 10^{43}$!), $\ln b$ is unbounded above, so it has no finite limit.
2. On $(0, 1]$, substituting $u = 1/x \in [1, \infty)$ maps $x \to 0^+$ to $u \to \infty$: $\int_0^1 x^{-p}\,dx = \int_1^\infty u^{p-2}\,du$. Convergence at infinity requires $2 - p > 1 \iff p < 1$!
3. Because for all $x \ge 1$, $0 < e^{-x^2} \le e^{-x}$, so the area under $e^{-x^2}$ is trapped beneath the finite area under $e^{-x}$ ($\int_1^\infty e^{-x}\,dx = e^{-1}$). Hence it is forced to converge!

</details>
</div>

## 4. Formal definitions and theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Improper integrals).**

**Type 1 (Infinite limits).** If $f$ is integrable on $[a,b]$ for every $b>a$:

$$\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^b f(x)\,dx .$$

Similarly for $\int_{-\infty}^b f(x)\,dx$. For $\int_{-\infty}^\infty f(x)\,dx$, pick any $c\in\mathbb{R}$ and require **both** $\int_{-\infty}^c f$ and $\int_c^\infty f$ to converge; then $\int_{-\infty}^\infty f = \int_{-\infty}^c f + \int_c^\infty f$.

**Type 2 (Unbounded integrand).** If $f$ is integrable on $[a,c]$ for every $c<b$ but unbounded near $b$:

$$\int_a^b f(x)\,dx=\lim_{c\to b^-}\int_a^c f(x)\,dx .$$

Similarly when $f$ is unbounded near $a$, or near an interior point $d \in (a, b)$ (in which case we split $\int_a^b = \int_a^d + \int_d^b$ and require both halves to converge).

If the limits above exist and are finite, the integral **converges**; otherwise it **diverges**.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 ($p$-integrals).**

- $\displaystyle\int_1^\infty\frac{dx}{x^p}$ converges if and only if $p>1$, and then equals $\dfrac{1}{p-1}$.
- $\displaystyle\int_0^1\frac{dx}{x^p}$ converges if and only if $p<1$, and then equals $\dfrac{1}{1-p}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Comparison test).** Suppose $0\le f(x)\le g(x)$ for $x\ge a$, and $f,g$ are integrable on every $[a,b]$.

- If $\int_a^\infty g$ converges, then $\int_a^\infty f$ converges.
- If $\int_a^\infty f$ diverges, then $\int_a^\infty g$ diverges.

**Theorem 3 (Limit comparison test).** If $f,g>0$ and $\displaystyle\lim_{x\to\infty}\frac{f(x)}{g(x)}=L\in(0,\infty)$, then $\int_a^\infty f$ and $\int_a^\infty g$ either both converge or both diverge.

**Theorem 4 (Absolute convergence).** If $\int_a^\infty\lvert f(x)\rvert\,dx$ converges, then $\int_a^\infty f(x)\,dx$ converges.
</div>

*(Theorems 2, 3, and 4 also have completely analogous statements for type 2 improper integrals near a singularity.)*

## 5. Proofs and mathematical essence

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** For $p\ne 1$: $\int_1^b x^{-p}\,dx=\dfrac{b^{1-p}-1}{1-p}$. As $b\to\infty$, $b^{1-p}\to 0$ if $p>1$ (giving the limit $\frac{1}{p-1}$) and $b^{1-p}\to\infty$ if $p<1$. For $p=1$: $\int_1^b\frac{dx}{x}=\ln b\to\infty$.

The second part is similar with $\int_c^1 x^{-p}\,dx=\dfrac{1-c^{1-p}}{1-p}$ as $c\to 0^+$: $c^{1-p}\to 0$ if and only if $1-p > 0 \iff p<1$ (giving the limit $\frac{1}{1-p}$); for $p=1$ we get $-\ln c\to\infty$.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2.** Set $F(b)=\int_a^b f(x)\,dx$. Since $f\ge 0$, $F(b)$ is monotonically increasing in $b$, and $F(b)\le\int_a^b g(x)\,dx\le\int_a^\infty g(x)\,dx < \infty$. An increasing function bounded above always has a finite limit as $b\to\infty$ (completeness of $\mathbb{R}$, Lesson 00_01). The second statement is the contrapositive of the first.
</div>

**Essence of the comparison tests:**
- **Theorem 3** follows directly from Theorem 2: for $x$ sufficiently large, $\tfrac{L}{2}g(x)\le f(x)\le 2Lg(x)$, meaning $f$ and $g$ decay at the "same order" as $x \to \infty$.
- **Theorem 4** explains why sign-changing integrands (like $\frac{\sin x}{x^2}$) are still controllable: write $0\le f(x)+\lvert f(x)\rvert\le 2\lvert f(x)\rvert$, apply Theorem 2 to conclude $\int (f+\lvert f\rvert)$ converges, and subtract $\int\lvert f\rvert$.

Practical rule of thumb: at infinity, the integrand must decay **faster** than $1/x$; near $0$, it must blow up **slower** than $1/x$.

<div class="textbook-example" markdown="1">
**Example 1 (Direct evaluation from the definition).**

- $\int_0^\infty e^{-x}\,dx=\lim_{b\to\infty}\bigl(1-e^{-b}\bigr)=1$.
- $\int_{-\infty}^\infty\dfrac{dx}{1+x^2}=\lim_{b\to\infty}\arctan b-\lim_{a\to-\infty}\arctan a=\dfrac{\pi}{2}+\dfrac{\pi}{2}=\pi$.
- $\int_0^1\ln x\,dx=\lim_{c\to 0^+}\Big[x\ln x-x\Big]_c^1=-1-\lim_{c\to 0^+}(c\ln c-c)=-1$ (since $c\ln c\to 0$, Lesson 02_06).
- $\int_{-1}^1\dfrac{dx}{x^2}$: split at $0$; $\int_0^1\dfrac{dx}{x^2}=\lim_{c\to 0^+}\left(\dfrac{1}{c}-1\right)=\infty$. Divergent!
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Using comparison tests).**

- $\int_1^\infty e^{-x^2}\,dx$ **converges**: for $x\ge 1$, $e^{-x^2}\le e^{-x}$ and $\int_1^\infty e^{-x}\,dx$ converges.
- $\int_1^\infty\dfrac{1+\sin^2 x}{x}\,dx$ **diverges**: since $1+\sin^2 x \ge 1$, the integrand is $\ge\dfrac{1}{x}$.
- $\int_1^\infty\dfrac{dx}{\sqrt{x^3+1}}$ **converges**: limit comparison with $x^{-3/2}$ ($p=\tfrac{3}{2}>1$), as the ratio $\frac{x^{3/2}}{\sqrt{x^3+1}} \to 1 \in (0, \infty)$.
- $\int_1^\infty\dfrac{\sin x}{x^2}\,dx$ **converges absolutely**: $\left\lvert\dfrac{\sin x}{x^2}\right\rvert\le\dfrac{1}{x^2}$, and $\int_1^\infty \frac{dx}{x^2}$ converges.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Both infinite ends must be checked separately.** For every $b > 0$, $\int_{-b}^b x\,dx=0$, yet $\int_0^\infty x\,dx=\infty$, so $\int_{-\infty}^\infty x\,dx$ **diverges**. The symmetric limit $\lim_{b\to\infty}\int_{-b}^b f(x)\,dx$ is called the **Cauchy principal value**; it is useful in parts of physics and complex analysis, but it is not the standard definition of an improper integral.
</div>

{% include interactive-frame.html path="interactives/chapter05/improper-integral-en.html" title="Improper integrals of 1/xᵖ" description="Push the limit outward and move p across 1." height="680px" %}

## Short video

{% include reel.html src="gabriel-horn.mp4" caption="Gabriel's horn: finite volume π but infinite surface area, plus the paint-thickness paradox resolved; why the volume is π (discs of area π/x²), the p = 1 boundary for 1/x^p, the fatter horn y = 1/√x with infinite volume, how slowly ln X grows (area 100 needs X ≈ 8 million), and the harmonic series, a relative of ∫ dx/x (silent video, about 3 minutes 12 seconds)." %}

## 6. Applications

Improper integrals are the natural language for describing processes that extend indefinitely in space, time, or a random sample space.

### Group A – Physics and Engineering

- **Physics (Escape velocity):** The work required to move a mass $m$ from Earth's surface (radius $R$) out to infinity is:
  $$W=\int_R^\infty\frac{GMm}{r^2}\,dr=\frac{GMm}{R} .$$
  Setting the minimum kinetic energy $\tfrac{1}{2}mv^2=W$ and using surface gravity $g=GM/R^2$:
  $$v=\sqrt{2gR}=\sqrt{2\cdot 9.8\cdot 6.37\cdot 10^6}\approx 11.2\text{ km/s}.$$
- **Engineering (Laplace transform):** The Laplace transform $\mathcal{L}\lbrace f\rbrace(s)=\int_0^\infty e^{-st}f(t)\,dt$ is a type 1 improper integral. For instance, $\mathcal{L}\lbrace e^{at}\rbrace(s)=\int_0^\infty e^{-(s-a)t}\,dt=\dfrac{1}{s-a}$, convergent for $s>a$. The Differential Equations course uses this transform to solve linear differential equations.

### Group B – Economics, Probability, and Machine Learning

- **Economics (Perpetuity):** A perpetual bond pays $R=100$ million VND/year forever at a continuous interest rate $r=8\%$:
  $$PV=\int_0^\infty Re^{-rt}\,dt=\dfrac{R}{r}=1250\text{ million VND}.$$
  Compared with $688.3$ million VND for $10$ years in Lesson 05_01, all payments from year $11$ to infinity contribute only an extra $561.7$ million VND in present value.
- **Machine learning and Probability (Heavy-tailed distributions):** Every probability density $p(x)$ must satisfy $\int_{-\infty}^\infty p(x)\,dx=1$. The Cauchy distribution $p(x)=\dfrac{1}{\pi(1+x^2)}$ satisfies this (Example 1), yet $\int_{-\infty}^\infty\lvert x\rvert p(x)\,dx$ **diverges** (by limit comparison with $1/x$): the Cauchy distribution **has no mean**, so its sample averages fail to converge no matter how much data you collect!

## 7. Exercises and extensions

The exercises are organised across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\int_1^\infty\dfrac{dx}{x^3}$ and $\int_0^1\dfrac{dx}{\sqrt{x}}$.
2. Compute $\int_0^\infty xe^{-x^2}\,dx$. Determine whether $\int_2^\infty\dfrac{dx}{x\ln x}$ converges.

<details markdown="1">
<summary>Answers for Tier 1</summary>

1. $\tfrac{1}{2}$; $2$.
2. $\Big[-\tfrac{1}{2}e^{-x^2}\Big]_0^\infty=\tfrac{1}{2}$. For the second integral: $\int_2^b\dfrac{dx}{x\ln x}=\ln\ln b-\ln\ln 2\to\infty$, so it diverges.

</details>

**Tier 2 – Conceptual.**

3. Determine convergence: $\int_1^\infty\dfrac{dx}{x^2+\sqrt{x}}$ and $\int_1^\infty\dfrac{2+\cos x}{\sqrt{x}}\,dx$.
4. Compute $\displaystyle\int_0^\infty\frac{dx}{\sqrt{x}\,(1+x)}$ (improper at both endpoints).
{: start="3"}

<details markdown="1">
<summary>Answers for Tier 2</summary>

3. (a) Converges, since $0 < \dfrac{1}{x^2+\sqrt{x}} \le \dfrac{1}{x^2}$. (b) Diverges, since $\dfrac{2+\cos x}{\sqrt{x}} \ge \dfrac{1}{\sqrt{x}}$ ($p=\tfrac{1}{2} \le 1$).
4. Set $u=\sqrt{x}$, $dx=2u\,du$: $\int_0^\infty\dfrac{2\,du}{1+u^2}=\pi$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. For which values of $p$ does $\int_2^\infty\dfrac{dx}{x(\ln x)^p}$ converge?
6. Prove that $\mathcal{L}\lbrace t\rbrace(s)=\int_0^\infty te^{-st}\,dt=\dfrac{1}{s^2}$ for $s>0$.
{: start="5"}

<details markdown="1">
<summary>Hints for Tier 3</summary>

5. Setting $u=\ln x$ reduces it to $\int_{\ln 2}^\infty\dfrac{du}{u^p}$: convergent if and only if $p>1$.
6. Integrate by parts with $u=t$, $dv=e^{-st}\,dt$ (as for the mean of the exponential distribution in Lesson 05_02), using $\lim_{b\to\infty} b e^{-sb}=0$ for $s>0$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Choosing a test)* When should you use the **direct comparison test** (Theorem 2) versus the **limit comparison test** (Theorem 3)? Illustrate with $\displaystyle\int_1^\infty \frac{dx}{x^2 - \frac{1}{2}}$ (notice the minus sign in the denominator!).
8. *(Critical thinking)* A student claims: *"If $\displaystyle\int_a^\infty f(x)\,dx$ converges, then we must have $\displaystyle\lim_{x\to\infty} f(x) = 0$."* Is this statement true or false? (Hint: think of a continuous function with narrower and narrower "spikes"!)
{: start="7"}

<details markdown="1">
<summary>Hints for Tier 4</summary>

7. The minus sign makes $\frac{1}{x^2 - 1/2} > \frac{1}{x^2}$, so you cannot naively bound it by $\le \frac{1}{x^2}$ (Theorem 2 requires a bit more care, e.g. bounding by $\le \frac{2}{x^2}$ for $x \ge 1$). Using **Theorem 3 (limit comparison)** with $g(x) = \frac{1}{x^2}$ gives $\lim_{x\to\infty}\frac{x^2}{x^2 - 1/2} = 1$, proving convergence immediately!
8. **False!** If $f \ge 0$ has triangular spikes at each integer $n \ge 1$ of height $1$ (or even height $n$) and base width $\frac{1}{n^3}$, the total area of the triangles is $\sum \frac{1}{2n^2} < \infty$, so $\int_1^\infty f(x)\,dx$ converges, yet $\lim_{x\to\infty} f(x)$ **does not exist** (and is not $0$)! (This contrasts with infinite series, where $\sum a_n$ convergent $\implies a_n \to 0$.)
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Gabriel's horn and the paint paradox)* Revolving the curve $y = \dfrac{1}{x}$ ($x \ge 1$) around the $x$-axis forms an infinitely long horn (Gabriel's horn). Prove that its volume is finite ($V = \pi \int_1^\infty \frac{dx}{x^2} = \pi$), while its surface area is infinite ($S = 2\pi \int_1^\infty \frac{\sqrt{1+x^{-4}}}{x}\,dx > 2\pi \int_1^\infty \frac{dx}{x} = \infty$). Why can we fill the horn with $\pi$ litres of paint, yet never paint its outer surface?
10. *(Connection to Chapter 7 – Infinite series)* The convergence of $\int_1^\infty \frac{dx}{x^p}$ for $p > 1$ is the continuous counterpart of the **$p$-series** $\sum_{n=1}^\infty \frac{1}{n^p}$ (Cauchy's integral test, Lesson 07_03). Does $\sum_{n=2}^\infty \frac{1}{n\ln n}$ converge or diverge?
{: start="9"}

<details markdown="1">
<summary>Hints for Tier 5</summary>

9. The paradox vanishes when you account for paint thickness $d$: painting a surface requires volume $d \cdot S$, but inside the horn where radius $y = 1/x < d$, a coat of fixed thickness $d$ no longer fits (filling the inside actually coats the interior with a layer whose thickness *shrinks to $0$* like $1/x$!).
10. It diverges, corresponding to $\int_2^\infty \frac{dx}{x\ln x} = \infty$ (evaluated in Exercise 2 of Tier 1).
{: start="9"}

</details>

### Supplementary exercises (Demidovich style)

7. Evaluate $\displaystyle\int_0^\infty \frac{dx}{(1+x^2)^2}$ and $\displaystyle\int_0^1 \ln x\,dx$.
8. Determine whether $\displaystyle\int_0^\infty \frac{\sin^2 x}{x^2}\,dx$ converges.
9. Find all $\alpha\in\mathbb{R}$ for which $\displaystyle\int_0^1 \frac{dx}{x^\alpha (1-x)^{1-\alpha}}$ converges.
10. Show that $\displaystyle\int_1^\infty \frac{\sin x}{x}\,dx$ converges conditionally, but not absolutely.
11. Compute the Cauchy principal value of $\displaystyle\int_{-1}^2 \frac{dx}{x}$ and explain why the ordinary improper integral diverges.
12. Evaluate $\displaystyle\int_0^\infty e^{-ax}\cos(bx)\,dx$ for $a>0$, $b\in\mathbb{R}$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. (a) $\left[\dfrac{x}{2(1+x^2)}+\dfrac{1}{2}\arctan x\right]_0^\infty = \dfrac{\pi}{4}$. (b) $\lim_{\varepsilon\to 0^+}[x\ln x - x]_\varepsilon^1 = -1$.
8. At $x=0$, $\lim_{x\to 0}\dfrac{\sin^2 x}{x^2}=1$ (removable singularity). On $[1,\infty)$, $0\le\dfrac{\sin^2 x}{x^2}\le\dfrac{1}{x^2}$, so it converges.
9. At $x=0^+$ we need $\alpha<1$; at $x=1^-$ we need $1-\alpha<1 \iff \alpha>0$. Thus it converges if and only if $0<\alpha<1$.
10. Integration by parts gives $\int_1^B\dfrac{\sin x}{x}\,dx = \left[-\dfrac{\cos x}{x}\right]_1^B - \int_1^B\dfrac{\cos x}{x^2}\,dx$, which converges as $B\to\infty$. Meanwhile $\int_{k\pi}^{(k+1)\pi}\dfrac{\lvert\sin x\rvert}{x}\,dx \ge \dfrac{2}{(k+1)\pi}$, so absolute convergence fails.
11. The ordinary integral diverges since $\int_0^2\dfrac{dx}{x}=\infty$. Cauchy principal value: $\lim_{\varepsilon\to 0^+}\left(\int_{-1}^{-\varepsilon}\dfrac{dx}{x}+\int_{\varepsilon}^2\dfrac{dx}{x}\right)=\ln 2$.
12. Integrating by parts twice yields the antiderivative $\dfrac{e^{-ax}(b\sin bx - a\cos bx)}{a^2+b^2}$; since $a>0$, the value is $\dfrac{a}{a^2+b^2}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Definition:** An improper integral is the limit of definite integrals as a limit of integration tends to $\pm\infty$ (Type 1) or toward a point where the integrand is unbounded (Type 2). If there are multiple singularities or two infinite ends, split the integral and test each piece separately.
- **$p$-integral benchmarks:** $\int_1^\infty x^{-p}\,dx$ converges $\iff p>1$; $\int_0^1 x^{-p}\,dx$ converges $\iff p<1$. The function $1/x$ diverges at both ends.
- **Convergence tests:** Direct comparison, limit comparison (when the asymptotic rate at infinity or a singularity is known), and absolute convergence ($\int\lvert f\rvert$ converges $\implies \int f$ converges).
- **Applications:** Escape velocity in physics, perpetuities in finance, Laplace transforms, and heavy-tailed probability distributions.
</div>
