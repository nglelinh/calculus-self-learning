---
layout: post
title: "Average value and RMS value"
chapter: '06'
order: 4
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "The average value of a function on an interval, the mean value theorem for integrals, and the RMS value of an alternating current."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- compute the average value of a function on $[a,b]$;
- state and prove the mean value theorem for integrals;
- compute RMS values and explain why 220 V mains has a peak of about 311 V;
- recognise MSE, RMSE and expectation as "averages" in the sense of this lesson.

</div>

## Why this lesson

What is the average temperature of a day when the temperature changes continuously? For $n$ readings the average is $\tfrac1n\sum y_i$. If the readings are evenly spaced on $[a,b]$ with step $\Delta x=\tfrac{b-a}n$, then $\tfrac1n\sum f(x_i)=\tfrac1{b-a}\sum f(x_i)\Delta x$, a Riemann sum divided by the length of the interval. Letting $n\to\infty$ gives the definition below.

## Average value

<div class="textbook-definition" markdown="1">
**Definition 1 (Average value).** The average value of an integrable $f$ on $[a,b]$ is

$$\bar f=\frac1{b-a}\int_a^bf(x)\,dx .$$

</div>

Geometrically: the rectangle on $[a,b]$ with height $\bar f$ has the same (signed) area as the region under the graph.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Mean value theorem for integrals).** If $f$ is continuous on $[a,b]$, there is $c\in[a,b]$ with

$$f(c)=\frac1{b-a}\int_a^bf(x)\,dx .$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** By Weierstrass, $f$ attains a minimum $m$ and a maximum $M$ on $[a,b]$. The bounds property (lesson 04_02) gives $m\le\bar f\le M$. By the intermediate value theorem (lesson 01_06), $f$ takes every value between $m$ and $M$, so there is $c$ with $f(c)=\bar f$.
</div>

Continuity is needed: the function equal to 0 on $[0,1)$ and 1 on $[1,2]$ has average $\tfrac12$ but never takes the value $\tfrac12$.

<div class="textbook-example" markdown="1">
**Example 1.** The average of $x^2$ on $[0,3]$: $\tfrac13\int_0^3x^2\,dx=3$. The point with $c^2=3$ is $c=\sqrt3\approx1.73$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Temperature).** Temperature $T(t)=25+5\sin\dfrac{\pi t}{12}$ (°C), with $t$ in hours from 6 a.m. Over the whole day ($0\le t\le24$) the sine part integrates to 0 over a period, so $\bar T=25$ °C. Over the 12 daytime hours:

$$\bar T=25+\frac1{12}\int_0^{12}5\sin\frac{\pi t}{12}\,dt=25+\frac1{12}\cdot\frac{120}\pi=25+\frac{10}\pi\approx28.2\ \text{°C}.$$

</div>

## RMS value

<div class="textbook-definition" markdown="1">
**Definition 2 (RMS value).** The root mean square value of $f$ on $[a,b]$ is

$$f_{\text{rms}}=\sqrt{\frac1{b-a}\int_a^bf(x)^2\,dx} .$$

</div>

Why squares: the power dissipated in a resistor $R$ is $P=\tfrac{v^2}R$, proportional to the square of the voltage. An alternating voltage averages to 0 yet still heats a stove; the RMS value is the direct voltage giving the same average power.

<div class="textbook-example" markdown="1">
**Example 3 (Alternating current).** $v(t)=V_0\sin(\omega t)$ with period $T=\tfrac{2\pi}\omega$. Since $\sin^2$ averages $\tfrac12$ over a period (lesson 05_04),

$$v_{\text{rms}}=\sqrt{\frac1T\int_0^TV_0^2\sin^2(\omega t)\,dt}=\frac{V_0}{\sqrt2}.$$

Vietnamese mains labelled 220 V is the RMS value; the peak is $220\sqrt2\approx311$ V. A 100 W incandescent bulb on 220 V RMS has resistance $R=\tfrac{220^2}{100}=484\ \Omega$.
</div>

## Applications

**Machine learning: MSE, RMSE and expectation.** The mean squared error $\text{MSE}=\tfrac1n\sum(y_i-\hat y_i)^2$ is the discrete version of $\tfrac1{b-a}\int(f-\hat f)^2$, and RMSE is the RMS value of the residuals. For a random variable with density $p$, $E[g(X)]=\int g(x)p(x)\,dx$ is a "weighted average"; the uniform distribution on $[a,b]$ ($p=\tfrac1{b-a}$) gives exactly definition 1.

**Economics: average inventory.** A warehouse receives 600 items at the start of each 30-day month and sells them evenly, so the stock is $I(t)=600-20t$. The average stock is $\tfrac1{30}\int_0^{30}(600-20t)\,dt=300$ items; holding costs are charged on this number.

**Physics: average velocity.** The average of the velocity over $[t_1,t_2]$ is $\tfrac{s(t_2)-s(t_1)}{t_2-t_1}$, the usual average velocity. Theorem 1 says that at some moment the instantaneous velocity equals the average velocity (the same conclusion as the mean value theorem in lesson 02_05).

## Exercises

**Basic.**

1. Find the average of $\sin x$ on $[0,\pi]$.
2. Find the average of $\tfrac1x$ on $[1,e]$.

<details markdown="1">
<summary>Answers</summary>

