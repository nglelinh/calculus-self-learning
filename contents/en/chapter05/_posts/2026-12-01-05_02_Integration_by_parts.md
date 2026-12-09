---
layout: post
title: "Integration by parts"
chapter: '05'
order: 2
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The integration by parts formula from the product rule, how to choose u, repeated and looping integrals, and reduction formulas."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain the geometric meaning of integration by parts via areas of rectangles in the $(u,v)$-plane;
- derive the formula $\int u\,dv=uv-\int v\,du$ from the product rule;
- choose $u$ and $dv$ sensibly using the LIATE priority order (logarithms, inverse trig, algebraic/polynomials, trig, exponentials);
- handle repeated integrals, "looping" integrals such as $\int e^x\sin x\,dx$, and set up reduction formulas such as $\int_0^{\pi/2}\sin^n x\,dx$.

</div>

## 1. Opening problem: When substitution is powerless

In a pulsed circuit, the electric current flowing through a sensor after $t$ seconds is:

$$i(t) = t e^{-t}\text{ (A)}.$$

**Question:** The total charge passing through the circuit during the first second is $Q = \displaystyle\int_0^1 t e^{-t}\,dt$.

Try applying substitution from Lesson 05_01: if we set $u = -t$, the integral still has the form $-u e^u$; if we set $u = e^{-t}$, we are left with $t = -\ln u$. There is no "inner function" whose derivative appears outside! Likewise, very natural integrals such as $\int x\sin x\,dx$ or $\int \ln x\,dx$ (written as $\int 1\cdot\ln x\,dx$) are **products of two different families of functions** (polynomial, exponential, trigonometric, logarithmic).

To handle them, we need a tool that can **trade roles** between the factors: differentiate one factor (to make it simpler) and compensate by integrating the other. That tool is **integration by parts**.

## 2. Geometric intuition: Splitting the rectangle

![Geometric proof of integration by parts]({{ site.baseurl }}/img/chapter05/05_02_integration_by_parts.svg)
*Splitting the $(u, v)$ rectangle into $\int u\,dv$ and $\int v\,du$ yields $\int u\,dv = uv - \int v\,du$.*

Before memorising the algebraic formula, picture integration by parts as a purely geometric diagram in the $(u, v)$-plane.

Suppose $u(x)$ and $v(x)$ both increase from point $A\bigl(u(a), v(a)\bigr)$ to point $B\bigl(u(b), v(b)\bigr)$, tracing a curve connecting $A$ and $B$:
1. The large rectangle formed by $(0,0)$ and $B$ has area $u(b)v(b)$; the small rectangle formed by $(0,0)$ and $A$ has area $u(a)v(a)$. The L-shaped region between $A$ and $B$ has area:
   $$\text{Area of the L-shape} = u(b)v(b) - u(a)v(a) = \Big[u(x)v(x)\Big]_a^b.$$
2. The curve $(u(x), v(x))$ splits this L-shape into **two pieces**:
   - The piece below the curve (height $v$, base $du$): area equals $\displaystyle\int_a^b v\,du$.
   - The piece to the left of the curve (width $u$, height $dv$): area equals $\displaystyle\int_a^b u\,dv$.
3. Adding the two pieces gives the entire L-shape:
   $$\int_a^b u\,dv + \int_a^b v\,du = \Big[u(x)v(x)\Big]_a^b \implies \int_a^b u\,dv = \Big[u(x)v(x)\Big]_a^b - \int_a^b v\,du.$$

{% include reel.html src="integration-by-parts-picture.mp4" caption="Integration by parts as a picture: in the (u, v) plane, the areas ∫u dv plus ∫v du equal the difference of the two uv rectangles; the examples ∫x cos x, ∫x²eˣ (applied twice), the loop ∫eˣ sin x, choosing u with LIATE, and ∫ln x (silent video, about 3 minutes 6 seconds)." %}

## 3. Discovering the pattern for choosing $u$ and $dv$

