"""
Student Profiles: List & Dictionary Practice
Author: Mohd Juned Md Taufik Bhojani
Date: 2025-08-04

This script defines three student profiles as dictionaries,
stores them in a list, and prints each student's name and age.
"""

def main():
    # Define student dictionaries (could easily scale to more!)
    students = [
        {"name": "Juned", "age": 20, "major": "Computer Science"},
        {"name": "Subhan", "age": 17, "major": "Mathematics"},
        {"name": "Zeeshan", "age": 17, "major": "Physics"},
    ]

    print("Student Profiles: Name and Age\n------------------------------")
    for student in students:
        print(f"Name: {student['name']}, Age: {student['age']}")

if __name__ == "__main__":
    main()
