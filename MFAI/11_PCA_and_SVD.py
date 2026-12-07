import numpy as np

# Get dataset dimensions from the user
num_samples = int(input("Enter the number of samples (rows, N): "))
num_vars = int(input("Enter the number of variables/features (columns, p): "))

print(f"Enter the data row by row ({num_samples} rows, each with {num_vars} space-separated values):")
X = np.array([list(map(float, input(f"Sample {i + 1}: ").split())) for i in range(num_samples)])

if num_samples < 2:
    raise ValueError("Error: Requires at least 2 samples.")

if X.shape != (num_samples, num_vars):
    raise ValueError("Error: The dimensions do not match the entered shape.")

# Center the dataset by subtracting the mean of each feature
X_mean = np.mean(X, axis=0)
X_centered = X - X_mean


# ==========================================
# I) PCA based on Covariance / Eigen-decomposition
# ==========================================
# Calculate covariance matrix
cov_matrix = np.dot(X_centered.T, X_centered) / (num_samples - 1)
if num_vars == 1:
    cov_matrix = np.array([[cov_matrix]])

# Compute eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

# Sort in descending order
sorted_idx_pca = np.argsort(eigenvalues)[::-1]
eigenvalues_sorted = eigenvalues[sorted_idx_pca]
eigenvectors_sorted = eigenvectors[:, sorted_idx_pca]

# Calculate variance ratios
total_var_pca = np.sum(eigenvalues_sorted)
var_ratio_pca = eigenvalues_sorted / total_var_pca
cum_var_pca = np.cumsum(var_ratio_pca)

# Determine minimum components required to retain >= 95% variance
k = np.argmax(cum_var_pca >= 0.95) + 1

# Project data onto top k eigenvectors
V_k_pca = eigenvectors_sorted[:, :k]
X_reduced_pca = np.dot(X_centered, V_k_pca)


# ==========================================
# II) PCA via Singular Value Decomposition (SVD)
# ==========================================
# Perform SVD on the centered dataset: X_centered = U * S * V^T
U, S, Vh = np.linalg.svd(X_centered, full_matrices=False)

# Singular values relate to covariance eigenvalues via: lambda = S^2 / (N - 1)
eigenvalues_svd = (S ** 2) / (num_samples - 1)
total_var_svd = np.sum(eigenvalues_svd)
var_ratio_svd = eigenvalues_svd / total_var_svd
cum_var_svd = np.cumsum(var_ratio_svd)

# Vh contains V^T, so V is Vh.T
V_svd = Vh.T
V_k_svd = V_svd[:, :k]

# Project data onto top k right singular vectors
X_reduced_svd = np.dot(X_centered, V_k_svd)


# ==========================================
# Comparison and Verification
# ==========================================
# Check if explained variance ratios match between both methods
is_variance_matching = np.allclose(var_ratio_pca, var_ratio_svd)

print("\n--- Dimensionality Reduction Comparison ---")
print(f"Original Number of Features: {num_vars}")
print(f"Minimum Components for >= 95% Variance: {k}\n")

print("--- Method I: PCA via Eigen-decomposition ---")
print(f"Explained Variance Ratios:\n{var_ratio_pca}")
print(f"Cumulative Variance Ratio:\n{cum_var_pca}")
print(f"Reduced Representation (PCA):\n{X_reduced_pca}\n")

print("--- Method II: PCA via SVD ---")
print(f"Explained Variance Ratios:\n{var_ratio_svd}")
print(f"Cumulative Variance Ratio:\n{cum_var_svd}")
print(f"Reduced Representation (SVD):\n{X_reduced_svd}\n")

print(f"Verification Result: Do both methods yield identical variance explanations? {is_variance_matching}")