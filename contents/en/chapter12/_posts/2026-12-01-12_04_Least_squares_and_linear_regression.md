---
layout: post
title: "Least squares and linear regression"
chapter: '12'
order: 4
lang: en
categories:
- chapter12
lesson_type: required
excerpt: "Deriving the normal equations of linear regression from partial derivatives, a proof that the solution is the global minimum, the geometric meaning as an orthogonal projection; ridge regression in machine learning."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- derive the normal equations of the least-squares line from $\nabla E=0$;
- write the problem in matrix form $A^\top A\beta=A^\top y$ and prove the solution is the global minimum;
- interpret the solution as an orthogonal projection;
- understand how ridge regression changes the equations.

</div>

## Why this lesson

Given data $(x_i,y_i)$, we want the line $y=ax+b$ that "fits best". We choose $a$, $b$ to minimise the sum of squared errors. This is a two-variable extremum problem from lesson 12_01, and the simplest machine-learning model.

## The normal equations

![Least squares linear regression]({{ site.baseurl }}/img/chapter12/12_04_least_squares_regression.svg)
*The regression line $\hat{y} = ax + b$ minimizes the sum of squared vertical residuals $r_i$.*

For $n$ data points the error is

$$E(a,b)=\sum_{i=1}^n(y_i-ax_i-b)^2.$$

Setting $\partial E/\partial a=\partial E/\partial b=0$:

$$-2\sum x_i(y_i-ax_i-b)=0,\qquad-2\sum(y_i-ax_i-b)=0,$$

that is, the **normal equations**

$$a\sum x_i^2+b\sum x_i=\sum x_iy_i,\qquad a\sum x_i+nb=\sum y_i.$$

<div class="textbook-example" markdown="1">
**Example 1.** Data $(0,1)$, $(1,3)$, $(2,4)$, $(3,4)$: $n=4$, $\sum x=6$, $\sum y=12$, $\sum x^2=14$, $\sum xy=23$. The system $14a+6b=23$, $6a+4b=12$ gives $a=1$, $b=1.5$: the line $y=x+1.5$. The residuals $-0.5$, $0.5$, $0.5$, $-0.5$ sum to 0 and $E=1$.
</div>

## Matrix form and the global minimum

Let $A$ be the $n\times2$ matrix with rows $(x_i,1)$ and $\beta=(a,b)^\top$. Then $E(\beta)=\lVert y-A\beta\rVert^2$ and the normal equations read $A^\top A\beta=A^\top y$. The same form works for every model that is linear in its parameters (several variables, polynomials).

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If the columns of $A$ are linearly independent, then $A^\top A$ is invertible and $\beta^*=(A^\top A)^{-1}A^\top y$ is the unique global minimum of $E$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** For $v\ne0$, $v^\top A^\top Av=\lVert Av\rVert^2>0$ because $Av\ne0$ (independent columns), so $A^\top A$ is positive definite and hence invertible. Let $\beta^*$ solve the normal equations and $r=y-A\beta^*$; then $A^\top r=0$. For every $h$:

$$E(\beta^*+h)=\lVert r-Ah\rVert^2=\lVert r\rVert^2-2h^\top A^\top r+\lVert Ah\rVert^2=E(\beta^*)+\lVert Ah\rVert^2.$$

Since $\lVert Ah\rVert^2>0$ for $h\ne0$, $\beta^*$ is the unique global minimum.
</div>

**Geometry.** $A^\top r=0$ says the residual is perpendicular to every column of $A$. So $A\beta^*$ is the **orthogonal projection** of $y$ onto the column space of $A$: the point of that space closest to $y$. The two views (calculus: derivative equal to zero; geometry: orthogonal projection) give the same solution.

{% include interactive-frame.html path="interactives/chapter12/least-squares-en.html" title="Fitting a line by least squares" description="Drag the data, tune a and b and compare with the optimum; try ridge too." height="720px" %}

