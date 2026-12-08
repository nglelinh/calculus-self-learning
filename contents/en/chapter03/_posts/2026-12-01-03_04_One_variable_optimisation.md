---
layout: post
title: "One-variable optimisation problems"
chapter: '03'
order: 4
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Building the objective function from a word problem and finding maxima and minima including at the boundary: fencing, the can that uses least material, Snell's law, profit and least squares."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- turn a practical problem into finding the maximum or minimum of a one-variable function on a clearly stated domain;
- find the optimum and check that it is a global maximum or minimum, including at the boundary;
- derive Snell's law of refraction from the principle of least time;
- solve a one-parameter least squares problem, the first step of linear regression.

</div>

## Why this lesson

A soft-drink can holds 330 ml. The manufacturer wants to use as little aluminium as possible. Short and wide, or tall and thin? The problem: among all cylinders of volume 330 cm³, find the one with the smallest surface area. Most "best possible" problems in engineering and economics follow the same procedure.

## The procedure

1. Name the variables, with units. Write the quantity to optimise in terms of them.
2. Use the constraint to reduce to one variable. State the domain of that variable (usually an interval).
3. Find the critical points. On a closed interval, compare with the endpoint values.
4. Show it is a global maximum or minimum: compare values, use the sign of $f\'$, or use convexity (lesson 03_02).
5. Answer the original question, with units, and check it makes sense.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (A single critical point).** Let $f$ be differentiable on an interval $I$ with exactly one critical point $c$ in $I$. If $c$ is a local minimum, it is the global minimum on $I$ (similarly for maxima).
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Suppose some $d\in I$, say $d>c$, has $f(d)<f(c)$. Since $c$ is a local minimum, there is $\delta>0$ with $f(x)\ge f(c)$ on $[c,c+\delta]$. On $[c,d]$, $f$ attains its maximum at some $e$, and $f(e)\ge f(c)>f(d)$, so $e\ne d$. If $e\in(c,d)$, Fermat gives $f\'(e)=0$: a second critical point. If $e=c$, then $f\le f(c)$ on $[c,d]$, which with the above makes $f$ constant on $[c,c+\delta]$, so every point of $(c,c+\delta)$ is critical. Both cases are contradictions.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (Fencing by a river).** 100 m of fence encloses a rectangular plot along a river (the side on the river needs no fence). What is the largest area?

Let $x$ be the side perpendicular to the river. The parallel side is $100-2x$. Area $A(x)=x(100-2x)$, $x\in[0,50]$. $A\'(x)=100-4x=0$ at $x=25$. $A(0)=A(50)=0$, $A(25)=1250$. The largest area is $1250$ m², with dimensions $25\times50$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (The can).** A cylinder of radius $r$ and height $h$ has volume $V=\pi r^2h=330$. Its total surface area is

$$S=2\pi r^2+2\pi rh=2\pi r^2+\frac{2V}r,\qquad r>0 .$$

$S\'(r)=4\pi r-\dfrac{2V}{r^2}=0$ when $r^3=\dfrac V{2\pi}$, i.e. $r=\left(\tfrac{330}{2\pi}\right)^{1/3}\approx3.745$ cm. Then $h=\dfrac V{\pi r^2}=2r\approx7.49$ cm and $S\approx264.4$ cm². $S\'\'=4\pi+\dfrac{4V}{r^3}>0$, so $S$ is convex on $(0,\infty)$ and this is the global minimum.

Conclusion: the can using least material has height equal to its diameter. With $r=3.3$ cm, close to a real can, $S\approx268.4$ cm², only 1.5% above the optimum. Real cans are taller because the lid and base are thicker than the wall, and a slimmer can is easier to hold.
</div>

## Short video

{% include reel.html src="optimal-can.mp4" caption="The most economical can: a cylinder of volume 330 cm³ with changing radius; the surface area is smallest when the height equals the diameter, where A′(r) = 0; A'' > 0 confirming the minimum, lids costing twice as much giving h = 4r, changing the volume while h = 2r stays, comparison with a cube and a sphere, and the flat bottom: a 10% error in the radius costs only about 1% more (silent video, about 3 minutes 12 seconds)." %}

