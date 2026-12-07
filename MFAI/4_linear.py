import numpy as np

# Get the size of the square coefficient matrix A (n x n)
n = int(input("Enter the number of variables/equations (n): "))

print("Enter the coefficients for Matrix A row by row:")
A = np.array([list(map(float, input(f"Row {i + 1}: ").split())) for i in range(n)])

rows, cols = A.shape
if rows != cols:
    raise ValueError("Error: Coefficient matrix A must be a square matrix (n x n).")

print("\nEnter the constant terms for Vector B (space-separated values):")
B = np.array(list(map(float, input("B: ").split())))

if len(B) != n:
    raise ValueError("Error: The size of vector B must match the number of rows in A.")

# Calculate the determinant of A
det_A = np.linalg.det(A)

# Display initial details
print("\n--- System of Linear Equations Analysis ---")
print(f"Matrix A:\n{A}\n")
print(f"Vector B:\n{B}\n")
print(f"Determinant of A: {det_A}\n")

# Determine whether a unique solution exists (det(A) != 0)
has_unique_solution = not np.isclose(det_A, 0.0)

if has_unique_solution:
    # Find solution vector X using numpy's solve function
    X = np.linalg.solve(A, B)
    
    # Verify the solution by calculating A * X
    AX = np.dot(A, X)
    is_verified = np.allclose(AX, B)

    # Display the results
    print(f"Solution Vector X:\n{X}\n")
    print(f"Verification - Calculated A * X:\n{AX}\n")
    print(f"Verification Result: Is A * X equal to B? {is_verified}")
else:
    print("Verification Result: The determinant is 0. Matrix A is singular, so a unique solution does not exist.")