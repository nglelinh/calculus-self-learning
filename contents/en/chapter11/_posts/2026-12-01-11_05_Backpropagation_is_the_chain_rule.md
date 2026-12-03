---
layout: post
title: "Backpropagation is the chain rule"
chapter: '11'
order: 5
owner: Nguyen Le Linh
lang: en
categories:
- chapter11
lesson_type: required
excerpt: "Computational graphs, forward and backward passes, a proof of the sum-over-branches rule from the chain rule; gradients of a logistic neuron and of a small two-layer network by hand; gradient checking with finite differences."
---

<div class="textbook-objectives" markdown="1">

**Learning objectives.** After this lesson you can:

- draw the computational graph of an expression and run the forward and backward passes;
- prove the "sum gradients over branches" rule from the chain rule;
- compute by hand the gradient of a logistic neuron and of a small two-layer network;
- check a gradient with central differences.

</div>

## Why this lesson

Every neural network is trained by gradient descent, and the gradient is computed by **backpropagation**. The algorithm contains nothing beyond the chain rule (lesson 11_01), organised cleverly so that the whole gradient costs about as much as one evaluation of the function.

## Computational graphs

An expression is broken into elementary operations; each node is an intermediate variable, and an edge $v\to w$ means $w$ is computed directly from $v$. The **forward pass** computes the node values in order. The **backward pass** computes $\bar v=\partial L/\partial v$ (the *adjoint* of $v$) from the output back to the inputs, starting from $\bar L=1$.

<div class="textbook-theorem" markdown="1">
**Theorem 1.** In an acyclic computational graph with output $L$, for every node $v\ne L$:

$$\bar v=\sum_{w:\ v\to w}\bar w\,\frac{\partial w}{\partial v},$$

where $\partial w/\partial v$ is the *local* partial derivative of the operation that produces $w$.
</div>

<div class="textbook-proof" markdown="1">
**Proof.** View $L$ as a function of $v$ through the children $w_1,\dots,w_k$ of $v$: changing $v$ (keeping fixed the nodes that do not depend on $v$) affects $L$ only through $w_1,\dots,w_k$. The chain rule with several intermediate variables (lesson 11_01) gives $\dfrac{\partial L}{\partial v}=\sum_i\dfrac{\partial L}{\partial w_i}\dfrac{\partial w_i}{\partial v}$. Visiting the nodes in reverse topological order, every $\bar w_i$ is computed before $\bar v$, so the formula yields all adjoints (induction along that order).
</div>

Each edge is used once in the backward pass, so the backward pass costs the same order as the forward pass, however many parameters there are. Computing each partial derivative in the forward direction (forward mode) would need one pass per parameter.

{% include interactive-frame.html path="interactives/chapter11/computation-graph.html" title="Computation graph: forward and backward passes" description="Step through the node values, then the adjoints (UI in Vietnamese)." height="720px" %}

<div class="textbook-example" markdown="1">
**Example 1.** $f=(x+y)z$ at $(x,y,z)=(-2,5,-4)$. Forward: $q=x+y=3$, $f=qz=-12$. Backward: $\bar f=1$; $\bar z=q=3$; $\bar q=z=-4$; $\bar x=\bar q\cdot1=-4$, $\bar y=-4$. Addition "distributes" the gradient, multiplication "swaps" the values.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (A logistic neuron).** $z=wx+b$, $a=\sigma(z)=\dfrac1{1+e^{-z}}$, $L=-[y\ln a+(1-y)\ln(1-a)]$. Since $\sigma\'=\sigma(1-\sigma)$,

$$\bar z=\Big(-\frac ya+\frac{1-y}{1-a}\Big)a(1-a)=a-y,\qquad\bar w=(a-y)x,\qquad\bar b=a-y.$$

With $x=2$, $w=0.5$, $b=-0.5$, $y=1$: $z=0.5$, $a\approx0.6225$, $L\approx0.4741$, $\bar w\approx-0.7551$, $\bar b\approx-0.3775$. The gradient is negative, so gradient descent increases $w$ and $b$, pushing $a$ towards 1.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (A two-layer network by hand).** Input $x=(1,2)$, hidden layer $h=\operatorname{ReLU}(W x)$ with $W=\begin{pmatrix}1&-1\\\\0.5&0.5\end{pmatrix}$, output $\hat y=v\cdot h$ with $v=(2,1)$, loss $L=\tfrac12(\hat y-y)^2$, $y=1$.