<div class="textbook-example" markdown="1">
**Exploratory experiment.** The formula $\int u\,dv = uv - \int v\,du$ helps only if the new integral $\int v\,du$ is **simpler** than the original integral $\int u\,dv$. Test both choices on $\int x e^x\,dx$ and $\int \ln x\,dx$:

| Integral | Choice A | New integral $\int v\,du$ | Choice B | New integral $\int v\,du$ |
|---|---|---|---|---|
| $\int x e^x\,dx$ | $u = x$, $dv = e^x\,dx$ | $\int e^x\,dx$ (immediate!) | $u = e^x$, $dv = x\,dx$ | $\int \dfrac{x^2}{2}e^x\,dx$ (degree of $x$ increases!) |
| $\int \ln x\,dx$ | $u = \ln x$, $dv = dx$ | $\int x\cdot\dfrac{1}{x}\,dx = \int 1\,dx$ | $u = 1$, $dv = \ln x\,dx$ | We don't know $\int \ln x\,dx$ to find $v$! |

Answer the following $3$ exploratory questions:
1. Why does choosing $u = x$ succeed for $\int x e^x\,dx$, whereas $u = e^x$ makes the problem worse?
2. In $\int \ln x\,dx$ and $\int \arctan x\,dx$, there is only *one* function in the integrand. Why does setting $dv = dx$ solve the problem?
3. When an integrand contains two types of functions simultaneously (say, a logarithm and a polynomial, or a polynomial and a trig function), which one should be chosen as $u$ so that differentiation eliminates it or removes its transcendental character?

<details markdown="1">
<summary>Exploratory analysis hints</summary>

1. The derivative of $x$ is $1$ (degree drops from $1$ to $0$), while an antiderivative of $e^x$ remains $e^x$. Reversing the choice integrates $x$ to $\frac{x^2}{2}$, raising the polynomial degree.
2. The derivative of $\ln x$ is $\frac{1}{x}$ and that of $\arctan x$ is $\frac{1}{1+x^2}$—both are **algebraic** (rational) functions! Paired with $v = x$, $\int v\,du$ becomes an elementary rational integral.
3. The **LIATE** mnemonic (priority for choosing $u$ from left to right): **L**ogarithmic ($\ln x$) $\to$ **I**nverse trigonometric ($\arctan x, \arcsin x$) $\to$ **A**lgebraic (polynomials $x^n$) $\to$ **T**rigonometric ($\sin x, \cos x$) $\to$ **E**xponential ($e^x$).

</details>
</div>

## 4. Formal definition and theorem

<div class="textbook-definition" markdown="1">
**Definition 1 (Strategy for choosing $u$ and $dv$ – The LIATE rule).** When splitting $\int f(x)g(x)\,dx$ into $\int u\,dv$, choose $u$ to be the factor that simplifies upon differentiation (or turns from transcendental into algebraic) according to the priority order:

1. **L** – Logarithmic functions ($\ln x$, $\log_a x$),
2. **I** – Inverse trigonometric functions ($\arcsin x$, $\arccos x$, $\arctan x$),
3. **A** – Algebraic / polynomial functions ($x^n$),
4. **T** – Trigonometric functions ($\sin x$, $\cos x$),
5. **E** – Exponential functions ($e^x$, $a^x$).

The remaining part (together with $dx$) is assigned to $dv$, provided we can readily find an antiderivative $v = \int dv$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Integration by parts).** Let $u,v$ have continuous derivatives on $[a, b]$. Then

$$\int u\,dv=uv-\int v\,du,\qquad \int_a^b u(x)v'(x)\,dx=\Big[u(x)v(x)\Big]_a^b-\int_a^b v(x)u'(x)\,dx .$$

</div>

## 5. Proof and mathematical essence

<div class="textbook-proof" markdown="1">
**Proof.** By the product rule (Lesson 02_02):

$$(uv)' = u'v + uv'.$$

Thus $uv$ is an antiderivative of $u'v + uv'$. Taking the indefinite integral of both sides gives:

