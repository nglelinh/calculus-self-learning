---
layout: post
title: "Applications in economics and science"
chapter: '06'
order: 5
lang: en
categories:
- chapter06
lesson_type: required
excerpt: "Consumer and producer surplus, the future value of an income stream, total change from a rate, blood flow and the dye dilution method."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- find the market equilibrium, consumer surplus ($CS$), and producer surplus ($PS$);
- compute the present value ($PV$) and future value ($FV$) of a continuous income stream;
- compute total accumulated change from a rate of change (charge, water inflow, population, emissions);
- set up integrals for fluid flow in a cylindrical pipe (Poiseuille's law) and cardiac output, and understand the idea behind *integrated gradients* in machine learning.

</div>

## 1. Opening Problem: Three Questions from Three Different Worlds

Consider three real-world problems:

1. **Economics:** In an agricultural market, the equilibrium price is $50$ thousand VND/kg. Some buyers would willingly pay up to $100$ thousand VND/kg if supply were scarce, while the marginal buyer pays exactly $50$ thousand VND/kg. What is the total "savings" enjoyed by all buyers combined?
2. **Finance:** You deposit $10$ million VND/year continuously for $5$ years at a continuously compounded interest rate of $6\%$ per year. How much money (principal plus interest) do you have after $5$ years?
3. **Biomedicine:** To measure cardiac output without surgery, a doctor injects $3\text{ mg}$ of dye into a vein and records its arterial concentration over $10$ seconds. How can we determine the blood flow rate through the heart from that concentration curve?

At first glance, economics, finance, and medicine seem unrelated. Yet all three are solved by a single principle from the Fundamental Theorem of Calculus (lesson 04_03): **the integral of a rate of change (or marginal value) equals the total accumulated change**.

## 2. Economic and Physical Intuition

![Consumer and producer surplus]({{ site.baseurl }}/img/chapter06/06_05_consumer_producer_surplus.svg)
*At equilibrium $(Q^*, P^*)$, the blue area is Consumer Surplus ($\text{CS}$) and the green area is Producer Surplus ($\text{PS}$).*

1. **Surplus on supply and demand curves:** The demand curve $p = D(q)$ gives the maximum price buyers will pay for the $q$-th unit; the supply curve $p = S(q)$ gives the minimum price sellers will accept. For each small quantity $dq$ traded at the market price $p^*$, buyers save $\bigl(D(q) - p^*\bigr)\,dq$ and sellers gain extra profit $\bigl(p^* - S(q)\bigr)\,dq$. Summing from $0$ to the equilibrium quantity $q^*$ gives the areas of the two regions between the demand/supply curves and the horizontal price line $p = p^*$.
2. **Cash flows and continuous discounting:** A small payment $R(t)\,dt$ received at time $t$ does not have the same value as cash today because money earns exponential interest. To discount it back to $t = 0$, multiply by $e^{-rt}$; to compound it forward to the horizon $T$, multiply by $e^{r(T-t)}$.
3. **Fluid flow across a circular cross-section:** Blood flowing through a vessel experiences friction against the wall, so its velocity is $0$ at the wall and fastest at the centre. Partition the circular cross-section of radius $R$ into infinitely many **concentric rings** of radius $r$ and width $dr$, each having area $2\pi r\,dr$. On each thin ring, the velocity $v(r)$ is nearly constant, so the flow through the ring is $v(r)\cdot 2\pi r\,dr$.

## 3. Pattern Exploration: The Fourth-Power Impact in Poiseuille's Law

<div class="textbook-example" markdown="1">
**Experiment 1 (How does narrowing a blood vessel affect flow?).** By Poiseuille's law (proved in Section 5), blood flow $F$ through a vessel is proportional to the **fourth power** of its radius ($F \propto R^4$) when the pressure drop $P$ is held constant:

| Radius narrowing | Remaining radius $R/R_0$ | Remaining flow $(R/R_0)^4$ | Flow reduction | Pressure multiplier to maintain flow |
|---|---|---|---|---|
| $0\%$ (normal) | $1.00$ | $100.0\%$ | $0\%$ | $1.00\times$ |
| $10\%$ | $0.90$ | $65.6\%$ | $-34.4\%$ | $1.52\times$ |
| $20\%$ | $0.80$ | $41.0\%$ | $-59.0\%$ | $2.44\times$ |
| $30\%$ | $0.70$ | $24.0\%$ | $-76.0\%$ | $4.17\times$ |
| $50\%$ | $0.50$ | $6.25\%$ | $-93.75\%$ | $16.00\times$ |

Answer these $3$ exploration questions:
1. Why does halving the vessel radius ($50\%$ narrowing) slash blood flow by nearly $94\%$?
2. To keep blood flow unchanged when a vessel narrows by $30\%$, by what factor must the heart increase blood pressure?
3. Where does the $R^4$ power come from in the integral over concentric rings $2\pi r\,dr$?

<details markdown="1">
<summary>Experiment analysis hints</summary>

1. Because $0.5^4 = \tfrac{1}{16} = 0.0625$: narrowing the radius reduces the cross-sectional area by $R^2$, *and* increased wall friction simultaneously reduces the average velocity by another factor of $R^2$!
2. The heart must pump $1 / 0.2401 \approx 4.17$ times harder — explaining why arterial plaque is a leading cause of hypertension and heart failure.
3. The ring area contributes $r\,dr$ (which integrates to $R^2$), and the parabolic velocity profile $v(r) \propto (R^2 - r^2)$ contributes another factor of $R^2$, yielding $R^4$ overall.

</details>
</div>

## 4. Rigorous Definitions and Theorems

<div class="textbook-definition" markdown="1">
**Definition 1 (Consumer and producer surplus).** Let the demand curve $p = D(q)$ and supply curve $p = S(q)$ intersect at the market equilibrium $(q^*, p^*)$ (where $D(q^*) = S(q^*) = p^*$). Then:

$$CS = \int_0^{q^*} \bigl(D(q) - p^*\bigr)\,dq, \qquad PS = \int_0^{q^*} \bigl(p^* - S(q)\bigr)\,dq.$$
</div>

<div class="textbook-definition" markdown="1">
**Definition 2 (Present and future value of an income stream).** For a continuous cash flow at rate $R(t)$ (currency/year) over $[0, T]$ with continuous interest rate $r$:

$$PV = \int_0^T R(t)e^{-rt}\,dt, \qquad FV = \int_0^T R(t)e^{r(T-t)}\,dt = e^{rT}PV.$$
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Total accumulated change & Poiseuille's law).**
- **Total change from a rate:** $\int_a^b F'(t)\,dt = F(b) - F(a)$.
- **Poiseuille's law:** In a cylindrical tube of radius $R$, length $\ell$, pressure difference $P$, and viscosity $\eta$, with laminar velocity profile $v(r) = \dfrac{P}{4\eta\ell}(R^2 - r^2)$, the volume flow rate is:
  $$F = \frac{\pi P R^4}{8\eta\ell}.$$
</div>

## 5. Proofs and Mathematical Essence: "Why Does It Work?"

<div class="textbook-proof" markdown="1">
**Proof of Poiseuille's law and the cardiac output formula.**

1. **Blood flow:** A ring of radius $r$ and thickness $dr$ has area $2\pi r\,dr$. Integrating over the entire cross-section gives:
   $$F = \int_0^R v(r)\,2\pi r\,dr = \frac{\pi P}{2\eta\ell}\int_0^R (R^2 r - r^3)\,dr = \frac{\pi P}{2\eta\ell}\left[\frac{R^4}{2} - \frac{R^4}{4}\right] = \frac{\pi P R^4}{8\eta\ell}.$$
2. **Cardiac output (conservation of mass):** During a short interval $dt$, the volume of blood passing through the artery is $F\,dt$. If the dye concentration at that instant is $c(t)$, the mass of dye passing through is $dm = F\cdot c(t)\,dt$. Integrating from $t = 0$ to $t = T$ (once all dye has cleared), the total mass must equal the injected dose $A$:
   $$A = \int_0^T F\,c(t)\,dt = F\int_0^T c(t)\,dt \implies F = \frac{A}{\int_0^T c(t)\,dt}.$$
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Market equilibrium).** Let $D(q)=100-0.5q$ and $S(q)=20+0.3q$ (thousand VND). Equilibrium: $100-0.5q=20+0.3q \implies q^*=100$, $p^*=50$.

