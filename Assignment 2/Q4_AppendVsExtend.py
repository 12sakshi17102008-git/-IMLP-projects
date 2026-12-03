list1 = [1, 2, 3]
list2 = [4, 5]

list1.append(list2)
print("After append:", list1)

list3 = [1, 2, 3]
list3.extend(list2)
print("After extend:", list3)
