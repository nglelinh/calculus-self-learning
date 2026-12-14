---
layout: post
title: "The Gaussian integral and the Gamma function"
chapter: '05'
order: 6
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The Gamma function extends the factorial, Γ(s+1) = sΓ(s), the Gaussian integral ∫e^{-x²}dx = √π, and normalising the normal distribution."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- explain the intuitive connection between the Gamma function (extending the factorial) and the Gaussian integral (circular symmetry in the plane);
- define the Gamma function and prove that it converges for every $s>0$;
- prove $\Gamma(s+1)=s\Gamma(s)$ and deduce $\Gamma(n)=(n-1)!$;
- use the Gaussian integral $\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt{\pi}$ (proved in Chapter 13) to evaluate $\Gamma(\tfrac{1}{2})$ and normalise the normal distribution;
- reduce integrals of the form $\int_0^\infty x^n e^{-ax}\,dx$ and $\int_0^\infty x^n e^{-x^2}\,dx$ to the Gamma function.

</div>

## 1. Opening problem: Two mysteries from the normal distribution and factorials

Two seemingly unrelated problems meet at the same point at the end of our study of improper integrals:
1. **The mystery of $\sqrt{2\pi}$:** The probability density of the standard normal distribution is $p(x) = \dfrac{1}{\sqrt{2\pi}}e^{-x^2/2}$. We already saw in Lesson 04_04 that $e^{-x^2/2}$ **has no elementary antiderivative**. How, then, do we know with certainty that the total area under the bell curve $\int_{-\infty}^\infty e^{-x^2/2}\,dx$ equals $\sqrt{2\pi}$?
2. **The mystery of "half-integer factorials":** The factorial $n! = 1\cdot 2\cdots n$ is defined only for positive integers. Yet statistics and physics—in $\chi^2$ distributions and the volume of a $d$-dimensional ball—require values like "$(\tfrac{1}{2})!$" or "$(\tfrac{3}{2})!$".

Both questions lead to the two most important improper integrals in applied analysis: **the Gamma function** and **the Gaussian integral**.

## 2. Intuition: The tug-of-war $x^{s-1}e^{-x}$ and the hidden circle in $e^{-x^2}$

![Gaussian bell curve e^(-x^2)]({{ site.baseurl }}/img/chapter05/05_06_gaussian_gamma.svg)
*The Gaussian curve $e^{-x^2}$ decays rapidly in both tails, enclosing total area $\sqrt{\pi}$.*

1. **The Gamma function as a "smooth bridge" between factorials:**
   Consider the integrand $f_s(x) = x^{s-1} e^{-x}$ on $(0, \infty)$. As $x$ grows, $x^{s-1}$ pulls the curve upward while $e^{-x}$ drives it down to $0$, creating a single hump (peaking at $x = s-1$ when $s > 1$). Integration by parts shows that increasing $s$ by $1$ multiplies the total area by exactly $s$—mirroring $n! = n\cdot (n-1)!$, except now it works continuously for **every** real number $s > 0$.
2. **Why does $\pi$ appear in $\int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt{\pi}$?**
   At first glance, $e^{-x^2}$ has nothing to do with circles. Yet if we form a two-dimensional integral over the entire plane $\mathbb{R}^2$:
   $$I^2 = \left(\int_{-\infty}^\infty e^{-x^2}\,dx\right)\left(\int_{-\infty}^\infty e^{-y^2}\,dy\right) = \iint_{\mathbb{R}^2} e^{-(x^2+y^2)}\,dx\,dy,$$
   we recognise that $x^2+y^2 = r^2$ depends only on the **radius $r$**! The level curves of this 2D exponential are **concentric circles**—integrating over the angle $\theta \in [0, 2\pi]$ produces the factor $\pi$, and taking the square root gives $\sqrt{\pi}$.

## 3. Discovering the pattern through a table of values

<div class="textbook-example" markdown="1">
**Exploratory experiment.** Examine the table of values for the Gamma function $\Gamma(s) = \int_0^\infty x^{s-1}e^{-x}\,dx$ and the Gaussian moment family $\int_0^\infty x^n e^{-x^2}\,dx$:

