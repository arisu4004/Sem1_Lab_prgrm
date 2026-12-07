import numpy as np

# Get matrix size and input values from the user
n = int(input("Enter the size of the square matrix (n): "))
print(f"Enter the matrix row by row ({n}x{n}):")
A = np.array([list(map(float, input(f"Row {i + 1}: ").split())) for i in range(n)])

rows, cols = A.shape
if rows != cols:
    raise ValueError("Error: The input matrix must be a square matrix (n x n).")

# Compute eigenvalues and eigenvectors of matrix A
eigenvalues, P = np.linalg.eig(A)

# Construct the diagonal matrix D using the eigenvalues
D = np.diag(eigenvalues)

# Check if the matrix is diagonalizable 
# (A matrix is diagonalizable if and only if its eigenvector matrix P has full rank, i.e., n linearly independent eigenvectors)
is_diagonalizable = (np.linalg.matrix_rank(P) == n)

# Display initial analysis
print("\n--- Matrix Diagonalization Analysis ---")
print(f"Matrix A:\n{A}\n")
print(f"Eigenvalues:\n{eigenvalues}\n")
print(f"Matrix P (Eigenvectors):\n{P}\n")
print(f"Matrix D (Diagonal Matrix):\n{D}\n")

if is_diagonalizable:
    # Compute the inverse of matrix P
    P_inv = np.linalg.inv(P)
    
    # Reconstruct matrix A using P * D * P^(-1)
    # Using np.dot for matrix multiplications
    A_reconstructed = np.dot(np.dot(P, D), P_inv)
    
    # Use np.allclose to account for minor floating-point inaccuracies
    is_verified = np.allclose(A, A_reconstructed)

    # Display the results
    print("Verification Result: The matrix **can** be diagonalized.")
    print(f"Matrix P^(-1):\n{P_inv}\n")
    print(f"Reconstructed A (P * D * P^(-1)):\n{A_reconstructed}\n")
    print(f"Is the reconstructed matrix equal to the original Matrix A? {is_verified}")
else:
    print("Verification Result: The matrix **cannot** be diagonalized because it lacks a full set of linearly independent eigenvectors (defective matrix).")