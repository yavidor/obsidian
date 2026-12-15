---
permalink: 53120900-7333-4102-9e83-17f0e21ab997
modified: 2026-12-15T11:18:48+02:00
created: 2026-12-15T09:34:03+02:00
cssclasses:
  - ltr
tags:
  - תואר
  - מונחים
  - הסתברות
uni_subjects:
  - הסתברות
---

# Definition

> [!TODO] Make it better
> This is from a short reminder we did on lecture ${11}$,  since I did not come to lecture ${10}$, I should rewrite this part

If $X$ is a [[Random Variables#Discrete random variables|discrete random variable]] then
$$
	\mathbb{E}{X} = \sum_{a} a p_{X}\left( a \right) 
$$
If $X$ is continuous then
$$
	\mathbb{E}{X} = \int_{-\infty}^{\infty} af_{X}\left( a \right)  \, da
$$
# Theorem (The tail formula)
If $X$ is a [[Random Variables|random variable]] such that $\mathbb{E}{X}$ is defined, then
$$
	\mathbb{E}{X} = \int_{0}^{\infty} \left( \mathbb{P}\left( X>t \right) -\mathbb{P}\left( X<-t \right)  \right)  \, dt 
$$
In particular, if $X\geq0$ then 
$$
	\mathbb{E}{X}= \int_{0}^{\infty} \mathbb{P}\left( X>t \right)  \, dt 
$$
This is true for all random variables
## Example
Take  $X \sim Exp\left( \lambda \right)$. We saw that
$$
	\mathbb{P}\left( X>t \right) = e^{ -\lambda t }
$$
And so
$$
	\mathbb{E}{X}=\int_{0}^{\infty} e^{ -\lambda t } \, dt= \frac{e^{ -\lambda t }}{-\lambda}\bigg|^\infty _{0} = \frac{1}{\lambda}
$$

> [!DANGER] THIS IS NOT ROSS CERTIFIED
> THIS IS NOT HOW YOU SOLVE AN [[אינטגרל לא אמיתי|IMPROPER INTEGRAL]]
> .
> .
> .
> .
> But it kinda is...

## Proof (for the continuous case)
$$
	\int_{0}^{\infty} \mathbb{P}\left( X>t \right)  \, dt = \int_{0}^{\infty} \left( \int_{t}^{\infty} f_{X}\left( s \right)  \, ds  \right)  \, dt  
$$
We want to Fubini the shit out of this integral
The inner integral goes from $t$ to $\infty$, the outer integral goes from $0$ to $\infty$
so it looks like this
```tikz
\usepackage{pgfplots}
\pgfplotsset{compat=1.16}
\begin{document}
\begin{tikzpicture}
\definecolor{etBlue}{HTML}{3498DB}
\definecolor{etzTick}{HTML}{8B8D98}
\definecolor{etzAxis}{HTML}{B4B7C2}
\definecolor{etzGrid}{HTML}{61719B}
\begin{axis}[
  width=10cm, height=10cm,
  xlabel={$t$}, ylabel={$s$},
  xmin=-0.5, xmax=9.5, ymin=-0.5, ymax=9.5,
  axis x line=middle, axis y line=middle,
  axis line style={draw=etzAxis, line width=0.45pt, -},
  major tick length=0pt, minor tick length=0pt,
  tick label style={font=\scriptsize, text=etzTick},
  xlabel style={at={(axis description cs:1,0.05)}, anchor=west, xshift=3pt},
  ylabel style={at={(axis description cs:0.05,1)}, anchor=south, yshift=3pt},
  grid=major,
  major grid style={draw=etzGrid, draw opacity=0.12}, minor grid style={draw=etzGrid, draw opacity=0.06},
  xtick={0,1,2,3,4,5,6,7,8,9},
  xticklabels={{},{$\pgfmathprintnumber{1}$},{$\pgfmathprintnumber{2}$},{$\pgfmathprintnumber{3}$},{$\pgfmathprintnumber{4}$},{$\pgfmathprintnumber{5}$},{$\pgfmathprintnumber{6}$},{$\pgfmathprintnumber{7}$},{$\pgfmathprintnumber{8}$},{$\pgfmathprintnumber{9}$}},
  ytick={0,1,2,3,4,5,6,7,8,9},
  yticklabels={{},{$\pgfmathprintnumber{1}$},{$\pgfmathprintnumber{2}$},{$\pgfmathprintnumber{3}$},{$\pgfmathprintnumber{4}$},{$\pgfmathprintnumber{5}$},{$\pgfmathprintnumber{6}$},{$\pgfmathprintnumber{7}$},{$\pgfmathprintnumber{8}$},{$\pgfmathprintnumber{9}$}},
  trig format plots=rad,
  unbounded coords=jump,
  restrict x to domain=-100.5:109.5, restrict y to domain=-100.5:109.5,
  clip mode=individual,
  set layers,
]
\begin{pgfonlayer}{axis background}
% R1
\fill[etBlue, fill opacity=0.2, even odd rule] (axis cs:9.5,9.5) -- (axis cs:0,9.5) -- (axis cs:0,0) -- cycle;
\end{pgfonlayer}
% f1
\addplot[black, thick, domain=0:9.5, samples=300, forget plot] {x};
\end{axis}
\end{tikzpicture}
\end{document}
```
We can write it as follows
$$
	D=\left\{ \left( t,s \right) :0\leq t\leq s \right\} 
$$
And now just like #אינפי/אינפי2 two while completely ignoring the fact that it's an improper integral we get
$$
	\int_{s=0}^{\infty} \left( \int_{t=0}^{s} f_{X}\left( s \right)  \, dt  \right)  \, ds = \int_{0}^{\infty} sf_{X}\left( s \right)  \, ds  
$$
And similarly
$$
\int_{0}^{\infty} \mathbb{P}\left( X<-t \right)  \, dt = -\int_{-\infty}^{0} sf_{X}\left( s \right)   \, ds
$$
Summing both we we get
$$
	\int_{0}^{\infty} \mathbb{P}\left( X>t \right) -\mathbb{P}\left( X<-t \right)  \, dt = \int_{-\infty}^{\infty} sf_{X}\left( s \right)  \, ds= \mathbb{E}{X}  
$$
# Expectation of a function of a random variable
## Theorem - Discrete
If $X$ is a discrete and $h:\mathbb{R}\to \mathbb{R}$ then
$$
	\mathbb{E} h\left( X \right)  =\underbrace{ \sum_{a} }_{ \text{all values }X\text{ attains} } h\left( a \right) p_{X}\left( a \right) 
$$
(Assuming this does not converge conditionally)
### Proof
Recall $Y=h\left( X \right)$ is also a discrete random variable ([[Random Variables#Functions of random variables|discussed here]]) and 
$$
p_{Y}\left( b \right) = \sum_{a:h\left( a \right) =b} p_{X}\left( a \right) 
$$
So
$$
	\mathbb{E}Y = \sum_{b} b p_{Y}\left( b \right) = \sum_{b}\sum_{a:h\left( a \right) =b}b p_{X}\left( a \right) 
$$
We'll change the order of summation because we can apparently
$$
	\sum_{a}\sum_{b:h\left( a \right) =b} b p_{X}\left( a \right) 
$$
Note that by the uniqueness property of a [[פונקציה|function]], for each $a$ there is only one $b$ such that $h\left( a \right)=b$. And such
$$
	= \sum_{a}h\left( a \right) p_{X}\left( a \right) 
$$
## Example
Liran gives us $\$1$, we roll a die, and if the result is ${6}$ he doubles our money and we roll again. Otherwise the game is over.
What is our expected earnings?
$X=\#\text{rolls}, Y=\text{Our winnings}$
Since we roll again and again until we get something except a six, $X$ is $\frac{5}{6}$ again and again and such $X\sim Geo\left( \frac{5}{6} \right)$.
Each time we succeed $Y$ doubles, until we stop getting sixes (including), and such $Y=2^{X-1}$.
So
$$
	\begin{gather}
	
	\mathbb{E}Y= \mathbb{E}2^{X-1}= \sum_{n} 2^{n-1} p_{X}\left( n \right) = \sum_{n=1}^{\infty}  2^{n-1} \cdot \left( \frac{1}{6} \right) ^{n-1} \cdot\frac{ 5}{6} \\
	= \frac{5}{6} \sum_{n=1}^{\infty}  \left( \frac{1}{3} \right) ^{n-1} = \frac{5}{6} \cdot \frac{ 1}{1-\frac{1}{3}} = \frac{5}{6} \cdot \frac{ 3}{2} = \frac{5}{4}
	\end{gather}
$$
And so the expected earnings of the game is $\$1.25$
## Theorem - Continuous
If $X$ is a continuous random variable and $h:\mathbb{R}\to \mathbb{R}$ is piece-wise [[רציפות|continuous]] then
$$
	\mathbb{E} h\left( X \right) = \int_{-\infty}^{\infty} h\left( a \right) f_{X}\left( a \right)  \, da
$$
### Proof
We'll proof when $h\geq 0$ (I think we can just split to cases otherwise but I'm not sure at this point).
By the tail formula
$$
	\mathbb{E}h\left( X \right) =\int_{0}^{\infty} \mathbb{P}\left( h\left( X \right) >t \right)  \, dt = ☺
$$
We'll define
$$
	A_{t}=\left\{ a\in R:h\left( a \right) >t \right\} \subseteq \mathbb{R}=h^{-1}\left( \left( t,\infty \right)  \right) 
$$
(note that $h^{-1}$ is the pre-image)
So
$$
	☺= \int_{0}^{\infty} \mathbb{P}\left( X\in A_{t} \right)  \, dt = \int_{0}^{\infty} \left( \int_{A_{t}}f_{X}\left( s \right) \,ds \right)  \, dt 
$$
And now if we define
$$
C=\left\{ \left( t,s \right) : t>0, s \in A_{t} \right\} = \left\{ \left( t,s \right) : t>0,h\left( s \right) >t \right\} \subseteq \mathbb{R}^{2}
$$
So by Fubini
$$
	☺ = \iint_{C} f_{X}\left( s \right) \,dtds= \int_{s=-\infty}^{\infty} \left( \int_{t=0}^{h\left( s \right) } f_{X}\left( s \right)  \, dt  \right)  \, ds = \int_{-\infty}^{\infty} h\left( s \right) f_{X}\left( s \right)  \, ds  
$$
## Example
Assume $X\sim Uni\left[ -2,3 \right]$
$$
	\mathbb{E}X^{2}= \int_{-\infty}^{\infty} a^{2}f_{X}\left( a \right)  \, da= \int_{-2}^{3} a^{2} \cdot\frac{1}{3} \, da  = \frac{a^{3}}{15}\bigg|^{3}_{-2} = \frac{35}{15}
$$
Which is way easier to compute than the manual way.
## Theorem
#### A
$$
	\mathbb{E}\left( aX \right) =a \mathbb{E}X
$$
#### B
$$
	\mathbb{E}\left( h_{1}\left( X \right) + h_{2}\left( X \right)  \right)  = \mathbb{E}h_{1}\left( X \right) +\mathbb{E}h_{2}\left( X \right) 
$$
#### C
If $\mathbb{P}\left( X=a \right)=1$ then $\mathbb{E}X=a$
#### D
If $h_{1}>h_{2}$, then $\mathbb{E}h_{1}\left( X \right)\geq \mathbb{E}h_{2}\left( X \right)$
In particular if $h\geq 0$ then $\mathbb{E}h\left( X \right)\geq 0$
### Remark
Actually for all random variables $X$ and $Y$ we have
$$
	\mathbb{E}\left( X+Y \right) = \mathbb{E}X+\mathbb{E}Y
$$
### Proof
#### A
Define $h\left( t \right)=at$ and then
$$
	\mathbb{E}\left( aX \right) = \mathbb{E} h\left( X\right) = \sum_{k} h\left( k \right) p_{X}\left( k \right) =\sum_{k}akp_{X}\left( k \right) =a\sum_{k}kp_{X}\left( k \right) = a\mathbb{E}X
$$
#### B
##### Discrete case
Kinda obvious
##### Continuous case
Set $h=h_{1}+h_{2}$ and now
$$
	\begin{gather}
	\mathbb{E}\left( h_{1}\left( X \right) +h_{2}\left( X \right)  \right) = \mathbb{E}h\left( X \right) = \int_{-\infty}^{\infty} h\left( t \right) f_{X}\left( t \right)  \, dt = \int_{-\infty}^{\infty} \left( h_{1}\left( t \right) +h_{2}\left( t \right)  \right) f_{X}\left( t \right)  \, dt   \\
	= \int_{-\infty}^{\infty} h_{1}\left( t \right) f_{X}\left( t \right)  \, dt  + \int_{-\infty}^{\infty} h_{2}\left( t \right) f_{X}\left( t \right)  \, dt  = \mathbb{E}h_{1}\left( X \right) +\mathbb{E}h_{2}\left( X \right) 
	\end{gather}
$$
#### C
Obvious
#### D
##### Discrete case
$$
	\mathbb{E}h_{1}\left( X \right) =\sum_{a}h_{1}\left( a \right) p_{X}\left( a \right) \geq \sum_{a}h_{2}\left( a \right) p_{X}\left( a \right) = \mathbb{E}h_{2}\left( X \right) 
$$
## Proposition
Assume $X\geq 0$ and $\mathbb{E}X=0$ then $\mathbb{P}\left( X=0 \right)=1$
### Proof
Fix $n \in \mathbb{N}$ and
$$
	0=\mathbb{E}x=\int_{0}^{\infty} \mathbb{P}\left( X>t \right)  \, dt \geq \int_{0}^{\frac{1}{n}} \mathbb{P}\left( X>t \right)  \, dt \geq \int_{0}^{\frac{1}{n}} \mathbb{P}\left( X> \frac{1}{n} \right)  \, dt = \frac{1}{n} \mathbb{P}\left( X> \frac{1}{n} \right)  
$$
So $\mathbb{P}\left( X> \frac{1}{n} \right)=0$ for all $n$ and such 
$$
\begin{gather}

F_{X}\left( \frac{1}{n} \right)=\mathbb{P}\left( X\leq \frac{1}{n} \right)=1 \\
\implies F_{X}\left( 0 \right)= \lim_{ n \to \infty } F_{X}\left( \frac{1}{n} \right)=1 \implies \mathbb{P}\left( X=0 \right)=1
\end{gather}
$$