$$uv = \int u'v\,dx + \int uv'\,dx \implies \int u\,dv = uv - \int v\,du.$$

For definite integrals, apply the Newton–Leibniz formula to $(uv)'$ on $[a,b]$:

$$\int_a^b \bigl(u'(x)v(x) + u(x)v'(x)\bigr)\,dx = \Big[u(x)v(x)\Big]_a^b,$$

and moving $\int_a^b v(x)u'(x)\,dx$ to the right-hand side yields the desired formula.
</div>

**Mathematical essence:** If substitution is the chain rule read backwards, then integration by parts is **the product rule read backwards**. It does not compute the antiderivative directly; instead, it **transfers the derivative operator** from the factor $v$ to the factor $u$ (with a sign change).

<div class="textbook-example" markdown="1">
**Example 1 (Basic).**

- $\int xe^x\,dx$: set $u=x$, $dv=e^x\,dx$, so $du=dx$, $v=e^x$. This gives $xe^x-\int e^x\,dx=(x-1)e^x+C$.
- $\int\ln x\,dx$: set $u=\ln x$, $dv=dx$, so $du=\tfrac{dx}{x}$, $v=x$. This gives $x\ln x-\int 1\,dx=x\ln x-x+C$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Repeated twice).** Compute $\int x^2\sin x\,dx$.
- First pass: $u=x^2$, $dv=\sin x\,dx \implies du=2x\,dx$, $v=-\cos x$:
  $$\int x^2\sin x\,dx=-x^2\cos x+\int 2x\cos x\,dx .$$
- Second pass: $u=2x$, $dv=\cos x\,dx \implies du=2\,dx$, $v=\sin x$:
  $$\int 2x\cos x\,dx=2x\sin x-\int 2\sin x\,dx=2x\sin x+2\cos x.$$
Hence $\displaystyle\int x^2\sin x\,dx=-x^2\cos x+2x\sin x+2\cos x+C$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Looping integral).** Compute $I=\int e^x\sin x\,dx$.

First pass with $u=\sin x$, $dv=e^x\,dx$: $I=e^x\sin x-\int e^x\cos x\,dx$.

Second pass with $u=\cos x$, $dv=e^x\,dx$: $\int e^x\cos x\,dx=e^x\cos x+I$.

Substituting back gives a linear equation for $I$: $I=e^x\sin x-e^x\cos x-I$, so

$$I=\frac{e^x(\sin x-\cos x)}{2}+C .$$

</div>

<div class="textbook-example" markdown="1">
**Example 4 (Reduction formula).** Let $I_n=\int_0^{\pi/2}\sin^n x\,dx$. For $n\ge 2$, split $\sin^n x = \sin^{n-1}x \cdot \sin x$ and choose $u=\sin^{n-1}x$, $dv=\sin x\,dx$:

$$I_n=\Big[-\sin^{n-1}x\cos x\Big]_0^{\pi/2}+(n-1)\int_0^{\pi/2}\sin^{n-2}x\cos^2 x\,dx=(n-1)(I_{n-2}-I_n),$$

using $\cos^2 x=1-\sin^2 x$. This gives the reduction formula $I_n=\dfrac{n-1}{n}I_{n-2}$. With $I_0=\tfrac{\pi}{2}$ and $I_1=1$, we immediately obtain $I_4=\tfrac{3}{4}\cdot\tfrac{1}{2}\cdot\tfrac{\pi}{2}=\tfrac{3\pi}{16}$ and $I_5=\tfrac{4}{5}\cdot\tfrac{2}{3}\cdot 1=\tfrac{8}{15}$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Common mistakes.** (1) In a looping integral (Example 3), if the first pass chooses $u=\sin x$ (trig) and the second pass switches to $u=e^x$ (exponential), you undo the first step and get the useless identity $I = I$. Keep the same function family as $u$! (2) When solving $I = \dots - I$ for an indefinite integral, remember to add $+C$ to the final answer. (3) Occasionally, adding a convenient constant when choosing $v = \int dv$ (for example, in $\int x\arctan x\,dx$, choosing $v = \frac{x^2+1}{2}$ instead of $\frac{x^2}{2}$) cancels the denominator $1+x^2$ right away!
</div>