| $s$ | $\Gamma(s)$ | Approximate value | $n$ | $\int_0^\infty x^n e^{-x^2}\,dx$ |
|---|---|---|---|---|
| $1/2$ | $\sqrt{\pi}$ | $1.7725$ | $0$ | $\dfrac{\sqrt{\pi}}{2} \approx 0.8862$ |
| $1$ | $0! = 1$ | $1.0000$ | $1$ | $\dfrac{1}{2} = 0.5000$ |
| $3/2$ | $\dfrac{1}{2}\sqrt{\pi}$ | $0.8862$ | $2$ | $\dfrac{\sqrt{\pi}}{4} \approx 0.4431$ |
| $2$ | $1! = 1$ | $1.0000$ | $3$ | $\dfrac{1}{2} = 0.5000$ |
| $5/2$ | $\dfrac{3}{4}\sqrt{\pi}$ | $1.3293$ | $4$ | $\dfrac{3\sqrt{\pi}}{8} \approx 0.6646$ |
| $3$ | $2! = 2$ | $2.0000$ | $5$ | $1$ |

Answer the following $3$ exploratory questions:
1. Why is $\Gamma(1) = \Gamma(2) = 1$ before $\Gamma(s)$ begins to grow rapidly? (That implies $\Gamma(s)$ has a minimum somewhere between $1$ and $2$!)
2. On the right side of the table, which elementary method evaluates $\int_0^\infty x e^{-x^2}\,dx = \frac{1}{2}$ and $\int_0^\infty x^3 e^{-x^2}\,dx = \frac{1}{2}$ (without needing $\sqrt{\pi}$)? Why do odd $n$ give rational numbers whereas even $n$ always involve $\sqrt{\pi}$?
3. From $\Gamma(\frac{1}{2}) = \sqrt{\pi}$ and $\Gamma(s+1) = s\Gamma(s)$, predict the value of $\Gamma(\frac{7}{2})$.

<details markdown="1">
<summary>Exploratory analysis hints</summary>

1. By Rolle's theorem (Lesson 02_05), since $\Gamma(1) = \Gamma(2) = 1$ and $\Gamma$ is differentiable, there must be a local minimum on $(1, 2)$ (in fact at $s \approx 1.4616$, where $\Gamma_{\min} \approx 0.8856$).
2. For odd $n$ ($n=1, 3, 5$), substituting $t = x^2$ ($dt = 2x\,dx$) turns $x^{2k+1}e^{-x^2}\,dx$ into $\frac{1}{2}t^k e^{-t}\,dt$, giving $\frac{1}{2}k!$ (a rational number)! For even $n$, $t = x^2$ gives $\frac{1}{2}\Gamma(k+\frac{1}{2})$, which always carries the factor $\Gamma(\frac{1}{2}) = \sqrt{\pi}$.
3. $\Gamma(\frac{7}{2}) = \frac{5}{2}\Gamma(\frac{5}{2}) = \frac{5}{2}\cdot\frac{3}{4}\sqrt{\pi} = \frac{15}{8}\sqrt{\pi}$.

</details>
</div>

## 4. Formal definitions and theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Gamma function).** For $s>0$, the Gamma function is defined by the improper integral:

$$\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx .$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Domain of convergence of the Gamma function).** The integral $\Gamma(s)$ converges for every $s>0$ (and diverges for $s \le 0$).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Gamma extends the factorial).** $\Gamma(1)=1$ and $\Gamma(s+1)=s\,\Gamma(s)$ for every $s>0$. Consequently, for every positive integer $n$:

$$\Gamma(n)=(n-1)! .$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Gaussian integral).**

$$\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt{\pi},\qquad\int_0^\infty e^{-x^2}\,dx=\frac{\sqrt{\pi}}{2} .$$

</div>

## 5. Proofs and mathematical essence

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Split the integral at $x = 1$: $\Gamma(s) = \int_0^1 x^{s-1}e^{-x}\,dx + \int_1^\infty x^{s-1}e^{-x}\,dx$.
- **On $(0,1]$ (type 2 improper at $0$ when $s < 1$):** $0<x^{s-1}e^{-x}\le x^{s-1}=\dfrac{1}{x^{1-s}}$. Since $s > 0 \iff 1-s<1$, the integral on $(0,1]$ converges by Theorem 1 of Lesson 05_05.
- **On $[1,\infty)$ (type 1 improper):** As $x\to\infty$, $x^{s-1}e^{-x/2}\to 0$ (exponentials beat powers, Lesson 02_06), so there exists a constant $C > 0$ such that $x^{s-1}e^{-x/2}\le C$ for all $x \ge 1$, i.e. $x^{s-1}e^{-x}\le Ce^{-x/2}$. Since $\int_1^\infty Ce^{-x/2}\,dx = 2Ce^{-1/2} < \infty$, the integral on $[1, \infty)$ converges by the comparison test.
</div>

