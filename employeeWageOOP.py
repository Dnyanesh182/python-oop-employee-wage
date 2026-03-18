# UC2 – Define Class Variables for Wage Calculation

class EmployeeWageBuilder:

    # class variables
    WAGE_PER_HOUR = 20
    MAX_WORKING_DAYS = 20
    MAX_WORKING_HOURS = 100

    def __init__(self):
        print("Employee Wage Builder Initialized")


builder = EmployeeWageBuilder()

print("Wage Per Hour:", EmployeeWageBuilder.WAGE_PER_HOUR)
print("Max Working Days:", EmployeeWageBuilder.MAX_WORKING_DAYS)
print("Max Working Hours:", EmployeeWageBuilder.MAX_WORKING_HOURS)