## 6. Applications

Integration by parts is indispensable when computing moments (products of $x$ with a density or flow rate) in physics, finance, and probability.

### Group A – Physics and Engineering

**Charge from a pulsed current.** Returning to the opening problem with $i(t)=te^{-t}$ (A), the charge passing during the first second is:

$$Q=\int_0^1 te^{-t}\,dt=\Big[-(t+1)e^{-t}\Big]_0^1=1-\frac{2}{e}\approx 0.264\text{ C}.$$

*(Integration by parts with $u=t$, $dv=e^{-t}\,dt$ gives the antiderivative $-(t+1)e^{-t}$.)*

### Group B – Economics, Probability, and Machine Learning

- **Economics (Growing cash flow):** A project has a linearly growing cash flow $R(t)=t$ (million VND/year) over $T=10$ years at a continuous interest rate $r=0.08$. Integrating by parts with $u=t$, $dv=e^{-rt}\,dt$:
  $$PV=\int_0^{10}te^{-rt}\,dt=\frac{1-e^{-rT}(1+rT)}{r^2}=\frac{1-1.8e^{-0.8}}{0.0064}\approx 29.88\ \text{million VND}.$$
- **Machine learning and Probability (Mean of the exponential distribution):** The expectation of an exponential distribution with rate parameter $\lambda > 0$ is $E[X]=\int_0^\infty t\lambda e^{-\lambda t}\,dt$. Integrating by parts with $u=t$, $dv=\lambda e^{-\lambda t}\,dt$ yields $\int_0^b t\lambda e^{-\lambda t}\,dt=\dfrac{1}{\lambda}-\Bigl(b+\dfrac{1}{\lambda}\Bigr)e^{-\lambda b}$, and letting $b\to\infty$ gives $E[X]=\dfrac{1}{\lambda}$ (an improper integral, Lesson 05_05). The mean waiting time is the reciprocal of the event rate.

## 7. Exercises and extensions

The exercises are organised across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\int x\cos x\,dx$ and $\int\arctan x\,dx$.
2. Compute $\int_1^e x\ln x\,dx$.

<details markdown="1">
<summary>Answers for Tier 1</summary>

1. $x\sin x+\cos x+C$; $x\arctan x-\tfrac{1}{2}\ln(1+x^2)+C$.
2. Set $u=\ln x$, $v=\tfrac{x^2}{2}$: $\Big[\tfrac{x^2}{2}\ln x-\tfrac{x^2}{4}\Big]_1^e=\dfrac{e^2+1}{4}\approx 2.097$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\int e^{2x}\cos x\,dx$.
4. Compute $\int(\ln x)^2\,dx$.
{: start="3"}

<details markdown="1">
<summary>Answers for Tier 2</summary>

3. Loop as in Example 3: $\dfrac{e^{2x}(2\cos x+\sin x)}{5}+C$.
4. Set $u=(\ln x)^2$, $dv=dx$, then use Example 1: $x(\ln x)^2-2x\ln x+2x+C$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. For $J_n=\int_0^1 x^n e^x\,dx$, prove that $J_n=e-nJ_{n-1}$ and compute $J_3$.
6. Use $I_{2n+1}\le I_{2n}\le I_{2n-1}$ (since $0\le\sin x\le 1$ on $[0,\pi/2]$) and Example 4 to prove Wallis's formula $\dfrac{\pi}{2}=\displaystyle\lim_{n\to\infty}\frac{2\cdot 2\cdot 4\cdot 4\cdots 2n\cdot 2n}{1\cdot 3\cdot 3\cdot 5\cdots(2n-1)(2n+1)}$.
{: start="5"}

<details markdown="1">
<summary>Hints for Tier 3</summary>