*Forward:* $Wx=(-1,1.5)$, $h=(0,1.5)$, $\hat y=1.5$, $L=0.125$.

*Backward:* $\bar{\hat y}=\hat y-y=0.5$; $\bar v=0.5\,h=(0,0.75)$; $\bar h=0.5\,v=(1,0.5)$; through the ReLU (derivative 0 for negative input, 1 for positive): $\overline{Wx}=(0,0.5)$; finally $\bar W=\overline{Wx}\,x^\top=\begin{pmatrix}0&0\\\\0.5&1\end{pmatrix}$.

The first row of $\bar W$ is 0 because the first neuron is "off" (ReLU of a negative number): no signal flows back through it.
</div>

## Application: gradient checking

When writing a backward pass yourself, compare it with the central difference $\dfrac{L(\theta+\varepsilon e_i)-L(\theta-\varepsilon e_i)}{2\varepsilon}$, whose error is $O(\varepsilon^2)$ (lesson 08_06). For example 3, $\varepsilon=10^{-6}$ reproduces $\bar W$ and $\bar v$ to about $10^{-10}$. Libraries such as PyTorch and JAX implement the backward pass of each elementary operation and combine them by exactly theorem 1.

## Exercises

**Basic.**

1. Run the forward and backward passes for $f=(x+2y)^2$ at $(1,1)$.
2. Find $\partial L/\partial w$ and $\partial L/\partial b$ for $\hat y=wx+b$, $L=(\hat y-y)^2$ with $x=3$, $w=1$, $b=0$, $y=2$.

<details markdown="1">
<summary>Answers</summary>

1. $q=3$, $f=9$; $\bar q=2q=6$; $\bar x=6$, $\bar y=12$.
2. $\hat y=3$, $L=1$, $\bar{\hat y}=2(\hat y-y)=2$, $\bar w=2x=6$, $\bar b=2$.

</details>

**Intermediate.**

3. Prove that $\sigma\'(z)=\sigma(z)(1-\sigma(z))$.
4. Compute $f\'(3)$ for $f=x\cdot x+x$ with a computational graph in which the node $x$ has three outgoing edges.
{: start="3"}

<details markdown="1">
<summary>Answers</summary>

3. $\sigma\'=\dfrac{e^{-z}}{(1+e^{-z})^2}=\sigma\cdot\dfrac{e^{-z}}{1+e^{-z}}=\sigma(1-\sigma)$.
4. The three branches contribute $x+x+1$, total $2x+1=7$, as theorem 1 predicts.
{: start="3"}

</details>

**Advanced.**

5. Softmax $p_i=e^{z_i}/\sum_je^{z_j}$ with loss $L=-\sum_ky_k\ln p_k$, where $\sum_ky_k=1$. Prove that $\partial L/\partial z_i=p_i-y_i$.
6. A network has $n$ parameters and a scalar loss. Compare the number of passes forward mode and reverse mode need for the full gradient; when is forward mode better?
{: start="5"}

<details markdown="1">
<summary>Hints</summary>

5. $\ln p_k=z_k-\ln\sum_je^{z_j}$, so $\partial\ln p_k/\partial z_i=\delta_{ki}-p_i$; hence $\partial L/\partial z_i=-\sum_ky_k(\delta_{ki}-p_i)=p_i-y_i$.
6. Forward mode needs $n$ passes; reverse mode needs one forward and one backward pass. Forward mode wins when there are fewer inputs than outputs (a "tall and narrow" Jacobian).
{: start="5"}

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- Backpropagation computes the adjoints $\bar v=\sum\bar w\,\partial w/\partial v$ in reverse topological order.
- It is the chain rule; its cost is the same order as one function evaluation.
- Addition distributes the gradient, multiplication swaps the values, and an inactive ReLU blocks the gradient.
- A logistic neuron with cross-entropy has $\bar z=a-y$; always check with central differences.
</div>
