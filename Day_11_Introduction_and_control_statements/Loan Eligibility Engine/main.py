
from typing import TypedDict


class Applicant(TypedDict):
    applicant_id: str
    name: str
    age: int
    monthly_income: float
    monthly_emi: float
    credit_score: int
    employment_type: str
    existing_loans: int


DAILY_APPROVAL_LIMIT: int = 3


def assess_applicant(applicant: Applicant) -> dict[str, str | float]:

    applicant_id: str = applicant["applicant_id"]
    name: str = applicant["name"]
    age: int = applicant["age"]
    income: float = applicant["monthly_income"]
    emi: float = applicant["monthly_emi"]
    score: int = applicant["credit_score"]
    employment: str = applicant["employment_type"].strip().lower()
    existing_loans: int = applicant["existing_loans"]

    # Edge Case Validation
    if age < 0:
        return {"id": applicant_id, "name": name, "decision": "INVALID: Negative age", "rate": "-", "product": "-"}

    if income <= 0:
        return {"id": applicant_id, "name": name, "decision": "INVALID: Zero/negative income", "rate": "-", "product": "-"}

    if not 300 <= score <= 900:
        return {"id": applicant_id, "name": name, "decision": "INVALID: Score out of range", "rate": "-", "product": "-"}

    # Rule 1: Age Band
    if 21 <= age <= 60:
        age_ok: bool = True
    else:
        age_ok = False

    # Rule 2: Income-to-EMI Ratio
    if emi < 0:
        ratio_ok: bool = False
    elif emi == 0:
        ratio_ok = True
    elif income / emi >= 2.5:
        ratio_ok = True
    else:
        ratio_ok = False

    # Rule 3: Credit Score Band
    if score >= 750:
        credit_band: str = "Excellent"
    elif score >= 700:
        credit_band = "Good"
    elif score >= 650:
        credit_band = "Fair"
    elif score >= 600:
        credit_band = "Low"
    else:
        credit_band = "Poor"

    # Rule 4: Employment Type
    if employment == "salaried":
        employment_ok: bool = True
    elif employment == "self-employed":
        employment_ok = True
    else:
        employment_ok = False

    # Rule 5: Existing Loan Limit
    if existing_loans < 0:
        loans_ok: bool = False
    elif existing_loans <= 2:
        loans_ok = True
    else:
        loans_ok = False

    # Rule 6: Final Loan Decision
    if age_ok:
        if ratio_ok:
            if credit_band in ("Excellent", "Good", "Fair", "Low"):
                if employment_ok:
                    if loans_ok:
                        decision: str = "APPROVED"
                    else:
                        decision = "REJECTED: Too many existing loans"
                else:
                    decision = "REJECTED: Employment type"
            else:
                decision = "REJECTED: Low credit score"
        else:
            decision = "REJECTED: Income/EMI ratio"
    else:
        decision = "REJECTED: Age must be 21-60"

    # Match Case: Interest Rate and Loan Product
    match credit_band:
        case "Excellent":
            rate: str = "8.0%"
            product: str = "Premium Personal Loan"
        case "Good":
            rate = "9.0%"
            product = "Personal Loan"
        case "Fair":
            rate = "11.0%"
            product = "Standard Personal Loan"
        case "Low":
            rate = "13.5%"
            product = "Secured Loan"
        case _:
            rate = "-"
            product = "-"

    return {
        "id": applicant_id,
        "name": name,
        "decision": decision,
        "rate": rate,
        "product": product
    }


def process_applicants(applicants: list[Applicant]) -> list[dict[str, str | float]]:

    results: list[dict[str, str | float]] = []
    approvals: int = 0

    for applicant in applicants:

        result: dict[str, str | float] = assess_applicant(applicant)

        if str(result["decision"]).startswith("INVALID"):
            results.append(result)
            continue

        results.append(result)

        if result["decision"] == "APPROVED":
            approvals += 1

            if approvals >= DAILY_APPROVAL_LIMIT:
                print(f"Daily approval limit of {DAILY_APPROVAL_LIMIT} reached. Stopping batch.")
                break

    else:
        print(f"All {len(applicants)} applicant records were processed; no early stop.")

    return results
