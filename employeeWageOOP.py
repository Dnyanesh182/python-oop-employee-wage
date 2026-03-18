# UC3 – Initialize Company Object using Constructor

class EmployeeWageBuilder:

    def __init__(self, company_name, wage_per_hour, max_days, max_hours):
        self.company_name = company_name
        self.wage_per_hour = wage_per_hour
        self.max_days = max_days
        self.max_hours = max_hours

        print(f"{self.company_name} Employee Wage Object Created")


# create company objects
company1 = EmployeeWageBuilder("TCS", 20, 20, 100)
company2 = EmployeeWageBuilder("Infosys", 25, 22, 110)

print(company1.company_name, company1.wage_per_hour)
print(company2.company_name, company2.wage_per_hour)