## Applications

**Physics: Snell's law from Fermat's principle.** Light travels from a point $A$ (height $a$ above the water) to a point $B$ (depth $b$ below it), horizontally $d$ apart; its speed is $v_1$ in air and $v_2$ in water. If the ray meets the surface at abscissa $x$, the travel time is

$$T(x)=\frac{\sqrt{a^2+x^2}}{v_1}+\frac{\sqrt{b^2+(d-x)^2}}{v_2} .$$

$T\'(x)=\dfrac{x}{v_1\sqrt{a^2+x^2}}-\dfrac{d-x}{v_2\sqrt{b^2+(d-x)^2}}=\dfrac{\sin\theta_1}{v_1}-\dfrac{\sin\theta_2}{v_2}$, where $\theta_1,\theta_2$ are the angles of incidence and refraction. $T\'=0$ gives $\dfrac{\sin\theta_1}{v_1}=\dfrac{\sin\theta_2}{v_2}$: Snell's law. Both terms of $T$ are convex, so the stationary point is the global minimum.

**Economics: the best price.** Demand $p=100-0.5q$ (thousand VND), cost $C=20q+500$. Profit $P(q)=(100-0.5q)q-20q-500=80q-0.5q^2-500$, $P\'=80-q=0$ at $q=80$, price $p=60$, profit $2700$. $P\'\'=-1<0$, so it is a maximum.

**Machine learning: one-parameter least squares.** Find $w$ so that the line $y=wx$ best fits the data $(1,2),(2,3),(3,7)$, in the sense of minimising $L(w)=\sum(y_i-wx_i)^2$. $L\'(w)=-2\sum x_i(y_i-wx_i)=0$ gives

$$w=\frac{\sum x_iy_i}{\sum x_i^2}=\frac{2+6+21}{1+4+9}=\frac{29}{14}\approx2.071 .$$

$L\'\'=2\sum x_i^2>0$, so this is the global minimum. Multivariable linear regression (chapter 12) does the same with gradients.

## Exercises

**Basic.**

1. Two positive numbers add up to 20. What is their largest possible product?
2. Find the point on the parabola $y=x^2$ closest to $(0,2)$.

<details markdown="1">
<summary>Answers</summary>

1. $x(20-x)$ is largest at $x=10$: product $100$.
2. Minimise $D(x)=x^2+(x^2-2)^2$: $D\'=2x(2x^2-3)=0$, $x=\pm\sqrt{3/2}$. Points $(\pm\sqrt{1.5},\ 1.5)$, distance $\tfrac{\sqrt7}2\approx1.32$.

</details>

**Intermediate.**

3. From a 12 cm square card, cut squares of side $x$ from the corners and fold into an open box. Which $x$ maximises the volume?
4. A window is a rectangle topped by a semicircle, with perimeter 6 m. Which radius gives the largest area?
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $V=x(12-2x)^2$, $x\in[0,6]$. $V\'=(12-2x)(12-6x)=0$ at $x=2$. $V=128$ cm³.
4. Width $2r$, height $h$: $2r+2h+\pi r=6$. $A=2rh+\tfrac12\pi r^2=r(6-2r-\pi r)+\tfrac12\pi r^2$. $A\'=6-4r-\pi r=0$, $r=\tfrac6{4+\pi}\approx0.84$ m.
{: start="3"}

</details>

**Advanced.**

