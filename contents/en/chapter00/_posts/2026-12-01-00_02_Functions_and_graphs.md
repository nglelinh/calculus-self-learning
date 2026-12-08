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

- find the domain and range of a function given by a formula;
- form compositions $f\circ g$ and see that in general $f\circ g\ne g\circ f$;
- decide whether a function has an inverse and find a formula for it;
- sketch $y=a\,f(bx+c)+d$ quickly from the graph of $y=f(x)$.

</div>

## Why this lesson

On a sunny day in Ho Chi Minh City the outdoor temperature runs from about 22°C at 4 a.m. to 34°C at 4 p.m. The graph looks like a sine curve shifted up, stretched and moved to the right. To write a formula you need to know what each parameter in $a\sin(bx+c)+d$ does to the graph. The end of the lesson solves this problem.

## Functions, domain, range

<div class="textbook-definition" markdown="1">
**Definition 1 (Function).** A *function* $f$ from a set $D\subset\mathbb{R}$ to $\mathbb{R}$ is a rule assigning to each $x\in D$ exactly one number $f(x)$. $D$ is the *domain*. The set $f(D)=\lbrace f(x)\mid x\in D\rbrace $ is the *range*. The *graph* of $f$ is the set of points $\lbrace (x,f(x))\mid x\in D\rbrace $ in the plane.
</div>

When a function is given only by a formula, its domain is the set of $x$ for which the formula makes sense: denominators nonzero, even roots of nonnegative numbers, logarithms of positive numbers.

Vertical line test: a curve is the graph of a function exactly when every vertical line meets it at most once. The circle $x^2+y^2=1$ is not the graph of a function $y=f(x)$, since the line $x=0$ meets it twice.

<div class="textbook-example" markdown="1">
**Example 1.** Find the domain of $f(x)=\dfrac{\sqrt{4-x^2}}{x-1}$.

- Root: $4-x^2\ge0\iff -2\le x\le 2$.
- Denominator: $x\ne1$.

Domain $D=[-2,1)\cup(1,2]$.

The range of $g(x)=\sqrt{4-x^2}$ on $[-2,2]$ is $[0,2]$: maximum 2 at $x=0$, minimum 0 at $x=\pm2$, and the graph is the upper half of the circle of radius 2.
</div>

## Composition

<div class="textbook-definition" markdown="1">
**Definition 2 (Composition).** Let $g:D\to\mathbb{R}$ and let $f$ be defined on a set containing $g(D)$. The *composition* $f\circ g$ is $(f\circ g)(x)=f(g(x))$, $x\in D$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** With $f(x)=x^2$, $g(x)=x+3$:

$$(f\circ g)(x)=(x+3)^2,\qquad (g\circ f)(x)=x^2+3 .$$

At $x=1$: $(f\circ g)(1)=16$, $(g\circ f)(1)=4$. Order matters.

Conversely, $h(x)=\sqrt{1+\sin x}$ is a composition of three functions: $x\mapsto\sin x$, then $u\mapsto1+u$, then $v\mapsto\sqrt v$. Breaking a function into simple links like this is the first step of the chain rule in chapter 2.
</div>

## Inverse functions

<div class="textbook-definition" markdown="1">
**Definition 3 (Injective function, inverse).** $f:D\to\mathbb{R}$ is *injective* (one-to-one) if $x_1\ne x_2$ implies $f(x_1)\ne f(x_2)$. Then each $y$ in the range $f(D)$ has exactly one $x\in D$ with $f(x)=y$; set $f^{-1}(y)=x$. The function $f^{-1}:f(D)\to D$ is the *inverse* of $f$, and

$$f^{-1}(f(x))=x\ \ (x\in D),\qquad f(f^{-1}(y))=y\ \ (y\in f(D)).$$

</div>

<div class="textbook-lemma" markdown="1">
**Lemma 1.** A strictly increasing (or strictly decreasing) function on $D$ is injective, hence has an inverse.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $f$ be strictly increasing and $x_1\ne x_2$, say $x_1<x_2$. Then $f(x_1)<f(x_2)$, so $f(x_1)\ne f(x_2)$. The decreasing case is the same.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Graph of the inverse).** The graph of $f^{-1}$ is the mirror image of the graph of $f$ in the line $y=x$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $(a,b)$ is on the graph of $f$ iff $b=f(a)$ iff $a=f^{-1}(b)$, i.e. iff $(b,a)$ is on the graph of $f^{-1}$. Swapping coordinates $(a,b)\mapsto(b,a)$ is exactly reflection in $y=x$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** Find the inverse of $f(x)=\dfrac{2x+1}{x-3}$, $x\ne3$.

