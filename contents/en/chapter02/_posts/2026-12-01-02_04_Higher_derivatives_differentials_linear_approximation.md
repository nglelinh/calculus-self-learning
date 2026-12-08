---
layout: post
title: "Higher derivatives, differentials and linear approximation"
chapter: '02'
order: 4
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Second and n-th derivatives, the Leibniz formula, the differential dy = f'(x)dx, the approximation f(a + h) ≈ f(a) + f'(a)h, and estimating measurement errors."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute second and $n$-th derivatives of common functions and use the Leibniz formula for products;
- state and prove: $f$ is differentiable at $a$ iff $f(a+h)=f(a)+Ah+o(h)$;
- use linear approximation to estimate values and their errors;
- use differentials to propagate measurement errors in physics.

</div>

## Why this lesson

A sphere's radius is measured as $r=10$ cm with error $\pm0.05$ cm. How wrong can the volume $V=\tfrac43\pi r^3\approx4189$ cm³ be? You could compute $V(10.05)-V(10)$, but with a more complicated formula and several measured quantities that is impractical. The differential answers in one line: $dV=4\pi r^2\,dr\approx62.8$ cm³, about $1.5\%$.

## Higher derivatives

<div class="textbook-definition" markdown="1">
**Definition 1.** If $f\'$ is differentiable, its derivative is the *second derivative* $f\'\'=(f\')\'$. In general $f^{(n)}=(f^{(n-1)})\'$. Leibniz notation: $\dfrac{d^ny}{dx^n}$.
</div>

In physics $s\'\'$ is acceleration. In geometry (chapter 3) the sign of $f\'\'$ tells whether the graph is convex or concave.

<div class="textbook-example" markdown="1">
**Example 1.**

- $(\sin x)^{(n)}=\sin\left(x+\tfrac{n\pi}2\right)$: each derivative shifts the graph left by $\tfrac\pi2$. Check $n=1$: $\sin(x+\tfrac\pi2)=\cos x$.
- $\left(\dfrac1{1+x}\right)^{(n)}=\dfrac{(-1)^nn!}{(1+x)^{n+1}}$. Check $n=2$: $\left(-\tfrac1{(1+x)^2}\right)\'=\tfrac{2}{(1+x)^3}$.
- $(e^{ax})^{(n)}=a^ne^{ax}$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Leibniz formula).** If $u,v$ have derivatives up to order $n$ then

$$(uv)^{(n)}=\sum_{k=0}^n\binom nk u^{(k)}v^{(n-k)} .$$

</div>

The proof is by induction on $n$, like the binomial theorem, using $\binom nk+\binom n{k-1}=\binom{n+1}k$.

<div class="textbook-example" markdown="1">
**Example 2.** Compute $(x^2e^x)^{(10)}$. With $u=x^2$ only three derivatives are nonzero: $u=x^2$, $u\'=2x$, $u\'\'=2$. So

$$(x^2e^x)^{(10)}=x^2e^x+10\cdot2x\,e^x+45\cdot2\,e^x=(x^2+20x+90)e^x .$$

</div>

## Linear approximation and differentials

<div class="textbook-theorem" markdown="1">
**Theorem 2.** $f$ is differentiable at $a$ if and only if there is a number $A$ with

$$f(a+h)=f(a)+Ah+o(h)\quad(h\to0),$$

and then $A=f\'(a)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** If $f$ is differentiable, let $r(h)=f(a+h)-f(a)-f\'(a)h$. Then $\dfrac{r(h)}h=\dfrac{f(a+h)-f(a)}h-f\'(a)\to0$, i.e. $r(h)=o(h)$. Conversely, if $f(a+h)=f(a)+Ah+r(h)$ with $r(h)/h\to0$, then $\dfrac{f(a+h)-f(a)}h=A+\dfrac{r(h)}h\to A$, so $f\'(a)=A$.
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Differential, linear approximation).** The *differential* of $f$ at $x$ for an increment $dx$ is $dy=f\'(x)\,dx$. The function $L(x)=f(a)+f\'(a)(x-a)$ is the *linear approximation* of $f$ at $a$; its graph is the tangent line.
</div>

Theorem 2 says: the true increment $\Delta y=f(a+h)-f(a)$ and the differential $dy=f\'(a)h$ differ by an infinitesimal of higher order than $h$. Chapter 8 gives the error explicitly: if $f\'\'$ exists, the error is about $\tfrac12f\'\'(\xi)h^2$.

<div class="textbook-example" markdown="1">
**Example 3.** Estimate $\sqrt{4.1}$.

$f(x)=\sqrt x$, $a=4$, $h=0.1$, $f\'(4)=\tfrac14$. So $\sqrt{4.1}\approx2+\tfrac{0.1}4=2.025$. The true value is $2.024846$, error $0.000154$. Predicted error: $\tfrac12\lvert f\'\'(4)\rvert h^2=\tfrac12\cdot\tfrac1{32}\cdot0.01\approx0.000156$, a close match.
</div>

<div class="textbook-example" markdown="1">
**Example 4.** Estimate $\sin31^\circ$.

$31^\circ=\tfrac\pi6+\tfrac{\pi}{180}$. With $f=\sin$, $a=\tfrac\pi6$, $h=\tfrac\pi{180}\approx0.017453$: $\sin31^\circ\approx\tfrac12+\tfrac{\sqrt3}2\cdot0.017453\approx0.51511$. True value $0.51504$.
</div>

## Applications

