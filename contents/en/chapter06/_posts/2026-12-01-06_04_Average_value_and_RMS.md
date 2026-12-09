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

- compute the average value of a continuous (or integrable) function on $[a, b]$ and understand its "area-levelling" meaning;
- state and prove the mean value theorem for integrals;
- compute RMS values and explain why 220 V mains electricity has a peak voltage of about 311 V;
- recognise MSE and RMSE in machine learning and expectation in probability as special cases of integral averages.

</div>

## 1. Opening Problem: The Average of Infinitely Many Values and the Mystery of 220 V

Consider two familiar questions that conceal two completely different notions of "average":

1. **Daily average temperature:** If you record the temperature once every hour, you get $24$ readings whose average is $\tfrac{1}{24}\sum_{i=1}^{24} T_i$. Yet outdoor temperature varies *continuously* across infinitely many instants during the day. How do we take the average of infinitely many values?
2. **The mystery of 220 V on a wall outlet:** Mains AC voltage in Vietnam varies sinusoidally as $v(t) = V_0\sin(\omega t)$, with symmetric positive and negative half-cycles. Its ordinary arithmetic mean over one period is $\bar v = 0\text{ V}$! Why, then, does a current with zero average bring a kettle to a rolling boil, and what does the **220 V** rating on electrical appliances actually measure?

## 2. Geometric and Physical Intuition

![Average value vs RMS of sin(x)]({{ site.baseurl }}/img/chapter06/06_04_avg_rms_value.svg)
*On $[0, \pi]$, $\sin x$ has mean value $\frac{2}{\pi} \approx 0.637$ and root-mean-square $\frac{1}{\sqrt{2}} \approx 0.707$.*

1. **From discrete to continuous (Average value):** Partition $[a, b]$ into $n$ equal subintervals of width $\Delta x = \tfrac{b-a}{n}$ and sample $f(x_i)$. The arithmetic mean of the $n$ samples is:
   $$\frac{1}{n}\sum_{i=1}^n f(x_i) = \frac{1}{b-a}\sum_{i=1}^n f(x_i)\,\Delta x \xrightarrow{n \to \infty} \frac{1}{b-a}\int_a^b f(x)\,dx.$$
   Geometrically, $\bar f$ is the **height of a rectangle** on base $[a, b]$ that has the *same (signed) area* as the region under $y = f(x)$ — just like levelling hilltops to fill valleys until the water surface sits flat at height $\bar f$.

2. **Why does AC voltage require squaring before averaging (RMS)?** The heating power dissipated in a resistor $R$ is $P(t) = \dfrac{v(t)^2}{R}$. Whether $v(t)$ is positive or negative, $v(t)^2$ is always non-negative: current flowing forward or backward heats the element equally! To find the equivalent *direct* voltage that produces the same average heating power, we:
   - **Square** the signal ($v^2$, *Square*),
   - **Take the mean** over one period (*Mean*),
   - **Take the square root** (*Root*) to return to units of Volts.
   That is literally **Root Mean Square (RMS)** — the effective value.

## 3. Rigorous Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Average value).** The average value of an integrable function $f$ on $[a, b]$ ($a < b$) is:

$$\bar f = \frac{1}{b-a}\int_a^b f(x)\,dx.$$
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (RMS value).** The root mean square (RMS) value of $f$ on $[a, b]$ is:

$$f_{\text{rms}} = \sqrt{\frac{1}{b-a}\int_a^b f(x)^2\,dx}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Mean value theorem for integrals).** If $f$ is **continuous** on the closed interval $[a, b]$, then there exists at least one point $c \in [a, b]$ such that:

$$f(c) = \bar f = \frac{1}{b-a}\int_a^b f(x)\,dx.$$
</div>

## 4. Proofs and Mathematical Essence: "Why Does It Work?"

