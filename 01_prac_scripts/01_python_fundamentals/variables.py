#A variable is a name that refers to an object in Python.

customer_name = "ismail"
customer_age = 20
customer_balance = 45000 
#This is called dynamic typing.
#----------------

a = 20
b = a

print(a)
print(b)

a = 10
b = a

a = 20

print(a)  # 20
print(b)  # 10

#Mutable vs immutable objects
"""""
Immutable objects: Their contents cannot be changed in place.

Examples:
- int
- float
- bool
- str
- tuple

Mutable objects: Their contents can be changed in place.

Examples:
- list
- dict
- set
"""""

a = [10,34,53]
b = a
a.append(17)

print(a) # [10, 34, 53, 17]
print(b) # [10, 34, 53, 17]


"""
 Copying variables
"""
original = [1, 2, 3]
copied = list(original)
copied.append(4)

print(original) # [1, 2, 3]
print(copied)   # [1, 2, 3, 4]

# other common ways to copy
copied = original.copy()
copied = original[:]
copied = list(original)
#---------------------

#Local variable: Created inside a function and normally accessible only within that function.
#Global variable: Defined outside functions.

# 6. Multiple assignment

name, age, city = "Rahul", 25, "Bengaluru"

print(name, age, city)


# 7. Swapping variables

a = 100
b = 200

a, b = b, a

print("A:", a)
print("B:", b)


# 8. Constants

BATCH_SIZE = 500
MAX_RETRIES = 3

print(BATCH_SIZE)
print(MAX_RETRIES)


# 9. Type hints

customer_id: int = 101
customer_name: str = "Rahul"

print(customer_id, customer_name)


# 10. Useful built-ins

numbers = [-10, 20, -30, 40]

print("Absolute:", abs(numbers[0]))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

"""
example use case
"""
# Source data
order_id = "ORD101"
customer_id = "1001"
quantity = "5"
unit_price = "250.50"

# Convert source data
customer_id = int(customer_id)
quantity = int(quantity)
unit_price = float(unit_price)

# Configuration
TAX_RATE = 0.18

# Calculate order value
subtotal = quantity * unit_price
tax_amount = subtotal * TAX_RATE
total_amount = subtotal + tax_amount

# Output
print("Order ID:", order_id)
print("Customer ID:", customer_id)
print("Subtotal:", subtotal)
print("Tax:", tax_amount)
print("Total:", total_amount)

print("Q1")

Employee_ID = 180
Employee_name = "ISMAIL"
Department = "IT"
Salary = 45000
Active_status = True

print(Employee_ID, Employee_name, Department, Salary, Active_status)

# without 3 rd variable
source_system = "MySQL"
target_system = "Kafka"

source_system , target_system = target_system, source_system

print("source_system:",source_system)
print("target_system:",target_system)

#with 3rd variable
source_system = "MySQL"
target_system = "Kafka"
temp = []
temp = source_system
source_system = target_system
target_system = temp
print(source_system,target_system)

print("Q3")
a = [1, 2, 3]
b = a

b.append(4)

a = [10, 20]

print(a)
print(b)

print("Q5")

records = [100, 200, 300]

processed_records = records.copy()

processed_records.append(400)

print(records)