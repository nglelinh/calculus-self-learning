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

- find the market equilibrium, consumer surplus and producer surplus;
- compute the present and future value of a continuous income stream;
- compute total change from a rate of change (charge, water, population);
- set up integrals for flow in a pipe and for cardiac output.

</div>

## Why this lesson

The fundamental theorem (lesson 04_03) has a very practical reading: **the integral of a rate of change is the total change**,

$$\int_a^bF'(t)\,dt=F(b)-F(a).$$

The rate may be a marginal cost, a cash flow, a current, a water flow or a growth rate. This lesson collects common applications outside geometry and mechanics.

## Consumer and producer surplus

The demand curve $p=D(q)$ gives the price buyers are willing to pay for the $q$-th unit; the supply curve $p=S(q)$ gives the price sellers accept for the $q$-th unit. At equilibrium $(q^*,p^*)$, $D(q^*)=S(q^*)=p^*$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Surplus).**

$$CS=\int_0^{q^*}\bigl(D(q)-p^*\bigr)\,dq,\qquad PS=\int_0^{q^*}\bigl(p^*-S(q)\bigr)\,dq .$$

</div>

$CS$ is the total "saving" of buyers who would have paid more than $p^*$; $PS$ is the total "extra profit" of sellers who would have accepted less than $p^*$. On the graph they are the regions between the demand (supply) curve and the horizontal line $p=p^*$.

<div class="textbook-example" markdown="1">
**Example 1.** $D(q)=100-0.5q$, $S(q)=20+0.3q$ (thousand VND). Equilibrium: $100-0.5q=20+0.3q$, so $q^*=100$, $p^*=50$.

$$CS=\int_0^{100}(50-0.5q)\,dq=5000-2500=2500,\qquad PS=\int_0^{100}(30-0.3q)\,dq=3000-1500=1500$$

(thousand VND). Total welfare is $4000$. A tax or a price ceiling moves $q$ away from $q^*$ and lowers this total; the loss is called deadweight loss.
</div>

## Continuous income streams

A cash flow at rate $R(t)$ (VND/year) with continuous interest rate $r$. The small amount $R(t)\,dt$ received at time $t$ has present value $R(t)e^{-rt}\,dt$ and value $R(t)e^{r(T-t)}\,dt$ at time $T$.

<div class="textbook-definition" markdown="1">
**Definition 2.**

$$PV=\int_0^TR(t)e^{-rt}\,dt,\qquad FV=\int_0^TR(t)e^{r(T-t)}\,dt=e^{rT}PV .$$

</div>

<div class="textbook-example" markdown="1">
**Example 2.** Saving 10 million VND/year steadily for 5 years at 6% continuous interest:

$$FV=\int_0^510e^{0.06(5-t)}\,dt=\frac{10}{0.06}\left(e^{0.3}-1\right)\approx58.31\ \text{million VND},$$

compared with 50 million deposited.
</div>

## Total change from a rate

<div class="textbook-example" markdown="1">
**Example 3.**

- **Water.** Water flows into a tank at $2+\sin t$ (litres/min). In the first $\pi$ minutes the inflow is $\int_0^\pi(2+\sin t)\,dt=2\pi+2\approx8.28$ litres.
- **Charge.** $Q=\int_{t_1}^{t_2}i(t)\,dt$ (lesson 05_02).
- **Population.** With birth rate $b(t)$ and death rate $d(t)$ (people/year), the change in population over $[0,T]$ is $\int_0^T\bigl(b(t)-d(t)\bigr)\,dt$.
</div>

## Applications in biomedicine and machine learning

