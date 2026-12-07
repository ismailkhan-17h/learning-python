age="23"
print(type(age))

age=int(age)
print(type(age))

a = 10       # int
b = 5.5      # float

result = a + b

print(result)       # 15.5
print(type(result)) # float

# two types of type conversions
# implicit - Python automatically converts a value when appropriate.
# explicit -  manually convert the value using built-in functions.

price="123.4"
print(type(price))
price=float(price)

print(price)
print(type(price))

customer_id=10
customer_id=str(customer_id)
print(customer_id)
print(type(customer_id))


"""
bool()
"""

print(bool(0))
print(bool(0.0))
print(bool(""))
print(bool([]))
print(bool({}))
print(bool(set()))
print(bool(None))
print(bool("Python"))   #true
print(bool("python"))   #true
print(bool("false"))    #true "False" is a non-empty string. Python doesn't interpret the text as a Boolean
print(bool([1,2]))      #true
print(bool("true"))

name="python"
characters=list(name)
print(characters)

numbers=[1,2,34,43]
result=tuple(numbers)
print(result)

"""
converting pairs into a dictionary
"""

data=[
    ("name", "rahul"),
    ("age",10),
    ("school","mcc")
]

student=dict(data)

print(student)

"""
Not every conversion is possible

age = "twenty five"

age = int(age)
"""

custome_age="23"

try:
    custome_age = int(custome_age)
    print("Conversted:",custome_age)

except ValueError:
    print("Invalid age provided")

custome_age=["32","53","invalid","56","unknown"]

valid_age=[]

for age in custome_age:
    try:
        valid_age.append(int(age))
    except ValueError:
        print("invalid age:",age)

print("valid ages:",valid_age)

email = ""

print(email is None)  # False
print(email == "")    # True

value="   "
cleaned_value=value.strip()
print(type(value))
print(repr(cleaned_value))

print("Q1")

quantity = "15"
price = "250.50"

quantity=int(quantity)
price=float(price)
amount=(quantity*price)
print(amount)
print(type(amount))

print("Q2")
"""
customer_ids = [101, 102, 103, 101, 104, 102, 105]

distinct=[]
for id in customer_ids:
    try:
        if id in distinct:
            raise ValueError
        distinct.append(id)
    except ValueError:
        print("repeated customer ids:",id)

distinct_set=set(distinct)
print("distinct customer ids:",distinct_set)
"""

customer_ids = {101, 102, 103, 101, 104, 102, 105}

distinct=[]

for id in customer_ids:
    try:
        if id in distinct:
            raise ValueError  # Manually triggers an error if ID is already there
        distinct.append(id)
    except ValueError:
        print("repeated values:",id)

distinct_list=list(distinct)
print("distinct values:",distinct_list)

#  there was no point in using try/except with a set
#  because sets silently ignore duplicates without ever causing an error.

ages = ["25", "30", "unknown", "45", "", "28"]

valid=[]

for num in ages:
    try:
        if num in valid:
            num=num.strip()
        valid.append(int(num))
    except ValueError:
        print("invalid value:",num)

valid_list=list(valid)
avg_sum=sum(valid_list)//len(valid_list)
print("valid ages",valid_list)
print("avg sum",avg_sum)

print("Q4")

"""
numbers = [10, 25, 40, 15]

a = numbers[0]
b = numbers[2]
n=[]

try:
    if numbers[0] >= a:
       n.append(numbers[1]-a) 
       print(numbers[1]-a)
    elif numbers[2] < b:
         n.append(numbers[3]-b)
         print(numbers[3]-b)

    if n:
        print("diff:",abs(n[0]))
    
except ValueError:
        print("invalid num:",n)

"""
"""
numbers = [10, 25, 40, 15]

a = numbers[0]
b = numbers[2]


diff=abs(a-b)
print("diff:",diff)

"""

def get_absolute_difference(num1, num2):
    return abs(num1 - num2)

numbers = [10, 25, 40, 15]
result = get_absolute_difference(numbers[0],numbers[2])
print("diff:",result)

print("Q5")

emails = [
    "rahul@gmail.com",
    None,
    "",
    "   ",
    "john@gmail.com",
    None
]

""""
/*wrong code
valid_emails=[]
invalid_emails=[]
try:
    for mail in emails:
        if emails:
             valid_emails.append(mail)
             raise ValueError
        
        elif emails[mail] == "":
             mail=mail[emails].strip()
             invalid_emails.append(mail)

        else:
            emails[mail] is None
            invalid_emails.append(mail)
except ValueError:
       print("value error",mail)

print("valid_emails:",valid_emails)
print("invalid_emails:",invalid_emails)
"""

valid_emails=[]
invalid_emails=[]

for mail in emails:
    if isinstance(mail,str) and mail.strip():
       valid_emails.append(mail.strip())
    else:
        invalid_emails.append(mail)

print("valid_emails:",valid_emails)
print("invalid_emails:",invalid_emails)