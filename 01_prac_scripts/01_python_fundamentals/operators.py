print("Arithmetic Operators")
a=17
b=4

print(a + b)
print(a - b)
print(a / b) #4.25
print(a // b) #4
print(a * b)
print(a % b)

print("example of arthmetic oper")
#batching in 10 of 117 customer
total_batches=10
total_customers=117
print(total_customers // total_batches)
print(total_customers % total_batches)

print("assignment operators")
#assignment operators
count=17
count+=3
print(count)

count-=23
print(count)

count*=89
print(count)

count//=53
print(abs(count))

print("comparison operators - true/false")

#comparison operators - true/false
age=20

print(age == 20)
print(age != 20)
print(age > 22)
print(age < 22)
print(age >= 20)
print(age <= 20)
print("---logical operators-----")

#logical operators
age=20
is_verified=True

print(age >= 23 and is_verified)

print(age < 18 or is_verified)

print(not is_verified)

print("example- syntax is used of boolean expression")
customer_age=20
acc_balance=35000
is_active=True

eligible=(
    customer_age >= 18
    and acc_balance > 20000
    and is_active
)

print(eligible)

print("membership operators")
skills=["python", "SQL", "Kafka"]

print("python" in skills)

print("sql" in skills) #case sensitive

print("kafka" not in skills)

print("----example----")

required_columns = ["customer_id", "name", "email"]

incoming_columns = ["customer_id", "name", "email", "age"]

if "customer_id" in incoming_columns:
    print("Customer ID exists")

print("identity opera")
a=[20,17,4]
b=[20,17,4]

print(a == b)
print(a is b) #is checks whether two variables refer to the exact same object

print("use case of is")
manager_id=None

if manager_id is None:
    print("manager id is missing")

print("bit wise operator")
a=3
b=9

print(a&b) #and
print(a|b) #or
print(a^b) #xor
print(~a) #unary bitwise NOT operator
print(a<<b) #left shift
print(a>>b) #right shift

print("Q1")
order_amount = 1250
discount = 250

final_amount=order_amount-discount
print("final_amount:",final_amount)
print(final_amount // 4)
print(final_amount % 4)

print("Q2")

age = 24
salary = 35000
is_active = True

eligible={
    age >= 18
    and salary > 25000
    and is_active is True    
}
print(eligible)

print("Q3")

required_columns = [
    "customer_id",
    "customer_name",
    "email",
    "phone"
]

incoming_columns = [
    "customer_id",
    "customer_name",
    "email"
]

if "customer_id" in required_columns and "phone" in required_columns:
    print("id and phone exists")
else:
    print("not exist")

print("Q4")

x = 15
y = 4

print(x // y)
print(x % y)
print(x > 10 and y < 5)
print(x == 15 or y == 10)
print(not x == 15)

#None` checks - Whether value is the None object