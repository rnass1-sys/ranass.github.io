class Student:
  # Dictionary mapping district codes to per-credit rates
  tuition_rates = {
      "I": 250.00,  # In-district
      "O": 500.00,  # Out-of-district
      "X": 800.00,  # International
      "G": 250.00,  # Reciprocity (same as In-district)
  }

  def __init__(self, first_name, last_name, district_code, enrolled_credits):
    self.first_name = first_name
    self.last_name = last_name
    self.district_code = district_code.upper()
    self.enrolled_credits = enrolled_credits

  def compute_tuition(self):
    # Defaults to $500.00 if another code is entered
    rate = self.tuition_rates.get(self.district_code, 500.00)
    return self.enrolled_credits * rate


# Collect input for at least one student of each district code
students = []
codes_to_test = ["I", "O", "X", "G"]

for code in codes_to_test:
  print(f"\nEnter details for District Code '{code}':")
  first = input("  First name: ")
  last = input("  Last name: ")
  credits = float(input("  Enrolled credits: "))

  students.append(Student(first, last, code, credits))

# Display tuition owed for all instantiated students
print("\n--- Final Tuition Report ---")
for s in students:
  print(
      f"{s.first_name} {s.last_name} | Code: {s.district_code} | Credits:"
      f" {s.enrolled_credits} | Tuition Owed: ${s.compute_tuition():,.2f}"
  )