<div class="textbook-proof" markdown="1">
**Proof of Theorem 2.** First, $\Gamma(1)=\int_0^\infty e^{-x}\,dx = \lim_{b\to\infty}(1-e^{-b}) = 1$.

For $s > 0$, integrate by parts with $u=x^s$, $dv=e^{-x}\,dx$ ($du = s x^{s-1}\,dx$, $v = -e^{-x}$) on $[c,b]$, and let $c\to 0^+$, $b\to\infty$:

$$\Gamma(s+1)=\Big[-x^s e^{-x}\Big]_0^\infty+s\int_0^\infty x^{s-1}e^{-x}\,dx=0+s\,\Gamma(s),$$

since $\lim_{b\to\infty} b^s e^{-b}=0$ and $\lim_{c\to 0^+} c^s e^{-c}=0$ (as $s > 0$). By induction for positive integers $n$: $\Gamma(n)=(n-1)\Gamma(n-1)=\dots=(n-1)!\,\Gamma(1) = (n-1)!$.
</div>

**On the proof of Theorem 3 (Gaussian integral):** Convergence of $\int_{-\infty}^\infty e^{-x^2}\,dx$ was proved in Example 2 of Lesson 05_05 (by comparison with $e^{-x}$). Its exact value $\sqrt{\pi}$ is proved rigorously in Chapter 13 by squaring the integral into a double integral over the plane and switching to polar coordinates. Lesson 04_05 also checked it numerically: $\int_0^1 e^{-x^2}\,dx\approx 0.7468$ (via Simpson's rule), and the tail $\int_1^\infty e^{-x^2}\,dx \approx 0.1394$, summing to $0.8862\approx \sqrt{\pi}/2$.

<div class="textbook-example" markdown="1">
**Example 1 (Reducing to Gamma via linear substitution).** For $a>0$, set $t=ax$ ($dx = \frac{dt}{a}$):

$$\int_0^\infty x^n e^{-ax}\,dx=\frac{1}{a^{n+1}}\int_0^\infty t^n e^{-t}\,dt=\frac{\Gamma(n+1)}{a^{n+1}}=\frac{n!}{a^{n+1}} .$$

For instance, $\displaystyle\int_0^\infty x^3 e^{-2x}\,dx=\dfrac{3!}{2^4}=\dfrac{6}{16}=\dfrac{3}{8}$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Evaluating $\Gamma(\tfrac{1}{2})$).** Substitute $x=u^2$, $dx=2u\,du$ ($x: 0\to\infty \implies u: 0\to\infty$):

$$\Gamma\left(\tfrac{1}{2}\right)=\int_0^\infty x^{-1/2}e^{-x}\,dx=\int_0^\infty\frac{1}{u}e^{-u^2}\,2u\,du=2\int_0^\infty e^{-u^2}\,du=\sqrt{\pi} .$$

From this, $\Gamma(s+1) = s\Gamma(s)$ successively yields $\Gamma(\tfrac{3}{2})=\tfrac{1}{2}\sqrt{\pi}$ and $\Gamma(\tfrac{5}{2})=\tfrac{3}{2}\cdot\tfrac{1}{2}\sqrt{\pi}=\tfrac{3}{4}\sqrt{\pi}$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Gaussian moment integrals).** Compute $\int_0^\infty x^2 e^{-x^2}\,dx$. Set $t=x^2$, $x=\sqrt{t}$, $dx=\dfrac{dt}{2\sqrt{t}}$:

$$\int_0^\infty t\,e^{-t}\frac{dt}{2\sqrt{t}}=\frac{1}{2}\int_0^\infty t^{1/2}e^{-t}\,dt=\frac{1}{2}\Gamma\left(\tfrac{3}{2}\right)=\frac{\sqrt{\pi}}{4} .$$

