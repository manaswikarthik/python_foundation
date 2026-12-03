
# Insurance Premium Classification System

from typing import TypedDict


class Applicant(TypedDict):
    name: str
    age: int
    weight: float
    height: float
    smoker: bool
    policy_term: int


# Rule 1: BMI Calculation and Classification
def calculate_bmi(weight: float, height: float) -> tuple[float, str, float]:

    if height <= 0 or weight <= 0:
        raise ValueError("Weight and height must be positive")

    bmi: float = weight / (height ** 2)

    # Nested if statements for BMI classification
    if bmi < 18.5:
        category: str = "Underweight"
        loading: float = 0.05

    elif bmi < 25:
        category = "Normal"
        loading = 0.00

    else:
        if bmi < 30:
            category = "Overweight"
            loading = 0.10
        else:
            category = "Obese"
            loading = 0.20

    return bmi, category, loading


# Rule 2: Base Premium using match-case guards
def calculate_base_premium(age: int, term: int) -> float:

    match (age, term):

        case (a, t) if 18 <= a <= 30 and t <= 10:
            premium: float = 5000.0

        case (a, t) if 18 <= a <= 30 and t > 10:
            premium = 7000.0

        case (a, t) if 31 <= a <= 45 and t <= 10:
            premium = 7000.0

        case (a, t) if 31 <= a <= 45 and t > 10:
            premium = 9000.0

        case (a, t) if 46 <= a <= 60 and t <= 10:
            premium = 10000.0

        case (a, t) if 46 <= a <= 60 and t > 10:
            premium = 13000.0

        case _:
            premium = 0.0

    return premium


# Rule 3: Final Premium Calculation
def calculate_premium(applicant: Applicant) -> dict:

    name: str = applicant["name"]
    age: int = applicant["age"]
    weight: float = applicant["weight"]
    height: float = applicant["height"]
    smoker: bool = applicant["smoker"]
    term: int = applicant["policy_term"]

    bmi, category, bmi_loading = calculate_bmi(weight, height)

    base_premium: float = calculate_base_premium(age, term)

    # Additional smoker loading
    smoker_loading: float = 0.25 if smoker else 0.0

    # Operator precedence:
    # 1. Parentheses are evaluated first.
    # 2. Multiplication occurs before addition.
    # 3. Comparison operators are evaluated before logical operators.
    # 4. 'and' is evaluated before 'or'.

    if age >= 18 and age <= 60 and term > 0:
        eligible: bool = True
    else:
        eligible = False

    if smoker or bmi >= 30:
        risk_status: str = "HIGH RISK"
    else:
        risk_status = "NORMAL RISK"

    # Final premium = base premium * (1 + BMI loading + smoker loading)
    final_premium: float = base_premium * (
        1 + bmi_loading + smoker_loading
    )

    if not eligible:
        decision: str = "INELIGIBLE"
        final_premium = 0.0
    else:
        decision = "ELIGIBLE"

    return {
        "name": name,
        "age": age,
        "bmi": bmi,
        "category": category,
        "base": base_premium,
        "bmi_loading": bmi_loading * 100,
        "smoker_loading": smoker_loading * 100,
        "risk": risk_status,
        "premium": final_premium,
        "decision": decision
    }


# Rule 4: Batch Processing using for, break and else
def process_applicants(applicants: list[Applicant]) -> None:

    print(f"\n{'INSURANCE PREMIUM REPORT':^100}")
    print("-" * 100)

    print(
        f"{'NAME':<12}{'AGE':<8}{'BMI':<10}"
        f"{'CATEGORY':<15}{'RISK':<15}"
        f"{'PREMIUM':<15}{'DECISION':<12}"
    )

    print("-" * 100)

    for applicant in applicants:

        result: dict = calculate_premium(applicant)

        print(
            f"{result['name']:<12}"
            f"{result['age']:<8}"
            f"{result['bmi']:<10.2f}"
            f"{result['category']:<15}"
            f"{result['risk']:<15}"
            f"Rs.{result['premium']:<12.2f}"
            f"{result['decision']:<12}"
        )

        # Stop batch if an applicant is ineligible
        if result["decision"] == "INELIGIBLE":
            print(f"\nBatch stopped: Ineligible applicant found.")
            break

    else:
        print(f"\nAll applicants in the batch are valid.")


# Rule 5: Type Conversion and Error Handling
def validate_input() -> None:

    print(f"\nTYPE CONVERSION TESTING")

    age_input: str = input("Enter age: ")

    try:
        age: int = int(age_input)
        print(f"Converted age: {age}")

    except ValueError:
        print(f"ValueError: Cannot convert '{age_input}' into an integer.")

    empty_input: str = ""

    try:
        age = int(empty_input)
        print(f"Converted age: {age}")

    except ValueError:
        print(f"ValueError: Empty input cannot be converted into an integer.")


# Sample execution
if __name__ == "__main__":

    print(f"Insurance Premium Classification System")
    print(f"Main module loaded successfully.")
