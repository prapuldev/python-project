""" 
Type Conversion

name_of_the_user = input("enter your name bro?")
length_of_the_name = int(len(name_of_the_user))
print(type(name_of_the_user))
print(type(length_of_the_name))
print(name_of_the_user)
print(length_of_the_name)
print(length_of_the_name + 10)
"""


"""
f string

name = 'prapul'
age = 24
place = 'hyderabad'

print(f"my name is {name}.My age is {age}.I am living in {place}")

"""

"""
TIP Calculator



"""

print(f"welcome to the tip calculator")
total_bill = float(input("what was the total bill ?"))
tip = int(input("How much tip that you would like to give?"))
Complete_bill = total_bill + tip
people_split = int(input("how many people do you have to split?"))
Each_Person_Get = Complete_bill / people_split
print(f"Each person should take {Each_Person_Get}")


print(f"welcome to the tip calculator")
total_bill = float(input("what was the total bill ?"))
tip = int(input("How much tip that you would like to give?"))
people_split = int(input("how many people do you have to split?"))
tip_as_percent = tip / 100
Total_tip = total_bill + tip_as_percent
bill_per_person = Total_tip / people_split
final_amount = round(bill_per_person, 2)
print(f"Each person should pay ${final_amount}")