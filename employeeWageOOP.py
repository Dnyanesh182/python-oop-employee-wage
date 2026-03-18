# UC5 – Calculate Daily Wage using OOP Method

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

    def calculate_daily_wage(self):
        attendance = self.check_attendance()

        if attendance == self.FULL_TIME:
            hours = 8
        elif attendance == self.PART_TIME:
            hours = 4
        else:
            hours = 0

        daily_wage = hours * self.wage_per_hour
        return daily_wage


# test
company = EmployeeWageBuilder("TCS", 20, 20, 100)

wage = company.calculate_daily_wage()

print("Daily Wage:", wage)