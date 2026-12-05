class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    def compute_bonus(self, bonus_rate):
        return bonus_rate * self.pay


class Manager(Employee):
    def long_term_bonus(self):
        return 0.40 * self.pay


# Instantiate at least two Employee objects
emp_1 = Employee('Corey', 'Schafer', 50000)
emp_2 = Employee('Test', 'User', 60000)

# Instantiate at least two Manager objects
mgr_1 = Manager('Sue', 'Smith', 90000)
mgr_2 = Manager('Jane', 'Doe', 110000)

# Display Employee information
print("--- Employees ---")
for emp in (emp_1, emp_2):
    print(f"Name: {emp.fullname()} | Email: {emp.email} | Pay: ${emp.pay:,.2f} | 10% Bonus: ${emp.compute_bonus(0.10):,.2f}")

# Display Manager information and long-term bonus
print("\n--- Managers ---")
for mgr in (mgr_1, mgr_2):
    print(f"Name: {mgr.fullname()} | Email: {mgr.email} | Pay: ${mgr.pay:,.2f} | Long-Term Bonus (40%): ${mgr.long_term_bonus():,.2f}")