In general, for every $n > -1$: $\displaystyle\int_0^\infty x^n e^{-x^2}\,dx=\tfrac{1}{2}\Gamma\left(\tfrac{n+1}{2}\right)$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Stirling's formula.** For large $n$, the factorial grows rapidly and obeys the famous asymptotic approximation:
$$n! = \Gamma(n+1) \approx \sqrt{2\pi n}\left(\frac{n}{e}\right)^n.$$
For $n=10$, the formula gives $3\,598\,696$ compared with the exact value $10!=3\,628\,800$ (an error of only $0.83\%$, and the ratio tends to $1$ as $n\to\infty$). This formula can also be derived from the Gamma and Gaussian integrals (via Laplace's method).
</div>

## 6. Applications

The Gamma function and the Gaussian integral are two computational main parts of modern probability, statistics, machine learning, and statistical physics.

### Group A – Probability, Statistics, and Machine Learning

- **Gaussian (normal) distribution:** Substituting $x=\mu+\sigma\sqrt{2}\,u$ ($dx = \sigma\sqrt{2}\,du$) into Theorem 3 gives:
  $$\int_{-\infty}^\infty e^{-(x-\mu)^2/(2\sigma^2)}\,dx=\sigma\sqrt{2\pi} .$$
  Thus the density $p(x)=\dfrac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)}$ integrates to $1$. The normalising constant $\sigma\sqrt{2\pi}$ appears directly in the log-likelihood loss of linear regression, Gaussian mixture models (GMMs), and variational autoencoders (VAEs).
- **Gamma and $\chi^2$ distributions:** The waiting time until the $k$-th event in a Poisson process has density $p(x)=\dfrac{x^{k-1}e^{-x/\theta}}{\Gamma(k)\,\theta^k}$ ($x>0$). Example 1 ensures $\int_0^\infty p(x)\,dx=1$ and mean $k\theta$ (Exercise 6). In particular, the chi-squared distribution ($\chi^2_\nu$) with $\nu$ degrees of freedom is the special case $\theta=2$, $k=\tfrac{\nu}{2}$—which is why odd $\nu$ requires evaluating $\Gamma$ at half-integers!

### Group B – Statistical Physics

**Maxwell–Boltzmann speed distribution.** The speed $v \ge 0$ of ideal gas molecules has a probability density proportional to $v^2 e^{-av^2}$ (where $a = \frac{m}{2k_B T}$). Finding the normalising constant and the mean speed requires the two integrals:

$$\int_0^\infty v^2 e^{-av^2}\,dv=\dfrac{\sqrt{\pi}}{4a^{3/2}}, \qquad \int_0^\infty v^3 e^{-av^2}\,dv=\dfrac{1}{2a^2},$$

both of which follow directly from Example 3 via the substitution $u = \sqrt{a}\,v$.

## 7. Exercises and extensions

The exercises are organised across **5 tiers of mathematical proficiency**: Computational, Conceptual, Analytical & Proof, Comparative & Critical Thinking, and Exploratory.

**Tier 1 – Computational.**

1. Compute $\Gamma(5)$ and $\Gamma(\tfrac{7}{2})$.
2. Compute $\int_0^\infty x^4 e^{-x}\,dx$ and $\int_0^\infty\sqrt{x}\,e^{-x}\,dx$.

<details markdown="1">
<summary>Answers for Tier 1</summary>

1. $\Gamma(5)=4!=24$; $\Gamma(\tfrac{7}{2})=\tfrac{5}{2}\cdot\tfrac{3}{2}\cdot\tfrac{1}{2}\sqrt{\pi}=\tfrac{15}{8}\sqrt{\pi}\approx 3.323$.
2. $\Gamma(5)=24$; $\Gamma(\tfrac{3}{2})=\tfrac{\sqrt{\pi}}{2}\approx 0.886$.

</details>

**Tier 2 – Conceptual.**

3. Compute $\int_0^\infty e^{-x^2/2}\,dx$ and $\int_0^\infty x^3 e^{-x^2}\,dx$.
4. Prove that $\int_0^1\left(\ln\dfrac{1}{x}\right)^n\,dx=n!$.
{: start="3"}

<details markdown="1">
<summary>Answers for Tier 2</summary>