5. Set $u=x^n$, $dv=e^x\,dx$. $J_0=e-1$, $J_1=1$, $J_2=e-2$, $J_3=6-2e\approx 0.563$.
6. Divide the inequality by $I_{2n+1}$: $1\le\dfrac{I_{2n}}{I_{2n+1}}\le\dfrac{I_{2n-1}}{I_{2n+1}}=\dfrac{2n+1}{2n}\to 1$. Writing $I_{2n}$ and $I_{2n+1}$ as products via the reduction formula yields Wallis's formula.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Choosing a method)* Consider three similar-looking integrals: $A = \int x e^{x^2}\,dx$, $B = \int x^2 e^{x^2}\,dx$, and $C = \int x e^x\,dx$. For each integral, should you use **substitution**, **integration by parts**, or **both** (or does it have no elementary antiderivative)?
8. *(Critical thinking)* A student evaluates $I = \int \dfrac{1}{x}\,dx$ by parts with $u = \dfrac{1}{x}$ and $dv = dx$:
   $$I = \frac{1}{x}\cdot x - \int x\left(-\frac{1}{x^2}\right)dx = 1 + I \implies 0 = 1.$$
   Where is the error in this calculation?
{: start="7"}

<details markdown="1">
<summary>Hints for Tier 4</summary>

7. $A = \int x e^{x^2}\,dx$ uses **substitution** $u = x^2$ (giving $\frac{1}{2}e^{x^2}+C$). $C = \int x e^x\,dx$ uses **integration by parts** ($u=x, dv=e^x\,dx$). As for $B = \int x^2 e^{x^2}\,dx = \frac{1}{2}\int x \cdot (2x e^{x^2}\,dx)$, one step of integration by parts gives $\frac{1}{2}x e^{x^2} - \frac{1}{2}\int e^{x^2}\,dx$, leading to $\int e^{x^2}\,dx$, which has no elementary antiderivative!
8. The notation $\int \frac{1}{x}\,dx$ denotes a **family** of antiderivatives differing by an arbitrary constant $C$, not a single real number. The true identity is $F(x) = 1 + G(x)$ where the two antiderivatives can differ by $1$, so we cannot subtract $I$ from both sides to deduce $0=1$.
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Tabular integration)* Evaluating $\int x^4 e^{2x}\,dx$ requires integrating by parts $4$ times in a row. Look up **tabular integration** (repeatedly differentiate in the left column $x^4 \to 4x^3 \to \dots \to 0$, repeatedly integrate in the right column $e^{2x} \to \frac{1}{2}e^{2x} \to \dots$, and multiply diagonally with alternating signs $+, -, +, -, +$), and verify Example 2 ($\int x^2\sin x\,dx$) with a table in $10$ seconds!
10. *(Multivariable connection)* The 1D integration by parts formula $\int_a^b u\,dv = [uv]_a^b - \int_a^b v\,du$ is the simplest special case of which famous theorem in vector calculus (Chapters 14–15)?
{: start="9"}

<details markdown="1">
<summary>Hints for Tier 5</summary>

9. For $\int x^2\sin x\,dx$: the differentiation column is $x^2, 2x, 2, 0$; the integration column is $\sin x, -\cos x, -\sin x, \cos x$. Alternating diagonal products give $+x^2(-\cos x) - 2x(-\sin x) + 2(\cos x) = -x^2\cos x + 2x\sin x + 2\cos x + C$, matching Example 2!
10. Its multivariable generalisation is **integration by parts via the Divergence Theorem / Green's identity** (Chapter 15): it shifts a derivative from one function to another at the cost of a boundary integral over $\partial \Omega$ (analogous to the endpoint evaluation at $a$ and $b$).
{: start="9"}

</details>

### Supplementary exercises (Demidovich style)

