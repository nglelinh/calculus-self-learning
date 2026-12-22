---
layout: post
title: "Calculus 2 Exam, Semester 1, 2026–2027 (copied version) — Saigon University"
chapter: "16"
order: 9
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

<p class="exam-note"><small>Language: <a href="{{ '/contents/vi/chapter16/09_SGU_Giai_Tich_2_HK1_2026_2027_De_chep_lai/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

Saigon University · Calculus 2 · Semester 1, academic year 2026–2027 · copied version of the exam · 7 written problems (10 points). The problems are shown in the original image below. This exam differs from the <a href="{{ '/contents/en/chapter16/06_SGU_Giai_Tich_2_HK1_2026_2027/' | relative_url }}">Calculus 2 (864006) final exam, semester 1, 2026–2027</a>.

## 1. Original exam

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter16/sgu-giai-tich-2-hk1-2026-2027-chep-lai.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/sgu-giai-tich-2-hk1-2026-2027-chep-lai.jpg" alt="Saigon University Calculus 2 exam, semester 1, 2026–2027 (copied version)" loading="lazy" width="1437" height="2048"></a><figcaption>Calculus 2 · Semester 1, 2026–2027 · copied version</figcaption></figure>
</div>

<p class="exam-note"><small>Click the image to view it at full size.</small></p>

## 2. Answer table and lesson references

