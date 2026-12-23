#!/bin/bash
# Create the easy-tikz chart for Markov's inequality applied to binomial distribution

CHART='show x from 0 to 45 and y from 0 to 1.2
axes in the middle
title P(X >= 3/4 n) for X ~ Bin(n, 1/2), n = 40
slider n from 10 to 100, starting at 40, in steps of 5
plot the binomial distribution with n = n and p = 1/2 in blue, thick
plot the binomial distribution with n = 3n/4 and p = 1/2 in red, dashed, hidden
mark where f(n) and f(3n/4) cross in green
shade P(n >= 3n/4), labelled
write "P(X >= 30) = {p:4}" at (-4.5, 1.05)
write "Markov bound: E[X]/30 = {E:X}/30" at (-4.5, 0.95)
write "True probability: {p:4}" at (-4.5, 0.85)' > /tmp/chart.txt
cat /tmp/chart.txt