<div class="textbook-proof" markdown="1">
**Proof of Theorem 1.** Since $f$ is continuous on the closed interval $[a, b]$, by the Extreme Value Theorem (Weierstrass), $f$ attains a minimum $m$ and a maximum $M$ on $[a, b]$. By the bounding property of integrals (lesson 04_02):

$$m(b-a) \le \int_a^b f(x)\,dx \le M(b-a) \implies m \le \bar f \le M.$$

By the Intermediate Value Theorem (lesson 01_06), a continuous function takes every value between $m$ and $M$. Hence there exists $c \in [a, b]$ such that $f(c) = \bar f$.
</div>

**Two subtleties to remember:**
1. **Continuity is essential:** If $f$ has a discontinuity, Theorem 1 can fail. For instance, the function equal to $0$ on $[0, 1)$ and $1$ on $[1, 2]$ has average $\bar f = \tfrac{1}{2}$, yet it only ever takes the values $0$ and $1$ and never equals $\tfrac{1}{2}$.
2. **Connection to Lagrange's Mean Value Theorem:** If $F$ is an antiderivative of $f$ on $[a, b]$, then $\tfrac{1}{b-a}\int_a^b f(x)\,dx = \tfrac{F(b)-F(a)}{b-a}$. Thus $f(c) = \bar f$ is simply $F'(c) = \tfrac{F(b)-F(a)}{b-a}$ — the Mean Value Theorem for Integrals is Lagrange's Mean Value Theorem written in integral form!

<div class="textbook-example" markdown="1">
**Example 1.** The average of $f(x)=x^2$ on $[0,3]$ is $\bar f=\tfrac{1}{3}\int_0^3 x^2\,dx=3$. The point $c\in[0,3]$ satisfying $c^2=3$ is $c=\sqrt{3}\approx 1.73$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Daily temperature).** Temperature is $T(t)=25+5\sin\dfrac{\pi t}{12}$ (°C), with $t$ in hours from 6 a.m. Over the full day ($0\le t\le 24$), the sine term integrates to $0$ over a complete period, so $\bar T=25\text{ °C}$. Over the $12$ daytime hours ($0 \le t \le 12$):

$$\bar T=25+\frac{1}{12}\int_0^{12}5\sin\frac{\pi t}{12}\,dt=25+\frac{1}{12}\cdot\frac{120}{\pi}=25+\frac{10}{\pi}\approx 28.2\ \text{°C}.$$
</div>

<div class="textbook-example" markdown="1">
**Example 3 (220 V alternating current).** Let $v(t)=V_0\sin(\omega t)$ with period $T=\tfrac{2\pi}{\omega}$. Since $\sin^2(\omega t)$ averages $\tfrac{1}{2}$ over one period (lesson 05_04):

$$v_{\text{rms}}=\sqrt{\frac{1}{T}\int_0^T V_0^2\sin^2(\omega t)\,dt}=\frac{V_0}{\sqrt{2}}.$$

Vietnamese mains labelled $220\text{ V}$ is the RMS value; the true peak voltage is $V_0 = 220\sqrt{2}\approx 311\text{ V}$. A $100\text{ W}$ incandescent bulb running on $220\text{ V}$ RMS has resistance $R=\tfrac{220^2}{100}=484\ \Omega$.
</div>

## 5. Pattern Exploration: Comparing $\bar f$ and $f_{\text{rms}}$ Across Waveforms

<div class="textbook-example" markdown="1">
**Experiment 1.** Consider $4$ waveforms with the same peak amplitude $V_0 > 0$ over one period $[0, T]$:
1. **Constant DC:** $f(t) = V_0$.
2. **Symmetric square wave:** $f(t) = +V_0$ on the first half-period and $-V_0$ on the second.
3. **Sine wave:** $f(t) = V_0\sin(2\pi t/T)$.
4. **Symmetric triangle / sawtooth wave:** increases linearly from $-V_0$ to $+V_0$.

