import numpy as np

# Get matrix size and input values from the user
n = int(input("Enter the size of the square covariance matrix (n): "))
print(f"Enter the covariance matrix row by row ({n}x{n}):")
C = np.array([list(map(float, input(f"Row {i + 1}: ").split())) for i in range(n)])

rows, cols = C.shape
if rows != cols:
    raise ValueError("Error: The input matrix must be a square matrix (n x n).")

# Calculate eigenvalues and eigenvectors
# np.linalg.eigh is specialized for symmetric matrices (like covariance matrices)
eigenvalues, eigenvectors = np.linalg.eigh(C)

# Sort eigenvalues in descending order and reorder eigenvectors to match
sorted_indices = np.argsort(eigenvalues)[::-1]
sorted_eigenvalues = eigenvalues[sorted_indices]
sorted_eigenvectors = eigenvectors[:, sorted_indices]

# Identify the largest eigenvalue and its corresponding eigenvector
largest_eigenvalue = sorted_eigenvalues[0]
largest_eigenvector = sorted_eigenvectors[:, 0]

# Display the results
print("\nCovariance Matrix Eigen-Analysis ")
print(f"Covariance Matrix C:\n{C}\n")
print(f"Eigenvalues (Sorted Descending):\n{sorted_eigenvalues}\n")
print(f"Eigenvectors (Columns correspond to sorted eigenvalues):\n{sorted_eigenvectors}\n")
print(f"Largest Eigenvalue: {largest_eigenvalue}\n")
print(f"Corresponding Eigenvector (Principal Component):\n{largest_eigenvector}")