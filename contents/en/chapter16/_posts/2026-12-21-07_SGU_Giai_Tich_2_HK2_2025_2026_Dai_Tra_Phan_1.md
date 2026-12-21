---
layout: post
title: "Calculus 2 Exam — Semester 2, 2025–2026 (Regular Program), Part 1: Problems 1–4 — Saigon University"
chapter: "16"
order: 7
lang: en
categories:
- chapter16
---

<style>
.exam-compact { font-size: 0.97em; }
.exam-compact h2 { margin: 1.1em 0 0.4em; font-size: 1.25em; }
.exam-compact p, .exam-compact ul { margin: 0.3em 0; }
.exam-gallery { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin: 6px 0; }
.exam-gallery.exam-gallery-single { grid-template-columns: minmax(0, 620px); justify-content: center; }
.exam-gallery figure { margin: 0; text-align: center; }
.exam-gallery img { width: 100%; height: auto; border: 1px solid #d0d7de; border-radius: 4px; display: block; }
.exam-gallery figcaption { font-size: 0.85em; color: #57606a; margin-top: 2px; }
.exam-compact table { font-size: 0.92em; margin: 6px 0; }
.exam-compact th, .exam-compact td { padding: 2px 8px; }
.exam-compact details { border: 1px solid #d0d7de; border-radius: 6px; padding: 4px 10px; margin: 6px 0; }
.exam-compact details[open] { background: #fafbfc; }
.exam-compact summary { cursor: pointer; font-weight: 600; padding: 2px 0; }
.exam-compact summary .exam-refs { font-weight: 400; font-size: 0.9em; color: #57606a; }
.exam-compact details > ul { padding-left: 1.2em; }
.exam-compact details li { margin: 0.35em 0; }
.exam-compact details li > ul { margin: 0.1em 0; }
@media (max-width: 560px) { .exam-gallery { grid-template-columns: 1fr; } }
</style>

<div class="exam-compact" markdown="1">

<p class="exam-note"><small>Language: <a href="{{ '/contents/vi/chapter16/07_SGU_Giai_Tich_2_HK2_2025_2026_Dai_Tra_Phan_1/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

Saigon University · Calculus 2 · Exam of semester 2, academic year 2025–2026 (regular program). The original image contains only **Part 1, Problems 1–4** (5 points in total); later problems are not in the image.

## 1. Original exam (Part 1: Problems 1–4)

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/sgu-giai-tich-2-hk2-2025-2026-dai-tra-p1.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/sgu-giai-tich-2-hk2-2025-2026-dai-tra-p1.jpg" alt="SGU Calculus 2 exam, semester 2, 2025–2026, regular program, Part 1 Problems 1–4" loading="lazy" width="669" height="824"></a><figcaption>Part 1 · Problems 1–4</figcaption></figure>
</div>

<p class="exam-note"><small>Click the image to view it at full size.</small></p>

## 2. Answer table and lesson references

| Problem | Answer | Topic | Lesson reference |
|---:|:---|---|---|
| [Problem 1](#g1-2) | $$\dfrac{\partial w}{\partial s}=0$$, $$\dfrac{\partial w}{\partial t}=-2e^{x-y}$$ | Partial derivatives, chain rule | [11-01]({{ '/contents/en/chapter11/11_01_The_chain_rule_and_the_Jacobian_matrix/' | relative_url }}), [10-03]({{ '/contents/en/chapter10/10_03_Partial_derivatives_and_tangent_planes/' | relative_url }}) |
| [Problem 2](#g1-2) | Local minimum $$-\dfrac{32}{7}$$ at $$\left(\dfrac{2}{7},\dfrac{10}{7}\right)$$ | Extrema of functions of two variables | [12-01]({{ '/contents/en/chapter12/12_01_Critical_points_and_the_Hessian_test/' | relative_url }}) |
| [Problem 3](#g3-4) | $$16\pi$$ | Volume by triple integral, cylindrical coordinates | [13-05]({{ '/contents/en/chapter13/13_05_Cylindrical_and_spherical_coordinates/' | relative_url }}), [13-06]({{ '/contents/en/chapter13/13_06_Applications_of_multiple_integrals/' | relative_url }}) |
| [Problem 4](#g3-4) | $$\dfrac{8}{3}$$ | Double integral over a rectangle | [13-01]({{ '/contents/en/chapter13/13_01_Double_integrals_over_rectangles_and_Fubinis_theorem/' | relative_url }}) |

## 3. Concise solutions by group

Click a group heading to open the solutions. The full statements are in the original image above.

<details markdown="1" id="g1-2">
<summary>Problems 1–2: Chain rule for partial derivatives and extrema <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter11/11_01_The_chain_rule_and_the_Jacobian_matrix/' | relative_url }}">11-01</a>, <a href="{{ '/contents/en/chapter10/10_03_Partial_derivatives_and_tangent_planes/' | relative_url }}">10-03</a>, <a href="{{ '/contents/en/chapter12/12_01_Critical_points_and_the_Hessian_test/' | relative_url }}">12-01</a></span></summary>

- **Problem 1:** $$w=e^{x-y}=e^{(s-t)-(s+t)}=e^{-2t}$$ ([11-01]({{ '/contents/en/chapter11/11_01_The_chain_rule_and_the_Jacobian_matrix/' | relative_url }})). Hence $$\dfrac{\partial w}{\partial s}=0$$ and $$\dfrac{\partial w}{\partial t}=-2e^{-2t}=-2e^{x-y}$$.
- **Problem 2:** $$f_x=2x+y-2$$, $$f_y=x+4y-6$$ ([12-01]({{ '/contents/en/chapter12/12_01_Critical_points_and_the_Hessian_test/' | relative_url }})). The critical point is $$x=\tfrac{2}{7}$$, $$y=\tfrac{10}{7}$$. With $$f_{xx}=2$$, $$f_{yy}=4$$, $$f_{xy}=1$$, one has $$\Delta=7>0$$ and $$f_{xx}>0$$: local minimum $$f\left(\tfrac27,\tfrac{10}{7}\right)=-\dfrac{32}{7}$$.

</details>

<details markdown="1" id="g3-4">
<summary>Problems 3–4: Volume of a solid and double integral <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter13/13_05_Cylindrical_and_spherical_coordinates/' | relative_url }}">13-05</a>, <a href="{{ '/contents/en/chapter13/13_06_Applications_of_multiple_integrals/' | relative_url }}">13-06</a>, <a href="{{ '/contents/en/chapter13/13_01_Double_integrals_over_rectangles_and_Fubinis_theorem/' | relative_url }}">13-01</a></span></summary>

- **Problem 3:** On the disk $$x^{2}+y^{2}\le 4$$ one has $$5-y\ge 3>1$$, so the solid lies between $$z=1$$ and $$z=5-y$$ ([13-06]({{ '/contents/en/chapter13/13_06_Applications_of_multiple_integrals/' | relative_url }})). In cylindrical coordinates ([13-05]({{ '/contents/en/chapter13/13_05_Cylindrical_and_spherical_coordinates/' | relative_url }})):
  $$V=\int_0^{2\pi}\!\!\int_0^2(4-r\sin\theta)\,r\,dr\,d\theta=16\pi,$$
  since $$\displaystyle\int_0^2 4r\,dr=8$$ and $$\displaystyle\int_0^{2\pi}\sin\theta\,d\theta=0$$.
- **Problem 4:** $$D=[0,2]\times[-1,1]$$ ([13-01]({{ '/contents/en/chapter13/13_01_Double_integrals_over_rectangles_and_Fubinis_theorem/' | relative_url }})):
  $$A=\int_0^2(x+1)\,dx\int_{-1}^1 y^{2}\,dy=4\cdot\dfrac23=\dfrac{8}{3}.$$

</details>

</div>
