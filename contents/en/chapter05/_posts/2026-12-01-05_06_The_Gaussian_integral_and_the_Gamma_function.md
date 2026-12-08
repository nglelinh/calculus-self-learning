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

- define the Gamma function and prove that it converges for $s>0$;
- prove $\Gamma(s+1)=s\Gamma(s)$ and $\Gamma(n)=(n-1)!$;
- use the Gaussian integral $\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi$ (proved in chapter 13) to find $\Gamma(\tfrac12)$ and normalise the normal distribution;
- reduce integrals such as $\int_0^\infty x^ne^{-ax}\,dx$ and $\int_0^\infty x^ne^{-x^2}\,dx$ to the Gamma function.

</div>

## Why this lesson

The normal density is $\dfrac1{\sqrt{2\pi}}e^{-x^2/2}$. Where does $\sqrt{2\pi}$ come from? The function $e^{-x^2}$ has no elementary antiderivative (lesson 04_04), yet its integral over the whole line can be computed exactly. Similarly, $n!$ is defined only for integers, but statistics needs "$(\tfrac12)!$". Both questions lead to the same family of improper integrals.

## The Gamma function

<div class="textbook-definition" markdown="1">
**Definition 1 (Gamma function).** For $s>0$,

$$\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx .$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** The integral $\Gamma(s)$ converges for every $s>0$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Split at 1. On $(0,1]$: $0<x^{s-1}e^{-x}\le x^{s-1}=\dfrac1{x^{1-s}}$ with $1-s<1$, so it converges by theorem 1 of lesson 05_05. On $[1,\infty)$: $x^{s-1}e^{-x/2}\to0$ as $x\to\infty$ (exponentials beat powers, lesson 02_06), so there is $C$ with $x^{s-1}e^{-x/2}\le C$, i.e. $x^{s-1}e^{-x}\le Ce^{-x/2}$, and $\int_1^\infty Ce^{-x/2}$ converges. Apply the comparison test.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Gamma extends the factorial).** $\Gamma(1)=1$ and $\Gamma(s+1)=s\,\Gamma(s)$ for $s>0$. Hence $\Gamma(n)=(n-1)!$ for every positive integer $n$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** $\Gamma(1)=\int_0^\infty e^{-x}\,dx=1$. Integrate by parts with $u=x^s$, $dv=e^{-x}dx$ on $[c,b]$, then let $c\to0^+$, $b\to\infty$:

$$\Gamma(s+1)=\Big[-x^se^{-x}\Big]_0^\infty+s\int_0^\infty x^{s-1}e^{-x}\,dx=0+s\,\Gamma(s),$$

because $b^se^{-b}\to0$ and $c^s\to0$. By induction $\Gamma(n)=(n-1)\Gamma(n-1)=\dots=(n-1)!\,\Gamma(1)$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** For $a>0$, substitute $t=ax$:

$$\int_0^\infty x^ne^{-ax}\,dx=\frac1{a^{n+1}}\int_0^\infty t^ne^{-t}\,dt=\frac{\Gamma(n+1)}{a^{n+1}}=\frac{n!}{a^{n+1}} .$$

For example $\int_0^\infty x^3e^{-2x}\,dx=\dfrac{3!}{2^4}=\dfrac38$.
</div>

## The Gaussian integral

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Gaussian integral).**

$$\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi,\qquad\int_0^\infty e^{-x^2}\,dx=\frac{\sqrt\pi}2 .$$

</div>

The integral converges (example 2 of lesson 05_05). The value $\sqrt\pi$ is proved in chapter 13 with a trick: square the integral into a double integral over the plane and switch to polar coordinates. Lesson 04_05 checked it numerically: $\int_0^1e^{-x^2}\,dx\approx0.7468$, and the rest $\int_1^\infty$ is about $0.1394$, total $0.8862\approx\sqrt\pi/2$.

<div class="textbook-example" markdown="1">
**Example 2 ($\Gamma(\frac12)$).** Substitute $x=u^2$, $dx=2u\,du$:

$$\Gamma\left(\tfrac12\right)=\int_0^\infty x^{-1/2}e^{-x}\,dx=\int_0^\infty\frac1ue^{-u^2}\,2u\,du=2\int_0^\infty e^{-u^2}\,du=\sqrt\pi .$$

Hence $\Gamma(\tfrac32)=\tfrac12\sqrt\pi$ and $\Gamma(\tfrac52)=\tfrac32\cdot\tfrac12\sqrt\pi=\tfrac34\sqrt\pi$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $\int_0^\infty x^2e^{-x^2}\,dx$. Put $t=x^2$, $x=\sqrt t$, $dx=\dfrac{dt}{2\sqrt t}$:

$$\int_0^\infty t\,e^{-t}\frac{dt}{2\sqrt t}=\frac12\int_0^\infty t^{1/2}e^{-t}\,dt=\frac12\Gamma\left(\tfrac32\right)=\frac{\sqrt\pi}4 .$$

In general: $\int_0^\infty x^ne^{-x^2}\,dx=\tfrac12\Gamma\left(\tfrac{n+1}2\right)$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Stirling's formula.** For large $n$, $n!=\Gamma(n+1)\approx\sqrt{2\pi n}\left(\dfrac ne\right)^n$. For $n=10$: $3\,598\,696$ against $10!=3\,628\,800$, an error of 0.83%. This formula can also be proved from the Gamma and Gaussian integrals.
</div>

