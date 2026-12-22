# # userName = input("Enter your username: ")
# # # print("Hello, " + userName + "! Welcome to the program.")

# # age = int(input("Enter your age: "))
# # print(f"Hello, {userName}! Next year you will be {age + 1}.")


# # print() options
# # print("a", "b", "c")
# # prototype = ("a", "b", "c")
# # print(prototype, sep="-")
# # print("No new line", end="-")
# # print("same line")
# # print("Line one\nLine two")


# # fruits = ["apple", "banana", "cherry"]
# # print(fruits)
# # print(fruits[0], fruits[-1])   # index starts at 0; -1 is the last
# # print(fruits[0:1])             # slicing works like strings
# # print(len(fruits))
# # print("banana" in fruits)

# # fruits.append("Pineapple")  # adds to the end of the list
# # print(fruits)
# # fruits.insert(1, "Mango")  # adds to the specified index
# # print(fruits)

# # # fruits.extend(["Watermelon", "Grapes"])  # adds multiple items to the end of the list
# # # print(fruits)

# # # fruits.remove("banana")  # removes the first occurrence of the specified value
# # # print(fruits)
# # # last = fruits.pop()
# # # print(last, fruits)

# # # del fruits[3]  # removes the item at the specified index

# # # print(fruits.index("Pineapple"), fruits.index("Mango"))  # returns the index of the first occurrence of the specified value


# # nums = [9, 8,1 ,2, 4,7, 5, 6, 3]
# # print(sorted(nums, reverse=True))
# # nums.reverse()
# # print(nums)

# # print(min(nums), max(nums), sum(nums), len(nums))


# # words = ["fun", "is", "Python"]
# # # words.append("programming")
# # # words.sort(key=len)
# # # print(words)

# # newWords = words.copy()
# # newWords.append("language")
# # print(newWords)


# #Dictionaries

# # person = {"name": "Sajan Maharjan", "age": 30, "city": "New York"}
# # print(person.get("age"))
# # print(person.get("email", "Not Set"))  # returns "Not Found" if the key doesn't exist
# # print("email" in person)  # returns True if the key exists, False otherwise
# # print(len(person))  # returns the number of key-value pairs in the dictionary 


# # person["email"] = "sajan.maharjan@example.com"
# # person["Phone"] = "123-456-7890"
# # print(person)

# # del person["age"]  # removes the key-value pair with the specified key
# # print(person)

# # removed_value = person.pop("age", None)  # removes the key-value pair with the specified key and returns the value
# # print(removed_value, person)


# #Sets

# nums = {1,2,2,3,3,3,3,4,5,5,6,7,8,9}
# print(nums)
# # print(set([1,2,2,3,3,3,3,4,4,5,5,6,7,8,9]))

# empty = set()

# nums.add(10)
# nums.remove(3)
# nums.discard(4)  # removes the specified value if it exists, does nothing if it doesn't\
# print(nums)

# new_values = nums.copy()
# print(new_values)


# # Bitwise (for advanced use)
# print(5 & 3, 5 | 3, 5 ^ 3, 5 << 1, 5 >> 1)

# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}
# print(a | b)    # union
# print(a & b)    # intersection
# print(a - b)    # in a but not b
# print(a ^ b)    # in one but not both
# print({1, 2} <= a)   # subset
# print({n * n for n in range(5)})   # set comprehension


#
# Name ={"name": "Sajal Magar", "age": "20", "Address": "Kathmandu"}

userName = "sajal_magar"
if userName == userName
    print("Username already exists!")
elif:
    print("Enter atleast one numeric value")

elif:
    print("Enter atleast one symbols")
else:
    print("Username registered Sucesssfully!")