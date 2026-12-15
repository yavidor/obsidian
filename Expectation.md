---
permalink: 53120900-7333-4102-9e83-17f0e21ab997
modified: 2026-12-15T09:42:30+02:00
created: 2026-12-15T09:34:03+02:00
---

# Definition

> [!TODO] Make it better
> This is from a short reminder we did on lecture ${11}$,  since I did not come to lecture ${10}$, I should rewrite this part

If $X$ is a [[Random Variables#Discrete random variables|discrete random variable]] then
$$
	\mathbb{E}_{X} = \sum_{a} a p_{X}\left( a \right) 
$$
If $X$ is continuous then
$$
	\mathbb{E}_{X} = \int_{-\infty}^{\infty} af_{X}\left( a \right)  \, da
$$
# Theorem (The tail formula)
If $X$ is a [[Random Variables|random variable]] such that $\mathbb{E}_{X}$ is defined, then
$$
	\mathbb{E}_{X} = \int_{0}^{\infty} \left( \mathbb{P}\left( X>t \right) -\mathbb{P}\left( X<-t \right)  \right)  \, dt 
$$
In particular, if $X\geq0$ then 
$$
	\mathbb{E}_{X}= \int_{0}^{\infty} \mathbb{P}\left( X>t \right)  \, dt 
$$
This is true for all random variables
## Example
Take  $X \sim Exp\left( \lambda \right)$. We saw that
$$
	\mathbb{P}\left( X>t \right) = e^{ -\lambda t }
$$
And so
$$
	\mathbb{E}_{X}=\int_{0}^{\infty} e^{ -\lambda t } \, dt= \frac{e^{ -\lambda t }}{-\lambda}\bigg|^\infty _{0} = \frac{1}{\lambda}
$$

> [!DANGER] THIS IS NOT ROSS CERTIFIED
> THIS IS NOT HOW YOU SOLVE AN [[אינטגרל לא אמיתי|IMPROPER INTEGRAL]]
> .
> .
> .
> .
> But it kinda is...