Set $y=\dfrac{2x+1}{x-3}$ and solve for $x$: $y(x-3)=2x+1\iff x(y-2)=3y+1$. For $y\ne2$: $x=\dfrac{3y+1}{y-2}$. The value $y=2$ is never taken (it would give $0=7$), so the range of $f$ is $\mathbb{R}\setminus\lbrace 2\rbrace $ and

$$f^{-1}(x)=\frac{3x+1}{x-2},\qquad x\ne2 .$$

Check: $f(4)=9$ and $f^{-1}(9)=\dfrac{28}{7}=4$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Caution.** $f^{-1}(x)$ is the value of the inverse function, not $\dfrac{1}{f(x)}$. For $f(x)=x^3$, $f^{-1}(8)=2$ while $\dfrac1{f(8)}=\dfrac1{512}$.
</div>

## Transforming graphs

From the graph of $y=f(x)$ you get the graph of $y=a\,f(bx+c)+d$ in simple steps. Write $bx+c=b\left(x+\tfrac cb\right)$ with $b>0$:

| Change | Effect on the graph |
|---|---|
| $f(x)+d$ | shift up by $d$ (down if $d<0$) |
| $f(x-h)$ | shift right by $h$ (left if $h<0$) |
| $a\,f(x)$, $a>0$ | vertical stretch by factor $a$ |
| $-f(x)$ | flip in the $x$-axis |
| $f(bx)$, $b>0$ | horizontal compression by factor $b$ (period divided by $b$) |
| $f(-x)$ | flip in the $y$-axis |

Why "$f(x-h)$ shifts right": the value $f$ takes at $x_0$ is taken by the new function at $x_0+h$, since $(x_0+h)-h=x_0$.

<div class="textbook-example" markdown="1">
**Example 4.** Describe the graph of $y=2\sin(3x-\pi)+1$.

Write $3x-\pi=3\left(x-\tfrac\pi3\right)$. Starting from $y=\sin x$:

1. compress horizontally by 3: period $2\pi/3$;
2. shift right by $\pi/3$;
3. stretch vertically by 2: amplitude 2;
4. shift up by 1.

Range $[-1,3]$. The maximum 3 occurs when $3x-\pi=\tfrac\pi2+2k\pi$, i.e. $x=\tfrac\pi2+\tfrac{2k\pi}3$. Check at $x=\tfrac\pi2$: $2\sin\left(\tfrac{\pi}{2}\right)+1=3$.
</div>

## Interactive

{% include interactive-frame.html path="interactives/chapter00/graph-transform-en.html" title="Graph transformations" description="Drag a, b, c, d in y = a·f(bx + c) + d and compare with the original graph." height="700px" %}

## Short video

{% include reel.html src="graph-transform.mp4" caption="Graph transformations y = a·f(b(x − c)) + d: knobs a, b, c, d shift and stretch the sine graph, then function composition through two machines in a row; the same four knobs on the parabola y = a(x − c)² + d (vertex moves to (c, d)), |sin x| folding the negative part up, the two mirrors −f(x) and f(−x) with eˣ, and reading a, b, c, d back off the graph of y = 1.5 sin(2(x − π/4)) − 0.5 (silent video, about 3 minutes 8 seconds)." %}

## Applications

**Daily temperature.** Model $T(t)=A\sin(\omega t+\varphi)+B$ with $t$ in hours, minimum 22°C at 4:00, maximum 34°C at 16:00.

- $B=\tfrac{34+22}{2}=28$, $A=\tfrac{34-22}2=6$.
- Period 24 hours: $\omega=\tfrac{2\pi}{24}=\tfrac{\pi}{12}$.
- Maximum at $t=16$: $\tfrac{\pi}{12}\cdot16+\varphi=\tfrac\pi2$, so $\varphi=\tfrac\pi2-\tfrac{4\pi}3=-\tfrac{5\pi}6$.

Check the minimum: $\tfrac{\pi}{12}\cdot 4-\tfrac{5\pi}6=-\tfrac\pi2$, $\sin(-\tfrac\pi2)=-1$, $T(4)=22$. Correct.

**Economics: demand and inverse demand.** Quantity demanded at price $p$ (thousand VND) is $Q(p)=1000-20p$. A seller usually needs the reverse: what price sells $Q$ units? That is the inverse $p(Q)=50-\tfrac{Q}{20}$. To sell 600 units, set $p=20$.

## Exercises

**Basic.**

1. Find the domain of $f(x)=\ln(x^2-9)$.
2. With $f(x)=\sqrt x$, $g(x)=x^2-1$, compute $(f\circ g)(3)$ and $(g\circ f)(3)$.

<details markdown="1">
<summary>Answers</summary>

1. $x^2-9>0\iff x<-3$ or $x>3$.
2. $(f\circ g)(3)=\sqrt8=2\sqrt2$; $(g\circ f)(3)=3-1=2$.

