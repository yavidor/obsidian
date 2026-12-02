---
permalink: 9511faa6-0563-47a9-bc17-1daa0940b91f
modified: 2026-12-02T04:10:55+02:00
created: 2026-12-01T21:52:49+02:00
tags:
  - aoc
  - מדמח
  - אישי
cssclasses:
  - ltr
---
As of now, I still have not decided if I'm going to use C++ or Scheme.
For now I'm doing it with scheme.
If I see that it ruins my motivation I'll move to C++.
# Part 1
First day, so the problem itself shouldn't be too hard.
I've decided to create a list of pairs `(value occ)` where `occ` is the amount of occurrences of `value`.
Then extract the node with the maximum `occ`, delete it and repeat this three times.
Pretty straight forward
# Part 2
Still straight forward, needed to refactor the `extract-max` to `extract-f`, where it gets a comparison function as well, so I could give it `max` for part ${1}$ and `min` for part ${2}$
# Ugliest part
Scheme tends to look pretty funny/ugly, this time my favorite is the function that inserts a new pair to the list
```scheme
(define insert
  (letrec
    ((in (lambda (l el)
          (if (null? l)
            (cons (cons el 1) '())
            (if (= el (caar l))
              (cons (cons el (+ (cdar l) 1)) (cdr l))
              (cons (car l) (in (cdr l) el)))))))
    in))
```
# Wrong assumptions
A big part of AoC is to not program a solution that is hardwired for part ${1}$, but a flexible solution that would adapt nicely for part ${2}$.
This time I made the wrong assumption that the `max` function will accompany me to the second part.