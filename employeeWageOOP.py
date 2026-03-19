# UC10 – Implement Final Wage Report Generator using OOP Design Principles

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
        self.total_wage = 0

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

        while total_days < self.max_days and total_hours < self.max_hours:

            total_days += 1

            attendance = self.check_attendance()
            hours = self.get_working_hours(attendance)

            total_hours += hours

            daily_wage = hours * self.wage_per_hour

            self.daily_wages.append(daily_wage)
            self.daily_wage_map[total_days] = daily_wage

            self.total_wage += daily_wage


class EmployeeWageManager:

    def __init__(self):
        self.company_list = []

    def add_company(self, company):
        self.company_list.append(company)

    def compute_all_wages(self):
        for company in self.company_list:
            company.compute_monthly_wage()

    def generate_report(self):
        print("\n===== EMPLOYEE WAGE REPORT =====")

        for company in self.company_list:
            print(f"\nCompany: {company.company_name}")
            print("Total Wage:", company.total_wage)
            print("Daily Wages:", company.daily_wages)
            print("Daily Wage Map:", company.daily_wage_map)


# test
manager = EmployeeWageManager()

manager.add_company(EmployeeWageBuilder("TCS", 20, 20, 100))
manager.add_company(EmployeeWageBuilder("Infosys", 25, 22, 110))

manager.compute_all_wages()
manager.generate_report()