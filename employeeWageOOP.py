# UC4 – Implement Method to Simulate Employee Attendance

import random

class EmployeeWageBuilder:

    ABSENT = 0
    PART_TIME = 1
    FULL_TIME = 2

    def __init__(self, company_name, wage_per_hour, max_days, max_hours):
        self.company_name = company_name
        self.wage_per_hour = wage_per_hour
        self.max_days = max_days
        self.max_hours = max_hours

    def check_attendance(self):
        return random.randint(0, 2)


# test
company = EmployeeWageBuilder("TCS", 20, 20, 100)

attendance = company.check_attendance()

if attendance == EmployeeWageBuilder.FULL_TIME:
    print("Employee is Full Time")
elif attendance == EmployeeWageBuilder.PART_TIME:
    print("Employee is Part Time")
else:
    print("Employee is Absent")