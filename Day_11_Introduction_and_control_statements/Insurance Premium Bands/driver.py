from main import process_applicants, validate_input

# Eight valid applicants
applicants = [
    {"name": "Arun", "age": 25, "weight": 65, "height": 1.70, "smoker": False, "policy_term": 10},
    {"name": "Bala", "age": 35, "weight": 80, "height": 1.75, "smoker": True, "policy_term": 15},
    {"name": "Charan", "age": 42, "weight": 72, "height": 1.68, "smoker": False, "policy_term": 10},
    {"name": "Divya", "age": 29, "weight": 55, "height": 1.60, "smoker": False, "policy_term": 20},
    {"name": "Ezhil", "age": 50, "weight": 90, "height": 1.70, "smoker": True, "policy_term": 15},
    {"name": "Farah", "age": 31, "weight": 60, "height": 1.65, "smoker": False, "policy_term": 10},
    {"name": "Gokul", "age": 58, "weight": 85, "height": 1.72, "smoker": True, "policy_term": 20},
    {"name": "Hari", "age": 45, "weight": 70, "height": 1.75, "smoker": False, "policy_term": 15}
]

print("\n========== EIGHT APPLICANT REPORT ==========")
process_applicants(applicants)

# Batch validation: an ineligible applicant stops processing
batch_applicants = [
    {"name": "Applicant 1", "age": 25, "weight": 65, "height": 1.70, "smoker": False, "policy_term": 10},
    {"name": "Applicant 2", "age": 35, "weight": 80, "height": 1.75, "smoker": True, "policy_term": 15},
    {"name": "Applicant 3", "age": 42, "weight": 72, "height": 1.68, "smoker": False, "policy_term": 10},
    {"name": "Applicant 4", "age": 65, "weight": 70, "height": 1.70, "smoker": False, "policy_term": 10},
    {"name": "Applicant 5", "age": 29, "weight": 55, "height": 1.60, "smoker": False, "policy_term": 20},
    {"name": "Applicant 6", "age": 50, "weight": 90, "height": 1.70, "smoker": True, "policy_term": 15},
    {"name": "Applicant 7", "age": 31, "weight": 60, "height": 1.65, "smoker": False, "policy_term": 10},
    {"name": "Applicant 8", "age": 45, "weight": 70, "height": 1.75, "smoker": False, "policy_term": 15}
]

print("\n========== BATCH VALIDATION ==========")
process_applicants(batch_applicants)

print("\n========== TYPE CONVERSION TEST ==========")
validate_input()