---
layout: post
title: "Functions and graphs"
chapter: '00'
order: 2
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Domain, range, composition, inverse functions, and shifting and stretching graphs of the form y = a f(bx + c) + d."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- determine the domain and range of a function accurately and test whether a curve is the graph of a function;
- decompose and combine complex functions into compositions $f\circ g$, and explain why the order of composition changes the result;
- check the condition for an inverse function to exist (injectivity / strict monotonicity), find the formula for $f^{-1}$, and sketch its reflection across $y=x$;
- explain the mechanism behind and quickly sketch $y=a\,f(bx+c)+d$ from the base graph $y=f(x)$.

</div>

## 1. Opening problem: From temperature data to a function formula

A weather station in Ho Chi Minh City records the outdoor temperature (in °C) on a sunny day by hour:

| Hour of day $t$ (h) | $0$ | $4$ | $8$ | $12$ | $16$ | $20$ | $24$ |
|---|---|---|---|---|---|---|---|
| Temperature $T(t)$ (°C) | $25.0$ | $22.0$ | $25.0$ | $31.0$ | $34.0$ | $31.0$ | $25.0$ |

The lowest temperature is $22^\circ\text{C}$ at 4 a.m., the highest is $34^\circ\text{C}$ at 4 p.m., and the pattern repeats on a $24$-hour cycle. The graph of this data looks just like a sine curve, except it is shifted up, stretched in amplitude, scaled in period, and phase-shifted to the right.

**Questions:**
1. How does each parameter $a, b, c, d$ in $y = a\sin(bx+c)+d$ act on the base graph $y=\sin x$ so that we can fit the temperature table above?
2. Once we have a formula for $T(t)$, how do we answer the inverse question: *"At what time(s) does the temperature reach $31^\circ\text{C}$?"*—and why are there *two* different times in the day for certain temperatures?
3. When we chain multiple transformations in sequence (for example, converting hours to radians before taking $\sin$), does reversing their order leave the result unchanged?

Answering these questions requires the foundational toolkit of **functions, composition, inverse functions, and graph transformations**.

## 2. Geometric intuition: The transformation machine and the two line tests

![Graph transformations f(x), f(x-2), and 2f(x)]({{ site.baseurl }}/img/chapter00/00_02_function_transforms.svg)
*Horizontal shift $y = f(x - 2)$ (red) and vertical stretch $y = 2f(x)$ (green) of $f(x) = x^2$.*

Picture a function $f$ as a **processing machine**: feed in an input $x$ (from the domain $D$), and the machine outputs a **unique** value $f(x)$.
- **Vertical Line Test:** In the $xy$-plane, a curve is the graph of a function $y = f(x)$ if and only if every vertical line $x = x_0$ intersects the curve at **most once** (because one input $x_0$ cannot yield two different outputs). For instance, the circle $x^2+y^2=1$ is not the graph of a function $y=f(x)$, since the line $x=0$ intersects it at two points, $(0, 1)$ and $(0, -1)$.
- **Composition as machines in series:** The composition $f \circ g$ sends $x$ through machine $g$ first to produce $u = g(x)$, and then feeds $u$ into machine $f$ to produce $f(g(x))$. Reversing the two machines to $g \circ f$ generally gives a completely different result (just as putting on socks then shoes differs from putting on shoes then socks!).
- **Horizontal Line Test:** To "invert" the machine (recovering a unique input $x$ from an output $y$), every horizontal line $y = y_0$ must intersect the graph at **most once**—meaning the function is *injective* (one-to-one). Geometrically, swapping the roles of input $x$ and output $y$ corresponds to **reflecting the graph across the diagonal line $y = x$**.

## 3. Precise concepts: Functions, composition, and inverse functions

<div class="textbook-definition" markdown="1">
**Definition 1 (Function).** A *function* $f$ from a set $D\subset\mathbb{R}$ to $\mathbb{R}$ is a rule assigning to each $x\in D$ exactly one number $f(x)$. The set $D$ is the *domain*. The set $f(D)=\lbrace f(x)\mid x\in D\rbrace $ is the *range*. The *graph* of $f$ is the set of points $\lbrace (x,f(x))\mid x\in D\rbrace $ in the plane.
</div>

