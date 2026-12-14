---
layout: post
title: "The divergence theorem (Gauss)"
chapter: '15'
order: 5
lang: en
categories:
- chapter15
lesson_type: required
excerpt: "The divergence theorem links the flux through a closed surface with the triple integral of the divergence, proved for simple solids; Gauss's law for a point charge; deriving the continuity equation and the heat equation."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state and prove the divergence theorem for simple solids;
- compute the flux through a closed surface by a triple integral, and vice versa;
- prove Gauss's law for a point charge and any closed surface;
- derive the continuity equation and the heat equation.

</div>

## Why this lesson

Lesson 14_01 said that div is the outward flux per unit volume of a small box. Add up all the small boxes in a solid: the fluxes through shared faces cancel, leaving only the flux through the outer surface. That is the divergence theorem, the main tool for deriving the equations of physics from conservation laws.

## The theorem

![Gauss' divergence theorem]({{ site.baseurl }}/img/chapter15/15_05_gauss_divergence.svg)
*Gauss' divergence theorem equates outward flux across closed surface $\partial E$ to the volume integral of $\operatorname{div}\mathbf{F}$ inside $E$.*

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Gauss).** Let $E$ be a bounded solid whose boundary $S$ is piecewise smooth and oriented by the outward normal, and let $F$ have continuous partial derivatives on an open set containing $E$. Then

$$\iint_SF\cdot n\,dS=\iiint_E\operatorname{div}F\,dV.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof (for a solid that is "simple" along all three axes).** By linearity we prove it separately for $F=(0,0,R)$: $\iint_SRn_z\,dS=\iiint_ER_z\,dV$; the other two components are similar.

Write $E=\lbrace(x,y)\in D,\ u_1(x,y)\le z\le u_2(x,y)\rbrace$. By theorem 1 of lesson 13_04 and the fundamental theorem of calculus,

$$\iiint_ER_z\,dV=\iint_D\big[R(x,y,u_2)-R(x,y,u_1)\big]\,dA.$$

The boundary consists of the top $z=u_2$, with $n\,dS=(-u_{2x},-u_{2y},1)\,dA$ (upward is outward), giving $\iint_DR(x,y,u_2)\,dA$; the bottom $z=u_1$ with the outward normal pointing down, $n\,dS=(u_{1x},u_{1y},-1)\,dA$, giving $-\iint_DR(x,y,u_1)\,dA$; and the side (if any), which is vertical, so $n_z=0$. Adding these gives the claim.
</div>

{% include reel.html src="gauss-source-flux.mp4" caption="Gauss's theorem with point sources: the outward flux through a closed surface equals the total source inside, independent of the radius or the shape of the surface; an outside source gives 0, sinks and dipoles, a planet's gravity g(r), F = (x, y, z) with div = 3, and the continuity equation (silent video, about 3 minutes 8 seconds)." %}

<div class="textbook-example" markdown="1">
**Example 1.** $F=(x,y,z)$ out of the ball of radius $R$: $\operatorname{div}F=3$, so the flux is $3\cdot\tfrac43\pi R^3=4\pi R^3$, matching example 1 of lesson 15_03.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (Hard surface, easy solid).** $F=\big(xy,\ y^2+e^{xz^2},\ \sin(xy)\big)$ out of the solid $E$ bounded by the parabolic cylinder $z=1-x^2$ and the planes $z=0$, $y=0$, $y+z=2$. Computing on the four faces is very hard, but $\operatorname{div}F=y+2y=3y$:

$$\int_{-1}^1\int_0^{1-x^2}\int_0^{2-z}3y\,dy\,dz\,dx=\frac{184}{35}\approx5.257.$$

</div>