| Problem | Answer | Topic | Lesson reference |
|---:|:---|---|---|
| [Problem 1](#g1-2) | Continuous at $$A(0,0)$$ | Continuity of functions of two variables | [10-02]({{ '/contents/en/chapter10/10_02_Limits_and_continuity_of_functions_of_several_variables/' | relative_url }}) |
| [Problem 2](#g1-2) | Constrained maximum $$15$$ at $$(1,-2)$$; constrained minimum $$-5$$ at $$(-1,2)$$ | Constrained extrema, Lagrange multipliers | [12-03]({{ '/contents/en/chapter12/12_03_Constrained_extrema_and_Lagrange_multipliers/' | relative_url }}) |
| [Problem 3](#g3-4) | $$24$$ | Triple integral over a box | [13-04]({{ '/contents/en/chapter13/13_04_Triple_integrals/' | relative_url }}) |
| [Problem 4](#g3-4) | $$\dfrac{1}{6}$$ | Double integral over a general region | [13-02]({{ '/contents/en/chapter13/13_02_Double_integrals_over_general_regions/' | relative_url }}), [13-01]({{ '/contents/en/chapter13/13_01_Double_integrals_over_rectangles_and_Fubinis_theorem/' | relative_url }}) |
| [Problem 5](#g5-6) | $$4\pi$$ | Scalar line integral | [14-02]({{ '/contents/en/chapter14/14_02_Line_integrals_with_respect_to_arc_length/' | relative_url }}) |
| [Problem 6](#g5-6) | $$\dfrac{16\sqrt{3}}{3}$$ | Scalar surface integral | [15-02]({{ '/contents/en/chapter15/15_02_Surface_integrals_of_scalar_functions/' | relative_url }}), [15-01]({{ '/contents/en/chapter15/15_01_Parametric_surfaces_and_surface_area/' | relative_url }}) |
| [Problem 7](#g7) | $$y=\dfrac{3}{2}e^{x}+\dfrac{1}{2}e^{-x}$$ | Second-order linear equation with constant coefficients | [ODE 02-02](https://differential-equation-self-learning.pages.dev/contents/en/chapter02/02_02_Constant_Coeff_Real_Roots/) (Differential Equations course) |

## 3. Concise solutions by group

Click a group heading to open the solutions. The full statements are in the original image above.

<details markdown="1" id="g1-2">
<summary>Problems 1–2: Continuity and constrained extrema <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter10/10_02_Limits_and_continuity_of_functions_of_several_variables/' | relative_url }}">10-02</a>, <a href="{{ '/contents/en/chapter12/12_03_Constrained_extrema_and_Lagrange_multipliers/' | relative_url }}">12-03</a></span></summary>

- **Problem 1:** For $$(x,y)\ne(0,0)$$ one has $$0\le \dfrac{x^{2}}{x^{2}+y^{2}}\le 1$$, hence
  $$\lvert f(x,y)-f(0,0)\rvert=\dfrac{x^{2}\lvert y\rvert}{x^{2}+y^{2}}\le \lvert y\rvert.$$
  As $$(x,y)\to(0,0)$$ one has $$\lvert y\rvert\to 0$$. By the squeeze theorem, $$\lim_{(x,y)\to(0,0)}f(x,y)=0=f(0,0)$$ ([10-02]({{ '/contents/en/chapter10/10_02_Limits_and_continuity_of_functions_of_several_variables/' | relative_url }})). Thus $$f$$ is continuous at $$A(0,0)$$.
- **Problem 2:** The Lagrangian ([12-03]({{ '/contents/en/chapter12/12_03_Constrained_extrema_and_Lagrange_multipliers/' | relative_url }})) is
  $$L(x,y,\lambda)=x^{2}+y^{2}+2x-4y-\lambda(x^{2}+y^{2}-5).$$
  The critical-point system is
  $$2x+2=2\lambda x,\qquad 2y-4=2\lambda y,\qquad x^{2}+y^{2}=5.$$
  If $$\lambda=1$$, the first equation gives $$2=0$$, which is impossible. Hence $$x=\dfrac{1}{\lambda-1}$$, $$y=\dfrac{-2}{\lambda-1}$$, so $$y=-2x$$. Substituting into the constraint gives $$5x^{2}=5$$, hence $$x=\pm 1$$.
  - $$M_1(1,-2)$$, $$\lambda=2$$: $$f(1,-2)=5+2+8=15$$.
  - $$M_2(-1,2)$$, $$\lambda=0$$: $$f(-1,2)=5-2-8=-5$$.
  The circle $$x^{2}+y^{2}=5$$ is compact and $$f$$ is continuous, so $$f$$ attains its maximum and minimum on the constraint. Thus $$f$$ has a constrained maximum $$15$$ at $$(1,-2)$$ and a constrained minimum $$-5$$ at $$(-1,2)$$.

</details>

<details markdown="1" id="g3-4">
<summary>Problems 3–4: Triple and double integrals <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter13/13_04_Triple_integrals/' | relative_url }}">13-04</a>, <a href="{{ '/contents/en/chapter13/13_02_Double_integrals_over_general_regions/' | relative_url }}">13-02</a>, <a href="{{ '/contents/en/chapter13/13_01_Double_integrals_over_rectangles_and_Fubinis_theorem/' | relative_url }}">13-01</a></span></summary>

- **Problem 3:** $$V=[0,2]\times[0,1]\times[0,3]$$ ([13-04]({{ '/contents/en/chapter13/13_04_Triple_integrals/' | relative_url }})):
  $$\iiint_V(2x+y+z)\,dx\,dy\,dz=\int_0^3\!\!\int_0^1\!\!\int_0^2(2x+y+z)\,dx\,dy\,dz=12+3+9=24.$$
- **Problem 4:** $$D$$ is the triangle $$0\le x\le 1$$, $$0\le y\le x$$ ([13-02]({{ '/contents/en/chapter13/13_02_Double_integrals_over_general_regions/' | relative_url }})):
  $$\iint_D(x-y)\,dx\,dy=\int_0^1\!\!\int_0^x(x-y)\,dy\,dx=\int_0^1\left[xy-\dfrac{y^{2}}{2}\right]_0^x dx=\int_0^1\dfrac{x^{2}}{2}\,dx=\dfrac{1}{6}.$$

</details>

<details markdown="1" id="g5-6">
<summary>Problems 5–6: Scalar line and surface integrals <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter14/14_02_Line_integrals_with_respect_to_arc_length/' | relative_url }}">14-02</a>, <a href="{{ '/contents/en/chapter15/15_01_Parametric_surfaces_and_surface_area/' | relative_url }}">15-01</a>, <a href="{{ '/contents/en/chapter15/15_02_Surface_integrals_of_scalar_functions/' | relative_url }}">15-02</a></span></summary>

- **Problem 5:** On the circular arc $$C\colon x^{2}+y^{2}=4$$ the integrand is constant: $$x^{2}+y^{2}=4$$ ([14-02]({{ '/contents/en/chapter14/14_02_Line_integrals_with_respect_to_arc_length/' | relative_url }})). The arc $$C$$ joining $$(2,0)$$ and $$(0,2)$$ in the first quadrant is a quarter of the circle of radius $$2$$, of length $$\dfrac{1}{4}\cdot 2\pi\cdot 2=\pi$$. Hence
  $$\int_C(x^{2}+y^{2})\,ds=4\int_C ds=4\pi.$$
- **Problem 6:** On $$z=4-x-y$$ one has $$z_x=z_y=-1$$, so $$dS=\sqrt{1+z_x^{2}+z_y^{2}}\,dx\,dy=\sqrt{3}\,dx\,dy$$ ([15-02]({{ '/contents/en/chapter15/15_02_Surface_integrals_of_scalar_functions/' | relative_url }})). The projection of $$S$$ onto the $$Oxy$$-plane is $$D\colon x\ge 0,\ y\ge 0,\ x+y\le 2$$:
  $$\iint_S z\,dS=\sqrt{3}\int_0^2\!\!\int_0^{2-x}(4-x-y)\,dy\,dx=\sqrt{3}\int_0^2\left[(4-x)(2-x)-\dfrac{(2-x)^{2}}{2}\right]dx=\sqrt{3}\int_0^2\left(6-3x+\dfrac{x^{2}}{2}\right)dx$$
  $$=\sqrt{3}\left[6x-\dfrac{3x^{2}}{2}+\dfrac{x^{3}}{6}\right]_0^2=\sqrt{3}\left(12-6+\dfrac{4}{3}\right)=\dfrac{16\sqrt{3}}{3}.$$

</details>

<details markdown="1" id="g7">
<summary>Problem 7: Cauchy problem for a second-order linear equation <span class="exam-refs">— Lesson: <a href="https://differential-equation-self-learning.pages.dev/contents/en/chapter02/02_02_Constant_Coeff_Real_Roots/">ODE 02-02</a></span></summary>

- The characteristic equation of $$y''-y=0$$ is $$r^{2}-1=0$$, with distinct real roots $$r=\pm 1$$. The general solution is $$y=C_1e^{x}+C_2e^{-x}$$, so $$y'=C_1e^{x}-C_2e^{-x}$$.
- Initial conditions: $$y(0)=C_1+C_2=2$$, $$y'(0)=C_1-C_2=1$$, hence $$C_1=\dfrac{3}{2}$$, $$C_2=\dfrac{1}{2}$$.
- Solution: $$y(x)=\dfrac{3}{2}e^{x}+\dfrac{1}{2}e^{-x}$$.

</details>

</div>
