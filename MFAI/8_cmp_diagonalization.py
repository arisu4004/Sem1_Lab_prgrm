import numpy as np

# Get matrix size and input values from the user
n_size = int(input("Enter the size of the square matrix (n): "))
print(f"Enter the matrix row by row ({n_size}x{n_size}):")
A = np.array([list(map(float, input(f"Row {i + 1}: ").split())) for i in range(n_size)])

rows, cols = A.shape
if rows != cols:
    raise ValueError("Error: The input matrix must be a square matrix (n x n).")

# Get the exponent power from the user
power_n = int(input("Enter the power (n) to raise the matrix to: "))

# 1. Compute eigenvalues and eigenvectors of matrix A
eigenvalues, P = np.linalg.eig(A)

# Check if the matrix is diagonalizable
if np.linalg.matrix_rank(P) != n_size:
    raise ValueError("Error: The given matrix is not diagonalizable (lacks linearly independent eigenvectors).")

# 2. Raise the diagonal matrix D to the power n (D^n)
# For a diagonal matrix, raising to power n simply means raising each diagonal element to the power n
D_n = np.diag(eigenvalues ** power_n)

# 3. Calculate A^n using diagonalization: A^n = P * D^n * P^(-1)
P_inv = np.linalg.inv(P)
A_power_diag = np.dot(np.dot(P, D_n), P_inv)

# 4. Compare with NumPy's built-in matrix_power function
A_power_numpy = np.linalg.matrix_power(A, power_n)

# Use np.allclose to account for minor floating-point inaccuracies
is_matching = np.allclose(A_power_diag, A_power_numpy)

# Display the results
print("\n--- Matrix Power Calculation & Verification ---")
print(f"Original Matrix A:\n{A}\n")
print(f"Exponent (n): {power_n}\n")
print(f"Calculated A^{power_n} using Diagonalization (P * D^n * P^-1):\n{A_power_diag}\n")
print(f"Calculated A^{power_n} using numpy.linalg.matrix_power:\n{A_power_numpy}\n")
print(f"Verification Result: Do both methods match? {is_matching}")