5. Show that for a can of volume $V$ whose lid and base are $k$ times as thick as the wall, material is minimised when $h=2kr$.
6. Generalise least squares: find $b$ minimising $\sum(y_i-b)^2$. What about $\sum\lvert y_i-b\rvert$?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Material is proportional to $M=2k\pi r^2+2\pi rh=2k\pi r^2+\tfrac{2V}r$. $M\'=0$ gives $r^3=\tfrac V{2k\pi}$, i.e. $\pi r^2h=V=2k\pi r^3$, $h=2kr$.
6. $b=\bar y$ (the mean). With absolute values, the derivative (where it exists) is the number of $y_i<b$ minus the number of $y_i>b$; the minimum is at the median.
{: start="5"}

</details>

**Synthesis (Demidovich style).**

7. Find the maximum area of a rectangle inscribed in a semicircle of radius $R$ (two vertices on the diameter, two on the semicircular arc).
8. Find the radius $r$ and height $h$ of the right circular cylinder of maximum volume inscribed in a sphere of radius $R$.
9. A cable runs from station $A$ on a straight shoreline to island $B$, which is $3\text{ km}$ offshore. The point $C$ on the shore closest to $B$ is $5\text{ km}$ from $A$. Laying cable costs $300$ thousand dollars per km on land and $500$ thousand dollars per km underwater. Choose a point $M$ on $AC$ at distance $x$ from $C$ to minimize the total cost.
10. Find the point on the curve $y = \sqrt{x}$ closest to $(4, 0)$.
11. Among all right circular cones of given slant height $l$, find the height $h$ that maximizes the volume.
12. Let $a, b > 0$. Find the minimum value of $f(x) = \dfrac{a}{\sin x} + \dfrac{b}{\cos x}$ on $\left(0, \dfrac{\pi}{2}\right)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. Let half the width be $x \in [0, R]$ and the height be $\sqrt{R^2 - x^2}$. Maximizing $x^2(R^2 - x^2)$ gives $x = \tfrac{R}{\sqrt{2}}$, so the maximum area is $A_{\max} = R^2$.
8. $r^2 = R^2 - \tfrac{h^2}{4}$, $V(h) = \pi\left(R^2 - \tfrac{h^2}{4}\right)h$ for $h \in [0, 2R]$. $V\'(h) = 0 \implies h = \dfrac{2R}{\sqrt{3}}$, $r = R\sqrt{\dfrac{2}{3}}$.
9. Total cost $C(x) = 300(5 - x) + 500\sqrt{x^2 + 9}$ for $x \in [0, 5]$. Solving $C\'(x) = -300 + \tfrac{500x}{\sqrt{x^2+9}} = 0$ gives $x = \dfrac{9}{4} = 2.25\text{ km}$.
10. Minimize $D^2(x) = (x - 4)^2 + x = x^2 - 7x + 16$ ($x \ge 0$): $x = \dfrac{7}{2}$, giving the point $\left(\dfrac{7}{2},\, \sqrt{\dfrac{7}{2}}\right)$ and distance $\dfrac{\sqrt{15}}{2}$.
11. $V(h) = \tfrac{1}{3}\pi(l^2 - h^2)h$ ($0 \le h \le l$). $V\'(h) = \tfrac{1}{3}\pi(l^2 - 3h^2) = 0 \implies h = \dfrac{l}{\sqrt{3}}$.
12. $f\'(x) = -\tfrac{a\cos x}{\sin^2 x} + \tfrac{b\sin x}{\cos^2 x} = 0 \implies \tan x = (a/b)^{1/3}$. Then $\sin x = \tfrac{a^{1/3}}{\sqrt{a^{2/3}+b^{2/3}}}$ and $\cos x = \tfrac{b^{1/3}}{\sqrt{a^{2/3}+b^{2/3}}}$, yielding $f_{\min} = \left(a^{2/3} + b^{2/3}\right)^{3/2}$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Procedure: name variables, write the objective, reduce to one variable with the constraint, state the domain, find critical points, compare with the boundary, answer with units.
- A unique critical point that is a local minimum is the global minimum. For convex functions a stationary point is the global minimum.
- The optimal can has $h=2r$; Snell's law is the condition $T\'=0$; least squares gives $w=\sum x_iy_i/\sum x_i^2$.
</div>
