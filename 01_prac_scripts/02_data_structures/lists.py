customer_ids = [10,23,53,54]
print(type(customer_ids))

numbers = [10, 20, 30, 40, 50]

print(numbers[0])   # 10
print(numbers[1])   # 20
print(numbers[4])   # 50

numbers = [10, 20, 30, 40, 50]

print(numbers[-1])  # 50
print(numbers[-2])  # 40
print(numbers[-5])  # 10

# numbers = [10, 20, 30]

# print(numbers[3])  # IndexError

# syntax of slicing - list[start:stop:step]
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:])
print(numbers[:3])
print(numbers[2:])
print(numbers[::3]) #index 0,1,2,3 where 0 and 3 are included
print(numbers[::-2]) #index start from 0,-2 are included

#modifying a list
numbers = [10, 20, 30]

numbers[-1] = 200

print(numbers)

numbers.append(49)
print(numbers)  # adding a number

numbers.extend([54,34,544])
print(numbers)      #adding multiple numbers at a time

numbers.insert(1,17)
print(numbers)   # adding a number based on index


# append and extend difference
a = [1,2,3]
a.append({23,32})
print(a)    # [1, 2, 3, {32, 23}]

b=[12,23,43]
b.extend([23,43,2])
print(b)        # [12, 23, 43, 23, 43, 2]

#  Remove elements
numbers = [10, 20, 30, 50, 20, 40]

numbers.remove(20) #removes first matching element
print(numbers)      

removed = numbers.pop()
print(removed)  # removes the last element of a list

removed = numbers.pop(2)
print(removed)  # removes the element from last based on index

numbers.clear()
print(numbers) # removes/clears all elements in a list

# searching and checking elements
numbers = [10, 20, 30, 40, 50]

print(30 in numbers)

print(numbers.index(50))

print(numbers.count(3)) #0
print(numbers.count(30)) #1

#sort() - when no need the original order anymore
numbers = [40, 10, 50, 20, 30]

numbers.sort()
print(numbers)  #sort from asc to desc

numbers.sort(reverse=True)
print(numbers)  #sorts from desc to asc

#sorted - sorting a non-list iterable: It works on tuples, sets, strings,
#  dictionary keys, and generators, always returning a list.
numbers = [40, 10, 50, 20, 30]

result = sorted(numbers)
print(result)
print(numbers)

names = ["Rahul", "Amit", "Priya", "John"]
print(sorted(names))
print(sorted(names[-1])) #letter sorting of the last word

orders = [
    {"order_id": 101, "amount": 500},
    {"order_id": 102, "amount": 200},
    {"order_id": 103, "amount": 800}
]

orders.sort(key=lambda order: order["amount"], reverse=True)
print(orders)

numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)

#list approach

numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]
print(squares)

# list with condition
numbers = [10, 15, 20, 25, 30, 35]

even_numbers = [n for n in numbers if n % 2 == 0]
print(even_numbers)

# filter invalid records
ages = [25, -1, 30, 0, 45, -5]

valid_ages = [age for age in ages if age > 0]
print(valid_ages)

numbers = [10, 20, 30, 40, 50]

print(len(numbers))
print(sum(numbers))
print(min(numbers))
print(max(numbers))
print(sorted(numbers))

numbers = [10, 20, 30, 40]

for index, value in enumerate(numbers):  # Get both index and value

    print(index, value)

# Iterate over two lists together
names=["A", "B", "C"]
scores=[20,34,54]

for name, score in zip(names, scores):
    print(name, score)

# Check whether all values satisfy a condition
print(all(n > 0 for n in numbers))

# Check whether at least one value satisfies a condition
print(any(n>30 for n in numbers))

#task
transactions = [100, 250, -50, 400, 0, 150]

valid_transactions = [
    amount for amount in transactions
    if amount >0
]

total_amount = sum(valid_transactions)
average_amount = total_amount / len(valid_transactions)

print("valid transactions:",valid_transactions)
print("Total:",total_amount)
print("Average:",int(average_amount))

numbers = [15, 80, 25, 100, 45]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print(largest)
# 100

numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [n for n in numbers if n % 2 == 0]

print(even_numbers)

n = [10, 20, 30, 32, 43, 45, 53, 34, 53 ,36 ]
print(n[0])
print(n.pop())
print("middel_elements:",n[4],n[-4])
n = [10, 20, 30, 32, 43, 45, 53, 34, 53 ,36 ]
n.insert(2,90)
print(n)
n.extend([23,25])
print(n)

num = [12, 5, 18, 3, 25, 8, 30]
original=num.copy()

s = [n for n in num if n>10 ]
print(s)
print(original)

n = [15, 80, 25, 100, 45]
largest = n[0]
m = [largest := i for i in n if i>largest][-1] #[-1] goes outside the square brackets because the brackets [...] build a complete list first, and [-1] is an index 
# that grabs the very last item from that finished list
# In above code, the comprehension tracks every new record high in a list: [80, 100]. Putting [-1] immediately
#  after the closing bracket extracts 100 as a single number instead of keeping the whole list.
print(m)

v = [1, 2, 3, 2, 4, 2, 5]
count=v[2]
c = [(count := o) for o in v if o==count]
c=int(sum(c)/2)
print(c)

rn = [10, 20, 30, 40, 50]
left = 0
right = len(rn) - 1
while left < right:
    rn[left], rn[right] = rn[right], rn[left]
    left += 1
    right -= 1

print(rn)

ta = [100, -20, 300, 0, 150, -50]

f = [n for n in ta if n > 0]
print(f)
total_amount=sum(f)
print("total_amount:",total_amount)
avg=total_amount/len(f)
print("avg_of_valid_transactions:",round((avg),2))