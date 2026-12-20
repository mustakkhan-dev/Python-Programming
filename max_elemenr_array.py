arr = [10, 25, 7, 45, 18]

maximum = arr[0]

for i in range(1, len(arr)):
    if arr[i] > maximum:
        maximum = arr[i]

print("Array:", arr)
print("Maximum element:", maximum)
