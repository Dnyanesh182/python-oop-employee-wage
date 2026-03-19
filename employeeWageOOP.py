# UC8 – Maintain Daily Wage Mapping using Dictionary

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
        self.daily_wages = []
        self.daily_wage_map = {}

    def check_attendance(self):
        return random.randint(0, 2)

    def get_working_hours(self, attendance):
        if attendance == self.FULL_TIME:
            return 8
        elif attendance == self.PART_TIME:
            return 4
        else:
            return 0

    def compute_monthly_wage(self):

        total_days = 0
        total_hours = 0
        total_wage = 0

        while total_days < self.max_days and total_hours < self.max_hours:

            total_days += 1

            attendance = self.check_attendance()
            hours = self.get_working_hours(attendance)

            total_hours += hours

            daily_wage = hours * self.wage_per_hour

            self.daily_wages.append(daily_wage)
            self.daily_wage_map[total_days] = daily_wage

            total_wage += daily_wage

        return total_wage


# test
company = EmployeeWageBuilder("TCS", 20, 20, 100)

monthly_wage = company.compute_monthly_wage()

print("Daily Wage List:", company.daily_wages)
print("Daily Wage Map:", company.daily_wage_map)
print("Monthly Wage:", monthly_wage)