When a function is given only by a formula, its natural domain is the set of all $x$ for which the formula is defined: nonzero denominators, nonnegative ($\ge 0$) expressions under even roots, and positive ($> 0$) arguments for logarithms.

<div class="textbook-example" markdown="1">
**Example 1.** Find the domain of $f(x)=\dfrac{\sqrt{4-x^2}}{x-1}$.

- Root: $4-x^2\ge0\iff -2\le x\le 2$.
- Denominator: $x\ne1$.

Domain: $D=[-2,1)\cup(1,2]$.

The range of $g(x)=\sqrt{4-x^2}$ on $[-2,2]$ is $[0,2]$: maximum $2$ at $x=0$, minimum $0$ at $x=\pm2$, and its graph is the upper semicircle of radius $2$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Composition).** Let $g:D\to\mathbb{R}$ and let $f$ be defined on a set containing $g(D)$. The *composition* $f\circ g$ is the function $(f\circ g)(x)=f(g(x))$, $x\in D$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** With $f(x)=x^2$, $g(x)=x+3$:

$$(f\circ g)(x)=(x+3)^2,\qquad (g\circ f)(x)=x^2+3 .$$

At $x=1$: $(f\circ g)(1)=16$, $(g\circ f)(1)=4$. The order of composition matters.

Conversely, $h(x)=\sqrt{1+\sin x}$ is the composition of three functions: $x\mapsto\sin x$, then $u\mapsto1+u$, then $v\mapsto\sqrt v$. Breaking a function into a chain of simple links like this is the first step of the chain rule in Chapter 2.
</div>

<div class="textbook-definition" markdown="1">
**Definition 3 (Injective function, inverse).** A function $f:D\to\mathbb{R}$ is *injective* (one-to-one) if $x_1\ne x_2$ implies $f(x_1)\ne f(x_2)$. Then for each $y$ in the range $f(D)$ there is a unique $x\in D$ with $f(x)=y$; we set $f^{-1}(y)=x$. The function $f^{-1}:f(D)\to D$ is the *inverse* of $f$, and

$$f^{-1}(f(x))=x\ \ (x\in D),\qquad f(f^{-1}(y))=y\ \ (y\in f(D)).$$

</div>

<div class="textbook-lemma" markdown="1">
**Lemma 1.** A strictly increasing (or strictly decreasing) function on $D$ is injective, hence has an inverse.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose $f$ is strictly increasing and $x_1\ne x_2$, say $x_1<x_2$. Then $f(x_1)<f(x_2)$, so $f(x_1)\ne f(x_2)$. The strictly decreasing case is analogous.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Graph of the inverse).** The graph of $f^{-1}$ is the reflection of the graph of $f$ across the line $y=x$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** A point $(a,b)$ lies on the graph of $f$ if and only if $b=f(a)$, which holds if and only if $a=f^{-1}(b)$, i.e., $(b,a)$ lies on the graph of $f^{-1}$. Swapping coordinates $(a,b)\mapsto(b,a)$ is precisely reflection across the line $y=x$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** Find the inverse of $f(x)=\dfrac{2x+1}{x-3}$, $x\ne3$.

Set $y=\dfrac{2x+1}{x-3}$ and solve for $x$: $y(x-3)=2x+1\iff x(y-2)=3y+1$. For $y\ne2$: $x=\dfrac{3y+1}{y-2}$. The value $y=2$ is never attained (it would give $0=7$), so the range of $f$ is $\mathbb{R}\setminus\lbrace 2\rbrace $ and

$$f^{-1}(x)=\frac{3x+1}{x-2},\qquad x\ne2 .$$

Check: $f(4)=9$, and $f^{-1}(9)=\dfrac{28}{7}=4$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Caution.** $f^{-1}(x)$ denotes the value of the inverse function, not $\dfrac{1}{f(x)}$. For $f(x)=x^3$, $f^{-1}(8)=2$ whereas $\dfrac1{f(8)}=\dfrac1{512}$.
</div>