7. Evaluate $\displaystyle\int x^2 e^{-x}\,dx$ and $\displaystyle\int x\arctan x\,dx$.
8. Evaluate $\displaystyle\int \arcsin x\,dx$ and $\displaystyle\int \ln(x^2+1)\,dx$.
9. Evaluate $\displaystyle\int \sin(\ln x)\,dx$ ($x>0$).
10. Derive a reduction formula for $I_n = \displaystyle\int \frac{dx}{(x^2+1)^n}$ ($n\ge 1$) using integration by parts, and use it to compute $I_2$.
11. Evaluate $\displaystyle\int_0^1 x^3\sqrt{1-x^2}\,dx$.
12. Suppose $f$ has a continuous second derivative on $[a,b]$. Prove that:
$$\int_a^b (x-a)(b-x)f''(x)\,dx = (b-a)\big(f(a)+f(b)\big) - 2\int_a^b f(x)\,dx.$$
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. (a) $-(x^2+2x+2)e^{-x}+C$. (b) Set $u=\arctan x$, $dv=x\,dx$ (choose $v=\frac{x^2+1}{2}$): $\dfrac{x^2+1}{2}\arctan x - \dfrac{x}{2} + C$.
8. (a) $x\arcsin x + \sqrt{1-x^2} + C$. (b) $x\ln(x^2+1) - 2x + 2\arctan x + C$.
9. Integrate by parts twice (looping form): $\dfrac{x}{2}\big(\sin(\ln x)-\cos(\ln x)\big) + C$.
10. With $u=\dfrac{1}{(x^2+1)^n}$, $dv=dx$: $I_n = \dfrac{x}{(x^2+1)^n} + 2n(I_n - I_{n+1})$, giving $I_{n+1} = \dfrac{x}{2n(x^2+1)^n} + \dfrac{2n-1}{2n}I_n$. For $n=1$: $I_2 = \dfrac{x}{2(x^2+1)} + \dfrac{1}{2}\arctan x + C$.
11. Set $u=x^2$, $dv=x\sqrt{1-x^2}\,dx$: $\left[-\dfrac{x^2}{3}(1-x^2)^{3/2}\right]_0^1 + \dfrac{2}{3}\int_0^1 x(1-x^2)^{3/2}\,dx = \dfrac{2}{15}$.
12. First IBP with $u=(x-a)(b-x)$, $dv=f''(x)\,dx$ (boundary terms vanish) yields $\int_a^b(2x-a-b)f'(x)\,dx$. Second IBP with $u=2x-a-b$, $dv=f'(x)\,dx$ yields $(b-a)(f(a)+f(b)) - 2\int_a^b f(x)\,dx$.
{: start="7"}

</details>

## Demidovich corner: Reduction formulas for $\int \tan^m x\,dx$

Demidovich (Ch. 4, Sec. 7, Example 5 & Sec. 11) often lowers powers of $\tan x$ via the identity $\tan^2 x = \sec^2 x - 1$ (without integration by parts), while using integration by parts to derive a reduction formula for $I_n = \int \dfrac{dx}{(x^2 + a^2)^n}$.

<div class="textbook-example" markdown="1">
**Demidovich example.** Evaluate $\int \tan^5 x\,dx$.

Splitting $\tan^5 x = \tan^3 x(\sec^2 x - 1)$ yields:
$$\int \tan^5 x\,dx = \int \tan^3 x\,d(\tan x) - \int \tan x(\sec^2 x - 1)\,dx = \frac{\tan^4 x}{4} - \frac{\tan^2 x}{2} - \ln\lvert\cos x\rvert + C.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Essence:** $\int u\,dv=uv-\int v\,du$ is the product rule read backwards; geometrically, the areas $\int u\,dv + \int v\,du$ fit together to form the difference of two rectangles $[uv]_a^b$.
- **Choosing $u$ (LIATE):** Prioritise logarithms, inverse trig, and polynomials before trig and exponentials; $dv$ must be readily integrable.
- **Three main patterns:** (1) Polynomial times exponential or trig $\to$ repeated IBP (or tabular method); (2) Exponential times trig $\to$ integrate by parts twice and solve for $I$; (3) High powers $\to$ establish a reduction formula lowering the exponent ($I_n = \frac{n-1}{n}I_{n-2}$).
</div>
