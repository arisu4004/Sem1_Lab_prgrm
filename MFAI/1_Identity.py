import numpy as np

n = int(input("Enter the size of the square matrix (n): "))
A = np.array([list(map(int, input(f"Row {i + 1}: ").split())) for i in range(n)])
rows, cols = A.shape
if rows != cols:
    raise ValueError("Error: The input matrix must be a square matrix (n x n).")

I = np.identity(rows)

# Perform matrix multiplications
AI = np.dot(A, I)
IA = np.dot(I, A)

# Use np.allclose to account for minor floating-point inaccuracies
is_AI_equal = np.allclose(AI, A)
is_IA_equal = np.allclose(IA, A)

# Display the results
print("Matrix Verification")
print(f"Matrix A:\n{A}\n")
print(f"Identity Matrix I:\n{I}\n")
print(f"A * I:\n{AI}\n")
print(f"I * A:\n{IA}\n")

print("Verification Results:")
print(f"Is A * I equal to A? {is_AI_equal}")
print(f"Is I * A equal to A? {is_IA_equal}")
    
