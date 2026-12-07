import numpy as np

# Get matrix size and input values from the user
n = int(input("Enter the size of the square matrix (n): "))
A = np.array([list(map(float, input(f"Row {i + 1}: ").split())) for i in range(n)])

rows, cols = A.shape
if rows != cols:
    raise ValueError("Error: The input matrix must be a square matrix (n x n).")

# Calculate the determinant of the matrix
det_A = np.linalg.det(A)

# Check if the matrix is singular (determinant is approximately zero)
# np.isclose is used to account for minor floating-point inaccuracies
is_singular = np.isclose(det_A, 0.0)

# Display the results
print("\nMatrix Determinant & Singularity Verification")
print(f"Matrix A:\n{A}\n")
print(f"Determinant of A: {det_A}\n")

if is_singular:
    print("Verification Result: The matrix is singular (Determinant is 0, meaning it is not invertible).\n")
else:
    print("Verification Result: The matrix is non-singular (Determinant is non-zero, meaning it is invertible).\n")