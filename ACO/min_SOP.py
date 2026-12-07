def min_sum_of_products(A: list[int], B: list[int]) -> int:
    if len(A) != len(B):
        raise ValueError("Arrays must be of the same length.")
    sorted_A = sorted(A)
    sorted_B = sorted(B, reverse=True)
    min_sum = sum(a * b for a, b in zip(sorted_A, sorted_B))
    return min_sum

a = input("Enter numbers of 1st array separated by spaces: ")
array1 = list(map(int, a.split()))
print(array1)
b= input("Enter numbers of 2nd array separated by spaces: ")
array2 = list(map(int, b.split()))
print(array1)
print(array2)

result = min_sum_of_products(array1, array2)

print(f"Array A: {array1}")
print(f"Array B: {array2}")
print(f"Minimum Sum of Products: {result}")