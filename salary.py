# =========== SALARY SLIP - PYTHON VERSION ============
from datetime import datetime
print("===== SALARY SLIP =====")

# 1. EMPLOYEE DETAILS
name=input("Enter Employee Name:")
emp_id=input("Enter Employee_ID:")
Designation=input("Enter Designation:")
# 2. MONTH AND YEAR VALIDATION


valid_months=["JAN","FEB","MAR","APR","MAY","JUN","JULY","AUG","SEP","OCT","NOV","DEC"]
month_numbers={"JAN":1,"FEB":2,"MAR":3,"APR":4,"MAY":5,"JUN":6,"JULY":7,"AUG":8,"SEP":9,"OCT":10,"NOV":11,"DEC":12}
today=datetime.now()
current_year=today.year
current_month=today.month
while True:
    month = input("Enter the month :").upper()
    if month not in valid_months:
        print("ERROR! Please enter the correct month name")
        continue  # Wrong month -> go back to Month immediately!

    year = int(input("Enter the year :"))
    if year < 2000 or year > 2030:
        print("ERROR! Enter valid year")
        continue  # Wrong year -> go back to Month again!
    elif year > current_year:
        print("ERROR! Future year not allowed")
        continue
    elif year == current_year and month_numbers[month] > current_month:
        print("ERROR! Future Month not allowed!")
        continue  # Future month -> go back to Month! 
    else:
        print("valid month and year! continue...")
        print()
        break  # Valid -> exit loop, go to Salary!

# 2. SALARY DETAILS
while True:
    basic_str = input("Enter Basic Salary: ")
    if not basic_str.replace(".","",1).isdigit():
        print("ERROR! Enter numbers only")
        continue
    basic = float(basic_str)
    if basic<0:
        print("ERROR! SALARY CANNOT BE NEGATIVE ")
        continue
    else:
        break
bonus=float(input("Enter Bonus:"))
allowances=float(input("Enter Total Allowances (HRA + Travel + Medical):"))
    # 3. DEDUCTIONS
tax_percent=float(input("Enter Tax %:"))
PF_percent=float(input("Enter PF%:"))
loan=float(input("Enter Loan Deduction:"))

# 4. CALCULATIONS
Gross= basic+bonus+allowances
tax=Gross*tax_percent/100
pf=Gross*PF_percent/100
Total_Deduction=tax+pf+loan
Net=Gross-Total_Deduction

# 5. SALARY SLIP -- EARNINGS AND DEDUCTIONS
print("===== SALARY SLIP =====")
print(f"NAME:{name} | ID:{emp_id} | DESIGNATION:{Designation} | MONTH:{month} | YEAR:{year}")
print("\n ----- EARNINGS ------")
print(f"Basic:{basic}")
print(f"Bonus:{bonus}")
print(f"Allowances:{allowances}")
print(f"Gross Salary:{Gross}")
print("----- DEDUCTIONS -----")
print(f"Tax:{tax}")
print(f"PF:{pf}")
print(f"Loan:{loan}")
print(f"Total_Deductions:{Total_Deduction}")

print(f"\n NET-SALARY:{Net}")
print("==================")

