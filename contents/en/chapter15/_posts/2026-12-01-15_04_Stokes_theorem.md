---
layout: post
title: "Stokes' theorem"
chapter: '15'
order: 4
lang: en
categories:
- chapter15
lesson_type: required
excerpt: "Stokes' theorem links the circulation around the boundary with the flux of the curl, proved for graphs via Green's theorem; all surfaces with the same boundary give the same flux; Faraday's and Ampère's laws."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- state Stokes' theorem with the right-hand rule for orientation;
- prove the theorem for graphs by reducing it to Green's theorem;
- use the theorem both ways: compute a line integral by a surface integral and vice versa;
- explain why the flux of a curl depends only on the boundary.

</div>

## Why this lesson

Green's theorem (lesson 14_05) says the circulation around the boundary of a plane region equals the total curl inside. Stokes is the same idea for a curved surface in space: a soap film spanning a wire loop, where all the small eddies on the film cancel and only the circulation along the wire remains.

## The theorem

![Stokes' theorem relating surface curl and boundary circulation]({{ site.baseurl }}/img/chapter15/15_04_stokes_theorem.svg)
*Stokes' theorem equates the surface flux of $\nabla \times \mathbf{F}$ over $S$ to the circulation around $\partial S$.*

An oriented surface $S$ with boundary $C$ is **compatibly oriented** if, walking along $C$ with your head in the direction of $n$, the surface $S$ is on your left (right-hand rule: fingers along $C$, thumb along $n$).

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Stokes).** Let $S$ be a piecewise smooth oriented surface whose boundary $C$ is a piecewise smooth closed curve with the compatible orientation, and let $F$ have continuous partial derivatives on an open set containing $S$. Then

$$\oint_CF\cdot dr=\iint_S(\operatorname{curl}F)\cdot n\,dS.$$

</div>

<div class="textbook-proof" markdown="1">
**Proof (for a graph $z=g(x,y)$ over a region $D$ where Green's theorem holds, oriented upward).** By linearity it suffices to treat $F=(P,0,0)$; the other two components are similar.

*Right-hand side.* $\operatorname{curl}(P,0,0)=(0,P_z,-P_y)$ and $n\,dS=(-g_x,-g_y,1)\,dA$, so the right-hand side is $\iint_D\big(-P_zg_y-P_y\big)\,dA$, with $P$ evaluated at $(x,y,g(x,y))$.

*Left-hand side.* If $(x(t),y(t))$ traverses $\partial D$ positively, then $C$ is $(x(t),y(t),g(x(t),y(t)))$, and $\oint_CP\,dx=\oint_{\partial D}p(x,y)\,dx$ with $p(x,y)=P(x,y,g(x,y))$. By Green this equals $-\iint_Dp_y\,dA$. Chain rule: $p_y=P_y+P_zg_y$. So the left-hand side is $\iint_D(-P_y-P_zg_y)\,dA$, equal to the right-hand side.

A general surface is glued from such pieces; the integrals along the seams are traversed twice in opposite directions and cancel.
</div>

{% include reel.html src="stokes-soap-film.mp4" caption="Stokes' theorem: every soap film spanning the same wire loop carries the same curl flux, equal to the circulation around the boundary; circulation growing like R², a loop tilted by α giving 2π cos α, and the field F = (−y³, x³, 0) whose circulation 3π/2 is the same whether the film bulges up or down (silent video, about 3 minutes 4 seconds)." %}

{% include interactive-frame.html path="interactives/chapter15/stokes-vs-line-en.html" title="Both sides of Stokes' theorem" description="Change the surface with h and k; the circulation and the curl flux stay equal." height="700px" %}

<div class="textbook-example" markdown="1">
**Example 1 (A check).** $F=(-y,x,0)$, $S$ the upper hemisphere of radius 1, $C$ the unit circle counterclockwise. Left-hand side $=2\pi$ (lesson 14_03). $\operatorname{curl}F=(0,0,2)$, and the outward flux through the hemisphere is $2\cdot\pi$ (example 2 of lesson 15_03). Both sides agree. The flux through the flat disc $x^2+y^2\le1$ is also $2\pi$: same boundary, same result.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A surface instead of a curve).** $\oint_CF\cdot dr$ with $F=(-y^2,x,z^2)$, where $C$ is the intersection of the plane $y+z=2$ with the cylinder $x^2+y^2=1$, counterclockwise seen from above. $\operatorname{curl}F=(0,0,1+2y)$. Take $S$ to be the part of the plane $z=2-y$ inside the cylinder, oriented upward; $n\,dS=(0,1,1)\,dA$:

$$\iint_D(1+2y)\,dA=\pi+0=\pi.$$

(A numerical check with a parametrisation of $C$ gives $3.14159\ldots$.)
</div>

<div class="textbook-example" markdown="1">
**Example 3 (A curve instead of a surface).** $\iint_S\operatorname{curl}F\cdot n\,dS$ with $F=(xz,yz,xy)$, where $S$ is the part of the sphere $x^2+y^2+z^2=4$ inside the cylinder $x^2+y^2=1$ and above the $xy$-plane, oriented outward. Its boundary is the circle $x^2+y^2=1$ at $z=\sqrt3$: $r=(\cos t,\sin t,\sqrt3)$. $F\cdot r\'=-\sqrt3\cos t\sin t+\sqrt3\sin t\cos t=0$, so the answer is 0.
</div>

**Consequences.** If $S_1$, $S_2$ have the same boundary $C$ (with the same orientation), then $\iint_{S_1}\operatorname{curl}F\cdot n=\iint_{S_2}\operatorname{curl}F\cdot n$. On a closed surface (no boundary), the flux of a curl is 0. And if $\operatorname{curl}F=0$ on all of $\mathbb R^3$, then $\oint_CF\cdot dr=0$ for every closed curve (span a surface over $C$), so $F$ is conservative (lesson 14_04).

**What curl means.** For a small disc $S_\varepsilon$ centred at $a$ with normal $n$: $\oint_{\partial S_\varepsilon}F\cdot dr\approx(\operatorname{curl}F(a)\cdot n)\,\pi\varepsilon^2$. So $\operatorname{curl}F\cdot n$ is the circulation per unit area in the plane perpendicular to $n$, and $\operatorname{curl}F$ points along the axis of strongest rotation.

## Application: electromagnetism

- **Faraday.** $\oint_CE\cdot dr=-\dfrac{d}{dt}\iint_SB\cdot n\,dS$: a changing magnetic flux through a wire loop produces an electromotive force (the principle of the generator). By Stokes the left-hand side is $\iint\operatorname{curl}E\cdot n$, and since this holds for every surface: $\operatorname{curl}E=-\partial B/\partial t$.
- **Ampère.** $\oint_CB\cdot dr=\mu_0I$ (the current through the surface). For a long straight wire, symmetry makes $B$ constant in size on a circle of radius $r$, so $B\cdot2\pi r=\mu_0I$, $B=\dfrac{\mu_0I}{2\pi r}$.

## Exercises

**Basic.**

1. Check Stokes' theorem for $F=(y,-x,0)$ on the unit disc in the plane $z=0$, oriented upward.
2. Use Stokes to compute $\oint_CF\cdot dr$ with $F=(z,x,y)$, where $C$ is the unit circle in the plane $z=0$, counterclockwise.

<details markdown="1">
<summary>Answers</summary>

1. Left-hand side $-2\pi$ (lesson 14_03, exercise 3). $\operatorname{curl}F=(0,0,-2)$, flux $-2\pi$.
2. $\operatorname{curl}F=(1,1,1)$; through the disc with $n=(0,0,1)$: $\pi$.

</details>

**Intermediate.**

3. Compute $\iint_S\operatorname{curl}F\cdot n\,dS$ with $F=(y,z,x)$, where $S$ is the upper hemisphere of radius 1 oriented outward, by replacing $S$ with the disc.
4. Show that $\iint_S\operatorname{curl}F\cdot n\,dS=0$ for every sphere $S$, in two ways (Stokes, and $\operatorname{div}\operatorname{curl}=0$ with the divergence theorem of the next lesson).
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\operatorname{curl}F=(-1,-1,-1)$; through the disc oriented upward: $-\pi$.
4. Cut the sphere along the equator: the two halves have the same boundary with opposite orientations, so the two line integrals cancel. Or $\iiint\operatorname{div}\operatorname{curl}F\,dV=0$.
{: start="3"}