<div class="textbook-example" markdown="1">
**Example 3 (Gauss's law).** $E=\dfrac{q}{4\pi\varepsilon_0}\dfrac{r}{\lVert r\rVert^3}$ has zero divergence away from the origin (lesson 14_01). Let $S$ be any closed surface enclosing the origin, and $S_\varepsilon$ a small sphere around the origin inside $S$. Apply the theorem to the solid between them (its boundary is $S$ oriented outward and $S_\varepsilon$ oriented toward the centre): the flux through $S$ minus the outward flux through $S_\varepsilon$ is 0. So the flux through $S$ is $q/\varepsilon_0$ (lesson 15_03), whatever the shape of $S$. If $S$ does not enclose the origin, the flux is 0.
</div>

## Application: the continuity equation and the heat equation

**The continuity equation.** A fluid has density $\rho(x,t)$ and velocity $v$. The mass in a fixed region $E$ changes only through fluid crossing the boundary:

$$\frac{d}{dt}\iiint_E\rho\,dV=-\iint_S\rho v\cdot n\,dS=-\iiint_E\operatorname{div}(\rho v)\,dV.$$

Moving the derivative inside: $\iiint_E\big(\rho_t+\operatorname{div}(\rho v)\big)dV=0$ for **every** $E$. A continuous function whose integral over every small ball is 0 is itself 0 (average over a ball shrinking to a point), so $\rho_t+\operatorname{div}(\rho v)=0$.

**The heat equation.** Heat energy is $c\rho T$ and the heat flow is $q=-k\nabla T$ (Fourier). The same argument gives $c\rho\,T_t=\operatorname{div}(k\nabla T)$, that is $T_t=\alpha\,\Delta T$ with $\alpha=k/(c\rho)$, the equation of lesson 10_05.

## Exercises

**Basic.**

1. The flux of $F=(x^3,y^3,z^3)$ out of the unit sphere.
2. The flux of $F=(x,y,z)$ out of the surface of the cube $[0,1]^3$.

<details markdown="1">
<summary>Answers</summary>

1. $\operatorname{div}F=3\rho^2$: $\int_0^13\rho^2\cdot\rho^2\,d\rho\cdot4\pi=\tfrac{12\pi}5$.
2. $\operatorname{div}F=3$ and the volume is 1: the flux is $3$.

</details>

**Intermediate.**

3. The flux of $F=(z,y,x)$ out of the unit sphere.
4. Show that the volume is $V(E)=\tfrac13\iint_Sr\cdot n\,dS$ and check it for the ball.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\operatorname{div}F=1$: $\tfrac{4\pi}3$.
4. $\operatorname{div}r=3$. For the ball: $r\cdot n=R$, so $\tfrac13R\cdot4\pi R^2=\tfrac43\pi R^3$.
{: start="3"}

</details>

**Advanced.**

5. (Green's identity.) Prove $\iiint_E\big(u\,\Delta v+\nabla u\cdot\nabla v\big)dV=\iint_Su\,\nabla v\cdot n\,dS$.
6. Use exercise 5 to show: if $\Delta w=0$ in $E$ and $w=0$ on $S$, then $w=0$ in $E$. Deduce that the Dirichlet problem $\Delta u=f$ in $E$, $u=g$ on $S$ has at most one solution.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Apply the theorem to $F=u\nabla v$, using $\operatorname{div}(u\nabla v)=u\Delta v+\nabla u\cdot\nabla v$ (lesson 14_01, exercise 3).
6. With $u=v=w$: $\iiint\lVert\nabla w\rVert^2=0$, so $\nabla w=0$ and $w$ is constant, but $w=0$ on the boundary. The difference of two solutions solves the homogeneous problem.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Use the divergence theorem to find the outward flux of $F=(x^2,y^2,z^2)$ across the boundary of the unit cube $[0,1]^3$.
8. Use the divergence theorem to find the outward flux of $F=(x^3+y\sin z,\ y^3+z\cos x,\ 3z)$ across the sphere $x^2+y^2+z^2=4$.
9. Use the divergence theorem to find the outward flux of $F=(x+z^2,\ y-x^2,\ z+y^2)$ across the closed boundary of the solid cylinder $x^2+y^2\le R^2$, $0\le z\le h$.
10. Compute the outward flux of $F=(xy^2,yz^2,zx^2)$ across the boundary of the spherical shell $1\le x^2+y^2+z^2\le4$.
11. (Archimedes' principle.) Use the divergence theorem to show that hydrostatic pressure $p(x,y,z)=-\rho gz$ on a submerged solid $E$ exerts a net upward buoyant force $-\iint_{\partial E}p\,n\,dS=(0,0,\rho gV(E))$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $\operatorname{div}F=2x+2y+2z$: $\iiint_{[0,1]^3}(2x+2y+2z)\,dV=3$.
8. $\operatorname{div}F=3x^2+3y^2+3$. By symmetry on the ball $\rho\le2$, $\iiint 3(x^2+y^2)\,dV=2\iiint\rho^2\,dV=8\pi\int_0^2\rho^4\,d\rho=\dfrac{256\pi}{5}$, plus $\iiint 3\,dV=32\pi$, giving $\dfrac{416\pi}{5}$.
9. $\operatorname{div}F=1+1+1=3$: the flux equals $3V=3\pi R^2 h$.
10. $\operatorname{div}F=y^2+z^2+x^2=\rho^2$: $4\pi\int_1^2\rho^4\,d\rho=\dfrac{124\pi}{5}$.
11. Apply Gauss to each component $-\iint_{\partial E}p\,e_i\cdot n\,dS=-\iiint_E\partial_i p\,dV$. Since $p=-\rho gz$, only the $z$-component survives and equals $\iiint_E\rho g\,dV=\rho gV(E)$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Gauss: $\iint_SF\cdot n\,dS=\iiint_E\operatorname{div}F\,dV$, with the outward normal.
- Proof: the fundamental theorem of calculus along each axis; the sides contribute nothing.
- Gauss's law: the electric flux through every closed surface enclosing a charge is $q/\varepsilon_0$.
- Conservation plus the divergence theorem gives the continuity and heat equations.
</div>

## Reference videos

- [The Gauss divergence theorem: the bridge between surface integrals and volume integrals](https://www.facebook.com/reel/1447081510017006/){:target="_blank" rel="noopener"} — Facebook reel. A visual explanation of why the total flux of a vector field out of a closed surface equals the triple integral of the divergence over the solid inside: the sources inside add up to exactly what leaks out through the boundary.