| Waveform | Average $\bar f$ | RMS value $f_{\text{rms}}$ | Crest factor ($V_0 / f_{\text{rms}}$) |
|---|---|---|---|
| Constant DC $V_0$ | $V_0$ | $V_0$ | $1.000$ |
| Square wave $\pm V_0$ | $0$ | $V_0$ | $1.000$ |
| Sine wave $V_0\sin(\omega t)$ | $0$ | $V_0/\sqrt{2} \approx 0.707\,V_0$ | $\sqrt{2} \approx 1.414$ |
| Triangle / sawtooth wave | $0$ | $V_0/\sqrt{3} \approx 0.577\,V_0$ | $\sqrt{3} \approx 1.732$ |

Answer these $3$ exploration questions:
1. Across all $4$ cases, what inequality always holds between $\lvert \bar f\rvert$ and $f_{\text{rms}}$?
2. Why does the square wave $\pm V_0$ have $\bar f = 0$ yet deliver the exact same heating power as DC $V_0$?
3. For the same RMS rating of $220\text{ V}$, which waveform requires insulation rated for the highest peak voltage $V_0$?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. We always have $\lvert \bar f\rvert \le f_{\text{rms}}$; equality holds only when $f$ is constant (such as DC $V_0$).
2. Because $f(t)^2 = V_0^2$ at all times (except at the jump), so the heating power $V_0^2/R$ never drops when the current reverses.
3. The triangle/sawtooth wave has the highest crest factor ($\sqrt{3} \approx 1.732$), so to achieve $f_{\text{rms}} = 220\text{ V}$, its peak reaches $220\sqrt{3} \approx 381\text{ V}$ (higher than the $311\text{ V}$ peak of a sine wave).

</details>
</div>

## 6. Applications

### Group A – Physics and Economics

- **Physics (Average velocity):** The average of velocity $v(t) = s'(t)$ over $[t_1, t_2]$ is $\tfrac{1}{t_2-t_1}\int_{t_1}^{t_2} v(t)\,dt = \tfrac{s(t_2)-s(t_1)}{t_2-t_1}$, the usual average velocity. Theorem 1 guarantees that at some instant the instantaneous velocity equals the average velocity.
- **Economics (Average inventory):** A warehouse receives $600$ items at the start of each $30$-day month and sells them at a steady rate, so stock on day $t$ is $I(t)=600-20t$. The average inventory is $\tfrac{1}{30}\int_0^{30}(600-20t)\,dt=300$ items; monthly holding costs are billed on this figure.

### Group B – Machine Learning and Probability

- **Machine learning (MSE and RMSE):** The mean squared error $\text{MSE}=\tfrac{1}{n}\sum(y_i-\hat y_i)^2$ is the discrete version of $\tfrac{1}{b-a}\int_a^b \bigl(f(x)-\hat f(x)\bigr)^2\,dx$, and $\text{RMSE} = \sqrt{\text{MSE}}$ is literally the **RMS value of the residuals**. Squaring penalises large errors heavily and keeps the loss function smooth and differentiable.
- **Probability (Weighted expectation):** For a random variable with density $p(x)$, the expectation $E[g(X)] = \int g(x)p(x)\,dx$ is a "weighted average"; the uniform distribution on $[a, b]$ ($p(x)=\tfrac{1}{b-a}$) recovers Definition 1 exactly.

## 7. Exercises and Extensions

**Tier 1 – Computational.**

1. Find the average value of $\sin x$ on $[0,\pi]$.
2. Find the average value of $\tfrac{1}{x}$ on $[1,e]$.
3. Find $c$ in Theorem 1 for $f(x)=\sqrt{x}$ on $[0,4]$.
4. Find the RMS value of the sawtooth $f(t)=t$ on $[0,1]$ and of a square wave taking the values $\pm V$.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $\tfrac{1}{\pi}\cdot 2=\tfrac{2}{\pi}\approx 0.637$.
2. $\tfrac{1}{e-1}\approx 0.582$.
3. $\bar f=\tfrac{1}{4}\cdot\tfrac{2}{3}\cdot 8=\tfrac{4}{3}$, so $\sqrt{c}=\tfrac{4}{3}$ and $c=\tfrac{16}{9}$.
4. $\sqrt{\int_0^1t^2\,dt}=\tfrac{1}{\sqrt{3}}\approx 0.577$; the square wave has $f^2=V^2$, so its RMS value is $V$.