<div class="textbook-example" markdown="1">
**Example 2 (Through the origin).** The model $y=ax$ (for example Hooke's law $F=kx$): $E=\sum(y_i-ax_i)^2$, and $E\'(a)=0$ gives $a=\dfrac{\sum x_iy_i}{\sum x_i^2}$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (A polynomial).** The model $y=ax^2+b$ with data $(0,1)$, $(1,2)$, $(2,5)$: the rows of $A$ are $(x_i^2,1)$. The normal equations $17a+5b=22$, $5a+3b=8$ give $a=b=1$; the data lie exactly on $y=x^2+1$, so $E=0$. A "linear" model is linear in the *parameters*, not necessarily in $x$.
</div>

## Application: ridge regression (machine learning)

With many features or noisy data, large coefficients are penalised: $E_\lambda=\lVert y-A\beta\rVert^2+\lambda a^2$ (the intercept $b$ is usually not penalised). Differentiating gives

$$\big(A^\top A+\lambda\operatorname{diag}(1,0)\big)\beta=A^\top y.$$

For the data of example 1 with $\lambda=1$: $15a+6b=23$, $6a+4b=12$, so $a=5/6\approx0.833$ and $b=1.75$. The slope "shrinks" towards 0, and in exchange the model is less sensitive to noise. Also, if the data errors are normally distributed, least squares is exactly maximum likelihood estimation (Probability course).

## Exercises

**Basic.**

1. Find the least-squares line for $(1,1)$, $(2,2)$, $(3,2)$.
2. Find the best $a$ for the model $y=ax$ with $(1,2)$, $(2,3)$, $(3,7)$.

<details markdown="1">
<summary>Answers</summary>

1. $14a+6b=11$, $6a+3b=5$: $a=1/2$, $b=2/3$.
2. $a=(2+6+21)/14=29/14$.

</details>

**Intermediate.**

3. Show that when the model has an intercept $b$, the residuals sum to 0 and the line passes through the mean point $(\bar x,\bar y)$.
4. Show that the Hessian of $E(a,b)$ is $2\begin{pmatrix}\sum x_i^2&\sum x_i\\\sum x_i&n\end{pmatrix}$ and that it is positive definite unless all the $x_i$ are equal.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. The equation $\partial E/\partial b=0$ is $\sum(y_i-ax_i-b)=0$; divide by $n$: $\bar y=a\bar x+b$.
4. Differentiate the normal equations. $D=4\big(n\sum x_i^2-(\sum x_i)^2\big)=4n\sum(x_i-\bar x)^2>0$ and the first entry is positive.
{: start="3"}

</details>

**Advanced.**

5. Show that $A^\top A+\lambda I$ is invertible for every $\lambda>0$, even if the columns of $A$ are linearly dependent.
6. Data $(x_i,y_i)$ with $y_i>0$ are believed to follow $y=ce^{kx}$. Reduce finding $c$ and $k$ to linear least squares. What quantity does this approach minimise?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $v^\top(A^\top A+\lambda I)v=\lVert Av\rVert^2+\lambda\lVert v\rVert^2>0$ for $v\ne0$.
6. $\ln y=\ln c+kx$: regress $\ln y_i$ on $x_i$. It minimises the squared error in $\ln y$, not in $y$; points with small $y$ get relatively more weight.
{: start="5"}

</details>

**Further practice (Demidovich-style).**

7. Fit a parabola $y=ax^2+b$ by least squares to the four points $(-1,2)$, $(0,0)$, $(1,2)$, $(2,5)$.
8. Fit a plane $z=ax+by+c$ by least squares to the four points $(0,0,1)$, $(1,0,2)$, $(0,1,3)$, $(1,1,6)$.
9. Show that when the data are centered ($\bar x=\bar y=0$), the least-squares slope is $a=\dfrac{\sum x_i y_i}{\sum x_i^2}$ and the residual sum of squares equals $\sum y_i^2 - a^2\sum x_i^2$.
10. For Ridge regression $E_\lambda(w)=\lVert Aw-y\rVert^2+\lambda\lVert w\rVert^2$ ($\lambda>0$), derive the normal equation $(A^\top A+\lambda I)w=A^\top y$ and show that $\lVert w_\lambda\rVert$ is non-increasing as $\lambda$ increases.
11. Linearize the model $y=\dfrac ax+b$ via $u=1/x$ and fit it to $(1,5)$, $(2,3)$, $(4,2)$.
{: start="7"}

<details markdown="1">
<summary>Answers and hints</summary>

7. With $u_i=x_i^2$: $(1,2),(0,0),(1,2),(4,5)$. The normal equations $18a+6b=24$, $6a+4b=9$ give $a=7/6$, $b=1/2$.
8. Setting $\nabla E=0$ gives $2a+c=8$, $2b+c=9$, $2a+2b+4c=12$, whence $a=2$, $b=3$, $c=1/2$.
9. With $\bar x=\bar y=0$, the second normal equation gives $b=0$ and the first gives $a=\tfrac{\sum x_i y_i}{\sum x_i^2}$. Expanding $\sum(y_i-ax_i)^2=\sum y_i^2-2a\sum x_i y_i+a^2\sum x_i^2=\sum y_i^2-a^2\sum x_i^2$.
10. $\nabla E_\lambda(w)=2(A^\top A+\lambda I)w-2A^\top y=0$. For $0<\lambda_1<\lambda_2$, adding $E_{\lambda_1}(w_{\lambda_1})\le E_{\lambda_1}(w_{\lambda_2})$ and $E_{\lambda_2}(w_{\lambda_2})\le E_{\lambda_2}(w_{\lambda_1})$ yields $(\lambda_2-\lambda_1)(\lVert w_{\lambda_2}\rVert^2-\lVert w_{\lambda_1}\rVert^2)\le0$.
11. With $(u_i,y_i)=(1,5),\,(\tfrac12,3),\,(\tfrac14,2)$: $\tfrac{21}{16}a+\tfrac74 b=7$ and $\tfrac74 a+3b=10$, giving $a=4$, $b=1$, i.e. $y=\tfrac4x+1$.
{: start="7"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- The least-squares line: solve $\nabla E=0$ to get the normal equations.
- Matrix form $A^\top A\beta=A^\top y$; the solution is the global minimum because $E(\beta^*+h)=E(\beta^*)+\lVert Ah\rVert^2$.
- Geometry: $A\beta^*$ is the orthogonal projection of $y$ onto the column space.
- Ridge adds $\lambda$ to the diagonal, shrinking the coefficients and always making the system invertible.
</div>
