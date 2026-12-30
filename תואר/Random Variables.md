---
permalink: 43a0e192-231c-416d-90ec-a87a0b28bdf3
tags:
  - תואר
  - מונחים
  - הסתברות
uni_subjects:
  - הסתברות
aliases:
  - RV
  - rv
  - random variable
cssclasses:
  - ltr
modified: 2026-12-30T18:09:01+02:00
created: 2026-11-15T12:10:53+02:00
---
# Definition
Let $\left( \Omega,\mathcal{F},\mathbb{P} \right)$ be a [[General Probability Space|Prob. Space]]. A <u>random variable</u> (rv) is a [[פונקציה|function]] $X:\Omega\to \mathbb{R}$ such that
$$
	 \forall a<b  . \left\{ a<X<b \right\} \in \mathcal{F} 
$$
When the meaning of $a<X<b$  is
$$
	\left\{ \omega \in \Omega:a<X\left( \omega \right) <b \right\}
$$
# Example
${20}$ balls numbered $1-20$ in an urn. Pick ${3}$ at random (together)
$$
	\Omega=\left\{ \left( i,j,k \right) :1\leq i\leq j\leq k\leq 20 \right\} 
$$
With the uniform prob.
A random variable is e.g
$$
	\begin{gather}
	X:\Omega\to \mathbb{R} \\
	X\left( i,j,k \right) = i^{2}+\cos j+e^{k}j^{3}
	\end{gather}
$$
We will compute things like
$$
	\mathbb{P}\left( a<X<b \right) = \mathbb{P}\left( \left\{ \omega \in \Omega:a<X\left( \omega \right) <b \right\}  \right) 
$$
There are more examples [[תואר/סיכומים/סמסטר ג/הסתברות/הרצאה 5|here]]
# Discrete random variables
A Random Variable $X$ is <u>discrete</u> if $\exists C\subseteq \mathbb{R}$ at most countable such that 
$$
	\mathbb{P}\left( X\in C \right) =1
