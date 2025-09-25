# FUNCTION

# program 1
'''
def hello():
    print("Hello, World!")  
hello() 


# program 2

def greet(name):    
    name = input("Enter your name: ")
    print("Hello,", name)
greet("Anand")

# program3 

def add(a, b):
    return a + b
result = add(5, 3)
print("Sum:", result)
'''

# program 4
'''
def square(n):
    return n * n
num = int(input("Enter a number: "))
result = square(num)
print("Square:", result)

'''


# program 5

'''
def check_odd_even(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
number = int(input("Enter a number: "))
result = check_odd_even(number)
print(result)

'''
# program 6
'''
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

def largest(a, b):
    if a > b:
        return a
    else:
        return b  

max_num = max(a, b)
print("Largest number:", max_num) 

'''

# program 7
'''
avg = 0
def average(numbers):
    total = sum(numbers)
    avg = total / len(numbers)
    return avg
nums = [10, 20, 30, 40, 50]
result = average(nums)
print("Average:", result)

'''

# program 8

'''
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
string = input("Enter a string: ")
vowel_count = count_vowels(string)  
print("Number of vowels:", vowel_count)
'''

# program 9

'''
def factorial(n):
    if n <= 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
num = int(input("Enter a number: "))
fact = factorial(num)
print("Factorial:", fact)
'''
# program 10

'''
palindrome = ""
def is_palindrome(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]
string = input("Enter a string: ")
if is_palindrome(string):
    print("Palindrome")
else:
    print("Not a palindrome")

'''