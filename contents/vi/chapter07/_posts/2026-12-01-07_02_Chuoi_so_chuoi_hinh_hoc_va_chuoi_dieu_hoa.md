---
layout: post
title: "Chuỗi số, chuỗi hình học và chuỗi điều hoà"
chapter: '07'
order: 2
owner: Nguyen Le Linh
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Tổng riêng và sự hội tụ của chuỗi, tổng của chuỗi hình học, chuỗi lồng nhau, điều kiện cần và sự phân kỳ của chuỗi điều hoà."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu.** Sau bài này bạn có thể:

- định nghĩa tổng của chuỗi qua dãy tổng riêng;
- tính tổng chuỗi hình học và chuỗi lồng nhau (telescoping);
- dùng điều kiện cần $a_n\to0$ để chứng minh chuỗi phân kỳ;
- chứng minh chuỗi điều hoà phân kỳ và ước lượng tổng riêng của nó;
- tính giá trị hiện tại của niên kim và tổng phần thưởng chiết khấu trong học tăng cường.

</div>

## Vì sao cần bài này

Một quả bóng nảy vô số lần; tổng quãng đường đi được có hữu hạn không? Một khoản trợ cấp trả mỗi năm mãi mãi đáng giá bao nhiêu hôm nay? Một tác tử học tăng cường nhận phần thưởng ở mỗi bước, mỗi bước sau được nhân với $\gamma<1$; tổng phần thưởng là bao nhiêu? Cả ba câu hỏi là tổng của **vô hạn** số hạng.

## Chuỗi và tổng riêng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chuỗi số).** Với dãy $(a_n)$, tổng riêng thứ $N$ là $S_N=a_1+a_2+\dots+a_N$. Chuỗi $\sum_{n=1}^\infty a_n$ **hội tụ** và có tổng $S$ nếu $S_N\to S$; ngược lại chuỗi **phân kỳ**.
</div>

Nếu $\sum a_n=A$ và $\sum b_n=B$ thì $\sum(\alpha a_n+\beta b_n)=\alpha A+\beta B$ (quy tắc giới hạn cho tổng riêng). Bỏ đi hoặc thêm vào hữu hạn số hạng không thay đổi tính hội tụ.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Chuỗi hình học).** Với $a\ne0$, chuỗi $\sum_{n=0}^\infty ar^n$ hội tụ khi và chỉ khi $\lvert r\rvert<1$, và khi đó

$$\sum_{n=0}^\infty ar^n=\frac a{1-r} .$$

</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $r\ne1$: $S_N=a+ar+\dots+ar^N$ và $rS_N=ar+\dots+ar^{N+1}$. Trừ hai đẳng thức: $(1-r)S_N=a(1-r^{N+1})$, nên $S_N=a\dfrac{1-r^{N+1}}{1-r}$. Khi $\lvert r\rvert<1$, $r^{N+1}\to0$ và $S_N\to\dfrac a{1-r}$. Khi $\lvert r\rvert\ge1$, $ar^N$ không dần về 0 nên chuỗi phân kỳ (định lý 2).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- $0.999\ldots=\dfrac9{10}+\dfrac9{100}+\dots=\dfrac{9/10}{1-1/10}=1$.
- $\sum_{n=1}^\infty\dfrac1{n(n+1)}$: vì $\dfrac1{n(n+1)}=\dfrac1n-\dfrac1{n+1}$, tổng riêng **lồng nhau**: $S_N=1-\dfrac1{N+1}\to1$.
</div>

## Điều kiện cần và chuỗi điều hoà

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Điều kiện cần).** Nếu $\sum a_n$ hội tụ thì $a_n\to0$. Tương đương: nếu $a_n\not\to0$ thì chuỗi phân kỳ.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $a_n=S_n-S_{n-1}\to S-S=0$.
</div>

Chiều ngược lại **sai**: $a_n\to0$ chưa đủ để chuỗi hội tụ.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Chuỗi điều hoà phân kỳ).** $\displaystyle\sum_{n=1}^\infty\frac1n=\infty$, dù $\dfrac1n\to0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (Oresme, thế kỷ 14).** Gom thành nhóm có $1,1,2,4,8,\dots$ số hạng:

$$1+\tfrac12+\left(\tfrac13+\tfrac14\right)+\left(\tfrac15+\dots+\tfrac18\right)+\dots\ge1+\tfrac12+\tfrac24+\tfrac48+\dots$$

Mỗi nhóm $\left(\tfrac1{2^{k-1}+1}+\dots+\tfrac1{2^k}\right)$ có $2^{k-1}$ số hạng, mỗi số hạng $\ge\tfrac1{2^k}$, nên nhóm $\ge\tfrac12$. Vậy $S_{2^k}\ge1+\tfrac k2\to\infty$. Tổng riêng tăng, nên $S_N\to\infty$.
</div>

Chuỗi điều hoà phân kỳ rất chậm: $S_N\approx\ln N+0.5772$ (hằng số Euler–Mascheroni; bài 07_03 giải thích $\ln N$). Một triệu số hạng chỉ cho $S_{10^6}\approx14.39$.

## Video ngắn