3. Set $x=\sqrt{2}\,u$: $\sqrt{2}\cdot\tfrac{\sqrt{\pi}}{2}=\sqrt{\tfrac{\pi}{2}}\approx 1.2533$. Second integral: $\tfrac{1}{2}\Gamma(2)=\tfrac{1}{2}$.
4. Set $x=e^{-t}$, $dx=-e^{-t}\,dt$; $x:0\to 1$ corresponds to $t:\infty\to 0$, giving $\int_0^\infty t^n e^{-t}\,dt=\Gamma(n+1)=n!$.
{: start="3"}

</details>

**Tier 3 – Analytical & Proof.**

5. Prove that a standard normal random variable $Z$ has variance $E[Z^2]=\dfrac{1}{\sqrt{2\pi}}\int_{-\infty}^\infty x^2 e^{-x^2/2}\,dx=1$.
6. Prove that the Gamma distribution in the Applications section has total probability $1$ and mean $k\theta$.
{: start="5"}

<details markdown="1">
<summary>Hints for Tier 3</summary>

5. Even integrand: $\tfrac{2}{\sqrt{2\pi}}\int_0^\infty x^2 e^{-x^2/2}\,dx$. Set $x=\sqrt{2}\,u$ and use Example 3: $\tfrac{2}{\sqrt{2\pi}}\cdot 2\sqrt{2}\cdot\tfrac{\sqrt{\pi}}{4}=1$.
6. Set $t=x/\theta$: $\int_0^\infty p(x)\,dx=\tfrac{\Gamma(k)}{\Gamma(k)}=1$ and $\int_0^\infty x p(x)\,dx=\theta\tfrac{\Gamma(k+1)}{\Gamma(k)}=k\theta$.
{: start="5"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

7. *(Choosing a method)* To evaluate $A = \int_0^\infty x^5 e^{-x^2}\,dx$, should you **substitute $t = x^2$ and integrate by parts**, or apply $\frac{1}{2}\Gamma(\frac{n+1}{2})$ directly? What about $B = \int_0^\infty x^4 e^{-x^2}\,dx$?
8. *(Critical thinking)* Since $\Gamma(s+1) = s\Gamma(s)$ holds for all $s > 0$, a student works backwards via $\Gamma(s) = \dfrac{\Gamma(s+1)}{s}$ to try computing $\Gamma(0) = \dfrac{\Gamma(1)}{0}$ and $\Gamma(-1) = \dfrac{\Gamma(0)}{-1}$. What does this relation tell us about $\Gamma(s)$ at $s = 0, -1, -2, \dots$ versus at $s = -\tfrac{1}{2}$?
{: start="7"}

<details markdown="1">
<summary>Hints for Tier 4</summary>

7. Both methods give the same answer ($\frac{1}{2}\Gamma(3) = 1$ for $A$ and $\frac{1}{2}\Gamma(\frac{5}{2}) = \frac{3\sqrt{\pi}}{8}$ for $B$), but the Gamma formula unifies both even and odd $n$ in a single line! (For $A$, even if you forget Gamma, setting $t=x^2$ and integrating by parts twice still gives $1$.)
8. At $s = 0, -1, -2, \dots$, the denominator vanishes while the numerator is finite and nonzero, so $\Gamma(s)$ **blows up to $\pm\infty$** (it has simple poles at the non-positive integers, where the defining integral diverges). However, at $s = -\frac{1}{2}$ (not a negative integer!), analytic continuation via this relation gives a completely well-defined finite value: $\Gamma(-\frac{1}{2}) = \frac{\Gamma(1/2)}{-1/2} = -2\sqrt{\pi}$!
{: start="7"}

</details>

**Tier 5 – Exploratory & Extension.**

9. *(The Beta function)* Define the Beta function by $B(p, q) = \displaystyle\int_0^1 x^{p-1}(1-x)^{q-1}\,dx$ ($p, q > 0$). Substitute $x = \sin^2\theta$ to convert $B(p, q)$ into the trigonometric integral $2\int_0^{\pi/2}\sin^{2p-1}\theta\cos^{2q-1}\theta\,d\theta$, then compute $B(\tfrac{1}{2}, \tfrac{1}{2})$ and compare it with $\dfrac{\Gamma(1/2)\Gamma(1/2)}{\Gamma(1)}$!
10. *(Volume of an $n$-dimensional ball)* In $\mathbb{R}^n$, the volume of the unit ball of radius $1$ is $V_n = \dfrac{\pi^{n/2}}{\Gamma(\frac{n}{2}+1)}$. Check this formula for $n = 2$ (a disk) and $n = 3$ (a sphere), and see what happens to $V_n$ as $n \to \infty$!
{: start="9"}

<details markdown="1">
<summary>Hints for Tier 5</summary>

9. $B(\frac{1}{2}, \frac{1}{2}) = 2\int_0^{\pi/2} 1\,d\theta = \pi$, which matches $\frac{\Gamma(1/2)^2}{\Gamma(1)} = \frac{(\sqrt{\pi})^2}{1} = \pi$. In general, $B(p, q) = \dfrac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}$ (proved in Chapter 13 using polar coordinates).
10. For $n=2$: $V_2 = \frac{\pi}{\Gamma(2)} = \pi$. For $n=3$: $V_3 = \frac{\pi^{3/2}}{\Gamma(5/2)} = \frac{\pi^{3/2}}{(3/4)\sqrt{\pi}} = \frac{4}{3}\pi$. As $n \to \infty$, $\Gamma(\frac{n}{2}+1)$ grows much faster than $\pi^{n/2}$, so $V_n \to 0$ (peaking at $n=5$)!
{: start="9"}

