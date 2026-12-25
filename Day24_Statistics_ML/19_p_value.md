Explanation
The p-value is one of the most important concepts in statistics and Machine Learning.

Imagine a company claims that a new training program improves employee performance.

We collect data and perform a statistical test.

The p-value helps answer:

"If the null hypothesis were true, how surprising would results at least this extreme be?"

For example:
- p-value = 0.01: relatively strong evidence against the null hypothesis.
- p-value = 0.20: not enough evidence to reject the null hypothesis at the 0.05 significance level.


# Program 19 - Understanding P-Value

## Objective
Understand p-value and use it to interpret
the result of a statistical test.

## Concepts

P-Value:
The probability, assuming the null hypothesis is true,
of observing a result at least as extreme as the
one obtained.

Significance Level:
A threshold used to make a statistical decision.

Common significance level = 0.05

## Decision Rule

P-Value < 0.05:
Reject the null hypothesis.

P-Value >= 0.05:
Fail to reject the null hypothesis.

## Steps
1. Create sample data.
2. Perform a one-sample t-test.
3. Extract the p-value.
4. Compare it with 0.05.
5. Print the interpretation.

## Expected Output
P-Value: less than 0.05
Result: Statistically Significant
Decision: Reject the Null Hypothesis

## Checklist
- [ ] Understand p-value.
- [ ] Understand significance level.
- [ ] Understand statistical significance.
- [ ] Understand the difference between p-value
      and probability that the null hypothesis is true.
- [ ] Run the program.