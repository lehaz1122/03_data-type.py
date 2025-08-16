dataTypes : string, integer, bool

String: Textual data enclosed im doulbe or single quotation 'my age is 60 ', " Hello"

my_name = "Lehaz Khan"
my_name2 = 'Lehaz Khan'

print(my_name)
print(my_name2)

string_line = "My name is ...... i live in peshawar, i am studnet of python"

print(string_line)

print("hello world")

student_name = input()
print(student_name.capitalize())
print(student_name.upper())
print(student_name.lower())

student_name = input("Enter Your Name: ")
my_age = input("Enter Your Age: ")
# print("Hello ", student_name, "how are you?")
print(f"Hello {student_name} how are you? your age is {my_age}")

multiple_lines = """ ajlghha
ajgjlahg
ajgjalhg
ajgjjla
algjajjg
"""

first_name = "Lehaz"
last_name = "Khan"
full_name = f"{first_name}{last_name}"