**Blood flow (Poiseuille's law).** In a vessel of radius $R$ and length $\ell$, with pressure difference $P$ and viscosity $\eta$, blood at distance $r$ from the axis moves at $v(r)=\dfrac{P}{4\eta\ell}(R^2-r^2)$. The ring of radius $r$ and width $dr$ has area $2\pi r\,dr$, so the flow is

$$F=\int_0^Rv(r)\,2\pi r\,dr=\frac{\pi P}{2\eta\ell}\int_0^R(R^2r-r^3)\,dr=\frac{\pi PR^4}{8\eta\ell}.$$

Flow is proportional to $R^4$: a vessel narrowed by 10% carries about 34% less blood.

**Cardiac output (dye dilution).** Inject $A$ mg of dye into a vein and measure the concentration $c(t)$ in an artery. The cardiac output $F$ (litres/second) satisfies $A=F\int_0^Tc(t)\,dt$. With $A=3$ mg and $c(t)=\tfrac{t(10-t)}5$ mg/L on $[0,10]$ seconds: $\int_0^{10}c\,dt=\tfrac{100}3$, so $F=\tfrac{3}{100/3}=0.09$ L/s, i.e. 5.4 L/min, within the normal range for an adult at rest.

**Machine learning: integrated gradients.** To explain a model's prediction $F(x)$, integrated gradients compares with a baseline $x\'$ and integrates the derivative along the segment between them: in one variable, $\text{IG}=(x-x\')\int_0^1F\'\bigl(x\'+\alpha(x-x\')\bigr)\,d\alpha=F(x)-F(x\')$ (substitution and the fundamental theorem). The property "the contributions add up to the change in output" is the fundamental theorem.

## Exercises

**Basic.**

1. Demand $D(q)=50-q^2$, market price $p^*=25$. Find the consumer surplus.
2. Demand $D(q)=120-2q$, supply $S(q)=3q$. Find the equilibrium, $CS$ and $PS$.

<details markdown="1">
<summary>Answers</summary>

1. $q^*=5$; $CS=\int_0^5(25-q^2)\,dq=125-\tfrac{125}3=\tfrac{250}3\approx83.3$.
2. $q^*=24$, $p^*=72$. $CS=\tfrac12\cdot24\cdot48=576$, $PS=\tfrac12\cdot24\cdot72=864$.

</details>

**Intermediate.**

3. A factory emits pollutant at the rate $r(t)=50e^{-0.1t}$ (tonnes/year). Find the total emitted in the first 10 years, and the total if it continues for ever.
4. An income stream $R(t)=20e^{0.03t}$ (million VND/year) lasts 10 years, with continuous interest 8%. Find its present value.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\int_0^{10}50e^{-0.1t}\,dt=500(1-e^{-1})\approx316$ tonnes; for ever: $500$ tonnes.
4. $PV=\int_0^{10}20e^{-0.05t}\,dt=400(1-e^{-0.5})\approx157.4$ million VND.
{: start="3"}

</details>

**Advanced.**

5. Lorenz curve $L(p)=p^2$. Find the Gini coefficient $G=1-2\int_0^1L$. What is the Gini coefficient for $L(p)=p^k$, and when is it 0?
6. By Poiseuille's law, by what percentage must a vessel's radius grow to double the flow (same pressure difference)?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $G=1-\tfrac23=\tfrac13$. For $p^k$: $G=1-\tfrac2{k+1}=\tfrac{k-1}{k+1}$, which is 0 when $k=1$ (perfect equality).
6. $R^4$ doubles, so $R$ grows by a factor $2^{1/4}\approx1.189$, about 19%.
{: start="5"}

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
8. Derive the surface area of a sphere of radius $R$ by revolving a semicircle.
9. Find the centroid of a uniform semicircular disk of radius $R$.
10. Find the work to pump all water out of an inverted cone of radius $R$ and height $H$.

<details markdown="1">
<summary>Answers & Hints (Demidovich Ch. 6)</summary>

1. $1/3$.
2. $18$.
3. $3\pi a^2$.
4. $\frac{3}{2}\pi a^2$.
5. $\frac{\sqrt{5}}{2} + \frac{1}{4}\ln(2 + \sqrt{5})$.
6. $6a$.
7. $\pi^2/2$.
8. $4\pi R^2$.
9. $(0, 4R/(3\pi))$.
10. $\frac{1}{12}\pi\rho g R^2 H^2$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The integral of a rate of change is the total change.
- $CS=\int_0^{q^*}(D-p^*)$, $PS=\int_0^{q^*}(p^*-S)$.
- Continuous cash flows: $PV=\int Re^{-rt}\,dt$, $FV=e^{rT}PV$.
- Flow in a pipe: integrate the velocity over rings $2\pi r\,dr$; Poiseuille gives $F\propto R^4$.
- Cardiac output: $F=A/\int c(t)\,dt$.
</div>
