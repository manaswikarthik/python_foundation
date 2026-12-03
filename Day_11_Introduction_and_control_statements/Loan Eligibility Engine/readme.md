# Loan Eligibility Engine

## Business Scenario
A bank's pre-screening system evaluates loan eligibility based on applicant age, monthly income, EMI, credit score, employment type and existing loans.

## Eligibility Rules

1. Age must be between 21 and 60.
2. Monthly income must be at least 2.5 times the monthly EMI.
3. Credit score must be between 600 and 900 for eligibility.
4. Employment type must be salaried or self-employed.
5. Existing loans must not exceed 2.
6. Final approval depends on satisfying all eligibility conditions.

## Credit Score and Interest Rates

| Credit Score | Category | Interest Rate |
|---|---|---|
| 750–900 | Excellent | 8% |
| 700–749 | Good | 9% |
| 650–699 | Fair | 11% |
| 600–649 | Low | 13.5% |
| Below 600 | Poor | Rejected |

## Technologies Used
- Python 3.12+
- VS Code
- Virtual Environment

## Python Concepts Used
- Type hints
- f-strings
- if-elif-else statements
- Nested conditions
- match-case
- for loops
- break and continue
- Loop else
- Edge-case handling

## Project Structure

```text
Loan Eligibility Engine/
│
├── main.py
├── driver.py
└── README.md
```

## Execution

Create virtual environment:

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\activate
```

Run the project:

```bash
python driver.py
```

## Edge Cases Tested
- Zero monthly