class Student:

  def __init__(self, first_name, last_name, district_code, enrolled_credits):
    self.first_name = first_name
    self.last_name = last_name
    self.district_code = district_code.upper()
    self.enrolled_credits = enrolled_credits

  def compute_tuition(self):
    if self.district_code == "I":
      rate = 250.00
    else:
      rate = 500.00
    return self.enrolled_credits * rate


# Prompt user to enter data for a student
first = input("Enter student first name: ")
last = input("Enter student last name: ")
code = input("Enter district code (I or O): ")
credits = float(input("Enter enrolled credits: "))

# Instantiate object and display results
student_1 = Student(first, last, code, credits)

print("\n--- Tuition Summary ---")
print(f"Student: {student_1.first_name} {student_1.last_name}")
print(f"District Code: {student_1.district_code}")
print(f"Tuition Owed: ${student_1.compute_tuition():,.2f}")