# Insurance Premium Classification System

## 1. Business Scenario

An insurance company classifies applicants into premium bands based on their age, smoking status, Body Mass Index (BMI), and policy term. The system calculates the applicant's BMI, determines the base premium, applies risk loadings, and calculates the final insurance premium.

## 2. Project Objectives

- Calculate BMI and classify applicants into health categories.
- Assign BMI loading percentages using nested if statements.
- Determine base premiums using Python match/case with guards.
- Calculate final premiums using arithmetic, comparison, and logical operators.
- Process eight applicants using a for loop.
- Demonstrate break and for-else in batch validation.
- Handle invalid and empty input during type conversion.

## 3. Technologies Used

- Python 3.10 or above
- VS Code
- Python match/case statements
- TypedDict
- Conditional statements
- Loops and exception handling

## 4. BMI Calculation and Classification

BMI is calculated using:

BMI = Weight (kg) / Height (m)²

| BMI Range | Category | Loading |
|---|---|---:|
| Below 18.5 | Underweight | 5% |
| 18.5 – 24.9 | Normal | 0% |
| 25 – 29.9 | Overweight | 10% |
| 30 and above | Obese | 20% |

Nested if statements are used to classify BMI and assign the corresponding loading percentage.

## 5. Base Premium Calculation

The base premium is determined using age groups and policy terms.

| Age Group | Policy Term | Base Premium |
|---|---|---:|
| 18–30 | Up to 10 years | ₹5,000 |
| 18–30 | Above 10 years | ₹7,000 |
| 31–45 | Up to 10 years | ₹7,000 |
| 31–45 | Above 10 years | ₹9,000 |
| 46–60 | Up to 10 years | ₹10,000 |
| 46–60 | Above 10 years | ₹13,000 |

Python match/case statements with guards are used to select the correct premium.

## 6. Final Premium Calculation

The smoker loading is 25%.

Final Premium = Base Premium × (1 + BMI Loading + Smoker Loading)

Eligibility conditions:
- Applicant must be between 18 and 60 years old.
- Policy term must be greater than zero.

An ineligible applicant receives an ineligible status and a premium of ₹0.

### Operator Precedence

The program uses the following operator precedence:

1. Parentheses are evaluated first.
2. Exponentiation is evaluated before multiplication and division.
3. Multiplication and division are evaluated before addition.
4. Comparison operators evaluate conditions.
5. Logical `not` is evaluated before `and`.
6. Logical `and` is evaluated before `or`.

Parentheses are used in the premium formula to make the intended calculation clear.

## 7. Applicant Processing

The program processes a list of eight applicants using a for loop.

- `for` iterates through each applicant.
- `break` stops batch validation when an ineligible applicant is found.
- The `else` clause executes when the loop completes without encountering a break.

The program demonstrates both successful processing and early termination during batch validation.

## 8. Type Conversion and Exception Handling

The program demonstrates two invalid conversion cases:

| Input | Conversion | Interpreter Behaviour |
|---|---|---|
| `"abc"` | `int("abc")` | Raises `ValueError` because the string is not a valid integer. |
| `""` | `int("")` | Raises `ValueError` because the input is empty. |

The `try-except` block catches these exceptions and displays a meaningful error message instead of terminating the program unexpectedly.

## 9. Project Files

- `main.py` – Contains BMI calculation, premium calculation, eligibility checks, applicant processing, and input validation.
- `driver.py` – Contains sample applicant records and executes the program.

## 10. How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python driver.py
```

4. Enter an age when prompted to test input validation.
5. View the premium report and batch-validation results in the terminal.

## 11. Expected Output

The program displays:
- BMI and BMI category for each applicant.
- Base premium and applicable loading percentages.
- Final premium and eligibility status.
- Batch-validation results.
- Type conversion error messages for invalid and empty input.

## 12. Conclusion

The Insurance Premium Classification System demonstrates Python fundamentals through a practical insurance scenario. It combines conditional statements, nested if statements, match/case guards, arithmetic and logical operators, loops, and exception handling to calculate insurance premiums and validate applicants.