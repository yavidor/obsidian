---
permalink: fa71a290-2ff3-4e9b-bb77-ba95d986da38
modified: 2026-12-16T20:26:28+02:00
created: 2026-12-02T18:39:53+02:00
cssclasses:
  - ltr
tags:
  - lambda-calculus
---
$$
\left(	\left( \lambda x.M_{x} \right) ~A\right) \to_{\beta} M_{A}
$$
# Successor
$$
	S^{+}\equiv\lambda nsz.s~\left( n~s~z \right) 
$$
# Predecessor
## Step
$$
	p^{-} \equiv \lambda p. \left< (\pi^{2}_{2} ~~p),\left( S^{+} ~(\pi^{2}_{2}~~p) \right)   \right> 
$$
## "Main"
$$
P^{-} \equiv \lambda n.\pi^{2}_{1} \left( n ~~p^{-}~\left< C_{0},C_{0} \right>  \right) 
$$
## Division
No way, it requires to define the [[מספרים רציונליים|rationals]] and I don't want to do it right now.
## Predecessor of 1
$$
	\begin{gather}
	\left( P^{-} ~C_{1} \right) \equiv \left( \lambda n.\pi_{1}^{2}\left( n~~p^{-}~\left< C_{0},C_{0} \right>  \right)  \right)~ C_{1} \\
	\to_{\beta} \pi_{1}^{2}\left( C_{1}~~p^{-} \left< C_{0},C_{0} \right>  \right) \equiv \pi_{1}^{2}(\left( \lambda sz.s~z \right)~p^{-}~\left< C_{0},C_{0} \right> )  \\
	\to_{\beta} \pi_{1}^{2}\left( p^{-}~ \left< C_{0},C_{0} \right>  \right) \equiv \pi_{1}^{2}\left(\left(\lambda p. \left< (\pi^{2}_{2} ~~p),\left( S^{+} (\pi^{2}_{2}~~p) \right)   \right>  \right) ~\left< C_{0},C_{0} \right> \right) \\
	\to_{\beta} \pi_{1}^{2}~ \left< \pi_{2}^{2}~ \left< C_{0},C_{0} \right>,\left( S^{+}\left( \pi_{2}^{2} \left< C_{0},C_{0} \right>  \right)  \right)   \right>  \\
	\equiv \pi_{1}^{2}  \left< C_{0}, \left( S^{+}~C_{0} \right)  \right>    \equiv \pi_{1}^{2}~\left< C_{0},C_{1} \right>  \equiv C_{0}
	\end{gather}
$$
# Arithmetic
## Addition
$$
	+ \equiv\lambda ab.a~S^{+}~b
$$
## Subtraction
$$
	- \equiv\lambda ab.a~P^{-}~b
$$
## Multiplication
$$
	*\equiv\lambda ab.b~\left( +~a \right)~ C_{0}
$$
# Factorial
## Step
$$
! \equiv Y~~\left( \lambda \underbrace{ x }_{ For~Y }. \lambda n.n~\left( \lambda \underbrace{ b }_{ nothing }.* ~n ~\left(x~\left( P^{-}~n \right)   \right)   \right)  ~~C_{1}  \right)
$$