</details>

## Demidovich Problem Set (Chapter 5)

Ten Integration Technique & Improper Integral problems from Demidovich (Ch. 4 & Ch. 5, Sec. 3):

1. Evaluate $\int \dfrac{x\,dx}{x^4 + 1}$.
2. Evaluate $\int \dfrac{dx}{x^2 - 5x + 6}$.
3. Evaluate $\int \dfrac{dx}{\sin x}$.
4. Evaluate $\int \sqrt{a^2 - x^2}\,dx$.
5. Evaluate $\int \arctan x\,dx$.
6. Evaluate $\int \dfrac{\ln x}{x^2}\,dx$.
7. Evaluate $\int \sin^3 x \cos^2 x\,dx$.
8. Evaluate the improper integral $\int_0^\infty x e^{-x}\,dx$.
9. Determine the convergence of $\int_1^\infty \dfrac{dx}{x^p}$ in terms of the parameter $p$.
10. Evaluate the type 2 improper integral $\int_0^1 \dfrac{dx}{\sqrt{1 - x^2}}$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 5)</summary>

1. $\tfrac{1}{2}\arctan(x^2) + C$.
2. $\ln\left\lvert\dfrac{x-3}{x-2}\right\rvert + C$.
3. $\ln\left\lvert\tan\dfrac{x}{2}\right\rvert + C$.
4. $\tfrac{x}{2}\sqrt{a^2-x^2} + \tfrac{a^2}{2}\arcsin\dfrac{x}{a} + C$.
5. $x\arctan x - \tfrac{1}{2}\ln(1+x^2) + C$.
6. $-\dfrac{\ln x + 1}{x} + C$.
7. $-\dfrac{\cos^3 x}{3} + \dfrac{\cos^5 x}{5} + C$.
8. $1$.
9. Converges if $p > 1$, diverges if $p \le 1$.
10. $\dfrac{\pi}{2}$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Gamma function:** $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx$ converges for all $s>0$, satisfies the recurrence $\Gamma(s+1)=s\Gamma(s)$, and extends the factorial via $\Gamma(n)=(n-1)!$.
- **Gaussian integral:** $\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt{\pi}$ (proved in Chapter 13 using polar coordinates), giving the benchmark value $\Gamma(\tfrac{1}{2})=\sqrt{\pi}$.
- **Quick reduction formulas:** $\int_0^\infty x^n e^{-ax}\,dx=\dfrac{n!}{a^{n+1}}$ and $\int_0^\infty x^n e^{-x^2}\,dx=\tfrac{1}{2}\Gamma\left(\tfrac{n+1}{2}\right)$.
- **Applications:** The normalising constant $\sigma\sqrt{2\pi}$ of the normal distribution, $\Gamma(k)\theta^k$ of the Gamma/$\chi^2$ distributions, and the Maxwell speed distribution.
</div>