## 4. Mathematical essence of graph transformations: Why does $f(x-h)$ shift right?

One of the most common mistakes when transforming graphs $y = a\,f(bx+c)+d$ is seeing the minus sign in $f(x-h)$ ($h>0$) and thinking it shifts left, or seeing $f(2x)$ and thinking it stretches horizontally by a factor of $2$.

**Why do horizontal actions always feel "backwards"?**
- For vertical transformations $y = a\,f(x) + d$, the arithmetic happens *after* $f$ has produced its output $y$: adding $d$ directly increases $y$ by $d$ (shifting up), and multiplying by $a>1$ stretches $y$ by a factor of $a$.
- For horizontal transformations $y = f(bx + c)$, the arithmetic happens *before* the input enters $f$. To make the new function reproduce the old value $f(x_0)$, the new input $x$ must satisfy $bx + c = x_0$:
  - For $f(x-h)$ ($h>0$): we need $x - h = x_0 \implies x = x_0 + h$. The value that used to occur at $x_0$ now appears later at $x_0 + h$, so the graph **shifts right by $h$ units**.
  - For $f(bx)$ ($b>1$): we need $bx = x_0 \implies x = x_0 / b$. The value that used to occur at $x_0$ now appears earlier at $x_0 / b$, so the graph **compresses horizontally by a factor of $b$** (its period is divided by $b$).

Writing $bx+c = b\left(x + \tfrac{c}{b}\right)$ with $b>0$, we obtain the summary table of transformation rules:

| Change | Effect on the graph |
|---|---|
| $f(x)+d$ | shift up by $d$ units (down if $d<0$) |
| $f(x-h)$ | shift right by $h$ units (left if $h<0$) |
| $a\,f(x)$, $a>0$ | vertical stretch by factor $a$ |
| $-f(x)$ | reflection across the $x$-axis |
| $f(bx)$, $b>0$ | horizontal compression by factor $b$ (period divided by $b$) |
| $f(-x)$ | reflection across the $y$-axis |

<div class="textbook-example" markdown="1">
**Example 4.** Describe the graph of $y=2\sin(3x-\pi)+1$.

Write $3x-\pi=3\left(x-\tfrac\pi3\right)$. Starting from $y=\sin x$:

1. compress horizontally by factor $3$: period $2\pi/3$;
2. shift right by $\pi/3$;
3. stretch vertically by factor $2$: amplitude $2$;
4. shift up by $1$.

Range: $[-1,3]$. The maximum value $3$ occurs when $3x-\pi=\tfrac\pi2+2k\pi$, i.e., $x=\tfrac\pi2+\tfrac{2k\pi}3$. Check at $x=\tfrac\pi2$: $2\sin\left(\tfrac{\pi}{2}\right)+1=3$.
</div>

## 5. Graph experiment and discovery

<div class="textbook-example" markdown="1">
**Experiment 1.** Compare the base function $f(x) = \sin x$ and the transformed function $g(x) = 2\sin\bigl(3(x - \tfrac{\pi}{3})\bigr) + 1$ at $5$ key points over one new period:

| $x$ | $0$ | $\tfrac{\pi}{6}$ | $\tfrac{\pi}{3}$ | $\tfrac{\pi}{2}$ | $\tfrac{2\pi}{3}$ |
|---|---|---|---|---|---|
| $u = 3(x - \tfrac{\pi}{3})$ | $-\pi$ | $-\tfrac{\pi}{2}$ | $0$ | $\tfrac{\pi}{2}$ | $\pi$ |
| $\sin u$ | $0$ | $-1$ | $0$ | $1$ | $0$ |
| $g(x) = 2\sin u + 1$ | $1$ | $-1$ | $1$ | $3$ | $1$ |

