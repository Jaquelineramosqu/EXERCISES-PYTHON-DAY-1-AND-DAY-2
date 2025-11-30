#DAY 1 – Variables & Printing
###################################
#TASK 1 – VARIABLE 1
#Create variables: name, age, is_student. Print them.
import math


name = "Jaqueline"
age = 27
is_student = True

print (f"Name: {name}, she is {age} years old. Is student? {is_student}")
#TASK 2 – VARIABLE 2
#Create variables: country, population, is_eu_member. Print a sentence using them.
country = "Peru"
population = 34000000
is_eu_member = False

print(f"{country} has a population of {population}. Is EU member? {is_eu_member}")

#TASK 3 – VARIABLE 3
#Create two numbers and print their sum, difference, product, and quotient.
a = 7
b = 3
sum = a + b
difference = a - b
product = a * b
quotient = a / b
print(f"Sum: {sum}, Difference: {difference}, Product: {product}, Quotient: {quotient}")

#DAY 2 – More Variables Practice
###################################
#TASK 4 – VARIABLE 4
#Create first_name and last_name. Print full_name.
first_name = "Jaqueline"
last_name = "Ramos"
full_name = first_name + " " + last_name
print(f"Full Name: {full_name}")    
#TASK 5 – VARIABLE 5
#Create: product_price and product_quantity. Calculate total cost.
product_price = 19.99
product_quantity = 3
print(f"Total Cost: {product_price * product_quantity}")
#TASK 6 – VARIABLE 6
#Create radius and calculate the area of a circle.
radius = 5
area = 3.14 * radius **2
print(f"Area of circle with radius {radius}:{area}")
#TASK 7 – VARIABLE 7
#Create: birth_year, current_year. Calculate age.
birth_year = 1998
current_year = 2025
age = current_year - birth_year
print(f"Age: {age}")
#TASK 8 – VARIABLE 8
#Convert temperature from Celsius to Fahrenheit
celsius = 25
fahrenheit = (celsius* 9/5) + 32
print(f"Temperature: {celsius}°C = {fahrenheit}°F")
#TASK 9 – VARIABLE 9
#Convert kilometers to meters.
kilometers = 15
meters = kilometers * 1000
print(f"{kilometers} km = {meters} m")
#TASK 10 – VARIABLE 10
#Calculate yearly salary from monthly salary.
monthly_salary = 3000
yearly_salary = monthly_salary * 12
print(f"yearly_salary: {yearly_salary}")


#DAY 3 – Methods & String Manipulation
###################################
#TASK 11 – METHODS 1
#Create a method that returns the square of a number.
def square(number):
    return number **2
print(f"square of ")
#TASK 12 – METHODS 2
#Create a method that prints a formatted “name + age” sentence.
def print_name_age(name, age):
    print(f"{name} is {age} years old.")
print_name_age("Jaqueline", 27)

#TASK 13 – METHODS 3
#Write a method that multiplies two numbers.
def multiply (a,b):
    return a * b
result = multiply (4,5)
print(f"Multiplication result: {result}")
#TASK 14 – METHODS 4
#Write a method that checks if a number is even or odd.
def is_even_or_odd(number):
    if number % 2 == 0:
        return "even"
    else: 
        return "odd"
print(f"4 is {is_even_or_odd(4)}")
#TASK 15 – METHODS 5
#Write a method that returns the largest of 3 numbers.
def largest_of_three(a,b,c):
    return max(a,b,c)
a = 10
b =25
c =15
print(f"Largest of 3 numbers: {largest_of_three (a, b,c)}")
    #TASK 16 – STRING MANIPULATION
    #Work with: " Python programming is awesome! "
text = " Python programming is awesome! "
#- strip spaces
stripped_text = text.strip()
#- length
length = len (stripped_text)
#- uppercase
uppercase_text = stripped_text.upper()
#- replace “awesome” with “powerful”
replaced_text = stripped_text.replace("awesome", "powerful")
#TASK 17 – ADVANCED STRING MANIPULATION
#Given an email string:
email = "deraft@gmail.com"
#- extract username (before @)
username = email.split("@")[0]
#- extract domain
domain = email.split("@")[1]
#- print formatted result
print(f"Username: {username}, Domain: {domain}")
#DAY 4 – Math Operators
###################################
#TASK 18
#Create x and y. Print +, -, *, /, % results.
x = 62
y = 8
print(f"Addition: {x + y}")
print(f"Subtraction: {x - y}")
print(f"Multiplication: {x * y}")
print(f"Division: {x / y}")
print(f"Modulus: {x % y}")

#TASK 19
#Use a counter variable. Increment 3 times, decrement 2 times, print result
counter = 0
counter += 1
counter += 1
counter += 1
counter -= 1
counter -= 1
print(f"Counter result: {counter}")
#TASK 20 – FREE EXERCISE
#Create a mini program combining:
#variables, methods, string manipulation, math operators.
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi
name = "Jaqueline"
weight = 65  # in kg
height = 1.54  # in meters
bmi = calculate_bmi(weight, height)
print(f"{name}'s BMI is: {bmi:.2f}")