{% include reel.html src="harmonic-stacking.mp4" caption="Chồng khối nhô khỏi mép bàn: độ nhô bằng nửa tổng điều hoà, lớn mãi không có trần; so sánh với tích phân ∫ dx/x và hằng số Euler 0.5772, chuỗi 1/n² hội tụ về π²/6, chuỗi đan dấu về ln 2, bỏ mọi số có chữ số 9 thì hội tụ (≈ 22.92), và chỉ giữ 1/p nguyên tố thì vẫn phân kỳ như ln(ln n) (video không lời, khoảng 3 phút 5 giây)." %}

## Ứng dụng

**Kinh tế: niên kim.** Nhận $P$ đồng vào cuối mỗi năm trong $n$ năm, lãi suất $i$ mỗi năm. Giá trị hiện tại là tổng hữu hạn của chuỗi hình học công bội $\tfrac1{1+i}$:

$$PV=\sum_{k=1}^n\frac P{(1+i)^k}=P\,\frac{1-(1+i)^{-n}}i .$$

Với $P=10$ triệu, $i=8\%$, $n=10$: $PV\approx67.10$ triệu. Khi $n\to\infty$ (trợ cấp vĩnh viễn): $PV=\tfrac Pi=125$ triệu.

**Học máy: chiết khấu trong học tăng cường.** Tổng phần thưởng chiết khấu là $G=\sum_{k=0}^\infty\gamma^kr_k$. Nếu mọi $\lvert r_k\rvert\le R$ và $0\le\gamma<1$ thì $\lvert G\rvert\le\dfrac R{1-\gamma}$. Với $\gamma=0.9$ và phần thưởng 1 mỗi bước, $G=10$: $\tfrac1{1-\gamma}$ thường được gọi là "tầm nhìn hiệu dụng" của tác tử.

**Tin học: thuật toán chia để trị.** Nếu mỗi tầng đệ quy chỉ làm việc trên một nửa dữ liệu của tầng trước (ví dụ tìm trung vị bằng quickselect trong trường hợp tốt), tổng công việc là $n+\tfrac n2+\tfrac n4+\dots\le2n$: tuyến tính.

**Vật lý: quả bóng nảy.** Thả từ 2 m, mỗi lần nảy cao bằng 80% lần trước. Quãng đường $=2+2\sum_{k=1}^\infty2\cdot0.8^k=2+2\cdot\dfrac{1.6}{0.2}=18$ m: vô số lần nảy nhưng quãng đường hữu hạn.

## Bài tập

**Cơ bản.**

1. Tính $\sum_{n=0}^\infty\left(\tfrac23\right)^n$ và $\sum_{n=1}^\infty3\left(-\tfrac12\right)^n$.
2. Viết $0.272727\ldots$ dưới dạng phân số.

<details markdown="1">
<summary>Đáp án</summary>

1. $3$; $3\cdot\dfrac{-1/2}{1+1/2}=-1$.
2. $\dfrac{27}{100}\cdot\dfrac1{1-1/100}=\dfrac{27}{99}=\dfrac3{11}$.

</details>

**Trung bình.**

3. Tính $\sum_{n=1}^\infty\dfrac1{n^2+3n+2}$.
4. Chứng minh $\sum\dfrac n{n+1}$ và $\sum\ln\left(1+\dfrac1n\right)$ phân kỳ.
{: start="3"}

<details markdown="1">
<summary>Đáp án</summary>

3. $\dfrac1{(n+1)(n+2)}=\dfrac1{n+1}-\dfrac1{n+2}$, lồng nhau: tổng $\tfrac12$.
4. $\tfrac n{n+1}\to1\ne0$. Với chuỗi thứ hai $a_n\to0$ nhưng tổng riêng lồng nhau: $S_N=\ln(N+1)\to\infty$.
{: start="3"}

</details>

**Nâng cao.**

5. Biến ngẫu nhiên hình học $X$ (số lần thử đến khi thành công lần đầu, xác suất thành công $p$) có $P(X=k)=p(1-p)^{k-1}$. Chứng minh tổng các xác suất bằng 1 và $E[X]=\sum_{k\ge1}kp(1-p)^{k-1}=\dfrac1p$.
6. Với $\lvert x\rvert<1$, tính $\sum_{k=1}^\infty kx^k$, rồi suy ra $\sum_{k\ge1}\dfrac k{2^k}$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý</summary>

5. Chuỗi hình học công bội $q=1-p$. Với $T=\sum kq^{k-1}$: $T-qT=\sum_{k\ge0}q^k=\tfrac1{1-q}$, nên $T=\tfrac1{(1-q)^2}=\tfrac1{p^2}$ và $E[X]=pT=\tfrac1p$.
6. Cùng mẹo: $\sum kx^k=\dfrac x{(1-x)^2}$. Với $x=\tfrac12$: tổng bằng 2.
{: start="5"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\sum a_n=\lim S_N$; chuỗi hội tụ khi dãy tổng riêng hội tụ.
- Chuỗi hình học $\sum_{n\ge0}ar^n=\tfrac a{1-r}$ khi $\lvert r\rvert<1$, phân kỳ khi $\lvert r\rvert\ge1$.
- Chuỗi lồng nhau: viết $a_n=b_n-b_{n+1}$, khi đó $S_N=b_1-b_{N+1}$.
- Nếu $a_n\not\to0$ thì chuỗi phân kỳ; nhưng $a_n\to0$ chưa đủ: chuỗi điều hoà phân kỳ, $S_N\approx\ln N$.
- Niên kim, chiết khấu phần thưởng và quả bóng nảy đều là chuỗi hình học.
</div>
