
from main import calculate_bill, print_bill

# Boundary Test Values
boundary_values: list[float] = [100, 101, 200, 201, 400, 401]

print(f"\n{'BOUNDARY TESTING':^65}")
print("-" * 65)
print(f"{'Units':<12}{'Energy Charge':<20}{'Fixed Charge':<18}{'Total':<15}")
print("-" * 65)

for units in boundary_values:
    result: dict = calculate_bill(
        units, "domestic", False, False
    )

    print(
        f"{units:<12.2f}"
        f"{result['energy']:<20.2f}"
        f"{result['fixed']:<18.2f}"
        f"{result['total']:<15.2f}"
    )

# Sample Bill 1
print(f"\nSAMPLE BILL 1")
print_bill(150, "domestic", False, True)

# Sample Bill 2
print(f"\nSAMPLE BILL 2")
print_bill(350, "commercial", True, False)

# Sample Bill 3
print(f"\nSAMPLE BILL 3")
print_bill(500, "industrial", True, True)
