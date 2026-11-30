class Employee:

  def __init__(self, first, last, pay):
    self.first = first
    self.last = last
    self.pay = pay
    self.email = first + '.' + last + '@company.com'

  def fullname(self):
    return '{} {}'.format(self.first, self.last)

  # Added method to compute and return the bonus
  def compute_bonus(self, bonus_rate):
    return bonus_rate * self.pay

# Instantiate employees as shown in the video
emp_1 = Employee('Corey', 'Schafer', 50000)
emp_2 = Employee('Test', 'User', 60000)

# Test the original class methods/attributes
print(emp_1.email)
print(emp_1.fullname())

# Demonstrate the new bonus method by entering a rate and displaying the bonus
rate = float(input('Enter bonus rate (e.g., 0.10 for 10%): '))
bonus = emp_1.compute_bonus(rate)

print(f'Bonus for {emp_1.fullname()}: ${bonus:,.2f}')