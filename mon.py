lst = [[1,2,3],[4,5,6],[7,8,9]]
lst = [[1,2,3],[4,5,6],[7,8,9]]
flat = []
for i in lst:
    for j in i:
        flat.append(j)
print(flat)



s = "hi iam from hyd"
s = "this is 10000coders official website"
vowels = 0
consonants = 0
spaces = 0
for ch in s:
    if ch == " ":
        spaces += 1
    elif ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1
words = spaces + 1
print("w:", words)
print("v:", vowels)
print("c:", consonants)
print("s:", spaces)


arr = [5, 3, 4, 1, 2]
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print(arr)




arr = [38, 27, 43, 3, 9, 82, 10]
n = len(arr)
size = 1
while size < n:
    for start in range(0, n, size * 2):
        mid = start + size
        end = min(start + size * 2, n)
        left = arr[start:mid]
        right = arr[mid:end]
        i = j = 0
        k = start
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
    size *= 2
print(arr)

