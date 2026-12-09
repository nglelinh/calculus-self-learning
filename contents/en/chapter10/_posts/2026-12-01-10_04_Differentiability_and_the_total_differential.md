---
layout: post
title: "Differentiability and the total differential"
chapter: '10'
order: 4
lang: en
categories:
- chapter10
lesson_type: required
excerpt: "Differentiability of functions of two variables; it is stronger than having partial derivatives; continuous partial derivatives imply differentiability; the total differential, linear approximation and error propagation."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state the definition of differentiability for a function of two variables;
- explain why having partial derivatives is not enough for differentiability;
- use the sufficient condition: continuous partial derivatives imply differentiability;
- use the total differential $df=f_x\,dx+f_y\,dy$ to approximate and to estimate measurement errors.

</div>

## Why this lesson

In lesson 10_03 the function $\tfrac{xy}{x^2+y^2}$ had both partial derivatives at the origin and was still discontinuous. Partial derivatives only look along the two axis directions, so they cannot tell whether a surface is "smooth" at a point. The right notion is **differentiability**: the surface is well approximated by its tangent plane in **every** direction. It is what the chain rule and the gradient of chapter 11 require.

## The definition

![Total differentiability vs directional smoothness]({{ site.baseurl }}/img/chapter10/10_04_differentiability_error.svg)
*A differentiable function fits a single tangent plane in all directions (left), unlike a function with a crease along $y = x$ (right).*

<div class="textbook-definition" markdown="1">
**Definition.** $f$ is **differentiable** at $(a,b)$ if there are numbers $A$, $B$ with

$$f(a+h,b+k)=f(a,b)+Ah+Bk+\varepsilon(h,k)\sqrt{h^2+k^2},\qquad\varepsilon(h,k)\to0\text{ as }(h,k)\to(0,0).$$

The linear expression $df=A\,dx+B\,dy$ (with $dx=h$, $dy=k$) is the **total differential**.
</div>

