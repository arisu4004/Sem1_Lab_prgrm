import numpy as np

# Get matrix dimensions from the user
m = int(input("Enter the number of rows (m): "))
n = int(input("Enter the number of columns (n): "))

print(f"Enter the matrix row by row ({m} rows, each with {n} space-separated values):")
A = np.array([list(map(float, input(f"Row {i + 1}: ").split())) for i in range(m)])

if A.shape != (m, n):
    raise ValueError("Error: The dimensions do not match the entered shape.")

max_k = min(m, n)
if max_k < 1:
    raise ValueError("Error: Matrix dimensions must be at least 1x1.")

# Perform Singular Value Decomposition (SVD)
U, S, Vh = np.linalg.svd(A)

print("\n--- SVD Analysis ---")
print(f"Original Matrix A:\n{A}\n")
print(f"All Singular Values (S):\n{S}\n")

# Determine how many reconstructions we can perform (up to 3, constrained by matrix dimensions)
limit_k = min(3, max_k)

# Reconstruct using 1, 2, and 3 largest singular values
for k in range(1, limit_k + 1):
    # Truncate U, S, and V^T (Vh) for the top k components
    U_k = U[:, :k]
    S_k = S[:k]
    Vh_k = Vh[:k, :]
    
    # Reconstruct matrix using truncated components: A_k = U_k * S_k * Vh_k
    A_k = np.dot(U_k * S_k, Vh_k)
    
    # Calculate approximation error using the Frobenius norm
    error = np.linalg.norm(A - A_k, 'fro')
    is_exact = np.allclose(A, A_k)

    # Display the results for each k
    print(f"--- Reconstruction using {k} Largest Singular Value(s) ---")
    print(f"Reconstructed Matrix (A_{k}):\n{A_k}\n")
    print(f"Frobenius Norm Error (||A - A_{k}||): {error:.6f}")
    print(f"Is equal to original Matrix A? {is_exact}\n")

if max_k < 3:
    print(f"Note: Only {max_k} singular value(s) available because the matrix dimensions are {m}x{n}.")