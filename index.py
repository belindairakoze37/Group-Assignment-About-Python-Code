# capture user details
# This function will prompt the user to input their name.
def my_name():
    name = input("Please Enter your name :")
# it takes value to the user and fetches value from the user
    print(name)
my_name()
# This function will prompt the user to input their school name.
def my_school():
    school = input("Please enter your school name :")
    print(school)
my_school()
# This function will prompt the user to input thier program.
def my_program():
    program = input("Please enter your program :")
    print(program)
my_program()
# This function will prompt the user to input their subject.
def my_subject():
    subject = input(" Please enter your subject :")
    print(subject)
my_subject()
# capture marks
# That full colon is required because it tells python to start the block of code from here. 
# Full colon is inside the quotation marks because it is part of the message shown to the user,
# This function will prompt the user to input their marks and then be graded.
def grade():
    marks = int(input("Please enter your marks :" ))
    if marks > 0 and marks < 60:
       print("pass")
    elif marks > 60 and marks < 75:
         print("Good")
    elif marks > 75 and marks < 85:
         print("excellent")
    else:
        print("Exceptional")
grade()

# Group Names:
# Irakoze Belinda 
# Namakula vanessa Irene
# Mirembe Sarah
# Zziwa Eve