$$CS=\int_0^{100}(50-0.5q)\,dq=5000-2500=2500, \qquad PS=\int_0^{100}(30-0.3q)\,dq=3000-1500=1500$$

(thousand VND). Total social welfare is $4000$ thousand VND. A tax or price ceiling shifts $q$ away from $q^*$ and lowers this total; the lost welfare is called *deadweight loss*.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Continuous income stream).** Saving $10$ million VND/year steadily for $5$ years at $6\%$ continuous interest:

$$FV=\int_0^5 10e^{0.06(5-t)}\,dt=\frac{10}{0.06}\left(e^{0.3}-1\right)\approx 58.31\ \text{million VND},$$

compared with $50$ million VND deposited in principal.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Total change from a rate).**
- **Water:** Water flows into a tank at $2+\sin t$ (litres/min). In the first $\pi$ minutes, the inflow is $\int_0^\pi(2+\sin t)\,dt=2\pi+2\approx 8.28$ litres.
- **Electric charge:** $Q=\int_{t_1}^{t_2}i(t)\,dt$ (lesson 05_02).
- **Population:** With birth rate $b(t)$ and death rate $d(t)$ (people/year), the net population change over $[0,T]$ is $\int_0^T\bigl(b(t)-d(t)\bigr)\,dt$.
</div>