Answer the following $4$ discovery questions using the table above and the interactive tool below:
1. At $x = \tfrac{\pi}{3}$, the phase $u$ equals $0$. Which transformation of the origin $(0, 0)$ on $y = \sin x$ does this correspond to?
2. What is the distance between the minimum ($x = \tfrac{\pi}{6}$) and the maximum ($x = \tfrac{\pi}{2}$), and how does it relate to the factor $b = 3$?
3. If someone misreads $y = 2\sin(3x - \pi) + 1$ and shifts right by $\pi$ instead of $\pi/3$, where is the mistake?
4. For $h(x) = 2\sin(3x) + 1$, is the graph still symmetric about the origin?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. The point $(0, 0)$ of $\sin x$ has been shifted right by $\tfrac{\pi}{3}$ and up by $1$ to become $(\tfrac{\pi}{3}, 1)$.
2. The distance is $\tfrac{\pi}{2} - \tfrac{\pi}{6} = \tfrac{\pi}{3}$ (half the new period $T = \tfrac{2\pi}{3}$), which is exactly half the base period $\pi$ divided by $b = 3$.
3. Because $3x - \pi = 3(x - \tfrac{\pi}{3})$, the true horizontal shift must be read after factoring out $b = 3$.
4. No: $h(0) = 1 \ne 0$. Shifting up by $1$ unit breaks odd symmetry (the graph is now symmetric about $(0, 1)$ instead of $(0, 0)$).

</details>
</div>

{% include interactive-frame.html path="interactives/chapter00/graph-transform-en.html" title="Graph transformations" description="Drag a, b, c, d in y = a·f(bx + c) + d and compare with the original graph." height="700px" %}

{% include reel.html src="graph-transform.mp4" caption="Graph transformations y = a·f(b(x − c)) + d: knobs a, b, c, d shift and stretch the sine graph, then function composition through two machines in a row; the same four knobs on the parabola y = a(x − c)² + d (vertex moves to (c, d)), |sin x| folding the negative part up, the two mirrors −f(x) and f(−x) with eˣ, and reading a, b, c, d back off the graph of y = 1.5 sin(2(x − π/4)) − 0.5 (silent video, about 3 minutes 8 seconds)." %}

## 6. Applications

Functions, inverse functions, and graph transformations form the direct modeling language of the natural sciences and economics.

### Group A – Natural sciences and periodic modeling

- **Daily temperature (opening problem):** Model $T(t)=A\sin(\omega t+\varphi)+B$ with $t$ in hours, minimum $22^\circ\text{C}$ at $4$:00, and maximum $34^\circ\text{C}$ at $16$:00:
  - $B=\tfrac{34+22}{2}=28$ (mean temperature, vertical shift), $A=\tfrac{34-22}{2}=6$ (amplitude, vertical stretch).
  - Period $24$ hours: $\omega=\tfrac{2\pi}{24}=\tfrac{\pi}{12}$ (horizontal compression).
  - Maximum at $t=16$: $\tfrac{\pi}{12}\cdot 16+\varphi=\tfrac{\pi}{2}$, so $\varphi=\tfrac{\pi}{2}-\tfrac{4\pi}{3}=-\tfrac{5\pi}{6}$ (phase shift).
  - The full formula is $T(t) = 6\sin\bigl(\tfrac{\pi}{12}t - \tfrac{5\pi}{6}\bigr) + 28$. Check the minimum: at $t=4$, $\tfrac{\pi}{12}\cdot 4-\tfrac{5\pi}{6}=-\tfrac{\pi}{2}$, $\sin(-\tfrac{\pi}{2})=-1 \implies T(4)=22$. This function is *not injective* on $[0, 24]$, which is why $31^\circ\text{C}$ occurs twice in the day (at $12\text{h}$ and $20\text{h}$).

### Group B – Economics and data normalization

- **Demand and inverse demand functions:** Quantity demanded as a function of price $p$ (thousand VND) is $Q(p)=1000-20p$, which is strictly decreasing and hence invertible. A seller usually needs the reverse: what price sells $Q$ units? That is the inverse function $p(Q)=50-\tfrac{Q}{20}$. To sell $600$ units, set $p=20$ (thousand VND).
- **Feature scaling:** In machine learning, to map a feature $x \in [x_{\min}, x_{\max}]$ onto $[0, 1]$, we apply the linear transformation $z(x) = \dfrac{x - x_{\min}}{x_{\max} - x_{\min}}$—which is literally a horizontal shift and a scaling of the graph.

