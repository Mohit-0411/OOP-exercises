# Build a Student class that tracks a student's name and their list of grades, and can report their average.

# Create a class
# called
# Student
# .
# Store two attributes:
# the student's name and an empty list of grades (initialized automatically).
# Add an add_grade method
# that appends a grade (a number) to the list.
# Add a get_average method
# that prints the average of all grades — but handles the case where no grades exist yet.
# Add a get_highest method
# that prints the highest grade in the list.
# Test with two students
# who have different grades and confirm their averages are independent

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)
        print(f"Added grade {grade} to {self.name}")

    def get_average(self):
        average = sum(self.grades) / len(self.grades)
        print(f"The average for {self.name} is {average}")

    def get_highest(self):
         highest = max(self.grades)
         print(f"The highest grade for {self.name} is {highest}")


mohit = Student('Mohit')
lily = Student('Lily')

mohit.add_grade(85)
mohit.add_grade(92)
mohit.add_grade(78)

lily.add_grade(90)
lily.add_grade(95)

mohit.get_average()
lily.get_average()

mohit.get_highest()
lily.get_highest()