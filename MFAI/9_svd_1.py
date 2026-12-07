import numpy as np

# Get matrix dimensions from the user
m = int(input("Enter the number of rows (m): "))
n = int(input("Enter the number of columns (n): "))

print(f"Enter the matrix row by row ({m}x{n}):")
A = np.array([list(map(float, input(f"Row {i + 1}: ").split())) for i in range(m)])

if A.shape != (m, n):
    raise ValueError("Error: The entered dimensions do not match the input data.")

# Perform Singular Value Decomposition (SVD)
# Returns U, 1D array of singular values (s), and V^T (Vt)
U, s, Vt = np.linalg.svd(A)

# Construct the full Sigma matrix (m x n) with singular values on the diagonal
Sigma = np.zeros((m, n))
np.fill_diagonal(Sigma, s)

# Reconstruct the matrix from components: A = U * Sigma * V^T
A_reconstructed = np.dot(U, np.dot(Sigma, Vt))

# Use np.allclose to account for minor floating-point inaccuracies
is_verified = np.allclose(A, A_reconstructed)

# Display the results
print("\n--- Singular Value Decomposition (SVD) ---")
print(f"Original Matrix A:\n{A}\n")
print(f"Matrix U:\n{U}\n")
print(f"Singular Values (s):\n{s}\n")
print(f"Matrix Sigma (Σ):\n{Sigma}\n")
print(f"Matrix V^T:\n{Vt}\n")
print(f"Reconstructed Matrix (U * Σ * V^T):\n{A_reconstructed}\n")
print(f"Verification Result: Is the reconstructed matrix equal to the original Matrix A? {is_verified}")