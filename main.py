import array as arr

a = arr.array("i", [1, 3, 5, 2, 2])

# inpt1 = int(input("Enter an index: "))

# print(f"The sum of a[0:{inpt1}] is {sum(a[0: inpt1])}.")

total = sum(a)
left = 0

for i in range(len(a)):
    right = total - left - a[i]
    if right == left:
        print(f"{a[i]} is the equilibrium point.")
        break
    left += a[i]

