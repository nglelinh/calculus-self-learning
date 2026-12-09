---
layout: post
title: "Conservative fields and potential functions"
chapter: '14'
order: 4
lang: en
categories:
- chapter14
lesson_type: required
excerpt: "The fundamental theorem for line integrals, the equivalence of conservative, path-independent and potential fields with proof, the zero-curl test and the counterexample on the punctured plane; Earth's escape velocity."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- use the fundamental theorem $\int_C\nabla f\cdot dr=f(B)-f(A)$;
- prove that a path-independent field has a potential;
- check $P_y=Q_x$ and find a potential by integrating one variable at a time;
- recognise the role of the domain (the counterexample of a field swirling around the origin).

</div>

## Why this lesson

Example 3 of lesson 14_03 showed that the work of gravity depends only on the start and end points. Such fields are called conservative, and they have a "potential energy". Recognising a conservative field reduces a line integral to a subtraction, and underlies the law of conservation of energy.

## The fundamental theorem

![Path independence in a conservative field]({{ site.baseurl }}/img/chapter14/14_04_conservative_field_potential.svg)
*For a conservative field $\mathbf{F} = \nabla f$, line integrals along $C_1$ and $C_2$ from $A$ to $B$ both equal $f(B) - f(A)$.*

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f$ has continuous partial derivatives and $C$ is a piecewise smooth curve from $A$ to $B$, then

$$\int_C\nabla f\cdot dr=f(B)-f(A).$$

</div>

<div class="textbook-proof" markdown="1">
**Proof.** By the chain rule, $\tfrac{d}{dt}f(r(t))=\nabla f(r(t))\cdot r\'(t)$. So $\int_a^b\nabla f(r(t))\cdot r\'(t)\,dt=f(r(b))-f(r(a))$ by the fundamental theorem of calculus. For a piecewise smooth path, add the pieces; the intermediate values cancel.
</div>

<div class="textbook-definition" markdown="1">
**Definition.** A field $F$ on an open connected region $D$ is **conservative** if $F=\nabla f$ for some function $f$, called a **potential function** (in physics the potential energy is usually $-f$).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2.** For $F$ continuous on an open connected region $D$, the following are equivalent:

1. $F$ is conservative;
2. $\int_CF\cdot dr$ depends only on the endpoints of $C$;
3. $\oint_CF\cdot dr=0$ for every closed curve $C$ in $D$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** (1)⇒(2) is theorem 1. (2)⇔(3): a closed curve consists of a path $C_1$ from $A$ to $B$ and a path $-C_2$ back; $\oint=\int_{C_1}-\int_{C_2}$, which is 0 exactly when the two integrals agree.

(2)⇒(1): fix $A\in D$ and let $f(X)=\int_A^XF\cdot dr$ along any path in $D$ (well defined by (2)). For $X=(x,y)$ and small $h$, go to $X$ and then along the horizontal segment to $(x+h,y)$ (inside $D$ because $D$ is open):

$$\frac{f(x+h,y)-f(x,y)}h=\frac1h\int_0^hP(x+s,y)\,ds\to P(x,y),$$

by the fundamental theorem of calculus and continuity of $P$. So $f_x=P$; with a vertical segment, $f_y=Q$.
</div>

## The curl test

If $F=(P,Q)=\nabla f$ with $f$ having continuous second partial derivatives, then by Schwarz's theorem $P_y=f_{xy}=f_{yx}=Q_x$. In space the condition is $\operatorname{curl}F=0$ (lesson 14_01). The condition is **necessary**, but it is **sufficient only on regions without holes** (simply connected); lesson 14_05 proves this with Green's theorem.

<div class="textbook-example" markdown="1">
**Example 1.** $F=(2xy+1,\ x^2+3y^2)$. $P_y=2x=Q_x$. Integrating $P$ in $x$: $f=x^2y+x+g(y)$; comparing $f_y=x^2+g\'(y)$ with $Q$: $g\'=3y^2$, $g=y^3$. So $f=x^2y+x+y^3$, and every integral from $(0,0)$ to $(1,2)$ equals $f(1,2)-f(0,0)=2+1+8=11$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A counterexample).** $F=\Big(\dfrac{-y}{x^2+y^2},\dfrac{x}{x^2+y^2}\Big)$ on the plane without the origin. A direct computation gives $Q_x=P_y=\dfrac{y^2-x^2}{(x^2+y^2)^2}$. But on the unit circle $F=(-\sin t,\cos t)$ and $F\cdot r\'=1$, so $\oint F\cdot dr=2\pi\ne0$: $F$ is not conservative. Locally $F=\nabla\theta$ (the polar angle), but $\theta$ grows by $2\pi$ on each turn around the origin, so it is not single-valued on the whole region. The hole at the origin is to blame.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Escape velocity).** Gravity $F=-GMm\,\dfrac{r}{\lVert r\rVert^3}=\nabla\Big(\dfrac{GMm}{\lVert r\rVert}\Big)$. The work from the surface ($\lVert r\rVert=R$) to infinity is $0-\dfrac{GMm}R$. To escape, the initial kinetic energy must pay for it: $\tfrac12mv^2=\dfrac{GMm}R$, $v=\sqrt{2GM/R}$. With $GM=3.986\times10^{14}\,\text{m}^3/\text{s}^2$ and $R=6.371\times10^6$ m: $v\approx11.2$ km/s.
</div>

