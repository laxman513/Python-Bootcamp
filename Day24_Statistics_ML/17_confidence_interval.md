Explanation
Imagine a company wants to know the average salary of 10,000 employees.

Instead of checking every employee's salary, we select a sample of 100 employees and calculate their average salary.

But that sample average may not exactly match the true average of all employees.

A confidence interval gives us a range of plausible values for the population mean.

For example, a 95% confidence interval might be ₹48,000 to ₹52,000.

In simple terms, it is a way to estimate a population value using sample data, while accounting for sampling uncertainty.

# Program 17 - Confidence Interval

## Objective
Calculate a 95% confidence interval for a population mean
using sample data.

## Concepts

Confidence Interval:
A range of plausible values for an unknown population parameter.

95% Confidence Level:
A method that produces intervals which, over repeated
sampling, contain the true population mean approximately
95% of the time under the assumptions of the method.

## Formula
Confidence Interval =
Sample Mean +/- (Critical Value * Standard Error)

Standard Error = Standard Deviation / Square Root of Sample Size

## Steps
1. Create sample data.
2. Calculate sample mean.
3. Calculate standard error.
4. Calculate the 95% confidence interval.
5. Print the lower and upper limits.

## Expected Output
Sample Mean: approximately 70
95% Confidence Interval: approximately 67 to 73

## Checklist
- [ ] Understand confidence interval.
- [ ] Understand sample mean.
- [ ] Understand standard error.
- [ ] Understand the 95% confidence level.
- [ ] Run the program.