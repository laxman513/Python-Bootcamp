Explanation
Imagine a company claims that its employees spend an average of 8 hours per day working.

You collect data from a sample of employees and want to check whether the average is actually different from 8 hours.

This is called hypothesis testing.

There are two important hypotheses:
- Null hypothesis (H₀): The population mean is 8 hours.
- Alternative hypothesis (H₁): The population mean is different from 8 hours.
We use sample data to decide whether there is sufficient evidence against the null hypothesis.

# Program 18 - Hypothesis Testing

## Objective
Understand how to test a claim about a population
using sample data.

## Concepts

Null Hypothesis (H0):
The starting assumption being tested.

Alternative Hypothesis (H1):
The competing claim.

Significance Level:
The threshold used to decide whether evidence
is statistically significant.

Common significance level = 0.05

## Steps
1. Create sample data.
2. Define the null hypothesis.
3. Perform a one-sample t-test.
4. Read the p-value.
5. Compare it with 0.05.
6. Draw a conclusion.

## Decision Rule

If p-value < 0.05:
Reject the null hypothesis.

If p-value >= 0.05:
Fail to reject the null hypothesis.

## Expected Output
Sample Mean: approximately 75
T-Statistic: depends on sample data
P-Value: less than 0.05
Decision: Reject the Null Hypothesis

## Checklist
- [ ] Understand null hypothesis.
- [ ] Understand alternative hypothesis.
- [ ] Understand significance level.
- [ ] Understand the decision rule.
- [ ] Run the program.