## Application: conservation of energy

If $F=-\nabla V$ and $m\ddot r=F$, then $\tfrac{d}{dt}\big(\tfrac12m\lVert\dot r\rVert^2+V(r)\big)=m\dot r\cdot\ddot r+\nabla V\cdot\dot r=\dot r\cdot(F-F)=0$: kinetic plus potential energy is constant. In machine learning, the field $-\nabla L$ of continuous gradient descent (gradient flow) is conservative; $L$ strictly decreases along trajectories ($\tfrac{d}{dt}L=-\lVert\nabla L\rVert^2$), so trajectories cannot loop.

## Exercises

**Basic.**

1. Is $F=(3x^2y,\ x^3+2y)$ conservative? If so, find a potential.
2. Compute $\int_C e^x\cos y\,dx-e^x\sin y\,dy$ from $(0,0)$ to $(1,\pi)$.

<details markdown="1">
<summary>Answers</summary>

1. $P_y=3x^2=Q_x$; $f=x^3y+y^2$.
2. $f=e^x\cos y$: $e\cdot(-1)-1=-e-1$.

</details>

**Intermediate.**

3. $F=(yz,\ xz,\ xy+2z)$. Find a potential and the work from $(0,0,0)$ to $(1,1,2)$.
4. Is $F=(y,-x)$ conservative? Check in two ways.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $f=xyz+z^2$; work $=2+4=6$.
4. No: $P_y=1\ne Q_x=-1$; and $\oint$ over the unit circle is $-2\pi$ (lesson 14_03, exercise 3).
{: start="3"}

</details>

**Advanced.**

5. On the half-plane $x>0$, show that the field of example 2 is conservative and find a potential.
6. Prove directly (without Green): if $P_y=Q_x$ on the whole plane, then $f(x,y)=\int_0^xP(s,0)\,ds+\int_0^yQ(x,t)\,dt$ is a potential.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $f=\arctan(y/x)$: $f_x=\tfrac{-y}{x^2+y^2}$, $f_y=\tfrac{x}{x^2+y^2}$.
6. $f_y=Q$ immediately. $f_x=P(x,0)+\int_0^yQ_x(x,t)\,dt=P(x,0)+\int_0^yP_y(x,t)\,dt=P(x,y)$ (differentiating under the integral sign needs $Q_x$ continuous).
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Determine whether $F=(2xy+z^3,\ x^2+2y,\ 3xz^2)$ is conservative on $\mathbb R^3$; if so, find a potential $f$ and evaluate $\int_{(0,0,0)}^{(1,2,1)}F\cdot dr$.
8. Find constants $a,b$ such that $F=(ax^2y+y^3+1,\ x^3+bxy^2-2)$ is conservative, and find its potential function.
9. Show that $F=\left(\dfrac{x}{x^2+y^2+z^2},\ \dfrac{y}{x^2+y^2+z^2},\ \dfrac{z}{x^2+y^2+z^2}\right)$ is conservative on $\mathbb R^3\setminus\lbrace 0\rbrace$ and find a potential function.
10. Evaluate $\int_C\dfrac{x\,dx+y\,dy}{\sqrt{x^2+y^2}}$ along any smooth curve from $(3,4)$ to $(5,12)$ avoiding $(0,0)$.
11. Show that if $F=\nabla f$ is conservative and $C$ lies on a level curve $f(x,y)=c$, then $\int_C F\cdot dr=0$. Explain why geometrically.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $\operatorname{curl}F=0$; $f(x,y,z)=x^2y+xz^3+y^2$. The integral is $f(1,2,1)-f(0,0,0)=2+1+4=7$.
8. $P_y=ax^2+3y^2$ and $Q_x=3x^2+by^2$, so $a=3,b=3$. Potential: $f(x,y)=x^3y+xy^3+x-2y$.
9. Direct differentiation of $f(x,y,z)=\tfrac12\ln(x^2+y^2+z^2)$ gives $\nabla f=F$ on $\mathbb R^3\setminus\lbrace 0\rbrace$.
10. With potential $f(x,y)=\sqrt{x^2+y^2}$, the integral equals $\sqrt{5^2+12^2}-\sqrt{3^2+4^2}=13-5=8$.
11. $\int_A^B F\cdot dr=f(B)-f(A)=c-c=0$. Geometrically, $\nabla f$ is orthogonal to the level curve, so $F\cdot T=0$ everywhere along $C$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- $\int_C\nabla f\cdot dr=f(B)-f(A)$.
- Conservative ⇔ path independent ⇔ zero integral around every closed loop.
- The necessary condition $P_y=Q_x$ ($\operatorname{curl}F=0$) is sufficient on regions without holes.
- To find a potential: integrate $P$ in $x$, then adjust the function of $y$.
</div>
