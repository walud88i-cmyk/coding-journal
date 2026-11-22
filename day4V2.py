#. input()= A funtion that promts the user to enter data 
#.          returns the data as a string

name =  input("What is your name? ")
age = input("How old are you? ")
age = int(age)
age = age + 0
hobby = input("What is your hobby? ")
print(f"Hello, {name}!")
print("HAPPY BIRTHDAY!")
print(f"You are {age} years old.")
print(f"Your hobby is {hobby}.")