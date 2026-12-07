import sys


def merge(PLeft: list[int], PRight: list[int], PMerge: list[int], PAsc: bool = True) -> None:
    left = 0
    right = 0
    index = 0

    while left < len(PLeft) and right < len(PRight):
        if PAsc:
            if PLeft[left] <= PRight[right]:
                PMerge[index] = PLeft[left]
                left += 1
            else:
                PMerge[index] = PRight[right]
                right += 1
        else:
            if PLeft[left] >= PRight[right]:
                PMerge[index] = PLeft[left]
                left += 1
            else:
                PMerge[index] = PRight[right]
                right += 1

        index += 1

    while left < len(PLeft):
        PMerge[index] = PLeft[left]
        left += 1
        index += 1

    while right < len(PRight):
        PMerge[index] = PRight[right]
        right += 1
        index += 1


def mergeSort(PValues: list[int], PAsc: bool = True) -> None:
    if len(PValues) <= 1:
        return

    middle = len(PValues) // 2

    left = PValues[:middle]
    right = PValues[middle:]

    mergeSort(left, PAsc)
    mergeSort(right, PAsc)

    merge(left, right, PValues, PAsc)


print("Program starting.")

if len(sys.argv) == 2:
    filename = sys.argv[1]
else:
    filename = input("Insert filename: ")

values = []

with open(filename, "r") as file:
    for line in file:
        values.append(int(line.strip()))

print(f"Raw '{filename}' -> " + ", ".join(map(str, values)))

ascending = values.copy()
mergeSort(ascending)
print(f"Ascending '{filename}' -> " + ", ".join(map(str, ascending)))

descending = values.copy()
mergeSort(descending, False)
print(f"Descending '{filename}' -> " + ", ".join(map(str, descending)))

print("Program ending.")