
from main import Applicant, assess_applicant, process_applicants

# Ten Sample Applicants
applicants: list[Applicant] = [
    {"applicant_id": "A01", "name": "Anu", "age": 25, "monthly_income": 50000, "monthly_emi": 10000, "credit_score": 780, "employment_type": "salaried", "existing_loans": 1},

    {"applicant_id": "A02", "name": "Bala", "age": 32, "monthly_income": 60000, "monthly_emi": 15000, "credit_score": 720, "employment_type": "self-employed", "existing_loans": 0},

    {"applicant_id": "A03", "name": "Charan", "age": 45, "monthly_income": 45000, "monthly_emi": 10000, "credit_score": 680, "employment_type": "salaried", "existing_loans": 2},

    {"applicant_id": "A04", "name": "Divya", "age": 19, "monthly_income": 40000, "monthly_emi": 5000, "credit_score": 790, "employment_type": "salaried", "existing_loans": 0},

    {"applicant_id": "A05", "name": "Ezhil", "age": 40, "monthly_income": 30000, "monthly_emi": 15000, "credit_score": 710, "employment_type": "salaried", "existing_loans": 1},

    {"applicant_id": "A06", "name": "Farah", "age": 29, "monthly_income": 0, "monthly_emi": 0, "credit_score": 760, "employment_type": "salaried", "existing_loans": 0},

    {"applicant_id": "A07", "name": "Gokul", "age": 35, "monthly_income": 70000, "monthly_emi": 10000, "credit_score": 920, "employment_type": "salaried", "existing_loans": 0},

    {"applicant_id": "A08", "name": "Hari", "age": 42, "monthly_income": 55000, "monthly_emi": 10000, "credit_score": 740, "employment_type": "unemployed", "existing_loans": 0},

    {"applicant_id": "A09", "name": "Isha", "age": 50, "monthly_income": 80000, "monthly_emi": 20000, "credit_score": 760, "employment_type": "salaried", "existing_loans": 3},

    {"applicant_id": "A10", "name": "Jai", "age": 30, "monthly_income": 65000, "monthly_emi": 10000, "credit_score": 810, "employment_type": "salaried", "existing_loans": 1}
]

# Process Applicants
print(f"\n{'ID':<6} {'NAME':<12} {'DECISION':<40} {'RATE':<8} PRODUCT")
print("-" * 100)

results: list[dict[str, str | float]] = process_applicants(applicants)

for row in results:
    print(f"{row['id']:<6} {row['name']:<12} {row['decision']:<40} {row['rate']:<8} {row['product']}")

# Edge Case Testing
print("\nEDGE CASE TESTING")
print("-" * 50)

edge_cases: list[Applicant] = [
    {"applicant_id": "T01", "name": "NegativeAge", "age": -2, "monthly_income": 50000, "monthly_emi": 5000, "credit_score": 750, "employment_type": "salaried", "existing_loans": 0},

    {"applicant_id": "T02", "name": "ZeroIncome", "age": 25, "monthly_income": 0, "monthly_emi": 0, "credit_score": 750, "employment_type": "salaried", "existing_loans": 0},

    {"applicant_id": "T03", "name": "BadScore", "age": 25, "monthly_income": 50000, "monthly_emi": 5000, "credit_score": 950, "employment_type": "salaried", "existing_loans": 0}
]

for applicant in edge_cases:
    result: dict[str, str | float] = assess_applicant(applicant)
    print(f"{result['id']} - {result['name']}: {result['decision']}")