In other words, the error of the linear approximation is much smaller than the distance $\sqrt{h^2+k^2}$, just like $f(a+h)=f(a)+f\'(a)h+o(h)$ in one variable (lesson 02_04).

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $f$ is differentiable at $(a,b)$, then $f$ is continuous there, the partial derivatives exist, and $A=f_x(a,b)$, $B=f_y(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Let $(h,k)\to(0,0)$ in the definition: the right side tends to $f(a,b)$, so $f$ is continuous. Take $k=0$: $\tfrac{f(a+h,b)-f(a,b)}h=A+\varepsilon(h,0)\tfrac{\vert h\vert }h\to A$, so $f_x(a,b)=A$. Likewise $f_y(a,b)=B$.
</div>

Consequence: the function $\tfrac{xy}{x^2+y^2}$ ($f(0,0)=0$) is not differentiable at the origin because it is not continuous there.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (A sufficient condition).** If $f_x$, $f_y$ exist near $(a,b)$ and are continuous at $(a,b)$, then $f$ is differentiable at $(a,b)$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** Write the difference in two steps, each changing one variable:

$$f(a+h,b+k)-f(a,b)=\big[f(a+h,b+k)-f(a,b+k)\big]+\big[f(a,b+k)-f(a,b)\big].$$

By the mean value theorem for each one-variable function there are $\theta_1,\theta_2\in(0,1)$ such that the right side equals $f_x(a+\theta_1h,b+k)\,h+f_y(a,b+\theta_2k)\,k$. So the error relative to $f_xh+f_yk$ (evaluated at $(a,b)$) is

$$\big[f_x(a+\theta_1h,b+k)-f_x(a,b)\big]h+\big[f_y(a,b+\theta_2k)-f_y(a,b)\big]k .$$

Divide by $\sqrt{h^2+k^2}$, use $\vert h\vert ,\vert k\vert \le\sqrt{h^2+k^2}$ and the continuity of $f_x$, $f_y$ at $(a,b)$: the quotient tends to 0.
</div>

So every elementary function (polynomials, $e^{xy}$, $\sin(x+y^2)$, …) is differentiable at every point of its domain where its partial derivatives are continuous.

<div class="textbook-example" markdown="1">
**Example 1 (Partial derivatives, continuous, still not differentiable).** $f(x,y)=\sqrt{\vert xy\vert }$. On both axes $f=0$, so $f_x(0,0)=f_y(0,0)=0$; $f$ is continuous. If it were differentiable, the linear approximation at the origin would be $0$. But along $y=x$: $f=\vert x\vert $ while the distance to the origin is $\sqrt2\vert x\vert $, and the ratio $\tfrac1{\sqrt2}$ does not tend to 0. So $f$ is not differentiable at the origin: the graph has "creases" along the diagonals.
</div>

## Linear approximation

$$f(a+\Delta x,b+\Delta y)\approx f(a,b)+f_x(a,b)\,\Delta x+f_y(a,b)\,\Delta y .$$

<div class="textbook-example" markdown="1">
**Example 2.** $\sqrt{3.02^2+3.97^2}$. For $f=\sqrt{x^2+y^2}$ at $(3,4)$: $f=5$, $f_x=\tfrac35$, $f_y=\tfrac45$. The approximation is $5+\tfrac35(0.02)+\tfrac45(-0.03)=4.988$; the true value is $4.98812$.
</div>

## Error propagation

If $x$, $y$ are measured with errors $\vert \Delta x\vert $, $\vert \Delta y\vert $, the error in $f$ is about $\vert f_x\vert \vert \Delta x\vert +\vert f_y\vert \vert \Delta y\vert $. For a product of powers $f=Cx^my^n$, take logarithms and differentiate: $\dfrac{df}f=m\dfrac{dx}x+n\dfrac{dy}y$, so **relative errors add, weighted by the exponents**.

<div class="textbook-example" markdown="1">
**Example 3.** The volume of a cylinder $V=\pi r^2h$ with $r$ off by $1\%$ and $h$ off by $1\%$: $\left\lvert\tfrac{dV}V\right\rvert\le2(1\%)+1\%=3\%$. The radius is worth measuring twice as carefully as the height.
</div>

## Applications

**Physics: measuring gravity with a pendulum.** $g=\dfrac{4\pi^2L}{T^2}$. Measuring $L=1.000$ m (to $0.5\%$) and $T=2.007$ s (to $0.5\%$) gives $g\approx9.80$ m/s². The relative error is $\tfrac{dL}L+2\tfrac{dT}T\le0.5\%+1\%=1.5\%$, about $\pm0.15$ m/s². To do better, concentrate on the period (for example time 20 swings and divide).

**Machine learning: why gradient descent lowers the loss.** By differentiability, for a small step $\Delta w$: $L(w+\Delta w)\approx L(w)+L_{w_1}\Delta w_1+L_{w_2}\Delta w_2$. Choosing $\Delta w_i=-\eta L_{w_i}$ gives $\Delta L\approx-\eta\left(L_{w_1}^2+L_{w_2}^2\right)\le0$. Differentiability is what makes this argument work; for functions with "creases" like example 1 (or ReLU at 0), libraries use one-sided derivatives or subgradients.

## Exercises

**Basic.**

1. Find the total differential of $f=x^2y^3$ and $f=e^x\cos y$.
2. Use linear approximation to estimate $1.98^2\cdot1.01^3$.

<details markdown="1">
<summary>Answers</summary>

1. $2xy^3dx+3x^2y^2dy$; $e^x\cos y\,dx-e^x\sin y\,dy$.
2. At $(2,1)$: $f=4$, $df=4(-0.02)+12(0.01)=0.04$, so $\approx4.04$; the true value is $4.0392$.

</details>

**Intermediate.**

3. A rectangle's sides are measured as $30$ cm and $40$ cm, each with error at most $0.1$ cm. Estimate the error in the area and in the diagonal.
4. Show directly from the definition that $f=x^2+y^2$ is differentiable everywhere.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $dA=40(0.1)+30(0.1)=7$ cm². The diagonal is $d=50$: $dd=\tfrac{30(0.1)+40(0.1)}{50}=0.14$ cm.
4. $f(a+h,b+k)-f(a,b)-2ah-2bk=h^2+k^2$, and $\tfrac{h^2+k^2}{\sqrt{h^2+k^2}}=\sqrt{h^2+k^2}\to0$.
{: start="3"}

</details>

**Advanced.**

5. Let $f(x,y)=\dfrac{x^2y}{x^2+y^2}$, $f(0,0)=0$. Show that $f$ is continuous and has partial derivatives at the origin, but is not differentiable there.
6. Two resistors in parallel have equivalent resistance $R=\dfrac{R_1R_2}{R_1+R_2}$. With $R_1=100\ \Omega$ and $R_2=400\ \Omega$, each off by $1\%$, estimate the error in $R$.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Continuity: $\vert f\vert \le\vert y\vert $. $f_x(0,0)=f_y(0,0)=0$ ($f=0$ on both axes). Along $y=x$: $f=\tfrac x2$, but the linear approximation is 0, and the ratio to $\sqrt2\vert x\vert $ is $\tfrac1{2\sqrt2}\not\to0$.
6. $R=80$. $R_{R_1}=\tfrac{R_2^2}{(R_1+R_2)^2}=0.64$, $R_{R_2}=\tfrac{R_1^2}{(R_1+R_2)^2}=0.04$. $dR\le0.64(1)+0.04(4)=0.8\ \Omega$, i.e. $1\%$.
{: start="5"}

</details>

**Additional (Demidovich style).**

7. Find the total differential $df$ of $f(x, y, z) = x\sin(yz) + \ln(x^2 + y^2)$.
8. Use the total differential to approximate $\sqrt{(3.02)^2 + (3.97)^2}$.
9. Use the total differential to approximate $\arctan\dfrac{1.02}{0.99}$.
10. The volume $V = \pi r^2 h$ of a cylinder is computed from $r = 10$ cm (error at most $0.05$ cm) and $h = 20$ cm (error at most $0.1$ cm). Estimate the maximum relative and absolute errors in $V$.
11. Determine whether $f(x, y) = \sqrt[3]{x^3 + y^3}$ is differentiable at $(0, 0)$.
12. Show that $f(x, y) = (x^2 + y^2)\sin\dfrac{1}{\sqrt{x^2 + y^2}}$ ($f(0, 0) = 0$) is differentiable at $(0, 0)$, even though $f_x$ and $f_y$ are not continuous at $(0, 0)$.
{: start="7"}

<details markdown="1">
<summary>Answers & Hints</summary>

7. $df = \left(\sin(yz) + \frac{2x}{x^2+y^2}\right)dx + \left(xz\cos(yz) + \frac{2y}{x^2+y^2}\right)dy + xy\cos(yz)\,dz$.
8. Take $f(x, y) = \sqrt{x^2 + y^2}$ at $(3, 4)$ with $dx = 0.02$, $dy = -0.03$: $f(3, 4) = 5$, $df = \frac{3(0.02) + 4(-0.03)}{5} = -0.012 \implies \approx 4.988$.
9. Take $f(x, y) = \arctan\frac{x}{y}$ at $(1, 1)$ with $dx = 0.02$, $dy = -0.01$: $f_x(1,1) = \frac{1}{2}$, $f_y(1,1) = -\frac{1}{2} \implies df = 0.015$, giving $\approx \frac{\pi}{4} + 0.015 \approx 0.8004$.
10. $\left\lvert\frac{dV}{V}\right\rvert \le 2\frac{0.05}{10} + \frac{0.1}{20} = 1.5\%$; with $V = 2000\pi$, $\lvert dV\rvert \le 30\pi \approx 94.25\text{ cm}^3$.
11. $f_x(0,0) = f_y(0,0) = 1$. Along $k = h > 0$: $\frac{f(h,h) - h - h}{\sqrt{2}h} = \frac{\sqrt[3]{2} - 2}{\sqrt{2}} \not\to 0$. Thus $f$ is not differentiable at $(0, 0)$.
12. $f_x(0,0) = f_y(0,0) = 0$, and $\frac{\lvert f(h,k)\rvert}{\sqrt{h^2+k^2}} \le \sqrt{h^2+k^2} \to 0 \implies$ differentiable at $(0, 0)$. Yet for $r = \sqrt{x^2+y^2} > 0$, $f_x = 2x\sin\frac{1}{r} - \frac{x}{r}\cos\frac{1}{r}$ has no limit as $(x, y) \to (0, 0)$.
{: start="7"}

</details>

## Demidovich Corner: Euler's Homogeneous Function Theorem

In Demidovich (Ch. 6, Sec. 5), a function $f(x, y)$ is **homogeneous of degree $k$** if $f(tx, ty) = t^k f(x, y)$ for $t > 0$. Differentiating with respect to $t$ at $t = 1$ yields **Euler's identity**:
$$x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} = k\,f(x, y).$$

<div class="textbook-example" markdown="1">
**Demidovich Example.** For $u(x, y) = \arctan\dfrac{x + y}{x - y}$, we have $u(tx, ty) = t^0 u(x, y)$ (degree $k = 0$), so Euler's theorem immediately gives:
$$x u_x + y u_y = 0.$$
</div>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Differentiable: $f(a+h,b+k)=f(a,b)+f_xh+f_yk+o\left(\sqrt{h^2+k^2}\right)$.
- Differentiable implies continuous with partial derivatives; the converse fails (e.g. $\sqrt{\vert xy\vert }$).
- Continuous partial derivatives imply differentiability; elementary functions are differentiable wherever their partials are continuous.
- $df=f_xdx+f_ydy$; for $f=Cx^my^n$ the relative error is $m\tfrac{dx}x+n\tfrac{dy}y$.
</div>
