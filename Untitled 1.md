---
permalink: e8c0ebcd-3cdc-416a-9c51-361c661b2809
modified: 2026-11-29T16:20:08+02:00
created: 2026-11-29T16:12:50+02:00
---
$$
	x^{4}+y^{4}-2\left( x-y \right) ^{2}
$$

```easy-tikz
3d
set boxAspect = "equal"
set boxRatio = [1,2,1200]
set rotationX = 23
set rotationZ = 44
size 12 x 8
equal scale
with a fine grid
set majorTickNum = 9
set showSlidersInNote = false
turning
plot f1(x, y) = x^4+y^4-2(x-y)^2 for y from -10 to 10, mesh 0.6, with 37 samples
then
```