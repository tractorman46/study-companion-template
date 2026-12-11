---
concept: shared:lagrange-multiplier
title: "Recap: optimising under a constraint (Lagrange multipliers)"
est_minutes: 12
---
:::: pretest {#b-pre}
You must split all of your savings between two funds; the two fractions have to add up to exactly 1. Without the "add up to 1" rule, the way to have the least risk is obvious: invest nothing at all. With the rule, can you still find the least risky split just by setting derivatives to zero? What goes wrong if you try?

::: answer
Setting the derivatives of the risk to zero *ignores the rule* and lands on "invest nothing" (both fractions 0), which breaks the constraint. You need a way to build the rule into the problem before differentiating. That is what a Lagrange multiplier does: it adds the constraint to the objective with a price on violating it, and then ordinary first-order conditions work again.
:::
::::

::: intuition {#b-int source=general src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:25"}
Most choices in finance have a constraint: the weights must sum to 1, the portfolio must reach a target return, spending cannot exceed income. The [[first-order-condition|first-order condition]] ("derivative = 0") finds the best point when you are free to move in every direction. Under a constraint you are not: you must stay on the line the constraint draws, and the best point on that line usually does **not** have a zero slope in every direction.

**The trick.** Joseph-Louis Lagrange's idea is to fold the constraint into the objective. Suppose you minimise $f(x, y)$ subject to $g(x, y) = c$. Build the **Lagrangian**

$$\mathcal{L}(x, y, \lambda) = f(x, y) + \lambda\,[\,c - g(x, y)\,].$$

The new variable $\lambda$ is the **[[lagrange-multiplier|Lagrange multiplier]]**. Now take the first-order conditions for $x$, $y$ *and* $\lambda$, and set all of them to zero. The condition for $\lambda$ is just $c - g(x, y) = 0$, the constraint itself. So the solution is guaranteed to respect the constraint, and among points that respect it, it is the best one.

**Why it works: tangency.** Picture the level curves of $f$ (all points with the same value, like contour lines on a map) and the constraint line. Moving along the constraint, you cross level curves of lower and lower value until you reach the point where the constraint just *touches* a level curve without crossing it. There, a small step along the line no longer changes $f$, which is the constrained version of "slope = 0". The first-order conditions of the Lagrangian say exactly this.

**What λ means.** At the optimum, $\lambda$ measures how much the best attainable value of $f$ changes if the constraint is loosened by one unit (if $c$ rises by 1). It is the "price" of the constraint. A $\lambda$ near zero means the constraint hardly matters; a large one means it binds hard.

**Example: a fence.** You have 40 m of fence for a rectangular garden and want the largest area $xy$, so the constraint is $2x + 2y = 40$. The Lagrangian is $xy + \lambda(40 - 2x - 2y)$. The conditions are $y - 2\lambda = 0$, $x - 2\lambda = 0$ and $2x + 2y = 40$. The first two give $x = y$, the third $x = y = 10$, so the area is 100 m² and $\lambda = 5$. One more metre of fence adds about 5 m² of area: with 41 m the best square has sides 10.25 and area 105.06.
:::

::: visual {#b-vis source=general src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:25"}
![Elliptical level curves of half the portfolio variance in the (w1, w2) plane, a straight constraint line w1 + w2 = 1, and the point where the line touches the lowest level curve](figures/lagrange-tangency.png)

Two fictional assets (standard deviations 0.20 and 0.30, correlation 0.2). The ovals are level curves of $\tfrac12$·portfolio variance; the smallest sits around "invest nothing" (the grey cross). The constraint forces you onto the red line. The best point on the line is where it just touches an oval: $w_1 = 0.736$, $w_2 = 0.264$.
:::

:::: worked {#b-work source=general src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:25"}
**Worked example: the least risky split between two assets.** Asset 1 has variance $\sigma_1^2 = 0.04$, asset 2 has $\sigma_2^2 = 0.09$, and their covariance is $\sigma_{12} = 0.012$. Find the weights $w_1, w_2$ that minimise $\tfrac12$·variance subject to $w_1 + w_2 = 1$. (The $\tfrac12$ only tidies the derivatives; it does not move the minimum. The slides use it too.)

1. Lagrangian: $\mathcal{L} = \tfrac12\,(w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\sigma_{12}) + \gamma\,(1 - w_1 - w_2)$. The multiplier is called $\gamma$ here, as on slide 25 for the same constraint.
2. FOC for $w_1$: $w_1\sigma_1^2 + w_2\sigma_{12} - \gamma = 0$.
3. FOC for $w_2$: $w_2\sigma_2^2 + w_1\sigma_{12} - \gamma = 0$.
4. FOC for $\gamma$: $w_1 + w_2 = 1$.
5. Steps 2 and 3 both equal $\gamma$, so $w_1\sigma_1^2 + w_2\sigma_{12} = w_2\sigma_2^2 + w_1\sigma_{12}$, which gives $w_1(\sigma_1^2 - \sigma_{12}) = w_2(\sigma_2^2 - \sigma_{12})$.
6. Substitute $w_2 = 1 - w_1$ and solve: $w_1 = \dfrac{\sigma_2^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}} = \dfrac{0.078}{0.106} = 0.736$, so $w_2 = 0.264$.
7. Multiplier: $\gamma = w_1\sigma_1^2 + w_2\sigma_{12} = 0.0294 + 0.0032 = 0.0326$. This equals the minimum variance itself ($0.0326$, a standard deviation of 18.1%).

::: why Why does the safer asset get more weight, but not all of it?
Asset 1 has the lower variance, so most money goes there. But the two assets are not perfectly correlated, so adding some of asset 2 lets their ups and downs partly cancel. A 100% position in asset 1 has a standard deviation of 20%; the mix gets down to 18.1%.
:::

::: why Why is γ the minimum variance here?
Loosen the constraint to $w_1 + w_2 = b$. Every weight scales with $b$, so the minimum of $\tfrac12$·variance is $\tfrac12 b^2 \sigma^2_{\min}$. Its derivative with respect to $b$ at $b = 1$ is $\sigma^2_{\min}$: exactly the "price of the constraint" that $\gamma$ measures.
:::
::::

::: connections {#b-conn source=general}
- **Advanced Investments, lecture 1 (slide 25):** the mean-variance problem minimises $\tfrac12\omega'V\omega$ with two constraints, a target return (multiplier $\lambda$) and weights summing to 1 (multiplier $\gamma$). Same recipe, with vectors instead of two weights.
- **Common mistakes:** forgetting the first-order condition for the multiplier, which is what imposes the constraint; and mixing up the course's two uses of $\gamma$ and $\lambda$ (as multipliers in lecture 1, but as the intercept and risk premia of the pricing line in lecture 2).
:::

:::: check {#b-chk}
1. In a Lagrangian, what does setting the derivative with respect to the multiplier to zero give you?

::: answer
The constraint itself. The Lagrangian adds $\lambda[c - g(x, y)]$, and its derivative with respect to $\lambda$ is $c - g(x, y)$, so setting it to zero forces $g(x, y) = c$.
:::

2. Redo the two-asset example with zero covariance ($\sigma_{12} = 0$). What are the minimum-variance weights?

::: answer
$w_1 = \sigma_2^2/(\sigma_1^2 + \sigma_2^2) = 0.09/0.13 = 0.692$ and $w_2 = 0.308$. Each asset gets a weight proportional to the *other* asset's variance.
:::

3. In the fence example $\lambda = 5$. What does that tell you?

::: answer
That one extra metre of fence raises the largest possible area by about 5 m². The multiplier is the value of loosening the constraint by one unit.
:::
::::

::: exam {#b-exam}
Not examined on its own; derivations in Advanced Investments are followed, not reproduced (signal inv-s03). The Lagrangian of slide 25 is printed on the formula sheet, so what you need is to recognise what each term does.
:::

::: summary {#b-sum}
To optimise under a constraint, add the constraint to the objective with a multiplier and take first-order conditions for every variable, including the multiplier. The multiplier's condition returns the constraint, so the solution respects it. At the solution the constraint line just touches a level curve of the objective. The multiplier measures how much the optimum improves if the constraint is loosened by one unit.
:::
