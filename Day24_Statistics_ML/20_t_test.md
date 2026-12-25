Explanation
Imagine a company provides two different training programs to employees.
- Group A attends Training Program A.
- Group B attends Training Program B.
After training, the company records their performance scores.

The company wants to know whether the average scores of the two groups are significantly different.

A t-test helps compare means and assess whether the observed difference is statistically significant.

We will use an independent two-sample t-test.

# Program 20 - T-Test

## Objective
Compare the average values of two independent groups
using an independent two-sample t-test.

## Concepts

T-Test:
A statistical test used to compare means.

Independent Samples:
Two separate groups whose observations are independent.

Null Hypothesis (H0):
The two population means are equal.

Alternative Hypothesis (H1):
The two population means are different.

## Steps
1. Create marks for Group A.
2. Create marks for Group B.
3. Perform an independent two-sample t-test.
4. Calculate the t-statistic and p-value.
5. Interpret the result.

## Decision Rule

If p-value < 0.05:
Reject the null hypothesis.

If p-value >= 0.05:
Fail to reject the null hypothesis.

## Expected Output
Group A Mean: 75.0
Group B Mean: 85.0
P-Value: less than 0.05
Decision: Reject the Null Hypothesis

## Checklist
- [ ] Understand t-test.
- [ ] Understand independent samples.
- [ ] Understand the null hypothesis.
- [ ] Understand p-value.
- [ ] Run the program.