</details>

**Advanced.**

5. Complete the proof of theorem 1 for the component $F=(0,0,R)$.
6. Show that if $\operatorname{curl}F=0$ on $\mathbb R^3$ minus the $z$-axis, $F$ need not be conservative. Hint: extend example 2 of lesson 14_04.
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. Right-hand side: $\operatorname{curl}(0,0,R)=(R_y,-R_x,0)$, $n\,dS=(-g_x,-g_y,1)dA$, giving $\iint(-R_yg_x+R_xg_y)\,dA$. Left-hand side: $\oint R\,dz=\oint r(x,y)(g_x\,dx+g_y\,dy)$ with $r=R(x,y,g)$; apply Green and the chain rule, and the $g_{xy}$ terms cancel by Schwarz.
6. $F=\big(\tfrac{-y}{x^2+y^2},\tfrac{x}{x^2+y^2},0\big)$: its curl is 0 but its circulation around the $z$-axis is $2\pi$. No surface spanning that loop avoids the axis.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Use Stokes' theorem to evaluate $\oint_C(y^2\,dx+z^2\,dy+x^2\,dz)$ around the triangle with vertices $(1,0,0)$, $(0,1,0)$, and $(0,0,1)$, oriented counterclockwise as viewed from above.
8. Use Stokes' theorem to evaluate $\iint_S\operatorname{curl}F\cdot n\,dS$ where $F=(x^2 y,\ yz,\ xz)$ and $S$ is the part of the paraboloid $z=4-x^2-y^2$ above $z=0$, oriented upward.
9. Use Stokes' theorem to evaluate $\oint_C(-y^3\,dx+x^3\,dy-z^3\,dz)$ where $C$ is the intersection of the cylinder $x^2+y^2=1$ and the plane $x+y+z=1$, oriented counterclockwise as viewed from above.
10. Use Stokes' theorem to evaluate $\iint_S\operatorname{curl}F\cdot n\,dS$ where $F=(x^2-y,\ 4z,\ x^2)$ and $S$ is the cone $z=\sqrt{x^2+y^2}$, $0\le z\le2$, oriented downward.
11. Show that if two oriented surfaces $S_1$ and $S_2$ share the same oriented boundary curve $C$, then $\iint_{S_1}\operatorname{curl}F\cdot n\,dS=\iint_{S_2}\operatorname{curl}F\cdot n\,dS$ for every $C^2$ vector field $F$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. $\operatorname{curl}F=(-2z,-2x,-2y)$; on $x+y+z=1$, $n\,dS=(1,1,1)\,dx\,dy$: $\int_0^1\int_0^{1-x}(-2)\,dy\,dx=-1$.
8. Compute the line integral around the boundary circle $x^2+y^2=4$, $z=0$: $\int_0^{2\pi}(8\cos^2 t\sin t)(-2\sin t)\,dt=-16\int_0^{2\pi}\cos^2 t\sin^2 t\,dt=-4\pi$.
9. $\operatorname{curl}F=(0,0,3x^2+3y^2)$; on the plane $n\,dS=(1,1,1)\,dx\,dy$ over $x^2+y^2\le1$: $2\pi\int_0^1 3r^3\,dr=\dfrac{3\pi}{2}$.
10. The boundary $C$ at $z=2$ is $x^2+y^2=4$ oriented clockwise from above (matching the downward normal): $\oint_C(x^2-y)\,dx+8\,dy=-\iint_{r\le2}1\,dA=-4\pi$.
11. By Stokes' theorem, both surface integrals equal $\oint_C F\cdot dr$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Stokes: $\oint_CF\cdot dr=\iint_S\operatorname{curl}F\cdot n\,dS$, oriented by the right-hand rule.
- Proof: for a graph, reduce to Green with the chain rule.
- The flux of a curl depends only on the boundary; on a closed surface it is 0.
- Applications: Faraday's and Ampère's laws; $B=\mu_0I/(2\pi r)$ around a straight wire.
</div>