## Applications

**Machine learning and probability: the normal distribution.** Substituting $x=\mu+\sigma\sqrt2\,u$ in theorem 3:

$$\int_{-\infty}^\infty e^{-(x-\mu)^2/(2\sigma^2)}\,dx=\sigma\sqrt{2\pi} .$$

So $p(x)=\dfrac1{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)}$ has total probability 1. This normalising constant appears in the log-likelihood loss of linear regression, in Gaussian mixture models, and in VAEs.

**Statistics: the Gamma distribution.** The waiting time until the $k$-th event in a random stream of events has density $p(x)=\dfrac{x^{k-1}e^{-x/\theta}}{\Gamma(k)\,\theta^k}$, $x>0$. Example 1 gives $\int_0^\infty p=1$ and mean $k\theta$ (exercise 6). The chi-squared distribution is the special case $\theta=2$, $k=\tfrac\nu2$, which is why $\Gamma$ is needed at half-integers.

**Physics: the Maxwell distribution.** The speed of gas molecules has density proportional to $v^2e^{-av^2}$. The normalising constant and the mean speed need $\int_0^\infty v^2e^{-av^2}\,dv=\dfrac{\sqrt\pi}{4a^{3/2}}$ and $\int_0^\infty v^3e^{-av^2}\,dv=\dfrac1{2a^2}$, both from example 3 by substitution.

## Exercises

**Basic.**

1. Compute $\Gamma(5)$ and $\Gamma(\tfrac72)$.
2. Compute $\int_0^\infty x^4e^{-x}\,dx$ and $\int_0^\infty\sqrt x\,e^{-x}\,dx$.

<details markdown="1">
<summary>Answers</summary>

1. $4!=24$; $\tfrac52\cdot\tfrac32\cdot\tfrac12\sqrt\pi=\tfrac{15}8\sqrt\pi\approx3.323$.
2. $\Gamma(5)=24$; $\Gamma(\tfrac32)=\tfrac{\sqrt\pi}2\approx0.886$.

</details>

**Intermediate.**

3. Compute $\int_0^\infty e^{-x^2/2}\,dx$ and $\int_0^\infty x^3e^{-x^2}\,dx$.
4. Show that $\int_0^1\left(\ln\dfrac1x\right)^n\,dx=n!$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $x=\sqrt2u$: $\sqrt2\cdot\tfrac{\sqrt\pi}2=\sqrt{\tfrac\pi2}\approx1.2533$. $\tfrac12\Gamma(2)=\tfrac12$.
4. Put $x=e^{-t}$, $dx=-e^{-t}dt$; $x:0\to1$ corresponds to $t:\infty\to0$, giving $\int_0^\infty t^ne^{-t}\,dt=\Gamma(n+1)=n!$.
{: start="3"}

</details>

**Advanced.**

5. Show that a standard normal $Z$ has $E[Z^2]=\dfrac1{\sqrt{2\pi}}\int_{-\infty}^\infty x^2e^{-x^2/2}\,dx=1$.
6. Show that the Gamma distribution in the applications has total probability 1 and mean $k\theta$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Even integrand: $\tfrac2{\sqrt{2\pi}}\int_0^\infty x^2e^{-x^2/2}\,dx$. Put $x=\sqrt2u$ and use example 3: $\tfrac2{\sqrt{2\pi}}\cdot2\sqrt2\cdot\tfrac{\sqrt\pi}4=1$.
6. Put $t=x/\theta$: $\int_0^\infty p=\tfrac{\Gamma(k)}{\Gamma(k)}=1$ and $\int_0^\infty xp=\theta\tfrac{\Gamma(k+1)}{\Gamma(k)}=k\theta$.
{: start="5"}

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
8. Evaluate $\int_0^\infty x e^{-x}\,dx$.
9. Determine all $p$ for which $\int_1^\infty \dfrac{dx}{x^p}$ converges.
10. Evaluate $\int_0^1 \dfrac{dx}{\sqrt{1 - x^2}}$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 5)</summary>

1. $\tfrac{1}{2}\arctan(x^2) + C$.
2. $\ln\lvert (x-3)/(x-2)\rvert + C$.
3. $\ln\lvert\tan(x/2)\rvert + C$.
4. $\tfrac{x}{2}\sqrt{a^2-x^2} + \tfrac{a^2}{2}\arcsin(x/a) + C$.
5. $x\arctan x - \tfrac{1}{2}\ln(1+x^2) + C$.
6. $-(\ln x + 1)/x + C$.
7. $-\tfrac{1}{3}\cos^3 x + \tfrac{1}{5}\cos^5 x + C$.
8. $1$.
9. Converges iff $p > 1$.
10. $\pi/2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx$ converges for $s>0$, with $\Gamma(s+1)=s\Gamma(s)$ and $\Gamma(n)=(n-1)!$.
- $\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi$ (proved in chapter 13), and $\Gamma(\tfrac12)=\sqrt\pi$.
- $\int_0^\infty x^ne^{-ax}\,dx=\dfrac{n!}{a^{n+1}}$, $\int_0^\infty x^ne^{-x^2}\,dx=\tfrac12\Gamma\left(\tfrac{n+1}2\right)$.
- The constant $\sigma\sqrt{2\pi}$ of the normal distribution and $\Gamma(k)\theta^k$ of the Gamma distribution both come from these integrals.
</div>
