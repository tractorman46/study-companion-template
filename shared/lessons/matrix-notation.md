---
concept: shared:matrix-notation
title: "Recap: vectors and matrices for portfolios"
est_minutes: 18
---
:::: pretest {#b-pre}
A portfolio holds 60% in asset 1 (expected return 5%) and 40% in asset 2 (expected return 10%). Its expected return is $0.6 \times 5\% + 0.4 \times 10\% = 7\%$. Now imagine 500 assets instead of 2. How would you write that calculation down without a 500-term sum? Guess what $\omega'\bar r$ on the lecture slides might mean.

::: answer
$\omega'\bar r$ is exactly that sum, written compactly: "multiply each weight by its asset's expected return and add everything up". $\omega$ is the list of all weights and $\bar r$ the list of all expected returns. Matrix notation is shorthand for sums like this, so one line works for 2 assets or 500.
:::
::::

::: intuition {#b-int source=general src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:24-25"}
Lecture 1 warns "NB: matrix notation!" (slide 24). Matrix notation is not new mathematics. It is bookkeeping: a compact way to write the sums you already know from the two-asset portfolio formulas. You only need five ideas.

**1. A vector is a list.** A **[[vector|vector]]** is an ordered list of numbers, written as a column. With three assets, the [[portfolio-weight|weights]] and expected returns are

$$\omega = \begin{pmatrix} 0.5 \\ 0.3 \\ 0.2 \end{pmatrix}, \qquad \bar r = \begin{pmatrix} 0.06 \\ 0.10 \\ 0.08 \end{pmatrix}.$$

**2. A prime turns a column into a row.** $\omega'$ ("omega prime", the *transpose*) is the same list written as a row: $(0.5,\ 0.3,\ 0.2)$. Rows and columns matter because of the next rule.

**3. Row times column = one number.** Multiply a row by a column by pairing the entries, multiplying each pair and adding: $\omega'\bar r = 0.5(0.06) + 0.3(0.10) + 0.2(0.08) = 0.076$. That is the portfolio's expected return, 7.6%. Two lists of the same length always give a single number this way. So $\omega'\bar r$ is shorthand for $\sum_i \omega_i \bar r_i$.

**4. A matrix is a table, and V is the table of all covariances.** With $N$ assets, the **covariance matrix** $V$ is an $N \times N$ table. The entry in row $i$, column $j$ is the [[covariance|covariance]] between assets $i$ and $j$. The diagonal ($i = j$) holds the variances. The table is symmetric, because $\operatorname{cov}(i, j) = \operatorname{cov}(j, i)$. The portfolio variance is

$$\sigma_p^2 = \omega' V \omega = \sum_i \sum_j \omega_i\,\omega_j\,V_{ij}:$$

every pair of assets, weighted by both weights. This is the double sum behind the two-asset formula (worked example below).

**5. The ones vector and the inverse.** The slides write $e$ for a vector "consisting solely of 1's" (slide 25). Then $\omega' e = \omega_1 + \omega_2 + \dots$ is the sum of the weights, so "$\omega'e = 1$" says "the weights add up to 1". Finally, $V^{-1}$ is the **[[matrix-inverse|inverse]]** of $V$: the matrix that undoes $V$, just as dividing by 4 undoes multiplying by 4. Formulas with $V^{-1}$ are the matrix version of "divide by the risk". You will never compute a large inverse by hand; spreadsheets and software do it.

**The one rule that prevents errors: shapes must fit.** A row of length $N$ times a column of length $N$ gives a number. A table ($N \times N$) times a column (length $N$) gives a column: $V\omega$ is a list with one entry per asset. If shapes do not fit, the product is not defined, which is a useful check on any formula.
:::

:::: formal {#b-formal source=general src="investments/slides/Lecture Advanced Investments - sep 2nd 2026 for Canvas.pdf:24-25"}
1. [definition] Column vector $\omega = (\omega_1, \dots, \omega_N)'$; transpose $\omega' = (\omega_1, \dots, \omega_N)$.
2. [definition] Product of a row and a column of the same length: $a'b = \sum_{i=1}^{N} a_i b_i$, a single number (a *scalar*). Note $a'b = b'a$.
3. [definition] Matrix times column: $(V\omega)_i = \sum_j V_{ij}\,\omega_j$, a column.
4. [identity] Combining 2 and 3: $\omega'V\omega = \sum_i \omega_i (V\omega)_i = \sum_i\sum_j \omega_i\omega_j V_{ij}$.
5. [definition] Ones vector $e = (1, \dots, 1)'$, so $\omega'e = \sum_i \omega_i$.
6. [definition] Inverse: $V^{-1}V = VV^{-1} = I$, where the *identity matrix* $I$ has 1s on the diagonal and 0s elsewhere ($I\omega = \omega$ for every $\omega$).
7. [identity] For a $2 \times 2$ matrix: $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$, which exists only if $ad - bc \neq 0$.

::: note Why must $ad - bc \neq 0$ for a covariance matrix?
For two assets $ad - bc = \sigma_1^2\sigma_2^2 - \sigma_{12}^2 = \sigma_1^2\sigma_2^2(1 - \rho^2)$. This is zero only if the correlation is exactly $\pm 1$. Then one asset is a perfect copy (or mirror) of the other, and a portfolio of the two can have zero risk. Formulas that divide by "the risk" then break down.
:::
::::

:::: worked {#b-work source=general}
**Worked example: two assets, written both ways.** Weights $\omega = (0.7, 0.3)'$. Variances $0.04$ and $0.09$, covariance $0.012$:

$$V = \begin{pmatrix} 0.04 & 0.012 \\ 0.012 & 0.09 \end{pmatrix}.$$

1. $V\omega = \begin{pmatrix} 0.04(0.7) + 0.012(0.3) \\ 0.012(0.7) + 0.09(0.3) \end{pmatrix} = \begin{pmatrix} 0.0316 \\ 0.0354 \end{pmatrix}$, one number per asset.
2. $\omega'V\omega = 0.7(0.0316) + 0.3(0.0354) = 0.02212 + 0.01062 = 0.03274$.
3. The familiar formula: $\omega_1^2\sigma_1^2 + \omega_2^2\sigma_2^2 + 2\omega_1\omega_2\sigma_{12} = 0.49(0.04) + 0.09(0.09) + 2(0.21)(0.012) = 0.0196 + 0.0081 + 0.00504 = 0.03274$. The same number: the matrix form *is* the old formula.
4. The inverse: $ad - bc = 0.0036 - 0.000144 = 0.003456$, so $V^{-1} = \dfrac{1}{0.003456}\begin{pmatrix} 0.09 & -0.012 \\ -0.012 & 0.04 \end{pmatrix} = \begin{pmatrix} 26.04 & -3.47 \\ -3.47 & 11.57 \end{pmatrix}$.

::: why Why does the covariance appear twice in step 3 ("2 ω₁ω₂σ₁₂")?
The table $V$ has the covariance in two cells, row 1 column 2 and row 2 column 1. The double sum visits both, and each visit contributes $\omega_1\omega_2\sigma_{12}$.
:::

::: why A preview: what does $V^{-1}e$ do?
$V^{-1}e = (26.04 - 3.47,\ -3.47 + 11.57)' = (22.57,\ 8.10)'$. Divide by its total, 30.67, and you get $(0.736,\ 0.264)$: the minimum-variance weights for these two assets, found in the Lagrange recap. Formulas with $V^{-1}$ recur throughout the optimal-portfolio lessons.
:::
::::

::: connections {#b-conn source=general}
- **Advanced Investments, lecture 1:** portfolio return $\bar r_p = \omega'\bar r$ and variance $\sigma_p^2 = \omega'V\omega$ (slides 24-25); the optimal weights are built from $V^{-1}\bar r$ and $V^{-1}e$ (slides 26-27). Lecture 2's linear factor SDF $m = a + b'f$ uses the same row-times-column product.
- **Common mistakes:** writing $\omega V \omega'$ (the shapes do not fit: it would be a table, not a number); and forgetting that $e$ on these slides is the ones vector, not an endowment.
:::

:::: check {#b-chk}
1. $\omega = (0.25, 0.75)'$ and $\bar r = (0.04, 0.12)'$. Compute $\omega'\bar r$ and $\omega'e$.

::: answer
$\omega'\bar r = 0.25(0.04) + 0.75(0.12) = 0.01 + 0.09 = 0.10$, a 10% expected return. $\omega'e = 0.25 + 0.75 = 1$: the weights sum to 1.
:::

2. With 4 assets, how many numbers does $V$ contain, and how many of them are variances?

::: answer
$4 \times 4 = 16$ numbers. The 4 on the diagonal are variances; the other 12 are covariances, appearing in symmetric pairs (6 distinct ones).
:::

3. Is $V\omega$ a number or a list? And $\omega'V\omega$?

::: answer
$V\omega$ is a list (a column vector, one entry per asset): a table times a column. $\omega'V\omega$ is a single number, the portfolio variance: a row times that column.
:::
::::

::: exam {#b-exam}
Not examined on its own; the formula sheet uses this notation throughout ("Portfolio optimization"). You need to read $\omega'\bar r$, $\omega'V\omega$, $\omega'e$ and $V^{-1}$ fluently, not invert matrices by hand.
:::

::: summary {#b-sum}
Matrix notation is shorthand for sums. A vector is a list, the prime turns it into a row, and a row times a column of the same length is one number: $\omega'\bar r$ is the portfolio's expected return. $V$ is the table of all variances and covariances, and $\omega'V\omega$ is the portfolio variance, the same as the familiar two-asset formula. $e$ is a list of ones, so $\omega'e = 1$ means the weights sum to 1, and $V^{-1}$ undoes $V$, like dividing.
:::
