# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 3
# Question: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<8} {self.name:<18} {self.department:<15} "
                f"{self.__class__.__name__:<20} Rs. {self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = map(float, (hra, da, bonus))

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = float(stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav", "IT", 30000, 6000, 3000, 2000),
        PartTimeEmployee("E102", "Mira", "Support", 250, 60),
        Intern("E103", "Rohan", "AI Lab", 10000, 0.9)
    ]

    print("--- MONTHLY PAYROLL REPORT ---")
    print(f"{'ID':<8} {'Name':<18} {'Department':<15} {'Type':<20} Salary")
    print("-" * 85)
    for employee in employees:
        print(employee.display_info())

    total = sum(employee.calculate_salary() for employee in employees)
    print("-" * 85)
    print(f"Total monthly expenditure: Rs. {total:,.2f}")

if __name__ == "__main__":
    main()
