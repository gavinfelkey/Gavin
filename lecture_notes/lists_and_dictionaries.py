# Lists and Dictionaries Demo 


numbers = [1, 2, 3, 4]
print(numbers)

fruits = ["apple", "cherry", "banana"]
print(fruits)

mixed = ["hello", 5, True, None]
print(mixed)

# access items in a list

print(numbers[0])
print(numbers[-1])

fruits[0] = "grapes"
print(fruits)

numbers.append(6) # adds something to end of list
print(numbers)

print(mixed)
print(mixed.insert(1, False))
print(mixed)

fruits.remove("banana")
print(fruits)

fruits.pop(0)
print(fruits)

for num in numbers:
    print(num)

fav_colors = ["orange", "blue", "pink"]
print(fav_colors[1])
print(fav_colors[-1])
fav_colors.append("pink")
for color in fav_colors:
    print(color)

#slicing 

nums = [10, 20, 30, 40, 50, 60]
print(nums[1:4]) # [20, 30, 40]
print(nums[:3]) # [10, 20, 30]
print(nums[3:]) # [40, 50, 60]
print(nums[:]) # [10, 20, 30, 40, 50, 60]

# striding

nums = [20, 40, 60, 80, 100, 120]
print(nums[::2]) #every second one
print(nums[1::2]) # starts one late but still deos every second one
