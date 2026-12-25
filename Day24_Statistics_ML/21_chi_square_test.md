Explanation
Imagine a company wants to understand whether employee department and job satisfaction are related.

It collects this information:
Department	Satisfied	Not satisfied
IT	40	10
HR	30	20
Finance	20	30
We want to check whether department and job satisfaction are associated.

A Chi-Square Test of Independence helps determine whether two categorical variables have an association.

# Program 21 - Chi-Square Test

## Objective
Understand the relationship between two categorical
variables using the Chi-Square Test of Independence.

## Concepts

Chi-Square Test:
A statistical test used to examine whether two
categorical variables are associated.

Categorical Variables:
Variables that represent groups or categories.

Examples:
- Department
- Gender
- Job Satisfaction
- Product Category

Null Hypothesis (H0):
The two categorical variables are independent.

Alternative Hypothesis (H1):
The two categorical variables are associated.

## Steps
1. Create a contingency table.
2. Apply the Chi-Square Test.
3. Calculate the chi-square statistic.
4. Calculate the p-value.
5. Interpret the result.

## Decision Rule

If p-value < 0.05:
Reject the null hypothesis.

If p-value >= 0.05:
Fail to reject the null hypothesis.

## Expected Output
Chi-Square Statistic: approximately 20
P-Value: less than 0.05
Decision: Reject the Null Hypothesis

## Checklist
- [ ] Understand categorical variables.
- [ ] Understand contingency tables.
- [ ] Understand Chi-Square Test.
- [ ] Understand p-value.
- [ ] Run the program.