## 6. Applications

### Group A – Economics and Finance

- **Price and tax policy analysis:** Demand $D(q)$ and supply $S(q)$ curves measure total welfare $CS + PS$ as well as the deadweight loss caused by taxes, price ceilings, or price floors.
- **Asset and cash-flow valuation:** The formula $PV = \int_0^T R(t)e^{-rt}\,dt$ is the continuous-time foundation of *Discounted Cash Flow (DCF)* valuation in corporate finance.

### Group B – Biomedicine and Machine Learning

- **Cardiac output (dye dilution):** Inject $A=3\text{ mg}$ of dye into a vein and measure arterial concentration $c(t)=\tfrac{t(10-t)}{5}\text{ mg/L}$ on $[0,10]$ seconds. Since $\int_0^{10}c(t)\,dt=\tfrac{100}{3}$, the cardiac output is:
  $$F = \frac{3}{100/3} = 0.09\ \text{L/s} = 5.4\ \text{L/min},$$
  well within the normal resting range for an adult.
- **Machine learning (Integrated Gradients):** To explain why a model predicts $F(x)$, *Integrated Gradients* (Sundararajan et al., 2017) compares the input $x$ to a baseline $x'$ (such as a completely black image) by integrating the derivative along the straight line from $x'$ to $x$. In one variable:
  $$\text{IG} = (x-x')\int_0^1 F'\bigl(x'+\alpha(x-x')\bigr)\,d\alpha = F(x)-F(x')$$
  (by substitution and the Fundamental Theorem). The completeness property — "feature attributions sum to the change in output" — is literally the Fundamental Theorem of Calculus!

## 7. Exercises and Extensions

**Tier 1 – Computational.**

1. Demand $D(q)=50-q^2$, market price $p^*=25$. Find the consumer surplus.
2. Demand $D(q)=120-2q$, supply $S(q)=3q$. Find the equilibrium, $CS$, and $PS$.
3. A factory emits pollutant at rate $r(t)=50e^{-0.1t}$ (tonnes/year). Find the total emitted in the first $10$ years, and the total if it continues forever.
4. An income stream $R(t)=20e^{0.03t}$ (million VND/year) lasts $10$ years at $8\%$ continuous interest. Find its present value.

<details markdown="1">
<summary>Tier 1 Answers</summary>

1. $q^*=5$; $CS=\int_0^5(25-q^2)\,dq=125-\tfrac{125}{3}=\tfrac{250}{3}\approx 83.3$.
2. $q^*=24$, $p^*=72$. $CS=\tfrac{1}{2}\cdot 24\cdot 48=576$, $PS=\tfrac{1}{2}\cdot 24\cdot 72=864$.
3. $\int_0^{10}50e^{-0.1t}\,dt=500(1-e^{-1})\approx 316$ tonnes; forever: $500$ tonnes.
4. $PV=\int_0^{10}20e^{-0.05t}\,dt=400(1-e^{-0.5})\approx 157.4$ million VND.

</details>

**Tier 2 – Conceptual.**

5. In the present-value formula $PV = \int_0^T R(t)e^{-rt}\,dt$, if the interest rate $r$ increases, does $PV$ increase or decrease? Explain the financial meaning of this change.
{: start="5"}

<details markdown="1">
<summary>Tier 2 Answers</summary>

5. As $r$ increases, $e^{-rt}$ decreases for all $t > 0$, so $PV$ **decreases**. Financially, a higher interest rate means money today grows faster, so a fixed future cash flow is worth less in today's terms.

</details>

**Tier 3 – Analytical & Proofs.**

6. *(Advanced)* Lorenz curve $L(p)=p^2$. Find the Gini coefficient $G=1-2\int_0^1 L(p)\,dp$. For $L(p)=p^k$ ($k \ge 1$), what is the Gini coefficient, and when is it $0$?
7. *(Advanced)* By Poiseuille's law, by what percentage must a vessel's radius grow to double the flow (at the same pressure difference)?
{: start="6"}

<details markdown="1">
<summary>Tier 3 Hints</summary>

6. $G=1-\tfrac{2}{3}=\tfrac{1}{3}$. For $p^k$: $G=1-\tfrac{2}{k+1}=\tfrac{k-1}{k+1}$, which equals $0$ when $k=1$ (perfect income equality).
7. $R^4$ doubles, so $R$ increases by a factor of $2^{1/4}\approx 1.189$, an increase of roughly $19\%$.
{: start="6"}

</details>

**Tier 4 – Comparative & Critical Thinking.**

8. *(Critical thinking)* Suppose a market starts at equilibrium $(q^*, p^*)$ as in Example 1 ($D(q)=100-0.5q$, $S(q)=20+0.3q$, $q^*=100$, $p^*=50$), and the government imposes a price ceiling $p_{\text{max}} = 41$. At this price, sellers only supply $q = 70$ units. Compare the new total welfare $CS + PS$ (integrated from $0$ to $70$) with the original $4000$ to compute the *deadweight loss*.
{: start="8"}

<details markdown="1">
<summary>Tier 4 Hints</summary>

8. At $q = 70$, the demand price is $D(70) = 65$ and the supply price is $S(70) = 41$. Reducing quantity from $100$ to $70$ removes the welfare triangle between $q = 70$ and $q = 100$ of base $(65 - 41) = 24$ and height $(100 - 70) = 30$, so the deadweight loss is $\int_{70}^{100} \bigl(D(q) - S(q)\bigr)\,dq = \tfrac{1}{2}\cdot 24\cdot 30 = 360$ thousand VND.

</details>

**Tier 5 – Exploratory.**

9. *(Further reading: Perpetuities and Improper Integrals)* In finance, a scholarship endowment pays out a constant stream $R(t) = C$ (million VND/year) forever under a continuous interest rate $r > 0$. Use the improper integral $\int_0^\infty C e^{-rt}\,dt$ to find the principal $PV$ needed today to fund the endowment. (Notice the parallel with an infinite geometric series!)
{: start="9"}

<details markdown="1">
<summary>Tier 5 Hints</summary>

9. $PV = \lim_{T\to\infty}\int_0^T C e^{-rt}\,dt = \dfrac{C}{r}$. For example, to fund a $100$ million/year scholarship forever at $5\%$/year interest, the endowment needs $100 / 0.05 = 2000$ million ($2$ billion VND).

</details>

## Demidovich Problem Set (Chapter 6)

Ten Geometric & Physical Applications of Integrals from Demidovich (Ch. 5, Sec. 7–12):

1. Find the area bounded by $y = x^2$ and $y = \sqrt{x}$.
2. Find the area bounded by $y^2 = 2x$ and $y = x - 4$.
3. Find the area under one arch of the cycloid $x = a(t - \sin t)$, $y = a(1 - \cos t)$.
4. Find the area enclosed by the cardioid $r = a(1 + \cos\varphi)$.
5. Find the arc length of $y = x^2$ from $x = 0$ to $x = 1$.
6. Find the total arc length of the astroid $x^{2/3} + y^{2/3} = a^{2/3}$.
7. Find the volume formed by revolving $y = \sin x$ ($0 \le x \le \pi$) about the $x$-axis.
8. Derive the surface area of a sphere of radius $R$ by revolving a semicircle about the $x$-axis.
9. Find the centroid of a uniform semicircular disc of radius $R$ lying above the $x$-axis.
10. Find the work to pump all water out of an inverted cone of radius $R$ and height $H$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 6)</summary>

