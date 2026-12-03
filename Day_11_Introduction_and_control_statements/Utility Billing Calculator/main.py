
# Electricity Billing System

def calculate_bill(units: float, category: str,
                   late_payment: bool, online_payment: bool) -> dict:

    # Rule 1: Electricity Slab Calculation
    if units <= 100:
        energy_charge: float = units * 1.50
    elif units <= 200:
        energy_charge = (100 * 1.50) + ((units - 100) * 2.50)
    elif units <= 400:
        energy_charge = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4.00)
    else:
        energy_charge = (100 * 1.50) + (100 * 2.50) + (200 * 4.00) + ((units - 400) * 6.00)

    # Rule 2: Consumer Category using match-case
    match category.lower():
        case "domestic":
            fixed_charge: float = 50.00
        case "commercial":
            fixed_charge = 150.00
        case "industrial":
            fixed_charge = 300.00
        case _:
            return {"error": "Invalid consumer category"}

    subtotal: float = energy_charge + fixed_charge

    # Rule 3: Surcharge and Rebate
    surcharge: float = 0.0
    rebate: float = 0.0

    if late_payment:
        surcharge = subtotal * 0.05

    if online_payment:
        rebate = subtotal * 0.02

    # Operator precedence: multiplication happens before addition/subtraction.
    # Final bill = subtotal + surcharge - rebate.
    final_bill: float = subtotal + surcharge - rebate

    return {
        "energy": energy_charge,
        "fixed": fixed_charge,
        "surcharge": surcharge,
        "rebate": rebate,
        "total": final_bill
    }


def print_bill(units: float, category: str,
               late: bool, online: bool) -> None:

    result: dict = calculate_bill(units, category, late, online)

    if "error" in result:
        print(f"Error: {result['error']}")
        return

    print(f"\n{'ELECTRICITY BILL':^40}")
    print(f"{'Consumption':<25}: {units:>10.2f} units")
    print(f"{'Category':<25}: {category:>10}")
    print("-" * 40)
    print(f"{'Energy Charge':<25}: Rs. {result['energy']:>10.2f}")
    print(f"{'Fixed Charge':<25}: Rs. {result['fixed']:>10.2f}")
    print(f"{'Late Surcharge':<25}: Rs. {result['surcharge']:>10.2f}")
    print(f"{'Online Rebate':<25}: Rs. {result['rebate']:>10.2f}")
    print("-" * 40)
    print(f"{'TOTAL BILL':<25}: Rs. {result['total']:>10.2f}")
    print("=" * 40)


# Rule 4: 12-Month Consumption Statement
def monthly_statement(consumption: list[float]) -> None:

    print(f"\n{'12-MONTH CONSUMPTION STATEMENT':^35}")
    print(f"{'MONTH':<15}{'UNITS':>10}")
    print("-" * 25)

    for month, units in enumerate(consumption, start=1):
        print(f"{month:<15}{units:>10.2f}")


# Rule 5: Accept readings until user enters q
def accept_readings() -> None:

    while True:
        reading: str = input("\nEnter electricity units (or q to quit): ")

        if reading.lower() == 'q':
            print(f"Reading entry stopped.")
            break

        try:
            units: float = float(reading)

            if units < 0:
                print(f"Invalid reading! Units cannot be negative.")
                continue

            if units > 100000:
                print(f"Invalid reading! Units exceed the allowed limit.")
                continue

            category: str = input(
                "Enter category (domestic/commercial/industrial): "
            ).strip().lower()

            if category not in ("domestic", "commercial", "industrial"):
                print(f"Invalid consumer category!")
                continue

            late: str = input("Late payment? (yes/no): ").strip().lower()
            online: str = input("Online payment? (yes/no): ").strip().lower()

            if late not in ("yes", "no") or online not in ("yes", "no"):
                print(f"Invalid payment option!")
                continue

            print_bill(units, category, late == "yes", online == "yes")

        except ValueError:
            print(f"Invalid input! Please enter a numeric reading.")


# Sample 12-month data
if __name__ == "__main__":

    monthly_units: list[float] = [
        85, 120, 150, 180, 210, 250,
        300, 350, 390, 420, 450, 500
    ]

    monthly_statement(monthly_units)

    print_bill(250, "domestic", True, True)

    accept_readings()
