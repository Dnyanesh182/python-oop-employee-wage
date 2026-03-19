# UC9 – Support Multiple Companies using Object Instances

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


# create multiple company objects
company_list = [
    EmployeeWageBuilder("TCS", 20, 20, 100),
    EmployeeWageBuilder("Infosys", 25, 22, 110),
    EmployeeWageBuilder("Wipro", 18, 20, 90)
]

# compute wages for all companies
for company in company_list:
    total_wage = company.compute_monthly_wage()

    print(f"\nCompany: {company.company_name}")
    print("Daily Wages:", company.daily_wages)
    print("Total Monthly Wage:", total_wage)