</details>

**Intermediate.**

3. Find the inverse of $f(x)=e^{2x}+1$ and its domain.
4. Which transformations take $y=\lvert x\rvert$ to $y=-\lvert x+2\rvert+3$? Where is the vertex?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $y-1=e^{2x}$, $x=\tfrac12\ln(y-1)$. So $f^{-1}(x)=\tfrac12\ln(x-1)$ for $x>1$.
4. Shift left 2, flip in the $x$-axis, shift up 3. Vertex $(-2,3)$, the highest point.
{: start="3"}

</details>

**Advanced.**

5. Prove: if $f$ and $g$ are strictly increasing then so is $f\circ g$. What if $f$ is increasing and $g$ decreasing?
6. Prove that every function $f$ defined on $\mathbb{R}$ is the sum of an even function and an odd function.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $x_1<x_2\Rightarrow g(x_1)<g(x_2)\Rightarrow f(g(x_1))<f(g(x_2))$. If $g$ is strictly decreasing, $f\circ g$ is strictly decreasing.
6. $f(x)=\dfrac{f(x)+f(-x)}2+\dfrac{f(x)-f(-x)}2$. The first term is even, the second odd.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Find the domain of $f(x) = \sqrt{\ln\dfrac{x - 1}{2 - x}}$.
8. Find the range of $f(x) = \dfrac{2x}{1 + x^2}$.
9. Prove that $f(x) = \dfrac{x}{1 + \lvert x\rvert}$ is a bijection from $\mathbb{R}$ onto $(-1, 1)$ and find its inverse $f^{-1}(y)$.
10. Let $f(x) = \dfrac{x - 1}{x + 1}$ ($x \ne -1$). Compute $f(f(x))$ and deduce $f^{(2026)}(x)$ (the $2026$-fold composition).
11. Determine whether each function is even or odd: (a) $f(x) = \ln\left(x + \sqrt{x^2 + 1}\right)$; (b) $g(x) = \dfrac{e^x - 1}{e^x + 1}$.
12. Let $f(x) = x^2 - 4x + 5$ on $[2, +\infty)$. Prove that $f$ is invertible on $[2, +\infty)$, find $f^{-1}(x)$, and describe the graph transformations from $y = \sqrt{x}$ to $y = f^{-1}(x)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. We require $\dfrac{x-1}{2-x} \ge 1 \iff \dfrac{2x-3}{2-x} \ge 0 \iff x \in \left[\tfrac{3}{2},\, 2\right)$.
8. For all $x \in \mathbb{R}$, $1 + x^2 \ge 2\lvert x\rvert$, so $\lvert f(x)\rvert \le 1$, with equality at $x = \pm 1$. Range: $[-1, 1]$.
9. For $y \in [0, 1)$, solving $\tfrac{x}{1+x} = y$ gives $x = \tfrac{y}{1-y} \ge 0$; for $y \in (-1, 0)$, solving $\tfrac{x}{1-x} = y$ gives $x = \tfrac{y}{1+y} < 0$. Combined: $f^{-1}(y) = \dfrac{y}{1 - \lvert y\rvert}$.
10. $f(f(x)) = -\dfrac{1}{x}$, $f^{(3)}(x) = \dfrac{x+1}{1-x}$, $f^{(4)}(x) = x$. Since $2026 = 4\cdot 506 + 2$, $f^{(2026)}(x) = f(f(x)) = -\dfrac{1}{x}$ ($x \ne 0, \pm 1$).
11. (a) $f(-x) + f(x) = \ln\big((\sqrt{x^2+1}-x)(\sqrt{x^2+1}+x)\big) = \ln 1 = 0$, so $f$ is odd. (b) $g(-x) = \dfrac{e^{-x}-1}{e^{-x}+1} = \dfrac{1-e^x}{1+e^x} = -g(x)$, so $g$ is odd.
12. $f(x) = (x-2)^2 + 1$ is strictly increasing on $[2, +\infty)$ with range $[1, +\infty)$, hence invertible; $f^{-1}(x) = 2 + \sqrt{x-1}$ ($x \ge 1$). Its graph is obtained by shifting $y = \sqrt{x}$ right by $1$ and up by $2$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Domain: the $x$ where the formula makes sense. Range: the set of values $f(x)$.
- $(f\circ g)(x)=f(g(x))$; in general $f\circ g\ne g\circ f$.
- Injective functions (e.g. strictly monotone ones) have inverses; the graph of $f^{-1}$ is the reflection of the graph of $f$ in $y=x$.
- $y=a\,f(b(x-h))+d$: compress horizontally by $b$, shift right $h$, stretch vertically by $a$, shift up $d$.
</div>
