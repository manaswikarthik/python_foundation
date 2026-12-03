# Electricity Billing System – Test Cases

## 1. Boundary Value Testing

| Test ID | Consumption (Units) | Expected Slab | Expected Energy Charge |
|---|---:|---|---:|
| TC01 | 100 | 0–100 | ₹150.00 |
| TC02 | 101 | 101–200 | ₹152.50 |
| TC03 | 200 | 101–200 | ₹400.00 |
| TC04 | 201 | 201–400 | ₹404.00 |
| TC05 | 400 | 201–400 | ₹1,200.00 |
| TC06 | 401 | Above 400 | ₹1,206.00 |

## 2. Consumer Category Testing

| Test ID | Category | Expected Fixed Charge |
|---|---|---:|
| TC07 | Domestic | ₹50.00 |
| TC08 | Commercial | ₹150.00 |
| TC09 | Industrial | ₹300.00 |
| TC10 | Invalid | Error message |

## 3. Surcharge and Rebate Testing

| Test ID | Late Payment | Online Payment | Expected Behaviour |
|---|---|---|---|
| TC11 | No | No | Normal bill |
| TC12 | Yes | No | 5% surcharge |
| TC13 | No | Yes | 2% rebate |
| TC14 | Yes | Yes | Surcharge and rebate applied |

## 4. Invalid Input Testing

| Test ID | Input | Expected Result |
|---|---|---|
| TC15 | -50 units | Invalid reading |
| TC16 | Alphabetic input | Invalid input message |
| TC17 | 150000 units | Reading exceeds allowed limit |
| TC18 | q | Stop reading entry |
| TC19 | Invalid category | Error message |
| TC20 | Invalid payment option | Error message |

## 5. Expected Monthly Statement

| Month | Consumption (Units) |
|---|---:|
| January | 85 |
| February | 120 |
| March | 150 |
| April | 180 |
| May | 210 |
| June | 250 |
| July | 300 |
| August | 350 |
| September | 390 |
| October | 420 |
| November | 450 |
| December | 500 |

## 6. Conclusion

The test cases verify slab calculations, category-based fixed charges, payment adjustments, monthly consumption reporting and invalid input handling.