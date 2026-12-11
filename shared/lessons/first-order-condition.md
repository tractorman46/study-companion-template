---
concept: shared:first-order-condition
title: "Recap: maximising with a derivative (the first-order condition)"
est_minutes: 10
---
:::: pretest {#b-pre}
You are walking along a hill path in thick fog and want to stop exactly at the highest point. You can't see the top, but you can feel whether the ground under your feet slopes up or down. How do you know when you are at the top?

::: answer
When the ground is **flat**: it no longer slopes up in front of you, and it doesn't yet slope down. Before the top the path rises (positive slope), after it the path falls (negative slope), so the top is where the slope is exactly zero. That is the whole idea of the first-order condition. The derivative is the slope, and at the best point it is zero.
:::
::::

::: intuition {#b-int source=general src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:16-17, 25"}
Economics is full of "choose the best amount" problems: how much to consume today, how much of an asset to buy, which portfolio weights to pick. The tool behind almost all of them is the same.

**The derivative is a slope.** For a function $f(x)$, the derivative $f'(x)$ says how much $f$ changes when you nudge $x$ up by a tiny amount. If $f'(x) > 0$, a little more $x$ raises $f$, so you are not at the top yet: increase $x$. If $f'(x) < 0$, a little more $x$ lowers $f$: you went too far, so decrease $x$. Only where $f'(x) = 0$ is there no small change that helps. So at the best point (a maximum or a minimum that is not at an edge) the derivative must be zero. Writing down "derivative = 0" and solving it is called the **[[first-order-condition|first-order condition]]**, or FOC.

**Example: a stall's daily profit.** A market stall earns profit $f(x) = 10x - x^2$ (in EUR 10s) when it hires $x$ helpers for the day. Each helper adds sales (the $10x$), but the stall gets crowded (the $-x^2$). The derivative is $f'(x) = 10 - 2x$. At $x = 2$ it is $+6$: another helper still adds profit. At $x = 8$ it is $-6$: one fewer helper would be better. Setting $10 - 2x = 0$ gives $x = 5$, the profit-maximising number (profit 25).

**Why "first-order"?** It uses only the first derivative. On its own it cannot tell a top from a bottom: a valley floor is flat too. The *second* derivative settles that. Here $f''(x) = -2 < 0$, so the curve bends down and $x = 5$ is a maximum. In the course the problems are set up so that the flat point is the one we want (lowest variance, highest utility), and the slides only use the first-order condition: "construct the first order conditions (set derivatives to zero)" (lecture 1, slide 25).

**Where it breaks.** The FOC needs a smooth function that you can nudge a little in both directions. If the best point is at an edge (you cannot hire fewer than 0 helpers), or the function jumps (a fixed fee for hiring anyone at all), the optimum need not have a zero derivative.
:::

::: visual {#b-vis source=general}
![A hump-shaped curve with tangent lines of slope +6 at x = 2, 0 at the top x = 5, and −6 at x = 8](figures/foc-slope.png)

The stall's profit $f(x) = 10x - x^2$. Left of the top the tangent slopes up (do more), right of it slopes down (do less), and at the top it is flat: $f'(5) = 0$.
:::

:::: worked {#b-work source=general src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:16-17"}
**Worked example: how much to save.** You have EUR 100 today. Every euro you save grows to EUR 1.10 next year. Your "happiness" from consuming $c_1$ today and $c_2$ next year is $\ln c_1 + 0.9 \ln c_2$, where $\ln$ is the natural logarithm. How much do you save?

1. Let $s$ be the amount saved. Then $c_1 = 100 - s$ and $c_2 = 1.10\,s$. The objective is $f(s) = \ln(100 - s) + 0.9\ln(1.10\,s)$.
2. Differentiate. The derivative of $\ln y$ is $1/y$, times the derivative of $y$ itself (the chain rule): $f'(s) = \dfrac{-1}{100 - s} + 0.9 \cdot \dfrac{1.10}{1.10\,s} = -\dfrac{1}{100 - s} + \dfrac{0.9}{s}$.
3. FOC: $\dfrac{0.9}{s} = \dfrac{1}{100 - s}$, so $0.9(100 - s) = s$, giving $90 = 1.9\,s$ and $s = 47.4$.
4. Check that it is a maximum: at $s = 10$, $f'(10) = -0.011 + 0.090 > 0$ (save more); at $s = 90$, $f'(90) = -0.100 + 0.010 < 0$ (save less). The flat point lies between, so it is the top.

::: why Why does the FOC say "the last euro saved is worth exactly as much as the last euro consumed"?
The two terms of $f'(s)$ are the loss in today's happiness and the gain in next year's happiness from saving one more euro. At the optimum they balance. If saving one more euro added more happiness tomorrow than it cost today, you should save it. This balancing is exactly the logic behind the course's pricing equation (lecture 1, slides 16-17): buy an asset until the utility you give up today equals the expected utility it brings tomorrow.
:::
::::

::: connections {#b-conn source=general}
- **Advanced Investments, lecture 1:** the SDF is derived by setting the derivative of lifetime utility with respect to the amount bought to zero (slides 16-17). The mean-variance weights come from first-order conditions of a problem with constraints, handled with the next recap, Lagrange multipliers (slide 25).
- **Common mistake:** treating "derivative = 0" as proof of a maximum. It is also true at a minimum, so check which one you have.
:::

:::: check {#b-chk}
1. $f(x) = 6x - x^2$. Find the $x$ that maximises $f$ with the first-order condition.

::: answer
$f'(x) = 6 - 2x = 0$ gives $x = 3$. Since $f''(x) = -2 < 0$ the curve bends down, so it is a maximum, with $f(3) = 9$.
:::

2. At some $x$ you find $f'(x) = -4$ for a function you want to maximise. Should you increase or decrease $x$, and why?

::: answer
Decrease it. A negative derivative means a small increase in $x$ lowers $f$, so a small decrease raises it. You are to the right of the top.
:::

3. Why can the first-order condition fail when there is a fixed fee for doing anything at all?

::: answer
A fixed fee makes the function jump between "do nothing" and "do a little". At a jump the slope is not defined, so the best choice can be the jump point (doing nothing) even though the derivative there is not zero.
:::
::::

::: exam {#b-exam}
Not examined on its own. In Advanced Investments, derivations are to be followed, not reproduced (signal inv-s03). You need this tool to follow how the SDF and the optimal portfolio weights are found.
:::

::: summary {#b-sum}
The derivative is the slope of a function. At an interior maximum or minimum the slope is zero, so solving "derivative = 0" (the first-order condition) finds the optimum. A positive derivative says do more, a negative one says do less. The condition alone cannot tell a top from a bottom, and it fails at edges and jumps.
:::