**Physics: error propagation.** For $V=\tfrac43\pi r^3$: $dV=4\pi r^2dr=4\pi\cdot100\cdot0.05\approx62.8$ cm³. Relative error $\dfrac{dV}V=3\dfrac{dr}r=3\cdot0.5\%=1.5\%$. General rule: for $y=Cx^n$ the relative error of $y$ is $\lvert n\rvert$ times that of $x$. When measuring $g$ with a pendulum, $g=\tfrac{4\pi^2L}{T^2}$, so a 1% error in the period $T$ gives a 2% error in $g$: measure $T$ more carefully than $L$.

**Machine learning: why gradient descent goes down.** By linear approximation, $f(x-\eta f\'(x))\approx f(x)-\eta f\'(x)^2$. If $f\'(x)\ne0$ and $\eta>0$ is small enough, the right side is below $f(x)$: each step lowers the loss. "Small enough" ensures the neglected $o(h)$ term does not dominate, exactly as in the counterexample $\eta=1.5$ of lesson 00_04.

## Exercises

**Basic.**

1. Find $f\'\'$ for $f(x)=x\ln x$ and $f(x)=e^{-x^2}$.
2. Estimate $\sqrt[3]{8.06}$ and $\ln(1.02)$.

<details markdown="1">
<summary>Answers</summary>

1. $\tfrac1x$; $(4x^2-2)e^{-x^2}$.
2. $2+\tfrac{0.06}{12}=2.005$; $\ln(1.02)\approx0.02$ (true $0.0198$).

</details>

**Intermediate.**

3. Find a formula for $(\ln x)^{(n)}$.
4. A cube's edge is measured as 5 cm with error 0.1 mm. Estimate the absolute and relative error of its volume.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\dfrac{(-1)^{n-1}(n-1)!}{x^n}$.
4. $dV=3\cdot25\cdot0.01=0.75$ cm³; relative $3\cdot0.2\%=0.6\%$.
{: start="3"}

</details>

**Advanced.**

5. Use the Leibniz formula to compute $(x^3\sin x)^{(20)}$ at $x=0$.
6. Prove that if $f\'\'$ is continuous near $a$ then $\lim_{h\to0}\dfrac{f(a+h)-2f(a)+f(a-h)}{h^2}=f\'\'(a)$. This formula is used to compute second derivatives numerically.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Only the term $k=3$ is nonzero at $x=0$: $\binom{20}{3}\cdot6\cdot(\sin)^{(17)}(0)=1140\cdot6\cdot\sin\tfrac{17\pi}2=6840$.
6. Apply L'Hôpital's rule (lesson 02_06) twice in $h$, or use Taylor expansion from chapter 8.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Find a formula for the $n$-th derivative of $y = \dfrac{1}{x^2 - 1}$.
8. Find a formula for the $n$-th derivative ($n \ge 1$) of $y = \sin^2 x$.
9. Use Leibniz's formula to find the $n$-th derivative of $y = (x^2 + 1)e^{2x}$.
10. Use differentials to approximate $\tan 46^\circ$ (taking $\pi \approx 3.1416$).
11. The period of a simple pendulum is $T = 2\pi\sqrt{\dfrac{l}{g}}$. If the length $l$ increases by $2\%$ (with $g$ constant), by approximately what percentage does $T$ increase?
12. Let $y = \arcsin x$ ($\lvert x\rvert < 1$). Prove that $(1 - x^2)y\'\' - x y\' = 0$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Split $y = \tfrac{1}{2}\left(\tfrac{1}{x-1} - \tfrac{1}{x+1}\right)$ to get $y^{(n)} = \dfrac{(-1)^n n!}{2}\left(\dfrac{1}{(x - 1)^{n+1}} - \dfrac{1}{(x + 1)^{n+1}}\right)$.
8. Using $\sin^2 x = \tfrac{1 - \cos 2x}{2}$: $y^{(n)} = -2^{n-1}\cos\left(2x + \dfrac{n\pi}{2}\right)$.
9. $y^{(n)} = (x^2+1)2^n e^{2x} + n(2x)2^{n-1}e^{2x} + \tfrac{n(n-1)}{2}\cdot 2\cdot 2^{n-2}e^{2x} = 2^{n-2}(4x^2 + 4nx + n^2 - n + 4)e^{2x}$.
10. Set $x_0 = \tfrac{\pi}{4}$, $\Delta x = \tfrac{\pi}{180}$. Since $(\tan x)\'|_{x_0} = 2$, $\tan 46^\circ \approx 1 + 2\cdot\tfrac{\pi}{180} \approx 1.0349$.
11. Taking the logarithmic differential: $\dfrac{dT}{T} = \dfrac{1}{2}\dfrac{dl}{l} = \dfrac{1}{2}\cdot 2\% = 1\%$.
12. $y\' = (1-x^2)^{-1/2}$ and $y\'\' = x(1-x^2)^{-3/2}$; multiplying $y\'\'$ by $(1-x^2)$ gives $x(1-x^2)^{-1/2} = xy\'$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $f\'\'=(f\')\'$; $(\sin x)^{(n)}=\sin(x+\tfrac{n\pi}2)$; the Leibniz formula for $(uv)^{(n)}$.
- Differentiable at $a$ iff $f(a+h)=f(a)+f\'(a)h+o(h)$.
- Differential $dy=f\'(x)dx$; approximation $f(a+h)\approx f(a)+f\'(a)h$, error about $\tfrac12f\'\'h^2$.
- For $y=Cx^n$: the relative error of $y$ is $\lvert n\rvert$ times the relative error of $x$.
</div>
