def partition(arr, low, high, strategy):
    if strategy == "first":
        arr[low], arr[high] = arr[high], arr[low]
    elif strategy == "middle":
        mid = (low + high) // 2
        arr[mid], arr[high] = arr[high], arr[mid]

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high, strategy):
    if low < high:
        p = partition(arr, low, high, strategy)
        quick_sort(arr, low, p - 1, strategy)
        quick_sort(arr, p + 1, high, strategy)


arr = [45, 12, 78, 3, 25, 60]

print("Original array:", arr)

for strategy in ["first", "last", "middle"]:
    data = arr.copy()
    quick_sort(data, 0, len(data) - 1, strategy)
    print(strategy.capitalize(), "pivot:", data)