$$
## Remarks
- If $\left( \Omega,\mathbb{P} \right)$ is a [[Discrete Probability Space]], then every $X:\Omega\to \mathbb{R}$ is discrete.
- But discrete r.v's exist also on uncountable probability spaces (general proc. spaces that are not discrete)
- If $X$ is discrete than the [[Distribution#The Cumulative Distribution Function|CDF]] $F_{X}\left( t \right)=\mathbb{P}\left( X\leq t \right)$ is a "step function" (maybe with countably many "jumps")
- If $X$ is discrete, to describe $\mathbb{P}_{X}$ it's enough to say what $C$ is and $\forall a\in C$ what is $\mathbb{P}\left( X=a \right)=\mathbb{P}_{X}\left( \left\{ a \right\} \right)=p_{X}\left( a \right)$. ($p_{X}$ is sometimes called the probability mass function "PMF")
# Continuous random variables
A random variable $X$ is called <u>continuous</u> if there is a function $f:\mathbb{R}\to \mathbb{R}$ such that
$$
(\star)\quad	F_{X}\left( t \right) =\mathbb{P}\left( X\leq t \right) = \int_{-\infty}^{t} f\left( y \right)  \, dy 
$$
This $f$ is called the <u>density</u> of $X$, we write $f_{X}$ .
## Remarks
- If $X$ is continuous, the $F_{X}$ is [[רציפות|continuous]], which means that $\forall a\in \mathbb{R}.\mathbb{P}\left( X=a \right)=0$
- From calculus, if $F_{X}$ is continuously differentiable then $\left( \star  \right)$ happens with $f=F_{X}'$. Same if $F_{X}$ is continuous and piece-wise continuously [[נגזרת|differentiable]]. (All our examples will be of this form (((The piece-wise continuously differentiable))))
- For all $a<b$ 
  $$
	\begin{gather}
  	\mathbb{P}\left( a\leq X\leq b \right) \underset{ Cont. }{ = }\mathbb{P}\left( a<X<b \right)  = \mathbb{P}\left( X\leq b \right) -\mathbb{P}\left( X\leq a \right) \\
	= \int_{-\infty}^{b}f_{X}-\int_{-\infty}^{a}f_{X}= \int_{a}^{b} f_{X} 
	\end{gather}
  $$
- Take a point $a \in \mathbb{R}$ (where $f_{X}$ is continuous):
  $$
  f_{X}\left( a \right) = \lim_{ \varepsilon \to 0^{+} } \left( \frac{1}{2\varepsilon} \int_{a-\varepsilon}^{a+\varepsilon} f_{X}  \right)   = \lim_{ \varepsilon \to 0^{+} } \frac{\mathbb{P}\left( a-\varepsilon<X<a+\varepsilon \right) }{2\varepsilon}
  $$
  Note that we always have $f_{X}\geq0$, but we can have $f_{X}\left( a \right)>1$ for some points $a\in \mathbb{R}$.
  - 
    $$
	\int_{-\infty}^{\infty} f_{X} = \lim_{ t \to \infty } F_{X}\left( t \right) =1
	$$
## Example
We say $X$ is <u>uniform</u> in $\left[ a,b \right]$ and write $X\sim Uni\left[ a,b \right]$ if $X$ is a continuous r.v with density
$$
	f_{X}\left( t \right) = \begin{cases}
	\frac{1}{b-a} & a<y<b   \\
	0 & otherwise
	\end{cases}
$$
```tikz

\begin{document}
\tikzset{every picture/.style={line width=0.75pt}} %set default line width to 0.75pt        

\begin{tikzpicture}[x=0.75pt,y=0.75pt,yscale=-1,xscale=1]
%uncomment if require: \path (0,300); %set diagram left start at 0, and has height of 300

%Shape: Axis 2D [id:dp2240678238379895] 
\draw  (29,261.3) -- (573,261.3)(83.4,3) -- (83.4,290) (566,256.3) -- (573,261.3) -- (566,266.3) (78.4,10) -- (83.4,3) -- (88.4,10)  ;
%Straight Lines [id:da7925745309141277] 
\draw [color={rgb, 255:red, 74; green, 144; blue, 226 }  ,draw opacity=1 ]   (7,261.3) -- (219,261.3) ;
%Straight Lines [id:da793360963202435] 
\draw [color={rgb, 255:red, 74; green, 144; blue, 226 }  ,draw opacity=1 ] [dash pattern={on 0.84pt off 2.51pt}]  (219,171.5) -- (219,261.3) ;
%Straight Lines [id:da6642316978385084] 
\draw [color={rgb, 255:red, 74; green, 144; blue, 226 }  ,draw opacity=1 ]   (364,171.5) -- (219,171.5) ;
%Straight Lines [id:da3188812399576537] 
\draw [color={rgb, 255:red, 74; green, 144; blue, 226 }  ,draw opacity=1 ] [dash pattern={on 0.84pt off 2.51pt}]  (364,262.5) -- (364,171.5) ;
%Straight Lines [id:da6319437297206526] 
\draw [color={rgb, 255:red, 74; green, 144; blue, 226 }  ,draw opacity=1 ]   (567,262.5) -- (364,262.5) ;
%Straight Lines [id:da06530688814187302] 
\draw  [dash pattern={on 0.84pt off 2.51pt}]  (91,172.02) -- (209,172.02) ;

% Text Node
\draw (214,275.4) node [anchor=north west][inner sep=0.75pt]  [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,opacity=1 ]  {$a$};
% Text Node
\draw (358,274.4) node [anchor=north west][inner sep=0.75pt]  [color={rgb, 255:red, 208; green, 2; blue, 27 }  ,opacity=1 ]  {$b$};
% Text Node
\draw (91,17.4) node [anchor=north west][inner sep=0.75pt]    {$f_{X}( t)$};
% Text Node
\draw (553,268.4) node [anchor=north west][inner sep=0.75pt]    {$t$};
% Text Node
\draw (46,147.4) node [anchor=north west][inner sep=0.75pt]    {$\frac{1}{b-a}$};


\end{tikzpicture}
\end{document}

```
Let's calculate the CDF $F_{X}$.
If $t<a$ then $F_{X}\left( t \right)= \mathbb{P}\left( X\leq t \right)=0$.
If $t>b$ then $F_{X}\left( t \right)=\mathbb{P}\left( X\leq t \right)=1$
If $a<t<b$ (the only scenario that is interesting) then
$$
	F_{X}\left( t \right) = \int_{-\infty}^{t} f_{X} = \int_{a}^{t} \frac{1}{b-a} = \frac{t-a}{b-a}
$$
## Exponential random variables
$X$ is <u>exponential</u> with parameter $\lambda>0$ if $X$ has density
$$
	f_{X}\left( a \right) = \begin{cases}
	\lambda e^{ -\lambda a } & a\geq 0 \\
	0 & a < 0
	\end{cases}
$$
We write $X \sim Exp\left( \lambda \right)$.
what is $F_{X}$?
For $t>0$
$$
	F_{X}\left( t \right) = \int_{-\infty}^{t} f_{x}= \int_{0}^{t} \lambda e^{ -\lambda a }\,da = -e^{ -\lambda a }\bigg|^t_{0} = 1-e^{ -\lambda t }
$$
But that one is annoying, so people mostly use
$$
	\mathbb{P}\left( X>t \right) = e^{ -\lambda t }
$$
## Proposition
If $g:\mathbb{R}\to \left[ 0,\infty \right)$ is piece-wise continuous and $\int_{-\infty}^{\infty} g=1$ than there exists a cont. random variable $X$ with $f_{X}=g$
### Proof
Define $G\left( t \right)= \int_{-\infty}^{t} g$. $G$ is cont, non-decreasing and $\lim_{ t \to -\infty }G\left( t \right)=0$.
From the assumption, $\lim_{ t \to \infty }G\left( t \right)=\int_{-\infty}^{\infty} g=1$
Therefore there exists a random variable $X$ with CDF $G$ (from the theorem we proved [[Distribution#Theorem - Every CDF has a random variable|here]]), and then by definition $X$ is cont. with a density function $g$.
# Normal Random Variables
We say $X$ is <u>normal</u> with parameters $\mu \in \mathbb{R}, \sigma^{2}>0$ if $X$ has density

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
  xlabel={$t$}, ylabel={$F_X (t)$},
  xmin=-3, xmax=3, ymin=-0.1, ymax=0.425,
  axis x line=middle, axis y line=middle,
  axis line style={draw=etzAxis, line width=0.45pt, -},
  major tick length=0pt, minor tick length=0pt,
  tick label style={font=\scriptsize, text=etzTick},
  xlabel style={at={(axis description cs:1,0.190476)}, anchor=west, xshift=3pt},
  ylabel style={at={(axis description cs:0.5,1)}, anchor=south, yshift=3pt},
  grid=major,
  major grid style={draw=etzGrid, draw opacity=0.12}, minor grid style={draw=etzGrid, draw opacity=0.06},
  xticklabels={},
  x tick style={draw=none},
  yticklabels={},
  y tick style={draw=none},
  trig format plots=rad,
  unbounded coords=jump,
  restrict x to domain=-63:63, restrict y to domain=-5.35:5.675,
  clip mode=individual,
]
% f
\addplot[etBlue, thick, domain=-3:3, samples=300, forget plot] {(1/sqrt((2*pi)*(1^2)))*(e^(-(((x-0)^2)/(2*(1^2)))))};
\end{axis}
\end{tikzpicture}
\end{document}
```
In calculus one shows that 
$$
 \int_{-\infty}^{\infty} e^{ -\frac{t^{2}}{2} } \, dt = \sqrt{2\pi} 
$$
The CDF of $X\sim N\left( 0,1 \right)$ is
$$
	F_{X}\left( t \right) = \int_{-\infty}^{t} \frac{1}{\sqrt{2\pi}}e^{ \frac{-u^{2}}{2} } \, du 
$$
This is not a [[פונקציה#פונקציות אלמנטריות|elementary function]], usually denoted by $\Phi \left( t \right)$
# Not Discrete - Not Continuous Random Variables

> [!WARNING] Major Yapping
> I have no idea what's going on in the second example. But I don't think it really matters.
> It is interesting though...

## Example
Flip a fair coin.
If it falls on heads, let $X$ be discrete such that $\mathbb{P}_{X}\left( 1 \right)=\mathbb{P}_{X}\left( 4 \right)= \frac{1}{2}$.
If it falls on tail, take $X \sim Uni\left[ 2,3 \right]$..
Write $B =\text{"The coin landed on head"}$
And then
$$
	\begin{gather}
	F_{X}\left( t \right) = \mathbb{P}\left( X\leq t \right)  = \mathbb{P}\left( X\leq t\big|B \right) \mathbb{P}\left( B \right) +\mathbb{P}Lr(X\leq t\big|B^{c})\mathbb{P}\left( B^{c} \right)  \\
	= \frac{1}{2 \left( \mathbb{P}\left( X\leq t \big|B \right) + \mathbb{P}\left( X\leq t\big|B^{c} \right)  \right) }
	\end{gather}
$$
If $t<1$ then $F_{X}\left( t \right)= \frac{1}{2}\left( 0+0 \right)=0$
If $1\leq t< 2$ then
$$
	F_{X}\left( t \right) = \frac{1}{2}\left( \frac{1}{2}+0 \right)  = \frac{1}{4}
$$
If $2\leq t< 3$
$$
	F_{X}\left( t \right)  = \frac{1}{2}\left( \frac{1}{2}+ \frac{t-2}{3-2} \right)  = \frac{1}{2}t - \frac{3}{4}
$$
If $3\leq t<4$
$$
	F_{X} \left( t \right) = \frac{1}{2}\left( \frac{1}{2}+1 \right)  = \frac{3}{4}
$$
If $t\geq4$ then
$$
	F_{X}\left( t \right) = \frac{1}{2}\left( 1+1 \right) =1
$$
We'll draw it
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
  xlabel={$t$}, ylabel={$F_X (t)$},
  xmin=-2, xmax=7, ymin=-0.5, ymax=1.3,
  axis x line=middle, axis y line=middle,
  axis line style={draw=etzAxis, line width=0.45pt, -},
  major tick length=0pt, minor tick length=0pt,
  tick label style={font=\scriptsize, text=etzTick},
  xlabel style={at={(axis description cs:1,0)}, anchor=west, xshift=3pt},
  ylabel style={at={(axis description cs:0.142857,1)}, anchor=south, yshift=3pt},
  grid=major,
  major grid style={draw=etzGrid, draw opacity=0.12}, minor grid style={draw=etzGrid, draw opacity=0.06},
  xtick={0,1,2,3,4,5},
  xticklabels={{$\pgfmathprintnumber{0}$},{$\pgfmathprintnumber{1}$},{$\pgfmathprintnumber{2}$},{$\pgfmathprintnumber{3}$},{$\pgfmathprintnumber{4}$},{$\pgfmathprintnumber{5}$}},
  ytick={0,0.25,0.5,0.75,1},
  yticklabels={{},{$\pgfmathprintnumber{0.25}$},{$\pgfmathprintnumber{0.5}$},{$\pgfmathprintnumber{0.75}$},{$\pgfmathprintnumber{1}$}},
  trig format plots=rad,
  unbounded coords=jump,
  restrict x to domain=-71:76, restrict y to domain=-15:16.5,
  clip mode=individual,
]
% f1
\addplot[etBlue, thick, domain=2:3, samples=10, forget plot] {((1/2)*x)-(3/4)};
% f2
\addplot[etBlue, thick, domain=3:4, samples=3, forget plot] {3/4};
% f3
\addplot[etBlue, thick, domain=1:2, samples=3, forget plot] {1/4};
% f4
\addplot[etBlue, very thick, domain=-5:1, samples=3, forget plot] {0};
% f5
\addplot[etBlue, thick, domain=4:10, samples=3, forget plot] {1};
% S1
\draw[etBlue, thin, dashed] (axis cs:1,0) -- (axis cs:1,0.25);
% S2
\draw[etBlue, thin, dashed] (axis cs:4,0.75) -- (axis cs:4,1);
\end{axis}
\end{tikzpicture}
\end{document}
```
## Definition
A random variable $X$ is called <u>mixed</u> if there exists
- A discrete random variable $Y$
- A continuous random variable $Z$
- A number $0<\alpha<1$ such that $F_{X}= \alpha \cdot F_{Y}+ \left( 1-\alpha \right)F_{Z}$
Note that $F_{X}$ is indeed non-decreasing, cont from the right with limit ${0}$ at $-\infty$ and ${1}$ at $\infty$
### Example
Consider the product space
$$
	\Omega^{\infty}= \left\{ \left( \omega_{1},\omega_{2},\omega_{3},\ldots \right) :\omega _{i}\in \left\{ 0,1 \right\}  \right\} 
$$
We have $\mathbb{P}\left( \omega_{i} =1\right)= \mathbb{P}\left( \omega_{i}=0 \right)=\frac{1}{2}$ and the $\omega_{i}$'s are ind
Define $X:\Omega\to \mathbb{R}$  as
$$
	X\left( \omega_{1},\omega_{2},\ldots \right) = \sum_{n=1}^{\infty} \frac{2\omega_{n}}{3^{n}}
$$
Note that in base ${3}$
$$
	X = 0.\left( 2\omega_{1} \right) \left( 2\omega_{2} \right) \left( 2\omega_{3} \right) \ldots
$$
So if $C \subseteq \left[ 0,1 \right]$ is the cantor set $\mathbb{P}\left( X\in C \right)=1$
For every $a\in \mathbb{R}$, $\mathbb{P}\left( X=a \right)=0$, since there's at most *one* $\omega \in\Omega^{\infty}$ such that $X\left( \omega \right)=a$.
$X$ is also not cont, essentially since $C$ contains to intervals.
I'm not sure what's the point here
# Functions of random variables
Let $\left( \Omega, \mathcal{F}, \mathbb{P}\right)$ be a probability space and $X:\Omega\to \mathbb{R}$ a random variable.
Given $h:\mathbb{R}\to \mathbb{R}$ we can consider $h\left( X \right)= h \circ X$
e.g $X^{2},e^{ X },\cos X$
## Claim
If $X$ is a random variable and $h:\mathbb{R}\to \mathbb{R}$ is piece-wise continuous (nice enough). Then $h\left( X \right)$ is a random variable.
### Proposition
If $X$ is a discrete random variable and $h:\mathbb{R}\to \mathbb{R}$ then $Y=h\left( X \right)$ is also discrete.
$$
	\mathbb{P}_{Y}\left( b \right) = \sum_{a:h\left( a \right) =b} \mathbb{P}_{X}\left( a \right) 
$$
#### Proof
$$
	\mathbb{P}_{Y}\left( b \right) =\mathbb{P}\left( Y=b \right)  = \mathbb{P}\left( h\left( X \right) =b \right) = \mathbb{P}\left( X\in h^{-1}\left( \left\{ b \right\}  \right)  \right) =\sum_{a \in h^{-1}\left( b \right) } P_{X}\left( a \right) 
$$