1. $\int_0^1(\sqrt{x}-x^2)\,dx = \dfrac{1}{3}$.
2. Intersections at $y = -2, y = 4$: $\int_{-2}^4(y+4 - y^2/2)\,dy = 18$.
3. $3\pi a^2$.
4. $\tfrac{1}{2}\int_0^{2\pi} a^2(1+\cos\varphi)^2\,d\varphi = \dfrac{3\pi a^2}{2}$.
5. $\int_0^1 \sqrt{1+4x^2}\,dx = \dfrac{\sqrt{5}}{2} + \dfrac{1}{4}\ln(2+\sqrt{5})$.
6. $6a$.
7. $\pi\int_0^\pi \sin^2 x\,dx = \dfrac{\pi^2}{2}$.
8. $4\pi R^2$.
9. $(0, \tfrac{4R}{3\pi})$.
10. $\tfrac{1}{12}\pi\rho g R^2 H^2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **Unifying principle:** The integral of a rate of change (or marginal value) equals the total accumulated change.
- **Economics & finance:** $CS=\int_0^{q^*}(D(q)-p^*)\,dq$, $PS=\int_0^{q^*}(p^*-S(q))\,dq$; continuous cash flows $PV=\int_0^T R(t)e^{-rt}\,dt$, $FV=e^{rT}PV$.
- **Biomedicine:** Flow in a pipe is integrated over rings $2\pi r\,dr$, giving Poiseuille's $F \propto R^4$; cardiac output is $F = A / \int_0^T c(t)\,dt$.
- **Machine learning:** *Integrated gradients* uses the Fundamental Theorem of Calculus to attribute feature contributions so they sum exactly to $F(x) - F(x')$.
</div>