</details>

**Tier 2 – Conceptual.**

5. A continuous function $f$ on $[0, 10]$ has average value $\bar f = 4$. What can you conclude about the sign of $\int_0^{10} (f(x) - 4)\,dx$? Explain the geometric meaning of this result.
{: start="5"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

5. $\int_0^{10} (f(x) - 4)\,dx = \int_0^{10} f(x)\,dx - 4\cdot 10 = 10\bar f - 40 = 0$. Geometrically, the total area where the graph of $f$ lies above the horizontal line $y = 4$ exactly equals the total area where it lies below $y = 4$.

</details>

**Tier 3 – Analytical & Proofs.**

6. *(Advanced)* Find the RMS value of $f(t)=1+2\sin t$ on $[0,2\pi]$. Why is it not $1+\tfrac{2}{\sqrt{2}}$?
7. *(Advanced)* Prove that $\lvert\bar f\rvert\le f_{\text{rms}}$ (hint: consider $\int_a^b(f-\bar f)^2\,dx\ge 0$). When does equality hold (for continuous $f$)?
{: start="6"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

6. $f^2=1+4\sin t+4\sin^2t$ averages $1+0+2=3$, so the RMS value is $\sqrt{3}\approx 1.732$. RMS values do not add linearly: the DC and AC components are orthogonal, so they add in quadrature, $\sqrt{1^2+(\sqrt{2})^2}$.
7. Expanding $\tfrac{1}{b-a}\int_a^b(f-\bar f)^2\,dx=f_{\text{rms}}^2-\bar f^2\ge 0$. Equality holds when $f$ is constant (lesson 04_02, exercise 6). This is the identity "variance = mean of the square $-$ square of the mean".
{: start="6"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

8. *(Critical thinking)* Consider the step function $f(x) = -1$ for $x \in [0, 1)$ and $f(x) = 1$ for $x \in [1, 2]$. A student claims: *"By the Mean Value Theorem for Integrals, since $\bar f = 0$, there must be a point $c \in [0, 2]$ where $f(c) = 0$."* Is this claim true or false? Why?
{: start="8"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

8. False. The function $f$ has a jump discontinuity at $x = 1$, violating the **continuity** hypothesis of Theorem 1. Its average is $\bar f = \tfrac{1}{2}(-1 + 1) = 0$, yet $f(x)$ only ever takes the values $-1$ and $1$, so no $c$ satisfies $f(c) = 0$.

</details>

**Tier 5 – Exploratory.**

9. *(Further reading: Weighted Mean Value Theorem & Fourier series)* A weighted version of Theorem 1 states that $\int_a^b f(x)g(x)\,dx = f(c)\int_a^b g(x)\,dx$ whenever $f$ is continuous and $g \ge 0$ on $[a, b]$. Also, look at Exercise 13 below: the two waves $\sin(\omega t)$ and $\cos(2\omega t)$ have zero product integral over one period (*orthogonality*). Because of this orthogonality, the mean square of an audio signal composed of many frequencies equals the sum of the squared RMS amplitudes of its individual frequency components (Parseval's theorem)!
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. To prove the weighted MVT: since $m \le f(x) \le M$ and $g(x) \ge 0$, we have $m\int_a^b g \le \int_a^b fg \le M\int_a^b g$. If $\int_a^b g > 0$, dividing by $\int_a^b g$ and applying the Intermediate Value Theorem yields $c \in [a, b]$ with $f(c) = \dfrac{\int_a^b f(x)g(x)\,dx}{\int_a^b g(x)\,dx}$.

</details>

**Supplementary Exercises (Demidovich Style).**

10. Find the average value of $f(x)=x e^{-x^2}$ on $[0,2]$ and write the equation satisfied by $c\in(0,2)$ in the Mean Value Theorem for Integrals.
11. Compute the average value and RMS value of $f(x)=\cos^2 x$ on $[0,\pi]$.
12. A full-wave rectified voltage has waveform $v(t)=V_0\lvert\sin(\omega t)\rvert$. Compute its average and RMS values on $[0, \pi/\omega]$.
13. Let $f(t)=A\sin(\omega t)+B\cos(2\omega t)$ on one period $[0, 2\pi/\omega]$. Prove that $f_{\text{rms}}=\sqrt{\dfrac{A^2+B^2}{2}}$.
14. Find the average distance from a uniformly chosen point on $[0,L]$ to an endpoint, and to the midpoint.
15. Let $f$ be continuous on $[a,b]$ with $m=\min_{[a,b]} f$ and $M=\max_{[a,b]} f$. Prove that $(f_{\text{rms}})^2 - (\bar{f})^2 \le \dfrac{(M-m)^2}{4}$.
{: start="10"}

<details markdown="1">
<summary>Answers and Hints (Demidovich)</summary>

10. $\bar{f}=\dfrac{1}{2}\int_0^2 x e^{-x^2}\,dx = \dfrac{1-e^{-4}}{4}$, and $c\in(0,2)$ satisfies $c e^{-c^2}=\dfrac{1-e^{-4}}{4}$.
11. $\bar{f}=\dfrac{1}{\pi}\int_0^\pi\cos^2 x\,dx = \dfrac{1}{2}$; $f_{\text{rms}}=\sqrt{\dfrac{1}{\pi}\int_0^\pi\cos^4 x\,dx} = \sqrt{\dfrac{3}{8}}=\dfrac{\sqrt{6}}{4}$.
12. $V_{\text{avg}}=\dfrac{\omega}{\pi}\int_0^{\pi/\omega} V_0\sin(\omega t)\,dt = \dfrac{2V_0}{\pi}$; $V_{\text{rms}}=\sqrt{\dfrac{\omega}{\pi}\int_0^{\pi/\omega} V_0^2\sin^2(\omega t)\,dt}=\dfrac{V_0}{\sqrt{2}}$.
13. Since $\int_0^{2\pi/\omega}\sin(\omega t)\cos(2\omega t)\,dt=0$, the mean square is $\dfrac{A^2}{2}+\dfrac{B^2}{2}$, giving $f_{\text{rms}}=\sqrt{\dfrac{A^2+B^2}{2}}$.
14. To an endpoint: $\dfrac{1}{L}\int_0^L x\,dx = \dfrac{L}{2}$. To the midpoint: $\dfrac{1}{L}\int_0^L \left\lvert x-\dfrac{L}{2}\right\rvert dx = \dfrac{L}{4}$.
15. Averaging $(M-f(x))(f(x)-m)\ge 0$ over $[a,b]$ gives $(f_{\text{rms}})^2 - (\bar{f})^2 \le (M-\bar{f})(\bar{f}-m) \le \dfrac{(M-m)^2}{4}$.
{: start="10"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Average value:** $\bar f=\tfrac{1}{b-a}\int_a^b f(x)\,dx$ — the height of a rectangle with the same signed area as the region under the graph.
- **Mean Value Theorem for Integrals:** If $f$ is continuous on $[a,b]$, there exists $c\in[a,b]$ with $f(c)=\bar f$ (equivalent to Lagrange's MVT for an antiderivative).
- **RMS value:** $f_{\text{rms}}=\sqrt{\tfrac{1}{b-a}\int_a^b f(x)^2\,dx}$; for a sine wave, $V_{\text{rms}} = V_0/\sqrt{2}$ ($220\text{ V}$ mains peaks at $311\text{ V}$).
- **Statistics & ML link:** $f_{\text{rms}}^2 - \bar f^2 \ge 0$ is the variance; MSE and RMSE are integral averages of the residuals.
</div>