1. $\tfrac1\pi\cdot2=\tfrac2\pi\approx0.637$.
2. $\tfrac1{e-1}\approx0.582$.

</details>

**Intermediate.**

3. Find $c$ in theorem 1 for $f(x)=\sqrt x$ on $[0,4]$.
4. Find the RMS value of the sawtooth $f(t)=t$ on $[0,1]$ and of a square wave taking the values $\pm V$.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\bar f=\tfrac14\cdot\tfrac23\cdot8=\tfrac43$, so $\sqrt c=\tfrac43$, $c=\tfrac{16}9$.
4. $\sqrt{\int_0^1t^2\,dt}=\tfrac1{\sqrt3}\approx0.577$; the square wave has $f^2=V^2$, so its RMS value is $V$.
{: start="3"}

</details>

**Advanced.**

5. Find the RMS value of $f(t)=1+2\sin t$ on $[0,2\pi]$. Why is it not $1+\tfrac2{\sqrt2}$?
6. Show $\lvert\bar f\rvert\le f_{\text{rms}}$ (hint: $\int(f-\bar f)^2\ge0$). When does equality hold (for continuous $f$)?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $f^2=1+4\sin t+4\sin^2t$ averages $1+0+2=3$, so the RMS value is $\sqrt3\approx1.732$. RMS values do not add linearly: the DC and AC parts add in squares, $\sqrt{1^2+(\sqrt2)^2}$.
6. Expand $\tfrac1{b-a}\int(f-\bar f)^2=f_{\text{rms}}^2-\bar f^2\ge0$. Equality when $f$ is constant (exercise 6 of lesson 04_02). This is "variance = mean of the square − square of the mean".
{: start="5"}

</details>

**Supplementary Exercises (Demidovich Style).**

7. Find the average value of $f(x)=x e^{-x^2}$ on $[0,2]$ and write the equation satisfied by $c\in(0,2)$ in the Mean Value Theorem for Integrals.
8. Compute the average value and RMS value of $f(x)=\cos^2 x$ on $[0,\pi]$.
9. A full-wave rectified voltage has waveform $v(t)=V_0\lvert\sin(\omega t)\rvert$. Compute its average and RMS values on $[0, \pi/\omega]$.
10. Let $f(t)=A\sin(\omega t)+B\cos(2\omega t)$ on one period $[0, 2\pi/\omega]$. Prove that $f_{\text{rms}}=\sqrt{\dfrac{A^2+B^2}{2}}$.
11. Find the average distance from a uniformly chosen point on $[0,L]$ to an endpoint, and to the midpoint.
12. Let $f$ be continuous on $[a,b]$ with $m=\min_{[a,b]} f$ and $M=\max_{[a,b]} f$. Prove that $(f_{\text{rms}})^2 - (\bar{f})^2 \le \dfrac{(M-m)^2}{4}$.
{: start="7"}

<details markdown="1">
<summary>Answers and Hints</summary>

7. $\bar{f}=\dfrac{1}{2}\int_0^2 x e^{-x^2}\,dx = \dfrac{1-e^{-4}}{4}$, and $c\in(0,2)$ satisfies $c e^{-c^2}=\dfrac{1-e^{-4}}{4}$.
8. $\bar{f}=\dfrac{1}{\pi}\int_0^\pi\cos^2 x\,dx = \dfrac{1}{2}$; $f_{\text{rms}}=\sqrt{\dfrac{1}{\pi}\int_0^\pi\cos^4 x\,dx} = \sqrt{\dfrac{3}{8}}=\dfrac{\sqrt{6}}{4}$.
9. $V_{\text{avg}}=\dfrac{\omega}{\pi}\int_0^{\pi/\omega} V_0\sin(\omega t)\,dt = \dfrac{2V_0}{\pi}$; $V_{\text{rms}}=\sqrt{\dfrac{\omega}{\pi}\int_0^{\pi/\omega} V_0^2\sin^2(\omega t)\,dt}=\dfrac{V_0}{\sqrt{2}}$.
10. Since $\int_0^{2\pi/\omega}\sin(\omega t)\cos(2\omega t)\,dt=0$, the mean square is $\dfrac{A^2}{2}+\dfrac{B^2}{2}$, giving $f_{\text{rms}}=\sqrt{\dfrac{A^2+B^2}{2}}$.
11. To an endpoint: $\dfrac{1}{L}\int_0^L x\,dx = \dfrac{L}{2}$. To the midpoint: $\dfrac{1}{L}\int_0^L \left\lvert x-\dfrac{L}{2}\right\rvert dx = \dfrac{L}{4}$.
12. Averaging $(M-f(x))(f(x)-m)\ge 0$ over $[a,b]$ gives $(f_{\text{rms}})^2 - (\bar{f})^2 \le (M-\bar{f})(\bar{f}-m) \le \dfrac{(M-m)^2}{4}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Average value: $\bar f=\tfrac1{b-a}\int_a^bf$.
- A continuous function takes its average value at some point $c$ at least once.
- RMS value: $f_{\text{rms}}=\sqrt{\tfrac1{b-a}\int f^2}$; for a sine wave $V_0/\sqrt2$. 220 V mains peaks at about 311 V.
- $f_{\text{rms}}^2-\bar f^2\ge0$ is the variance; MSE and RMSE are averages of this kind.
</div>
