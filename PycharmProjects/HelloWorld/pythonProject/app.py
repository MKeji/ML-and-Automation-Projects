#age = 20 #variable
#price = 19.95 #variable
#first_name = 'Mosh' #string
#is_online = False #boolean
#print(age)
from pickletools import float8

from setuptools.sandbox import setup_context

#Variables
    #name = 'John Smith'
    #age = 20
    #patient_new = True
    #print ("Patient's name is ", name)
    #print("Patient's age is ", age)
    #if patient_new:
        #print(" The patient is a new paitent ")

#Receiving Input from the user
    #name= input("What is your name? ")
    #print("Hello " + name)

#Type Conversion
    #birth_year = input("Enter your birth year: ")
    #age = 2024 - int(birth_year)
    #print(age)

    #int()
    #float() #a number with a decimal point e.g. 10.1
    #bool()
    #str()

    #first_number = float(input("Enter the first number: "))
    #print("First number = " + str(first_number))

    #second_number = float(input("Enter the second number: "))
    #print("Second number = " + str(second_number))

    #total_sum = first_number + second_number
    #print("The sum is: " + str(total_sum))

#Strings
    #course = 'Python for Beginners'
    #print(course.upper())
    #print(course.replace('for','4'))
    #print('Python' in course) #the "in" operator is checking to see if there is the word 'Python' in the variable 'course'

#Arithmetic Operators
    # + - * /(we get a floating point number) // (we get a whole number)
    # % (modulus op: return the remainder) ** (exponent op)
    # += (augumented assignment operator)

#Comparison Operators
    # > >= < <= == !=

#Logical Operators
    # AND (both), OR(at least one), NOT

#if statements
    #temperature = 5

    #if temperature > 30:
        #print("It's a hot day")
        #print("Drink plenty of water")
    #elif temperature > 20:
        #print("It's a nice day")
    #elif temperature > 10:
        #print("It's a bit cold")
    #else:
        #print("It's cold")
    #print("Done")

#Exercise
    #Weight = float(input("What is your weight? "))
    #print("Weight: " + str(Weight))
    #constant = 0.45
    #Weight_type = input("(K)g or (L)bs: ")
    #if Weight_type.upper() == 'K':
        #converted_weight = Weight / constant
        #print("Weight in (L)bs: " + str(converted_weight))
    #elif Weight_type.upper() == 'L':
        #converted_weight = Weight * constant
        #print("Weight in (K)g: " + str(converted_weight))
    #else:
        #print("Data is no valid. Input valid data")

#While Loops
    #i = 1
    #while i <= 5:       while i <= 10:
        #print(i)            print(i * '*')
        #i = i + 1           i = i + 1

#Lists
    #names = ["John", "Bob", "Mosh", "Sam", "Mary"]
    #print(names[-2])
    #print(names[0:3])
    #print(names)

#List Methods
    #numbers = [1, 2, 3, 4, 5]
    #print(1 in numbers)
    #numbers.append(6)
    #print(numbers)
    #numbers.insert(0, -1)
    #print(numbers)
    #numbers.remove(3)
    #print(numbers)
    #numbers.clear()
    #print(numbers)
    #print(1 in numbers)

#For Loops
    #numbers = [1, 2, 3, 4, 5]
    #for item in numbers:    #'item' is a loop variable
        #print(item)
    #You can also use the While Loop
        #i = 0
        #while i , len(numbers):
            #print(numbers[i])
            #i = i + 1

#The range() Function
    #numbers = range(5)      #range(sequence of numbers to ge generated)
    #numbers = range(5, 10)  #range(starting value, ending value)
    #numbers = range(5, 10, 2)   #range(starting value, ending value, step)
    #for number in numbers:
        #print(number)
#WE DONT NEED TO ACTUALLY STORET THE VALUES
    #for number in range(5):
        #print(number)

#Tuples (they are immutable lists...they can't be changed)

