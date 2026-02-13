import random
list1 = [random.randint(1,100) for i in range(10)]
list2 = [random.randint(1,100) for i in range(10)]
print("пЕРВЫЙ СПИСОК:", list1)
print("Dnjhjq cgbcjr", list2)

unique = []

for num in list1:
    if num not in unique and num not in list2:
        unique.append(num)

for num in list2:
    if num not in unique and num not in list1:
        unique.append(num)

print("УникаДный:", unique)