import numpy as np

# Get matrix size and input values from the user
n = int(input("Enter the size of the square matrix (n): "))
A = np.array([list(map(float, input(f"Row {i + 1}: ").split())) for i in range(n)])

rows, cols = A.shape
if rows != cols:
    raise ValueError("Error: The input matrix must be a square matrix (n x n).")

# Calculate the determinant to check if the matrix is invertible
det_A = np.linalg.det(A)
is_invertible = not np.isclose(det_A, 0.0)

# Display initial results
print("\nMatrix Invertibility Verification")
print(f"Matrix A:\n{A}\n")
print(f"Determinant of A: {det_A}\n")

if is_invertible:
    
    A_inv = np.linalg.inv(A)
    product = np.dot(A, A_inv)
    identity = np.identity(rows)
    # Use np.allclose to account for minor floating-point inaccuracies
    is_verified = np.allclose(product, identity)

    # Display the results
    print(f"Inverse of A (A^-1):\n{A_inv}\n")
    print(f"A * A^(-1):\n{product}\n")
    print(f"Verification Result: {True if is_verified else False}")
else:
    print("Verification Result: The matrix is singular (det is 0). Therefore, it is not invertible.")