## 7. Exercises and extensions

The exercises are organized across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory & Extension, followed by Demidovich-style synthesis problems.

**Tier 1 – Computational.**

1. Find the domain of $f(x)=\ln(x^2-9)$.
2. With $f(x)=\sqrt x$ and $g(x)=x^2-1$, compute $(f\circ g)(3)$ and $(g\circ f)(3)$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $x^2-9>0\iff x<-3$ or $x>3$.
2. $(f\circ g)(3)=\sqrt8=2\sqrt2$; $(g\circ f)(3)=3-1=2$.

</details>

**Tier 2 – Conceptual.**

3. Find the inverse of $f(x)=e^{2x}+1$ and its domain.
4. Which transformations carry $y=\lvert x\rvert$ to $y=-\lvert x+2\rvert+3$? Where is the vertex?
{: start="3"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

3. $y-1=e^{2x}$, $x=\tfrac12\ln(y-1)$. Thus $f^{-1}(x)=\tfrac12\ln(x-1)$ with domain $x>1$.
4. Shift left $2$, reflect across the $x$-axis, shift up $3$. Vertex $(-2,3)$, which is the highest point.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Prove: if $f$ and $g$ are both strictly increasing, then $f\circ g$ is strictly increasing. What if $f$ is strictly increasing and $g$ is strictly decreasing?
6. Prove that every function $f$ defined on $\mathbb{R}$ can be written as the sum of an even function and an odd function.
{: start="5"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

5. $x_1<x_2\Rightarrow g(x_1)<g(x_2)\Rightarrow f(g(x_1))<f(g(x_2))$. If $g$ is strictly decreasing, $f\circ g$ is strictly decreasing.
6. $f(x)=\dfrac{f(x)+f(-x)}2+\dfrac{f(x)-f(-x)}2$. The first term is even, and the second term is odd.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Strategic choice)* When transforming $y = f(x)$ into $y = f(2x - 4)$, do the following two descriptions give the same result or different results?
   - Method A: Shift right by $4$ units, then compress horizontally by factor $2$.
   - Method B: Compress horizontally by factor $2$, then shift right by $4$ units.
   Explain and identify which method is correct.
8. *(Critical thinking)* A student claims: "The function $f(x) = x^3 - x$ is continuous on $\mathbb{R}$ and tends to $\pm\infty$ at the two ends, so it must have an inverse on all of $\mathbb{R}$." Is this claim true or false? Why?
{: start="7"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

7. Different! Method A is correct: set $g(x) = f(x - 4)$ (shift right $4$), then replace $x$ by $2x$ to get $g(2x) = f(2x - 4)$ (horizontal compression by $2$, moving $x=4$ to $x=2$). Method B forms $h(x) = f(2x)$ first and then shifts right $4$, giving $h(x - 4) = f(2(x - 4)) = f(2x - 8)$, which is in the wrong place. If you compress horizontally first, you must shift right by only $2$ (since $2x - 4 = 2(x - 2)$).
8. False. $f(0) = f(1) = f(-1) = 0$, so the horizontal line $y = 0$ cuts the graph at $3$ points: $f$ is not injective on $\mathbb{R}$ and therefore has no global inverse on $\mathbb{R}$ (it only has inverses when restricted to intervals of monotonicity).
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(Further reading — Self-inverse functions)* The function $f(x) = \dfrac{1}{x}$ ($x \ne 0$) satisfies $f(f(x)) = x$, meaning its graph is symmetric to itself across $y = x$. Find the general condition on linear fractional functions $f(x) = \dfrac{ax + b}{cx + d}$ ($ad - bc \ne 0$) such that $f^{-1}(x) = f(x)$ (an *involution*).
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. Solving $y = \dfrac{ax+b}{cx+d}$ for $x$ gives $f^{-1}(y) = \dfrac{-dy + b}{cy - a}$. For $f^{-1}(x) = f(x)$ to hold for all $x$ in the domain, we need $a = -d$, i.e., $a + d = 0$ (the trace of the coefficient matrix is $0$, e.g., $f(x) = \dfrac{x+1}{x-1}$).
{: start="9"}

</details>

**Synthesis level (Demidovich style).**

10. Find the domain of $f(x) = \sqrt{\ln\dfrac{x - 1}{2 - x}}$.
11. Find the range of $f(x) = \dfrac{2x}{1 + x^2}$.
12. Prove that $f(x) = \dfrac{x}{1 + \lvert x\rvert}$ is a bijection from $\mathbb{R}$ onto $(-1, 1)$ and find its inverse $f^{-1}(y)$.
13. Let $f(x) = \dfrac{x - 1}{x + 1}$ ($x \ne -1$). Compute $f(f(x))$ and deduce $f^{(2026)}(x)$ (the $2026$-fold composition).
14. Determine whether each function is even or odd: (a) $f(x) = \ln\left(x + \sqrt{x^2 + 1}\right)$; (b) $g(x) = \dfrac{e^x - 1}{e^x + 1}$.
15. Let $f(x) = x^2 - 4x + 5$ on $[2, +\infty)$. Prove that $f$ is invertible on $[2, +\infty)$, find $f^{-1}(x)$, and describe the graph transformations from $y = \sqrt{x}$ to $y = f^{-1}(x)$.
{: start="10"}

<details markdown="1">
<summary>Answers & Hints</summary>

10. We require $\dfrac{x-1}{2-x} \ge 1 \iff \dfrac{2x-3}{2-x} \ge 0 \iff x \in \left[\tfrac{3}{2},\, 2\right)$.
11. For all $x \in \mathbb{R}$, $1 + x^2 \ge 2\lvert x\rvert$, so $\lvert f(x)\rvert \le 1$, with equality attained at $x = \pm 1$. Range: $[-1, 1]$.
12. For $y \in [0, 1)$, solving $\tfrac{x}{1+x} = y$ gives $x = \tfrac{y}{1-y} \ge 0$; for $y \in (-1, 0)$, solving $\tfrac{x}{1-x} = y$ gives $x = \tfrac{y}{1+y} < 0$. Combined: $f^{-1}(y) = \dfrac{y}{1 - \lvert y\rvert}$.
13. $f(f(x)) = -\dfrac{1}{x}$, $f^{(3)}(x) = \dfrac{x+1}{1-x}$, $f^{(4)}(x) = x$. Since $2026 = 4\cdot 506 + 2$, $f^{(2026)}(x) = f(f(x)) = -\dfrac{1}{x}$ ($x \ne 0, \pm 1$).
14. (a) $f(-x) + f(x) = \ln\big((\sqrt{x^2+1}-x)(\sqrt{x^2+1}+x)\big) = \ln 1 = 0$, so $f$ is odd. (b) $g(-x) = \dfrac{e^{-x}-1}{e^{-x}+1} = \dfrac{1-e^x}{1+e^x} = -g(x)$, so $g$ is odd.
15. $f(x) = (x-2)^2 + 1$ is strictly increasing on $[2, +\infty)$ with range $[1, +\infty)$, hence invertible; $f^{-1}(x) = 2 + \sqrt{x-1}$ ($x \ge 1$). Its graph is obtained by shifting $y = \sqrt{x}$ right by $1$ and up by $2$.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Functions & line tests:** A curve is the graph of a function if every vertical line meets it at most once; a function is invertible if every horizontal line meets its graph at most once (injective).
- **Composition:** $(f\circ g)(x)=f(g(x))$; order matters and in general $f\circ g\ne g\circ f$.
- **Inverse functions:** Every strictly monotone function has an inverse; the graph of $f^{-1}$ is the reflection of the graph of $f$ across $y=x$ (note $f^{-1}(x) \ne 1/f(x)$).
- **Graph transformations:** $y=a\,f(b(x-h))+d$ corresponds to horizontal compression by $b$, shifting right by $h$, vertical stretch by $a$, and shifting up by $d$.
</div>
